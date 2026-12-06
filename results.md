# DNA infinity / fecundity / self-membrane — measured results

Date: 2026-12-06. Code: `sim.py` (seed 0, N=48, 200 trials per point,
200 relaxation steps). Viability frozen before measuring: fidelity >= 0.90.

## Model

Membrane = ring of 48 phase oscillators. Code = binary pattern written as
phases 0 / pi. Code space 2^48 = 2.815e14 (the "infinity": possible codes,
not realised ones). Reproduction = child ring copied from the parent with
Gaussian noise sigma, then relaxed under double-well pinning `a` (toward
0/pi) plus nearest-neighbour coupling `kappa`.

- affinity A = mean cos(child - parent); fidelity F = decoded bits matching.
- fecundity = fraction of children with F >= 0.90 (viable).
- pre-fecundity = copies exist (A > 0) but no child is viable (fecundity 0).

## Measured

Fecundity vs copy noise sigma (kappa=1, a=1):

| sigma | aff_raw | aff | fidelity | exact | viable |
|-------|---------|-----|----------|-------|--------|
| 0.1   | 0.995   | 0.616 | 0.808 | 0.000 | 0.025 |
| 0.3   | 0.954   | 0.638 | 0.819 | 0.000 | 0.025 |
| 0.5   | 0.883   | 0.637 | 0.819 | 0.000 | 0.025 |
| 0.8   | 0.726   | 0.601 | 0.801 | 0.000 | 0.015 |
| 1.0   | 0.610   | 0.528 | 0.764 | 0.000 | 0.010 |
| 1.5   | 0.326   | 0.273 | 0.637 | 0.000 | 0.000 |

Fecundity vs coupling kappa (sigma=0.5, a=1):

| kappa | aff_raw | aff | fidelity | exact | viable |
|-------|---------|-----|----------|-------|--------|
| 0.0   | 0.882   | 0.996 | 0.998 | 0.900 | 1.000 |
| 0.5   | 0.881   | 0.975 | 0.988 | 0.540 | 1.000 |
| 1.0   | 0.882   | 0.645 | 0.823 | 0.000 | 0.050 |
| 2.0   | 0.880   | 0.378 | 0.706 | 0.000 | 0.000 |
| 4.0   | 0.882   | 0.260 | 0.642 | 0.000 | 0.000 |

Pinning a=0 vs a=1 (sigma=0.5, kappa=1): a=0 -> aff 0.209,
fidelity 0.630, viable 0.000. a=1 -> aff 0.653, fidelity 0.827,
viable 0.040.

## Assertions vs measured

- A1 fecundity falls with sigma: HOLDS (viable 0.025 -> 0.000).
- A2 stronger coupling reduces fidelity: HOLDS, sharply. Viable
  1.000 at kappa=0.5, 0.050 at kappa=1.0, 0.000 at kappa>=2.
  Coupling is the fecundity switch, not the copy noise.
- A3 pre-fecundity threshold exists: HOLDS. At sigma=1.5 affinity is
  still 0.273 with zero viable children; at kappa>=2 affinity is
  0.38/0.26 with zero viable children.
- A4 relaxation increases affinity (membrane corrects errors): FAILS.
  At sigma=0.1 the raw copy has affinity 0.995 and relaxation drags
  it to 0.616. The membrane corrupts the copy; it does not repair it.

## Reading

- Copy noise barely matters: fidelity is flat 0.808 -> 0.801 from
  sigma=0.1 to 0.8 while raw affinity falls 0.995 -> 0.726. The
  membrane's own dynamics set the outcome, not the copy quality.
- Two affinities compete: template affinity (pinning, preserves the
  code) vs neighbour affinity (coupling, erases differences between
  neighbours). Fecundity lives where template affinity wins.
  Mechanism: coupling drives the ring toward consensus (all 0 or all
  pi); a random code is ~50/50, so consensus erases it.
- Exact copies essentially never happen once coupling is on
  (exact = 0.000 at every kappa >= 1, every sigma). Reproduction here
  is approximate; viability is a threshold on approximation.
