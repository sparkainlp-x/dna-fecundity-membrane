# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Round 3 corrected: attractor codes, measured from a real copy.

Design correction (see results.md): the first round-3 attempt started
codes with sigma=0, i.e. EXACTLY on 0/pi. An exact code is a fixed
point of the dynamics (pinning and coupling forces are both zero
there), so nothing moved and nothing was measured about attractors.
The corrected run starts each code with copy noise sigma=0.5, exactly
like a child in rounds 1-2, and measures where the dynamics take it.

Revised frozen assertions (set BEFORE measuring):
- C1': distinct attractors stay MANY (~500): the dynamics do NOT
  collapse onto few codes; each code maps to a nearby smoothed code.
  (Revision of the original C1, which assumed collapse.)
- C2': outcome codes are BLOCKIER than starts: mean runs < 20 at
  kappa=1 (starts ~24.5). Mechanism: coupling smooths domain walls.
- C3': travel distance mean Hamming ~= 8 bits at kappa=1 (matching
  the round-2 gen-1 loss), larger at kappa=2.
- C4': stronger pinning (a=2) -> smaller travel than a=1 at the same
  kappa, and outcome runs closer to the start runs.
"""

import numpy as np

rng = np.random.default_rng(3)
N = 48
T = 500
SIGMA = 0.5
STEPS = 200


def relax_batch(theta, kappa, a, steps=STEPS, dt=0.05):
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


def runs_of(rows):
    return np.array([1 + int(np.sum(r[1:] != r[:-1])) for r in rows])


def attractors(kappa, a):
    bits = rng.integers(0, 2, (T, N))
    parent = bits * np.pi
    start = (parent + rng.normal(0, SIGMA, parent.shape)) % (2 * np.pi)
    out = decode_batch(relax_batch(start, kappa, a))
    keys, counts = np.unique(out, axis=0, return_counts=True)
    order = np.argsort(-counts)
    keys, counts = keys[order], counts[order]
    ham = np.sum(out != bits, axis=1)
    r_out = runs_of(out)
    r_in = runs_of(bits)
    return {
        "kappa": kappa, "a": a, "n_distinct": len(keys),
        "largest_share": float(counts[0] / T),
        "top3_share": float(np.sum(counts[:3]) / T),
        "hamming_mean": float(np.mean(ham)),
        "hamming_median": float(np.median(ham)),
        "bitfrac": float(np.mean(keys)),
        "runs_out": float(np.mean(r_out)),
        "runs_in": float(np.mean(r_in)),
        "runs_out_min": int(np.min(r_out)),
        "runs_out_max": int(np.max(r_out)),
        "top": list(zip(counts[:3], keys[:3])),
    }


def show(r):
    print(f"kappa={r['kappa']} a={r['a']} | distinct={r['n_distinct']}/{T} "
          f"largest={r['largest_share']:.3f} top3={r['top3_share']:.3f} | "
          f"hamming mean={r['hamming_mean']:.2f} median={r['hamming_median']:.0f} bits | "
          f"bitfrac={r['bitfrac']:.3f} | runs out={r['runs_out']:.1f} "
          f"[{r['runs_out_min']},{r['runs_out_max']}] vs in={r['runs_in']:.1f}")
    for c, k in r["top"]:
        print(f"    x{c}  {''.join(map(str, k))}  "
              f"ones={int(np.sum(k))} runs={1 + int(np.sum(k[1:] != k[:-1]))}")


print("Start codes: bit fraction ~0.50, runs ~24.5")
for kappa, a in [(1.0, 1.0), (2.0, 1.0), (1.0, 2.0), (0.5, 1.0)]:
    show(attractors(kappa, a))
