# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Round 8 / v0.3.0: DNA slide in hexagons - superposition, master-pattern
species, calibration, long-horizon fecundity.

Jean's brief (2026-12-10): "DNA slide in hexagons superposition for
living consciousness connected to master patterns species with
calibration algorithms for eternal fecundity attractions. Do all logic
for maximum scientific outcomes."

Parsed into buildable pieces, ranked by expected information value:

1. CALIBRATION -> long-horizon fecundity (headline). Port the
   self-observing-calibrator lever/gain law (delta = clip(gain *
   (D* - D_obs), +-0.05); anchor lever a_eff = a(1+delta), coupling
   lever kappa_eff = kappa(1-delta); wormhole v0.8.0 used gain 4.0)
   to hold fecundity steady over 30 generations (3x round 5's
   horizon). "Eternal" = no measured decay over the tested horizon.
2. HEXAGON lattice r_50 discrimination. The code slides on a 48-cell
   honeycomb torus (6x8 axial, degree 6) instead of the 1D ring
   (degree 2). Two rival scalings: per-edge kappa/a -> r_50 = 0.67
   (as on the ring); total-strength d*kappa/a -> r_50 = 0.67*2/6
   = 0.22. The measurement kills one.
3. MASTER-PATTERN SPECIES + cross-species attraction. Species =
   a master bit-pattern the lineage starts from. Blocky (stripe)
   master vs random master: does the attractor class copy better?
   Cross-species: a second template pull a_x toward another
   species' master (the calibrator's anchor term, ported) - the
   child is attracted toward the other master; attraction measured
   as excess fidelity to the other master over the no-cross
   baseline, vs master distance d.
4. SUPERPOSITION = classical mixture of two wirings (the arc's
   established meaning, NOT quantum superposition). Each child is
   relaxed under ring wiring (prob 1-p) or hex wiring (prob p) at
   matched total strength r_tot = 0.5. Does viability interpolate
   monotonically in p, or does the mixture interfere?

Frozen claims (set BEFORE measuring; see prereg_v0.3.0.md):
- H1: hex r_50 (per-edge kappa/a) within +-0.05 of 0.22 OR of 0.67.
- H2: hex wall-edge fraction strictly falls with r_tot and
  w(r_tot=1.0) <= 0.35 after one generation.
- S1: viability(p) and wall fraction(p) monotone in p (either
  direction) with adjacent inversions <= 0.05.
- M1: blocky master copies better than random master on hex at
  r_tot=0.5: F_blocky - F_random >= 0.05.
- M2: cross-template excess fidelity to the other master >= 0.03
  at d=6, and excess at d=24 >= excess at d=6.
- C1: calibrated (anchor) lineage beats control at gen 30 by >=
  0.10 viable, and late slope |slope_cal(21-30)| < |slope_ctrl(21-30)|
  (flattening = no measured decay late).
- C2: anchor calibration closes the distance to target: over gens
  11-30, mean|D-D*|_cal <= mean|D-D*|_ctrl - 0.01, and mean D_cal >=
  mean D_ctrl + 0.01 (D* = 0.95, D = overlap with the master).
- C3: the coupling lever alone beats control at gen 30 by >= 0.05
  viable. (Anchor is covered by C1; the "both" arm is reported,
  no frozen bar.)

Frozen design: N=48 (hex 6x8 torus; ring 48), sigma=0.5, tau=10,
dt=0.05, a=1 baseline, viable F >= 0.90, 500 trials/lineages per
point, seed 10 (FRESH). Calibration: D*=0.95 (overlap with the
master pattern), gain 4.0,
DELTA_MAX=0.05, fine observer sigma_obs=0.02, one delta per
generation from the batch-mean affinity, applied to the next
generation from base a/kappa (not compounded).

