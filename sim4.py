# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Round 4: pin the constant. Is viable fraction a function of the
ratio r = kappa/a ALONE, and where exactly does it cross 0.5?

Round 2 gave a coarse boundary: kappa_c/a ~= 0.6, with the 0.5-crossing
somewhere in 0.6-0.7 for every a. This run grids r finely at four
pinning strengths and interpolates r_50 (the ratio where viable
fraction = 0.5) per a.

Frozen assertions (set BEFORE measuring):
- D1: viable fraction COLLAPSES onto r: at fixed r, viable is the
  same across a (within sampling noise), for every r.
- D2: r_50 is the same across a, in [0.6, 0.7].
"""

import numpy as np

rng = np.random.default_rng(4)
N = 48
VIABLE = 0.90
TRIALS = 500
SIGMA = 0.5
STEPS = 200
DT = 0.05


def relax_batch(theta, kappa, a, steps=STEPS, dt=DT):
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


def sweep(sigma, kappa, a, trials=TRIALS):
    bits = rng.integers(0, 2, (trials, N))
    parent = bits * np.pi
    raw = (parent + rng.normal(0, sigma, parent.shape)) % (2 * np.pi)
    child = relax_batch(raw, kappa, a)
    dec = decode_batch(child)
    fid = np.mean(dec == bits, axis=1)
    return float(np.mean(fid)), float(np.mean(fid >= VIABLE))


R = [0.4, 0.5, 0.55, 0.6, 0.65, 0.7, 0.8]
A = [0.5, 1.0, 2.0, 3.0]
table = {}
print("=== Viable fraction vs r = kappa/a (sigma=0.5, 500 trials) ===")
print("r     | " + "  ".join(f"a={a:<4}" for a in A))
for r in R:
    row = []
    for a in A:
        fid, viab = sweep(SIGMA, r * a, a)
        table[(r, a)] = (fid, viab)
        row.append(f"{viab:.3f}")
    print(f"{r:<5} | " + "  ".join(row))
print("=== Fidelity vs r (same grid) ===")
print("r     | " + "  ".join(f"a={a:<4}" for a in A))
for r in R:
    row = [f"{table[(r, a)][0]:.3f}" for a in A]
    print(f"{r:<5} | " + "  ".join(row))


def r50(a):
    xs = [r for r in R]
    ys = [table[(r, a)][1] for r in R]
    for i in range(len(xs) - 1):
        if ys[i] >= 0.5 >= ys[i + 1]:
            t = (ys[i] - 0.5) / (ys[i] - ys[i + 1])
            return xs[i] + t * (xs[i + 1] - xs[i])
    return float("nan")


print("=== r_50 (viable = 0.5 crossing), interpolated ===")
for a in A:
    print(f"a={a}: r_50 = {r50(a):.3f}")

# Collapse check: spread of viable across a at fixed r
print("=== Collapse: max-min viable across a at fixed r ===")
for r in R:
    vals = [table[(r, a)][1] for a in A]
    print(f"r={r:<4} spread = {max(vals) - min(vals):.3f}  (values: "
          + ", ".join(f"{v:.3f}" for v in vals) + ")")
