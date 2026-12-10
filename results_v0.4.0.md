# Round 9 / v0.4.0 — Species, attraction, and superposition NEAR the
# hex boundary

Date: 2026-12-10. Code: `sim9.py` (seed 11 — FRESH), tests
`test_sim9.py` (9 passed). Preregistration: `prereg_v0.4.0.md`
(frozen BEFORE measuring; two pilot-driven design fixes recorded
in it — master pooling and dropping the M2b direction bar — both
made before the scored run). Local only — NOT pushed to GitHub.

## Model

Same dynamics as v0.3.0 (sim8.py, reused): 48-cell honeycomb torus
(degree 6, 144 edges), binary code as phases 0/π, child = parent +
copy noise σ = 0.5, relaxed τ = 10 under pinning `a = 1` and
neighbour coupling `κ`. Viable = F ≥ 0.90. The one change of
regime: the operating point is the hex boundary itself, per-edge
κ/a = 0.34 (r_tot = 2.04), frozen from the v0.3.0 measured
r_50 = 0.342. At r_tot = 0.5 (v0.3.0) nothing threatened the code;
here coupling bites. Calibration is NOT re-tested: v0.3.0 showed
the calibrator adds nothing.

Superposition = classical mixture of two wirings (NOT quantum):
each child is relaxed under ring wiring (prob 1−p) or hex wiring
(prob p) at matched r_tot = 2.04. Species = a master bit-pattern
the lineage starts from. Cross-species attraction = a targeted
pull −a_x·sin(θ − ψ_other) toward another species' master.

Design fix (pilots 3–4, before measuring): a single drawn master
is a lottery at the boundary — per-master fidelity ranged
0.79–0.91 across random masters with nearly identical wall
fractions, and the cross-pull excess at d=6 ranged 0.033–0.208.
Every RANDOM-master arm therefore pools 5 masters × 100 trials
(= 500 trials per point). The blocky arm (one fixed stripe) and
the stripe control arm keep 500 trials on their single master.

## Measured

### M1b: master species on hex at the boundary (κ/a = 0.34)

| species | w_master | fidelity | viable |
|---------|----------|----------|--------|
| blocky (stripe) | 0.167 | 1.000 | 1.000 |
| random (pooled, 5 masters) | 0.533 | 0.830 | 0.184 |

Per-master random fidelity: 0.790 / 0.830 / 0.914 / 0.823 / 0.793
(w 0.542 / 0.542 / 0.514 / 0.528 / 0.542). Per-master viable:
0.010 / 0.010 / 0.820 / 0.030 / 0.050 — bimodal: one master in
five stays mostly viable, the rest collapse.

F_blocky − F_random = 0.170 (bar ≥ 0.05);
viable_blocky − viable_random = 0.816 (bar ≥ 0.10).

### M2b: cross-species attraction at the boundary (random own masters, pooled 5 × 100)

| d | a_x | F_to_own | F_to_other |
|---|-----|----------|------------|
| 6 | 0.0 | 0.843 | 0.761 |
| 6 | 0.5 | 0.956 | 0.891 |
| 6 | 1.0 | 0.951 | 0.922 |
| 24 | 0.0 | 0.862 | 0.515 |
| 24 | 0.5 | 0.834 | 0.616 |
| 24 | 1.0 | 0.772 | 0.724 |

Excess attraction at a_x = 0.5a: d=6 → +0.130, d=24 → +0.101
(bars ≥ 0.05 each). At a_x = 1.0a: d=6 → +0.161, d=24 → +0.209.
Per-master F_to_other at a_x = 0.5: d=6: 0.896 / 0.859 / 0.923 /
0.911 / 0.867; d=24: 0.577 / 0.556 / 0.636 / 0.679 / 0.632 —
every master positive at both distances.

Control arm (stripe own master, v0.3.0 design, 500 trials):

| d | a_x | F_to_own | F_to_other |
|---|-----|----------|------------|
| 6 | 0.0 | 1.000 | 0.875 |
| 6 | 0.5 | 1.000 | 0.875 |
| 24 | 0.0 | 1.000 | 0.500 |
| 24 | 0.5 | 1.000 | 0.500 |

Excess exactly 0.000 at both d — the stripe attractor shields
the code completely, replicating v0.3.0 at the boundary.

