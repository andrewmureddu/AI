"""
Code check for wl.c: binned Wang-Landau ln Omega against exact enumeration
(enum.c) on rings small enough to enumerate, at the production setting
ln f_final = 1e-6, across the alpha values D13 uses.  Bins that the
enumeration finds empty are passed to wl.c as a mask (at these sizes the
levels are sparse).  Five windows span the whole band, ground state included;
one is a mid-band window.  The full-band edges sit 1e-4 beyond the exactly
reachable extremes (e = -1/2 all-equal, e = 0 all-distinct), so no state lies
on an edge.  Carries no evidential weight for D13.

Run: python3 validate.py    (~1 min; writes validation.json)
"""
import json
import os
import subprocess
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = [  # q, N, alpha, elo, ehi, nbin
    (3, 12, 1.5, -0.5001, 0.0001, 48),
    (3, 13, 1.25, -0.5001, 0.0001, 52),
    (4, 10, 0.5, -0.5001, 0.0001, 40),
    (5, 9, 3.0, -0.5001, 0.0001, 36),
    (20, 5, 1.75, -0.5001, 0.0001, 20),
    (3, 12, 1.5, -0.40, -0.10, 36),          # mid-band window, both edges interior
]


def build():
    for src in ("wl", "enum"):
        subprocess.run(["gcc", "-O3", "-march=native", "-o", os.path.join(HERE, src),
                        os.path.join(HERE, src + ".c"), "-lm"], check=True)


def main():
    build()
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        procs = []
        for q, N, a, lo, hi, nb in CASES:
            tag = f"q{q}_N{N}_a{a}_w{lo}:{hi}"
            e = os.path.join(tmp, "e_" + tag)
            subprocess.run([os.path.join(HERE, "enum"), str(q), str(N), str(a), str(lo), str(hi),
                            str(nb), e], check=True)
            ex = np.loadtxt(e)
            mask = os.path.join(tmp, "m_" + tag)
            np.savetxt(mask, (ex[:, 3] > 0).astype(int), fmt="%d")
            w = os.path.join(tmp, "w_" + tag)
            procs.append((tag, ex, w, subprocess.Popen(
                [os.path.join(HERE, "wl"), str(q), str(N), str(a), str(lo), str(hi), str(nb),
                 "1", "1e-6", w, mask])))
        for tag, ex, w, p in procs:
            assert p.wait() == 0, tag
            wv = np.loadtxt(w)
            want = ex[:, 3] > 0
            got = wv[:, 3] > 0
            E, W = ex[want, 2], wv[want, 2]
            dev = (W - W.mean()) - (E - E.mean())
            out[tag] = dict(bins=int(len(want)), populated=int(want.sum()),
                            bins_match=bool(np.array_equal(want, got)),
                            max_abs_err=float(np.abs(dev).max()),
                            rms_err=float(np.sqrt((dev ** 2).mean())))
            print(tag, out[tag])
    with open(os.path.join(HERE, "validation.json"), "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
