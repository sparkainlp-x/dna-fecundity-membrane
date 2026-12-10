# v0.4.0 — PREREGISTRATION: species, attraction, and superposition
# NEAR the hex boundary

Date: 2026-12-10. Code: `sim9.py` (seed 11 — FRESH, never used by any
round). Local only — NOT pushed to GitHub.

## Background (v0.3.0, on file)

Round 8 / v0.3.0 measured 1/8 PASS (S1 vacuous). The three
substantive questions were left UNANSWERED, not failed: at
r_tot = 0.5 everything copies at fidelity ~0.998, so species
(M1: F_blocky − F_random = 0.0016), cross-species attraction
(M2: excess +0.001 at d=6 and d=24), and wiring mixture (S1:
viable 1.000 at every p) could not be discriminated — nothing
threatened the code there. The hex boundary was measured at
r_50(hex, per-edge κ/a) = 0.342, sharp (viable 0.846 → 0.020
between κ/a 0.30 and 0.40), in neither frozen scaling window.
The hex control lineage was still 0.868 viable at generation 30
at r_tot=0.5; the calibrator added nothing (anchor/control
identical at gen 30). Calibration is NOT re-tested here.

## Brief, parsed and ranked by expected information value

Jean's standing directive: "Do all logic for maximum scientific
outcomes." The sharpest follow-on, stated in results_v0.3.0.md:
rerun the three unanswered questions NEAR the hex boundary,
where coupling actually bites — species (M1), cross-species
attraction (M2), and wiring-mixture superposition (S1) — all in
that one regime, plus a 30-generation lineage at the boundary
(control only).

1. **Species at the boundary (M1b).** Does the master pattern
   matter when coupling bites? Blocky (stripe) vs random master
   on hex at the boundary, one generation.
2. **Cross-species attraction at the boundary (M2b).** Does a
   0.5a cross-pull toward another species' master move
   fidelity-to-other measurably, when the code is actually
   contested? Scored on a RANDOM own master (pilot reason below);
   the stripe-own-master arm (v0.3.0 design) is reported as a
   control.
3. **Superposition at the boundary (S1b).** Classical mixture of
   ring/hex wirings at matched r_tot ≈ 2.04, where the endpoints
   now actually differ (ring deep past its boundary, hex at its
   own). Does viability interpolate monotonically?
4. **Wall smoothing at the boundary (H2b).** At r_tot = 0.5 the
   hex did not move walls (w 0.50 → 0.50). At the boundary the
   per-edge coupling is 4× stronger — do walls move now?
5. **Lineage at the boundary (L1).** 30-generation control-only
   lineage on hex at the boundary. Does the lineage thin, vanish,
   or plateau?

## Design (frozen)

- N = 48 everywhere (hex 6×8 torus; ring 48). σ = 0.5, τ = 10,
  dt = 0.05, a = 1 baseline, viable F ≥ 0.90, 500 trials/lineages
  per point, seed 11 (FRESH — seeds 8, 9, 10 used by earlier
  rounds; 99 used by pilots only).
- **Boundary operating point: per-edge κ/a = 0.34, r_tot = 6 ×
  0.34 = 2.04**, frozen from the v0.3.0 measured r_50 = 0.342
  (rounded). Known seed-sensitivity, stated before measuring:
  the boundary is steep and the viable fraction at exactly 0.34
  varies by seed (v0.3.0 seed 10 implies ~0.5 by interpolation;
  pilot seed 99 gave 0.250). The claims are about EFFECTS at
  this frozen point, not about hitting viable = 0.50 exactly.
  No claim below depends on the absolute viable fraction at the
  operating point, except through the frozen bars, which were
  set with margins against both seeds' pilot magnitudes.
