"""
D13 -- does the order-0 exponent interpolate with range?  Production driver
and the registered analysis.

Pre-registration: PREREGISTRATION.md (committed before this file and before any
production run).  This file implements it; it adds nothing that is registered.

  P1  AT-RISK  C (q=20, a=1.5):  b in [0.42, 0.66], excluding 0 and 1 by > 3 sd
  P2  AT-RISK  E (q=20, a=1.75): b in [0.22, 0.52], excluding 0 and 1 by > 3 sd
  P3  AT-RISK  b(C) - b(E) in [0.10, 0.30] and > 3 combined sd
  P4  AT-RISK  A (q=20, a=0.5):  b in [0.90, 1.10]; D/N at N=2048 within 10% of 0.16787
  P5  AT-RISK  C: D/W at N=2048 within 20% of kappa_hat = beta_hat [(x2_o + x2_d)/2 - 1/q]
  P6  AT-RISK  F (q=20, a=3.0):  D < 0.5 at every N, or b < 0.15
  P7  WEAK     B (q=20, a=1.25): b in [0.70, 1.05]; last local slope < first
  P8  AT-RISK  G (q=3, a=1.5): if D(2048) >= 1: b >= 0.75 and b(G) - b(C) >= 0.20;
               otherwise recorded as not discriminating
  I1  IDENTITY D == ln(P_max/P_min) over the widest hull edge at beta = its slope
  I2  CHECK    A, largest N: widest-edge slope within 2% of beta_t^MF = 6.2160
  I3  CHECK    window rules

D is the intruder depth: N * max(s_hat - s) over the bins strictly inside the
widest edge of the hull of the binned entropy s = ln Omega_bin / N.

Run: python3 run.py            (compiles wl.c, runs missing jobs on all cores,
                                 caches raw/; roughly 10-15 h on 4 cores from scratch,
                                 in checkpointed segments)
     python3 run.py --analyze   (analysis only, from raw/)
     python3 run.py --dry       (code check of this driver on tiny, unregistered
                                 sizes, in a scratch directory; not results)
     python3 run.py --skip A    (scheduling only: run every missing job except
                                 those of the named systems, comma-separated,
                                 and stop without analysing anything)
"""

import json
import math
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from theory import W  # noqa: E402  (exact wall sum for wl.c's couplings)

RAW = os.path.join(HERE, "raw")
WL = os.path.join(HERE, "wl")
LNF_FINAL = 1e-6
DE_TOTAL = 0.5                     # bin width in total energy
SEEDS = [1, 2, 3]
G_MF_Q20 = 0.16787                 # theory.json T1: continuum mean-field barrier, q = 20
BETA_T_MF_Q20 = 6.2160             # exact mean-field beta_t, q = 20

SYSTEMS = {  # name: q, alpha, sizes, window (ehi None = e* + one bin)
    # Amendment B: A's bins are 1.0 wide in total energy below e = -0.20 and 0.5 above
    # (others 0.5 throughout).  At alpha = 0.5 the levels on the ordered side sit
    # 0.6-0.97 apart, so 0.5-wide bins there alternate between levels and gaps; near
    # e* the slope reaches beta = q = 20, so wide bins there trap the walker.
    # Amendment C: N = 512 broke the bottom margin (I3) and is rerun with a lower bottom.
    "A": dict(q=20, alpha=0.5, Ns=[256, 512, 1024, 2048], window=(-0.470, None),
              bins=dict(split=-0.20, low=1.0, high=0.5), lo_at={512: -0.480}),
    "B": dict(q=20, alpha=1.25, Ns=[128, 256, 512, 1024], window=(-0.477, -0.020)),
    "C": dict(q=20, alpha=1.5, Ns=[128, 256, 512, 1024, 2048], window=(-0.477, -0.020)),
    "E": dict(q=20, alpha=1.75, Ns=[128, 256, 512, 1024, 2048], window=(-0.477, -0.020)),
    "F": dict(q=20, alpha=3.0, Ns=[128, 256, 512, 1024], window=(-0.477, -0.020)),
    "G": dict(q=3, alpha=1.5, Ns=[128, 256, 512, 1024, 2048], window=(-0.420, -0.120)),
}
# pilot seconds at N = 192 (A: N = 320), only used to order the jobs.  The first
# launch measured cost ~ N^3, not N^2 (C at N = 2048: 4586 s against 922 s
# predicted; A at N = 2048 > 7200 s), so the estimate scales as N^COST_POWER
# (Amendment A).
PILOT_COST = {"A": (320, 27.8), "B": (192, 39.0), "C": (192, 8.1), "E": (192, 7.2),
              "F": (192, 20.9), "G": (192, 6.4)}