### S1b: wiring mixture at matched r_tot = 2.04

| p(hex) | viable | fidelity |
|--------|--------|----------|
| 0.00 (ring) | 0.048 | 0.829 |
| 0.25 | 0.110 | 0.836 |
| 0.50 | 0.162 | 0.843 |
| 0.75 | 0.190 | 0.849 |
| 1.00 (hex) | 0.270 | 0.858 |

Endpoints differ: 0.270 − 0.048 = +0.222 (bar ≥ 0.15). Max
adjacent inversion 0.000 (bar ≤ 0.05). Midpoint:
|viable(0.5) − (viable(0) + viable(1))/2| = |0.162 − 0.159| =
0.003 (bar ≤ 0.10).

### H2b: hex wall-edge fraction after one generation (κ/a = 0.34)

w 0.502 → 0.313 (bars: w_out ≤ 0.40, drop ≥ 0.05).

### L1: 30-generation control lineage on hex at the boundary

| gen | F_vs_orig | viable_vs_orig |
|-----|-----------|----------------|
| 1 | 0.861 | 0.282 |
| 2 | 0.840 | 0.108 |
| 3 | 0.831 | 0.074 |
| 5 | 0.822 | 0.054 |
| 10 | 0.804 | 0.020 |
| 15 | 0.790 | 0.016 |
| 20 | 0.780 | 0.010 |
| 25 | 0.770 | 0.006 |
| 30 | 0.763 | 0.002 |

Late slope of F_vs_orig (gens 21–30): −0.0016/gen.
Gen 30: viable 0.002 (bar ≤ 0.05), F_vs_orig 0.763 (bar ≥ 0.70).
For reference, v0.3.0 at r_tot = 0.5: viable 0.868 at gen 30,
F_vs_orig 0.944.

## Assertions vs measured

- **M1b: PASS.** F gap 0.170 (bar 0.05), viable gap 0.816 (bar
  0.10). At the boundary the master pattern matters enormously:
  the stripe copies perfectly while random masters copy at 0.830
  and mostly die.
- **M2b: PASS.** Excess +0.130 at d=6 and +0.101 at d=24 (bars
  0.05). The cross-pull moves fidelity-to-other measurably at
  both distances, in the contested regime. Ordering reported,
  not scored: d=6 > d=24 here.
- **S1b: PASS — and this time not vacuous.** Endpoints differ by
  0.222, viability rises monotonically with p (no inversion),
  and the midpoint sits 0.003 from the linear interpolation.
  The mixture interpolates between ring and hex.
- **H2b: PASS.** Walls fall 0.502 → 0.313 at the boundary. Wall
  smoothing needs strong per-edge coupling — at κ/a = 0.34 it
  happens; at r_tot = 0.5 (per-edge 0.083) it did not.
- **L1: PASS.** Viable 0.002 at gen 30 (bar ≤ 0.05) and
  F_vs_orig 0.763 (bar ≥ 0.70). The lineage thins to
  near-extinction, but the mean code plateaus well above random.

**Score: 5/5 PASS.**

## Robustness (not scored): fresh seed 12

Full re-run with seed 12 (same code, same frozen bars): M1b F
gap 0.154 / viable gap 0.874; M2b excess +0.146 at d=6, +0.136
at d=24; S1b endpoint diff +0.192, max inversion 0.000,
midpoint error 0.032; H2b w 0.503 → 0.308; L1 gen 30 F 0.765,
viable 0.002. All five claims pass on the second seed as well.
Deterministic re-run with seed 11 reproduces
results_v0.4.0.json byte-for-byte.

## Reading

- **Species is real where coupling bites.** v0.3.0's M1 FAIL
  (ΔF 0.0016) was a regime artifact: at r_tot = 0.5 nothing
  threatens any code. At the boundary the stripe master is a
  perfect attractor (F = 1.000, viable 1.000) while random
  masters erode to 0.830 and mostly die (viable 0.184). The
  blocky attractor class round 3 found on the ring transfers
  to the hex — and at the boundary it is the difference between
  survival and extinction. The pooled random viable (0.184) is
  itself bimodal across masters: one master in five stayed
  0.82 viable, the rest 0.01–0.05. Which random codes survive
  the boundary is itself a lottery — the master, not just the
  regime, decides.
