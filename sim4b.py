# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Round 4b: test the mechanism behind the failed collapse.

Round 4 found: fidelity collapses onto r = kappa/a (spread <= 0.065),
but viable fraction does NOT (spread up to 0.57 in the transition
zone), and r_50 drifts 0.738 -> 0.633 as a grows.

Hypothesis: the dynamics in rescaled time tau = a*t depend only on
r and the initial displacement sigma. Round 4 held STEPS fixed (200),
so rescaled time tau = a*steps*dt differed across a (5 at a=0.5, 30
at a=3): stronger pinning ran longer in rescaled time, giving
coupling more time to erase the code. This run holds rescaled time
fixed (tau = 10: steps = 200/a) and re-grids r.

Frozen assertion (set BEFORE measuring):
- D3: with rescaled time fixed, viable fraction COLLAPSES onto r
  (spread < 0.10 at every r) and r_50 is the same across a (within
  0.05).
"""

import numpy as np

rng = np.random.default_rng(5)
N = 48
VIABLE = 0.90
TRIALS = 500
SIGMA = 0.5
DT = 0.05
TAU = 10.0  # rescaled time: a * steps * dt = 10 for every a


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


def sweep(sigma, kappa, a, trials=TRIALS):
    steps = int(round(TAU / (a * DT)))
    bits = rng.integers(0, 2, (trials, N))
    parent = bits * np.pi
    raw = (parent + rng.normal(0, sigma, parent.shape)) % (2 * np.pi)
    child = relax_batch(raw, kappa, a, steps)
    dec = decode_batch(child)
    fid = np.mean(dec == bits, axis=1)
    return float(np.mean(fid)), float(np.mean(fid >= VIABLE)), steps


R = [0.4, 0.5, 0.55, 0.6, 0.65, 0.7, 0.8]
A = [0.5, 1.0, 2.0, 3.0]
table = {}
print("=== Viable fraction vs r, rescaled time tau=10 fixed ===")
print("r     | " + "  ".join(f"a={a:<4}" for a in A))
for r in R:
    row = []
    for a in A:
        fid, viab, steps = sweep(SIGMA, r * a, a)
        table[(r, a)] = (fid, viab)
        row.append(f"{viab:.3f}")
    print(f"{r:<5} | " + "  ".join(row))
print("=== Fidelity vs r (same grid) ===")
print("r     | " + "  ".join(f"a={a:<4}" for a in A))
for r in R:
    row = [f"{table[(r, a)][0]:.3f}" for a in A]
    print(f"{r:<5} | " + "  ".join(row))


def r50(a):
    xs = R
    ys = [table[(r, a)][1] for r in R]
    for i in range(len(xs) - 1):
        if ys[i] >= 0.5 >= ys[i + 1]:
            t = (ys[i] - 0.5) / (ys[i] - ys[i + 1])
            return xs[i] + t * (xs[i + 1] - xs[i])
    return float("nan")


print("=== r_50, interpolated ===")
for a in A:
    print(f"a={a}: r_50 = {r50(a):.3f} (steps={int(round(TAU / (a * DT)))})")
print("=== Collapse: max-min viable across a at fixed r ===")
for r in R:
    vals = [table[(r, a)][1] for a in A]
    print(f"r={r:<4} spread = {max(vals) - min(vals):.3f}  (values: "
          + ", ".join(f"{v:.3f}" for v in vals) + ")")
