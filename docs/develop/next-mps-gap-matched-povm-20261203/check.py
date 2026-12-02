#!/usr/bin/env python3
"""Exact rational checks plus small floating-point physical sanity checks.
No dependencies outside Python's standard library. Numerical pair examples
are diagnostics, not a certificate for the full O(2) optimizing frames.
"""
from fractions import Fraction as F
from math import cos, sin, sqrt, log, exp, factorial

A, B, R = F(24, 25), F(79, 75), F(1, 75)
DMAX = B * B / A**3 * R**2
UMAX = B * DMAX / (8 * A**2)
KAPPA = B**2 / (2 * A**3 * (1 - UMAX))
MARGIN = 1 / (16 * B) - (1 / (4 * A) - A / (4 * B)) * B**2 / A**3
assert DMAX == F(6241, 27993600)
assert UMAX == F(493039, 15479341056)
assert KAPPA == F(9706003200, 15478848017)
assert KAPPA < F(628, 1000) < F(2, 3)
assert (1 - KAPPA) * A / (4 * B) > F(1, 12)
assert MARGIN == F(17449025, 943570944) > F(1, 60)
assert (B / A)**6 / 9 < 1
print('Exact rational certificate: PASS')
print('kappa =', KAPPA, '=', float(KAPPA))
print('risk-loss coefficient > 1/12:', float((1-KAPPA)*A/(4*B)))
print('floor-loss coefficient > 1/60:', float(MARGIN))


def matmul(x, y):
    return [[sum(x[i][k] * y[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def matpow(x, n):
    ans = [[float(i == j) for j in range(3)] for i in range(3)]
    while n:
        if n % 2:
            ans = matmul(ans, x)
        x = matmul(x, x)
        n //= 2
    return ans


def transition(t, orient, delta):
    e = [1/sqrt(2), -1/sqrt(2), 0.0]
    f = [1/sqrt(6), 1/sqrt(6), -2/sqrt(6)]
    u = [cos(t)*e[i] + sin(t)*f[i] for i in range(3)]
    v = [orient*(-sin(t)*e[i] + cos(t)*f[i]) for i in range(3)]
    rr = float(R)
    return [[1/3 + rr*(float(i == j)-1/3)
             + rr*(u[i]*v[j]+delta*v[i]*u[j])
             for j in range(3)] for i in range(3)]


def perron(x):
    v = [1/3]*3
    for _ in range(100):
        w = [sum(x[i][j]*v[j] for j in range(3)) for i in range(3)]
        rho = sum(w)
        v = [w_i/rho for w_i in w]
    ratios = [sum(x[i][j]*v[j] for j in range(3))/v[i] for i in range(3)]
    assert max(ratios)-min(ratios) < 1e-13
    return sum(ratios)/3


def cher(p, q):
    def value(t):
        return sum(exp(t*log(x)+(1-t)*log(y)) for x, y in zip(p, q))
    lo, hi = 0.0, 1.0
    for _ in range(100):
        u, v = (2*lo+hi)/3, (lo+2*hi)/3
        if value(u) < value(v):
            hi = v
        else:
            lo = u
    return -log(value((lo+hi)/2))


def types(n, d):
    if d == 1:
        yield (n,)
    else:
        for k in range(n+1):
            for tail in types(n-k, d-1):
                yield (k,) + tail


def finite_errors(m, nn, n, ell):
    p = [x/3 for row in m for x in row]
    q = [x/3 for row in nn for x in row]
    g = [[sqrt(m[i][j]*nn[i][j]) for j in range(3)] for i in range(3)]
    ml, nl, gl = matpow(m, ell), matpow(nn, ell), matpow(g, ell)
    ecl = eq = 0.0
    for counts in types(n, 9):
        # Integer division only after computing the entire denominator.
        den = 1
        for k in counts:
            den *= factorial(k)
        mult = factorial(n)//den
        pp = exp(sum(k*log(x) for k, x in zip(counts, p)))
        qq = exp(sum(k*log(x) for k, x in zip(counts, q)))
        ecl += mult*min(pp, qq)/2
        for i in range(3):
            for j in range(3):
                aa, bb = pp*ml[i][j]/3, qq*nl[i][j]/3
                cross = pp*qq*(gl[i][j]/3)**2
                disc = max(0.0, (aa+bb)**2-4*cross)
                eq += mult*cross/(aa+bb+sqrt(disc))
    return ecl, eq, -2*log(perron(g)), cher(p, q)


a, b = float(A), float(B)
gminus, gplus = (a/b)**6/b**2, (b/a)**6/a**2
checks = 0
for h in [0.2, 0.7, 1.0]:
    for orient in [-1, 1]:
        m, nn = transition(0.23, 1, 0.0), transition(-0.41, orient, h)
        for x in [m, nn]:
            assert all(a/3-1e-14 <= y <= b/3+1e-14 for row in x for y in row)
            assert all(abs(sum(x[i][j] for i in range(3))-1) < 1e-13 for j in range(3))
            assert all(abs(sum(row)-1) < 1e-13 for row in x)
        for n in [0, 1, 3, 6]:
            for ell in [1, 2, 7, 20]:
                ecl, eq, ee, cc = finite_errors(m, nn, n, ell)
                lower = a*gminus/2 * exp(-ee*ell)*ecl
                upper = 2*b*gplus * exp(-ee*ell)*ecl
                assert lower <= eq*(1+1e-12)
                assert eq <= upper*(1+1e-12)
                assert ecl <= 0.5*exp(-n*cc)*(1+1e-12)
                checks += 1
print('Finite physical fixed-pair bound checks: PASS (%d cases)' % checks)
print('Both orientations and h=1 included; no global-frame optimization claimed.')
