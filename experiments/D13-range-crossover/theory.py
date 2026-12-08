"""
D13 theory -- everything the pre-registration predicts, computed before any
D13 defect exists.  Exact or closed form; no sampling.  Writes theory.json.

  T1  Continuum mean-field Potts: s(e) = max entropy at fixed e = -(1/2) sum x_c^2.
      Stationarity forces at most two distinct x values (k colours at a, q-k at b),
      so the maximum is over q-1 one-parameter branches.  Gives the homogeneous
      barrier g (max of s_hat - s per site), beta_t, m_t, and the wall prefactor
      kappa = beta_t * (q-1) m_t^2 / (2q).
  T2  D10's mean-field q=3 defect re-examined.  D10 groups exact levels by the
      integer key sum n_c^2.  The maximum it reports sits at e = -1/4 exactly,
      a level only the three permutations of (0, N/2, N/2) reach.  Compares that
      with the continuum value from T1.
  T3  The exact wall sum W(N; alpha): the coupling between the two halves of the
      ring, for the coupling table wl.c uses (chord distance, Kac-normalized).
      O(N) formula, checked against the brute-force double sum.
  T4  Two-branch predictions at the registered sizes:
      D(N) ~ min(g N, kappa W(N)), and the spread of the effective exponent under
      a log correction c_ln ln N (c_ln in [-1, 0]) and a constant c0 in [-3, 3].

Run: python3 theory.py   (~10 s)
"""
import json
import os
from math import lgamma

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def concave_hull(e, s):
    """D10's monotone-chain upper concave envelope, copied verbatim."""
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
    return out


# ---------------------------------------------------------------- T1
def mf_continuum(q, n=400001, ngrid=200001):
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
        e, s = e[o], s[o]
        inr = (grid >= e[0]) & (grid <= e[-1])
        best[inr] = np.maximum(best[inr], np.interp(grid[inr], e, s))
    ok = np.isfinite(best)
    return grid[ok], best[ok]


def T1(qs=(3, 10, 20, 50)):
    out = {}
    for q in qs:
        e, s = mf_continuum(q)
        h = concave_hull(e, s)
        gap = h - s
        i = int(np.argmax(gap))
        slope = float((h[i + 5] - h[i - 5]) / (e[i + 5] - e[i - 5]))
        beta_t = 2 * (q - 1) * np.log(q - 1) / (q - 2)
        m_t = (q - 2) / (q - 1)
        kappa = beta_t * (q - 1) * m_t ** 2 / (2 * q)
        out[q] = dict(g=float(gap[i]), e_at_max=float(e[i]), hull_slope=slope,
                      beta_t_exact=float(beta_t), m_t=float(m_t), kappa=float(kappa))
    return out


