# D13 pre-registration — written before any production measurement

Works [D13](../../questions/UNKNOWN-LAWS.md#d13--does-the-order-0-exponent-interpolate-with-range-and-what-is-the-091).
D10 measured the order-0 (concavity) defect at exponent 1 for mean-field
coexistence; D12 measured (d−1)/d for nearest-neighbour coexistence in d = 2. D10's
scope note left the question in between untouched: *where in the range of the
interaction does the exponent change, and how?* This stone puts both ends on one
family, a q-state Potts ring with couplings J(r) ∝ r^−α, and asks whether the
exponent is a **continuous function of α** or jumps between D12's plateaus.

The prior-art note is in the register entry and was written first. It
concludes **N0 for the asymptotic exponent**: the coupling across a wall,
W ~ N^{2−α} for 1 < α < 2, is textbook in d = 1 (Dyson, Thouless, Kosterlitz,
Cardy; contour proofs by Fröhlich–Spencer and Cassandro–Ferrari–Merola–Presutti)
and stated for all d by Affonso–Bissacot–Endo–Handa, and α < d is mean field
(Cannas–Tamarit; Campa–Dauxois–Ruffo). The candidate content is the
**finite-size crossover** between a homogeneous branch (cost ∝ N) and the slab
(cost ∝ W(N)), together with the account it gives of the one published exponent
for this quantity, Reynal & Diep's **0.91(2)** at q = 3, σ = α − 1 = 0.5. That
is N1 at most. The prior-art sources were read through abstracts only (see
§4).

**What was done before this file was written** (and nothing else):
1. The prior-art note (register entry).
2. `theory.py`: exact and closed-form, no sampling. It computes the continuum
   mean-field entropy (T1), re-checks D10's mean-field number (T2, §0 below),
   the exact wall sum W(N; α) for `wl.c`'s couplings, verified against the
   brute-force double sum (T3), and the two-branch predictions at the
   registered sizes with their spread under corrections (T4). Output:
   `theory.json`.
3. `wl.c` (binned Wang–Landau) and `enum.c` (exact enumeration) written and
   **validated** on six small rings covering α = 0.5, 1.25, 1.5, 1.75 and 3.0
   and q = 3, 4, 5 and 20. Five windows span the whole band; one is mid-band.
   The populated bins match exactly in all six, and max |Δ ln Ω| ≤ **0.025**
   (`validate.py`, `validation.json`). No defect was computed.
4. **Pilots** at sizes excluded from every fit (N = 192; N = 320 for α = 0.5),
   used only to place windows and time the code. `pilot.py` reports the
   endpoints and slope of the hull's widest edge and the run time. It never
   computes the defect, and none was looked at (`pilot_N192.json`,
   `pilot_N320.json`):

| pilot | widest hull edge, e | slope | seconds |
|---|---|--:|--:|
| q=20 α=0.5 (N=320) | −0.4489 → −0.0258 | 6.2122 | 28 |
| q=20 α=1.25 | −0.4550 → −0.0400 | 6.2719 | 39 |
| q=20 α=1.5 | −0.4550 → −0.0609 | 6.3705 | 8 |
| q=20 α=1.75 | −0.4602 → −0.1157 | 6.5584 | 7 |
| q=20 α=3.0 | 5 bins wide (no intruder) | 9.0271 | 21 |
| q=3 α=1.5 | −0.3091 → −0.2752 | 3.1971 | 6 |

   α = 0.5 needed two failed attempts first, both recorded in `pilot.py` and
   the JSON. At N = 192 the window bottom (−0.485) reached the lumpy levels a
   few flipped spins above the ground state. At N = 320 the window top (−0.010)
   ran past the band: near mean field almost no states lie above
   e* = −1/(2q), and 8 bins were never visited. Both fixes are window rules
   (§1).

---

## 0. Found before registration: D10's mean-field magnitude is a sparse-level artifact

Checking the two-branch bound against D10's mean-field q = 3 number (D10 leg B:
defect 0.1723 per site at N = 1024, slope 1.0252) found that D10's maximum sits
at **e = −1/4 exactly**. D10 groups exact levels by the integer key Σ n_c², and
only the three permutations of (0, N/2, N/2) reach that key. That level's entropy
is 0.690 per site (≈ ln 2), while its neighbours, which the hull passes through,
sit near 0.87. The thermodynamic gap, the maximum of ŝ − s for the continuum
mean-field entropy, is **0.00113 per site**: 150× smaller, still positive, still
extensive (`theory.py` T2, `theory.json`).