COST_POWER = 3
CKPT_SECS = 300   # wl.c checkpoint interval (Amendment A); resumes are exact


# ---------------------------------------------------------------------------
# jobs
# ---------------------------------------------------------------------------

def layout(sd, N):
    """Bin layout: window, bin count, per-bin width in total energy, and the split
    (esplit, nlow) for two-width systems (Amendment B), else None.  For a split
    system the bins are fixed from the top: the top is one fine bin above e*, the
    split is the fine-bin edge nearest the requested split, and the bottom is the
    coarse-bin edge nearest the registered bottom (it moves by < w_low / 2N)."""
    lo, hi = sd["window"]
    lo = sd.get("lo_at", {}).get(N, lo)  # Amendment C: per-size bottom for a margin rerun
    b = sd.get("bins")
    w_hi = b["high"] if b else DE_TOTAL
    if hi is None:
        hi = -1.0 / (2 * sd["q"]) + w_hi / N
    if not b:
        nbin = int(round((hi - lo) * N / DE_TOTAL))
        return dict(lo=lo, hi=hi, nbin=nbin, widths=np.full(nbin, DE_TOTAL), split=None)
    n_high = int(round((hi - b["split"]) * N / w_hi))
    esplit = hi - n_high * w_hi / N
    n_low = int(round((esplit - lo) * N / b["low"]))
    lo = esplit - n_low * b["low"] / N
    widths = np.array([b["low"]] * n_low + [w_hi] * n_high)
    return dict(lo=lo, hi=hi, nbin=n_low + n_high, widths=widths, split=(esplit, n_low))


def window(sd, N):
    L = layout(sd, N)
    return L["lo"], L["hi"], L["nbin"]


def sparse_bins(lng, e=None):
    """I4 (Amendment B): bins that dip below both neighbours.  r_b = ln g_b minus
    its neighbours' straight-line value at e_b (their mean, for uniform bins); a
    bin is sparse if r_b < -1 nat and both neighbours have r > 0.  Smooth
    curvature of either sign gives r of one sign over neighbouring bins; only a
    local dip (a level gap) gives r < 0 flanked by r > 0.  lng must be per unit
    energy (width-normalized) when bins differ in width.  Returns indices into
    lng (end bins are never flagged)."""
    if e is None:
        r = lng[1:-1] - 0.5 * (lng[:-2] + lng[2:])
    else:
        t = (e[1:-1] - e[:-2]) / (e[2:] - e[:-2])
        r = lng[1:-1] - ((1 - t) * lng[:-2] + t * lng[2:])
    idx = [i for i in range(1, len(r) - 1) if r[i] < -1.0 and r[i - 1] > 0 and r[i + 1] > 0]
    return np.array([i + 1 for i in idx], dtype=int)


def outpath(raw, name, N, seed):
    return os.path.join(raw, f"{name}_N{N}_s{seed}.txt")


def jobs(systems, raw):
    out = []
    for name, sd in systems.items():
        n0, t0 = PILOT_COST.get(name, (192, 10.0))
        for N in sd["Ns"]:
            for seed in SEEDS:
                out.append((t0 * (N / n0) ** COST_POWER, name, sd, N, seed))
    out.sort(key=lambda j: -j[0])            # largest first
    return [j for j in out if not os.path.exists(outpath(raw, j[1], j[3], j[4]))]