# ---------------------------------------------------------------- T2
def T2(sizes=(64, 256, 1024)):
    out = {}
    for N in sizes:
        lg = [lgamma(k + 1.0) for k in range(N + 1)]
        sols = [(a, b, N - a - b) for a in range(N + 1) for b in range(N + 1 - a)
                if a * a + b * b + (N - a - b) ** 2 == N * N // 2]
        s_best = max((lgamma(N + 1) - sum(lg[k] for k in t)) / N for t in sols)
        out[N] = dict(compositions_at_e_minus_quarter=len(sols),
                      entropy_there=float(s_best))
    return dict(levels=out,
                d10_reported_defect_per_site_N1024=0.1722778043291988,
                continuum_defect_per_site=T1((3,))[3]["g"],
                note="D10's maximum is the sparse level e = -1/4 (entropy ~ ln 2) under a hull "
                     "drawn through well-populated neighbours (entropy ~ 0.87); the "
                     "thermodynamic gap is the continuum value.")


# ---------------------------------------------------------------- T3
def J_table(N, alpha):
    r = np.arange(1, N)
    J = ((N / np.pi) * np.sin(np.pi * r / N)) ** (-alpha)
    return np.r_[0.0, J / J.sum()]


def W(N, alpha):
    J = J_table(N, alpha)
    h = N // 2
    d = np.arange(1, N)
    cnt = np.minimum(h - 1, N - 1 - d) - np.maximum(0, h - d) + 1
    return float((J[d] * np.clip(cnt, 0, None)).sum())


def W_brute(N, alpha):
    J = J_table(N, alpha)
    h = N // 2
    i = np.arange(h)[:, None]
    j = np.arange(h, N)[None, :]
    return float(J[(j - i) % N].sum())


def bfit(Ns, ys):
    return float(np.polyfit(np.log(Ns), np.log(ys), 1)[0])


# ---------------------------------------------------------------- T4
LEGS = {  # name: (q, alpha, registered sizes) -- must match PREREGISTRATION.md
    "q20_a0.5": (20, 0.5, [256, 512, 1024, 2048]),
    "q20_a1.25": (20, 1.25, [128, 256, 512, 1024]),
    "q20_a1.5": (20, 1.5, [128, 256, 512, 1024, 2048]),
    "q20_a1.75": (20, 1.75, [128, 256, 512, 1024, 2048]),
    "q20_a3.0": (20, 3.0, [128, 256, 512, 1024]),
    "q3_a1.5": (3, 1.5, [128, 256, 512, 1024, 2048]),
}


def asymptotic_b(alpha, d=1):
    return float(min(1.0, max((d - 1) / d, (2 * d - alpha) / d)))


def T4(mf):
    out = {}
    for name, (q, a, Ns) in LEGS.items():
        Ns = np.array(Ns)
        w = np.array([W(int(N), a) for N in Ns])
        g, kap = mf[q]["g"], mf[q]["kappa"]
        two = np.minimum(g * Ns, kap * w)
        spread = []
        for c_ln in (-1.0, -0.5, 0.0):
            for c0 in (-3.0, 0.0, 3.0):
                D = two + c_ln * np.log(Ns) + c0
                if np.all(D > 0):
                    spread.append(bfit(Ns, D))
        NN = np.unique(np.round(np.logspace(1, 6.5, 300)).astype(int))
        NN = NN[NN % 2 == 0]
        cross = next((int(N) for N in NN if kap * W(int(N), a) < g * N), None) if a > 1 else None
        out[name] = dict(q=q, alpha=a, sizes=Ns.tolist(), W=w.tolist(),
                         b_W=bfit(Ns, w), b_asymptotic=asymptotic_b(a),
                         two_branch_mf=dict(gN=(g * Ns).tolist(), kappaW=(kap * w).tolist(),
                                            b_eff=bfit(Ns, two),
                                            local=(np.diff(np.log(two)) / np.diff(np.log(Ns))).tolist(),
                                            crossover_N=cross),
                         b_eff_spread_under_corrections=[min(spread), max(spread)] if spread else None)
    return out


def T4_line(mf, a1=1.5, a2=1.75):
    """b(a1) - b(a2) for q = 20 with the *same* correction applied to both legs."""
    q = 20
    g, kap = mf[q]["g"], mf[q]["kappa"]
    Ns = np.array(LEGS["q20_a1.5"][2])
    w1 = np.array([W(int(N), a1) for N in Ns])
    w2 = np.array([W(int(N), a2) for N in Ns])
    diffs = []
    for c_ln in (-1.0, -0.5, 0.0):
        for c0 in (-3.0, 0.0, 3.0):
            D1 = np.minimum(g * Ns, kap * w1) + c_ln * np.log(Ns) + c0
            D2 = np.minimum(g * Ns, kap * w2) + c_ln * np.log(Ns) + c0
            diffs.append(bfit(Ns, D1) - bfit(Ns, D2))
    return dict(b_W_difference=bfit(Ns, w1) - bfit(Ns, w2), asymptotic_difference=a2 - a1,
                spread_under_paired_corrections=[min(diffs), max(diffs)])


def main():
    for N, a in [(64, 1.5), (100, 0.5), (128, 3.0), (96, 1.25)]:
        assert abs(W(N, a) - W_brute(N, a)) < 1e-12
    mf = T1()
    res = dict(T1_mean_field=mf, T2_d10_recheck=T2(), T4_predictions=T4(mf), T4_line=T4_line(mf))
    for k, v in res.items():
        print(k, json.dumps(v, indent=1)[:3000])
    with open(os.path.join(HERE, "theory.json"), "w") as f:
        json.dump(res, f, indent=1)


if __name__ == "__main__":
    main()
