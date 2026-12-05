#!/usr/bin/env python3
"""Exact finite checks for the audit; the asymptotic proof is in review.txt.

Uses rational arithmetic throughout the assertions, including rational complex
matrices. Decimal values at the end are explanatory only. No build or network.
"""
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

import sympy as s

HERE = Path(__file__).resolve().parent
checks = {}


def convolution(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def overlap_weights(N, j, x):
    out = [F(1)]
    for _ in range(N - j):
        out = convolution(out, [1 + x, 1 - x])
    for _ in range(j):
        out = convolution(out, [1 - x, x])
    return [math.comb(N, j) * v for v in out]


count = 0
boundary_count = 0
for N in (1, 2, 7, 16):
    scenarios = []
    for eps in (F(1, 8), F(1, 1000), F(1, 2 ** (N * N + 3))):
        scenarios.append(((2 - eps) / 3, (1 + eps) / 6,
                          (3 - eps) / 6, eps / 3, F(1, 9)))
    z_re = F(9999, 10001)
    d = (1 - z_re) / 3
    x = (2 * z_re - 1) ** 2 / 9
    scenarios.append((F(2, 3), F(1, 6), (1 - d) / 2, d, x))
    for a, b, c, d, x in scenarios:
        eigen = [a ** n * b ** (N - n) for n in range(N + 1)]
        floor = (11 * N + 14) // 15
        m = a * (1 - x) + b * (1 + x)
        rare = a * x + b * (1 - x)
        for j in range(N + 1):
            weights = overlap_weights(N, j, x)
            assert sum(weights) == math.comb(N, j) * 2 ** (N - j)
            aq = sum(l * w for l, w in zip(eigen, weights))
            assert aq == math.comb(N, j) * m ** (N - j) * rare ** j
            # Physical mu and every exact equality mu=lambda_k are checked.
            for mu in [c ** (N - j) * d ** j, *eigen]:
                natural = next((n for n, l in enumerate(eigen) if l > mu), N + 1)
                chosen = max(natural, floor)
                overlap = sum(min(l, mu) * w for l, w in zip(eigen, weights))
                natural_sum = sum((l if n < natural else mu) * weights[n]
                                  for n, l in enumerate(eigen))
                raised_sum = sum((l if n < chosen else mu) * weights[n]
                                 for n, l in enumerate(eigen))
                lower_tail = sum(eigen[n] * weights[n] for n in range(floor))
                assert natural_sum == overlap
                assert 0 <= raised_sum - overlap <= lower_tail
                if natural >= floor:
                    assert raised_sum == overlap
                count += 1
                boundary_count += mu in eigen
        for M in range(N):
            tail = sum(F(math.comb(N, j)) * d ** j * (1 - d) ** (N - j)
                       for j in range(M + 1, N + 1))
            assert tail <= math.comb(N, M + 1) * d ** (M + 1)
checks['count_cut_cases'] = count
checks['exact_likelihood_equalities'] = boundary_count
checks['binomial_union_bounds'] = True


def zero(M):
    return all(s.simplify(v) == 0 for v in M)


def proj(v):
    return v * v.H / (v.H * v)[0]


I = s.eye(3)
vp, vm, w = map(s.Matrix, ([1, 1, 1], [1, 1, -1], [1, -1, 0]))
P, E, Pw = proj(vp), proj(vm), proj(w)
Pi = s.diag(-1, -1, 1)
assert zero(Pi * P * Pi - E)
assert (P * E).trace() == s.Rational(1, 9)

# Actual low-compression spectral filter, both orientations, N=2, M=0.
# The finite example verifies the construction, not asymptotic applicability.
kron = s.kronecker_product
I9, S = s.eye(9), kron(Pi, Pi)
W = kron(Pw, Pw)
Q = kron(I - E, I - E)
Qp = S * Q * S
Fh = kron(P, P)
Fhp = S * Fh * S
G = (Fh + Fhp - Fh * Fhp - Fhp * Fh) * s.Rational(81, 80)
assert zero(G * G - G) and zero(G.H - G)
X = I9 - Fh
assert zero(I9 - G - X + s.Rational(81, 80) * X * Fhp * X)
Qlarge = Q - W
K = Qlarge * G * Qlarge
lam = s.simplify(K.trace())
assert lam == s.Rational(4, 5)
assert zero(K * K - lam * K)
V = Qlarge - K / lam
Vp = S * V * S
assert lam > s.Rational(1, 32)
assert zero(V * V - V) and zero(G * V)
assert zero(W * V) and zero(W * Vp)
columns = s.Matrix.hstack(*V.columnspace(), *Vp.columnspace())
U = (I9 - W) * (I9 - G) * columns
assert U.rank() == U.cols == 4
T = s.simplify(U * (U.H * U).inv() * U.H + W)
assert zero(T * T - T) and zero(T.H - T)
assert zero(T * S - S * T) and zero((I9 - T) * S - S * (I9 - T))
assert zero((I9 - T) * W)
eps = s.Rational(1, 1000)
A1 = (1 + eps) * I / 6 + (1 - eps) * P / 2
B1 = (3 - eps) * (I - E) / 6 + eps * E / 3
risk = s.simplify((kron(A1, A1) * T).trace() / 2
                 + (kron(B1, B1) * (I9 - T)).trace() / 2)
assert 0 <= risk <= 1
checks['actual_even_projection'] = {
    'N': 2, 'M': 0, 'compression_nonzero_eigenvalue': str(lam),
    'T_rank': T.rank(), 'risk_at_epsilon_1_1000': str(risk),
    'idempotence_Hermiticity_parity_and_complement': True,
}

# Exact phase orbit: exp(i delta/3) is a rational point on the unit circle.
z = (s.Integer(9999) + 200 * s.I) / 10001
D = s.diag(z, s.conjugate(z), 1)
R = s.Matrix([[2, -z ** 3, 1], [-s.conjugate(z) ** 3, 2, 1], [1, 1, 2]]) / 6
Ed = D * E * D.H
d = s.Rational(2, 30003)
c = (1 - d) / 2
Bflat = c * (I - Ed) + d * Ed
assert zero(D.H * D - I) and zero(D * Pi - Pi * D)
assert zero(R * Ed - d * Ed)
assert zero(R * Bflat - Bflat * R)
assert zero(D.H * Bflat * D - c * (I - E) - d * E)
u = D.H * vp
Pu = proj(u)
assert s.simplify((Pu * Pi * Pu * Pi).trace()) == s.Rational(1, 9)
assert s.simplify((Pu * E).trace()) == (2 * s.re(z) - 1) ** 2 / 9
residual = s.simplify(R - Bflat)
h2 = s.im(z) ** 2 / 12
assert zero(residual * residual - h2 * (I - Ed))
alpha = s.Rational(1, 50)
assert h2 < (alpha * c) ** 2
assert 0 < alpha < 1 and d > 0 and c > 0
# These identities certify (1-alpha) Bflat <= R <= (1+alpha) Bflat:
# residual is zero on Ed and has eigenvalues +/-sqrt(h2) on I-Ed.
Fphase = kron(Pu, Pu)
Fphase_p = S * Fphase * S
Gphase = s.simplify((Fphase + Fphase_p - Fphase * Fphase_p
                     - Fphase_p * Fphase) * s.Rational(81, 80))
Xphase = I9 - Fphase
assert zero(I9 - Gphase - Xphase
            + s.Rational(81, 80) * Xphase * Fphase_p * Xphase)
assert not zero(W * Gphase - Gphase * W)
assert zero(W * Q - Q * W) and zero(W * S - S * W)
checks['phase_exact'] = {
    'z': str(z), 'rare_eigenvalue': str(d),
    'relative_common_splitting_squared': str(s.simplify(h2 / c ** 2)),
    'relative_operator_bracket_alpha': str(alpha),
    'same_eigenbasis_and_correct_rotation': True,
    'W_does_not_commute_with_G': True,
    'join_complement_identity': True,
}

# Explicit parameter feasibility. The exact angle lower bound uses
# log||e^(tP/2)e^(tP'/2)|| = t/2+asinh(sinh(t/2)/3)
# <= 2t/3+t^3/24 for 0<=t<=1, since sinh(x)<=x+x^3 for x<=1/2.
q0, qs, p = F(7, 10), F(11, 15), F(16, 21)
t, rho, r0 = F(1, 20), F(1, 10 ** 6), F(1, 20)
angle_lower = t * ((q0 + qs) / 2 - F(2, 3)) - t ** 3 / 24
c3, c4 = F(1, 250), F(1, 3000)
assert 2 * angle_lower > c3
assert 2 * ((p - qs) / 2) ** 2 > c4
h = lambda x: -x * math.log(x) - (1 - x) * math.log(1 - x)
KL = lambda x, y: x * math.log(x / y) + (1 - x) * math.log((1 - x) / (1 - y))
checks['parameter_witness'] = {
    'q0': str(q0), 'q_star': str(qs), 'p': str(p),
    'r0': str(r0), 'rho': str(rho),
    'angle_exponent_exact_lower': str(angle_lower),
    'admissible_c3': str(c3), 'admissible_c4': str(c4),
    'entropy_rho_decimal': h(float(rho)),
    'large_sector_exponent_decimal': (float(r0) - 2 * float(rho)) * math.log(3) - h(float(rho)),
    'small_sector_exponent_decimal': KL(float(r0), 5 / 6),
    'C_decimal': math.log(9 / 7),
    'scope': 'small-opening neighborhoods chosen after these constants; decimals are illustrations',
}
checks['source_sha256'] = {
    name: hashlib.sha256((HERE.parent / name).read_bytes()).hexdigest()
    for name in ('joint-parity-likelihood.txt', 'joint-parity-mixing.txt',
                 'joint-parity-phase.txt', 'joint-support-testing.txt',
                 'joint-moderate-drift.txt', 'support-opening-chernoff.txt')
}
checks['status'] = 'PASS'
print(json.dumps(checks, indent=2, sort_keys=True))
