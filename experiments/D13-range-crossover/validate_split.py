"""
Code check for wl.c's two-width bins (D13 Amendment B): binned Wang-Landau
ln Omega against exact enumeration on rings small enough to enumerate.

enum.c bins uniformly at the fine width.  Its low part is summed in groups of
k = 2 fine bins (logsumexp), which gives exactly the layout wl.c uses under
WL_SPLIT="esplit nlow": nlow bins of twice the width below esplit, then the fine
bins above it.  Empty bins are passed to wl.c as a mask, as in validate.py.  The
cases include alpha = 0.5 (system A's range) and the full band.  Carries no
evidential weight for D13.
Run: python3 validate_split.py   (~1 min; writes validation_split.json)
"""
import json
import os
import subprocess
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
K = 2
CASES = [  # q, N, alpha, elo, ehi, fine bins, fine bins below the split
    (4, 10, 0.5, -0.5001, 0.0001, 40, 20),
    (3, 12, 1.5, -0.5001, 0.0001, 48, 24),
    (20, 5, 0.5, -0.5001, 0.0001, 20, 10),
    (3, 13, 0.5, -0.40, -0.10, 36, 12),           # mid-band window
]


def lse(x):
    x = x[np.isfinite(x)]
    if len(x) == 0:
        return np.nan
    m = x.max()
    return m + np.log(np.exp(x - m).sum())


def main():
    subprocess.run(["gcc", "-O3", "-march=native", "-o", os.path.join(HERE, "enum"),
                    os.path.join(HERE, "enum.c"), "-lm"], check=True)
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        procs = []
        for q, N, a, lo, hi, nf, nf_low in CASES:
            tag = f"q{q}_N{N}_a{a}_w{lo}:{hi}_split{nf_low}"
            e = os.path.join(tmp, "e_" + tag)
            subprocess.run([os.path.join(HERE, "enum"), str(q), str(N), str(a), str(lo), str(hi),
                            str(nf), e], check=True)
            ex = np.loadtxt(e)
            lnf = np.where(ex[:, 3] > 0, ex[:, 2], np.nan)
            low = [lse(lnf[i:i + K]) for i in range(0, nf_low, K)]
            want_ln = np.array(low + list(lnf[nf_low:]))
            want = np.isfinite(want_ln)
            nlow, nbin = nf_low // K, nf_low // K + (nf - nf_low)
            esplit = lo + nf_low * (hi - lo) / nf
            mask = os.path.join(tmp, "m_" + tag)
            np.savetxt(mask, want.astype(int), fmt="%d")
            w = os.path.join(tmp, "w_" + tag)
            env = dict(os.environ, WL_SPLIT=f"{esplit!r} {nlow}")
            procs.append((tag, want_ln, want, w, subprocess.Popen(
                [os.path.join(HERE, "wl"), str(q), str(N), str(a), str(lo), str(hi), str(nbin),
                 "1", "1e-6", w, mask], env=env)))
        for tag, want_ln, want, w, p in procs:
            assert p.wait() == 0, tag
            wv = np.loadtxt(w)
            got = wv[:, 3] > 0
            E, W = want_ln[want], wv[want, 2]
            dev = (W - W.mean()) - (E - E.mean())
            out[tag] = dict(bins=int(len(want)), populated=int(want.sum()),
                            bins_match=bool(np.array_equal(want, got)),
                            max_abs_err=float(np.abs(dev).max()),
                            rms_err=float(np.sqrt((dev ** 2).mean())))
            print(tag, out[tag])
    out["all_pass"] = all(v["bins_match"] and v["max_abs_err"] <= 0.05 for v in out.values())
    print("all_pass", out["all_pass"])
    with open(os.path.join(HERE, "validation_split.json"), "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
