# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Round 5: do all logic — the four highest-value open questions.

E1  Long lineages (10 generations): does the original code decay to
    an error catastrophe, or does the lineage stabilise? Round 2 did
    3 gens (F_vs_orig 0.988 -> 0.977 -> 0.967 at kappa=0.5, a=1).
E2  N dependence: is r_50 = 0.67 universal in N = 24 / 96, or does
    code length move it?
E3  Basin structure: flip k bits of a code; do both codes relax onto
    the SAME attractor? Same copy noise for both, so any difference
    comes from the flipped bits, not the noise.
E4  Sigma dependence: does r_50 move with copy noise sigma?

Frozen assertions (set BEFORE measuring):
- E1: F_vs_orig decays ~linearly (~-0.011/gen at kappa=0.5, a=1)
  and crosses 0.90 around gen 8-10 (error catastrophe); F_vs_parent
  stays ~0.99 throughout (each generation copies its parent well,
  the original is what drifts).
- E2: r_50 is N-independent within +-0.03 (dynamics are local; N
  only sets code space).
- E3: outcome agreement falls with k; 1-bit flips usually land on
  the same attractor (agreement > 0.5), 8+ bit flips rarely do
  (agreement < 0.1).
- E4: r_50 DECREASES as sigma increases (more noise -> less coupling
  tolerated).
"""

import numpy as np

rng = np.random.default_rng(6)
VIABLE = 0.90
TRIALS = 500
SIGMA = 0.5
DT = 0.05


def relax_batch(theta, kappa, a, steps, dt=DT):
    th = theta.copy()
    for _ in range(steps):
        coup = kappa * (np.sin(np.roll(th, -1, axis=1) - th)
                        + np.sin(np.roll(th, 1, axis=1) - th))
        th = th + dt * (coup - a * np.sin(2 * th))
    return th % (2 * np.pi)


def decode_batch(th):
    d0 = np.minimum(th, 2 * np.pi - th)
    d1 = np.abs(th - np.pi)
    return (d1 < d0).astype(int)


def one_gen(bits, sigma, kappa, a, steps):
    parent = bits * np.pi
    raw = (parent + rng.normal(0, sigma, parent.shape)) % (2 * np.pi)
    dec = decode_batch(relax_batch(raw, kappa, a, steps))
    return dec


def sweep(N, sigma, kappa, a, trials=TRIALS, tau=10.0):
    steps = int(round(tau / (a * DT)))
    bits = rng.integers(0, 2, (trials, N))
    dec = one_gen(bits, sigma, kappa, a, steps)
    fid = np.mean(dec == bits, axis=1)
    return float(np.mean(fid)), float(np.mean(fid >= VIABLE))


def r50_from(rs, vals):
    for i in range(len(rs) - 1):
        if vals[i] >= 0.5 >= vals[i + 1]:
            t = (vals[i] - 0.5) / (vals[i] - vals[i + 1])
            return rs[i] + t * (rs[i + 1] - rs[i])
    return float("nan")


# ---- E1: long lineages, 10 generations ----
print("=== E1: 10-generation lineages (sigma=0.5, 500 lineages) ===")
for kappa, a in [(0.5, 1.0), (1.0, 2.0)]:
    steps = int(round(10.0 / (a * DT)))
    bits0 = rng.integers(0, 2, (TRIALS, 48))
    bits = bits0
    print(f"kappa={kappa} a={a}:")
    for g in range(1, 11):
        new = one_gen(bits, SIGMA, kappa, a, steps)
        f_par = float(np.mean(np.mean(new == bits, axis=1)))
        f_orig = np.mean(new == bits0, axis=1)
        print(f"  gen{g}: F_vs_parent={f_par:.3f} "
              f"F_vs_orig={float(np.mean(f_orig)):.3f} "
              f"viable_vs_orig={float(np.mean(f_orig >= VIABLE)):.3f}")
        bits = new

# ---- E2: N dependence of r_50 ----
print("=== E2: r_50 vs N (a=1, tau=10, sigma=0.5) ===")
R = [0.55, 0.6, 0.65, 0.7, 0.75]
for N in [24, 48, 96]:
    vals = [sweep(N, SIGMA, r * 1.0, 1.0)[1] for r in R]
    print(f"N={N}: viable = " + ", ".join(f"{v:.3f}" for v in vals)
          + f" | r_50 = {r50_from(R, vals):.3f}")

# ---- E3: basin structure ----
print("=== E3: basin structure (kappa=1, a=1, tau=10, sigma=0.5) ===")
N = 48
steps = 200
for k in [1, 2, 4, 8, 16]:
    bits = rng.integers(0, 2, (TRIALS, N))
    pert = bits.copy()
    flips = rng.integers(0, N, (TRIALS, k))
    for t in range(TRIALS):
        pert[t, flips[t]] ^= 1
    noise = rng.normal(0, SIGMA, (TRIALS, N))
    out1 = decode_batch(relax_batch((bits * np.pi + noise) % (2 * np.pi),
                                    1.0, 1.0, steps))
    out2 = decode_batch(relax_batch((pert * np.pi + noise) % (2 * np.pi),
                                    1.0, 1.0, steps))
    agree = float(np.mean(np.all(out1 == out2, axis=1)))
    ham = float(np.mean(np.sum(out1 != out2, axis=1)))
    print(f"flipped k={k:<2} | same attractor: {agree:.3f} | "
          f"Hamming(outcomes) = {ham:.2f} bits")

# ---- E4: sigma dependence of r_50 ----
print("=== E4: r_50 vs sigma (a=1, tau=10, N=48) ===")
for sigma in [0.25, 0.5, 1.0]:
    vals = [sweep(48, sigma, r * 1.0, 1.0)[1] for r in R]
    print(f"sigma={sigma}: viable = " + ", ".join(f"{v:.3f}" for v in vals)
          + f" | r_50 = {r50_from(R, vals):.3f}")