def run_job(j, raw):
    _, name, sd, N, seed = j
    L = layout(sd, N)
    lo, hi, nbin = L["lo"], L["hi"], L["nbin"]
    p = outpath(raw, name, N, seed)
    t0 = time.time()
    tmp = p + ".tmp"
    ck = p + ".ckpt"
    if os.path.exists(ck):
        print(f"  resume {name} N={N} seed={seed} from checkpoint", flush=True)
    env = dict(os.environ, WL_CKPT=ck, WL_CKPT_SECS=str(CKPT_SECS))
    if L["split"]:
        env["WL_SPLIT"] = f"{L['split'][0]!r} {L['split'][1]}"
    r = subprocess.run([WL, str(sd["q"]), str(N), str(sd["alpha"]), repr(lo), repr(hi), str(nbin),
                        str(seed), str(LNF_FINAL), tmp], capture_output=True, text=True, env=env)
    dt = time.time() - t0
    if r.returncode != 0:
        with open(p + ".abort", "w") as f:
            f.write(f"exit {r.returncode} after {dt:.0f}s\n{r.stderr}")
        print(f"  ABORT {name} N={N} seed={seed} (exit {r.returncode}): {r.stderr.strip()[:300]}", flush=True)
        return p, dt
    os.replace(tmp, p)
    print(f"  done {name} N={N} seed={seed} in {dt:.0f}s (this segment)", flush=True)
    return p, dt


def build():
    if not os.path.exists(WL) or os.path.getmtime(WL) < os.path.getmtime(WL + ".c"):
        subprocess.run(["gcc", "-O3", "-march=native", "-o", WL, WL + ".c", "-lm"], check=True)


def run_all(systems, raw):
    os.makedirs(raw, exist_ok=True)
    build()
    todo = jobs(systems, raw)
    est = sum(j[0] for j in todo)
    print(f"{len(todo)} jobs to run (pilot-scaled estimate {est / 3600:.1f} CPU-h)", flush=True)
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as ex:
        list(ex.map(lambda j: run_job(j, raw), todo))


# ---------------------------------------------------------------------------
# analysis
# ---------------------------------------------------------------------------

def concave_hull(e, s):
    """Exact upper concave envelope by monotone chain -- verbatim from D10."""
    order = np.argsort(e)
    ex, sx = e[order], s[order]
    hull = []
    for i in range(len(ex)):
        while len(hull) >= 2:
            a, b = hull[-2], hull[-1]
            cross = ((ex[b] - ex[a]) * (sx[i] - sx[a])
                     - (sx[b] - sx[a]) * (ex[i] - ex[a]))
            if cross >= 0:
                hull.pop()
            else:
                break
        hull.append(i)
    hx, hy = ex[hull], sx[hull]
    out = np.empty_like(s)
    out[order] = np.interp(ex, hx, hy)
    return out, hx, hy


def load(raw, name, N, seed):
    """columns: bin, e_centre, ln_g, visited, n_meas, e_mean, x2_mean"""
    return np.loadtxt(outpath(raw, name, N, seed))


def intruder(e, lng, N, lo, hi, q, top_contains_estar=False, x2=None):
    s = lng / N
    shat, hx, hy = concave_hull(e, s)
    j = int(np.argmax(np.diff(hx)))
    ea, eb = float(hx[j]), float(hx[j + 1])
    beta = float((hy[j + 1] - hy[j]) / (eb - ea))
    inside = (e > ea) & (e < eb)
    D = float(N * np.max((shat - s)[inside])) if inside.any() else 0.0
    w = hi - lo
    ok_lo = ea - lo >= 0.02 * w
    ok_hi = (hi > -1.0 / (2 * q)) if top_contains_estar else (hi - eb >= 0.02 * w)
    # I1: ln P = ln Omega - beta E over the edge (closed interval)
    on = (e >= ea) & (e <= eb)
    lnP = lng[on] - beta * N * e[on]
    sp_ = sparse_bins(lng, e)
    sp_inside = [int(i) for i in sp_ if inside[i]]
    out = dict(D=D, edge=[ea, eb], edge_bins=int(on.sum()), beta=beta,
               window_ok=bool(ok_lo and ok_hi), I1_lnPratio=float(lnP.max() - lnP.min()),
               I4_sparse_bins=int(len(sp_)), I4_sparse_inside_edge=len(sp_inside),
               I4_suspect=bool(sp_inside))
    if x2 is not None:
        ia, ib = int(np.argmin(np.abs(e - ea))), int(np.argmin(np.abs(e - eb)))
        out.update(x2_o=float(x2[ia]), x2_d=float(x2[ib]))
    return out