So D10's *exponent* 1 survives for mean-field coexistence and its *magnitude* does
not. D12's sentence "D10's own models have no lumps, so D10's numbers stand" is
wrong for leg B. This is the same failure D12 found at the band edge, sparse
exact levels under a hull drawn through dense ones, here in the band's
interior. D13 is immune at production sizes because it bins energies (width ½ in
total energy, so many levels per bin), and the window rules below keep sparse
regions out of the window. *(⟳ 2026-12-09: wrong for system A. At α = 0.5 the
levels on the ordered branch sit ≈ 0.95 apart, so ½-wide bins alternate between a
level and a gap. See
[Amendment B](#amendment-b--2026-12-09-before-any-production-defect-was-computed).)*
The correction to D10 is recorded here and in the register. Propagating it to
D10's pages and `SYNTHESIS.md` is separate work *(done 2026-12-08)*.

---

## 1. The definition and the run

**Model (`wl.c`).** N sites on a ring, H = −Σ_{i<j} J(r_ij) δ(s_i, s_j),
J(r) ∝ d(r)^−α with d(r) = (N/π) sin(πr/N) the chord distance, normalized so
each site's total coupling is 1 (Kac). The ground state is e = −½ and the
β = 0 mean energy is exactly e* = −1/(2q) for every α and N.

**Entropy.** s(e) = ln Ω_bin(e)/N, with bins of width **½ in total energy**
(de = 0.5/N) and nbin = round((e_hi − e_lo)·N/0.5). Binning shifts ln Ω by a smooth
O(1) function of β, and over the intruder β is constant to O(D/N). ŝ is the
exact upper concave envelope (D10's monotone-chain hull, copied verbatim).

**The statistic: the intruder depth.** D = N · max(ŝ − s) over the bins strictly
inside the **widest edge of the hull**. This is the definition D12 had to adopt
after its registered max-over-every-level picked up band-edge lumps. Here it is
registered from the start. The exponent b is the unweighted least-squares slope
of ln D on ln N over the registered sizes.

**Settings, fixed now.** Wang–Landau, Belardinelli–Pereyra schedule exactly as
D12 after its Amendment A (initial-phase halving when every bin has been visited
since the last halving, then 1/t); ln f_final = 1e-6; **seeds 1, 2, 3** for every
system and size. Point estimate: the defect of the seed-averaged ln g, where each
seed's ln g is first shifted to zero mean over the window. Errors: the standard
deviation across seeds of the per-seed defects (or per-seed slopes), divided by
√3.

**Window rules.**
- *Bottom.* At least 2.9 units of total energy above the ground state at the
  smallest registered size. That is where the pilots found every bin populated.
- *Top.* Inside the populated band. For α = 0.5 the top is **one bin above e***,
  because almost no states lie further up and the disordered vertex lies below
  e* (it has ds/de = β_t > 0).
- *Margins.* Both endpoints of the widest hull edge must lie inside the window,
  at least 2% of its width from either end; for α = 0.5 the top margin is
  replaced by "the window contains e*". A production run that breaks a margin is
  rerun on a wider window and reported.
- *Aborts.* A run that aborts on a never-visited bin is rerun with that edge
  moved inward by the minimum that populates it (margins still enforced) and
  reported as an amendment.

| system | q | α | regime (asymptotic b) | registered sizes N | window e |
|---|--:|--:|---|---|---|
| **A** | 20 | 0.5 | strong long range, mean field (1) | 256, 512, 1024, 2048 | [−0.470, e* + 0.5/N] |
| **B** | 20 | 1.25 | weak long range, near the lower kink (0.75) | 128, 256, 512, 1024 | [−0.477, −0.020] |
| **C** | 20 | 1.5 | weak long range (0.5) | 128, 256, 512, 1024, 2048 | [−0.477, −0.020] |
| **E** | 20 | 1.75 | weak long range (0.25) | 128, 256, 512, 1024, 2048 | [−0.477, −0.020] |
| **F** | 20 | 3.0 | short range: no transition in d = 1 (0) | 128, 256, 512, 1024 | [−0.477, −0.020] |
| **G** | 3 | 1.5 | weak long range, weak first order (0.5) | 128, 256, 512, 1024, 2048 | [−0.420, −0.120] |

*(There is no system "D": the letter names the defect.)* q = 20 is first order throughout 1 < α ≤ 1.75 by Reynal & Diep's σ_c(q), which is
≥ 0.965 for q ≥ 9. α = 0.5 starts at N = 256 because at N = 128 its ordered
vertex is ~6 flipped spins above the ground state, among lumpy levels. The top of
B–F is −0.020 rather than the pilots' −0.010: at α = 1.25 the band top moves toward
e* as N grows (more of the Kac weight sits in the tail), and −0.020 keeps a
margin of ≥ 0.02 above every pilot vertex. **Expected cost** from the pilots,
scaling as N²: about 6 CPU-hours, or 1.5–2 h on 4 cores.

---

## 2. At-risk predictions

The numbers come from `theory.json`. "Spread" means the range of the effective
exponent of min(gN, κW(N)) + c_ln·ln N + c0 over c_ln ∈ [−1, 0] (wall
translational entropy) and c0 ∈ [−3, 3] (local interface free energy), using
mean-field g and κ. Every band is that spread, widened by about 0.03.

**P1 — the core (C, α = 1.5).** b = **0.54 ± 0.12**, i.e. in **[0.42, 0.66]**
(wall-sum exponent 0.502; spread [0.463, 0.642]; asymptote 0.5). The named
alternatives, **1** (range does not matter below α = 2; the strong-long-range
class) and **0** (bounded; the 1-D short-range class), must each be excluded by
more than 3 error bars. Otherwise the leg is recorded as *not discriminating*,
whatever the central value.

**P2 — a second point on the line (E, α = 1.75).** b in **[0.22, 0.52]**
(W: 0.308; spread [0.265, 0.503]; asymptote 0.25), excluding 0 and 1 by more than 3
error bars.

**P3 — the slope of the line.** **b(1.5) − b(1.75) in [0.10, 0.30]**, and above 0
by more than 3 combined error bars. (W: 0.194; spread under paired corrections
[0.139, 0.213]; asymptote 0.25.) This is the leg that makes "a continuous index
of range" more than "two exponents between 0 and 1". A step function between
D12's plateaus would give a difference near 0.

**P4 — the strong-long-range plateau is mean field (A, α = 0.5).** b in
**[0.90, 1.10]**, **and** D/N at N = 2048 within **10%** of the continuum
mean-field barrier **g_MF(q = 20) = 0.16787** (`theory.json` T1). For α < d the
thermodynamics is mean field, and the homogeneous branch is cheaper than the
slab by 3×: 0.168 against κW/N ≈ 0.47 per site. This is also the first
measurement of a mean-field order-0 magnitude since §0 voided D10's.

**P5 — the slab's cost is the long-range coupling across it (C, α = 1.5).**
D/W(N) at N = 2048 within **20%** of κ̂ = β̂_t · [(x̄²_o + x̄²_d)/2 − 1/q]. Here β̂_t
is the slope of the widest hull edge, and x̄²_o, x̄²_d are the measured
⟨Σ_c x_c²⟩ (`wl.c`'s overlap) in the bins that contain the edge's two endpoints,
all from the same seed-averaged run. Where P1 says "an exponent near ½", this
says the defect *is* the wall energy, as D12's P3 said the defect is the
interface tension. The mean-field value of κ is 2.650. Its direction of approach
is not registered.

**P6 — the short-range control (F, α = 3).** Either **D < 0.5 at every size** or
**b < 0.15**. In d = 1 a summable coupling gives finite walls, whose position
entropy wins, so there is no coexistence and no intruder. The N = 192 pilot
already showed none. If F's defect grows like a power of N, the "range" in
P1–P3 is not what sets the exponent.

**P7 — the crossover near the lower kink (B, α = 1.25). Weak leg, declared
weak.** b in **[0.70, 1.05]**, **and** the local slope between the two largest
sizes is smaller than between the two smallest. The two-branch model with
mean-field parameters puts N_× ≈ 284 inside the range and predicts local slopes
falling from 1.0 to 0.70 (spread of b: [0.755, 0.974]). A clean wall-only
exponent, 0.69 at these sizes, sits at the band's lower edge, so this leg cannot
by itself tell the two-branch account from a wall-only one. Its job is the
falling local slope.

**P8 — the 0.91 (G, q = 3, α = 1.5).** The mean-field crossover for q = 3 is at
N_× ≈ 1.7 × 10⁴, above every registered size, so G should sit on the
homogeneous branch. Registered: **b(G) ≥ 0.75 and b(G) − b(C) ≥ 0.20**: same α,
same W, only κ/g different. *Precondition:* D(G) ≥ 1.0 at N = 2048. If D is
smaller, corrections of order ln N swamp it (spread [0.19, 1.0]) and the leg is
recorded as **not discriminating**, a reading registered now. Caveat registered
now too: G's pilot coexistence (width 0.034 in e, slope 3.20) is far from mean
field's (width 0.083, slope 2.77), so the mean-field κ/g that places N_× is a
weak guide for this chain.

## 3. Declared identities and code checks (no evidential weight)

**I1.** D equals ln(P_max/P_min) of the canonical energy histogram at β equal
to the widest edge's slope, restricted to that edge's interval (a Legendre shift
of a straight line). This is how Reynal & Diep's F^s is defined, so the
comparison in P8 is with *their* quantity up to boundary conditions. Checked to
round-off.

**I2.** At A (α = 0.5) and the largest size, the widest edge's slope lies within
**2%** of the exact mean-field β_t = 6.2160 (pilot: −0.06% at N = 320). This checks
that the binned density of states is mean field where it must be.

**I3.** Every registered run satisfies the window rules (§1). Violations are
reported with the rerun.

## 4. What each outcome would mean

- **P1 ∧ P2 ∧ P3 ∧ P6 pass:** the order-0 exponent is a continuous function of
  range, b = 2 − α in d = 1 between the strong-long-range plateau (1) and the
  short-range value (0). D12's "0 / (d−1)/d / 1" becomes the plateaus and kinks
  of b(α) = clip((2d − α)/d, (d−1)/d, 1), and D10's "range sets the exponent"
  gets its function. N0 for the asymptotics, as declared.
- **P3 fails with P1, P2 passing:** two exponents strictly between 0 and 1, but
  not on a line of slope −1/d. The interpolation is real; its form is not the
  wall sum's.
- **P1 or P2 near 1:** at these sizes weak long range looks like strong long
  range. Either the homogeneous branch wins far beyond mean field's N_× (then
  P5 also fails) or the account is wrong.
- **P4 passes:** §0's correction stands on a measurement, and the mean-field
  plateau has a magnitude that is thermodynamics, not number theory.
- **P5 fails with P1 passing:** the exponent is right and the mechanism is not
  identified. The slab's cost would not be the long-distance overlap deficit.
- **P7 and P8 pass:** the crossover is real and pulls apparent exponents toward
  1 below N_×, and Reynal & Diep's 0.91 is pre-asymptotic: the only content
  above N0. **P8 fails with D(G) ≥ 1:** q = 3 is on the wall branch already at
  N ≤ 2048, so the 0.91 is not this crossover and conflicts with this stone's
  numbers unless their F^s is a different quantity.

## 5. Known weaknesses, registered now

- **The asymptotics are in the literature** (prior-art note). The risk is in
  whether *this* definition reproduces them at these sizes, and in the
  crossover.
- **The prior-art sources were read through search-engine abstracts only**;
  arxiv.org and HAL were unreachable from this session. Reynal & Diep 2005's
  exact definition of F^s, and arXiv:2611.25764, need a specialist read before
  any N1 claim is made.
- **Finite sizes span a factor of 16** (8 for A, B and F). Corrections of order
  ln N and of order 1 are expected; the bands include them via the spread above,
  but the coefficients are unknown.
- **The two-branch parameters are mean-field.** g and κ for the chains differ
  (the pilot slopes are 1–6% above mean field for q = 20 and 15% above it for
  q = 3), so N_× is an order-of-magnitude guide. P1–P6 do not depend on it; P7
  and P8 do.
- **d = 1 cannot see the upper plateau.** In one dimension (d−1)/d = 0 coincides
  with "no coexistence", so D13 tests the lower kink and the slope, not a
  non-zero short-range plateau. That needs d = 2 with 2 < α < 3, at about
  N² cost per move.
- **Wang–Landau systematic error** beyond seed scatter is bounded only by the
  validation (≤ 0.025 per bin on tiny rings).
- **Boundary conditions differ from Reynal & Diep's** (Kac + chord distance
  against infinite-image sums). This changes N_× by O(1) factors, not the
  exponents.

---

## Amendment A — 2026-12-09, before any production defect was computed

**What happened.** The first production launch (2026-12-08, 21:59 UTC) was
stopped by the session's 2-hour limit on a background job. It finished 4 of 81
jobs: B at N = 1024 (seeds 1–3, 273–537 s each) and C at N = 2048 (seed 1,
4,586 s). Those four files are kept. **Nothing has been computed from them**:
no defect, hull, slope or plot. The five jobs still running at the stop wrote
nothing and start again from the beginning. They were A at N = 2048 (all three
seeds, two hours each without finishing) and C at N = 2048 (seeds 2 and 3).

**Why.** `run.py` scaled the pilot timings as N², which gave 5.9 CPU-hours. The
measured cost is close to N³. C at N = 2048 took 4,586 s against 922 s
predicted, and A at N = 2048 took over 7,200 s against 1,140 s. At N³ the run is
about 33 CPU-hours, and single N = 2048 jobs take 1–3 hours, longer than one
background job may run.

**What changed (machinery only).**
1. `wl.c` gains checkpoint and resume. With `$WL_CKPT` set, it writes its full
   state every 300 s, atomically: the RNG state, spins, incrementally updated
   fields and energy (round-off included), the schedule and every per-bin array.
   If a checkpoint exists at start, it resumes from it. Checkpoints are taken
   only between iterations and change nothing, so the trajectory is the same
   with or without them. A checkpoint written for other arguments is refused.
2. `run.py` passes each job's checkpoint path (`raw/<job>.txt.ckpt`) and orders
   jobs by N³ instead of N². The run is relaunched in 2-hour background jobs until
   every job has finished. Each relaunch and resume is logged.

The definition, systems, sizes, windows, seeds, ln f_final, the statistics and
every registered band and prediction are **unchanged**.

**Checks** ([`test_checkpoint.py`](./test_checkpoint.py) →
[`test_checkpoint.json`](./test_checkpoint.json)). The test case is system C at
N = 256 with seed 7, which is not a production seed. Only output files are
compared, byte for byte, and no defect is computed.
- With checkpointing off, the new build's output is **identical** to the build
  that produced the four kept files, so those need no rerun.
- With checkpointing on and no interruption, the output is **identical**.
- Killed with SIGKILL 13 times and resumed each time, 6 times in the
  initial phase and 7 in the 1/t phase, the output is **identical**.
- A mismatched checkpoint is refused (exit 5).

`validate.py` was rerun with the new build, and `validation.json` was reproduced
byte for byte.

So a job's output does not depend on how often it was interrupted, and the
registered run is the same run as before the amendment.

---

## Amendment B — 2026-12-09, before any production defect was computed

**What happened.** System A's three N = 2048 jobs, with ½-wide bins, did not
leave the initial phase. After 2–8× the planned number of trials, two were at
ln f = 2⁻⁵ and one at ½, each waiting for a few bins to be visited. Their
checkpointed ln g shows why. From the bottom of the window up to e ≈ −0.44,
alternate bins sit hundreds to tens of thousands of nats below their neighbours,
a comb.

**Why.** At α = 0.5 the energy is almost a function of the colour counts. On
the ordered branch, moving one spin from the majority colour to a minority one
changes the total energy by about x_major − x_minor ≈ 0.95. At N = 2048 the
position-dependent part spreads each such level by less than a bin. With ½-wide
bins, bins alternate between a level and a gap. A gap bin holds only rare
configurations, such as minority colours clumped together, and every halving
stage must visit it. This is the sparse-level failure §0 found in D10, here
inside D13's own system A. So §0's sentence "D13 is immune at production
sizes" is wrong for A (marked in §0). Systems C, E and G finished all their
N = 2048 jobs without stalling. At α ≥ 1.25 the position-dependent energy fills
the gaps.

**What changed.**
1. ~~**A's bins are 2.0 wide in total energy at all four sizes**, giving 58, 115,
   229 and 457 bins.~~ *(Superseded by B.1 below before any A job ran: uniform
   2.0-wide bins trap the walker near e\*.)* B–G keep ½. Every bin of A now spans at least two levels.
   The top of A's window follows the registered rule, one bin above e*, which
   is now e* + 2/N. Everything else in §1 is unchanged.
2. **A runs from scratch.** No A output existed. The stalled N = 2048 partial
   runs are discarded; they are kept outside the repository, unanalysed.
3. **New declared check, I4: sparse bins.** For the seed-averaged ln g of every
   system and size, let r_b = ln g_b − ½(ln g_{b−1} + ln g_{b+1}). A bin is
   *sparse* if r_b < −1 nat and both neighbours have r > 0. Smooth curvature of
   either sign gives an r of one sign over neighbouring bins, and only a local dip
   gives a negative r flanked by positive ones. On test curves this flags every
   tooth of a comb, and nothing on smooth curves with second differences up to
   24 nats or with noise of WL size. A prediction is reported as
   **artifact-suspect** if any system and size it reads has a sparse bin strictly
   inside the widest hull edge. P5 and I2 read only the largest size. The
   predictions are still evaluated exactly as registered, and the flag is
   reported next to each verdict.

**Effect on the statistic.** Summing Ω over a bin of width w/N shifts N·s by a
nearly constant ln w, which the hull ignores. It also smooths s over w/N in e,
which changes D by O(w²/N) nats. So for A, D at width 2.0 is the thermodynamic
defect, and P4 and I2 keep their meaning. At width ½, D would have been exposed
to the comb.

**Pilots:** see B.1.

### B.1 — revision, 2026-12-09, before any A production job ran

**Uniform 2.0-wide bins fail at the top of the window.** A pilot at N = 768
(unregistered) sat in the two highest bins for 4.4 × 10⁹ trials at ln f = 1.
Within a bin, WL leaves the walker distributed as Ω(E), so crossing a bin
downward costs about e^(β·w), where β = ds/de and w is the bin width in total
energy. Over most of A's window the mean-field β is 5.5–6.6, but within ≈ 0.03 of
e\* it climbs to q = 20 (`theory.py`'s continuum: 8.5 at −0.05, 15.8 at
−0.0255). With w = 2.0 that is 30–40 nats per bin, which the walker cannot cross.
No uniform width serves A: the ordered side needs bins wider than the level
spacing, and the top needs β·w ≲ 10.

**The comb's extent.** The 0.5-wide pilot at N = 768 (unregistered, converged in
1,307 s) has 90 sparse bins (I4) between e = −0.466 and −0.303. Its |r| exceeds
1 nat everywhere below −0.25, reaching 21 nats at the bottom and 2 nats over
[−0.35, −0.25). Above −0.25 the max |r| is 0.41.

**What replaces item 1.** A uses **two bin widths in one walk**:
- 1.0 in total energy below e_split = −0.20. The level spacing there is 0.6–0.97,
  below one bin, so no bin can be empty, and β·w = 5.5–6.6 nats.
- 0.5, the registered width, from e_split up to the registered top, one fine bin
  above e\*.

The bins are fixed from the top. The split is the fine-bin edge nearest −0.20,
and the bottom is the coarse-bin edge nearest −0.470, which moves it by at most
0.0007 (at N = 512; the bound is half a coarse bin). That gives 160, 318, 636 and 1,271 bins at N = 256 … 2048. `wl.c` takes
the split as `$WL_SPLIT` ("esplit nlow"). Unset, its arithmetic is unchanged.
The analysis uses ln g per unit energy, ln g_b − ln w_b, which for uniform bins is
one constant that D, I1 and I4 ignore. I4 compares each bin with its neighbours'
straight-line value at e_b, which is their mean for uniform bins.

**What remains of the comb.** With w ≥ the level spacing every bin holds a level.
But a bin's Ω is dominated by its highest level, so on the ordered side ln g can
carry a sawtooth of amplitude up to β·Δ ≈ 6 nats, where Δ is the level spacing.
It lies below ≈ −0.25, far from the intruder's maximum (mean field: e ≈ −0.13).
It can move ŝ at that maximum, through the hull's left end, by at most about half
its amplitude: ≈ 3 nats against an expected D of ≈ 43 at N = 256 and ≈ 344 at
N = 2048. That shifts b by ≲ 0.03 and P4's magnitude by ≲ 1%. I4 reports it in
any case.

**Checks.**
- [`validate_split.py`](./validate_split.py) → `validation_split.json`. Two-width
  bins against exact enumeration, with the low part summed from enum's fine bins,
  on four rings including α = 0.5 and the full band: all bins match, with
  max |Δ ln Ω| ≤ 0.014.
- `test_checkpoint.py`, rerun with this build. With uniform bins the output is
  byte-identical to the pre-Amendment-A build, so B–G need no rerun. The
  checkpoint tests (T2–T4) pass, and the checkpoint format now records the split.
- `run.py --dry` (tiny unregistered sizes, all seven systems, A with the split at
  N = 96, 160, 192): every job finished and the analysis and verdict code ran.
  I1 max |D − ln P-ratio| = 1.3 × 10⁻¹³. The dry numbers are not results.

**Pilots** (unregistered sizes; completion and I4 only, no defect computed).
Three walks ran at once on 4 cores, as production will:

| N | seed | bins | wall time | trials | trials / 1/t target | I4 sparse bins |
|---|---|---|---|---|---|---|
| 768 | 1 | 477 | 379 s | 2.50 × 10⁹ | 5.2 | 0 |
| 1536 | 1 | 954 | 4,995 s | 1.55 × 10¹⁰ | 16.3 | 0 |
| 1536 | 2 | 954 | 4,163 s | 1.27 × 10¹⁰ | 13.4 | 0 |

All three visited every bin and exited 0. The 0.5-wide pilot at N = 768 had 90
sparse bins; the two-width one has none. The trial overshoot is the registered
initial phase (§1 settings, as in D12). At N = 1536 it ends at ln f ≈ 6 × 10⁻⁸,
where the switch to 1/t ends the run at once. That is larger than B–G's 2–10×,
but it is the registered schedule, so it stays. On ~N³ scaling an N = 2048 seed
should take ≈ 3 h.

## Amendment C — 2026-12-09, after the first full analysis

All 81 production runs finished with no aborts, and `run.py` wrote its first
verdict. It is kept unchanged as [`verdict_pass1.json`](./verdict_pass1.json).
I3 failed, and §1 says a run that breaks a margin "is rerun on a wider window and
reported". This amendment says how, before the rerun.

**What failed.**
- **A, N = 512.** The widest edge starts at e = −0.46445. The window bottom is
  −0.46934, so the margin is 0.00488 against the required 0.02 × width = 0.00891.
  The other A sizes clear it by 0.019–0.025.
- **F, N = 128.** The edge starts at −0.47114 against a bottom of −0.47700, a
  margin of 0.00586 against 0.00914. The driver, committed before production
  (d08e2d9), leaves F out of I3 with the comment "F (the control) has no intruder
  by design; its window rule is not about a bitangent". §1 has no such exception,
  so that exclusion was not registered and is disclosed here. F's bottom is
  already at the bottom rule's floor (2.9 units above the ground state at
  N = 128: −0.47734). No wider window is allowed, so this failure stands and is
  reported. P6 is read as registered.

**The rerun, fixed now.**
- Only A at N = 512, seeds 1, 2, 3, with every setting unchanged.
- The bottom is the coarse-bin edge nearest **−0.480**, which is −0.47910 (323
  bins instead of 318). The bins are still fixed from the top (B.1), so only
  coarse bins are added. That is 10.7 units of total energy above the ground
  state, inside the bottom rule's floor for A (−0.4887, set at N = 256). With the
  first pass's edge the margin would be 0.0147 against 0.0091.
- If the rerun's widest edge breaks the margin again, the bottom drops by another
  0.010, down to the floor. If the floor is reached, the failure is reported as
  unresolved.
- The final verdict reads the rerun. The first-pass N = 512 outputs are kept
  outside the repository with the rest of `raw/`, and both readings are reported.

**Rerun result.** All three seeds finished (≈ 100 s each). The widest edge did not
move: [−0.46445, −0.02549], now with margin 0.0147 against 0.0091, so the window
rule holds. D(512) = 86.72 ± 0.36, against 87.62 ± 0.32 in the first pass (1.9
combined errors apart). b(A) = 0.9848 ± 0.0014, against 0.9833 ± 0.0015. No
verdict changed. I3 now passes for every system except F (above).
