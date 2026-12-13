# 2026-12-13 — D13: the order-0 exponent falls with range at the right slope, but P1 and P5 failed

**Worked on:** [D13](../questions/UNKNOWN-LAWS.md#d13--does-the-order-0-exponent-interpolate-with-range-and-what-is-the-091).
Experiment: [`experiments/D13-range-crossover/`](../experiments/D13-range-crossover/).
**Change:** D13 moves from registered to run. Its headline claim, b = 2 − α on the
1/r^α ring, is **not established**: P1 failed (b = 0.682 at α = 1.5 against
[0.42, 0.66]) and P5 failed (D/W 21.2% below κ̂ against a 20% tolerance). The
mean-field order-0 magnitude, voided in D10 on 2026-12-08, is re-measured at +0.5%
of the continuum value. The register entry, `SYNTHESIS.md` and the experiments
index are updated.

## What I did

1. The prior-art note went first ([register entry](../questions/UNKNOWN-LAWS.md#d13--does-the-order-0-exponent-interpolate-with-range-and-what-is-the-091)).
   It concluded **N0 for the asymptotic exponent**, with the finite-size
   crossover as the only candidate content. Checking it against D10 exposed
   D10's leg-B artifact before registration
   ([2026-12-08 entry](./2026-12-08-D10-mean-field-correction.md)).
2. Next came `theory.py` (closed-form predictions) and `wl.c`/`enum.c`, validated
   against exact enumeration. Then pilots at excluded sizes, then the
   pre-registration (2026-12-08).
3. Production needed three amendments, each written down before the work it
   governed:
   - **A:** checkpoint and resume, after the background job limit killed the
     first run. The output is byte-identical.
   - **B and B.1:** at α = 0.5, half-width bins form a comb over the sparse
     ordered-side levels, and uniform 2.0-wide bins trap the walker near e\*.
     The fix was two widths in one walk, plus a declared sparse-bin check (I4).
   - **C:** the first analysis failed the window rule at A, N = 512, so that run
     was repeated on a wider window as §1 requires. The edge did not move, and no
     verdict changed.
4. After the final verdict, I reported it to the user before writing any of this.

## What I found

| | verdict | |
|---|---|---|
| **P1** (C, α = 1.5) | **✗** | b = 0.682 ± 0.001 vs [0.42, 0.66]; 0 and 1 excluded |
| P2 (E, α = 1.75) | ✓ | b = 0.495 ± 0.015 vs [0.22, 0.52] |
| P3 (C − E) | ✓ | 0.187 ± 0.015 vs [0.10, 0.30]; the wall sum's value is 0.194 |
| P4 (A, α = 0.5) | ✓ | b = 0.985; D/N = 0.16875 vs g_MF 0.16787 (+0.5%) |
| **P5** (C, N = 2048) | **✗** | D/W = 2.142 vs κ̂ = 2.719 (−21.2%; tolerance 20%) |
| P6 (F, α = 3) | ✓ | D ≤ 0.31 at every size; b = −1.05 |
| P7 (B, α = 1.25) | ✓ | b = 0.869; local slope 0.912 → 0.837 |
| P8 (G, q = 3) | n/d | D(2048) = 0.29 < 1: not discriminating, as registered |

The checks:
- **I1** holds to 4.5e-13.
- **I2** is +0.007%.
- **I3** fails at F, N = 128. The window's bottom is already at the rule's floor,
  so it cannot be rerun wider. The driver's exclusion of F from I3 was not in the
  pre-registration's text, and Amendment C discloses that.
- **I4** flags A256, B128 and B256. Every flagged bin is far from a defect maximum.

**The shape of the failure.** C and E both sit 0.18 above the wall-sum exponent.
P2 passes because E's band was wide enough, and P3 passes because the two offsets
are equal. At C, D/W rises at every size (1.30 → 2.14, still +0.18 per doubling
at the end) toward κ̂ ≈ 2.72, while the local slope falls 0.74 → 0.63. One
reading would explain both failures: the defect has not reached the wall energy
by N = 2048. It is the same shape as D12's 3-D leg. Nothing registered tests it,
and the data do not show D/W levelling off.

## Decisions / level changes (with reasons)

- **P1 and P5 stay failed.** A three-point fit over the largest sizes gives about
  0.65, inside P1's band. It is post hoc and not used.
- **"Range sets the exponent" (D12) is supported in order and plateau, not in
  form.** The exponent differs at every range tested and falls with α at the
  wall sum's rate. The strong-long-range plateau is mean field in exponent and
  magnitude. The function b(α) = clip(2 − α, 0, 1) is not established, because
  the line's level is 0.18 off at these sizes.
- **D10's mean-field magnitude now has a measurement behind it**: 0.1688 per site
  at N = 2048 against the continuum 0.16787, replacing the voided 0.17 from a
  three-composition level.
- **Reynal & Diep's 0.91 is untouched.** The q = 3 leg was too small to read.
- **Novelty stays N0** for the asymptotics. The crossover account is neither
  confirmed nor refuted.
- **Process note.** The registered cost estimate was 1.5–2 h; production took
  ≈ 15 h. It scaled cost as N² instead of ~N³ and ignored the schedule's 12–25×
  overshoot at large N. Checkpointing should be part of the first build of any
  long Wang–Landau run, not an amendment.

## Next

- **The one test that would settle C:** D/W at N ≥ 4096, to see whether it
  saturates at κ̂. Plain Wang–Landau at ~N³ makes that ≈ 80 h per seed at
  N = 8192, so it needs a cheaper estimator. One option is a multicanonical run
  restricted to the intruder, using the I1 identity to read D from the canonical
  histogram at the edge's β.
- **P8 at a size where it can decide.** If G's defect grows linearly from 0.29,
  D ≥ 1 needs N ≈ 7,000. Until then the 0.91 question stays open.
- **The specialist read** of Reynal & Diep (2005) and arXiv:2611.25764 that the
  prior-art note still owes.
