# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Round 9 / v0.4.0: species, attraction, and superposition NEAR the
hex boundary.

Jean's standing directive: "Do all logic for maximum scientific
outcomes." v0.3.0 (1/8 PASS) left three questions UNANSWERED: at
r_tot = 0.5 nothing threatens the code, so species, cross-species
attraction, and wiring mixture could not be discriminated. v0.4.0
reruns all three NEAR the hex boundary (per-edge kappa/a = 0.34,
r_tot = 2.04, frozen from the v0.3.0 measured r_50 = 0.342), plus a
30-generation control-only lineage at the boundary. Calibration is
NOT re-tested: v0.3.0 showed the calibrator adds nothing.

Reuses sim8.py's model and machinery (48-cell honeycomb torus,
degree 6, same dynamics) — extended, not rewritten. sim8's
functions all take an explicit rng, so sim9's stream is fully
determined by seed 11 (FRESH).

Frozen claims (set BEFORE measuring; see prereg_v0.4.0.md):
- M1b: blocky master copies better than random masters on hex at
  kappa/a = 0.34, random arm pooled over 5 masters x 100 trials:
  F_blocky - F_random >= 0.05 AND viable_blocky - viable_random
  >= 0.10.
- M2b: on RANDOM own masters at kappa/a = 0.34, pooled over 5
  masters x 100 trials per cell, cross-pull a_x = 0.5a: excess
  F_to_other >= 0.05 at d=6 AND >= 0.05 at d=24. (The ordering
  of the two excesses is NOT scored: seed-99 pilots 3 and 4
  disagree on it, so it is reported as observed.)
- S1b: at matched r_tot = 2.04, viability(p) monotone
  non-decreasing in p with adjacent inversions <= 0.05, AND
  endpoints differ: viable(p=1) - viable(p=0) >= 0.15, AND
  |viable(0.5) - (viable(0) + viable(1))/2| <= 0.10.
- H2b: hex wall-edge fraction falls at kappa/a = 0.34 after one
  generation: w_out <= 0.40 AND w_out < w_in - 0.05.
- L1: 30-generation control lineage on hex at kappa/a = 0.34:
  viable_vs_orig at gen 30 <= 0.05 AND F_vs_orig at gen 30 >= 0.70
  (the lineage thins to near-extinction, but the mean code does
  not vanish — it plateaus well above random 0.50).

Frozen design: N=48 (hex 6x8 torus; ring 48), sigma=0.5, tau=10,
dt=0.05, a=1 baseline, viable F >= 0.90, 500 trials/lineages per
point, seed 11 (FRESH). Boundary operating point kappa/a = 0.34,
r_tot = 2.04. Known seed-sensitivity at the boundary (viable at
0.34 was ~0.5 by seed-10 interpolation, 0.250 in the seed-99
pilot); no claim asserts the absolute viable fraction there.

Classical toy only. No claims about real DNA, living systems,
consciousness, or biology.
"""

import json

import numpy as np

import sim8

rng = np.random.default_rng(11)
VIABLE = sim8.VIABLE
TRIALS = sim8.TRIALS
SIGMA = sim8.SIGMA
N = sim8.N

K_B = 0.34            # boundary per-edge kappa/a (v0.3.0 r_50 = 0.342)
R_TOT_B = 6 * K_B     # 2.04, matched total strength for the mixture
STEPS = sim8.steps_for(1.0)


def lineage_control(bits0, gens, adj, kappa, a, steps, rng):
    """Control-only lineage (no calibration levers): same loop as
    sim8.lineage with lever='none', but with an explicit rng so the
    stream is reproducible and independent of sim8's module rng."""
    bits = bits0
    recs = []
    for g in range(1, gens + 1):
        new, aff, th = sim8.one_gen(bits, SIGMA, adj, kappa, a, steps, rng)
        f_orig = np.mean(new == bits0, axis=1)
        recs.append({
            "gen": g,
            "F_vs_parent": float(np.mean(np.mean(new == bits, axis=1))),
            "F_vs_orig": float(np.mean(f_orig)),
            "viable_vs_orig": float(np.mean(f_orig >= VIABLE)),
            "affinity": aff,
        })
        bits = new
    return recs


def late_slope(recs, lo=21, hi=30, key="F_vs_orig"):
    """Least-squares slope of `key` over gens lo..hi."""
    xs = np.array([r["gen"] for r in recs if lo <= r["gen"] <= hi], float)
    ys = np.array([r[key] for r in recs if lo <= r["gen"] <= hi], float)
    return float(np.polyfit(xs, ys, 1)[0])


OUT = {}