- Pre-fecundity boundary is sharp in coupling: between kappa=0.5 and
  kappa=1.0 viability collapses 1.000 -> 0.050.

## Honest limits

Classical phase toy, not DNA chemistry, no cell, no metabolism, no
energy budget. The child is initialised from the parent by hand (no
autonomous copying mechanism); the double-well pinning is imposed,
not emergent. Threshold values are specific to this toy's parameters
(a=1, N=48, 200 steps). It tests the logic (coding -> affinity ->
threshold -> reproduction), not life.

## Next

Refine kappa_c (sweep 0.6, 0.7, 0.8, 0.9); test stronger pinning
(a=2) and longer relaxation to see if the boundary moves; test a
heterogeneous membrane (pinning on a subset of sites).

---

# Round 2 — phase diagram, lineages, heterogeneous membrane

Date: 2026-12-06. Code: `sim2.py` (vectorised, seed 1, N=48,
500 trials/lineages per point, sigma=0.5). Same viability threshold
(F >= 0.90). Sanity: round-1 points reproduced (kappa=0.5 fidelity
0.989 vs 0.988; kappa=1.0 fidelity 0.829 vs 0.823, viable 0.044 vs
0.050).

## Phase diagram: viable fraction (sigma=0.5)

| kappa | a=0.5 | a=1.0 | a=2.0 | a=3.0 |
|-------|-------|-------|-------|-------|
| 0.00  | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.25  | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.50  | 0.046 | 1.000 | 1.000 | 1.000 |
| 0.60  | 0.038 | 0.958 | 1.000 | 1.000 |
| 0.70  | 0.002 | 0.328 | 1.000 | 1.000 |
| 0.80  | 0.000 | 0.086 | 1.000 | 1.000 |
| 0.90  | 0.000 | 0.052 | 1.000 | 1.000 |
| 1.00  | 0.000 | 0.044 | 1.000 | 1.000 |
| 1.50  | 0.000 | 0.000 | 0.048 | 1.000 |
| 2.00  | 0.000 | 0.000 | 0.034 | 0.334 |

Fidelity falls gradually with kappa and rises with a; viability
collapses sharply (threshold effect).

## Assertions vs measured

- B1 kappa_c increases with a: HOLDS, strongly. Boundary:
  a=0.5 -> kappa_c ~0.25-0.5; a=1 -> ~0.6-0.7; a=2 -> ~1.0-1.5;
  a=3 -> ~1.5-2.0. **The boundary collapses onto one number:
  kappa/a ~= 0.6 at fixed steps.** One dimensionless ratio governs
  fecundity. **Correction (round 4): the coarse 0.6 was the
  fixed-steps estimate. The pinned constant is r_50 = 0.67 at equal
  rescaled time — see round 4.**
- B2 lineages decay; kappa=0.5 stays > 0.9 viable over 3 gens,
  kappa=1 collapses by gen 2: HOLDS. kappa=0.5, a=1: F_vs_orig
  0.988 -> 0.977 -> 0.967, viable_vs_orig 1.000 -> 0.998 -> 0.982.
  kappa=1, a=1: viable_vs_orig 0.048 at gen 1, stays ~0.045.
  kappa=1, a=2 (stronger wells rescue the lineage): viable 1.000
  -> 0.994 -> 0.992.
- B3 partial pinning reduces fecundity monotonically: HOLDS.
  kappa=0.5, a=1: p=1.00 viable 1.000; p=0.75 viable 0.608;
  p=0.50 viable 0.010; p=0.25 viable 0.000. The membrane needs
  nearly all sites coded to reproduce.
- B4 longer relaxation helps at kappa=0, hurts at kappa>=1: HOLDS
  in direction, with a caveat. kappa=0 is already saturated at 50
  steps (fidelity 0.998, viable 1.000 at 50/200/1000 steps — no
  measurable help). kappa=1: viable 0.208 at 50 steps -> 0.038 at
  200 steps -> 0.042 at 1000 steps. The damage is done by 200 steps.

