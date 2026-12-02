#!/usr/bin/env python3
"""Independent rational checks and finite physical diagnostics.

Run: OPENBLAS_NUM_THREADS=1 python3 -B audit_check.py
Requires NumPy. The continuum and asymptotic proofs are in proof.txt;
the finite checks here do not claim to optimize over the full frame sets.
"""
from fractions import Fraction as F
from itertools import product
from math import ceil, cos, exp, log, pi, sin, sqrt

import numpy as np


a, b, r = F(24, 25), F(79, 75), F(1, 75)
dmax = b**2 * r**2 / a**3
old_u = b * dmax / (8 * a**2)
old_kappa = b**2 / (2 * a**3 * (1 - old_u))
new_u = dmax / (8 * a)
new_kappa = b / (2 * a**2 * (1 - new_u))
gap_coefficient = (1 - new_kappa) * a / (4 * b)
floor_coefficient = 1 / (16 * b) - (1 / (4 * a) - a / (4 * b)) * b**2 / a**3
assert dmax == F(6241, 27993600)
assert old_u == F(493039, 15479341056)
assert old_kappa == F(9706003200, 15478848017) < F(628, 1000)
assert (1 - old_kappa) * a / (4 * b) > F(1, 12)
assert new_u == F(6241, 214990848)
assert new_kappa == F(122860800, 214984607) < F(572, 1000)
assert gap_coefficient == F(1658228526, 16983783953) > F(1, 11)
assert floor_coefficient == F(17449025, 943570944) > F(1, 60)
assert (b / a)**6 / 9 < 1
assert 4 * r / a == F(1, 18)
assert 1 - 2 * F(20, 81) == F(41, 81)
print("Exact rational constants: PASS")
print("old kappa:", old_kappa, float(old_kappa))
print("new kappa:", new_kappa, float(new_kappa))
print("risk-loss coefficient:", gap_coefficient, float(gap_coefficient))

af, bf, rf = float(a), float(b), float(r)
gminus = (af / bf)**6 / bf**2
gplus = (bf / af)**6 / af**2
e = np.array([1, -1, 0]) / sqrt(2)
f = np.array([1, 1, -2]) / sqrt(6)
P = np.ones((3, 3)) / 3
Q = np.eye(3) - P


def transition(t, orientation, contrast):
    u = cos(t) * e + sin(t) * f
    v = orientation * (-sin(t) * e + cos(t) * f)
    return P + rf * Q + rf * (np.outer(u, v) + contrast * np.outer(v, u))


def bridge(matrix, ell, dest, source):
    """Enumerate actual physical legal-path coordinates, not a transfer formula."""
    ans = []
    for interior in product(range(3), repeat=ell - 1):
        vertices = (source,) + interior + (dest,)
        weight = 1.0 / 3
        for k in range(ell):
            weight *= matrix[vertices[k + 1], vertices[k]]
        ans.append(sqrt(weight))
    return np.array(ans)


def chernoff(p, q):
    # Convex one-dimensional optimization; values here are diagnostics only.
    lp, lq = np.log(p), np.log(q)
    lo, hi = 0.0, 1.0
    for _ in range(75):
        t = (lo + hi) / 2
        weights = np.exp(t * lp + (1 - t) * lq)
        if float(weights @ (lp - lq)) < 0:
            lo = t
        else:
            hi = t
    t = (lo + hi) / 2
    return -log(float(np.exp(t * lp + (1 - t) * lq).sum()))


