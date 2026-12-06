# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Round 3: attractor codes — how many, what they look like, how far
a random code travels to reach one.

Method: sample T random 48-bit codes, relax each under the membrane
dynamics (pinning `a`, coupling `kappa`, 200 steps), decode the
outcome. The outcome is the attractor the code landed on.

Frozen assertions (set BEFORE measuring):
- C1: the number of distinct attractors is SMALL (<< T): the dynamics
  collapse the 2^48 space onto few attractors.
- C2: attractor codes are biased and blocky: bit fraction far from
  0.5, few runs (long blocks) — closer to consensus than a random code.
- C3: travel distance is large: mean Hamming(start, outcome) >= 8
  bits (~17%, matching the gen-1 loss measured in round 2).
- C4: stronger pinning (a=2) yields MORE distinct attractors than
  a=1 at the same kappa (wells preserve diversity).
- C5 (contrast, fecund regime kappa=0.5, a=1): attractors are
  ~the starting codes themselves: distinct ~= T, travel ~= 0.
"""

import numpy as np
from sim2 import relax_batch, decode_batch, N

rng = np.random.default_rng(2)
T = 500
SIGMA = 0.0  # start exactly on the code; the dynamics alone move it


def runs(bits_row):
    return 1 + int(np.sum(bits_row[1:] != bits_row[:-1]))


def attractors(kappa, a, trials=T, sigma=SIGMA, steps=200):
    bits = rng.integers(0, 2, (trials, N))
    parent = bits * np.pi
    start = (parent + rng.normal(0, sigma, parent.shape)) % (2 * np.pi) \
        if sigma > 0 else parent.copy()
    out = decode_batch(relax_batch(start, kappa, a, steps=steps))
    # distinct attractors
    keys, counts = np.unique(out, axis=0, return_counts=True)
    order = np.argsort(-counts)
    keys, counts = keys[order], counts[order]
    ham = np.mean(np.sum(out != bits, axis=1))
    frac1 = np.mean(keys, axis=1)
    runs_arr = np.array([runs(r) for r in keys])
    return {
        "kappa": kappa, "a": a, "n_distinct": len(keys),
        "largest_share": float(counts[0] / trials),
        "top3_share": float(np.sum(counts[:3]) / trials),
        "mean_hamming": float(ham),
        "attractor_bitfrac_mean": float(np.mean(frac1)),
        "attractor_bitfrac_min": float(np.min(frac1)),
        "attractor_bitfrac_max": float(np.max(frac1)),
        "attractor_runs_mean": float(np.mean(runs_arr)),
        "attractor_runs_min": int(np.min(runs_arr)),
        "attractor_runs_max": int(np.max(runs_arr)),
        "all_zero_or_one": int(np.sum((np.sum(keys, axis=1) == 0)
                                      | (np.sum(keys, axis=1) == N))),
        "top_keys": keys[:3],
        "top_counts": counts[:3],
    }


def show(r):
    print(f"kappa={r['kappa']} a={r['a']} | distinct={r['n_distinct']}/{T} "
          f"largest={r['largest_share']:.3f} top3={r['top3_share']:.3f} "
          f"hamming={r['mean_hamming']:.2f} bits | "
          f"bitfrac mean={r['attractor_bitfrac_mean']:.3f} "
          f"[{r['attractor_bitfrac_min']:.2f},{r['attractor_bitfrac_max']:.2f}] | "
          f"runs mean={r['attractor_runs_mean']:.1f} "
          f"[{r['attractor_runs_min']},{r['attractor_runs_max']}] | "
          f"all-0/1 attractors={r['all_zero_or_one']}")
    for k, c in zip(r["top_keys"], r["top_counts"]):
        print(f"    x{c}  {''.join(map(str, k))}  "
              f"ones={int(np.sum(k))} runs={runs(k)}")


print("Random-code reference: bit fraction ~0.50, runs ~24.5 (of 48 sites)")
for kappa, a in [(1.0, 1.0), (1.0, 2.0), (2.0, 1.0), (0.5, 1.0)]:
    show(attractors(kappa, a))
