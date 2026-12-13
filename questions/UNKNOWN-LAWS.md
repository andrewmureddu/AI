# Unknown laws — the discovery register

*Opened 2026-07-26. A third register, alongside
[`OPEN-QUESTIONS.md`](./OPEN-QUESTIONS.md) (rigorous cleanups),
[`SPECULATIVE.md`](./SPECULATIVE.md) (cross-domain stones) and
[`L3-MECHANISMS.md`](./L3-MECHANISMS.md) (candidate shared mechanisms).*

---

## 1. Why a third register

Seven cycles in, it is worth naming what this project has actually been doing.

Every stone in [`SPECULATIVE.md`](./SPECULATIVE.md) has the same shape: **take a
law that is already known in field A, and ask whether the thing that looks like it
in field B is the same object.** S1 asks whether the replicator equation is Bayes.
S3 asks whether the Fisher metric is the Ruppeiner metric. S5 asks whether Shannon
capacity is Eigen's error threshold. S13 asks whether grokking is Lee–Yang. Even
the architecture results — the tower, the floors — are a *sorting* of known
invariants into a structure.

That is **recognition**, and it has been productive: it produced the hub, the
tower, the transfer result, and five arrivals at the singular set of ∇²Φ. But
recognition can only ever return laws that someone already wrote down. Its
ceiling is the union of the textbooks.

This register is for the other operation: **discovery** — finding a law that is
not in any of the textbooks, in any field, because nobody has stated it.

The distinction is not about difficulty or grandeur. It is about where the
candidate comes from:

| | Recognition | Discovery |
|---|---|---|
| Candidate source | a named law in some field | an unexplained residue in our own measurements |
| The question | "are A and B the same object?" | "what is this number?" |
| Success looks like | a level on the ladder | a relation nobody has written |
| Failure mode | universality inflation | rediscovery, and tautology-by-construction |
| Register | [`SPECULATIVE.md`](./SPECULATIVE.md) | here |

**Both strokes stay.** Discovery without recognition is crankery — you cannot know
your law is new if you do not know the literature. The two registers are the same
expansion⇄restraint engine pointed at different targets.

---

## 2. The novelty ladder

The [rigor ladder](../METHODOLOGY.md) grades how well a correspondence is
established. It says nothing about whether the claim is *new*, because until now
every claim here was, by construction, old. A discovery register needs the second
axis, and it needs it to be as unforgiving as the first, because "nobody has said
this" is exactly the kind of assertion that breadth makes cheap and dangerous.

| Level | Name | What it means | The burden |
|---|---|---|---|
| **N0** | Restatement | The claim is a known law in different words. | — |
| **N1** | Recombination | Known laws from ≥2 fields, correctly composed. The composition is new; every part is old. | Name the parts. |
| **N2** | New relation | A relation between measured quantities that is not derivable from any single field's standard results, though each quantity is standard. | Show the quantities are standard *and* the relation is not in the field that owns either one. |
| **N3** | New object | A quantity nobody measures, which does predictive work. | The quantity must be operationally defined and independently measurable. |

**Levels multiply, they do not add.** An N3 claim at L1 is a fantasy; an N0 claim
at L4 is a textbook. The target region is **N2–N3 × L2–L3**: a relation nobody has
written, established well enough to transfer. Anything claiming N2+ must carry an
explicit **prior-art note** naming where it would already live if it were old.

**Honest default: assume N0.** The base rate for "an AI noticed a new universal
law" is dominated by rediscovery. A candidate is N0 until someone has actively
tried to find it in the literature and failed. Record that search, including what
it *did* turn up — near-misses are the most useful thing a prior-art note contains,
because they usually reveal the special case that is known and locate exactly which
generalization is not.

---

## 3. Three discovery engines

Where do N2+ candidates actually come from? Not from staring at the catalog. From
three specific places, all of which this project has already stumbled into by
accident.

### Engine 1 — Residue mining

**Look at the numbers our own experiments produced that we did not predict and
have not explained.** Every experiment in this repo emits constants; most are
recorded and never revisited. An unexplained constant is a law with its statement
missing.

Precedent, all accidental:

- [S5](../experiments/S5-noise-thresholds/) measured the concatenation exponent
  ln n₀/ln(t+1) *before* anyone noticed it has the form of a fractal dimension.
  That observation is the whole of the [proposed fourth floor](../invariants/FLOORS.md) §4.
- [P-A](../experiments/PA-spectral-gap/) measured Λ''·gap → 2.0000. The 2 was not
  predicted; it turned out to be 2⟨f,v₂⟩².
