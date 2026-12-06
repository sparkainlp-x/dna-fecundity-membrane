# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Round 2: fecundity phase diagram + lineages + heterogeneous membrane.

Vectorised over trials (theta shape (T, N)). Same model as sim.py:
ring of N=48 oscillators, code = phases 0/pi, child = parent + noise
sigma, relaxed under pinning `a` and coupling `kappa`.

Round 1 findings (sim.py): coupling is the fecundity switch (viable
1.000 at kappa=0.5, 0.050 at kappa=1.0, 0.000 at kappa>=2, a=1);
copy noise barely matters; relaxation corrupts, it does not repair;
pre-fecundity is real (affinity > 0, zero viable).

Round 2 frozen assertions (set BEFORE measuring):
- B1: kappa_c (the collapse boundary) INCREASES with pinning a:
  stronger wells tolerate more coupling.
- B2: lineages decay across generations: grandchild fidelity vs the
  ORIGINAL code is lower than child fidelity; at kappa=0.5, a=1,
  lineage viability stays > 0.9 over 3 generations, but at kappa=1
  it collapses to ~0 by generation 2.
- B3: partial pinning reduces fecundity monotonically with the pinned
  fraction p.
- B4: longer relaxation HELPS at kappa=0 (more time to settle into
  wells) but HURTS at kappa>=1 (more time for consensus to erase
  the code).
"""

import numpy as np

rng = np.random.default_rng(1)
N = 48
VIABLE = 0.90


def relax_batch(theta, kappa, a, pin_mask=None, steps=200, dt=0.05):
    th = theta.copy()
    for _ in range(steps):
        coup = kappa * (np.sin(np.roll(th, -1, axis=1) - th)
                        + np.sin(np.roll(th, 1, axis=1) - th))
        pin = -a * np.sin(2 * th)
        if pin_mask is not None:
            pin = pin * pin_mask
        th = th + dt * (coup + pin)
    return th % (2 * np.pi)


def decode_batch(th):
    d0 = np.minimum(th, 2 * np.pi - th)
    d1 = np.abs(th - np.pi)
    return (d1 < d0).astype(int)


def one_gen(bits, sigma, kappa, a, pin_mask=None, steps=200):
    """bits: (T, N). Returns decoded bits, fidelity vs parent, affinity."""
    parent = bits * np.pi
    raw = (parent + rng.normal(0, sigma, parent.shape)) % (2 * np.pi)
    child = relax_batch(raw, kappa, a, pin_mask, steps=steps)
    dec = decode_batch(child)
    fid = np.mean(dec == bits, axis=1)
    aff = np.mean(np.cos(child - parent), axis=1)
    return dec, fid, aff


def sweep(sigma, kappa, a, trials=500, pin_mask=None, steps=200):
    bits = rng.integers(0, 2, (trials, N))
    _, fid, aff = one_gen(bits, sigma, kappa, a, pin_mask, steps)
    return float(np.mean(fid)), float(np.mean(fid >= VIABLE)), float(np.mean(aff))


print("=== Phase diagram: viable fraction, sigma=0.5, 500 trials ===")
print("kappa \\ a |  0.5    1.0    2.0    3.0")
for k in [0.0, 0.25, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.5, 2.0]:
    row = []
    for a in [0.5, 1.0, 2.0, 3.0]:
        fid, viab, aff = sweep(0.5, k, a)
        row.append(f"{viab:.3f}")
    print(f"kappa={k:<4} | " + "  ".join(row))

print("=== Fidelity (same grid) ===")
print("kappa \\ a |  0.5    1.0    2.0    3.0")
for k in [0.0, 0.25, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.5, 2.0]:
    row = []
    for a in [0.5, 1.0, 2.0, 3.0]:
        fid, viab, aff = sweep(0.5, k, a)
        row.append(f"{fid:.3f}")
    print(f"kappa={k:<4} | " + "  ".join(row))

print("=== Lineages: 3 generations, sigma=0.5, 500 lineages ===")
for k, a in [(0.0, 1.0), (0.5, 1.0), (1.0, 1.0), (0.5, 2.0), (1.0, 2.0)]:
    bits0 = rng.integers(0, 2, (500, N))
    bits = bits0
    out = []
    for g in range(1, 4):
        bits, fid_par, _ = one_gen(bits, 0.5, k, a)
        fid_orig = np.mean(bits == bits0, axis=1)
        out.append(f"gen{g}: F_vs_parent={np.mean(fid_par):.3f} "
                   f"F_vs_orig={np.mean(fid_orig):.3f} "
                   f"viable_vs_orig={np.mean(fid_orig >= VIABLE):.3f}")
    print(f"kappa={k} a={a} | " + " | ".join(out))

print("=== Heterogeneous membrane: pinned fraction p (kappa=0.5, a=1, sigma=0.5) ===")
for p in [1.0, 0.75, 0.5, 0.25]:
    mask = np.zeros(N)
    mask[: int(p * N)] = 1.0
    rng.shuffle(mask)
    fid, viab, aff = sweep(0.5, 0.5, 1.0, pin_mask=mask)
    print(f"p={p:<4} | fidelity={fid:.3f} viable={viab:.3f} aff={aff:.3f}")

print("=== Relaxation length (sigma=0.5, a=1) ===")
for k in [0.0, 1.0]:
    for steps in [50, 200, 1000]:
        fid, viab, aff = sweep(0.5, k, 1.0, steps=steps)
        print(f"kappa={k} steps={steps:<4} | fidelity={fid:.3f} viable={viab:.3f} aff={aff:.3f}")

print("=== Sanity: round-1 points reproduced (a=1, sigma=0.5) ===")
for k in [0.5, 1.0]:
    fid, viab, aff = sweep(0.5, k, 1.0)
    print(f"kappa={k} | fidelity={fid:.3f} viable={viab:.3f} (round 1: 0.988/1.000 and 0.823/0.050)")
