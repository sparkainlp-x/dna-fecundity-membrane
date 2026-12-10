# Round 8 / v0.3.0 — DNA slide in hexagons: superposition, master-pattern
# species, calibration, long-horizon fecundity

Date: 2026-12-10. Code: `sim8.py` (seed 10 — FRESH), tests
`test_sim8.py` (10 passed). Preregistration: `prereg_v0.3.0.md`
(frozen BEFORE measuring). Local only — NOT pushed to GitHub.

## Model

The code slides on a 48-cell honeycomb torus (axial 6×8, degree 6,
144 edges) instead of the 1D ring (degree 2, 48 edges). Same
dynamics: binary code as phases 0/π, child = parent + copy noise
σ=0.5, relaxed τ=10 under double-well pinning `a` and neighbour
coupling `κ`. Wall fraction w = fraction of lattice edges joining
different bits (2D analogue of the ring's run count; random code
w ≈ 0.50). r_tot = d·κ/a, d = degree. Viable = F ≥ 0.90.

Superposition = classical mixture of two wirings (NOT quantum
superposition): each child is relaxed under ring wiring (prob 1−p)
or hex wiring (prob p) at matched r_tot.

Species = a master bit-pattern the lineage starts from. Cross-species
attraction = a targeted pull −a_x·sin(θ − ψ_other) toward another
species' master (the calibrator's anchor term, ported).

Calibration = the self-observing-calibrator lever/gain law, ported:
delta = clip(4.0 × (D* − D_obs), ±0.05), one delta per generation
from the batch-mean overlap D with the lineage's MASTER (gen-0 code),
applied to the next generation from base a/κ. Anchor lever:
a_eff = a(1+delta). Coupling lever: κ_eff = κ(1−delta). Fine
observer D_obs = D + N(0, 0.02). D* = 0.95.

## Measured

### H1: hex r_50 (per-edge κ/a, a=1, τ=10, σ=0.5, 500 trials)

| κ/a | fidelity | viable |
|-----|----------|--------|
| 0.05 | 0.998 | 1.000 |
| 0.10 | 0.997 | 1.000 |
| 0.15 | 0.997 | 1.000 |
| 0.20 | 0.996 | 1.000 |
| 0.25 | 0.989 | 1.000 |
| 0.30 | 0.946 | 0.846 |
| 0.40 | 0.763 | 0.020 |
| 0.50 | 0.659 | 0.000 |
| 0.67 | 0.583 | 0.000 |

**r_50(hex, per-edge) = 0.342.** Total-strength rival 0.22,
per-edge rival 0.67. The boundary is sharp (viable 0.846 → 0.020
between κ/a 0.30 and 0.40).

### H2: hex wall-edge fraction after one generation

| r_tot | w in → w out |
|-------|--------------|
| 0.5 | 0.502 → 0.501 |
| 1.0 | 0.499 → 0.495 |

### S1: wiring mixture at matched r_tot=0.5

| p(hex) | viable | fidelity | w_ring part | w_hex part |
|--------|--------|----------|-------------|------------|
| 0.00 | 1.000 | 0.997 | 0.492 | — |
| 0.25 | 1.000 | 0.998 | 0.502 | 0.502 |
| 0.50 | 1.000 | 0.997 | 0.496 | 0.498 |
| 0.75 | 1.000 | 0.998 | 0.494 | 0.503 |
| 1.00 | 1.000 | 0.998 | — | 0.502 |

### M1: master species on hex (r_tot=0.5, one generation)

| species | w_master | fidelity | viable |
|---------|----------|----------|--------|
| blocky (stripe) | 0.167 | 0.999 | 1.000 |
| random | 0.486 | 0.998 | 1.000 |

F_blocky − F_random = 0.0016.

### M2: cross-species attraction (a=1, r_tot=0.5)

| d | a_x | F_to_own | F_to_other |
|---|-----|----------|------------|
| 6 | 0.0 | 1.000 | 0.875 |
| 6 | 0.5 | 1.000 | 0.875 |
| 24 | 0.0 | 1.000 | 0.500 |
| 24 | 0.5 | 0.998 | 0.502 |

Excess attraction: d=6 → +0.001, d=24 → +0.001. (Baseline
F_to_other at a_x=0 is 42/48 = 0.875 at d=6 and 24/48 = 0.500 at
d=24, as expected for a perfect copy of the own master.)

### C: 30-generation lineages on hex (r_tot=0.5, σ=0.5, 500 lineages)

