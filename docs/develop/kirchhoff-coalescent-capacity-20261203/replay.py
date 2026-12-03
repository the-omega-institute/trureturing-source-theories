#!/usr/bin/env python3
"""Lightweight numerical evidence; all continuum estimates are proved in proof.txt."""
import json
import math
from pathlib import Path

import numpy as np


def phi_clean(lam, t, cap):
    """Phi_t^D(lam) - Phi_t^D(0) + 1, avoiding early-time cancellation."""
    a = cap * t / 2
    theta = 2 * math.asin(math.sqrt(lam / (2 * cap)))
    if a < 0.3:
        total = 0.0
        for n in range(1, 100):
            weight = math.exp(-n * n / (4 * a))
            total += weight * (-2 * math.sin(n * theta / 2) ** 2)
            if weight < 1e-25:
                break
        return 1 + total / math.sqrt(math.pi * a)
    value = math.exp(-a * theta * theta)
    for k in range(1, 100):
        base = 2 * math.pi * k
        terms = (
            math.exp(-a * (base + theta) ** 2)
            + math.exp(-a * (base - theta) ** 2)
            - 2 * math.exp(-a * base * base)
        )
        value += terms
        if math.exp(-a * (base - theta) ** 2) < 1e-25:
            break
    return value


def physical(weights, rates):
    e = np.array([1., -1., 0., 0.]) / math.sqrt(2)
    y = np.array([0., 0., 1., -1.]) / math.sqrt(2)
    z = np.array([1., 1., -1., -1.]) / 2
    v1 = math.sqrt(weights[0]) * e + math.sqrt(weights[1]) * y
    v2 = math.sqrt(weights[1]) * e - math.sqrt(weights[0]) * y
    return rates[0] * np.outer(v1, v1) + rates[1] * np.outer(v2, v2) + 1.03 * np.outer(z, z)


def heat(mat, t, cap=None):
    eig, vec = np.linalg.eigh(mat)
    eig = np.maximum(eig, 0.)
    values = np.exp(-t * eig) if cap is None else np.array([phi_clean(x, t, cap) for x in eig])
    return ((vec * values) @ vec.T)[:2, :2]


def run():
    # Check the proved bound over dimensionless rate and time grids.
    worst_ratio = 0.
    worst_at = None
    count = 0
    for frac in np.linspace(0.0001, 0.5, 121):
        for a in np.logspace(-9, 9, 301):
            err = abs(phi_clean(float(frac), float(2 * a), 1.) - math.exp(-2 * a * frac))
            ratio = err / (2 * frac)
            if ratio > worst_ratio:
                worst_ratio, worst_at = ratio, [float(frac), float(a)]
            assert ratio <= 1.00000001
            count += 1

    # Original q=2, d=3 arithmetic coalescent aliases at ages 1,2.
    spacing = 0.02
    roots = [math.exp(-spacing * t) for t in [0., 1., 2.]]
    coeff = np.polynomial.polynomial.polyfromroots(roots)
    norm = (np.prod([1 + r for r in roots]) / 2)
    plus_w = coeff[[1, 3]] / norm
    minus_w = -coeff[[0, 2]] / norm
    plus_rates = 1 + spacing * np.array([1., 3.])
    minus_rates = 1 + spacing * np.array([0., 2.])
    plus, minus = physical(plus_w, plus_rates), physical(minus_w, minus_rates)
    current = np.array([1., -1.])
    qplus = 2 * float(sum(plus_w / plus_rates))
    qminus = 2 * float(sum(minus_w / minus_rates))
    assert abs(qplus - qminus) > 1e-7
    assert np.max(abs(plus @ np.ones(4))) < 1e-12
    assert np.max(abs(minus @ np.ones(4))) < 1e-12
    min_conductance = min(-mat[i, j] for mat in [plus, minus] for i in range(4) for j in range(i))
    assert min_conductance > 0
    alias_errors = [float(np.linalg.norm(heat(plus, t) - heat(minus, t), 2)) for t in [1., 2.]]
    assert max(alias_errors) < 1e-12
    checks = []
    for cap in [8., 32., 128., 512.]:
        capacities = []
        for mat in [plus, minus]:
            edges = sum(-mat[i, j] for i in range(4) for j in range(i))
            loops = (cap - np.diag(mat)) / 2
            assert min(loops) > 0
            capacities.append(float(2 / cap * (edges + sum(loops))))
        assert max(abs(c - 4) for c in capacities) < 1e-12
        max_error = max(float(np.linalg.norm(heat(mat, float(t), cap) - heat(mat, float(t)), 2))
                        for mat in [plus, minus] for t in np.logspace(-8, 5, 161))
        bound = 2 * 1.06 / cap
        assert max_error <= bound
        # The centered finite part differs only by the common stationary correction.
        static = []
        for mat in [plus, minus]:
            eig, vec = np.linalg.eigh(mat)
            inv = np.array([0. if x < 1e-10 else 1 / x for x in eig])
            reg = ((vec * inv) @ vec.T)[:2, :2] + np.ones((2, 2)) / (6 * cap * 4)
            static.append(reg)
        dipole_gap = float(current @ (static[0] - static[1]) @ current)
        assert abs(dipole_gap - (qplus - qminus)) < 1e-12
        checks.append(dict(D=cap, total_capacities=capacities,
                           max_sampled_calibrated_error=max_error, proved_uniform_bound=bound,
                           preserved_signed_dipole_gap=dipole_gap))
    result = dict(status="PASS", role="numerical supplement, not proof or Lean acceptance",
                  scalar_grid_checks=count, max_fraction_of_proved_bound=worst_ratio,
                  worst_dimensionless_rate_and_age=worst_at,
                  coalescent_spacing=spacing, minimum_original_conductance=float(min_conductance),
                  original_schedule_alias_errors=alias_errors,
                  original_signed_dipole_gap=qplus - qminus, continuum_checks=checks)
    Path(__file__).with_name("replay-result.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()
