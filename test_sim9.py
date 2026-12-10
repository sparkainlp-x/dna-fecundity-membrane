# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for v0.4.0 (sim9.py): boundary operating point, control-only
lineage, determinism, estimator helpers.

Run: ~/workspace/.py311/bin/python3.11 -m pytest test_sim9.py -q
"""

import numpy as np
import pytest

import sim8
import sim9


def test_frozen_constants():
    assert sim9.K_B == 0.34
    assert sim9.R_TOT_B == pytest.approx(2.04)
    assert sim9.TRIALS == 500
    assert sim9.SIGMA == 0.5


def test_boundary_is_the_transition():
    """With a fixed pilot rng, viability falls steeply across the
    frozen operating point: 0.30 >> 0.40, and 0.34 sits between."""
    rng = np.random.default_rng(201)
    steps = sim8.steps_for(1.0)
    via = {}
    for k in [0.30, 0.34, 0.40]:
        bits = rng.integers(0, 2, (200, 48))
        dec, _, _ = sim8.one_gen(bits, 0.5, sim8.HEX_ADJ, k, 1.0, steps, rng)
        fid = np.mean(dec == bits, axis=1)
        via[k] = float(np.mean(fid >= 0.90))
    assert via[0.30] > 0.5
    assert via[0.40] < 0.1
    assert via[0.40] < via[0.34] < via[0.30]


def test_ring_endpoint_deeper_past_boundary_than_hex():
    """At matched r_tot = 2.04 the ring (kappa/a = 1.02, 1.5x its
    r_50 = 0.67) is further past its boundary than the hex (0.34,
    at its r_50), so ring viability is lower — the S1b endpoints
    actually differ."""
    rng = np.random.default_rng(202)
    steps = sim8.steps_for(1.0)
    out = {}
    for name, adj, k in [("ring", sim8.RING_ADJ, 2.04 / 2.0),
                         ("hex", sim8.HEX_ADJ, 2.04 / 6.0)]:
        bits = rng.integers(0, 2, (200, 48))
        dec, _, _ = sim8.one_gen(bits, 0.5, adj, k, 1.0, steps, rng)
        fid = np.mean(dec == bits, axis=1)
        out[name] = float(np.mean(fid >= 0.90))
    assert out["ring"] < out["hex"]
    assert out["hex"] - out["ring"] > 0.10


def test_lineage_control_shapes_ranges_and_decay():
    rng = np.random.default_rng(203)
    bits0 = rng.integers(0, 2, (100, 48))
    recs = sim9.lineage_control(bits0, 5, sim8.HEX_ADJ, 0.34, 1.0,
                                sim8.steps_for(1.0), rng)
    assert len(recs) == 5
    for r in recs:
        assert 0.0 <= r["F_vs_orig"] <= 1.0
        assert 0.0 <= r["viable_vs_orig"] <= 1.0
        assert -1.0 <= r["affinity"] <= 1.0
    # At the boundary the mean code erodes from gen 1 to gen 5.
    assert recs[-1]["F_vs_orig"] < recs[0]["F_vs_orig"]


def test_lineage_control_deterministic():
    bits0 = np.random.default_rng(204).integers(0, 2, (50, 48))
    r1 = sim9.lineage_control(bits0, 3, sim8.HEX_ADJ, 0.34, 1.0,
                              sim8.steps_for(1.0),
                              np.random.default_rng(205))
    r2 = sim9.lineage_control(bits0, 3, sim8.HEX_ADJ, 0.34, 1.0,
                              sim8.steps_for(1.0),
                              np.random.default_rng(205))
    assert r1 == r2


def test_late_slope():
    recs = [{"gen": g, "F_vs_orig": 1.0 - 0.002 * g} for g in range(1, 31)]
    assert sim9.late_slope(recs) == pytest.approx(-0.002)
    recs_flat = [{"gen": g, "F_vs_orig": 0.8} for g in range(1, 31)]
    assert sim9.late_slope(recs_flat) == pytest.approx(0.0)


def test_cross_pull_moves_random_masters_at_boundary():
    """Sanity on the M2b scored arm: with random own masters at the
    boundary, pooled over 5 masters x 100 trials, a 0.5a pull toward
    a d=6 master raises F_to_other measurably (pilot 10-master mean
    excess +0.126, every master positive)."""
    rng = np.random.default_rng(206)
    steps = sim8.steps_for(1.0)
    fy = {0.0: [], 0.5: []}
    for _ in range(5):
        own = rng.integers(0, 2, 48)
        other = sim8.master_at_distance(own, 6, rng)
        target = other * np.pi
        for ax in [0.0, 0.5]:
            bits0 = np.tile(own, (100, 1))
            parent = bits0 * np.pi
            raw = (parent + rng.normal(0, 0.5, parent.shape)) % (2 * np.pi)
            th = sim8.relax_batch(raw, sim8.HEX_ADJ, 0.34, 1.0, steps,
                                  target=target, ax=ax, rng=rng)
            dec = sim8.decode_batch(th)
            fy[ax].append(float(np.mean(np.mean(
                dec == np.tile(other, (100, 1)), axis=1))))
    assert np.mean(fy[0.5]) - np.mean(fy[0.0]) > 0.03


def test_blocky_master_beats_random_at_boundary():
    """Sanity on the M1b claim: at the boundary the stripe master
    copies at far higher fidelity than random masters, pooled over
    5 masters x 100 trials (pilot pooled gap 0.161)."""
    rng = np.random.default_rng(207)
    steps = sim8.steps_for(1.0)
    bits0 = np.tile(sim8.stripe_master(), (200, 1))
    dec, _, _ = sim8.one_gen(bits0, 0.5, sim8.HEX_ADJ, 0.34, 1.0,
                             steps, rng)
    f_blocky = float(np.mean(np.mean(dec == bits0, axis=1)))
    f_rand = []
    for _ in range(5):
        master = rng.integers(0, 2, 48)
        b0 = np.tile(master, (100, 1))
        d, _, _ = sim8.one_gen(b0, 0.5, sim8.HEX_ADJ, 0.34, 1.0,
                               steps, rng)
        f_rand.append(float(np.mean(np.mean(d == b0, axis=1))))
    assert f_blocky - float(np.mean(f_rand)) > 0.05


def test_wall_fraction_falls_at_boundary():
    rng = np.random.default_rng(208)
    steps = sim8.steps_for(1.0)
    bits = rng.integers(0, 2, (200, 48))
    w_in = sim8.wall_fraction(bits, sim8.HEX_EDGES)
    dec, _, _ = sim8.one_gen(bits, 0.5, sim8.HEX_ADJ, 0.34, 1.0, steps, rng)
    w_out = sim8.wall_fraction(dec, sim8.HEX_EDGES)
    assert w_out < w_in - 0.05
    assert w_out <= 0.40