- [S7](../experiments/S7-critical-slowing/) measured τ·λ = 0.94 ± 0.13 across three
  domains *and* three exponents that did not transfer. The repo filed the exponent
  spread as a negative result. **It is the positive result of [D1](#d1--the-chart-law-two-integers-classify-floor-3) below.**

**The protocol.** Sweep the repo's own `verdict.json` files for (a) constants that
were measured but not derived, (b) exponents recorded as "domain-specific" — that
phrase is where explanations go to die, and (c) quantities that were controlled
away rather than understood.

### Engine 2 — Gap prediction

**Ask the structure where it says something must exist, then go look.** A
classification with a hole in it is a prediction. The [tower](../SYNTHESIS.md) says
floor 2 collapses and floor 3 stratifies — so floor 3 has a classification and we
do not have it. That hole is an instruction.

This is the engine that is strongest here, because the tower was *derived* rather
than assembled, and derived structures have holes with shapes.

### Engine 3 — Negative space

**Catalog what is systematically absent.** The catalog records what recurs.
Nothing records what *never* recurs despite the opportunity — and a forbidden
region is as much a law as a populated one. Candidate absences worth checking:
no cross-domain relation in the repo has survived as a bare exponent; no invariant
in the catalog involves a third derivative of Φ; no floor-3 entry has a
domain-invariant amplitude *and* a domain-invariant exponent at once.

---

## 4. Anti-patterns specific to discovery

The [methodology's list](../METHODOLOGY.md) covers recognition's failure modes.
Discovery has its own, and they are worse, because there is no field-expert to
object.

- **Rediscovery in unfamiliar notation.** The single most likely outcome. The
  antidote is the prior-art note, written *before* the excitement.
- **Tautology by construction.** Building the systems that exhibit the law, then
  reporting that they exhibit it. [P-A](../experiments/PA-spectral-gap/) caught
  this in-flight — three of #19's four readouts were one number *by construction*
  and tested nothing. **Every D-stone must mark which of its predictions are
  analytic identities and which can actually come out wrong**, in the
  pre-registration, before the run.
- **Exponent fitting.** Two decades of range and a free exponent will fit
  anything. Same standard as the power-law trap: the exponent must be *predicted*,
  not fitted, and the prediction must be a number rather than a sign.
- **Grandeur inflation.** "A new universal law" is a sentence that should
  embarrass its author. State the law as the narrowest thing that is true —
  its domain of validity is part of the claim, not a caveat appended after.
- **Novelty laundering by generalization.** Taking a known special case and
  stating it with the constants removed. If the general form's only content is the
  known case, that is N0 with extra steps.

---

## 5. The register

Each stone: the claim, the novelty level with its prior-art note, the falsifier,
and the engine that produced it.

---

### D1 — The chart law: two integers classify floor 3

**Engine:** residue mining ([S7](../experiments/S7-critical-slowing/)'s discarded
exponents) + gap prediction (floor 3's missing classification).
**Novelty: N2 claimed; N0–N1 for the formula, N2 survives for the classification.**
**Status: ⟳ RUN 2026-07-26 — [`experiments/D1-chart-invariance/`](../experiments/D1-chart-invariance/).**

> **⟳ Restraint pass (2026-07-26):** *chart claim confirmed in the strong form;
> the formula deflated to N0–N1 exactly as the prior-art note warned.*
> *k* is removable **by inference** — a fold in population dynamics (k = ½) and an
> SIS epidemic (k = 1), anharmonic coefficients differing 3×, give bare exponents
> 0.667 vs 0.333 and λ-chart exponents **0.33333 vs 0.33333**; *g* enters the
> amplitude exactly as claimed (prefactor ratio 2.0801 measured at all nine noise
> scales vs 3^{2/3} = 2.0801 predicted) — and **by manipulation**: under ε′ = ε^a
> the bare exponent moves by exactly a while the λ-chart exponent does not move at
> all. Both **at-risk** legs pass: full all-orders models give 0.4961 (p = 4) and
> 0.6635 (p = 6) against 0.5000 and 0.6667. The bare chart **inverts** the
> classification — fold (p = 3) and tricritical point (p = 6) agree to three
> decimals while fold and epidemic, the *same* degeneracy, differ by 2×.
> **Deflation, declared in advance:** legs A and B are analytic identities inside
> a truncated normal form and are not evidence; the formula is the Ginzburg
> calculation for general *p*. What survives at N2 is the cross-domain
> classification and the removability of *k*. **One registered direction refuted**
> (P8's crossover is the large-D end, not the small-D end); its mechanism survived
> and gave a post-hoc D_× ~ δa³ law, measured at δa^3.211 — logged as a
> consistency check, not a result. Scope: 1-D gradient systems, additive noise,
> degeneracy-type singularities only; both at-risk legs are physics.

**The residue.** S7 measured one relation that transferred across three domains
(τ·λ_min = 0.94 ± 0.13) and three exponents that did not (−½ / −1 / −2). The repo
recorded the second half as a negative result — "critical slowing down is not one
scaling law" — and moved on. S5 produced the identical shape: one discriminator
that held (α = order of vanishing of χ²_sym) and exponents spanning 1.00 → 3.17.
P-A made it three: one mechanism, family-specific constants. **Three independent
passes produced the same asymmetry and none of them asked why.**

**The claim.** Because the exponent asymmetry is not a fact about domains. It is a
fact about *charts*.

A floor-3 singularity is approached along some control parameter ε that the domain
happens to supply — temperature, mutation rate, load factor, sample ratio. But ε
is a **coordinate choice**, and nothing in the physics picks it: ε' = ε^a describes
the same singularity for any a > 0. Under that reparameterization every exponent
measured against ε is divided by a. **A bare exponent is therefore not an
invariant of the singularity at all — it is a property of the chart.** What is
invariant is anything that survives reparameterization.

Write λ(ε) for the softest Fisher/Hessian eigenvalue, vanishing as λ ~ ε^k. Then:

> **D1.** A floor-3 singularity carries exactly two numbers. The **chart order**
> *k* — how fast the singularity is approached in whatever coordinate the domain
> supplies — is pure gauge and carries no cross-domain information. The
> **degeneracy order** *p* — the order of the first non-vanishing anharmonic term
> of Φ at the singular point — is the invariant, and it classifies. Every
> cross-domain relation that has survived in this repo is a *p*-statement; every
> one that died was a *k*-statement wearing a domain label.

Concretely, re-charting all observables against λ instead of ε removes *k*
identically, and what remains is a function of *p* alone. The registered
quantitative form is the noise-rounding crossover
**λ_c ~ D^(p−2)/p**, where D is the noise scale — a formula containing no free
parameter and no domain label, predicting 1/3, 1/2 and 2/3 for cubic, quartic and
sextic degeneracies respectively.

**What it retrodicts (built from none of these).** S7's τ·λ = 1 is the statement
that in the λ chart the relaxation exponent is exactly −1 in every domain — the
domain-dependence lived entirely in ε ↦ λ. S5's "α = the order of vanishing of
χ²_sym" is the same move made in a different chart: α varies against the bare noise
parameter and stops varying once referred to the χ² degeneracy. P-A's directional
finding is the statement that λ must be taken from the trajectory free energy when
the potential's Hessian is the wrong chart.

**Prior-art note.** Reparameterization-covariance of critical exponents is not new
in itself — it is why physics quotes exponents against the *reduced* temperature
and not against T, and scaling relations (Rushbrooke, Widom, Fisher) are exactly
statements that certain exponent combinations are chart-free. The claim here is
narrower in one direction and wider in another: *narrower*, because it asserts only
that the classification needs two integers and that one is gauge; *wider*, because
it applies to singularities with no thermodynamic limit, no order parameter and no
universality class — a decoder recursion, a queue at saturation, a least-squares fit
at the interpolation threshold — where the discipline that supplies the exponent has
no convention about which chart is canonical, and therefore reports the chart as if
it were the physics. What is claimed as N2 is the *cross-domain* statement plus the
λ-chart's canonical status; what is emphatically not claimed is that critical
exponents transform under reparameterization, which is elementary.

**Falsifier — three-sided.** (i) Two systems with the same *p* and different *k*
whose λ-chart exponents disagree — then the chart is not removable and *k* carries
real information. (ii) A measured λ-chart crossover exponent that misses
(p−2)/p — then *p* is not the classifying integer, whatever else is true.
(iii) The λ-chart exponent moving under an explicit reparameterization of ε —
then the invariance claim is simply false.

---

### D2 — Floor 4 is not a floor, it is the gauge group

**Engine:** gap prediction — the map's [sharpest open question](../SYNTHESIS.md) §7.1.
**Novelty: N2 for the architectural reading; N0–N1 for the group analysis, as its
prior-art note warned. Status: ⟳ WORKED 2026-07-26 —
[`derivations/D2-gauge-of-the-tower.md`](../derivations/D2-gauge-of-the-tower.md)
+ [`experiments/D2-gauge-group/`](../experiments/D2-gauge-group/).**

> **⟳ Restraint pass (2026-07-26): the P0 is answered, and the answer is that
> the question presupposed too much.** Neither a fourth floor nor floor 1 in
> disguise: the scheme layer is the tower's **structure group**. Make the two
> groups explicit — **G_diff** (reparameterizations smooth *at* the singular
> point) and **G_pow** (φ ~ ε^a: smooth away from it, not at it, so
> G_diff ⊊ G_pow with the enlargement living entirely on floor 3). Then RG
> eigenvalues are G_diff-invariant by conjugation (verified to 5.3e-15) and
> G_pow-covariant as y → a·y (verified to ≤2.4e-12), which is **exactly D1's
> chart order's behaviour** — so the log-ratio signature is the transformation
> datum of G_pow modulo G_diff, and a transformation parameter is not a fact on
> any floor. **The chart-free residue is one integer**: signs, counts and ratios
> are three faces of the codimension p − 2 — the coefficients that must be tuned
> to sit on the singularity, the relevant RG directions, and the reciprocal of
> β/k. Measured on full models: β/k = **0.5000** (p = 4) and **0.2503** (p = 6)
> against 1/(p−2), while β spans 4× and k spans 2×. **So what was under the
> fourth floor was D1's *p*.** The counter-horn survives where the derivation
> said it would — "which perturbations are relevant" is a claim about a *sign*,
> and signs are G_pow-invariant, so the predictive work is real and lives in the
> non-gauge part. Bonus: it explains `FLOORS.md`'s unexplained asymmetry —
> **floor 2 collapses because G_pow = G_diff away from the singularity; floor 3
> stratifies because the group enlarges exactly there.** And it settles the worry
> D1 left open: **within a domain exponents are facts (universality is a G_diff
> statement); across domains only ratios, signs and counts are.** Honest limits:
> most of the experiment is a theorem check, both at-risk legs are physics, the
> common-a commitment is load-bearing (independent per-direction re-charting kills
> the ratios and leaves only signs), and the G_diff half is Wegner's nonlinear
> scaling fields in other words.

[`FLOORS.md`](../invariants/FLOORS.md) §4 found that four things refused the tower
and refused it *the same way*: their invariant is a **log-ratio** —
log(multiplicity) over log(rescaling) — rather than a derivative of Φ. S5's
ln n₀/ln(t+1), a fractal's ln N/ln b, RG eigenvalues, and bookkeeping identities.
The repo proposed these constitute a fourth floor, the "scheme layer," and named
the live question as whether they instead collapse into floor 1.

**The claim: neither. They are the chart order *k* of D1.**

Note what *k* actually is:

```
        k  =  d ln λ / d ln ε
```

log-response over log-rescaling — **the floor-4 signature exactly**. A fractal
dimension is the chart order of a self-similar map; an RG eigenvalue is the chart
order of the coarse-graining map; S5's type-R exponent is the chart order of a
decoder recursion; double-entry accounting is the degenerate case k = 0, conserving
because the chart is constant. If D1 holds, these are not a *layer of the tower* at
all — they are the **reparameterization data relating one description of the tower
to another**, i.e. its gauge group. That is why they refused floors 1–3: a gauge
parameter is not a fact on any floor. It is also why they all had the same
signature, which a genuine new floor would have no reason to produce.

This dissolves the P0 rather than answering it, and it makes a commitment the
"fourth floor" reading does not: **scheme-layer quantities must be removable.**
A floor is a place where facts live; a gauge is something you can chart away.

**Falsifier — two-sided.** (i) A scheme-layer invariant that does *predictive work
which survives re-charting* — a log-ratio quantity that cannot be absorbed into a
coordinate choice — restores the fourth floor and kills this. (ii) Conversely, an
invariant of the description map whose signature is *not* a log-ratio breaks the
identification in the other direction. Note that horn (i) is a real risk: an RG
eigenvalue predicts which perturbations are relevant, and it is not obvious that
survives being called gauge.

---

### D3 — The ladder is a chart-invariance count

**Engine:** negative space — no cross-domain relation in this repo has ever
survived as a bare exponent.
**Novelty: N2 claimed; N0–N1 delivered on the surviving half, as the prior-art
notes required in advance. Status: ⟳ WORKED THREE TIMES, INDEPENDENTLY —
FALSIFIED all three times, by three different experiments, no two sessions
aware of the others.
[`experiments/D3-chart-vs-ladder/`](../experiments/D3-chart-vs-ladder/) (2026-07-27),
[`experiments/D3-ladder-as-quotient/`](../experiments/D3-ladder-as-quotient/)
(2026-07-28), and [`experiments/D3-ladder-invariance/`](../experiments/D3-ladder-invariance/)
(2026-07-30). All three agree the biconditional is false and disagree only on
what to say instead; all three restraint passes are kept below, in date order.**

> **⟳ Restraint pass (2026-07-28): falsified on its own registered falsifier, and
> the replacement is smaller but measured.** The chart is *n*, the number of
> contributions, so D7/D8 apply directly to the
> [ladder-vs-transfer harness](../experiments/ladder-vs-transfer/). **The chart-free
> residue does not separate the domains that transfer from the one that does not.**
> Its distances from the reference are 0.0081 / 0.0120 / 0.0327 for L4 / L3 / L2 —
> all the size of the seed spread — and their **ordering scrambles across every
> sampling setting tried**, with L2, the domain that fails, coming out *closest* at
> the best-estimated one. Transfer skill over the same rungs is 0.033 / 0.484 /
> 0.916 / 0.894: a factor of 28, stable to ±0.02 over 8 seeds. That is horn (i)
> exactly — **an L2 correspondence that is chart-invariant and still fails to
> transfer.** The *count* reading fails too: rank is 1 for every aggregating domain
> and **0** for the non-aggregating one, so it takes two values across four rungs
> and separates the boundary that matters least.
> **What does place the boundary is the bare exponent 1/α**, which orders all four
> rungs exactly as transfer does with a 30× gap at L2/L3. Not a paradox: aggregation
> composes additively, so n ↦ n^a breaks it (defect **0** at a = 1;
> **0.293 / 0.500 / 0.414** at 1.5 / 2 / 0.5 — [P-D](../experiments/PD-allometry-reduction/)'s
> leg F with the count in place of the mass). **G_pow was never available, the chart
> is pinned, and by [D2](../derivations/D2-gauge-of-the-tower.md)'s rule (i) the
> magnitudes are facts.** So D3 assumed the ladder lives on the *across-domains*
> half of D2's sentence; on this harness it lives on the *within-domain* half.
> **The replacement:** transfer here is predicted by **basin membership**, which is
> a claim about magnitudes being *equal*, not about ratios — and that fits what
> [paper 1](../paper/transfer-cliff.md) found and D3 could not explain. A quotient
> story predicts a step; a basin story predicts a **ceiling**; the ceiling is what
> was measured, because more data cannot move an exponent into another basin.
> **Honest:** one harness and one family, so this refutes D3 as stated and does not
> show that no chart-invariance reading works — the real test is a family whose
> chart is *not* pinned, and this experiment does not contain one. Four rungs cannot
> support a coefficient, so the argument is the pattern of ties plus the
> 30×-versus-scrambling-noise contrast. **No registered tolerance was missed, the
> first time in this arc**; one unregistered separation constant in the code is
> disclosed in the write-up.
>
> **Note on what this stone could still use.** D3's own statement leans on the
> transfer *cliff* — "the jump exactly at L2/L3", "a quotient is not a matter of
> degree". Paper 1 had already **retracted** that step reading (L1→L2 = +0.451 ≈
> L2→L3 = +0.432), so the sharpness argument was dead before the run and the
> registration recorded that it did not get to use it.

> **⟳ Restraint pass (2026-07-27, on a separate branch, before the run above and
> unaware of it): the biconditional dies, and so does the reading
> it was attacking.** Built both off-diagonal cells the falsifier below names, by
> crossing the [ladder-vs-transfer](../experiments/ladder-vs-transfer/) harness
> with a chart factor (B records on y ↦ sgn(y)|y|^a, D1/D2's G_pow on the
> measurement axis) and a statement factor (shape of Y, chart-dependent, vs shape
> of ln|Y|, chart-free).
> **The registered falsifier fired**: with the claim stated chart-freely the low
> rungs still fail — L2 = **0.373**, L1 = **0.037** against L3/L4 at 0.833/0.816 —
> so chart-invariance is **necessary but not sufficient**. **The rung-label reading
> fails too**: with the mechanism untouched but the claim chart-dependent, L3
> collapses 0.916 → 0.000 and at a = 0.7 the word-only L1 (0.723) **beats** the
> theorem-backed L4 (0.565).
> **Survivor — a two-factor claim:** transfer needs a shared mechanism **and** a
> chart-free statement of it; the ladder measures the first only. Sharper form:
> **chart-freedom is the precondition under which the ladder is predictive at
> all** — Spearman(rung, skill) is +0.80 in *every* chart under a chart-free claim,
> and runs +1.00 → −0.80 under a chart-dependent one. Note a = 0.85, where the
> ordering is nominally perfect while the **L2/L3 separation collapses** to 0.013
> (0.756 vs 0.769, against 0.43 undistorted): rank correlation alone would have
> missed it. Against [paper 1](../paper/transfer-cliff.md)'s measured ceiling
> (0.920), chart-freedom also has a **price** — 0.833 where the shared-chart
> claim reaches 0.916, i.e. invariance buys robustness, not maximal skill.
> **Revises an existing result:** [ladder-vs-transfer](../experiments/ladder-vs-transfer/)
> lives entirely in the shared-chart cell and never said so; its finding is
> conditional on a shared measurement chart. Also mostly retires
> [S22](./SPECULATIVE.md). Process deviation on record: **no PREREGISTRATION.md**
> — the design and opposing predictions were fixed before the run, but only the
> stone's own falsifier was formally registered, and backdating a file would be a
> fabrication.

> **⟳ Restraint pass (2026-07-30, on a third branch, aware of neither run above):
> D3's own test passes and the biconditional is still false.** The per-rung
> invariance measurement is the **aggregation chart
> order** H = d ln s(n)/d ln n (s = IQR of the n-aggregate), computed inside one
> domain with no reference to the other's samples; the cross-domain quantity is
> the ratio r = H_B/H_A, mismatch m = |r − 1|. Measured: H = **0.5006** (A),
> 0.5037 (L4), 0.4974 (L3), **0.6985** (L2), −0.0011 (L1). m predicts the archival
> transfer skills at **R² = 0.998** against **0.869** for the ordinal rung label,
> and it **ties L3/L4** (0.006 vs 0.007) where the label predicts L4 > L3 and the
> measurement says −0.008. Forcing a mismatch is interventional and works:
> re-charting only B by φ_a(x) = sign(x)|x|^a collapses skill from 0.894 to
> **0.239 / 0.091 / 0.000** at a = 0.5 / 1.5 / 2. **Then the registered attack
> fires.** Increments X_i = U·z_i with a shared lognormal factor U of coefficient
> of variation c are finite-variance, exchangeable-not-independent, and hold
> **m = 0.012 at every c** — while transfer sweeps **0.935 → 0.875 → 0.640 →
> 0.003 → 0.000**, below the L1 rung by c = 1. Each c is a *bona fide fixed point*
> of the aggregation map, not slow convergence: shape distance between n = 64 and
> n = 1024 is 0.006–0.025 (the sampling floor) while distance to A's Gaussian is
> unchanged in n. **So the aggregation map has a one-parameter continuum of fixed
> points all sharing the eigenvalue H = ½: the exponent labels the eigenvalue, not
> the fixed point.** Chart-invariance in a ratio is **necessary, not sufficient**,
> and D3's explanation of the cliff's *sharpness* ("a quotient is not a matter of
> degree") is directly contradicted — the quotient is fixed and transfer is
> continuous. What survives is the forward direction, which the prior-art note
> registered in advance as **N0–N1** (it is IRM's thesis in this repo's
> vocabulary). **The by-product is the valuable part:** this is the first measured
> case where the residue's ratio is matched and the objects still differ, which
> sharpens [`FLOORS.md`](../invariants/FLOORS.md) §4's live question —
> *the residue is the fixed point of the description map, and the ratio is only its
> eigenvalue*; where the fixed-point set is a discrete list (a floor-3 germ, where
> normal-form theory supplies one) the eigenvalue suffices and the residue looks
> like an integer, and where it is a continuum no finite set of ratios can
> classify. **Vindicates the ladder against its own reduction:** B★ shares the
> surface form *and* the exponent and still fails, and the only criterion in the
> repo that catches it is the L2/L3 mechanism question, because what B★ breaks is
> independence — part of A's mechanism, and not a coordinate choice. Honest limits:
> one invariant family, synthetic, the probability content is textbook (normal
> variance mixtures, noted in the prior-art note before the run), **P2's 1e-6
> threshold was mis-registered** (measured 3.6e-4 while the bare H spans 6×, so the
> verdict file records a failure the substance does not have), and P5's common-a
> half missed its registered threshold because **transfer skill's own normalizer is
> chart-dependent** — re-normalized by the in-chart sampling floor it is preserved
> at 1.54–1.88× against 3.4–11.5× for a one-sided re-chart.

If D1 is right, "does this correspondence transfer?" has a mechanical answer:
**it transfers iff it is chart-invariant.** Which would mean the
[ladder](../METHODOLOGY.md) is not a scale of epistemic quality but a count of how
many coordinate choices have been quotiented out — L2 (same form) is a statement in
some chart; L3 (same mechanism) is a statement about the chart-free content.

This makes the [transfer cliff](../experiments/ladder-vs-transfer/) — measured at
0.03/0.48/0.92/0.89, with the jump exactly at L2/L3 — not a curiosity but the
signature of a quotient: nothing transfers until the gauge is removed, and then
everything does. It also predicts the cliff's *sharpness*, which the original
experiment observed and did not explain: a quotient is not a matter of degree.
Compare [S22](./SPECULATIVE.md), which conjectured the ladder is a
renormalization scale; D3 is the sharper version, since RG flow is a chart change.

**Falsifier:** an L2 correspondence that is chart-invariant and still fails to
transfer, or an L3 one that transfers while remaining chart-dependent. Either
breaks the identification. **Test:** the ladder-vs-transfer harness already exists;
add a chart-invariance measurement to each rung and check it predicts the transfer
score better than the rung label does.

---

### D4 — Amplitudes transfer, exponents don't, and the asymmetry is one-directional

**Engine:** residue mining across every experiment in the repo.
**Novelty: N1–N2 claimed; N0 for what survived. Status: ⟳ RUN 2026-07-27,
FALSIFIED — [`experiments/D4-amplitude-vs-exponent/`](../experiments/D4-amplitude-vs-exponent/).**

> **⟳ Restraint pass (2026-07-27): the axis is a confound, and the stone cites its
> own counterexample below.** A prospective battery — four systems, seven
> quantities, all fixed before measuring and all reported, each labelled *kind*
> (amplitude/exponent) and *chart* (free/dependent) in advance — separates cleanly
> by **chart** and not at all by **kind**: on the fold/SIS pair, chart-free
> quantities spread 0.0–0.8% and chart-dependent ones 66.7–70.1%, while amplitudes
> span 0.8–70.1% and exponents 0.0–66.7%. An **amplitude fails at 70.1%** and two
> **exponents transfer exactly**; the failing amplitude's ratio was registered in
> advance as 3^{2/3} = 2.0801 and measured **2.0801**.
> **The audit is worse for the stone than the battery.** Every amplitude cited in
> the table above is a dimensionless product of *conjugate* quantities — the
> chart-free construction — and every exponent is a *bare* one: the sample was
> confounded on a property nobody was tracking. And the confound is not even
> perfect. **[P-A](../experiments/PA-spectral-gap/)'s Kuramoto constant
> K_c·λ₂ = 0.410–0.632 is a dimensionless amplitude that does not transfer, and it
> appears in the table above in the row supporting "amplitudes transfer."**
> Meanwhile [P-D](../experiments/PD-allometry-reduction/), which landed after this
> stone was filed, reports an *exponent* transferring with spread **4.0e-15** and
> summarises itself as *"magnitudes invisible, counts not"* — this claim with the
> sign reversed.
> **D4 does not leave a replacement; it collapses into
> [D2](../derivations/D2-gauge-of-the-tower.md) and
> [D3](../experiments/D3-chart-vs-ladder/).** Transfer needs the object to be the
> same *and* the claim stated chart-freely. Novelty of the survivor: **N0** — the
> prior-art note warned that physics holds the *opposite* contrast (exponents
> universal in a class, only amplitude *ratios* universal), and once the confound
> is removed the surviving statement is that same shape. The value was in killing
> a stone that would otherwise have propagated as an independent law.

Tabulate everything this repo has measured across ≥2 domains:

| Quantity | Spread across domains |
|---|---|
| τ·λ_min (S7) | 0.94 ± 0.13 — 14% |
| Λ''·gap (P-A) | 2.0000 — exact; family constants 1.54× |
| r_min·δ² (S5) | 1.32, constant to 0.5% over an 8× gap range |
| channel law F_c/F_eff (S25) | exact to 1e-14 |
| attention = Bayes (S23) | exact to 1.4e-17 |
| **exponents** (S5) | **1.00 → 3.17** |
| **exponents** (S7) | **−½ / −1 / −2** |

Dimensionless products come in at O(1) with single-digit-percent spread or exactly;
exponents span factors of 3. **No counterexample in either direction has been
recorded.** D1 explains why — products of conjugate quantities are
reparameterization-invariant, bare exponents are not — but the regularity is
independently checkable and is currently supported by selection-prone evidence: we
kept the relations that worked.

**Falsifier:** a cross-domain bare exponent that transfers tighter than the products
do — for instance a genuinely domain-free critical exponent measured in two fields
with no shared universality class. **Honest caveat:** this stone's evidence is
assembled retrospectively from results that were kept *because* they held, so it
should be tested prospectively before being believed at all.

---

### D5 — Does *p* obey a sum rule?

**Engine:** gap prediction — if *p* classifies, it should have arithmetic.
**Novelty: N3 claimed; N0–N1 delivered. Status: ⟳ RUN 2026-07-28 —
[`experiments/D5-degeneracy-arithmetic/`](../experiments/D5-degeneracy-arithmetic/).**

> **⟳ Restraint pass (2026-07-28): confirmed, and it confirms what was never in
> doubt — as the registration predicted.** The literal reading (coalescence) is
> answered by singularity theory: **codimension adds**, two folds give a cusp,
> p_composite = p₁+p₂−2. Thom and Arnold; **N0**, exactly as this stone's own
> prior-art warning said. The live reading exists only because
> [D6](../experiments/D6-support-singularities/) showed *p* was the q₁ = 2 slice
> of a pair: with Φ carrying more than two terms the prediction is a
> **staircase**, each higher term contributing a plateau at 1 − q₁/q_j.
> **The arithmetic is enumeration — terms queue, they do not combine.** Eleven
> plateaus across five systems land within **0.0068** of prediction, including a
> genuine three-step staircase (0.5068 / 0.6645 / 0.7452), and the ratio rule
> (1−θ_j)/(1−θ_{j+1}) = q_{j+1}/q_j holds in all six comparisons. All of that is
> D6 applied repeatedly and was **declared an identity before the run**.
> **The one measured thing is the squeeze:** a regime must exceed its visible
> plateau by **≈ 2.25 decades**, consistently (6 → 3.75, 10 → 7.75). Registered as
> "squeezed out below ~1 decade" — the threshold was optimistic by ~2×, which is
> the registration being wrong rather than the claim. It earns its keep by
> converting [P8](../experiments/D1-chart-invariance/P8-REREGISTRATION.md)'s
> failure into a condition: the Blume–Capel sextic plateau never established
> because its regime did not span 2.25 decades.
> **D5 closes this session's line of work without adding a law**, which for a
> stone that predicted exactly this is a legitimate outcome. *(Reconciliation
> note: this was written believing D5 was the register's last unworked stone.
> It was not — D7, D8, D9 and D10 were opened and worked on other branches
> around the same time, unseen by this one, and the register stays open. The
> "closes the register" framing is kept as written, since it records what was
> believed at the time; it is corrected here rather than silently dropped.)*
> Process failure on record: a `pkill` killed the shell not the process, and a
> superseded run overwrote the verdict with stale coefficients — caught because
> two computations of the same system disagreed.

If floor 3 is classified by the degeneracy order *p*, the natural next question is
whether *p* is conserved, additive, or bounded along a sequence of transitions.
Catastrophe theory gives the finite-codimension answer for gradient systems (the
A_k series, with codimension k−1), which is a strong hint that the arithmetic
exists — but it is stated for potentials, and floor 3's objects include supports,
null Fisher directions and non-analyticities of Φ that are not potentials.
Concretely: when a system passes through two transitions in succession, is the
composite degeneracy order p₁ + p₂, max(p₁, p₂), or unconstrained?

**Falsifier:** measure composite degeneracies and find no relation. **Prior-art
warning:** this is the stone most likely to be N0 — the potential case is Thom and
Arnold, and anyone claiming novelty here must first show their object is not a
potential.

---

### D6 — Is there a singularity with no *p*?

**Engine:** negative space.
**Novelty: N2 for the "one classifier" reading; N0–N1 for the formula.
Status: ⟳ RUN 2026-07-27 —
[`experiments/D6-support-singularities/`](../experiments/D6-support-singularities/).**

> **⟳ Restraint pass (2026-07-27): the question presupposed too much, the same
> way D2's did. Support loss is neither a separate class nor p = ∞ — D1 was a
> special case.** Write Φ's two leading terms as A|y|^{q1} + B|y|^{q2} with
> A → 0; the crossover locus is **A_c ~ D^{1 − q1/q2}**. **q1 = 2 is what
> *smoothness* forces**, giving D1's (p−2)/p with q2 = p; **support loss is
> q1 = 1** — a kink or a boundary — where D1's formula is undefined rather than
> wrong. p = ∞ would be a value in the q2 slot; support loss is a different value
> in the *q1* slot. The observable had to change with it: D1's Var·λ/D needs a
> curvature a kink does not have, so distribution *shape* is used instead (excess
> kurtosis, defined at q = 1 → +3.0000 and q = 2 → 0.0000 alike).
> **Three at-risk legs, all passing, and none of them physics** — closing a gap
> D1 and D2 both recorded and neither closed: L1-penalized logistic regression
> (all orders) gives τ_c ~ D^**0.5000** against 0.5000; **M/M/1 has no crossover
> at all**, as registered — kurtosis pinned at 6.0000 across four decades of
> 1 − ρ, spread 0.0111, no locus to fit; and the hard-wall corner q2 → ∞ gives
> **0.9979** against 1, so a boundary is a continuous corner of the same
> classifier rather than a separate class.
> **The classifier is the ratio q1/q2** — precisely the form
> [D2](../derivations/D2-gauge-of-the-tower.md) derived the chart-free residue
> must take, now established on the class D2's codimension argument could not
> reach, so D2's "residue = codimension p − 2" is the smooth-case face of it.
> Honest: P1/P2 are identities and **P2 was mis-registered as at-risk** — the
> third such slip, all the same failure (§4's tautology-by-construction, caught
> by the rule and missed by me three times); the ratio claim is untested on real
> models; the remainder narrows from "all of support-type" to **essential
> singularities only**; the q1 → 0 logarithmic corner (where the density becomes
> a power law) was registered as noted-not-tested and remains so.

D1's classification presumes Φ has a Taylor expansion at the singular point, with
some first non-vanishing anharmonic term. Floor 3 contains objects for which that
is false by construction: support loss (S5's type S), where the singularity is a
boundary rather than a degeneracy, and essential singularities, where every
derivative vanishes. **These have no *p*.** Are they a separate class, or is
p = ∞ the right label and the classification survives with a point at infinity?

M/M/1 at saturation is the cheapest instance: its stationary law is exponential,
its "potential" is linear, and its relaxation rate vanishes quadratically in the
load gap — a floor-3 singularity from operations research with no anharmonic term
to expand. **Falsifier:** exhibit a boundary-type singularity whose observables
follow (p−2)/p for some finite effective p, collapsing the distinction.

---

### D7 — What the residue *is*: eliminate the chart, and the count is n − 1

**Engine:** gap prediction — the successor to the P0, named as the live question in
[`SYNTHESIS.md`](../SYNTHESIS.md) §7.0 and [`FLOORS.md`](../invariants/FLOORS.md) §4.
**Novelty: N1–N2 claimed, and the split is declared up front — N0 for
projectivization, N1 for the Π-theorem reading, N2 only for the cross-domain
identification and the count. Status: ⟳ RUN 2026-07-27 —
[`derivations/D7-the-residue.md`](../derivations/D7-the-residue.md) +
[`experiments/D7-residue-projective/`](../experiments/D7-residue-projective/).**

> **⟳ Restraint pass (2026-07-27): the residue has a general form, and one of the
> map's standing statements is wrong.** The residue is the log-slope vector modulo
> the **diagonal** ℝ⁺ — equivalently the slopes of observables against other
> observables, in which no chart appears. All five at-risk legs pass on substance.
> **The leg that carries the claim** is one estimator, `d ln O_a/d ln O_b`, handed
> three different pairs of measured quantities without modification: it returns
> **0.4996 / 0.2483** against D2's 1/(p−2) on a smooth germ, **0.5000 / 0.5000 /
> 0.6667 / 0.6667** reproducing D6's table on support-type potentials, and
> **0.7495–0.7500** against P-D's 3/4 on a branching scheme with no singularity, no
> Φ and a discrete chart. **The count is measured at n > 2 for the first time**:
> five slope vectors of a full all-orders germ span a *line* (σ₂/σ₁ = 2.96e-3 and
> 3.45e-3), so the quotient is ℝP⁴ and the invariants number n − 1 = 4 — every
> previously known member has n = 2, which is why each looked like *the* residue
> rather than one coordinate among several. **What it corrects:** "the chart-free
> residue is one integer, the codimension p − 2" is the smooth case's arithmetic,
> not the residue's — Φ = A|y|² + |y|^{2π} gives **0.68169** against 1 − 1/π and a
> germ with p = 2 + √2 gives **0.70698** against 1/√2, and a projective space has
> no distinguished rational points. **D2's common-*a* caveat is derived rather than
> stipulated** and exhibited: the same observables and the same estimator give
> σ₂/σ₁ = 2.19e-3 under the diagonal and 0.227 under the product group, where only
> the signs survive. **The scope condition the derivation had to state holds
> sharply** — a chart-derivative is not an observable, transforms affinely, and its
> slope *changes sign* at a = 1/(1 − k) (predicted 3.010, measured −0.0000 at
> a = 3), which a weight-1 quantity cannot do. **And P-D's kink is settled**: the
> min emerges from the exact sum rather than being imposed, the wall sits at
> x = 1.00012, and it is the point [1 : 1] of ℝP¹ — a wall in the residue's own
> space, chart-invariant, with no Φ in its statement.
> **Honest: three registered tolerances were missed** (P2's ratio at p = 6, 6.73%
> vs 5%; P5c's coarse-graining, 1.96e-6 vs 1e-10; P7's kink spread, 4.7e-6 vs
> 1e-6), all three to the finite-window budget §5 of the registration had named one
> section earlier — **a fourth registration slip, and a new kind**: not
> tautology-by-construction but tolerances set from expectation instead of from the
> scope section. A code bug in the kink locator is also on record, caught by a
> diagnostic that got *worse* under refinement. P1/P6 are identities, P4 is a
> control, P5b reuses D6's estimator so it checks the unification rather than the
> ratio, every model is 1-D or separable, and **essential singularities remain
> outside** — the remainder does not narrow.

**The residue.** Three passes reached the invariant residue by three routes and
none of them can state the other two:

| Route | The residue it found | The object it lives on |
|---|---|---|
| [D2](../derivations/D2-gauge-of-the-tower.md) | codimension **p − 2**, measured as β/k | a smooth floor-3 germ |
| [D6](../experiments/D6-support-singularities/) | **q1/q2**, the two leading exponents of Φ | a support-type singularity |
| [P-D](../experiments/PD-allometry-reduction/) | **θ = ln n / −ln(β²γ)** | a branching scheme with *no singularity and no Φ at all* |

"The residue is the codimension" does not cover the third; "the residue is a ratio"
covers all three and says nothing. The register's own §4 warns that stating a known
special case with the constants removed is N0 with extra steps, so a general
statement has to earn its keep by predicting something the three members do not.

**The claim.** Let a singularity — or a description scheme — supply observables
O₁,…,O_n that vary along one control family carried by a chart ε, and write
y_i = d ln O_i / d ln ε for their log-slopes. G_pow acts by ε ↦ ε^a, and it acts on
the whole slope vector by **one common scalar**:

```
        y  ↦  a · y          (every component, the same a)
```

> **D7.** The chart-free content of a floor-3 singularity or a description scheme
> is exactly the image of its log-slope vector in projective space — the ratios
> y_i/y_j and nothing else. Equivalently and more usefully: **the residue is the
> set of log-slopes of observables taken against other observables**,
> d ln O_i / d ln O_j, in which no chart appears. Four consequences, and the last
> three are the content:
>
> 1. **Ratios are the only invariants** (this is the part that is not new).
> 2. **Counting: exactly n − 1 functionally independent invariants**, for any n.
>    This is the Π-theorem with the chart as the single "dimension" — r = 1, so
>    n − r. No member of the residue has ever been measured at n > 2, so the count
>    has never been tested.
> 3. **The residue is not intrinsically discrete.** D2's integer is inherited from
>    Taylor orders being integers in the smooth case, not from the residue. A
>    singularity with incommensurable leading exponents has an irrational residue,
>    which "the residue is the codimension" forbids.
> 4. **The common-*a* commitment is the group, not a caveat.** D2 flagged it as
>    load-bearing and left it as a stipulation. It is the statement that the action
>    is the *diagonal* ℝ⁺; under independent per-direction re-charting the group is
>    (ℝ⁺)ⁿ, every ratio moves, and the residue collapses from n − 1 invariants to
>    the sign vector — which is exactly what D2 observed and could not derive.

The reason the three members look heterogeneous is that each was read in the chart
its own domain supplies. β/k is d ln y\* / d ln λ; q1/q2 is fixed by
d ln A_c / d ln D; θ is d ln B / d ln M. All three are one observable differentiated
against another, and that is what "eliminating the chart" means.

**Prior-art note (written first).** *Old, and squarely so.* That a set of exponents
defined against an arbitrary scale is meaningful only up to overall rescaling is
elementary; quasi-homogeneous singularities have weight vectors normalized by
convention exactly because they live in weighted projective space (Arnold), the
slope of a Newton-polygon edge is q1/q2 by construction, scaling relations
(Rushbrooke, Widom, Fisher) are the statement that certain exponent combinations
are chart-free, and "two independent exponents" is the standard count in critical
phenomena. The Π-theorem is 1914. **Nothing in the mathematics here is new, and
claiming otherwise would be the register's §4 anti-pattern in its purest form.**
*The nearest miss, recorded so it cannot be relabelled later:* dimensional analysis
already gives n − r invariants from n quantities and r dimensions; D7's counting law
is that arithmetic with r = 1, and if anyone has written "the chart is a dimension
and exponents are its Π-groups", D7 is **N0** and only the cross-domain audit
survives.
*What is claimed at N2, and it is narrow:* that D2's codimension, D6's ratio and
P-D's allometric exponent are **the same invariant computed on different slope
vectors** — including in a system with no potential, no singularity and a discrete
chart, where none of the classical statements apply — plus consequences 2–4, which
the three members individually do not imply.

**Falsifier — four-sided, one per consequence.** (i) An observable at a floor-3
singularity whose log-slope transforms with weight ≠ 1 under ε ↦ ε^a — then the
action is not by a common scalar, the residue is *weighted* projective, and the
ratios are not the invariants. (ii) A singularity with n independent measured
slopes carrying more or fewer than n − 1 independent chart-free combinations.
(iii) A demonstration that the residue must be discrete after all — which would
make consequence 3 false and D2's codimension the general statement. (iv) Ratios
surviving independent per-direction re-charting, which would mean the invariance
is an artifact of the estimator rather than of the group.

---

### D8 — The multi-parameter residue is a Grassmannian point, and its rank counts

**Engine:** gap prediction — the question [D7](#d7--what-the-residue-is-eliminate-the-chart-and-the-count-is-n--1) left live.
**Novelty: N1–N2, and the prior-art note is the most deflationary in the register.
Status: ⟳ RUN 2026-07-28 —
[`experiments/D8-grassmannian-residue/`](../experiments/D8-grassmannian-residue/).**

> **⟳ Restraint pass (2026-07-28): the question's premise was about the wrong
> space, and the answer generalizes D7 rather than qualifying it.** *State-space*
> coupling changes nothing — D7's lemma never mentioned the state space. What
> matters is how many **controls** carry the approach. With m of them the slope
> **matrix** Y_{ij} = ∂ ln O_i/∂ ln ε_j transforms as **Y ↦ Y·A^{-1}** under the
> monomial group ln ε ↦ A ln ε, so the residue is the **column space** of Y — a
> point of **Gr(r, n)** carrying **r(n − r)** invariants — and D7's ℝP^{n−1} is the
> **r = 1 slice**. All four at-risk legs pass. **The rank counts the *relevant*
> directions, at a predicted rate**: a cusp with an added sixth-order coupling has
> m = 3 controls and rank **2**, with the discarded singular value vanishing as
> **t^1.988** against the 2.00 its scaling dimension forces — and on the
> support-type class as **D^1.000** against 1.00. *Small is cheap; the rate is the
> claim.* **Orbit dimension = r·m exactly** (4 / 6 / 2 / 9 measured), so the counts
> 5 / 8 / 9 are measured rather than assumed. **Individual exponents span
> 106×–450×** under the group while the column space is fixed — so at m > 1 even
> the *ratios* move and only a subspace survives, which is the m > 1 form of a
> statement [D2](../derivations/D2-gauge-of-the-tower.md) could make only at m = 1.
> The leg that carries the grade is the **support-type** one: relevant/irrelevant
> classification is textbook wherever there is a fixed point to linearize about,
> and there is none there.
> **Honest, and it is a fifth registration slip in a third category.** P1's
> tolerance was set below what its own estimator can express — `arccos` of a
> principal cosine floors at √(machine eps) ≈ 1.5e-8 — so it was unreachable
> whatever the model did; in the sine form the same models give 1e-13 to 1e-16.
> D7 logged setting tolerances from expectation instead of the modelling budget and
> D8 announced a fix; the fix covered the modelling budget and not the
> **estimator's numerical resolution**. Separately the P2 control is not merely
> forced but **vacuous** — an n × 1 matrix's rank is fixed by its shape — and
> "declared forced" is not the same as "has no content". One thing the registration
> failed to anticipate and P4 implies: **the Grassmannian point is exact when every
> direction is relevant and only asymptotic when one is not**, the tilt vanishing at
> the irrelevant direction's own rate (measured t^1.988, matching). Marginal
> directions (weight 0, hence logarithms) untested; **essential singularities remain
> outside** and the remainder does not narrow.

**The residue's third form.** D7 established that with one control the chart-free
content is the log-slope *vector* modulo the diagonal ℝ⁺. But a floor-3 singularity
of codimension c has c control directions, so the one-parameter case is the
exception rather than the rule, and D7's own scope section admitted every germ it
measured was 1-D or a direct sum.

Write Y for the n × m matrix of log-slopes. The multi-parameter form of G_pow is
the monomial group — ε′_k = Π_j ε_j^{A_{kj}}, i.e. ln ε ↦ A ln ε — under which
Y ↦ Y·A^{-1}. Right multiplication by an invertible matrix preserves the column
space and the rank, and nothing else.

> **D8.** The residue of an m-parameter approach is **col(Y) ∈ Gr(r, n)** with
> r = rank Y, carrying **r(n − r)** invariants. Three consequences:
>
> 1. **D7 is the r = 1 slice**, since Gr(1, n) = ℝP^{n−1} and n − 1 = 1·(n−1).
> 2. **r counts the relevant directions.** An irrelevant control's column vanishes
>    as the singularity is approached, at the rate its scaling dimension sets, so it
>    contributes nothing to the rank.
> 3. **Individual exponents are not invariants once m > 1.** Only the subspace is.
>    At m = 1 this reads "the ratios survive"; at m > 1 the ratios move too.

**Prior-art note (written first, and it is the most deflationary here).** Relevant,
marginal and irrelevant perturbations classified by scaling dimension is textbook
renormalization group — Wegner, Fisher, every book on critical phenomena — and that
an irrelevant coupling drops out of the leading asymptotics is the *content* of the
word. Quasi-homogeneous weight vectors, Newton polyhedra and the A_k unfoldings used
here are all classical. **The nearest miss, recorded so it cannot be relabelled:**
if anyone has written "the exponent data of an m-parameter approach is a point of
the Grassmannian and its rank counts the relevant directions," D8's geometry is
**N0** and only the cross-class audit survives. The honest prior is that a
specialist would call the smooth half a restatement. What is claimed: the *count*
r(n−r); that r is measurable from observables alone without knowing the fixed point;
and that both hold on the support-type class, where there is no fixed point, no flow
and no scaling field for the textbook argument to use.

**Falsifier — four-sided.** (i) The slope matrix failing full rank when every
control is relevant. (ii) The irrelevant column vanishing at a rate that is *not*
its scaling dimension — then r counts numerical negligibility, not relevance.
(iii) Orbit dimension ≠ r·m, which breaks the quotient and the count together.
(iv) Individual exponents surviving the group — then the group is smaller than
GL_m, the singularity supplies a canonical basis of control directions, and the
residue is richer than a subspace. Horn (iv) would replace the count rather than
merely kill it, and is the most informative way for this to be wrong.

---

### D9 — Does chart-invariance predict transfer on an *unpinned* chart?

**Engine:** gap prediction — the half [D3](#d3--the-ladder-is-a-chart-invariance-count) could not reach.
**Novelty: N1–N2 at best; the parts are D3's and D7's and the composition is what
would be new. Status: ⟳ RUN 2026-07-28 — **INCONCLUSIVE**,
[`experiments/D9-unpinned-chart-transfer/`](../experiments/D9-unpinned-chart-transfer/).**

> **⟳ Restraint pass (2026-07-28): the transfer leg fails on its registered
> thresholds, and the fault is the design rather than the measurements.** D3
> refuted the chart reading on a harness whose chart is a **count**, pinned by
> additivity — so it said nothing about the regime the chart apparatus was built
> for. D9 rebuilt the same four rungs around a distance-to-threshold, with **every
> domain supplying its own coordinate**, which is the thing D3's harness could not
> vary. **The residue legs pass cleanly:** same-class domains sit at **0.0009** and
> **0.0020** from the reference despite coefficients differing up to 18× *and*
> different charts, the different-class one at **0.2606**, stable to four decimals
> across three windows and two resolutions; and the bare exponent behaves exactly
> as predicted, spreading **3.33×** across same-class domains where
> [D3](../experiments/D3-ladder-as-quotient/)'s spread was **1.013×**.
> **But transfer spans 0.938 to 0.988 across the rungs that matter**, against a
> registered < 0.40 for the failing rung. Diagnosed rather than asserted: crossing
> this harness's class boundary (p = 4 → p = 6) moves the fluctuation shape by
> **0.14** in excess kurtosis while the metric's reference sits **2.96** away, and a
> far-tail readout separates the classes only 2:1 where the residue separates them
> 130:1. **So the four rungs are not four rungs**, and "does the residue predict
> transfer" cannot be tested where transfer does not vary. The registration checked
> that transfer and residue were read from *different quantities*, which they are;
> it did not check that the readout had any **range** across the rungs, which is the
> failure that occurred. **D3's open half stays open.**
> **The by-product is worth more than the intended result:** the degeneracy order
> *p* — D1's, D7's and D8's classifier — is **nearly invisible in the shape of the
> fluctuations**. It classifies the scaling structure and little else an observer
> sees directly, which also explains why [D6](../experiments/D6-support-singularities/)'s
> kurtosis estimator worked (it spanned q = 0.5…8) and warns that it is blunt
> between adjacent degeneracies.
> **Honest:** P2 failed, P4 missed its tolerance, P3 is uninformative given P2, and
> only P1 carries weight — and P1 is a re-measurement of D7 in a new coordinate
> arrangement, not a new result. The no-tuning guard held: **the models were not
> changed after the numbers were seen.** The concrete fix is registered in the
> write-up — rungs whose *laws* differ (D6's q₁ = 1 vs q₁ = 2 gives excess kurtosis
> +3.0000 vs 0.0000, a separation 20× larger), with each domain still supplying its
> own coordinate.

**The gap.** D3 established that on a **pinned** chart the residue predicts nothing
and the bare magnitude predicts everything. The pinning was measured — aggregation
composes additively, so n ↦ n^a breaks it — and by
[D2](../derivations/D2-gauge-of-the-tower.md)'s rule (i) magnitudes are facts
wherever that holds. **That leaves the complementary regime untested**, and it is
the regime [D1](../experiments/D1-chart-invariance/) and
[D7](../experiments/D7-residue-projective/) were built in: a genuine
distance-to-threshold, where G_pow *is* available and no coordinate is canonical.

> **D9.** Where the chart is unpinned, a correspondence transfers iff its
> chart-free content is shared — so the residue predicts transfer and the bare
> exponent does not, exactly inverting D3. If both hold, then whether the ladder is
> a chart-invariance count is **not a fact about the ladder** but about the chart:
> the additivity test says in advance which regime a domain is in.

**Prior-art note.** The models are classical (generalized Gaussians, A_{p−1} germs,
overdamped gradient dynamics) and the chart machinery is D1's and D7's. **D9
re-derives none of it and is not evidence for it.** What would be new is only the
*contrast between two harnesses* with the pinning test predicting which way each
falls — N1–N2 at best, and the register should say so rather than let a
two-harness comparison read as a law.

**Falsifier.** (i) The residue failing to order transfer on an unpinned chart —
then the chart reading is dead in both regimes, not just D3's. (ii) The bare
exponent working here too — then the pinned/unpinned distinction is not doing the
work the conclusion needs. (iii) **The one that fired:** a harness in which
transfer has no dynamic range across the rungs, which tests neither horn and is a
design failure rather than a result.

---

### D10 — Is there a floor 0, and is it a composition law?

*Numbering note: worked 2026-07-29 on a branch that opened it as "D7", unaware
that [D7](#d7--what-the-residue-is-eliminate-the-chart-and-the-count-is-n--1)
(the residue's general form) had already been claimed the same week on a
different branch. D7 reached main first; this stone is renumbered D10 — the
next free integer once D8 and D9 had landed — on reconciliation, following the
[S25/S26 precedent](../SYNTHESIS.md). No claim below changed, only the label
and the file paths it is worked under.*

**Engine:** gap prediction — the tower's base floor takes an input nobody has
named. **Novelty: N1 claimed** (every ingredient is old; the composition into a
layer of this map is what is new), **with one N2 candidate flagged in §3 below.**
**Status: ⟳ RUN 2026-07-29 —
[`experiments/D10-composition-lens/`](../experiments/D10-composition-lens/),
[`derivations/D10-composition-lens.md`](../derivations/D10-composition-lens.md).**

> **⟳ Restraint pass (2026-07-29): floor 0 stands, N1 confirmed as the honest
> level, and one pre-registered hypothesis was killed by its own control.**
>
> **C2 holds and establishes the priority.** Six statistics of one charge, tilted
> to equal informativeness: the ensemble family closes for **exactly** the additive
> ones (≤**3.2e-14**) and none of the others (≥**8.8e-4**). Linearity is refuted by
> 3Q−7 (not linear, closes anyway — so the rule is *affine in an additive charge*),
> monotonicity by three rows that have it and fail, convexity by Q² and √Q failing
> identically at opposite curvature. The leg contains **no dynamics and no group**,
> so the criterion cannot be a consequence of floor 1 — that, and not the
> arithmetic, is what makes this a layer underneath.
>
> **C4, the only at-risk claim, survives on its sharpest number.** Curie–Weiss,
> exact: δ₂ = **0.00240 / 0.29364 / 0.50010** against 0 / 1−2^{−½} = 0.29289 / 0.5,
> with Var ~ N^1.022 / N^**1.504** / N^2.002. The middle value is neither 0 nor ½
> and is inherited from a critical exponent, so **criticality is an order-2
> extensivity failure**; SSB reaches the same order by a different mechanism
> (mixture, not anomalous scaling), which the bare statement "χ diverges" cannot
> tell apart. Order 0 fails for mean-field q=3 with defect ~N^**1.0252** and c<0
> over **68.6%** of the energy range, so Φ\* is the concave hull and **floor 2's
> Legendre face breaks where composition does**. Heavy tails have no order at all.
> P-B is retrodicted as this condition's order-2 clause.
>
> **⟳ Correction (2026-12-08, [D13](#d13--does-the-order-0-exponent-interpolate-with-range-and-what-is-the-091),
> [recheck](../experiments/D10-composition-lens/recheck_leg_B.py)).** The order-0
> numbers in the previous paragraph, ~N^1.0252 and 68.6%, are a sparse-level
> artifact (the level e = −1/4 has three compositions). Thermodynamically the gap
> is **0.00113 per site**, on [−1/4, −1/6], with c < 0 on **14.2%** of e. It is
> still extensive, so exponent 1 holds asymptotically, but D10's sizes don't
> measure it. "Φ\* is the hull" and the q=2 control stand.
>
> **C3 answers [`FLOORS.md`](../invariants/FLOORS.md) §4's live question** — the
> residue is the invariant content of the largest group ⊎ fails to pin — but only
> after the audit **forced a correction** to the rule as first written (a chart is
> pinned when its variable is additive *or dual to one*; reduced temperature is
> intensive and its exponents are facts because energy is additive). One row the
> audit was not designed for passed anyway: the RLCT is read off ln n, samples are
> additive, so λ should be a fact — and independently is one.
>
> **What died.** "Long-range ⇒ non-additive" is **false**: mean-field q=2 is
> equally long-range and its defect is *exactly zero*. The control was added before
> the run precisely because q=3 confounds long-range with first-order, and the
> confound was real. Surviving statement: **long range opens the possibility, a
> first-order transition realizes it.**
>
> **Honest.** Two registered items failed — leg C's growth exponent (+1.00
> registered, −0.87/−1.51/−1.82 measured; killed by the tilt normalization I
> introduced to remove a free knob) and leg D3's discriminator (mis-stated: the
> Gaussian control's spread is set by sample count, not N). Legs A and E1 were
> **declared identities before the run** and carry no weight. The forceful
> short-range control — an interacting model in d ≥ 2 where the defect should scale
> as the surface, N^{(d−1)/d} — is **not run** and is the cheapest next test. The
> mereology half of the claim (that the decomposition into parts is selected by the
> dynamics) is argued and **measured nowhere**. Three code bugs were found before
> the numbers were trusted; the first two made the *short-range control* the
> steepest riser in the table, which is what exposed them.
>
> **Novelty verdict: N1, as the prior-art note defaulted.** C1 is Cauchy, C2 is
> Koopman–Pitman–Darmois, the order-0 physics is Ispolatov–Cohen and Touchette.
> The N2 candidate — floor 3's members indexed by the failing order — is
> *supported* but not established as unstated elsewhere; the large-deviation
> literature is close enough that the nearest-miss warning stands.

#### 1. The gap

[`symmetry-sector.md`](../derivations/symmetry-sector.md) derived floor 1: the
conserved charges are the natural parameters of long-time ensembles — symmetry
fixes *which quantities exist* before Φ predicts with them. The derivation takes
the group G as given. **Nothing in this repo says where G comes from**, and there
is no outside to hand it over: a cross-domain map has no privileged observer, and
neither does any of the systems it maps. So either the base floor is a brute
input, or something is under it.

The suspicion that something is: three separate results already reach past floor 1
for a *composition* fact and none of them names it as one.

- [P-D leg F](../experiments/PD-allometry-reduction/) killed `G_pow` for allometry
  because **mass is extensive** — under M → M^a masses stop adding.
- [D2 §7](../derivations/D2-gauge-of-the-tower.md) reconciles universality with
  chart-gauge because reduced temperature "enters the Hamiltonian linearly", i.e.
  because **energy is additive**.
- [`symmetry-sector.md`](../derivations/symmetry-sector.md) §2's charges — energy,
  particle number, momentum — are, without comment, **exactly the additive ones.**

Three arrivals, one unnamed object. That is the same shape as the five arrivals at
the singular set of ∇²Φ, which turned out to be the tower's top.

#### 2. The claim

> **Floor 0 is a composition law: a rule ⊎ for putting two instances of a system
> side by side, together with the decomposition into parts that ⊎ recombines.
> It is prior to floor 1, it is constructed from the inside, and it must be
> maintained. The tower's three floors are its consequences and its failure
> orders.**

Four consequences, each separately checkable:

- **C1 — the hub's form is forced.** Independent parts multiply, Z(A ⊎ B) =
  Z(A)Z(B). Demand a continuous scalar summary that *adds* under ⊎ and you get
  Φ = c·ln Z uniquely (Cauchy). Φ is not a convenient choice; it is the only
  additive coordinate on a multiplicative composition.
- **C2 — floor 1's selection rule is conservation ∧ additivity, not
  conservation.** For the ensemble family to be closed under ⊎ the statistic in
  the exponent must be additive. Conserved-but-non-additive quantities exist
  (Casimirs — L², any nonlinear function of an additive charge) and they never
  appear as natural parameters. This **corrects** `symmetry-sector.md` §2, which
  states the rule as conservation alone.
- **C3 — the composition law pins the chart, and that is what the residue is.**
  A control variable that is additive under ⊎ cannot be re-charted by x → x^a
  without breaking additivity, so `G_pow` is unavailable and its exponents are
  facts; a variable with no composition law (a bare distance-to-threshold) keeps
  `G_pow` and only ratios, signs and counts survive. This is a candidate general
  answer to [`FLOORS.md`](../invariants/FLOORS.md) §4's live question, of which
  p − 2 and allometry's θ are the two branches.
- **C4 — maintenance, and the failure orders.** Φ is a cumulant generating
  function, so "Φ is additive under ⊎" is not one condition but one per order.
  Order 0/1 fails for long-range interactions ⇒ ensemble inequivalence ⇒ **floor
  2's Legendre face breaks**. Order 2 fails when the parts stop being independent
  ⇒ Var(M)/N → ∞ ⇒ **that is criticality**, floor 3's most-arrived-at member. No
  order exists ⇒ **heavy tails**, floor 3's other member. On this reading floor 3
  is not a list of singularities but an index of *which order of extensivity
  went*.

#### 3. Prior-art note (written before the work)

**Old, and thoroughly so.** Every ingredient is somebody's textbook.

| Ingredient | Where it already lives |
|---|---|
| Additivity + continuity ⇒ logarithm | Cauchy's functional equation; Shannon 1948 / Khinchin / Rényi entropy axiomatics; Aczél |
| Extensivity as the precondition for a thermodynamic limit | Ruelle 1969; Fisher; Lieb–Lebowitz (stability + tempering) |
| Long-range ⇒ non-additive ⇒ ensemble inequivalence, non-concave S(E), negative specific heat | Ispolatov & Cohen 2001; Ellis–Haven–Turkington 2000; Touchette 2009; Campa–Dauxois–Ruffo 2009 |
| Legendre transform recovers only the concave hull | standard convex analysis; Touchette 2009 |
| Sufficient statistics of fixed dimension ⇒ exponential family with an **additive** statistic | **Koopman–Pitman–Darmois** — this is C2, already a theorem in statistics |
| GGE is built from **local** charges, and local means additive | Rigol et al. 2007; Vidmar & Rigol 2016 |
| χ = Var(M)/N diverging at T_c | every stat-mech course |
| The decomposition into subsystems is selected by the dynamics, not given | quantum mereology: Zanardi 2001; Tegmark 2015; Cotler–Penington–Ranard 2019; Carroll & Singh 2021 |

**So the honest default is N1**: known laws from statistics, statistical mechanics
and quantum foundations, correctly composed. C1 and C2 in particular are N0 —
Koopman–Pitman–Darmois *is* C2, and anyone who calls C2 new has not read it.

**The one N2 candidate.** C4's indexing claim — that floor 3's members are
distinguished by the *order* at which extensivity fails, and that this is the same
list the tower arrived at by five independent routes — is a relation between this
repo's measured architecture and a standard condition, and it is not a statement
either field owns. It is also the only part that could be wrong.

**Nearest miss, recorded so it cannot be relabelled.** If someone has written
"non-extensivity classified by the order of the failing cumulant" — plausible, the
large-deviation literature is close — then C4 is N0 too and D10 is a bookkeeping
result: a layer correctly named, nothing discovered.

#### 4. Falsifiers

1. **A natural parameter with a non-additive conjugate.** A genuine long-time
   ensemble parameterized by a conserved quantity that is *not* additive (and not
   affine in one). Kills C2 and with it the claim that floor 1 takes an input.
2. **A chart-invariant exponent in a variable with no composition law**, or a
   gauge exponent in an additive one. Kills C3.
3. **Criticality without order-2 non-extensivity** — a divergence of ∇²Φ where
   Var(M)/N stays bounded, or an extensivity failure at order 2 with no floor-3
   object at it. Kills C4, the only at-risk part.
4. **A system with no composition law that still has a Φ.** Kills the priority
   claim outright: floor 0 would be optional rather than prior.

#### 5. Where it is worked

Derivation: [`derivations/D10-composition-lens.md`](../derivations/D10-composition-lens.md).
Experiment: [`experiments/D10-composition-lens/`](../experiments/D10-composition-lens/).

---

### D11 — Reconciling the residue: one structure, three descriptions

**Engine:** gap prediction — [`SYNTHESIS.md`](../SYNTHESIS.md) §7.0(iii) flagged
this explicitly as the register's next question, after a branch-reconciliation
pass turned up three independent accounts of "what the residue is in general"
that had never been checked against each other.
**Novelty: N1 claimed** (recombination of known results, correctly composed —
see the prior-art note, which names the exact test that would demote even the
one derived consequence to N0).
**Status: ⟳ RUN — all four registered predictions pass, three to
machine-epsilon precision.**
[`derivations/D11-residue-reconciliation.md`](../derivations/D11-residue-reconciliation.md),
[`experiments/D11-residue-reconciliation/`](../experiments/D11-residue-reconciliation/).

> **⟳ Restraint pass: the three accounts are not competing — they are one
> structure (a description map's linearization at a fixed point) recovered
> three times, plus one boundary strong enough to prove rather than only
> observe.**
>
> **D7/D8's residue is the projectivized eigenvalue vector of that
> linearization**, made literal: when a family of systems is generated by
> repeated application of a description map T with fixed point x*, log-slopes
> of observables against the approach parameter are (up to the common scalar
> D7 already isolated) eigenvalues of DT(x*) restricted to the directions the
> observables probe. This is an identity given D7's own hypotheses, not a new
> claim — D2's own R1–R3 legs already were RG eigenvalues read as critical
> exponents; this names what they, D7 and D8 had in common.
>
> **D3-ladder-invariance's "fixed point, ratio as eigenvalue" is the
> literature's own frame for exactly this**, not a fourth construction:
> stable laws and the Gaussian are fixed points of a renormalized-convolution
> operator (Jona-Lasinio 2001; Calvo–Cuchí–Esteve–Falceto 2010), which is
> literally the map D3's own aggregation harness iterates without naming.
>
> **Proved, not merely observed:** for that map, *any* law of U makes the
> scale mixture X = U·Z an exact fixed point (S_n =_d √n·X for every n),
> giving an explicit, infinite-dimensional continuum of genuinely distinct
> laws sharing one eigenvalue (H = 1/2). Measured to confirm the estimator
> — not the identity, which is proved — faithfully recovers a known exact
> value once Monte Carlo noise is removed: **every deviation from 0.5 is at
> the machine-epsilon floor (≤ 1.7e-16)** across 5 mixture configurations and
> 2 observables, registered tolerance 1e-6. **The falsifiable core:** a
> scale-invariant shape statistic — by construction exactly the direction
> tangent to the fixed-point set, hence predicted invisible to the residue —
> varies by **208%** across the same 5 configurations (registered bar: 15%)
> while staying exactly n-invariant (≤ 1.1e-14) throughout, targeted in
> advance rather than found post hoc as D3's original counterexample was.
>
> **D10 is not a fourth account.** It answers a different question — which
> variables carry an eigenvalue structure at all — checked here on a variable
> (an aggregate count) the register had not applied it to: additive under
> concatenation, hence pinned (G_diff), hence the shared exponent is a *fact*
> here, matching [D3-ladder-as-quotient](../experiments/D3-ladder-as-quotient/)'s
> independent finding on the same harness.
>
> **Honest scope.** One setting only: a single control, a linear (exactly
> solvable) description map. D8's m > 1 Grassmannian case and a description
> map with genuine nonlinear dynamics are both untested, named as the next
> probes. Graded **N1**: the RG-eigenvalue/exponent identification and the
> CLT-as-RG-fixed-point picture are both textbook (prior-art note, written
> first); what is not previously stated is the specific cross-connection of
> this repo's own D7/D8/D10/D3 results, and the closed-form proof that the
> residue's blindness is a general boundary of the construction rather than
> a property of D3's one accidental example.

**The claim.** A "description map" T on a space of systems, with a fixed
point x* (T(x\*) = x\*). Near x\*, the approach is governed by the
linearization DT(x\*), whose eigenvalues split into relevant, irrelevant and
marginal by the standard RG classification. **The tower's residue is the
projectivized eigenvalue vector of DT(x\*)** — D7/D8's ray or Grassmannian
point exactly — **on whichever variables D10's composition-pinning criterion
leaves free to re-chart.** Because it is built from log-slopes alone, the
residue is provably blind to any direction *tangent to the fixed-point set*:
a parameter that moves between fixed points without touching the leading
eigenvalue contributes nothing to any observable's log-slope, by definition.
Where the fixed-point set is a point (the generic floor-3 germ case), this
costs nothing. Where it has positive-dimensional tangent directions — a
"moduli" direction, in the two nearest physics analogues named in the
prior-art note (lines of fixed points from a marginal operator; CFT conformal
manifolds) — the residue is necessary but never sufficient to determine the
fixed point, and no enlargement of the log-slope construction (more
same-kind observables against the same control) can close that gap; only a
transverse measurement (comparing family members directly) can.

**Prior-art note.** Every load-bearing piece is textbook: RG eigenvalues as
critical exponents (Wilson, Kadanoff, Wegner — already D2's own prior art);
the CLT and stable laws as fixed points of a renormalized-convolution
operator (Jona-Lasinio, *Renormalization group and probability theory*,
Phys. Rep. 352 (2001) 439; Calvo, Cuchí, Esteve & Falceto, *Generalized
Central Limit Theorem and Renormalization Group*, J. Stat. Phys. 141 (2010)
409); continua of fixed points sharing invariant data while the underlying
theory differs, under two names that are close but not exact matches — lines
of fixed points from an exactly marginal operator (XY model, eight-vertex
model; here the *exponents themselves* vary along the line, unlike this
stone's construction), and CFT conformal manifolds / exactly marginal
deformations (protected scaling dimensions fixed while OPE data varies —
closer in spirit, but normally a supersymmetry fact, and this construction
needs none). **Nearest-miss test:** if a source states, as a general
cross-domain claim rather than a model-specific remark, that an approach's
exponent data is exactly the reparameterization-invariant content of a
fixed-point linearization and is generically insufficient to determine the
fixed point because of tangent directions the exponents cannot see — this
stone is N0 and only the specific four-way identification survives.

**Falsifier — inherited from the construction, not newly at risk here.** Any
of D2/D6/D7/D8/D10/D3's own falsifiers firing would undercut a premise this
stone assembles rather than re-tests. The one falsifier genuinely local to
D11: a description map with a fixed-point set whose tangent directions *do*
show up in some log-slope-built observable — which would mean the "tangent
direction" boundary is not general, only true of the one family tested.

---

### D12 — Does the order-0 defect scale as the surface in short-range models?

**Engine:** gap prediction — [D10](#d10--is-there-a-floor-0-and-is-it-a-composition-law)'s
own boundary section and [`SYNTHESIS.md`](../SYNTHESIS.md) §7.0'(a), where it is the
P0. **Novelty: N0 for the scaling, declared before the work** (prior-art note
below); the stone's content is *placement* only.
**Status: ⟳ RUN 2026-11-19 — 3 of 5 registered predictions pass;
[`experiments/D12-surface-defect/`](../experiments/D12-surface-defect/).**

> **⟳ Restraint pass (2026-11-19): the surface is confirmed in d = 2, with the
> interface tension as prefactor; d = 3 failed its registered band; and D10's
> definition needed a clause.**
>
> **P1 + P3, the leg with teeth:** 2-D q=20 Potts, D ~ N^**0.509 ± 0.011**
> (registered 0.50 ± 0.08; 0 and 1 excluded by > 40σ), and D/L = **0.376** at
> L = 48 against the exact 2σ_od = **0.370988** (+1.3%). **P5:** the 2-D Ising
> control does not grow (b = −0.48), and away from the band edge its defect is at
> the WL noise floor (≤ 0.013). So order 0 sorts into **0 / (d−1)/d / 1**, and
> D10's B3b becomes *"a first-order transition always violates order 0; range sets
> the exponent"*, sub-extensively for short range.
>
> **P2 ✗:** 3-D q=10 gives b = **0.778** against [0.567, 0.767]. The local slopes
> fall at every step, and a post-hoc extension to L = 20 reaches 0.695. That is
> not a pass. It does exclude ½ and 1, so the dimension enters; the exact 2/3 is
> unestablished.
> **P4 ✗, and the finding:** 2-D q=10 gives b = 0.20 because at L = 16 the max sits
> at the **bottom of the band**, where the low-excitation level counts are not
> concave (exact, the same in all seeds). D10's max-over-all-e definition picks
> that up, with depth O(ln N). **Correction to D10:** the order-0 defect is the
> intruder depth, or the max over a fixed interior fraction of the band. D10's own
> numbers are unaffected (its models have no band-edge lumps). Novelty stays
> **N0**, as declared.
> *(⟳ 2026-12-08: "D10's own numbers are unaffected" is wrong for leg B. Its
> mean-field magnitude is the same kind of lump in the band's interior. See
> [D13](#d13--does-the-order-0-exponent-interpolate-with-range-and-what-is-the-091).)*

**The claim.** D10 measured the order-0 (concavity) defect D(N) = N·max(ŝ − s)
at N^1.0252 for a long-range first-order model and exactly 0 for a 1-D chain
whose entropy is log-binomial — so its zero was close to an identity. For a
short-range model in d dimensions with a first-order transition, coexistence
costs an interface, so **D ~ N^{(d−1)/d}**: 1/2 in d = 2, 2/3 in d = 3, and the
prefactor in a periodic box is the interface free energy 2σ_od. If so, order 0 is
a three-valued classifier — 0 / (d−1)/d / 1 for no coexistence / short-range
coexistence / long-range coexistence — and D10's B3b ("long range opens the
possibility, a first-order transition realizes it") becomes "a first-order
transition always violates order 0; range sets the exponent". A continuous
transition (2-D Ising) is the control: no coexistence, no interface, no growth.

**Prior-art note (written first).** The scaling is textbook and this stone
cannot be more than N0 on it. Binder, *Phys. Rev. A* 25 (1982) 1699: the minimum
of the double-peaked canonical energy histogram at a first-order transition is
suppressed by exp(−2σL^{d−1}), and that is how interface tensions are measured.
Lee & Kosterlitz, *Phys. Rev. Lett.* 65 (1990) 137: ΔF(L) = ln(P_max/P_min)
grows as L^{d−1} at first-order transitions and stays bounded at continuous
ones — which is this stone's P1 and P5 in canonical language. ΔF *is* the
order-0 defect (a Legendre shift of the hull's chord; declared an identity in
the pre-registration). Borgs & Janke, *J. Phys. I France* 2 (1992) 2011: exact
2σ_od for the 2-D Potts model (0.094701 for q = 10, 0.370988 for q = 20),
confirmed by multicanonical simulation (Billoire, Neuhaus & Berg). The
microcanonical reading — a "convex intruder" in s(e) whose depth is the
surface tension — is Gross, *Microcanonical Thermodynamics* (2001), and
Janke, *Nucl. Phys. B (Proc. Suppl.)* 63 (1998) 631; the droplet/strip
geometry inside the intruder is Biskup, Chayes & Kotecký (2002). **What is not
in those sources** is only the repo-local statement: that this number is D10's
order-0 additivity defect, so the ensemble-inequivalence literature and the
interface-tension literature are reading one floor-0 quantity at two ranges.
**Nearest-miss test:** a source that states the long-range N^1 and short-range
N^{(d−1)/d} cases as one exponent of one composition defect — then even the
placement is N0.

### D13 — Does the order-0 exponent interpolate with range, and what is the 0.91?

**Engine:** gap prediction. [D10](#d10--is-there-a-floor-0-and-is-it-a-composition-law)'s
scope note ("'long-range' is one mean-field pair, not a 1/r^σ family; where in σ
the defect turns on is untouched"), and the *Next* line of the
[D12 log](../research-log/2026-11-19-D12-surface-defect.md). **Novelty: N0 for
the asymptotic exponent, declared before the work. The finite-size crossover is
the only candidate content, at N1 at most** (prior-art note below).
**Status: ⟳ RUN 2026-12-09 — 5 of 7 deciding predictions pass; P1 and P5 failed;
P8 not discriminating.
[`experiments/D13-range-crossover/`](../experiments/D13-range-crossover/).**

> **⟳ Restraint pass (2026-12-13): the exponent falls with range at the wall
> sum's slope, but its level is 0.18 too high at these sizes, so b = 2 − α is not
> established.**
>
> **P1 ✗:** at α = 1.5, b = **0.682 ± 0.001** against [0.42, 0.66] (0 and 1
> excluded). **P5 ✗:** at N = 2048, D/W = 2.142 against the measured
> κ̂ = 2.719, **−21.2%** against a 20% tolerance. The two are one observation:
> D/W rises at every size (1.30 → 2.14), with the local slope falling
> 0.74 → 0.63. Whether D/W saturates at κ̂ is untested.
> **P2 ✓** (α = 1.75: b = 0.495 ± 0.015, also 0.19 above its wall sum) and
> **P3 ✓** (b(1.5) − b(1.75) = 0.187 against the wall sum's 0.194): the
> slope is right, the level is not.
> **P4 ✓, and the correction to D10 now has a measurement:** at α = 0.5,
> b = 0.985 and D/N = **0.16875** against the continuum mean-field
> **0.16787** (+0.5%). **P6 ✓:** α = 3 has no intruder (D ≤ 0.31).
> **P7 ✓** (weak leg): b = 0.869, local slope falling 0.91 → 0.84.
> **P8 n/d:** q = 3's defect is 0.29 at N = 2048, below the registered
> precondition, so **Reynal & Diep's 0.91 is untouched**.
> **Checks:** I1 ≤ 4.5e-13; I2 +0.007%; I3 failed at A, N = 512 and was rerun
> wider (Amendment C, no verdict changed), and it stays failed at F, N = 128,
> whose window cannot widen. I4 flags A256, B128 and B256, all far from the
> defect's maximum. Novelty stays **N0** for the asymptotics. The crossover
> account is neither confirmed nor refuted.

**The claim.** D10 measured the order-0 defect at exponent 1 for mean-field
(infinite-range) coexistence, and D12 at (d−1)/d for nearest-neighbour coexistence. Put
the two on one family: a ring of q-state Potts spins with couplings J(r) ∝ r^−α,
Kac-normalized so the energy is extensive at every α. *(R&D below write
1/r^{1+σ}; in d = 1, α = 1 + σ.)* Coexistence costs the coupling across the
two walls of a slab, and that sum, W(N), grows as N^{2−α} for 1 < α < 2. So the
asymptotic exponent is a continuous, piecewise-linear function of range,

> **b(α) = 1 for α ≤ d, (2d − α)/d for d < α < d+1, (d−1)/d for α ≥ d+1**,

which in d = 1 falls from 1 to 0 along b = 2 − α. If so, order 0 is not a
three-valued classifier but **a continuous index of range with two kinks**, and
D12's three values are its plateaus and its one-dimensional endpoint.

**The finite-size claim, which is the part that can be new.** At finite N a
second state class competes with the slab: a spatially homogeneous state at the
intermediate energy, whose cost is extensive, g·N, with g the Landau barrier
per site. The defect is set by the cheaper of the two,

> **D(N) ≈ min(g·N, κ·W(N))**, with κ = β_t·[(x²_o + x²_d)/2 − 1/q] the
> long-distance overlap deficit across a wall,

so the slab wins only above **N_× ≈ (κc/g)^{1/(α−1)}**, where c = W/N^{2−α}. N_×
diverges as α → 1⁺, which keeps b(α) continuous at the lower kink. Below N_× the
measured exponent is pulled toward 1. With mean-field κ and g, N_× is ~10² for
q = 20 at α = 1.5 but **~1.7 × 10⁴ for q = 3 at α = 1.5**. That falls inside
the only published exponent for this quantity in this family:
Reynal & Diep (2005) fit **0.91(2)** for q = 3, σ = 0.5 over L = 256…65 536,
where the asymptotic value is 0.5. The account retrodicts that number. It has
not been tested.

**Found before registration, and a correction to D10.** Checking the two-branch
bound against D10's mean-field q = 3 number exposed an artifact. D10's maximum,
**0.17 per site** (the source of its N^1.0252), sits at e = −1/4 *exactly*, a level
that only the three permutations of (0, N/2, N/2) reach (entropy ≈ ln 2). Its
neighbours are well populated (≈ 0.87), and the hull is drawn through them.
The thermodynamic gap, from the continuum mean-field entropy, is
**0.00113 per site**, 150× smaller (`theory.py` T2). It is still extensive, so
b = 1 survives for mean-field coexistence, but D10's magnitude was number theory, not
thermodynamics. D12's statement that "D10's numbers stand" is wrong for leg B's
magnitude. This is the same family as D12's band-edge lumps: sparse exact levels
under a hull drawn through dense ones. D13 bins energies (width ½ in total
energy), which removes it at production sizes.

**Prior-art note (written first).** *Read through search-engine abstracts only:
arxiv.org and HAL were unreachable from the session that wrote this. Every
citation below needs a specialist check against the paper itself.*
- **The wall sum is known in every regime.** In d = 1: the 1/r^α Ising chain
  orders for 1 < α ≤ 2 (Dyson 1969; Thouless 1969 at α = 2), with domain energy
  ~ ℓ^{2−α}. This is the standard Kosterlitz (1976) / Cardy (1981) picture;
  Fröhlich & Spencer (1982) and Cassandro, Ferrari, Merola & Presutti
  (arXiv:math-ph/0211062) prove it with contours. For the long-range spin glass,
  Read (arXiv:1709.05270) bounds the wall-energy exponent as
  θ ≤ max(1 − σ, 0). In d ≥ 1: Affonso, Bissacot, Endo & Handa (*J. Eur. Math.
  Soc.* 2025, arXiv:2105.06103) state the boundary coupling of a ball as
  R^{2d−α} for d < α < d+1, R^{d−1} ln R at α = d+1, and R^{d−1} above. So the
  asymptotic b(α) is a one-line corollary: **N0**.
- **Strong long range is mean field.** For α < d with Kac normalization, the
  thermodynamics is that of mean field with the same total coupling (Cannas &
  Tamarit 1996; review: Campa, Dauxois & Ruffo, *Phys. Rep.* 480 (2009) 57, also
  arXiv:0907.0323). Non-concave s(e) and ensemble inequivalence there: Barré,
  Mukamel & Ruffo, *PRL* 87 (2001) 030601. Hence b = 1 and D/N → g_MF for α < 1:
  **N0**.
- **The 1-D long-range Potts chain has a first-order transition** for
  σ < σ_c(q). Uzelac & Glumac (*Fizika B* 6 (1997) 133; arXiv:cond-mat/9807416)
  and Glumac & Uzelac (arXiv:cond-mat/9807417, q = 3) used the growth of
  ΔF_L = ln(P_max/P_min) as the diagnostic. Bayong, Diep & Dotsenko,
  *PRL* 83 (1999) 14 (not read). Reynal & Diep, *PRE* 69 (2004) 026109, report
  σ_c(3) = 0.72(1), σ_c(5) = 0.88(2), σ_c(7) = 0.94(2), σ_c(9) = 0.965(20), and
  argue σ_c(q) < 1 for every q. So q = 20 is first order throughout D13's
  1 < α ≤ 1.75.
- **The near miss.** Reynal & Diep, *PRE* 72 (2005) 056710
  (arXiv:cond-mat/0504367), fit the interface free energy of q = 3, σ = 0.5 to
  **L^0.91(2)** over 256 ≤ L ≤ 65 536, and read the exponent as "an effective
  interface dimension between 0 and 1 for long-range chains". They used
  infinite-image periodic boundaries and flag the factor 2 as questionable.
  That number is the quantity this stone predicts. It sits **far above** the wall
  bound N^{1−σ} = N^0.5, which caps the slab state (an available state class)
  at every N. So either it is pre-asymptotic, which is the two-branch
  account, or their F^s is not D10's defect.
- **Very recent, unread.** arXiv:2611.25764, "Critical droplets and metastability
  in long-range chains" (Nov 2026), treats size-dependent droplet surface costs
  in 1/r^{1+σ} chains. It is the most likely place for the crossover to already
  be written down. arXiv:2611.41391 (summable couplings, ln ℓ domain energies) is
  adjacent.

**What the search did not find:** the order-0 defect (equivalently ΔF_L) stated
as one exponent across the strong / weak / short-range regimes; an account of
Reynal & Diep's 0.91 that reconciles it with the N^{1−σ} bound; or the crossover
size N_× = (κc/g)^{1/(α−1)}. **Nearest-miss test:** a source that writes ΔF(N)
as min(gN, κW(N)), or explains the 0.91 as a crossover, makes the whole stone
N0. Absent that, the crossover is **N1** (Landau's homogeneous barrier composed
with the long-range wall energy; every part is old).

---

## 6. Working a D-stone

Same rhythm as a speculative stone, with two additions, both aimed at the two
failure modes that are specific to this register:

1. **Write the prior-art note first**, before the pre-registration. If the search
   turns it up, the stone is N0 and the work is done — cheaply, which is the point.
2. Restate as a quantitative claim, and **pre-register which predictions are
   analytic identities and which can come out wrong.** A stone whose predictions
   are all identities has not been tested no matter how well the numbers agree.
3. Try hardest to falsify. Log it either way.
4. A surviving stone graduates to [`OPEN-QUESTIONS.md`](./OPEN-QUESTIONS.md) and
   its object earns an entry in [`../invariants/`](../invariants/) — *and* a
   prior-art note that a specialist could check.
