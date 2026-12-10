# DNA infinity / fecundity / self-membrane

<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
<!-- SPDX-License-Identifier: AGPL-3.0-only -->

A classical toy simulation that tests one question: **can a membrane
copy a code?** A membrane is a ring of 48 phase oscillators. A code
is a binary pattern written as phases 0 / π. A child is the parent
plus copy noise, relaxed under two competing affinities — pinning to
the template wells (strength `a`) and coupling to neighbours
(strength `κ`).

This is a logic test, not biology. There is no DNA chemistry, no
metabolism, no energy budget. It tests whether the *logic* of
fecundity — copying a code across a membrane — holds, and where it
breaks.

## Measured results (2026-12-06)

All thresholds were frozen **before** measuring. Viable means
fidelity ≥ 0.90 (fraction of bits preserved).

### Round 1 — the fecundity switch

- Fecundity falls with copy noise: viable 0.025 → 0.000 as σ goes
  0.1 → 1.5 (κ=1).
- Coupling is the switch: at σ=0.5, viable 1.000 at κ≤0.5, 0.050 at
  κ=1.0, 0.000 at κ≥2. Fidelity 0.998 (κ=0) → 0.642 (κ=4).
- **Pre-fecundity is real:** at σ=1.5 affinity is still 0.273 with
  zero viable children; at κ≥2 affinity 0.38/0.26 with zero viable.
  Affinity without fidelity.
- **Relaxation corrupts, it does not repair:** at σ=0.1 the raw copy's
  affinity is 0.995 and relaxation drags it to 0.616.
- Copy noise barely matters: fidelity flat 0.808 → 0.801 from σ=0.1
  to 0.8 while raw affinity falls 0.995 → 0.726.

### Round 2 — one number governs fecundity

Phase diagram (viable fraction, σ=0.5, 500 trials):

| κ | a=0.5 | a=1.0 | a=2.0 | a=3.0 |
|---|-------|-------|-------|-------|
| 0.50 | 0.046 | 1.000 | 1.000 | 1.000 |
| 0.60 | 0.038 | 0.958 | 1.000 | 1.000 |
| 0.70 | 0.002 | 0.328 | 1.000 | 1.000 |
| 1.00 | 0.000 | 0.044 | 1.000 | 1.000 |
| 1.50 | 0.000 | 0.000 | 0.048 | 1.000 |
| 2.00 | 0.000 | 0.000 | 0.034 | 0.334 |

**The boundary collapses onto one number: κ/a ≈ 0.67.** At equal
rescaled time (τ = a·t), the viable fraction is a function of κ/a
alone, and the viable/inviable boundary sits at **r₅₀ = 0.67**
(0.669 / 0.672 / 0.671 / 0.672 across a = 0.5 / 1 / 2 / 3 — identical
to three decimals). Template affinity must beat neighbour affinity by
that margin, or the code dies. The coarse round-2 estimate was ≈ 0.6;
0.67 is the pinned value. Note: the collapse holds at equal rescaled
time — at fixed step count it breaks in the transition zone, which is
itself a measurement: absolute scale matters through time, not
through strength.

- Lineages survive 3 generations where single-generation viability is
  high (κ=0.5, a=1: 98.2% viable at generation 3; κ=1, a=2: 99.2%).
- **Mutant lock-in:** at κ=1, a=1, the lineage loses the original code
  in generation 1 (4.8% viable) but then reproduces the *mutant* code
  almost perfectly (99.8% in generation 2, 99.9% in generation 3).
  Fecundity of *a* code is not fecundity of *the* code.
- A membrane with unpinned sites collapses fast: 100% viable with
  all sites coded, 61% at 75% pinned, 1% at 50%.

### Round 3 — attractor codes

- **No collapse onto a few codes:** 500 random codes land on 500
  distinct outcomes at κ=1. The attractor is a *smoothness class*:
  the set of blocky codes. Large, but structured.
- **The dynamics smooth domain walls:** a random code has ~24.5 runs
  (blocks). After one generation at κ=1: **9.3 runs**. At κ=2:
  **4.6 runs**.
- Travel: 8.3 bits at κ=1, 14.1 bits at κ=2.
- **At κ=2 the end state is consensus:** the largest attractor is
  all-ones, then all-zeros. The code is gone, replaced by a single
  bit.
- Strong pinning (a=2) preserves the code: travel 0.56 bits.
- Bit fraction stays ~0.50 overall: no bias in content. The
  selection is on wall count, not on what the code says.

### Round 4 — the constant, pinned at 0.67

