#!/usr/bin/env python3
"""Exact finite checks accompanying review.txt; no builds or dependencies fetched."""
import hashlib
import itertools
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import sympy as S

checks = 0


def check(condition):
    global checks
    assert condition
    checks += 1


def zero(matrix):
    check(matrix.applyfunc(S.simplify) == S.zeros(*matrix.shape))


u = S.Matrix([1, 1, 1]) / S.sqrt(3)
v = S.Matrix([1, 1, -1]) / S.sqrt(3)
w = S.Matrix([1, -1, 0]) / S.sqrt(2)
z = S.Matrix([1, 1, -2]) / S.sqrt(6)
h = S.Matrix([1, 1, 2]) / S.sqrt(6)
U, V = S.Matrix.hstack(u, w, z), S.Matrix.hstack(v, w, h)
zero(U.T * U - S.eye(3))
zero(V.T * V - S.eye(3))
overlap = (U.T * V).applyfunc(lambda x: S.simplify(x**2))
check(overlap == S.Matrix([[S.Rational(1, 9), 0, S.Rational(8, 9)],
                          [0, 1, 0],
                          [S.Rational(8, 9), 0, S.Rational(1, 9)]]))
epsilon = S.symbols('epsilon', real=True)
a, b, c, d = (2-epsilon)/3, (1+epsilon)/6, (3-epsilon)/6, epsilon/3
A = b*S.eye(3) + (a-b)*u*u.T
B = c*S.eye(3) + (d-c)*v*v.T
zero(U.T*A*U - S.diag(a, b, b))
zero(V.T*B*V - S.diag(d, c, c))
check(S.simplify(S.trace(A)-1) == 0)
check(S.simplify(S.trace(B)-1) == 0)
m_e, q_e = (8*a+10*b)/9, (a+8*b)/9
check(S.simplify(m_e-(7-epsilon)/9) == 0)
check(S.simplify(q_e-(2+epsilon)/9) == 0)
check(S.simplify(m_e+q_e-1) == 0)
check(m_e.subs(epsilon, 0) == S.Rational(7, 9))
check(S.simplify((8*a/(9*m_e)).subs(epsilon, 0)) == S.Rational(16, 21))
check(S.simplify((a/(9*q_e)).subs(epsilon, 0)) == S.Rational(1, 3))
check(S.simplify((q_e/m_e).subs(epsilon, 0)) == S.Rational(2, 7))
check(4**16 < 3**21)
check(4**16 * 3**21 > 7**21)
tau = S.log(3) - S.Rational(16, 21)*S.log(4)
derivative = (5*S.log(3)-16*S.log(S.Rational(4, 3)))/27
check(S.expand_log(derivative-S.Rational(7, 9)*tau, force=True).expand() == 0)

# Coefficients of H(x,y)^N, H=(8x+10+xy+8y)/9.
local = {(1, 0): F(8, 9), (0, 0): F(10, 9),
         (1, 1): F(1, 9), (0, 1): F(8, 9)}
transition = [[F(int(overlap[i, j].p), int(overlap[i, j].q))
               for j in range(3)] for i in range(3)]
coeffs = {(0, 0): F(1)}
finite_cases = []
for n in range(1, 4):
    nxt = {}
    for (r, j), value in coeffs.items():
        for (dr, dj), weight in local.items():
            key = r+dr, j+dj
            nxt[key] = nxt.get(key, F(0)) + value*weight
    coeffs = nxt
    check(sum(coeffs.values()) == 3**n)
    strings = list(itertools.product(range(3), repeat=n))
    for e in [F(0), F(1, 13), F(1, 5), F(1, 2)]:
        av, bv, cv, dv = (2-e)/3, (1+e)/6, (3-e)/6, e/3
        by_coeff = sum(weight*min(av**r*bv**(n-r), cv**(n-j)*dv**j)
                       for (r, j), weight in coeffs.items())
        brute = F(0)
        for ii in strings:
            lam = av**ii.count(0)*bv**(n-ii.count(0))
            for jj in strings:
                mu = dv**jj.count(0)*cv**(n-jj.count(0))
                ov = F(1)
                for x, y in zip(ii, jj):
                    ov *= transition[x][y]
                brute += min(lam, mu)*ov
        check(brute == by_coeff)
        check(sum(weight*av**r*bv**(n-r)
                  for (r, j), weight in coeffs.items()) == 1)
        check(sum(weight*cv**(n-j)*dv**j
                  for (r, j), weight in coeffs.items()) == 1)
        finite_cases.append({'N': n, 'epsilon': str(e), 'L': str(by_coeff)})

# A rational, noncommuting fixture for the one-sided filtering lemma.
# Here F_1 and F_2 are distinct nonorthogonal filtered projections.
J = 2
delta = S.Rational(1, 64*J*J)
t = S.Rational(1, 100)
x = S.Matrix([(1-t*t)/(1+t*t), 2*t/(1+t*t), 0])
y = S.Matrix([-2*t/(1+t*t), (1-t*t)/(1+t*t), 0])
P1, P2 = x*x.T, y*y.T
Q1, Q2 = S.zeros(3), S.diag(1, 0, 0)
R1, R2 = S.eye(3)-Q1, S.eye(3)-Q2
F1, F2 = P1, S.diag(0, 1, 0)
T = S.diag(1, 1, 0)
A0 = S.diag(1, S.Rational(1, 10), S.Rational(1, 1000))
mu1, mu2 = S.Rational(2), S.Rational(1, 2)
B0 = mu1*P1+mu2*P2
zero(P1*P2)
check((y.T*Q2*y)[0] < delta)
for P, Q, R, FF in [(P1, Q1, R1, F1), (P2, Q2, R2, F2)]:
    zero(FF*FF-FF)
    zero(FF*R*P-R*P)
    zero(FF.T-FF)
    check(S.simplify(S.trace(P*(S.eye(3)-FF))-S.trace(P*Q)) == 0)
    upper = R*P*R/(1-delta)-FF
    check(all(root >= 0 for root in upper.eigenvals()))
check(S.trace(F1*F2) > 0)
check(all(root >= 0 for root in (2*(F1+F2)-T).eigenvals()))
L_low = S.trace(A0*R1*P1) + S.trace(A0*R2*P2)
L_high = mu1*S.trace(P1*Q1) + mu2*S.trace(P2*Q2)
E = S.trace(A0*T)+S.trace(B0*(S.eye(3)-T))
check(E <= (1+64*J*J)*(L_low+L_high))
check(S.trace(A0*T) <= 2*L_low/(1-delta))
check(S.trace(B0*(S.eye(3)-T)) <= (1+1/delta)*L_high)

source = Path(__file__).resolve().parent.parent/'support-opening-chernoff.txt'
if len(sys.argv) > 1:
    source = Path(sys.argv[1]).resolve()
output = {
    'status': 'PASS',
    'command': 'python3 replay.py > replay-output.json',
    'exact_assertions': checks,
    'sympy_version': S.__version__,
    'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
    'finite_spectral_overlap_cases': finite_cases,
    'scope': 'Exact finite identities and a noncommuting filtering fixture. '
             'The all-N measurement bound and limit proof are analytic in review.txt.',
}
print(json.dumps(output, indent=2, sort_keys=True))