- **Master averaging (design fix from pilots 3–4, before
  measuring):** a single drawn master is a lottery — per-master
  fidelity at the boundary ranged 0.79–0.91 across five random
  masters with nearly identical wall fractions, and the
  cross-pull excess at d=6 ranged 0.033–0.208 across masters.
  So every RANDOM-master arm pools 5 masters × 100 trials
  (= 500 trials per point, the same total as every other arm):
  M1b's random arm, and M2b's scored random-own-master arm at
  each (d, a_x). The blocky arm (one fixed stripe pattern) and
  the stripe control arm keep 500 trials on their single master.
- Same dynamics as sim8.py (reused, not rewritten): binary code
  as phases 0/π, child = parent + copy noise σ = 0.5, relaxed
  τ = 10 under double-well pinning `a` and neighbour coupling
  `κ`. Wall fraction w = fraction of lattice edges joining
  different bits (random code w ≈ 0.50). Superposition =
  classical mixture of two wirings (NOT quantum): each child is
  relaxed under ring wiring (prob 1−p) or hex wiring (prob p) at
  matched r_tot.
- Cross-species attraction = targeted pull −a_x·sin(θ −
  ψ_other) toward another species' master (the calibrator's
  anchor term, ported), a_x = 0.5a, plus an a_x = 1.0a arm
  reported with no frozen bar.
- L1 is control-only: no calibration levers anywhere in v0.4.0.
- Arms are independent 500-trial samples; arm differences are
  judged against binomial SE ≈ 0.022 at viable 0.5 (SE ≈ 0.016
  at viable 0.25, ≈ 0.009 at viable 0.04).

## Pilot findings (seed 99 — no scored values)

- Hex viability: κ/a 0.30 → 0.786, 0.34 → 0.250, 0.40 → 0.020.
  Ring at matched r_tot = 2.04 (κ/a = 1.02): viable 0.042.
- M1b: blocky fidelity 1.000 / viable 1.000; random fidelity
  0.740 / viable 0.026. The stripe master is a perfect attractor
  at the boundary.
- M2b, stripe own master: excess F_to_other exactly 0.000 at
  d=6 and d=24 (a_x = 0.5). **Design consequence:** the stripe
  master is a perfect attractor (F = 1.000), so a cross-pull
  cannot measurably move it — the stripe arm cannot answer the
  attraction question at the boundary either. The scored arm
  therefore uses a RANDOM own master, where coupling is actively
  erasing the code. The stripe arm is kept and reported as a
  control (replication of the v0.3.0 design at the boundary).
- M2b, random own master: a_x = 0.5 gives excess F_to_other
  +0.197 at d=6 and +0.129 at d=24; a_x = 1.0 gives +0.214 at
  d=6 and +0.233 at d=24. At d=6 the pull ALSO lifts F_to_own
  (0.795 → 0.934): a near master reinforces the 42 shared sites.
- **Pilots 3–4 (master averaging; the design fix):** a single
  master is a lottery. Five random masters (pilot 3): pooled
  random fidelity 0.839 (per-master 0.79–0.91 despite wall
  fractions 0.47–0.54); pooled excess +0.076 at d=6, +0.120 at
  d=24. Ten masters (pilot 4): mean excess +0.126 at d=6
  (SD 0.037, SE of a 5-master mean 0.017) and +0.087 at d=24
  (SD 0.026, SE 0.012); every master positive at both d. **The
  direction is NOT stable:** pilot 3's five masters gave
  excess(24) > excess(6) (0.120 vs 0.076); pilot 4's ten gave
  excess(6) > excess(24) (0.126 vs 0.087). The two excesses are
  comparable in size (~0.1); their ordering flips between
  master samples. **Design consequence:** no direction sub-bar
  is frozen for M2b — the ordering is reported as an observed
  finding, not scored. The scored arms pool 5 masters × 100
  trials (see Design).
- H2b: wall fraction 0.500 → 0.311 at κ/a = 0.34. Walls move at
  the boundary, unlike at r_tot = 0.5.