checks = 0
for h in (0.01, 0.3, 1.0):
    for orientation in (-1, 1):
        m = transition(0.137, 1, 0.0)
        nn = transition(-0.413, orientation, h)
        p, q = m.reshape(-1) / 3, nn.reshape(-1) / 3
        for matrix in (m, nn):
            assert np.all(matrix >= af / 3 - 1e-14)
            assert np.all(matrix <= bf / 3 + 1e-14)
            assert np.max(np.abs(matrix.sum(axis=0) - 1)) < 1e-14
            assert np.max(np.abs(matrix.sum(axis=1) - 1)) < 1e-14
        g = np.sqrt(m * nn)
        rho = float(max(np.linalg.eigvals(g).real))
        pair_e = -2 * log(rho)
        pair_c = chernoff(p, q)
        distance2 = float(np.square(m - nn).sum())
        assert pair_e >= af * distance2 / (4 * bf) - 1e-13
        assert pair_c <= (distance2 / (8 * af)) / (1 - distance2 / (8 * af)) + 1e-13
        for ell in (1, 2, 3):
            sectors = []
            ml = np.linalg.matrix_power(m, ell)
            nl = np.linalg.matrix_power(nn, ell)
            gl = np.linalg.matrix_power(g, ell)
            for i, j in product(range(3), repeat=2):
                u = bridge(m, ell, i, j)
                v = bridge(nn, ell, i, j)
                assert abs(float(u @ u) - ml[i, j] / 3) < 2e-15
                assert abs(float(v @ v) - nl[i, j] / 3) < 2e-15
                assert abs(float(u @ v) - gl[i, j] / 3) < 2e-15
                sectors.append((u, v))
            for n in (0, 1, 2):
                eclassical = 0.0
                equantum = 0.0
                edense = 0.0
                for word in product(range(9), repeat=n):
                    px = float(np.prod(p[list(word)])) if word else 1.0
                    qx = float(np.prod(q[list(word)])) if word else 1.0
                    eclassical += min(px, qx) / 2
                    for u, v in sectors:
                        aa, bb = px * float(u @ u), qx * float(v @ v)
                        cross = px * qx * float(u @ v)**2
                        # Equivalent Gram-determinant form avoids subtracting
                        # nearly equal (aa+bb)^2 and 4*cross. Compute the Gram
                        # determinant by projection to avoid a second cancellation.
                        v_perp = v - float(u @ v) / float(u @ u) * u
                        disc = (aa - bb)**2 + 4 * px * qx * float(u @ u) * float(v_perp @ v_perp)
                        scalar = cross / (aa + bb + sqrt(disc))
                        difference = px * np.outer(u, u) - qx * np.outer(v, v)
                        trace_norm = float(np.abs(np.linalg.eigvalsh(difference)).sum())
                        dense = (aa + bb - trace_norm) / 4
                        assert abs(dense - scalar) <= 1e-12 * max(aa + bb, 1e-300), (
                            h, orientation, ell, n, word, aa, bb, cross, dense, scalar
                        )
                        equantum += scalar
                        edense += dense
                assert abs(edense - equantum) < 1e-12
                lower = af * gminus / 2 * exp(-pair_e * ell) * eclassical
                upper = bf * gplus * exp(-pair_e * ell) * eclassical
                assert lower <= equantum + 1e-12
                assert equantum <= upper + 1e-12
                assert eclassical <= 0.5 * exp(-n * pair_c) + 1e-12
                checks += 1
print("Enumerated physical bridges, dense Helstrom, and hybrid bound: PASS", checks)

# Sample the new scalar inequality broadly, including both orderings and all tilts.
scalar_checks = 0
for x in np.linspace(af / 9, bf / 9, 15):
    for y in np.linspace(af / 9, bf / 9, 15):
        for t in np.linspace(0, 1, 21):
            gap = t * x + (1 - t) * y - x**t * y**(1 - t)
            bound = (x - y)**2 / (8 * min(x, y))
            assert -1e-15 <= gap <= bound + 1e-15
            scalar_checks += 1
print("All-tilt scalar bound finite diagnostics: PASS", scalar_checks)

grid_checks = 0
for n in (1, 7, 19):
    grid_count = ceil(2 * pi * n**2)
    eps = 1 / (36 * n**2)
    for h in (0.0, 0.3, 1.0):
        for orientation in (-1, 1):
            for t in (0.0, 0.173, 2.917, 2 * pi - 0.001):
                j = round(t * grid_count / (2 * pi)) % grid_count
                nearest = 2 * pi * j / grid_count
                law = transition(t, orientation, h).reshape(-1) / 3
                grid_law = transition(nearest, orientation, h).reshape(-1) / 3
                # The supremum over every empirical type is bounded by this
                # entrywise log bound, without enumerating empirical types.
                assert float(np.max(np.abs(np.log(law) - np.log(grid_law)))) <= eps + 1e-14
                grid_checks += 1
print("Relative frame-grid log-likelihood diagnostics: PASS", grid_checks)
print("No numerical full-frame optimum, asymptotic, or Lean certificate is asserted.")