def fit_slope(x, y):
    A = np.vstack([np.log(x), np.ones_like(x)]).T
    return float(np.linalg.lstsq(A, np.log(y), rcond=None)[0][0])


def analyze_system(raw, name, sd):
    q = sd["q"]
    rows, per_seed = [], {s: [] for s in SEEDS}
    for N in sd["Ns"]:
        L = layout(sd, N)
        lo, hi, nbin = L["lo"], L["hi"], L["nbin"]
        arrs = [load(raw, name, N, s) for s in SEEDS]
        vis = np.logical_and.reduce([a[:, 3] > 0 for a in arrs])
        e = arrs[0][vis, 1]
        # ln g per unit energy (Amendment B): subtract ln(bin width).  For uniform
        # bins this is one constant, which D, I1 and I4 ignore.
        lnw = np.log(L["widths"][vis])
        G = np.array([a[vis, 2] - lnw - (a[vis, 2] - lnw).mean() for a in arrs])
        x2 = np.nanmean(np.array([a[vis, 6] for a in arrs]), axis=0)
        kw = dict(top_contains_estar=(sd["window"][1] is None))
        r = intruder(e, G.mean(axis=0), N, lo, hi, q, x2=x2, **kw)
        seedD = []
        for s, g in zip(SEEDS, G):
            D = intruder(e, g, N, lo, hi, q, **kw)["D"]
            seedD.append(D)
            per_seed[s].append(D)
        Wn = W(N, sd["alpha"])
        kappa_hat = r["beta"] * ((r["x2_o"] + r["x2_d"]) / 2 - 1.0 / q)
        r.update(N=N, nbin=nbin, bins_visited_all_seeds=int(vis.sum()), D_seed=seedD,
                 D_err=float(np.std(seedD, ddof=1) / math.sqrt(len(seedD))),
                 D_per_site=r["D"] / N, W=Wn, D_over_W=r["D"] / Wn, kappa_hat=kappa_hat)
        rows.append(r)
    Ns = np.array([r["N"] for r in rows], float)
    Ds = np.array([r["D"] for r in rows])
    out = dict(q=q, alpha=sd["alpha"], rows=rows)
    if np.all(Ds > 0):
        out["b"] = fit_slope(Ns, Ds)
        bs = [fit_slope(Ns, np.array(per_seed[s])) for s in SEEDS if np.all(np.array(per_seed[s]) > 0)]
        out["b_per_seed"] = bs
        out["b_err"] = float(np.std(bs, ddof=1) / math.sqrt(len(bs))) if len(bs) > 1 else float("nan")
        out["local_slopes"] = [float(math.log(Ds[i + 1] / Ds[i]) / math.log(Ns[i + 1] / Ns[i]))
                               for i in range(len(Ds) - 1)]
    return out


def analyze(raw, systems):
    return {name: analyze_system(raw, name, sd) for name, sd in systems.items()}


