#!/usr/bin/env python3
"""Small finite replay. Analytic claims and their scope are in proof.txt."""
import itertools
import json
import math
from fractions import Fraction


R = 1 / 75
A, B = 24 / 25, 79 / 75
C = 77 / 225
E = [2 / math.sqrt(6), -1 / math.sqrt(6), -1 / math.sqrt(6)]
F = [0, -1 / math.sqrt(2), 1 / math.sqrt(2)]


def matrix(delta, sigma, x):
    return [[1 / 3 + R * ((i == j) - 1 / 3)
             + R * (1 + delta) / 2
             * (math.cos(x) * (E[i] * E[j] - F[i] * F[j])
                + math.sin(x) * (E[i] * F[j] + F[i] * E[j]))
             + sigma * R * (1 - delta) / 2
             * (E[i] * F[j] - F[i] * E[j])
             for j in range(3)] for i in range(3)]


def mul(m, n):
    return [[sum(m[i][k] * n[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def power(m, n):
    ans = [[float(i == j) for j in range(3)] for i in range(3)]
    while n:
        if n & 1:
            ans = mul(ans, m)
        m = mul(m, m)
        n //= 2
    return ans


def logmean(values):
    top = max(values)
    return top + math.log(sum(math.exp(v - top) for v in values)) - math.log(len(values))


def golden_max(fun):
    # A dense bracketing scan followed by local golden-section refinement.
    count = 2048
    step = 2 * math.pi / count
    x = max((-math.pi + j * step for j in range(count)), key=fun)
    lo, hi = x - step, x + step
    ratio = (math.sqrt(5) - 1) / 2
    for _ in range(80):
        u, v = hi - ratio * (hi - lo), lo + ratio * (hi - lo)
        if fun(u) < fun(v):
            lo = u
        else:
            hi = v
    return fun((lo + hi) / 2)


assert Fraction(2, 225) / Fraction(72, 225) == Fraction(1, 36)
exact_l = Fraction(1, 36) + Fraction(1, 36) ** 2
exact_gamma = Fraction(3, 153 ** 2) / (2 * exact_l)
assert exact_l == Fraction(37, 1296)
assert exact_gamma == Fraction(24, 10693)

path_cases = 0
for delta, sigma, x in itertools.product((0, .2, .7, 1), (-1, 1), (0, .31, 1.7)):
    mat = matrix(delta, sigma, x)
    d = (1 + delta) / 225
    assert abs(mat[0][0] - (C + d * math.cos(x))) < 2e-15
    assert abs(mat[1][1] - (C + d * math.cos(x - 2 * math.pi / 3))) < 2e-15
    assert all(A / 3 - 1e-14 <= t <= B / 3 + 1e-14 for row in mat for t in row)
    assert all(abs(sum(row) - 1) < 2e-14 for row in mat)
    assert all(abs(sum(mat[i][j] for i in range(3)) - 1) < 2e-14 for j in range(3))
    for ell in range(1, 6):
        paths = []
        for middle in itertools.product(range(3), repeat=ell - 1):
            path = (1,) + middle + (1,)
            amplitude = math.prod(math.sqrt(mat[path[t + 1]][path[t]])
                                  for t in range(ell)) / math.sqrt(3)
            paths.append(amplitude)
        assert abs(sum(v * v for v in paths) - power(mat, ell)[1][1] / 3) < 2e-14
        assert abs((mat[1][1] ** (ell / 2) / math.sqrt(3)) ** 2
                   - mat[1][1] ** ell / 3) < 2e-15
        path_cases += 1

typical_gaps = []
for delta in (0, .7, 1):
    theta = .5
    true = matrix(delta, 1, 0)
    pstar = [[v / 3 for v in row] for row in true]

    def typical_exponent(sigma, x):
        mat = matrix(delta, sigma, x)
        f = sum(pstar[i][j] * math.log(mat[i][j] / 3)
                for i in range(3) for j in range(3))
        return theta * f + (1 - theta) * math.log(mat[1][1])

    core_exponent = typical_exponent(1, 0)
    full_exponent = max(golden_max(lambda x: typical_exponent(sigma, x))
                        for sigma in (-1, 1))
    gap = full_exponent - core_exponent
    assert gap + 1e-13 >= float(exact_gamma) * (1 - theta) ** 2
    typical_gaps.append({"delta": delta, "theta": theta,
                         "limiting_typical_covariance_gap": gap})

rows = []
for h, theta in ((.2, .4), (.7, .7), (1, .5)):
    def exponent(delta, x):
        d = (1 + delta) / 225
        return theta * math.log(C + d * math.cos(x)) + (1 - theta) * math.log(
            C + d * math.cos(x - 2 * math.pi / 3))

    maxima = [golden_max(lambda x: exponent(delta, x)) for delta in (0, h)]
    centers = [exponent(delta, 0) for delta in (0, h)]
    gap = max(maxima) - max(centers)
    lower = float(exact_gamma) * (1 - theta) ** 2
    assert gap + 1e-13 >= lower > 0
    finite = []
    for total in (100, 1000, 10000):
        n = math.floor(theta * total)
        ell = total - n
        eps = n ** (-1 / 3)
        full_elements, core_elements, core_probabilities = [], [], []
        grid_count = 2048
        for delta in (0, h):
            d = (1 + delta) / 225

            def logs(x):
                likelihood = n * math.log((C + d * math.cos(x)) / 3)
                path = likelihood + ell * math.log(C + d * math.cos(x - 2 * math.pi / 3)) - math.log(3)
                # The endpoint norm is evaluated from the actual matrix power.
                ws = [power(matrix(delta, sigma, x), ell)[1][1] / 3 for sigma in (-1, 1)]
                trace = likelihood + math.log(sum(ws) / 2)
                return path, trace

            full = [logs(-math.pi + (j + .5) * 2 * math.pi / grid_count)
                    for j in range(grid_count)]
            core = [logs(-eps + (j + .5) * 2 * eps / grid_count)
                    for j in range(grid_count)]
            log_full_path = logmean([v[0] for v in full])
            log_full_trace = logmean([v[1] for v in full])
            log_core_path = logmean([v[0] for v in core]) + math.log(eps / math.pi)
            log_core_trace = logmean([v[1] for v in core]) + math.log(eps / math.pi)
            log_core_probability = log_core_trace - log_full_trace
            assert log_core_probability < 1e-8
            full_elements.append(log_full_path)
            core_elements.append(log_core_path - log_core_probability)
            core_probabilities.append(math.exp(log_core_probability))
            # The replacement has the same actual sector trace by construction.
            assert abs((log_core_trace - log_core_probability) - log_full_trace) < 1e-10
        log_ratio = (logmean(full_elements) - logmean(core_elements)) / total
        finite.append({"T": total, "log_denominator_form_ratio_per_T": log_ratio,
                       "posterior_core_probabilities": core_probabilities})
    rows.append({"h": h, "theta": theta, "limiting_gap": gap,
                 "proved_lower_bound": lower, "finite_quadratures": finite})

print(json.dumps({"status": "passed", "exact_L": str(exact_l),
                  "exact_gamma_coefficient": str(exact_gamma),
                  "actual_path_cases": path_cases, "typical_type_examples": typical_gaps,
                  "examples": rows,
                  "boundary": "Floating quadrature supports identities; the proof supplies all quantified limits."},
                 indent=2))