def main():
    # ---- M1b: blocky vs random masters on hex at the boundary ----
    # Random arm pools 5 masters x 100 trials: a single drawn master
    # is a lottery at the boundary (pilot: per-master fidelity
    # 0.79-0.91 at nearly identical wall fractions).
    print("=== M1b: master species on hex (kappa/a=0.34, a=1, tau=10) ===")
    m1b = {}
    stripe = sim8.stripe_master()
    bits0 = np.tile(stripe, (TRIALS, 1))
    dec, _, _ = sim8.one_gen(bits0, SIGMA, sim8.HEX_ADJ, K_B, 1.0,
                             STEPS, rng)
    fid = np.mean(dec == bits0, axis=1)
    m1b["blocky"] = {"w_master": float(sim8.wall_fraction(bits0, sim8.HEX_EDGES)),
                     "fidelity": float(np.mean(fid)),
                     "viable": float(np.mean(fid >= VIABLE))}
    print(f"  blocky  w_master={m1b['blocky']['w_master']:.3f} "
          f"fidelity={m1b['blocky']['fidelity']:.3f} "
          f"viable={m1b['blocky']['viable']:.3f}")
    fids, vias, ws = [], [], []
    for _ in range(5):
        master = rng.integers(0, 2, N)
        b0 = np.tile(master, (TRIALS // 5, 1))
        ws.append(sim8.wall_fraction(b0, sim8.HEX_EDGES))
        d, _, _ = sim8.one_gen(b0, SIGMA, sim8.HEX_ADJ, K_B, 1.0,
                               STEPS, rng)
        f = np.mean(d == b0, axis=1)
        fids.append(float(np.mean(f)))
        vias.append(float(np.mean(f >= VIABLE)))
    m1b["random"] = {"w_master": float(np.mean(ws)),
                     "w_master_per": [float(w) for w in ws],
                     "fidelity": float(np.mean(fids)),
                     "fidelity_per": fids,
                     "viable": float(np.mean(vias)),
                     "viable_per": vias}
    print(f"  random  w_master={m1b['random']['w_master']:.3f} "
          f"fidelity={m1b['random']['fidelity']:.3f} "
          f"viable={m1b['random']['viable']:.3f} "
          f"(per-master fidelity {[round(f, 3) for f in fids]})")
    d_f = m1b["blocky"]["fidelity"] - m1b["random"]["fidelity"]
    d_v = m1b["blocky"]["viable"] - m1b["random"]["viable"]
    print(f"  F_blocky - F_random = {d_f:.3f} (bar >= 0.05); "
          f"viable diff = {d_v:.3f} (bar >= 0.10)")
    OUT["M1b"] = dict(m1b, d_fidelity=d_f, d_viable=d_v)

    # ---- M2b: cross-species attraction at the boundary ----
    print("=== M2b: cross-species attraction (a=1, kappa/a=0.34, tau=10) ===")
    m2b = {}
    # Scored arm: RANDOM own masters, pooled over 5 masters x 100
    # trials per (d, a_x) cell. The stripe own master is a perfect
    # attractor at the boundary (pilot: F = 1.000), so a cross-pull
    # cannot measurably move it; it is reported as a control,
    # replicating the v0.3.0 design.
    for d in [6, 24]:
        for ax in [0.0, 0.5, 1.0]:
            fxs, fys = [], []
            for _ in range(5):
                own = rng.integers(0, 2, N)
                other = sim8.master_at_distance(own, d, rng)
                target = other * np.pi
                bits0 = np.tile(own, (TRIALS // 5, 1))
                parent = bits0 * np.pi
                raw = (parent + rng.normal(0, SIGMA, parent.shape)) % (2 * np.pi)
                th = sim8.relax_batch(raw, sim8.HEX_ADJ, K_B, 1.0, STEPS,
                                      target=target, ax=ax, rng=rng)
                dec = sim8.decode_batch(th)
                fxs.append(float(np.mean(np.mean(dec == bits0, axis=1))))
                fys.append(float(np.mean(np.mean(
                    dec == np.tile(other, (TRIALS // 5, 1)), axis=1))))
            m2b[f"random_d{d}_ax{ax}"] = {
                "F_to_own": float(np.mean(fxs)),
                "F_to_own_per": fxs,
                "F_to_other": float(np.mean(fys)),
                "F_to_other_per": fys}
            print(f"  random  d={d:<3} a_x={ax}: F_to_own={np.mean(fxs):.3f} "
                  f"F_to_other={np.mean(fys):.3f}")
    # Control arm: stripe own master, 500 trials, one master.
    stripe = sim8.stripe_master()
    for d in [6, 24]:
        other = sim8.master_at_distance(stripe, d, rng)
        target = other * np.pi
        for ax in [0.0, 0.5]:
            bits0 = np.tile(stripe, (TRIALS, 1))
            parent = bits0 * np.pi
            raw = (parent + rng.normal(0, SIGMA, parent.shape)) % (2 * np.pi)
            th = sim8.relax_batch(raw, sim8.HEX_ADJ, K_B, 1.0, STEPS,
                                  target=target, ax=ax, rng=rng)
            dec = sim8.decode_batch(th)
            f_x = float(np.mean(np.mean(dec == bits0, axis=1)))
            f_y = float(np.mean(np.mean(
                dec == np.tile(other, (TRIALS, 1)), axis=1)))
            m2b[f"stripe_d{d}_ax{ax}"] = {"F_to_own": f_x, "F_to_other": f_y}
            print(f"  stripe  d={d:<3} a_x={ax}: F_to_own={f_x:.3f} "
                  f"F_to_other={f_y:.3f}")
    exc6 = (m2b["random_d6_ax0.5"]["F_to_other"]
            - m2b["random_d6_ax0.0"]["F_to_other"])
    exc24 = (m2b["random_d24_ax0.5"]["F_to_other"]
             - m2b["random_d24_ax0.0"]["F_to_other"])
    print(f"  excess attraction (random own, a_x=0.5, pooled 5 masters): "
          f"d=6 -> {exc6:+.3f}, d=24 -> {exc24:+.3f} (bars >= 0.05 each; "
          f"ordering reported, not scored)")
    OUT["M2b"] = dict(m2b, excess_d6=exc6, excess_d24=exc24)

    # ---- S1b: wiring mixture at matched r_tot = 2.04 ----
    print("=== S1b: wiring mixture (matched r_tot=2.04, a=1, tau=10) ===")
    s1b = {}
    k_ring, k_hex = R_TOT_B / 2.0, R_TOT_B / 6.0
    for p in [0.0, 0.25, 0.5, 0.75, 1.0]:
        bits = rng.integers(0, 2, (TRIALS, N))
        use_hex = rng.random(TRIALS) < p
        dec = np.empty_like(bits)
        if np.any(~use_hex):
            d, _, _ = sim8.one_gen(bits[~use_hex], SIGMA, sim8.RING_ADJ,
                                   k_ring, 1.0, STEPS, rng)
            dec[~use_hex] = d
        if np.any(use_hex):
            d, _, _ = sim8.one_gen(bits[use_hex], SIGMA, sim8.HEX_ADJ,
                                   k_hex, 1.0, STEPS, rng)
            dec[use_hex] = d
        fid = np.mean(dec == bits, axis=1)
        via = float(np.mean(fid >= VIABLE))
        s1b[p] = {"viable": via, "fidelity": float(np.mean(fid))}
        print(f"  p(hex)={p:<5} viable={via:.3f} "
              f"fidelity={float(np.mean(fid)):.3f}")
    vs = [s1b[p]["viable"] for p in [0.0, 0.25, 0.5, 0.75, 1.0]]
    inv = max(0.0, max(vs[i] - vs[i + 1] for i in range(4)))
    mid = (vs[0] + vs[4]) / 2
    print(f"  endpoints: ring {vs[0]:.3f} -> hex {vs[4]:.3f} "
          f"(diff {vs[4] - vs[0]:+.3f}, bar >= 0.15); max inversion "
          f"{inv:.3f} (bar <= 0.05); |viable(0.5) - midpoint| "
          f"{abs(vs[2] - mid):.3f} (bar <= 0.10)")
    OUT["S1b"] = {str(p): s1b[p] for p in s1b}
    OUT["S1b"].update({"max_inversion": inv, "endpoint_diff": vs[4] - vs[0],
                       "midpoint_err": abs(vs[2] - mid)})

    # ---- H2b: hex wall smoothing after one generation at the boundary ----
    print("=== H2b: hex wall-edge fraction after 1 gen (kappa/a=0.34) ===")
    bits = rng.integers(0, 2, (TRIALS, N))
    w_in = sim8.wall_fraction(bits, sim8.HEX_EDGES)
    dec, _, _ = sim8.one_gen(bits, SIGMA, sim8.HEX_ADJ, K_B, 1.0, STEPS, rng)
    w_out = sim8.wall_fraction(dec, sim8.HEX_EDGES)
    print(f"  wall fraction {w_in:.3f} -> {w_out:.3f} "
          f"(bars: w_out <= 0.40, drop >= 0.05)")
    OUT["H2b"] = {"w_in": w_in, "w_out": w_out}

    # ---- L1: 30-generation control lineage at the boundary ----
    print("=== L1: 30-gen control lineage on hex (kappa/a=0.34) ===")
    bits0 = rng.integers(0, 2, (TRIALS, N))
    recs = lineage_control(bits0, 30, sim8.HEX_ADJ, K_B, 1.0, STEPS, rng)
    for g in [1, 5, 10, 20, 30]:
        r = recs[g - 1]
        print(f"  gen{g:<3} F_vs_orig={r['F_vs_orig']:.3f} "
              f"viable={r['viable_vs_orig']:.3f}")
    slope = late_slope(recs)
    r30 = recs[-1]
    print(f"  gen30: F_vs_orig={r30['F_vs_orig']:.3f} "
          f"viable={r30['viable_vs_orig']:.3f} (bars: viable <= 0.05, "
          f"F >= 0.70); late slope F_vs_orig (21-30) = {slope:+.4f}/gen")
    OUT["L1"] = {"recs": recs, "late_slope_F": slope}

    with open("results_v0.4.0.json", "w") as f:
        json.dump(OUT, f, indent=2)
    print("wrote results_v0.4.0.json")


if __name__ == "__main__":
    main()