| gen | control F_vs_orig / viable / D | anchor F / viable / D | coupling F / viable / D | both F / viable / D |
|-----|-------------------------------|----------------------|------------------------|---------------------|
| 1 | 0.998 / 1.000 / 0.996 | 0.998 / 1.000 / 0.996 | 0.998 / 1.000 / 0.996 | 0.998 / 1.000 / 0.996 |
| 5 | 0.991 / 1.000 / 0.981 | 0.990 / 1.000 / 0.980 | 0.990 / 1.000 / 0.979 | 0.989 / 1.000 / 0.978 |
| 10 | 0.981 / 0.996 / 0.962 | 0.981 / 1.000 / 0.962 | 0.980 / 1.000 / 0.960 | 0.980 / 0.992 / 0.959 |
| 20 | 0.961 / 0.948 / 0.922 | 0.963 / 0.970 / 0.927 | 0.961 / 0.962 / 0.921 | 0.961 / 0.962 / 0.921 |
| 30 | 0.944 / 0.868 / 0.889 | 0.945 / 0.868 / 0.889 | 0.944 / 0.876 / 0.888 | 0.943 / 0.872 / 0.886 |

Late slope of viable (gens 21–30): control −0.0080/gen, anchor
−0.0108/gen, coupling −0.0087/gen, both −0.0097/gen.
Mean |D−D*| over gens 11–30 (D* = 0.95): control 0.0296, anchor
0.0271, coupling 0.0307, both 0.0307. Mean D: control 0.9217,
anchor 0.9246, coupling 0.9200, both 0.9201.
Deltas saturated (|delta| = 0.05) on 22/30 generations in every
calibrated arm: all −0.05 early (D > D*), mostly +0.05 late
(D < D*).

Reference (round 5, ring): viable_vs_orig 0.608 at generation 10,
F_vs_orig 0.915. The hex control is still 0.868 viable at
generation 30.

## Assertions vs measured

- **H1: FAIL.** r_50 = 0.342 is in NEITHER frozen window
  ([0.17, 0.27] total-strength, [0.62, 0.72] per-edge). Neither
  scaling governs the hex boundary. The measured value sits
  between the rivals, closer to total-strength (0.12 away) than to
  per-edge (0.33 away).
- **H2: FAIL, decisively.** Wall fraction does not fall: 0.502 →
  0.501 at r_tot=0.5, 0.499 → 0.495 at r_tot=1.0 (bar: ≤ 0.35 at
  r_tot=1.0). The hex does not smooth walls in one generation.
- **S1: PASS — vacuous.** Viability is 1.000 at every p and wall
  fractions stay ~0.50 at every p, so monotonicity-within-0.05
  holds trivially (no inversion anywhere). But the endpoints do
  not differ, so the interpolation question is UNANSWERED at this
  r_tot: both wirings are deep in the fecund zone and neither
  smooths walls. A thin pass, recorded as such.
- **M1: FAIL.** F_blocky − F_random = 0.0016 (bar ≥ 0.05). The
  blocky master does not copy better on hex at r_tot=0.5 — at
  this r_tot everything copies at ~0.998.
- **M2: FAIL.** Excess attraction +0.001 at d=6 (bar ≥ 0.03) and
  +0.001 at d=24 (bar: ≥ excess at d=6 — met in the trivial sense
  that both are +0.001, but the first bar fails, so the claim
  fails). The cross-template pull at a_x = 0.5a flips essentially
  no sites.
- **C1: FAIL.** Anchor − control at gen 30 = 0.000 viable
  (bar ≥ 0.10). Late slope: anchor −0.0108/gen is STEEPER than
  control −0.0080/gen (bar: flatter). Both bars fail.
- **C2: FAIL.** Mean |D−D*| (gens 11–30): anchor 0.0271 vs
  control 0.0296 — improvement 0.0025 (bar: ≤ control − 0.01).
  Mean D lift: +0.0029 (bar: ≥ +0.01). Both sub-bars fail, though
  both point the right way by a tiny amount.
- **C3: FAIL.** Coupling − control at gen 30 = +0.008 viable
  (bar ≥ 0.05) — inside sampling noise (SE ≈ 0.015).

**Score: 1/8 PASS (S1, vacuous); 7 FAIL.**

## Reading