- L1 (200 lineages, pilot): viable_vs_orig 0.235 (gen 1) →
  0.075 (gen 5) → 0.035 (gen 10) → 0.010 (gen 20) → 0.005
  (gen 30); F_vs_orig 0.854 → 0.807 → 0.782 → 0.765, flattening
  late (slope ≈ −0.0017/gen over gens 20–30).

## Frozen estimators

- Excess attraction = F_to_other(a_x) − F_to_other(a_x = 0),
  same own/other master pair, same d.
- Late slope = least-squares slope of F_vs_orig over gens 21–30
  (reported diagnostic, no frozen bar).

## Frozen claims

- **M1b:** blocky master copies better than random masters on
  hex at κ/a = 0.34, one generation, random arm pooled over 5
  masters × 100 trials: F_blocky − F_random ≥ 0.05
  AND viable_blocky − viable_random ≥ 0.10.
- **M2b:** on RANDOM own masters at κ/a = 0.34, pooled over 5
  masters × 100 trials per cell, cross-pull a_x = 0.5a: excess
  F_to_other ≥ 0.05 at d=6 AND ≥ 0.05 at d=24. (Pilot 10-master
  means 0.126 / 0.087, SE of a 5-master mean 0.017 / 0.012 —
  bars sit ~3–4.5σ below the pilot means. The ordering of the
  two excesses is NOT scored: pilots 3 and 4 disagree on it,
  so it is reported as observed.)
- **S1b:** at matched r_tot = 2.04, viability(p) over
  p ∈ {0, 0.25, 0.5, 0.75, 1.0} is monotone non-decreasing in p
  with adjacent inversions ≤ 0.05, AND endpoints differ:
  viable(p=1) − viable(p=0) ≥ 0.15, AND the midpoint
  interpolates: |viable(0.5) − (viable(0) + viable(1))/2| ≤ 0.10.
- **H2b:** hex wall-edge fraction falls at κ/a = 0.34 after one
  generation: w_out ≤ 0.40 AND w_out < w_in − 0.05.
- **L1:** 30-generation control lineage on hex at κ/a = 0.34:
  viable_vs_orig at gen 30 ≤ 0.05 AND F_vs_orig at gen 30 ≥ 0.70
  (the lineage thins to near-extinction, but the mean code does
  not vanish — it plateaus well above random 0.50).

## What a FAIL means

- M1b FAIL: the master pattern does not matter even where
  coupling bites — the blocky attractor class does not copy
  better on hex at any r_tot.
- M2b FAIL (excess < 0.05 at either d): the cross-pull is too
  weak to matter even in the contested regime, pooled over
  masters. The ordering of the two excesses is reported, not
  scored — pilots 3 and 4 disagreed on it, so neither ordering
  is a frozen prediction.
- S1b FAIL (endpoints): ring and hex do not differ at matched
  r_tot even at the boundary — the interpolation question stays
  unanswered. FAIL (monotonicity/midpoint): the wiring mixture
  interferes — superposition is not interpolation.
- H2b FAIL: the hex does not smooth walls even at the boundary
  — wall smoothing is a ring-only mechanism in this toy.
- L1 FAIL (viable(30) > 0.05): the lineage survives at the
  boundary after all — the boundary is softer over generations
  than in one generation. FAIL (F_vs_orig(30) < 0.70): the code
  collapses toward consensus/random instead of plateauing.

## Limits (frozen)

Classical phase toy, not DNA chemistry, no cell, no metabolism, no
energy budget. "Species", "master pattern", "attraction",
"consciousness", "eternal" are model metaphors: a species is a
starting bit-pattern; attraction is a template-pull term; D is a
geometric overlap, not consciousness; "eternal" means no measured
decay over 30 generations, not forever. Nothing here is a claim
about real DNA, real membranes, quantum biology, living systems,
brains, or consciousness. All values are specific to this toy's
parameters (N=48, σ=0.5, τ=10, a=1). The boundary operating
point κ/a = 0.34 is frozen from the v0.3.0 measured r_50; the
viable fraction there is seed-sensitive (0.25–0.5 across seeds),
so no claim asserts its absolute value.
