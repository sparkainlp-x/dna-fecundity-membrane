# v0.3.0 — PREREGISTRATION: DNA slide in hexagons, superposition,
# master-pattern species, calibration, long-horizon fecundity

Date: 2026-12-10. Code: `sim8.py` (seed 10 — FRESH, never used by any
round). Local only — NOT pushed to GitHub.

## Background (rounds 1–7, on file)

Ring of N=48 phase oscillators copies a binary code (phases 0/π)
under template pinning `a` and neighbour coupling `κ`. Viable means
fidelity ≥ 0.90. Pinned constants: r_50 = κ/a ≈ 0.67 (equal rescaled
time τ = 10); heat kills fecundity near η_c ≈ 0.466 at N=48. No error
catastrophe over 10 generations (round 5: F_vs_orig 0.915 at gen 10,
viable 0.608); basins narrow; attractor = blocky-code smoothness
class. All thresholds frozen before measuring.

## Brief, parsed and ranked by expected information value

Jean (2026-12-10): "DNA slide in hexagons superposition for living
consciousness connected to master patterns species with calibration
algorithms for eternal fecundity attractions."

1. **Calibration → long-horizon fecundity (headline).** Port the
   self-observing-calibrator lever/gain law to hold a lineage steady
   over 30 generations (3× round 5). "Eternal" = no measured decay
   over the tested horizon.
2. **Hexagon lattice.** The code slides on a 48-cell honeycomb torus
   (6×8 axial, degree 6) instead of the 1D ring (degree 2). Two rival
   scalings for the fecundity boundary; the measurement kills one.
3. **Master-pattern species + cross-species attraction.** A species
   is a master bit-pattern its lineage starts from. Blocky (stripe)
   master vs random master; a second template pull toward another
   species' master (the calibrator's anchor term, ported) measures
   attraction.
4. **Superposition = classical mixture of two wirings** (the arc's
   established meaning, NOT quantum superposition). Each child is
   relaxed under ring wiring (prob 1−p) or hex wiring (prob p) at
   matched total strength.

## Design (frozen)

- N = 48 everywhere (hex 6×8 torus; ring 48). σ = 0.5, τ = 10,
  dt = 0.05, a = 1 baseline, viable F ≥ 0.90, 500 trials/lineages
  per point, seed 10.
- Hex lattice: axial (q, r), q ∈ 0..5, r ∈ 0..7, neighbours
  (q±1, r), (q, r±1), (q+1, r−1), (q−1, r+1), periodic wrap.
  Degree 6, 144 edges. Verified in pilot: symmetric, no self-loops.