- Fine r = κ/a grid at four pinning strengths, 500 trials per point.
- At fixed 200 steps the collapse FAILS in the transition zone
  (viable spread up to 0.57 at r = 0.65; r₅₀ drifts 0.738 → 0.633 as
  a grows). Fidelity still collapses (spread ≤ 0.065) — viability,
  a threshold on the fidelity distribution, amplifies the residual.
- Mechanism: the dynamics in rescaled time τ = a·t depend only on r
  and σ. Fixed steps meant different rescaled times per a (5 → 30),
  so stronger pinning gave coupling more time to erase the code.
- At fixed rescaled time (τ = 10) the collapse is exact: viable
  spread ≤ 0.054 at every r, fidelity spread ≤ 0.008, and
  **r₅₀ = 0.669 / 0.672 / 0.671 / 0.672**. The threshold is sharp:
  viable 0.94 at r = 0.6, 0.64 at 0.65, 0.31 at 0.7, 0.07 at 0.8.

### Round 5 — long lineages, universality, basins, noise

- **No error catastrophe.** Over 10 generations (κ=0.5, a=1) each
  generation copies its parent at ~0.99, while the original erodes
  slower and slower (0.988 → 0.915; per-generation loss falls from
  0.011 to 0.006 as the walls vanish). The mean code is still 91.5%
  the original at generation 10, but only ~61% of lineages are still
  viable — the population thins, the code does not collapse.
- **r₅₀ = 0.67 is universal in code length:** 0.681 / 0.673 / 0.676
  for N = 24 / 48 / 96.
- **Basins are narrow.** Flipping 1 bit of a code sends it to a
  different attractor 71% of the time (same-attractor rate 0.288);
  8+ flipped bits never share an attractor. The dynamics amplify
  small differences: 1 flipped bit becomes 1.6 bits of outcome
  difference. The attractor landscape is rugged.
- **The boundary is a surface in (r, σ):** r₅₀ = 0.699 at σ=0.25,
  0.670 at σ=0.5, below 0.55 at σ=1.0 (where even r=0.55 gives only
  14% viable). 0.67 is the σ=0.5 slice.

### Round 8 / v0.3.0 — DNA slide in hexagons: superposition, species,
calibration, long horizon (2026-12-10, local only)

**1/8 claims PASS (S1, vacuous); 7 FAIL — kept in the record.**

- The code slides on a 48-cell honeycomb torus (degree 6) instead
  of the 1D ring. **r_50(hex, per-edge κ/a) = 0.342** — in NEITHER
  frozen window: total-strength rival 0.22, per-edge rival 0.67.
  Neither scaling governs the hex boundary.
- The hex does NOT smooth walls in one generation (w 0.502 → 0.501
  at r_tot=0.5; 0.499 → 0.495 at r_tot=1.0). Wall smoothing needs
  strong per-edge coupling, not total.
- **Geometry, not feedback, delivers the long horizon:** the hex
  control lineage is still 0.868 viable at generation 30
  (F_vs_orig 0.944); the ring had thinned to 0.608 by generation 10.
- **The calibrator port fails here, cleanly:** anchor, coupling,
  and both levers are indistinguishable from control at gen 30
  (viable 0.868 / 0.876 / 0.872 vs 0.868; D 0.889 / 0.888 / 0.886
  vs 0.889). Deltas saturated 22/30 gens; ±5% authority cannot
  steer a D that marches monotonically away from target.
- Species (blocky vs random master) makes no difference at
  r_tot=0.5 (F 0.999 vs 0.998); cross-species attraction at
  a_x=0.5a is nil (excess +0.001 at d=6 and d=24). Wiring mixture
  is uninformative at this r_tot (both wirings viable 1.000).
- Full write-up: `results_v0.3.0.md` (prereg `prereg_v0.3.0.md`).

### Round 9 / v0.4.0 — species, attraction, and superposition NEAR
the hex boundary (2026-12-10, local only)

**5/5 claims PASS** — and the seed-12 re-run passes all five too.

- All three v0.3.0 unanswered questions rerun at the boundary
  (per-edge κ/a = 0.34, r_tot = 2.04, frozen from the v0.3.0
  r_50 = 0.342): **species matters enormously** (blocky master
  F 1.000 / viable 1.000 vs random masters pooled 0.830 / 0.184;
  gaps 0.170 / 0.816); **cross-species attraction is real in the
  contested regime** (0.5a pull: excess +0.130 at d=6, +0.101 at
  d=24; at d=6 it also lifts fidelity-to-own 0.843 → 0.956, while
  at d=24 a full-strength pull drops it 0.862 → 0.772); **the
  wiring mixture interpolates exactly** (viable 0.048 → 0.270
  from ring to hex, monotone, midpoint 0.003 from linear).
