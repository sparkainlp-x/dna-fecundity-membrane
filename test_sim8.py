# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Tests for v0.3.0 (sim8.py): hexagon lattice, wall fraction, species
masters, calibration lever bounds, r_50 estimator.

Run: ~/workspace/.py311/bin/python3.11 -m pytest test_sim8.py -q
"""

import numpy as np
import pytest

import sim8


def test_hex_adjacency_degree_and_edges():
    adj, edges = sim8.hex_adjacency()
    assert adj.shape == (48, 6)
    assert len(edges) == 144
    assert all(i != j for i, j in edges)
    for i in range(48):
        assert len(set(adj[i])) == 6  # 6 distinct neighbours
        for j in adj[i]:
            assert i in adj[j]  # symmetric


def test_ring_adjacency():
    adj, edges = sim8.ring_adjacency()
    assert adj.shape == (48, 2)
    assert len(edges) == 48
    assert all(i != j for i, j in edges)


def test_decode_batch():
    th = np.array([[0.0, np.pi, 0.1, np.pi - 0.1, np.pi + 0.1]])
    assert list(sim8.decode_batch(th)[0]) == [0, 1, 0, 1, 1]


def test_exact_code_is_fixed_point():
    rng = np.random.default_rng(123)
    bits = rng.integers(0, 2, (50, 48))
    raw = (bits * np.pi).astype(float)
    for adj in (sim8.RING_ADJ, sim8.HEX_ADJ):
        th = sim8.relax_batch(raw, adj, 0.5, 1.0, 200)
        assert np.array_equal(sim8.decode_batch(th), bits)


def test_relax_extremes_hex():
    rng = np.random.default_rng(124)
    bits = rng.integers(0, 2, (200, 48))
    dec0, _, _ = sim8.one_gen(bits, 0.5, sim8.HEX_ADJ, 0.0, 1.0, 200, rng)
    f0 = float(np.mean(np.mean(dec0 == bits, axis=1)))
    dec2, _, _ = sim8.one_gen(bits, 0.5, sim8.HEX_ADJ, 2.0, 1.0, 200, rng)
    f2 = float(np.mean(np.mean(dec2 == bits, axis=1)))
    assert f0 > 0.95
    assert f2 < f0 - 0.1


def test_wall_fraction():
    edges = sim8.HEX_EDGES
    uniform = np.zeros((10, 48), dtype=int)
    assert sim8.wall_fraction(uniform, edges) == 0.0
    stripe = np.tile(sim8.stripe_master(), (10, 1))
    assert abs(sim8.wall_fraction(stripe, edges) - 24 / 144) < 1e-9
    rng = np.random.default_rng(125)
    rand = rng.integers(0, 2, (200, 48))
    assert 0.40 < sim8.wall_fraction(rand, edges) < 0.60


def test_r50_from():
    rs = [0.1, 0.2, 0.3]
    assert sim8.r50_from(rs, [1.0, 1.0, 0.0]) == pytest.approx(0.25)
    assert np.isnan(sim8.r50_from(rs, [1.0, 1.0, 1.0]))
    assert np.isnan(sim8.r50_from(rs, [0.0, 0.0, 0.0]))


def test_master_at_distance():
    rng = np.random.default_rng(126)
    master = sim8.stripe_master()
    for d in (6, 24):
        m = sim8.master_at_distance(master, d, rng)
        assert int(np.sum(m != master)) == d


def test_calibration_lever_bounds():
    rng = np.random.default_rng(127)
    bits0 = rng.integers(0, 2, (100, 48))
    # lineage() uses the module rng and TRIALS; run 3 gens per lever.
    for lever in ("anchor", "coupling", "both"):
        recs, deltas = sim8.lineage(bits0, 3, sim8.HEX_ADJ, 0.5 / 6.0,
                                    1.0, 200, lever)
        assert len(deltas) == 3
        assert all(abs(d) <= 0.0500001 for d in deltas)
        assert all(0.95 <= r["a_eff"] <= 1.05 for r in recs)
        assert all(0.95 * (0.5 / 6.0) <= r["kappa_eff"] <= 1.05 * (0.5 / 6.0)
                   for r in recs)
        assert all(np.isfinite(r["D_master"]) for r in recs)
        assert all(-1.0 <= r["D_master"] <= 1.0 for r in recs)


def test_one_gen_shapes_and_range():
    rng = np.random.default_rng(128)
    bits = rng.integers(0, 2, (50, 48))
    dec, aff, th = sim8.one_gen(bits, 0.5, sim8.HEX_ADJ, 0.1, 1.0, 50, rng)
    assert dec.shape == bits.shape
    assert set(np.unique(dec)) <= {0, 1}
    assert -1.0 <= aff <= 1.0
    assert th.shape == bits.shape
