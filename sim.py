# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""DNA-infinity / fecundity / self-membrane toy.

A membrane is a ring of N phase oscillators. A CODE is a binary pattern
written as phases 0 / pi. Reproduction = a child ring copied from the
parent with noise, then relaxed under the membrane's own dynamics
(double-well pinning toward 0/pi + nearest-neighbour coupling).

Measured quantities:
- affinity A  = mean cos(child_phase - parent_phase)  (1 = perfect copy)
- fidelity F  = fraction of decoded bits matching the parent code
- fecundity  = fraction of children with F >= 0.90 (viable offspring)
- pre-fecundity = the regime where copies exist (A > 0) but no child
  is viable (fecundity = 0). The boundary sigma_c is measured.

Frozen thresholds (set BEFORE measuring):
- viability: F >= 0.90
- N = 48 sites -> code space 2**48 ~ 2.8e14 (the "infinity": potential
  codes, not realised ones)

Directional assertions (frozen before measuring):
- A1: fecundity decreases as copy noise sigma increases.
- A2: stronger coupling kappa REDUCES child fidelity (coupling blurs
  bits toward neighbours) -> fecundity decreases with kappa.
- A3: there is a pre-fecundity threshold: at high sigma, viable
  fraction = 0 even though affinity > 0.
- A4: relaxation increases affinity vs the raw noisy copy (the
  membrane corrects errors), at least for small sigma.

Honest limit: classical phase toy. Not DNA chemistry, not a cell,
no metabolism, no energy budget. It tests the LOGIC (coding ->
affinity -> threshold -> reproduction), not life.
"""

import numpy as np

rng = np.random.default_rng(0)
N = 48
VIABLE = 0.90
TRIALS = 200
STEPS = 200
DT = 0.05


def relax(theta, kappa, a, steps=STEPS, dt=DT):
    th = theta.copy()
    for _ in range(steps):
        d = kappa * (np.sin(np.roll(th, -1) - th) + np.sin(np.roll(th, 1) - th)) \
            - a * np.sin(2 * th)
        th = th + dt * d
    return th % (2 * np.pi)


def decode(th):
    d0 = np.minimum(th, 2 * np.pi - th)
    d1 = np.abs(th - np.pi)
    return (d1 < d0).astype(int)


def one_child(bits, sigma, kappa, a):
    parent = bits * np.pi
    raw = (parent + rng.normal(0, sigma, N)) % (2 * np.pi)
    aff_raw = float(np.mean(np.cos(raw - parent)))
    child = relax(raw, kappa, a)
    aff = float(np.mean(np.cos(child - parent)))
    fid = float(np.mean(decode(child) == bits))
    return aff_raw, aff, fid


def sweep(sigma, kappa, a, trials=TRIALS):
    fr, fa, ff = [], [], []
    for _ in range(trials):
        bits = rng.integers(0, 2, N)
        ar, af, fi = one_child(bits, sigma, kappa, a)
        fr.append(ar)
        fa.append(af)
        ff.append(fi)
    ff = np.array(ff)
    return {
        "sigma": sigma, "kappa": kappa, "a": a,
        "aff_raw": float(np.mean(fr)),
        "aff": float(np.mean(fa)),
        "fidelity": float(np.mean(ff)),
        "exact": float(np.mean(ff == 1.0)),
        "viable": float(np.mean(ff >= VIABLE)),
    }


def show(r):
    print(f"sigma={r['sigma']:<4} kappa={r['kappa']:<4} a={r['a']} | "
          f"aff_raw={r['aff_raw']:.3f} aff={r['aff']:.3f} "
          f"fidelity={r['fidelity']:.3f} exact={r['exact']:.3f} "
          f"viable={r['viable']:.3f}")


print(f"code space 2^{N} = {2**N:.3e} possible codes")
print("--- A: retention, sigma=0.3, kappa=1, a=1 ---")
show(sweep(0.3, 1.0, 1.0))
print("--- B: fecundity vs copy noise sigma (kappa=1, a=1) ---")
for s in [0.1, 0.3, 0.5, 0.8, 1.0, 1.5]:
    show(sweep(s, 1.0, 1.0))
print("--- C: fecundity vs coupling kappa (sigma=0.5, a=1) ---")
for k in [0.0, 0.5, 1.0, 2.0, 4.0]:
    show(sweep(0.5, k, 1.0))
print("--- D: pinning a=0 (no membrane code wells) vs a=1, sigma=0.5, kappa=1 ---")
show(sweep(0.5, 1.0, 0.0))
show(sweep(0.5, 1.0, 1.0))