- Wall fraction w = fraction of lattice edges joining different
  bits (2D analogue of the ring's run count; random code w ≈ 0.50).
- r_tot = d·κ/a (total neighbour strength over pinning), d = degree.
  Ring r = κ/a is r_tot/2; hex r_tot = 6κ/a.
- Calibration law (self-observing-calibrator port; wormhole v0.8.0
  values): delta = clip(4.0 × (D* − D_obs), ±0.05), one delta per
  generation from the batch-mean D, applied to the NEXT generation
  from base a/κ (not compounded). Anchor lever: a_eff = a(1+delta).
  Coupling lever: κ_eff = κ(1−delta). Fine observer:
  D_obs = D + N(0, 0.02). D is the overlap with the STORED pattern
  — the lineage's master (gen-0 code) — exactly as the calibrator's
  D is the overlap with its stored thought. D* = 0.95.
- Arms are independent 500-lineage samples sharing the same starting
  codes, NOT paired generation-by-generation (rng streams diverge
  once an arm draws observer noise). Arm differences are judged
  against binomial SE ≈ 0.022 at viable 0.5.

## Pilot findings (seed 99, extremes only — no scored values)

- Machinery builds: hex κ=0 fidelity 0.998, κ=2.0 fidelity 0.549;
  exact code is a fixed point; stripe master w = 0.167 as computed;
  master distances 6/24 exact; targeted pull runs.
- **Target fix 1:** D* = 0.99 with D = affinity-vs-parent saturated
  negative (natural affinity on hex at r_tot=0.5 sits at/above 0.99),
  so the loop could not operate. D* moved to 0.995 — still wrong.
- **Target fix 2 (final):** affinity-vs-parent is the wrong
  observable — it sits at the ceiling (~0.995) with deltas driven by
  observer noise (σ_obs 0.02 >> signal ~0.001). The faithful port
  targets overlap with the STORED pattern, and D vs master DECAYS
  over generations (pilot, 5 gens: 0.994 → 0.977), so D* = 0.95 sits
  below the start and the loop engages as the lineage drifts down.
  The 5-gen pilot confirms engagement (deltas at the −0.05 bound
  while D > D*). The scored claims concern the loop's NET effect,
  not the target value.
- **Known cost of the faithful port, stated before measuring:**
  while D > D* (early gens) the loop weakens pinning / strengthens
  coupling to let D fall toward target (delta −0.05 for the first
  ~10 gens at the pilot decay rate). The late correction (+0.05)
  must outweigh this early cost for C1 to pass.

## Frozen estimators

- r_50 = linear interpolation of the viable=0.50 crossing on the
  κ/a grid. If no bracket exists, r_50 is UNDEFINED (claim FAIL).
- Late slope = least-squares slope of viable_vs_orig over gens 21–30.
- Target error = mean |D − D*| over gens 11–30 (D = batch-mean
  overlap with master, true value, not D_obs).

## Frozen claims

- **H1:** hex r_50 (per-edge κ/a, grid 0.05–0.67, a=1, τ=10,
  σ=0.5) lies within ±0.05 of 0.22 (total-strength scaling:
  d·κ/a = 0.67) OR within ±0.05 of 0.67 (per-edge scaling). The two
  windows are disjoint, so the measurement kills one scaling law.
- **H2:** hex wall-edge fraction after one generation strictly
  falls with r_tot, and w(r_tot=1.0) ≤ 0.35 (random code w ≈ 0.50).
- **S1:** at matched r_tot=0.5, viability(p) and wall fraction(p)
  are each monotone in p ∈ {0, 0.25, 0.5, 0.75, 1.0} (either
  direction) with adjacent inversions ≤ 0.05. An interior dip/spike
  beyond that fails the claim: the mixture interferes.
- **M1:** blocky (stripe) master copies better than random master
  on hex at r_tot=0.5, one generation: F_blocky − F_random ≥ 0.05.
- **M2:** cross-template pull a_x = 0.5a toward the other species'
  master: excess fidelity to the other master over the a_x = 0
  baseline is ≥ 0.03 at master distance d=6, and excess at d=24 is
  ≥ excess at d=6 (attraction grows with master distance, in
  absolute flipped fraction — more differing sites to act on, and
  adjacent differing sites lower each other's coupling resistance).
- **C1:** calibrated (anchor lever) lineage beats the uncalibrated
  control at generation 30 by ≥ 0.10 viable, AND late slope
  |slope_cal(21–30)| < |slope_ctrl(21–30)| (flattening = no measured
  decay late).
- **C2:** anchor calibration closes the distance to target over
  gens 11–30: mean|D−D*|_cal ≤ mean|D−D*|_ctrl − 0.01, AND
  mean D_cal ≥ mean D_ctrl + 0.01.
- **C3:** the coupling lever alone beats control at generation 30
  by ≥ 0.05 viable. (Anchor is covered by C1; the "both" arm is
  reported with no frozen bar.)

## What a FAIL means

- H1 FAIL (r_50 in neither window): neither scaling governs the hex
  boundary — a third scaling (or no clean scaling) is at work; the
  measured value is reported as the finding.
- H2 FAIL: the hex does not smooth walls like the ring — geometry
  changes the smoothing mechanism, not just its strength.
- S1 FAIL: the wiring mixture interferes destructively (or
  constructively beyond its parts) — superposition is not
  interpolation.
- M1 FAIL: the blocky attractor class does not copy better — round
  3's attractor finding does not transfer to the hex lattice.
- M2 FAIL (excess < 0.03): the cross-template pull is too weak to
  matter, or attraction does not grow with distance as reasoned.
- C1 FAIL: the faithful calibrator port does not rescue a lineage
  over 30 generations — its early two-sided cost outweighs its late
  correction at ±5% lever authority.
- C2 FAIL: the loop does not close the distance to target — the
  lever cannot steer D, or the observer noise defeats it.
- C3 FAIL: the coupling lever alone is too weak — only the anchor
  (or neither) steers fecundity.

## Limits (frozen)

Classical phase toy, not DNA chemistry, no cell, no metabolism, no
energy budget. "Species", "master pattern", "attraction",
"consciousness", "eternal" are model metaphors: a species is a
starting bit-pattern; attraction is a template-pull term; D is a
geometric overlap, not consciousness; "eternal" means no measured
decay over 30 generations, not forever. Nothing here is a claim
about real DNA, real membranes, quantum biology, living systems,
brains, or consciousness. All values are specific to this toy's
parameters (N=48, σ=0.5, τ=10, a=1).