## New finding: mutant lock-in (attractor codes)

At kappa=1, a=1, the lineage loses the original code in generation 1
(F_vs_parent 0.828, viable 0.048) — but then reproduces the MUTANT
code almost perfectly: gen 2 F_vs_parent 0.998, gen 3 F_vs_parent
0.999, while F_vs_orig freezes at ~0.825. The membrane has attractor
codes: a code the dynamics like is reproduced faithfully; a random
code is pulled onto an attractor in one generation and then stays.
Fecundity of *a* code is not fecundity of *the* code. The original
code is lost in one generation, but the lineage is fecund thereafter
— with a different code.

## Reading

- One number, kappa/a, separates the fecund from the pre-fecund
  across the whole diagram, with the threshold pinned at r_50 = 0.67
  (round 4, equal rescaled time). Template affinity must beat
  neighbour affinity by that margin.
- The code space is 2^48, but the dynamics only keep a subset of it:
  the attractor codes. **Correction (round 3): the attractor set is
  NOT small — 500 random codes land on 500 distinct outcomes. It is
  a smoothness class (the blocky codes), large but structured.**
  Pre-fecundity is not "no copying" — it is copying onto an
  attractor that is not the parent.
- A lineage can be fecund while the original code dies in generation
  1. That is mutation fixation in one step, not gradual decay.

## Next (by value)

1. Characterise attractor codes: what makes a code stable under the
   dynamics (bit fraction, run structure)? Sample many random codes,
   relax, cluster the outcomes — how many distinct attractors exist?
2. Finer kappa/a grid near 0.6 to pin the constant.
3. Basin size: from a random code, how far (in bits) is the attractor
   it lands on?

---

# Round 3 — attractor codes

Date: 2026-12-06. Code: `sim3b.py` (self-contained, seed 3, N=48,
T=500 random codes, copy noise sigma=0.5, 200 steps). A "run" is a
maximal block of equal bits; a random 48-bit code has ~24.5 runs.

## Design error in the first attempt (sim3.py) — owned

The first round-3 script started codes with sigma=0, exactly on 0/pi.
An exact code is a FIXED POINT of the dynamics (pinning and coupling
forces are both zero there), so nothing moved: Hamming 0.00,
distinct 500/500 at kappa=1 — a trivial non-result, not a
measurement of attractors. The corrected run (sim3b.py) starts each
code with copy noise sigma=0.5, like a real child. One genuine side
finding from the flawed run: at kappa=2, a=1, exact codes are
UNSTABLE fixed points — floating-point noise alone moved them 4.10
bits on average, toward blockier codes (runs 16.8). (sim3.py also
re-runs sim2 on import; sim3b.py is self-contained and supersedes it.)

## Corrected results (sigma=0.5)

| kappa | a | distinct | largest | Hamming mean | Hamming median | bitfrac | runs out | runs in |
|-------|---|----------|---------|--------------|----------------|---------|----------|---------|
| 1.0   | 1 | 500/500  | 0.002   | 8.31         | 8              | 0.498   | 9.3      | 24.5    |
| 2.0   | 1 | 491/500  | 0.008   | 14.09        | 14             | 0.500   | 4.6      | 24.5    |
| 1.0   | 2 | 500/500  | 0.002   | 0.56         | 0              | 0.498   | 23.4     | 24.4    |
| 0.5   | 1 | 500/500  | 0.002   | 0.53         | 0              | 0.503   | 23.7     | 24.6    |

At kappa=2, a=1: the largest attractor is all-1s (4 codes) and the
second is all-0s (3 codes) — total consensus is a real attractor
basin. At kappa=1, a=1: top outcomes are extremely blocky (e.g. 34
zeros, 11 ones, 3 zeros — 3 runs).

## Assertions vs measured

