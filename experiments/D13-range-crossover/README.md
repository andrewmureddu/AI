# D13 — the order-0 exponent across interaction range: the slope is right, the level is not

*2026-12-13, from runs finished 2026-12-09. Works
[D13](../../questions/UNKNOWN-LAWS.md#d13--does-the-order-0-exponent-interpolate-with-range-and-what-is-the-091),
the range question that [D10](../D10-composition-lens/) left untouched and the
*Next* line of [D12](../D12-surface-defect/). Pre-registration:
[`PREREGISTRATION.md`](./PREREGISTRATION.md), committed before any production run.
It carries three amendments: A (checkpointing) and B/B.1 (system A's bins), both
before any defect was computed, and C (a registered window rerun) after the first
analysis. Numbers: [`verdict.json`](./verdict.json); the first-pass verdict, before
Amendment C's rerun, is kept as [`verdict_pass1.json`](./verdict_pass1.json).*

**Result: 5 of the 7 predictions that could decide pass. The core one, P1, fails,
and so does the mechanism check, P5.** On a ring of q = 20 Potts spins with
couplings ∝ r^−α, the order-0 defect's exponent does fall with range:

| α | 0.5 | 1.25 | 1.5 | 1.75 | 3.0 |
|---|--:|--:|--:|--:|--:|
| **b, measured** | **0.985** | **0.869** | **0.682** | **0.495** | none (D < 0.31) |
| b, wall sum W(N) at these sizes | 0.980 | 0.688 | 0.502 | 0.308 | 0 |

The registered test of "the exponent is a continuous function of range, b = 2 − α"
was P1 ∧ P2 ∧ P3 ∧ P6. **P1 failed**: at α = 1.5, b = **0.682 ± 0.001** against a
band of [0.42, 0.66]. So that claim is **not established**. **P5 failed** too:
at N = 2048 the defect is **21.2%** below the wall-energy estimate, against a
20% tolerance.

**What did pass.**
- **The mean-field plateau has a measured magnitude.** At α = 0.5, D/N =
  **0.16875** at N = 2048 against the continuum mean-field barrier **0.16787**
  (+0.5%), with b = 0.985. This is the first mean-field order-0 magnitude since
  D10's was voided as a sparse-level artifact
  ([pre-registration §0](./PREREGISTRATION.md)).
- **The slope between α = 1.5 and 1.75 is the wall sum's:** 0.187 ± 0.015
  against 0.194 (P3).
- **The short-range control has no intruder** (P6).
- **B's local slope falls with size** (P7, a weak leg, declared weak).

**The qualifier that matters.** C and E both sit about **0.18 above** the wall-sum
exponent (+0.180 and +0.187). P2 and P3 pass because E's band reached 0.52 and
because the two offsets are equal, not because either exponent is the wall sum's.
The measured line has the predicted slope and sits 0.18 too high at these sizes.
The P1 and P5 failures are one observation read twice: D/W is still rising at
N = 2048 (§3). Whether it levels off at κ̂ is a reading, not a result.

**P8, Reynal & Diep's 0.91, is not decided.** G's defect is 0.29 at N = 2048,
below the registered precondition D ≥ 1, so the leg is recorded as *not
discriminating*.

Run: `python3 validate.py` and `python3 validate_split.py` (code checks against
exact enumeration, minutes), `python3 run.py` (the registered run). Production
took **≈ 15 h of wall-clock time on 4 cores**, in checkpointed 2-hour segments,
counting restarts and system A's two binning false starts. The pre-registration
estimated 1.5–2 h. It scaled cost as N², but the true cost is nearer N³, and at
the largest sizes the registered schedule runs 12–25× past its trial target.
The code is C (`wl.c`, `enum.c`, compiled by the scripts with `gcc`) plus numpy.

---

## 1. Method

**Model.** N Potts spins on a ring, H = −Σ_{i<j} J(r_ij) δ(s_i, s_j), with
J ∝ d(r)^−α, d the chord distance, Kac-normalized so each site's total coupling is
1. The ground state is e = −½ and the β = 0 energy is e\* = −1/(2q) at every α.

**Statistic (registered from the start).** s(e) = ln Ω_bin(e)/N, ŝ its exact upper
concave envelope, and **D = N · max(ŝ − s) over the bins strictly inside the
widest hull edge**: the intruder's depth. This is the definition D12 had to adopt
after its band-edge lumps. b is the least-squares slope of ln D on ln N over the
registered sizes.

**Density of states.** Wang–Landau with the Belardinelli–Pereyra schedule as in
D12, ln f_final = 1e-6, seeds 1–3. Bins are ½ wide in total energy. The exception
is system A, which uses 1.0 below e = −0.20 and ½ above (Amendment B.1, below).
**Validated against exact enumeration**: six rings for uniform bins (max |Δ ln Ω|
≤ **0.025**, every populated bin matched; `validation.json`) and four for the
two-width layout (≤ **0.014**; `validation_split.json`).

**Amendments.**
- **A (before results).** The background job limit killed the first production
  run, so `wl.c` gained exact checkpoint and resume. Output is byte-identical with
  and without kills (`test_checkpoint.json`). Machinery only.
- **B and B.1 (before any A defect).** At α = 0.5 the exact levels on the ordered
  side sit 0.6–0.97 apart. Half-width bins there alternate between levels and
  gaps, a comb (90 sparse bins in a pilot). Uniform 2.0-wide bins fixed the comb
  but trapped the walker near e\*, where β reaches 20. B.1 uses two widths in one
  walk and adds a declared check, **I4** (sparse bins). In unregistered pilots
  the two-width layout had 0 sparse bins.
- **C (after the first analysis).** I3 failed at A, N = 512, so that run was
  repeated on a wider window as §1 requires. Details in §4.

---

## 2. The registered verdict

| | system (α) | registered | measured | |
|---|---|---|---|:--:|
| **P1** | C (1.5) | b ∈ [0.42, 0.66], excluding 0 and 1 by > 3σ | **b = 0.682 ± 0.001** (0 and 1 excluded) | **✗** |
| P2 | E (1.75) | b ∈ [0.22, 0.52], excluding 0 and 1 by > 3σ | b = 0.495 ± 0.015 | ✓ |
| P3 | C − E | difference ∈ [0.10, 0.30], > 0 by 3σ | 0.187 ± 0.015 | ✓ |
| P4 | A (0.5) | b ∈ [0.90, 1.10] **and** D/N(2048) within 10% of g_MF = 0.16787 | b = 0.985 ± 0.001; D/N = 0.16875 (+0.5%) | ✓ (I4 flag: A256) |
| **P5** | C, N = 2048 | D/W within 20% of κ̂ = β̂_t[(x̄²_o + x̄²_d)/2 − 1/q] | **D/W = 2.142 vs κ̂ = 2.719 (−21.2%)** | **✗** |
| P6 | F (3.0) | D < 0.5 at every size, **or** b < 0.15 | D = 0.31, 0.06, 0.02, 0.04; b = −1.05 | ✓ (both arms) |
| P7 | B (1.25) | b ∈ [0.70, 1.05] **and** the last local slope < the first | b = 0.869 ± 0.003; local 0.912 → 0.860 → 0.837 | ✓ (I4 flags: B128, B256) |
| P8 | G (q = 3, 1.5) | b ≥ 0.75 and b(G) − b(C) ≥ 0.20, if D(2048) ≥ 1 | D(2048) = 0.29 | not discriminating |
| I1 | identity | D = ln(P_max/P_min) at the edge's β | ≤ 4.5e-13 | code check |
| I2 | check | A's edge slope within 2% of β_t = 6.2160 | 6.2164 (+0.007%) | ✓ |
| I3 | check | every run satisfies §1's window rules | after Amendment C: all but F, N = 128 (§4) | ✗ at F128 |
| I4 | check | report sparse bins inside the widest edge | A256 (1 bin), B128 (2), B256 (2) | reported |

The error bars are the spread across three seeds divided by √3. They leave out
Wang–Landau's systematic error. P1 misses its band by 0.022, about 30 of these
error bars, so seed noise does not explain the failure.

---

## 3. The two failures

### P1 and P5: system C, α = 1.5

| N | 128 | 256 | 512 | 1024 | 2048 |
|---|--:|--:|--:|--:|--:|
| D | 9.148 | 15.261 | 24.597 | 39.169 | 60.647 |
| ± | 0.021 | 0.092 | 0.191 | 0.400 | 0.108 |
| local slope (to next) | 0.738 | 0.689 | 0.671 | 0.631 | |
| D / W(N) | 1.300 | 1.530 | 1.740 | 1.958 | **2.142** |
| κ̂ (same run) | 2.775 | 2.805 | 2.744 | 2.721 | **2.719** |
| (D/W) / κ̂ | 0.47 | 0.55 | 0.63 | 0.72 | **0.79** |

The registered fit gives **0.682**, 0.022 above the band, so P1 fails. 0 and 1 are
both excluded by hundreds of seed error bars. That part of P1 holds, but P1 was
registered as one prediction and it failed.

P5 compares D/W at N = 2048 with κ̂, the long-distance overlap deficit measured on
the same run. The ratio is 0.79. That is 21.2% low against a 20% tolerance, so P5
fails. κ̂ itself is steady (2.72–2.81) and close to mean field's 2.650.

**What the failures look like.** This is description, not a test.
- D/W rises at every step, by 0.23, 0.21, 0.22, 0.18. D is growing faster than
  W(N) because it is still climbing toward the wall energy, not because the wall
  is the wrong mechanism. The local slope falls at every step, 0.74 → 0.63,
  toward the wall sum's 0.50.
- If D/W does level off at κ̂, both failures shrink together with N. P5 would pass
  first and P1 later. D12's 3-D leg had the same shape: a surface term
  approached from below, with the apparent exponent overshooting.
- Nothing registered tests that reading, and the data do not show D/W levelling
  off. At N = 2048 the increment is still 0.18. A fit over the last three sizes
  would land near 0.65. It is not used, because a post-hoc number cannot rescue a
  registered prediction.
- Against the registered two-branch bound, D sits **below both branches** at every
  size. With mean-field parameters, κW = 18.7 → 75.0 and gN = 21.5 → 344. D is
  0.49 → 0.81 of the slab branch. So min(gN, κW) is an upper bound here, as a cap
  from an available state class should be, but not an estimate at these sizes.
- The pre-registration's §4 has no line for "P1 and P5 both fail, in the same
  direction". Its nearest line, "P5 fails with P1 passing: the mechanism is not
  identified", does not apply.

**What survives, from the registered data alone.**
- The exponent at α = 1.5 is neither 1 (strong long range) nor 0 (short range).
- It falls with α at the wall sum's rate (P3).
- It is not the wall sum's value at N ≤ 2048.

---

## 4. What passed, and what each pass is worth

### P4: the mean-field plateau, now with a magnitude

| N | 256 | 512 | 1024 | 2048 |
|---|--:|--:|--:|--:|
| D | 44.73 | 86.72 | 173.26 | 345.60 |
| D / N | 0.1747 | 0.1694 | 0.1692 | **0.1688** |
| vs g_MF = 0.16787 | +4.1% | +0.9% | +0.8% | **+0.5%** |

D/N approaches the continuum mean-field barrier from above, and the edge slope is
β_t to 0.007% (I2). For α < d the thermodynamics is mean field, and the defect
is that thermodynamics, not number theory. That is what §0 needed after it voided
D10's leg-B magnitude. **I4 flag:** A at N = 256 has one sparse bin inside the
edge, at e = −0.289 with r = −1.01 nats, just past the threshold. The defect
there is 25.7 against a maximum of 44.7 at e = −0.131, so that bin does not set
D. P4 carries the flag as registered.

### P2 and P3: a second point, and the slope

E (α = 1.75): b = 0.495 ± 0.015, inside [0.22, 0.52]. Its local slopes are noisy
(0.59, 0.47, 0.54, 0.37), and so is its seed scatter (per-seed b 0.47–0.52). The
difference b(C) − b(E) = 0.187 ± 0.015 matches the wall sum's 0.194. **Read
together with P1:** both exponents sit 0.18 above the wall sum. P3 confirms the
slope of the line, not its level. E's D/W is further from κ̂ than C's (0.32 → 0.55
of κ̂), which fits the reading in §3 but does not test it.

### P6: the short-range control

F (α = 3, summable coupling): D = 0.31, 0.06, 0.02, 0.04, and the "widest edge"
is a sliver a few bins wide (at N = 512 it is [−0.389, −0.382]). There is no
coexistence and no intruder, as finite walls with free positions predict. Both
arms of P6 pass.

### P7: the crossover near the lower kink (weak leg)

B (α = 1.25): b = 0.869 ± 0.003, inside [0.70, 1.05]. The local slope falls from
0.912 to 0.837. The mean-field two-branch model predicted b_eff = 0.804 and a fall
from 1.0 toward 0.70. A pure wall exponent at these sizes would be 0.688. As
registered, this leg cannot tell the two-branch account from a wall-only one. Its
job was the falling slope, and the slope falls. **I4 flags:** B at N = 128 and 256
each have two sparse bins inside the edge, all on the ordered side near the edge's
left end (e ≈ −0.44 to −0.46), where the defect is about 2 nats against a maximum
of 15–28. B uses the registered ½-wide bins. The comb that forced Amendment B at
α = 0.5 is faintly present at α = 1.25 on the smallest rings.

### P8: not discriminating, as registered

G (q = 3, α = 1.5): D(2048) = 0.29, below the precondition D ≥ 1. The fitted
b = 1.77 ± 0.19 comes from defects of order 0.01–0.3 and means nothing. The
mean-field model expected gN = 2.3 at N = 2048. The measured defect is 8× smaller,
which fits the registered caveat that G's coexistence (width 0.034, slope 3.20) is
far from mean field's (0.083, 2.77). **Reynal & Diep's 0.91 is untouched.**

---

## 5. Code checks

- **I1:** D equals ln(P_max/P_min) at the edge's slope to ≤ 4.5e-13 for every
  system and size. For the registered definition this is an identity. D12's I1
  failures came from a max over every level, which D13 does not use.
- **I2:** 6.2164 against 6.2160.
- **I3, first pass:** A at N = 512 failed the bottom margin: the edge started at
  e = −0.46445, 0.00488 above a bottom of −0.46934, against the required 0.00891.
  Amendment C fixed the rerun rule first, then lowered the bottom to −0.47910. The
  edge **did not move**, D(512) went from 87.62 to 86.72 (1.9 combined error bars),
  b(A) from 0.9833 to 0.9848, and no verdict changed.
- **I3 at F, N = 128 stands failed.** The edge starts 0.00586 above the bottom
  against 0.00914. The driver leaves F out of I3, with a comment written before
  production, but §1 has no such exception. That exclusion is disclosed in
  Amendment C rather than relied on. F's bottom is already at the bottom rule's
  floor, so no wider window is allowed. P6 passes on both arms regardless.
- **I4:** three rows flagged (§4). None of the flagged bins is near a defect
  maximum.
- **Cost.** The largest jobs were A at N = 2048: 3.5–4 h each, run three at a
  time. They ran 22–25× past the 1/t trial target and ended at ln f ≈ 4 × 10⁻⁸,
  because the registered initial phase halves ln f until it meets the 1/t
  switch. The small sizes stop at the target. The pre-registration's cost
  estimate was off by almost an order of magnitude (see the top of this page).

---

## 6. What this does and does not establish

- **Established, at these sizes:**
  - The order-0 exponent on the 1/r^α ring takes a different value at every
    range tested: 0.985, 0.869, 0.682, 0.495, and none. It falls with α.
  - Between α = 1.5 and 1.75 it falls at the wall sum's rate.
  - The strong-long-range plateau is mean field in exponent and in magnitude
    (+0.5%).
- **Not established:**
  - b = 2 − α. At α = 1.5 the exponent is 0.18 above it, outside the band, and
    the registered conjunction fails on P1.
  - That the defect *is* the wall energy (P5 failed, by 1.2 points over its
    tolerance).
  - D12's "0 / (d−1)/d / 1" is not yet a function b(α) with kinks. These data
    show the plateau and the ordering, not the line's level.
- **Untested:** the reading that D/W is still approaching κ̂ (§3), and the
  finite-size crossover as an explanation of Reynal & Diep's 0.91 (P8 not
  discriminating).
- **Novelty:** N0 for the asymptotic exponent, as declared in the prior-art note.
  The finite-size crossover, the only candidate for content, is neither confirmed
  nor refuted.
- **Boundaries:**
  - One q (20) for the line, and one q = 3 system too small to read.
  - Kac normalization with chord distance, unlike Reynal & Diep's infinite-image
    sums.
  - Sizes span a factor of 16 (8 for A, B and F).
  - Three seeds, with Wang–Landau's systematic error bounded only by
    enumeration on tiny rings.
  - The prior art was read through abstracts only, so a specialist read of
    Reynal & Diep (2005) and arXiv:2611.25764 is still owed.