def verdict(res):
    v = {}

    def disc(r, alts):
        return all(abs(r["b"] - a) > 3 * r["b_err"] for a in alts)

    def band(r, lo, hi):
        return "b" in r and lo <= r["b"] <= hi

    C, E, A, F, B, G = (res[k] for k in "CEAFBG")
    v["P1"] = dict(b=C.get("b"), b_err=C.get("b_err"), band=[0.42, 0.66], in_band=band(C, 0.42, 0.66),
                   discriminates_0_and_1="b" in C and disc(C, [0, 1]))
    v["P1"]["pass"] = v["P1"]["in_band"] and v["P1"]["discriminates_0_and_1"]
    v["P2"] = dict(b=E.get("b"), b_err=E.get("b_err"), band=[0.22, 0.52], in_band=band(E, 0.22, 0.52),
                   discriminates_0_and_1="b" in E and disc(E, [0, 1]))
    v["P2"]["pass"] = v["P2"]["in_band"] and v["P2"]["discriminates_0_and_1"]
    if "b" in C and "b" in E:
        d = C["b"] - E["b"]
        de = math.hypot(C["b_err"], E["b_err"])
        v["P3"] = dict(diff=d, err=de, band=[0.10, 0.30], in_band=0.10 <= d <= 0.30, above_0_3sd=d > 3 * de)
        v["P3"]["pass"] = v["P3"]["in_band"] and v["P3"]["above_0_3sd"]
    else:
        v["P3"] = dict(**{"pass": False}, note="exponent undefined")
    lastA = A["rows"][-1]
    relA = lastA["D_per_site"] / G_MF_Q20 - 1
    v["P4"] = dict(b=A.get("b"), b_err=A.get("b_err"), b_in_band=band(A, 0.90, 1.10), N=lastA["N"],
                   D_per_site=lastA["D_per_site"], g_MF=G_MF_Q20, rel_dev=relA, mag_ok=abs(relA) <= 0.10)
    v["P4"]["pass"] = v["P4"]["b_in_band"] and v["P4"]["mag_ok"]
    lastC = C["rows"][-1]
    relC = lastC["D_over_W"] / lastC["kappa_hat"] - 1
    v["P5"] = dict(N=lastC["N"], D_over_W=lastC["D_over_W"], kappa_hat=lastC["kappa_hat"],
                   beta_hat=lastC["beta"], x2_o=lastC["x2_o"], x2_d=lastC["x2_d"], rel_dev=relC,
                   **{"pass": abs(relC) <= 0.20})
    Dmax = max(r["D"] for r in F["rows"])
    v["P6"] = dict(D_values=[r["D"] for r in F["rows"]], D_max=Dmax, b=F.get("b"),
                   **{"pass": Dmax < 0.5 or (F.get("b") is not None and F["b"] < 0.15)})
    if "b" in B:
        loc = B["local_slopes"]
        v["P7"] = dict(b=B["b"], b_err=B["b_err"], band=[0.70, 1.05], in_band=band(B, 0.70, 1.05),
                       local_first=loc[0], local_last=loc[-1], falling=loc[-1] < loc[0])
        v["P7"]["pass"] = v["P7"]["in_band"] and v["P7"]["falling"]
    else:
        v["P7"] = dict(**{"pass": False}, note="exponent undefined")
    DG = G["rows"][-1]["D"]
    if DG >= 1.0 and "b" in G and "b" in C:
        v["P8"] = dict(D_2048=DG, b=G["b"], b_err=G["b_err"], b_C=C["b"], diff=G["b"] - C["b"],
                       discriminating=True, **{"pass": G["b"] >= 0.75 and G["b"] - C["b"] >= 0.20})
    else:
        v["P8"] = dict(D_2048=DG, b=G.get("b"), discriminating=False, **{"pass": None},
                       note="precondition D(2048) >= 1.0 not met: not discriminating (registered reading)")
    i1 = [abs(r["D"] - r["I1_lnPratio"]) for k in res for r in res[k]["rows"] if r["D"] > 0]
    v["I1_identity_max_abs_diff"] = max(i1) if i1 else None
    v["I2"] = dict(beta=lastA["beta"], beta_t_MF=BETA_T_MF_Q20, rel=lastA["beta"] / BETA_T_MF_Q20 - 1,
                   ok=abs(lastA["beta"] / BETA_T_MF_Q20 - 1) <= 0.02)
    # I4 (Amendment B): a prediction is artifact-suspect if any (system, size) it
    # reads has a sparse bin strictly inside the widest hull edge
    v["I4_suspect_rows"] = {k: [r["N"] for r in res[k]["rows"] if r["I4_suspect"]] for k in res}
    reads = {"P1": "C", "P2": "E", "P3": "CE", "P4": "A", "P5": "C", "P6": "F", "P7": "B", "P8": "GC", "I2": "A"}
    last_only = {"P5", "I2"}
    for p, systems in reads.items():
        hit = []
        for k in systems:
            rows = res[k]["rows"][-1:] if p in last_only else res[k]["rows"]
            hit += [f"{k}{r['N']}" for r in rows if r["I4_suspect"]]
        v[p]["artifact_suspect"] = hit
    # F (the control) has no intruder by design; its window rule is not about a bitangent
    v["I3_window_rule"] = {k: [r["window_ok"] for r in res[k]["rows"]] for k in res if k != "F"}
    v["I3_all_ok"] = all(all(x) for x in v["I3_window_rule"].values())
    return v