- C1' distinct attractors stay many (~500), no collapse onto few
  codes: HOLDS (500/500 at kappa=1; 491/500 at kappa=2). The
  attractor is not a few codes — it is a smoothness class: the set
  of blocky codes. Large, but structured.
- C2' outcomes blockier than starts (runs < 20 at kappa=1): HOLDS,
  strongly. Runs 24.5 -> 9.3 at kappa=1; 24.5 -> 4.6 at kappa=2.
- C3' travel ~= 8 bits at kappa=1, larger at kappa=2: HOLDS (8.31
  and 14.09; medians 8 and 14).
- C4' stronger pinning -> smaller travel, runs closer to start:
  HOLDS. a=2 at kappa=1: Hamming 0.56 (vs 8.31 at a=1), runs 23.4
  (vs 9.3).

## Reading

- Mechanism: coupling smooths domain walls. Each generation, the
  number of walls falls (24.5 -> 9.3 in one generation at kappa=1).
  The code that survives is a blocky code with few walls. That is
  why round-2 lineages lock in: after generation 1 the code is
  already blocky, so generation 2 has almost no walls left to smooth
  (F_vs_parent 0.998).
- At kappa=2 the end state is often total consensus (all-0 or
  all-1): the code is gone, replaced by a single bit. Pre-fecundity
  at high coupling is not "no copying" — it is copying onto
  consensus.
- The 2^48 code space is not the attractor space. The dynamics keep
  only the blocky subset, and the blocky subset is still huge — which
  is why distinct stays ~500 while the code itself is transformed.
- Bit fraction stays ~0.50 overall: no global bias toward 0 or 1.
  The selection is on wall count, not on content.

---

# Round 4 — pinning the constant (and why the first pin missed)

Date: 2026-12-06. Code: `sim4.py` (seed 4) and `sim4b.py` (seed 5),
N=48, 500 trials per point, sigma=0.5. r = kappa/a. r_50 = the ratio
where viable fraction crosses 0.5, linearly interpolated.

## Round 4: fine grid, fixed 200 steps

Viable fraction vs r:

| r | a=0.5 | a=1.0 | a=2.0 | a=3.0 |
|---|-------|-------|-------|-------|
| 0.40 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.50 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.55 | 0.998 | 1.000 | 0.990 | 0.970 |
| 0.60 | 0.990 | 0.936 | 0.774 | 0.764 |
| 0.65 | 0.924 | 0.630 | 0.414 | 0.358 |
| 0.70 | 0.690 | 0.338 | 0.192 | 0.166 |
| 0.80 | 0.194 | 0.084 | 0.048 | 0.040 |

r_50: a=0.5 -> 0.738; a=1 -> 0.672; a=2 -> 0.638; a=3 -> 0.633.

## Assertions vs measured (round 4)

- D1 viable fraction collapses onto r alone: FAILS as stated. The
  collapse holds at low r (spread <= 0.03 at r <= 0.55) but breaks
  in the transition zone: spread 0.226 at r=0.6, 0.566 at r=0.65,
  0.524 at r=0.7. The ratio is not the whole story.
- D2 r_50 the same across a, in [0.6, 0.7]: PARTIAL. a=1, 2, 3 are
  in [0.633, 0.672]; a=0.5 is 0.738, outside.
- Fidelity, however, DOES collapse onto r (spread <= 0.065 at every
  r: e.g. 0.973/0.955/0.934/0.931 at r=0.6). Viability is a threshold
  on the fidelity distribution, so it amplifies small mean
  differences near F = 0.90.

## Why the collapse failed: rescaled time

The dynamics in rescaled time tau = a*t depend only on r and the
initial displacement sigma. Round 4 held STEPS fixed (200), so
rescaled time tau = a*steps*dt differed across a: 5 at a=0.5, 30 at
a=3. Stronger pinning ran longer in rescaled time, giving coupling
more time to erase the code — which is why larger a did worse at
fixed r. The finite step count broke the scale invariance.

## Round 4b: same grid, rescaled time fixed (tau = 10)

