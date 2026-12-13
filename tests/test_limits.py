"""Known limits of the transverse-field Ising chain."""

import numpy as np

from dualidade.duality import scan
from dualidade.hamiltonian import ground_state
from dualidade.observables import half_chain_entropy, measure


def test_zero_field_energy_is_minus_n():
    solved = ground_state(8, field=0.0)
    assert solved.energy == np.float64(-8.0) or abs(solved.energy + 8.0) < 1e-8


def test_gap_is_positive_away_from_zero_field():
    solved = ground_state(8, field=1.0)
    assert solved.gap > 0.0


def test_cat_state_entropy_is_one_bit():
    solved = ground_state(8, field=0.0)
    entropy = half_chain_entropy(solved.state, 8)
    assert abs(entropy - 1.0) < 1e-6


def test_entropy_stays_non_negative():
    reading = measure(8, field=1.2)
    assert reading["entropy"] >= 0.0


def test_ordered_correlation_outlasts_the_disordered_chain():
    ordered = measure(8, field=0.3)
    disordered = measure(8, field=3.0)
    assert ordered["correlation_end"] > disordered["correlation_end"]
    assert ordered["correlation_end"] > 0.5
    assert disordered["xi"] < 2.0


def test_gap_minimum_sits_near_the_known_critical_field():
    fields = np.linspace(0.4, 1.8, 15)
    report = scan(8, fields)
    assert abs(report.h_gap - 1.0) < 0.2


def test_larger_chain_does_not_lose_the_critical_field():
    fields = np.linspace(0.4, 1.8, 15)
    small = scan(6, fields)
    larger = scan(8, fields)
    assert larger.distance_to_known <= small.distance_to_known + 0.2
