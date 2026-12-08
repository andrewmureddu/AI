# 2026-12-08 — D10 leg B's mean-field magnitudes were a sparse-level artifact

**Worked on:** [D10](../questions/UNKNOWN-LAWS.md#d10--is-there-a-floor-0-and-is-it-a-composition-law)
leg B. The problem was found while registering
[D13](../questions/UNKNOWN-LAWS.md#d13--does-the-order-0-exponent-interpolate-with-range-and-what-is-the-091)
([pre-registration §0](../experiments/D13-range-crossover/PREREGISTRATION.md)).
**Change:** D10's B1 and B3 are withdrawn as measurements. B4's fraction drops from
68.6% to 14.2%. Corrections are added to D10's README, its derivation, the
register, D12's README and `SYNTHESIS.md`. The original text is kept in each.

## What I did

D13's two-branch bound predicts the mean-field defect per site from the continuum
entropy. Checking it against D10's mean-field q = 3 number (0.1723 per site at
N = 1024) gave a factor of 150, so I went back to D10's data.
[`recheck_leg_B.py`](../experiments/D10-composition-lens/recheck_leg_B.py) imports
D10's own `run.py` unchanged and computes three things:

- **R1.** How many compositions reach D10's maximum.
- **R2.** The continuum entropy (D10's s(e) as N → ∞).
- **R3.** D10's exact data coarse-grained into bins of width 1, 2 and 4 /N.

Everything is exact or closed form, with no sampling. It runs in about a minute.

## What I found

- **R1.** D10's maximum sits at e = −1/4 exactly. D10 groups levels by the integer
  key Σ n_c², and only the three permutations of (0, N/2, N/2) reach that key, at
  entropy 0.657 → 0.690 per site (→ ln 2). Its neighbours sit near 0.87, and the
  hull goes through them. That gap, constant in N, *is* D10's 0.16–0.17 per site,
  and its constancy is the slope 1.0252.
- **R2.** The thermodynamic gap is **0.00113 per site** at e = −3/16, on the
  bitangent interval **[−1/4, −1/6]**, with c < 0 on **[−0.2141, −0.1668] = 14.2%**
  of e. It is positive and extensive, so exponent 1 holds asymptotically.
- **R3.** At D10's sizes, binned exact data give D = 0.1–2.2 nats and slopes
  **0.58 / 0.66 / 0.97** for the three bin widths. The exponent is not measured
  at N ≤ 1024.
- **Controls.** The q=2 continuum entropy is concave, since β = 2·artanh m / m
  falls as e rises. So the control's exact zero is real, and the killed hypothesis
  stays killed. The 1-D chain is untouched.

## Decisions / level changes (with reasons)

- **What stands:** "Φ\* is the hull, not s" for long-range first-order (it needs
  only a positive gap), the q=2 control, and "long range opens it; first order
  realizes it". D10's novelty level (N1) does not change, because it never rested
  on these magnitudes.
- **What goes:** N^1.0252 as a *measurement*, the interval [−0.4981, −0.1667], and
  68.6%. B1 also claimed agreement with Ispolatov & Cohen 2001, and that claim
  needs re-reading against the paper. I could not re-read it in this session.
- **D12's sentence was wrong.** "D10's own models have no lumps, so D10's numbers
  stand" fails for leg B, because the multinomial has an interior lump. D12's
  intruder clause handles band-edge lumps only. Interior sparse levels need binning
  (D13 bins at width ½ in total energy) or the continuum limit.
- **Process lesson.** D10, D12 and this check share one failure: exact level
  counts that are sparse in some places, under a hull drawn through dense ones. An
  exact-enumeration defect should be reported next to its binned and continuum
  versions, so a sparse level shows up as a disagreement between them.

## Next

The D13 production run (registered before this correction was propagated) is in
progress. Its system A, at q=20 and α = 0.5, tests the mean-field magnitude
directly (P4: D/N within 10% of the continuum 0.16787 for q = 20).
