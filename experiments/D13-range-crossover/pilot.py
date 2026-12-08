"""
D13 pilots -- run BEFORE the pre-registration, at sizes excluded from every
fit, to place the energy windows and to time the code.  Reports only what
window placement needs: the endpoints and slope of the hull's widest edge (the
bitangent, if there is an intruder), the visited bins, and the run time.  It
never computes the order-0 defect.

Run: python3 pilot.py [N] [name ...]
     (default N = 192 and every pilot; writes pilot_N<N>.json)
Round 1 ran every pilot at N = 192.  alpha = 0.5 could not finish there: its
window bottom (-0.485) reached the lumpy levels a few flipped spins above the
ground state, where near-mean-field couplings leave whole bins empty.  Round 2a
ran it alone at N = 320 with the bottom raised to -0.470 and was stopped: 8 of
294 bins, all above e = -0.0225, were never visited.  Near mean field almost no
states lie above e* = -1/(2q), the beta = 0 mean energy (Kac normalization
makes it exact), so a window top at -0.010 contains empty bins.  Round 2b put
the window top one bin above e*.  That is enough: the disordered hull vertex
has ds/de = beta_t > 0, so it lies below e*.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DE_TOTAL = 0.5            # bin width in total energy E (so de = 0.5 / N)
PILOTS = {                # name: (q, alpha, elo, ehi) -- deliberately wide
    "q20_a0.5":  (20, 0.5, -0.485, -0.010),      # round 1 (N = 192): did not finish
    "q20_a0.5_r2": (20, 0.5, -0.470, -0.010),    # round 2a (N = 320): stopped, top bins empty
    "q20_a0.5_r2b": (20, 0.5, -0.470, None),     # round 2b (N = 320): top = e* + one bin
    "q20_a1.25": (20, 1.25, -0.485, -0.010),
    "q20_a1.5":  (20, 1.5, -0.485, -0.010),
    "q20_a1.75": (20, 1.75, -0.485, -0.010),
    "q20_a3.0":  (20, 3.0, -0.485, -0.010),
    "q3_a1.5":   (3, 1.5, -0.420, -0.120),
}


def concave_hull_vertices(e, s):
    """Indices of the upper concave envelope (D10's monotone chain)."""
    order = np.argsort(e)
    ex, sx = e[order], s[order]
    hull = []
    for i in range(len(ex)):
        while len(hull) >= 2:
            a, b = hull[-2], hull[-1]
            cross = ((ex[b] - ex[a]) * (sx[i] - sx[a]) - (sx[b] - sx[a]) * (ex[i] - ex[a]))
            if cross >= 0:
                hull.pop()
            else:
                break
        hull.append(i)
    return ex[hull], sx[hull]


def run(name, N, tmp):
    q, a, lo, hi = PILOTS[name]
    if hi is None:                       # one bin above e* = -1/(2q)
        hi = -1.0 / (2 * q) + DE_TOTAL / N
    nbin = int(round((hi - lo) * N / DE_TOTAL))
    out = os.path.join(tmp, name)
    t0 = time.time()
    env = dict(os.environ, WL_MAXTRIALS="3e10")
    p = subprocess.run([os.path.join(HERE, "wl"), str(q), str(N), str(a), str(lo), str(hi),
                        str(nbin), "1", "1e-6", out], env=env, capture_output=True, text=True)
    dt = time.time() - t0
    if p.returncode != 0:
        return name, dict(ok=False, stderr=p.stderr.strip(), seconds=dt)
    r = np.loadtxt(out)
    vis = r[:, 3] > 0
    e, lng = r[vis, 1], r[vis, 2]
    hx, hy = concave_hull_vertices(e, lng / N)
    w = np.diff(hx)
    k = int(np.argmax(w))
    return name, dict(ok=True, q=q, alpha=a, window=[lo, hi], nbin=nbin, visited=int(vis.sum()),
                      widest_edge=[float(hx[k]), float(hx[k + 1])],
                      widest_edge_bins=int(round(w[k] / ((hi - lo) / nbin))),
                      bitangent_slope=float((hy[k + 1] - hy[k]) / (hx[k + 1] - hx[k])),
                      seconds=round(dt, 1))


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 192
    names = sys.argv[2:] or [n for n in PILOTS if "_r2" not in n]
    subprocess.run(["gcc", "-O3", "-march=native", "-o", os.path.join(HERE, "wl"),
                    os.path.join(HERE, "wl.c"), "-lm"], check=True)
    path = os.path.join(HERE, f"pilot_N{N}.json")
    res = json.load(open(path))["pilots"] if os.path.exists(path) else {}
    with tempfile.TemporaryDirectory() as tmp, ThreadPoolExecutor(os.cpu_count()) as ex:
        for name, r in ex.map(lambda n: run(n, N, tmp), names):
            res[name] = r
            print(name, r, flush=True)
    with open(path, "w") as f:
        json.dump(dict(N=N, de_total=DE_TOTAL, lnf_final=1e-6, seed=1, pilots=res), f, indent=1)


if __name__ == "__main__":
    main()