- **The stripe attractor shields the code completely:** cross-pull
  excess exactly 0.000 on the stripe master at both distances.
  A code in a strong attractor cannot be pulled at all; a code
  being erased can be pulled substantially.
- **Walls move at the boundary** (w 0.502 → 0.313), unlike at
  r_tot = 0.5 — wall smoothing needs strong per-edge coupling.
- **The lineage thins, it does not collapse:** viable 0.282 →
  0.002 over 30 generations at the boundary, but the mean code
  plateaus at F_vs_orig 0.763 (late slope −0.0016/gen) — no error
  catastrophe.
- **No stable direction for attraction:** the d=6 vs d=24 excess
  ordering flips between master samples and seeds, so neither
  "grows with distance" nor "stronger toward near" is a law.
  The prereg dropped the direction bar before measuring, on pilot
  evidence. One random master in five stays 0.82 viable at the
  boundary while the rest collapse — which masters survive is a
  new open question.
- Full write-up: `results_v0.4.0.md` (prereg `prereg_v0.4.0.md`).

## Files

- `sim.py` — round 1 (noise sweep, coupling sweep, pinning, relaxation).
- `sim2.py` — round 2 (phase diagram, lineages, heterogeneous
  membrane, relaxation length).
- `sim3.py` — round 3 first attempt. Design error, kept for the
  record: it started codes with σ=0, and an exact code is a fixed
  point of the dynamics, so nothing moved. Do not use it as a result.
- `sim3b.py` — round 3 corrected (σ=0.5, like a real copy).
- `sim4.py` — round 4 (fine r = κ/a grid, fixed 200 steps — the
  collapse FAILS in the transition zone, which exposes the rescaled
  time).
- `sim4b.py` — round 4b (same grid, rescaled time τ = 10 fixed —
  the collapse holds and r₅₀ = 0.67).
- `sim5.py` — round 5 (10-generation lineages, N dependence,
  basin structure, σ dependence of r₅₀).
- `sim6.py` — round 6 (heat sweep, r_50 vs heat, delivery test).
- `sim7.py` — round 7 (pin eta_c: fine sweep + finite size, seed 8).
- `sim7b.py` — round 7b (extended grid to eta=0.75, seed 9).
- `sim8.py` — round 8 / v0.3.0 (hexagon lattice, wiring mixture,
  master-pattern species, cross-species attraction, calibration
  lineages over 30 generations, seed 10).
- `test_sim8.py` — v0.3.0 tests (10 passed).
- `prereg_v0.3.0.md` — frozen claims before measuring.
- `results_v0.3.0.md` + `results_v0.3.0.json` — measured results.
- `sim9.py` — round 9 / v0.4.0 (species, attraction, and
  superposition NEAR the hex boundary, κ/a = 0.34, control-only
  30-generation lineage, seed 11; reuses sim8's machinery).
- `test_sim9.py` — v0.4.0 tests (9 passed).
- `prereg_v0.4.0.md` — frozen claims before measuring (two
  pilot-driven design fixes recorded before the scored run).
- `results_v0.4.0.md` + `results_v0.4.0.json` — measured results
  (5/5 PASS; seed-12 re-run passes all five too).
- `results.md` — full write-up of all four rounds, assertions vs
  measured, and the honest limits.

## Run

```sh
python3 sim.py    # round 1
python3 sim2.py   # round 2 (phase diagram, lineages)
python3 sim3b.py  # round 3 corrected (attractor codes)
python3 sim4.py   # round 4 (fine r grid, fixed steps)
python3 sim4b.py  # round 4b (same grid, rescaled time fixed)
python3 sim5.py   # round 5 (lineages, N, basins, sigma)
python3 sim6.py   # round 6 (heat sweep, r_50 vs heat, delivery test)
python3 sim7.py   # round 7 (pin eta_c: fine sweep + finite size, seed 8)
python3 sim7b.py  # round 7b (extended grid to eta=0.75, seed 9)
python3 sim8.py   # round 8 / v0.3.0 (hexagons, species, calibration, seed 10)
python3 -m pytest test_sim8.py -q  # v0.3.0 tests (10 passed)
python3 sim9.py   # round 9 / v0.4.0 (near the hex boundary, seed 11)
python3 -m pytest test_sim9.py -q  # v0.4.0 tests (9 passed)
```

Standard library + NumPy only. Seeds are fixed in each script.

## Honest limits

- Classical phase toy, no DNA chemistry, no metabolism, no energy.
- The child is seeded from the parent by hand; pinning is imposed,
  not emergent.
- Tests the logic of copying across a membrane, not life.

## Licence

Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP).
SPDX-License-Identifier: AGPL-3.0-only. See `LICENSE`.