def summarize(res, v):
    for k, r in res.items():
        print(f"{k} q={r['q']} a={r['alpha']}: b={r.get('b', float('nan')):.4f} +/- {r.get('b_err', float('nan')):.4f}"
              f"  local={[round(x, 3) for x in r.get('local_slopes', [])]}")
        for row in r["rows"]:
            print(f"   N={row['N']:5d} D={row['D']:9.4f} +/- {row['D_err']:.4f}  D/N={row['D_per_site']:.5f}"
                  f"  D/W={row['D_over_W']:.4f}  edge=[{row['edge'][0]:.4f},{row['edge'][1]:.4f}]"
                  f"  beta={row['beta']:.4f}  win_ok={row['window_ok']}")
    for k in ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"]:
        print(k, "PASS" if v[k]["pass"] else ("n/d" if v[k]["pass"] is None else "FAIL"),
              {kk: vv for kk, vv in v[k].items() if kk != "pass"})
    print("I1", v["I1_identity_max_abs_diff"], "I2", v["I2"], "I3", v["I3_all_ok"])
    print("I4 sparse bins inside the widest edge (system: sizes):", v["I4_suspect_rows"])


# ---------------------------------------------------------------------------
# dry run: tiny unregistered sizes, scratch directory, never written to HERE
# ---------------------------------------------------------------------------

def sd_top(sd):
    return sd["window"][1]


def dry():
    sys_dry = {k: dict(sd, Ns=[96, 160, 192]) for k, sd in SYSTEMS.items()}
    for k in "BCEF":                             # bottom >= 2.9 energy units above the ground state
        sys_dry[k]["window"] = (-0.5 + 2.9 / 96, sd_top(SYSTEMS[k]))
    sys_dry["A"]["window"] = (-0.440, None)      # near mean field: keep clear of the lumpy bottom
    with tempfile.TemporaryDirectory() as raw:
        run_all(sys_dry, raw)
        aborts = [f for f in os.listdir(raw) if f.endswith(".abort")]
        if aborts:
            print("aborts in dry run:", aborts)
            return
        res = analyze(raw, sys_dry)
        v = verdict(res)
        print("dry run: analysis and verdict code paths executed; numbers are not results")
        print("I1 max |D - lnPratio| =", v["I1_identity_max_abs_diff"])


def main():
    t0 = time.time()
    if "--dry" in sys.argv:
        dry()
        return
    if "--skip" in sys.argv:
        skip = set(sys.argv[sys.argv.index("--skip") + 1].split(","))
        run_all({k: v for k, v in SYSTEMS.items() if k not in skip}, RAW)
        print(f"skipped {sorted(skip)}; nothing analysed", flush=True)
        return
    if "--analyze" not in sys.argv:
        run_all(SYSTEMS, RAW)
    aborts = sorted(f for f in os.listdir(RAW) if f.endswith(".abort"))
    if aborts:
        print("ABORTED JOBS (amendment needed, see PREREGISTRATION.md section 1):", aborts)
        return
    res = analyze(RAW, SYSTEMS)
    v = verdict(res)
    summarize(res, v)
    with open(os.path.join(HERE, "verdict.json"), "w") as f:
        json.dump(dict(results=res, verdict=v, settings=dict(lnf_final=LNF_FINAL, de_total=DE_TOTAL,
                                                              bins_per_system={k: sd.get("bins", DE_TOTAL)
                                                                               for k, sd in SYSTEMS.items()},
                                                              seeds=SEEDS),
                       runtime_s=round(time.time() - t0)), f, indent=1)


if __name__ == "__main__":
    main()