Steps = 200/a (400 / 200 / 100 / 67). Viable fraction vs r:

| r | a=0.5 | a=1.0 | a=2.0 | a=3.0 | spread |
|---|-------|-------|-------|-------|--------|
| 0.40 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| 0.50 | 1.000 | 1.000 | 1.000 | 1.000 | 0.000 |
| 0.55 | 0.998 | 0.996 | 0.998 | 0.998 | 0.002 |
| 0.60 | 0.946 | 0.926 | 0.906 | 0.938 | 0.040 |
| 0.65 | 0.606 | 0.660 | 0.648 | 0.638 | 0.054 |
| 0.70 | 0.330 | 0.296 | 0.294 | 0.328 | 0.036 |
| 0.80 | 0.076 | 0.066 | 0.090 | 0.066 | 0.024 |

r_50: **a=0.5 -> 0.669; a=1 -> 0.672; a=2 -> 0.671; a=3 -> 0.672.**
Fidelity spread across a at fixed r: <= 0.008 everywhere.

## Assertion vs measured (round 4b)

- D3 with rescaled time fixed, viable fraction collapses onto r
  (spread < 0.10) and r_50 is the same across a (within 0.05):
  HOLDS, decisively. Max spread 0.054; r_50 identical to three
  decimals: **0.67**.

## Reading

- **The pinned constant is r_50 = 0.67.** At equal rescaled time,
  fecundity is a function of kappa/a alone, with the viable/inviable
  boundary at 0.67. The round-2 "≈ 0.6" was the coarse-grid,
  fixed-steps estimate; 0.67 is the measured value.
- The failed collapse was itself informative: it exposed the second
  clock in the system. Absolute scale matters through time, not
  through strength — pinning and coupling set rates, and the code
  dies when coupling gets enough rescaled time to smooth the walls.
- The threshold is sharp in r: viable 0.94 at r=0.6, 0.64 at r=0.65,
  0.31 at r=0.7, 0.07 at r=0.8 (tau=10, all a).

---

# Round 5 — long lineages, universality, basins, noise

Date: 2026-12-06. Code: `sim5.py` (seed 6, 500 trials/lineages per
point). tau = 10 (rescaled time) unless noted.

## E1: 10-generation lineages (sigma=0.5)

| gen | kappa=0.5, a=1: F_vs_parent / F_vs_orig / viable | kappa=1, a=2: F_vs_parent / F_vs_orig / viable |
|-----|--------------------------------------------------|-------------------------------------------------|
| 1 | 0.988 / 0.988 / 1.000 | 0.987 / 0.987 / 1.000 |
| 2 | 0.989 / 0.977 / 0.994 | 0.990 / 0.977 / 0.994 |
| 3 | 0.990 / 0.968 / 0.986 | 0.990 / 0.968 / 0.986 |
| 4 | 0.991 / 0.958 / 0.952 | 0.991 / 0.959 / 0.950 |
| 5 | 0.991 / 0.950 / 0.916 | 0.993 / 0.952 / 0.916 |
| 6 | 0.993 / 0.943 / 0.868 | 0.992 / 0.944 / 0.862 |
| 7 | 0.992 / 0.935 / 0.804 | 0.993 / 0.937 / 0.802 |
| 8 | 0.993 / 0.928 / 0.736 | 0.994 / 0.931 / 0.752 |
| 9 | 0.993 / 0.921 / 0.662 | 0.994 / 0.925 / 0.702 |
| 10 | 0.994 / 0.915 / 0.608 | 0.994 / 0.919 / 0.648 |

## E2: r_50 vs code length N (a=1, tau=10, sigma=0.5)

| N | viable at r=0.55 / 0.6 / 0.65 / 0.7 / 0.75 | r_50 |
|---|---------------------------------------------|------|
| 24 | 0.996 / 0.904 / 0.662 / 0.402 / 0.270 | 0.681 |
| 48 | 0.998 / 0.940 / 0.656 / 0.324 / 0.132 | 0.673 |
| 96 | 1.000 / 0.992 / 0.716 / 0.296 / 0.074 | 0.676 |