- **Attraction is real in the contested regime, and the
  attractor shields the code.** The 0.5a cross-pull moves
  fidelity-to-other by +0.13 / +0.10 at d=6 / d=24 when the own
  master is random and contested — but exactly 0.000 when the
  own master is the stripe. A code sitting in a strong attractor
  cannot be pulled at all; a code being erased can be pulled
  substantially. Two further signatures: at d=6 the pull LIFTS
  fidelity-to-own (0.843 → 0.956), because a near master agrees
  on 42/48 sites and the pull reinforces them — attraction to a
  near neighbour stabilizes the code. At d=24 the stronger pull
  (a_x = 1.0) DROPS fidelity-to-own (0.862 → 0.772): a far master
  fights the own template on half the sites. Attraction helps
  near, hurts far — at full strength.
- **The ordering of the two excesses has no stable direction.**
  Seed 11: +0.130 (d=6) vs +0.101 (d=24). Seed 12: +0.146 vs
  +0.136. Pilot 3 (5 masters): +0.076 vs +0.120. Pilot 4 (10
  masters): +0.126 vs +0.087. Both orderings occur; the two
  excesses are comparable in size (~0.1) and their difference
  is smaller than the master-to-master spread. Neither
  v0.3.0's "attraction grows with distance" nor pilot 2's
  "stronger toward near masters" survives as a general law.
  The prereg was right to drop the direction bar before
  measuring.
- **Superposition interpolates — exactly.** Viability rises
  monotonically from ring 0.048 to hex 0.270, and the midpoint
  lands 0.003 from the linear interpolation. Honest note: this
  is partly structural — a per-child mixture makes any
  population mean a convex combination of the endpoints by
  construction, so exact interpolation is expected, not a
  discovery. The discovery is the negative: no interference.
  The mixture does nothing the endpoints don't already do.
- **Wall smoothing is a per-edge-strength effect.** At the
  boundary (per-edge κ/a = 0.34) walls fall 0.50 → 0.31 in one
  generation; at r_tot = 0.5 (per-edge 0.083) they did not move
  at all. Together with the ring (per-edge κ = 1.0, runs
  24.5 → 9.3), the picture is consistent: walls move when the
  per-edge pull is strong, and the hex boundary is where that
  pull first suffices.
- **At the boundary the lineage thins, it does not collapse.**
  Viable lineages fall 0.282 → 0.002 over 30 generations, but
  the mean code only erodes 0.861 → 0.763 and flattens late
  (slope −0.0016/gen). No error catastrophe: the code does not
  fall to consensus (0.50) or vanish — it erodes to a smoother
  attractor that still carries three quarters of the original.
  Contrast v0.3.0 at r_tot = 0.5, where the lineage was still
  0.868 viable at gen 30. The boundary is where fecundity of
  the lineage ends while fecundity of the code's shadow
  continues.

## Honest limits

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
viable fraction there is seed-sensitive (0.270 at seed 11, 0.238
at seed 12, 0.250 in the seed-99 pilot) — no claim asserts its
absolute value. The S1b interpolation is partly structural (see
Reading). The M1b pooled random viable (0.184) is driven by one
master in five; with a different five masters it would differ.

## Next (by value)

1. **Hex boundary mechanism:** sweep per-edge κ/a at fixed
   degree on degree-3 (honeycomb vertex graph) and degree-4
   (square) lattices — does r_50 follow the wall-cancellation
   rule (per-edge × disagreeing-neighbour fraction)? That
   decides whether 0.342 is a hex accident or a lattice law.
   (Carried from v0.3.0; still the sharpest unbuilt question.)
2. **Which random masters survive the boundary:** the M1b
   bimodality (one master in five stays 0.82 viable) is a new
   phenomenon — what distinguishes a surviving random master?
   Wall fraction does not explain it (0.514 vs 0.528–0.542).
   Candidate: number of straight wall segments, or distance to
   the nearest blocky attractor.
3. **Calibration with teeth at the boundary:** one-sided loop
   (correct only downward) or DELTA_MAX 0.20 — test whether a
   stronger or one-sided lever steers a lineage that is
   actually dying, unlike v0.3.0's healthy lineage.
4. **Hex long horizon under heat:** η_c on the hex lattice —
   does the geometry that protects the code from coupling also
   protect it from heat?