Classical toy only. No claims about real DNA, living systems,
consciousness, or biology. D/affinity is geometric overlap.
"""

import json

import numpy as np

rng = np.random.default_rng(10)
VIABLE = 0.90
TRIALS = 500
SIGMA = 0.5
DT = 0.05
TAU = 10.0
N = 48

# Calibration law (self-observing-calibrator port; wormhole v0.8.0 values).
# D is the overlap with the STORED pattern - here the lineage's master
# (gen-0 code), exactly as the calibrator's D is the overlap with its
# stored thought psi. PILOT finding: targeting affinity-vs-parent
# fails as a design - on hex at r_tot=0.5 it sits at ~0.995, at the
# ceiling, so the deltas were noise-dominated (observer sigma 0.02 >>
# signal ~0.001) and D* = 0.99 saturated negative. D vs master DECAYS
# over generations (round 5: F_vs_orig 0.988 -> 0.915 by gen 10), so
# D* = 0.95 sits below the start (~0.98) and the loop engages as the
# lineage drifts down toward it. Known cost of the faithful port:
# while D > D* (early gens) the loop weakens pinning to let D fall
# toward target; the scored claims measure the NET effect at gen 30.
D_STAR = 0.95
GAIN = 4.0
DELTA_MAX = 0.05
SIGMA_OBS = 0.02


def hex_adjacency(lq=6, lr=8):
    """Honeycomb torus: axial (q, r), 6 neighbours, periodic wrap."""
    n = lq * lr
    adj = np.zeros((n, 6), dtype=int)
    edges = set()
    for q in range(lq):
        for r in range(lr):
            i = q * lr + r
            nb = [((q + 1) % lq, r), ((q - 1) % lq, r),
                  (q, (r + 1) % lr), (q, (r - 1) % lr),
                  ((q + 1) % lq, (r - 1) % lr), ((q - 1) % lq, (r + 1) % lr)]
            adj[i] = [qq * lr + rr for qq, rr in nb]
            for qq, rr in nb:
                j = qq * lr + rr
                edges.add((min(i, j), max(i, j)))
    return adj, sorted(edges)


def ring_adjacency(n=48):
    adj = np.zeros((n, 2), dtype=int)
    edges = set()
    for i in range(n):
        adj[i] = [(i - 1) % n, (i + 1) % n]
        j = (i + 1) % n
        edges.add((min(i, j), max(i, j)))
    return adj, sorted(edges)


HEX_ADJ, HEX_EDGES = hex_adjacency()
RING_ADJ, RING_EDGES = ring_adjacency()


def relax_batch(theta, adj, kappa, a, steps, dt=DT, eta=0.0, rng=None,
                target=None, ax=0.0):
    """Relax phases: neighbour coupling + double-well pinning, plus an
    optional targeted pull -ax*sin(theta - target) toward a master
    pattern (the calibrator's anchor term, ported)."""
    th = theta.copy()
    for _ in range(steps):
        coup = kappa * np.sum(np.sin(th[:, adj] - th[:, :, None]), axis=2)
        force = coup - a * np.sin(2 * th)
        if target is not None and ax != 0.0:
            force = force - ax * np.sin(th - target[None, :])
        th = th + dt * force
        if eta > 0.0:
            th = th + eta * np.sqrt(dt) * rng.normal(0, 1, th.shape)
    return th % (2 * np.pi)


def decode_batch(th):
    d0 = np.minimum(th, 2 * np.pi - th)
    d1 = np.abs(th - np.pi)
    return (d1 < d0).astype(int)


def one_gen(bits, sigma, adj, kappa, a, steps, rng, target=None, ax=0.0):
    parent = bits * np.pi
    raw = (parent + rng.normal(0, sigma, parent.shape)) % (2 * np.pi)
    th = relax_batch(raw, adj, kappa, a, steps, rng=rng, target=target, ax=ax)
    return decode_batch(th), float(np.mean(np.cos(th - parent))), th


def steps_for(a, tau=TAU):
    return int(round(tau / (a * DT)))


def r50_from(rs, vals):
    for i in range(len(rs) - 1):
        if vals[i] >= 0.5 >= vals[i + 1]:
            t = (vals[i] - 0.5) / (vals[i] - vals[i + 1])
            return rs[i] + t * (rs[i + 1] - rs[i])
    return float("nan")


def wall_fraction(bits, edges):
    """Fraction of lattice edges joining different bits (2D analogue
    of the ring's run count: random code ~0.50)."""
    e = np.array(edges)
    return float(np.mean(np.mean(bits[:, e[:, 0]] != bits[:, e[:, 1]], axis=1)))


def sweep_hex(kappa, a=1.0, trials=TRIALS, tau=TAU):
    steps = steps_for(a, tau)
    bits = rng.integers(0, 2, (trials, N))
    dec, _, _ = one_gen(bits, SIGMA, HEX_ADJ, kappa, a, steps, rng)
    fid = np.mean(dec == bits, axis=1)
    return float(np.mean(fid)), float(np.mean(fid >= VIABLE))


def lineage(bits0, gens, adj, kappa, a, steps, lever="none"):
    """Run a lineage for `gens` generations. lever in none/anchor/
    coupling/both: one calibrator delta per generation from the
    batch-mean overlap D with the lineage's MASTER (gen-0 code),
    applied to the next generation from base a/kappa. D is the
    calibrator's stored-pattern overlap, not affinity vs parent."""
    bits = bits0
    master_phases = bits0 * np.pi
    a_eff, k_eff = a, kappa
    recs = []
    deltas = []
    for g in range(1, gens + 1):
        new, aff, th = one_gen(bits, SIGMA, adj, k_eff, a_eff, steps, rng)
        f_par = float(np.mean(np.mean(new == bits, axis=1)))
        f_orig = np.mean(new == bits0, axis=1)
        d_master = float(np.mean(np.cos(th - master_phases)))
        recs.append({
            "gen": g,
            "F_vs_parent": f_par,
            "F_vs_orig": float(np.mean(f_orig)),
            "viable_vs_orig": float(np.mean(f_orig >= VIABLE)),
            "affinity": aff,
            "D_master": d_master,
            "a_eff": a_eff,
            "kappa_eff": k_eff,
        })
        if lever != "none":
            d_obs = d_master + rng.normal(0, SIGMA_OBS)
            delta = max(-DELTA_MAX, min(DELTA_MAX, GAIN * (D_STAR - d_obs)))
            deltas.append(delta)
            if lever in ("anchor", "both"):
                a_eff = a * (1.0 + delta)
            if lever in ("coupling", "both"):
                k_eff = kappa * (1.0 - delta)
        bits = new
    return recs, deltas


def stripe_master(lq=6, lr=8):
    """Blocky master on the hex torus: half the lattice 0, half 1."""
    bits = np.zeros(lq * lr, dtype=int)
    for q in range(lq):
        for r in range(lr):
            bits[q * lr + r] = 0 if r < lr // 2 else 1
    return bits


def master_at_distance(master, d, rng):
    out = master.copy()
    idx = rng.choice(len(master), size=d, replace=False)
    out[idx] ^= 1
    return out


OUT = {}


def main():
    # ---- H1: hex r_50, per-edge kappa/a grid ----
    print("=== H1: hex r_50 (per-edge kappa/a, a=1, tau=10, sigma=0.5) ===")
    grid = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50, 0.67]
    h1 = {}
    for k in grid:
        fid, via = sweep_hex(k)
        h1[k] = {"fidelity": fid, "viable": via}
        print(f"  kappa/a={k:<5} fidelity={fid:.3f} viable={via:.3f}")
    r50 = r50_from(grid, [h1[k]["viable"] for k in grid])
    print(f"  r_50(hex, per-edge) = {r50:.3f} "
          f"(total-strength rival 0.22, per-edge rival 0.67)")
    OUT["H1"] = {"grid": {str(k): h1[k] for k in grid}, "r50": r50}

    # ---- H2: hex wall smoothing after one generation ----
    print("=== H2: hex wall-edge fraction after 1 gen (a=1, tau=10) ===")
    h2 = {}
    for r_tot in [0.5, 1.0]:
        kappa = r_tot / 6.0
        steps = steps_for(1.0)
        bits = rng.integers(0, 2, (TRIALS, N))
        w_in = wall_fraction(bits, HEX_EDGES)
        dec, _, _ = one_gen(bits, SIGMA, HEX_ADJ, kappa, 1.0, steps, rng)
        w_out = wall_fraction(dec, HEX_EDGES)
        h2[r_tot] = {"w_in": w_in, "w_out": w_out}
        print(f"  r_tot={r_tot}: wall fraction {w_in:.3f} -> {w_out:.3f}")
    OUT["H2"] = h2

    # ---- S1: superposition = classical mixture of ring/hex wirings ----
    print("=== S1: wiring mixture (matched r_tot=0.5, a=1, tau=10) ===")
    s1 = {}
    k_ring, k_hex = 0.5 / 2.0, 0.5 / 6.0
    steps = steps_for(1.0)
    for p in [0.0, 0.25, 0.5, 0.75, 1.0]:
        bits = rng.integers(0, 2, (TRIALS, N))
        use_hex = rng.random(TRIALS) < p
        dec = np.empty_like(bits)
        if np.any(~use_hex):
            d, _, _ = one_gen(bits[~use_hex], SIGMA, RING_ADJ, k_ring, 1.0, steps, rng)
            dec[~use_hex] = d
        if np.any(use_hex):
            d, _, _ = one_gen(bits[use_hex], SIGMA, HEX_ADJ, k_hex, 1.0, steps, rng)
            dec[use_hex] = d
        fid = np.mean(dec == bits, axis=1)
        via = float(np.mean(fid >= VIABLE))
        w_ring = wall_fraction(dec[~use_hex], RING_EDGES) if np.any(~use_hex) else float("nan")
        w_hex = wall_fraction(dec[use_hex], HEX_EDGES) if np.any(use_hex) else float("nan")
        s1[p] = {"viable": via, "fidelity": float(np.mean(fid)),
                 "w_ring_part": w_ring, "w_hex_part": w_hex}
        print(f"  p(hex)={p:<5} viable={via:.3f} fidelity={float(np.mean(fid)):.3f} "
              f"w_ring={w_ring:.3f} w_hex={w_hex:.3f}")
    OUT["S1"] = {str(p): s1[p] for p in s1}

    # ---- M1: blocky vs random master on hex ----
    print("=== M1: master species on hex (r_tot=0.5, a=1, tau=10) ===")
    m1 = {}
    steps = steps_for(1.0)
    for name, master in [("blocky", stripe_master()),
                         ("random", rng.integers(0, 2, N))]:
        bits0 = np.tile(master, (TRIALS, 1))
        w0 = wall_fraction(bits0, HEX_EDGES)
        dec, _, _ = one_gen(bits0, SIGMA, HEX_ADJ, 0.5 / 6.0, 1.0, steps, rng)
        fid = np.mean(dec == bits0, axis=1)
        m1[name] = {"w_master": float(w0), "fidelity": float(np.mean(fid)),
                    "viable": float(np.mean(fid >= VIABLE))}
        print(f"  {name:<7} w_master={float(w0):.3f} "
              f"fidelity={float(np.mean(fid)):.3f} viable={float(np.mean(fid >= VIABLE)):.3f}")
    OUT["M1"] = m1

    # ---- M2: cross-species attraction (targeted pull toward other master) ----
    print("=== M2: cross-species attraction (a=1, r_tot=0.5, tau=10) ===")
    m2 = {}
    master_x = stripe_master()
    for d in [6, 24]:
        master_y = master_at_distance(master_x, d, rng)
        target_y = master_y * np.pi
        for ax in [0.0, 0.5]:
            bits0 = np.tile(master_x, (TRIALS, 1))
            parent = bits0 * np.pi
            raw = (parent + rng.normal(0, SIGMA, parent.shape)) % (2 * np.pi)
            th = relax_batch(raw, HEX_ADJ, 0.5 / 6.0, 1.0, steps,
                             target=target_y, ax=ax, rng=rng)
            dec = decode_batch(th)
            f_x = float(np.mean(np.mean(dec == bits0, axis=1)))
            f_y = float(np.mean(np.mean(dec == np.tile(master_y, (TRIALS, 1)), axis=1)))
            m2[f"d{d}_ax{ax}"] = {"F_to_own": f_x, "F_to_other": f_y}
            print(f"  d={d:<3} a_x={ax}: F_to_own={f_x:.3f} F_to_other={f_y:.3f}")
    exc6 = m2["d6_ax0.5"]["F_to_other"] - m2["d6_ax0.0"]["F_to_other"]
    exc24 = m2["d24_ax0.5"]["F_to_other"] - m2["d24_ax0.0"]["F_to_other"]
    print(f"  excess attraction: d=6 -> {exc6:+.3f}, d=24 -> {exc24:+.3f}")
    OUT["M2"] = dict(m2, excess_d6=exc6, excess_d24=exc24)

    # ---- C: calibration, 30-generation lineages on hex ----
    print("=== C: 30-gen lineages on hex (r_tot=0.5, sigma=0.5) ===")
    bits0 = rng.integers(0, 2, (TRIALS, N))
    steps = steps_for(1.0)
    c_out = {}
    for lever in ["none", "anchor", "coupling", "both"]:
        recs, deltas = lineage(bits0, 30, HEX_ADJ, 0.5 / 6.0, 1.0, steps, lever)
        c_out[lever] = {"recs": recs, "deltas": deltas}
        r30 = recs[-1]
        print(f"  lever={lever:<9} gen30: F_vs_orig={r30['F_vs_orig']:.3f} "
              f"viable={r30['viable_vs_orig']:.3f} D_master={r30['D_master']:.3f} "
              f"a_eff={r30['a_eff']:.3f} kappa_eff={r30['kappa_eff']:.4f}")
        for g in [1, 5, 10, 20, 30]:
            r = recs[g - 1]
            print(f"    gen{g:<3} F_vs_orig={r['F_vs_orig']:.3f} "
                  f"viable={r['viable_vs_orig']:.3f} D_master={r['D_master']:.3f}")
    OUT["C"] = {k: {"recs": v["recs"], "deltas": v["deltas"]}
                for k, v in c_out.items()}

    with open("results_v0.3.0.json", "w") as f:
        json.dump(OUT, f, indent=2)
    print("wrote results_v0.3.0.json")


if __name__ == "__main__":
    main()
