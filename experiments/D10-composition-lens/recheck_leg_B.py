"""
D10 leg B, rechecked (2026-12-08).  Found while registering D13
(experiments/D13-range-crossover/PREREGISTRATION.md section 0).

D10's mean-field q=3 numbers -- defect 0.1723 per site at N = 1024, slope
1.0252, non-concave on [-0.4981, -0.1667], c < 0 over 68.6% of e -- come from
exact levels grouped by the integer key sum_c n_c^2.  Some keys are reached by
very few compositions.  The maximum D10 reports sits at e = -1/4 exactly, which
only the three permutations of (0, N/2, N/2) reach, under a hull drawn through
well-populated neighbours.  This script computes:

  R1  how many compositions reach e = -1/4, and their entropy;
  R2  the continuum mean-field entropy (the N -> infinity limit of D10's own
      s(e)): maximum gap, non-concave interval, fraction of e with c < 0;
  R3  D10's exact data coarse-grained into energy bins of width w/N
      (w = 1, 2, 4): defect per site and fitted slope at D10's sizes.

Exact or closed form; no sampling.  Run: python3 recheck_leg_B.py  (~1 min;
writes recheck_leg_B.json).  Imports D10's own run.py for its entropy, hull and
specific-heat functions, unchanged.
"""
import importlib.util
import json
import os
from math import lgamma

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("d10", os.path.join(HERE, "run.py"))
d10 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d10)
SIZES = [64, 128, 256, 512, 1024]


def R1():
    out = {}
    for N in SIZES:
        lg = [lgamma(k + 1.0) for k in range(N + 1)]
        sols = [(a, b, N - a - b) for a in range(N + 1) for b in range(N + 1 - a)
                if a * a + b * b + (N - a - b) ** 2 == N * N // 2]
        out[N] = dict(compositions=len(sols),
                      entropy_per_site=max((lgamma(N + 1) - sum(lg[k] for k in t)) / N for t in sols))
    return out


def mf_continuum(q, n=400001, ngrid=200001):
    """max entropy at fixed e = -(1/2) sum x_c^2; stationarity allows at most two
    distinct x values, so the max is over q-1 one-parameter branches."""
    grid = np.linspace(-0.5 + 1e-7, -1 / (2 * q) - 1e-12, ngrid)
    best = np.full(ngrid, -np.inf)
    for k in range(1, q):
        a = np.linspace(1.0 / q, 1.0 / k, n)[1:-1]
        b = (1 - k * a) / (q - k)
        ok = b > 1e-300
        a, b = a[ok], b[ok]
        s = -(k * a * np.log(a) + (q - k) * b * np.log(b))
        e = -0.5 * (k * a * a + (q - k) * b * b)
        o = np.argsort(e)
        inr = (grid >= e[o][0]) & (grid <= e[o][-1])
        best[inr] = np.maximum(best[inr], np.interp(grid[inr], e[o], s[o]))
    ok = np.isfinite(best)
    return grid[ok], best[ok]


def R2():
    e, s = mf_continuum(3)
    gap = d10.concave_hull(e, s) - s
    nz = gap > 1e-9
    de = e[1] - e[0]
    s2 = np.gradient(np.gradient(s, de), de)
    inner = (e > e[0] + 1e-4) & (e < e[-1] - 1e-4)
    conv = (s2 > 0) & inner
    return dict(max_gap_per_site=float(gap.max()), e_at_max=float(e[np.argmax(gap)]),
                nonconcave_interval=[float(e[nz].min()), float(e[nz].max())],
                negative_c_interval=[float(e[conv].min()), float(e[conv].max())],
                negative_c_fraction_of_e=float(conv.sum() / inner.sum()))


def binned(e, s, N, width):
    lnW = N * s
    b = np.floor((e - e.min()) * N / width).astype(np.int64)
    order = np.argsort(b, kind="stable")
    bb, ee, ww = b[order], e[order], lnW[order]
    starts = np.flatnonzero(np.r_[True, bb[1:] != bb[:-1]])
    wmax = np.maximum.reduceat(ww, starts)
    p = np.exp(ww - np.repeat(wmax, np.diff(np.r_[starts, len(bb)])))
    tot = np.add.reduceat(p, starts)
    return np.add.reduceat(p * ee, starts) / tot, (wmax + np.log(tot)) / N


def R3():
    out = {}
    for width in (1.0, 2.0, 4.0):
        Ds = []
        for N in SIZES:
            e, s = d10.mf_potts_entropy(N, 3)
            eb, sb = binned(e, s, N, width)
            Ds.append(float(N * np.max(d10.concave_hull(eb, sb) - sb)))
        out[f"width_{width:g}_over_N"] = dict(D=Ds, D_per_site_N1024=Ds[-1] / SIZES[-1],
                                              slope=float(np.polyfit(np.log(SIZES), np.log(Ds), 1)[0]))
    return out


def main():
    res = dict(R1_sparse_level_e_minus_quarter=R1(), R2_continuum=R2(), R3_coarse_grained_exact=R3(),
               d10_reported=dict(defect_per_site_N1024=0.1722778043291988, slope=1.0251540642082722,
                                 nonconcave_interval=[-0.4981, -0.1667], negative_c_fraction=0.686))
    print(json.dumps(res, indent=1))
    with open(os.path.join(HERE, "recheck_leg_B.json"), "w") as f:
        json.dump(res, f, indent=1)


if __name__ == "__main__":
    main()