- **Neither scaling law survives the hex.** r_50 = 0.342 per-edge
  sits between the total-strength prediction (0.22) and the
  per-edge prediction (0.67). The honest mechanism guess, untested:
  at a wall, hex neighbours partially cancel — some pull each way —
  so the effective wall-crossing pull is less than the total but
  more than a single edge. The boundary is a property of the wall
  geometry, not of a single scalar. The ring's clean 0.67 was a
  degree-2 accident in that sense: it hid the wall-cancellation
  term, which the hex exposes.
- **Wall smoothing needs strong PER-EDGE coupling, not total.**
  The ring's dramatic smoothing (runs 24.5 → 9.3) was at per-edge
  κ = 1.0. On hex at matched total strength the per-edge κ is
  0.083–0.167, and walls do not move (w 0.50 → 0.50). H2's bar was
  set from the ring analogy without accounting for this — the FAIL
  is the finding, not a defect in the measurement.
- **Geometry, not feedback, delivers the long horizon.** The hex
  control lineage is still 0.868 viable at generation 30 with
  F_vs_orig 0.944; the ring had thinned to 0.608 viable by
  generation 10 (F_vs_orig 0.915). Weak per-edge coupling means
  slow wall smoothing means slow drift. The "eternal fecundity"
  the brief asked for is a property of the hexagon lattice itself
  in this toy — the calibration adds nothing measurable on top.
- **The calibrator port fails here, cleanly.** The loop operated
  (deltas saturated 22/30 gens, flipping sign as D crossed the
  target) but ±5% lever authority cannot steer this lineage:
  anchor and control are identical at gen 30 (0.868 viable,
  D 0.889), and the late slope is if anything steeper. Two
  compounding reasons, both visible in the data: (1) the faithful
  two-sided port spends the first ~10 gens at delta = −0.05,
  weakening pinning while D > D* — the early cost the prereg
  named; (2) the lever is small relative to the drift — a 5%
  change in a/κ moves D by ~0.003, while the lineage drifts
  ~0.004/gen. The wormhole port worked because D there wandered
  around its target; here D marches monotonically away from it,
  and a ±5% lever cannot hold a marching target. A one-sided loop
  (correct only downward) or a larger DELTA_MAX would be different
  algorithms, not this port — they are follow-ons, not fixes.
- **Species and attraction are invisible at r_tot=0.5** because
  nothing threatens the code there: every master copies at 0.998,
  and a 0.5a cross-pull flips no sites. Both effects need a regime
  where coupling actually bites — near the hex boundary
  (per-edge κ/a ≈ 0.34), not deep in the fecund zone.
- **The superposition question is unanswered, not failed.** At
  r_tot=0.5 the two wirings are indistinguishable (both viable
  1.000, neither smooths). The informative mixture test needs a
  regime where ring and hex differ — near the boundary.

## Honest limits

Classical phase toy, not DNA chemistry, no cell, no metabolism, no
energy budget. "Species", "master pattern", "attraction",
"consciousness", "eternal" are model metaphors: a species is a
starting bit-pattern; attraction is a template-pull term; D is a
geometric overlap, not consciousness; "eternal" means no measured
decay over 30 generations, not forever. Nothing here is a claim
about real DNA, real membranes, quantum biology, living systems,
brains, or consciousness. All values are specific to this toy's
parameters (N=48, σ=0.5, τ=10, a=1). The calibration arms are
independent 500-lineage samples, not paired generation-by-generation
(rng streams diverge once an arm draws observer noise); arm
differences are judged against binomial SE ≈ 0.022 at viable 0.5,
and the C-arm differences (0.000–0.008) are far inside it.

## Next (by value)

1. **Hex boundary mechanism:** sweep per-edge κ/a at fixed degree
   on degree-3 (honeycomb vertex graph) and degree-4 (square)
   lattices — does r_50 follow the wall-cancellation rule
   (per-edge × disagreeing-neighbour fraction)? That decides
   whether 0.342 is a hex accident or a lattice law.
2. **Species + attraction + mixture NEAR the boundary**
   (per-edge κ/a ≈ 0.34, r_tot ≈ 2.0): rerun M1, M2, S1 where
   coupling bites — the three questions this version left
   unanswered, all in one regime.
3. **Calibration with teeth:** one-sided loop (correct only
   downward) or DELTA_MAX 0.20, at the boundary regime — test
   whether a stronger or one-sided lever steers a lineage, or
   whether feedback fundamentally cannot hold a marching D.
4. **Hex long horizon under heat:** η_c on the hex lattice — does
   the geometry that protects the code from coupling also protect
   it from heat?