## E3: basin structure (kappa=1, a=1, tau=10, sigma=0.5)

Same copy noise for both codes, so any outcome difference comes
from the flipped bits. k = bits flipped in the starting code.

| k flipped | same attractor | Hamming(outcomes) |
|-----------|----------------|-------------------|
| 1 | 0.288 | 1.60 bits |
| 2 | 0.092 | 3.01 bits |
| 4 | 0.006 | 5.48 bits |
| 8 | 0.000 | 9.95 bits |
| 16 | 0.000 | 16.25 bits |

## E4: r_50 vs copy noise sigma (a=1, tau=10, N=48)

| sigma | viable at r=0.55 / 0.6 / 0.65 / 0.7 / 0.75 | r_50 |
|-------|---------------------------------------------|------|
| 0.25 | 1.000 / 1.000 / 0.832 / 0.494 / 0.244 | 0.699 |
| 0.50 | 1.000 / 0.932 / 0.632 / 0.296 / 0.114 | 0.670 |
| 1.00 | 0.140 / 0.086 / 0.042 / 0.008 / 0.012 | < 0.55 (no crossing in grid) |

## Assertions vs measured

- E1 F_vs_orig decays ~linearly and crosses 0.90 around gen 8-10;
  F_vs_parent stays ~0.99: PARTIAL. F_vs_parent holds (0.988-0.994
  throughout). But the decay is NOT linear — it SLOWS: per-gen loss
  -0.011, -0.009, -0.010, -0.008, -0.007, -0.008, -0.007, -0.007,
  -0.006. F_vs_orig is still 0.915 at gen 10 — the 0.90 crossing
  has NOT happened. No sharp error catastrophe: the lineage
  asymptotes toward a blocky code as the walls vanish. The mean
  stays above threshold while the viable fraction falls (0.608 at
  gen 10) — the distribution widens. Bonus: the two configs share
  r=0.5 and their lineages are nearly identical (0.915 vs 0.919 at
  gen 10) — the r-collapse holds across generations too.
- E2 r_50 N-independent within +-0.03: HOLDS, decisively. 0.681 /
  0.673 / 0.676 — within 0.008. The constant 0.67 is universal in
  code length.
- E3 1-bit flips usually land on the same attractor (agreement >
  0.5); 8+ bit flips rarely do (< 0.1): PARTIAL. The fall holds and
  8+ is 0.000 — but 1-bit agreement is only 0.288, NOT > 0.5.
  Basins are NARROW: a single flipped bit usually sends the code to
  a different attractor (71% of the time). The dynamics AMPLIFY
  small differences: 1 flipped bit becomes 1.60 bits of outcome
  difference. The attractor landscape is rugged — many nearby
  attractors, small basins.
- E4 r_50 decreases as sigma increases: HOLDS. 0.699 (sigma=0.25)
  -> 0.670 (sigma=0.5) -> < 0.55 (sigma=1.0, where even r=0.55
  gives only 14% viable). The boundary is a surface in (r, sigma):
  0.67 is the sigma=0.5 slice.

## Reading

- Fecundity lives in a region of (r, sigma) space, bounded by
  r_50(sigma): ~0.70 at sigma=0.25, 0.67 at sigma=0.5, below 0.55
  at sigma=1.0. The constant 0.67 is the sigma=0.5 slice, universal
  in N.
- A lineage does not die in a catastrophe. It erodes: each
  generation copies its parent well (F_vs_parent ~0.99) while the
  original drifts, slower and slower as the walls disappear. After
  10 generations the mean code is still 91.5% the original, but
  only ~61% of lineages are still viable — the lineage population
  thins rather than the code collapsing.
- The attractor landscape is rugged, not smooth: flipping one bit
  usually changes the destination. That is why round 3 found 500
  distinct attractors for 500 codes — every code has (nearly) its
  own attractor, and neighbours in code space do not share it.
