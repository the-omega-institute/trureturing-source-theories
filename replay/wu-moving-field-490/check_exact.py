#!/usr/bin/env python3
"""Exact certificate for the moving Gibbs orbit, r in [1.9,2.1], R in [15,17].

Python standard library only; run python3 -B check_exact.py (assertions enabled).
No input files, floating point, optimization, compiler, network, or file writes.
The universal common-frame and equality arguments are in manuscript.txt.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
import sys

if sys.flags.optimize:
    raise SystemExit("Run with assertions enabled (no -O).")


class I:
    """Closed rational intervals; every operation rounds out exactly."""
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)
        assert self.lo <= self.hi

    @staticmethod
    def of(x):
        return x if isinstance(x, I) else I(x)

    def __add__(self, other):
        o = I.of(other)
        return I(self.lo + o.lo, self.hi + o.hi)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -I.of(other)

    def __rsub__(self, other):
        return I.of(other) + -self

    def __mul__(self, other):
        o = I.of(other)
        corners = [a*b for a in (self.lo, self.hi)
                   for b in (o.lo, o.hi)]
        return I(min(corners), max(corners))
    __rmul__ = __mul__

    def __truediv__(self, other):
        o = I.of(other)
        assert o.lo * o.hi > 0, "division interval contains zero"
        return self * I(1/o.hi, 1/o.lo)

    def __rtruediv__(self, other):
        return I.of(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        if n == 0:
            return I(1)
        ends = [self.lo**n, self.hi**n]
        low = 0 if n % 2 == 0 and self.lo <= 0 <= self.hi else min(ends)
        return I(low, max(ends))


NLOG = 12


@lru_cache(None)
def log_point(t):
    """2 atanh z; the omitted tail has the sign of z and bounded modulus."""
    t = F(t)
    assert t > 0
    z = (t-1)/(t+1)
    s = 2*sum((z**(2*k+1)/F(2*k+1) for k in range(NLOG)), F(0))
    b = 2*abs(z)**(2*NLOG+1)/(F(2*NLOG+1)*(1-z*z))
    return I(s, s+b) if z >= 0 else I(s-b, s)


def log_interval(t, cold=False):
    # Range reduction: log R = 4 log 2 + log(R/16).
    def point(x):
        return 4*log_point(F(2)) + log_point(x/16) if cold else log_point(x)
    return I(point(t.lo).lo, point(t.hi).hi)


# Small sparse polynomial ring over Q, for identities rather than point tests.
# Coordinates are (r,R,f,x,y); f denotes the warm field coefficient.
class P:
    def __init__(self, terms):
        self.terms = {m: F(c) for m, c in terms.items() if c}

    @staticmethod
    def of(c):
        return c if isinstance(c, P) else P({(0,)*5: F(c)})

    def __add__(self, other):
        o = P.of(other)
        d = dict(self.terms)
        for m, c in o.terms.items():
            d[m] = d.get(m, F(0)) + c
        return P(d)
    __radd__ = __add__

    def __neg__(self):
        return P({m: -c for m, c in self.terms.items()})

    def __sub__(self, other):
        return self + -P.of(other)

    def __rsub__(self, other):
        return P.of(other) + -self

    def __mul__(self, other):
        o = P.of(other)
        d = {}
        for m, c in self.terms.items():
            for n, e in o.terms.items():
                k = tuple(a+b for a, b in zip(m, n))
                d[k] = d.get(k, F(0)) + c*e
        return P(d)
    __rmul__ = __mul__

    def __pow__(self, n):
        v = P.of(1)
        for _ in range(n):
            v = v*self
        return v

    def __truediv__(self, c):
        return self*F(1, c)


def same(p, q):
    assert not (P.of(p)-q).terms


def symbolic_checks():
    r, R, f, x, y = [P({tuple(int(i == j) for i in range(5)): 1})
                     for j in range(5)]
    same((r*x-y)**2*(r*x+y), r**3*x**3+y**3-r**2*x**2*y-r*x*y**2)
    # Warm half-diagonal centering, multiplied by 8(1+r^3).
    sw_num = 9*(1+r**3-r**2-r)-4*(1+r**3)*f
    centered_num = (18*(r**3*x**3+y**3-r**2*x**2*y-r*x*y**2)
                    -8*(1+r**3)*f*x**3-sw_num*(x**3+y**3))
    coeffs = [9*(r**3+r**2+r-1)-4*(1+r**3)*f,
              9*(r**3-r**2+r-1)-4*(1+r**3)*f,
              9*(r**3-r**2-r-1)-4*(1+r**3)*f]
    same(centered_num, (x-y)*(coeffs[0]*x**2+coeffs[1]*x*y+coeffs[2]*y**2))
    # A = -Rw(1,r), same common denominator.
    attained = -(1-r)*(coeffs[0]+coeffs[1]*r+coeffs[2]*r**2)
    A_num = 9*(1+r**3)*(r-1)**2*(r+1)-4*(1+r**3)*f*(r**3-1)
    same(attained, A_num)
    # Cold factorization, multiplied by D=4(R+1)(R^4+R^2+1).
    same((R+1)*(R**4+R**2+1), (1+R**3)*(R**2+R+1))
    gamma_D = 9*(R**2+R+1)
    fc_D = 9*(R**2-1)*(1+R**3)
    sc_D = gamma_D*(1+R**3-R**2-R)-fc_D
    cold_num = (gamma_D*(R**3*x**3+y**3-R**2*x**2*y-R*x*y**2)
                -fc_D*x**3-sc_D*(x**3+y**3)/2)
    same(cold_num, (x-y)*(R*x-y)*(9*R**2*(R+2)*x+9*R*(2*R+1)*y))
    # Thermal constant identities used for the exact dual constant.
    same(9*(R**2-1)*(R**3-1),
         9*(1+R**3-R**2-R)*(R**2+R+1))
    # Warm constant identity after cancelling 1+r^3.
    same(9*(1+r**3-r**2-r)-4*f*(1+r**3)+8*f,
         9*(r-1)**2*(r+1)-4*f*(r**3-1))
    # Cold residual, with a=(R+2)/(2R+1); clear R and 2R+1.
    a_num, a_den = R+2, 2*R+1
    lhs = (R*r-1)*(a_num+a_den*r)-2*(R-r)*(a_num*r+a_den)
    rhs = R*(a_den*r**2-a_num*r-2*a_den)+(2*a_num*r**2+a_den*r-a_num)
    same(lhs, rhs)


def car_checks():
    """Literal signed matrices in the reference order (11,01,10,00)."""
    def mm(A, B):
        return [[sum(A[i][k]*B[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    def tr(A):
        return [list(col) for col in zip(*A)]
    def add(A, B):
        return [[A[i][j]+B[i][j] for j in range(4)] for i in range(4)]
    Jw = [[0]*4 for _ in range(4)]
    Jc = [[0]*4 for _ in range(4)]
    Jw[1][0] = Jw[3][2] = 1
    Jc[2][0], Jc[3][1] = -1, 1
    zero = [[0]*4 for _ in range(4)]
    unit = [[int(i == j) for j in range(4)] for i in range(4)]
    for J in (Jw, Jc):
        assert mm(J, J) == zero
        assert add(mm(J, tr(J)), mm(tr(J), J)) == unit
    assert add(mm(Jw, Jc), mm(Jc, Jw)) == zero
    assert add(mm(Jw, tr(Jc)), mm(tr(Jc), Jw)) == zero
    return True


def evaluate_cell(r, R):
    fc = F(9, 4)*(R**2-1)/(R**2+R+1)
    fw = fc*log_interval(r)/log_interval(R, cold=True)
    gamma = F(9, 4)/(1+r**3)
    m = fw/gamma
    c0 = (r**3+r**2+r-1-m)/2
    c1 = (r**3-r**2+r-1-m)/2
    c2 = (r**3-r**2-r-1-m)/2
    tau = r/R
    A = F(9, 8)*(r-1)**2*(r+1)-fw*(r**3-1)/2
    d = 9*R**2*(R+2)/(4*(R+1)*(R**4+R**2+1))
    e = 9*R*(2*R+1)/(4*(R+1)*(R**4+R**2+1))
    p = (r-1)*(R-r)*(d+e*r)
    h = (1-r/R)*(r-1)*(d*r/R+e)
    a = (R+2)/(2*R+1)
    bracket = r**2-a*r-2+(2*a*r**2+r-a)/R
    cold02 = (r-r/R)*(R*r-r/R)*(d*r+e*r/R)
    return {
        "warm_c0": c0,
        "warm_c1": c1,
        "warm_forward_Q1": c0+c1+c2,
        "warm_reversed_minus_Qtau": -(c0*tau**2+c1*tau+c2),
        "d4": A-p-64*h,
        "A_minus_p": A-p,
        "d5": (A-p)/R**3,
        "cold_bracket": bracket,
        "cold30_residual": (r-1)*e*bracket,
        "cold02": cold02,
        "p": p,
        "h": h,
    }


def point_checks():
    # Independent reconstruction of all costs, centered costs, and dual at (2,16).
    r, R = F(2), F(16)
    roots = [r, F(1), r/R, 1/R]
    T = sum(x**3 for x in roots)
    fw, fc = F(765, 1456), F(765, 364)
    K = fw*(1+R**-3)+fc*(r**3+1)*R**-3
    assert T == F(36873, 4096) and K == F(3161745, 5963776)
    G, centered = [], []
    for t, f in ((r, fw), (R, fc)):
        gamma = F(9, 4)/(1+t**3)
        M = [[gamma*(t*x-y)**2*(t*x+y)-f*x**3 for y in roots] for x in roots]
        Q = [[M[i][j]-(M[i][i]+M[j][j])/2 for j in range(4)] for i in range(4)]
        for i, j in product(range(4), repeat=2):
            x, y = roots[i], roots[j]
            energy = gamma*(t**3*x**3+y**3-t**2*x*x*y-t*x*y*y)
            assert energy-f*x**3 == M[i][j]
        G.append(M)
        centered.append(Q)
    w, c = centered
    A, p, h, u = -w[1][0], -c[1][0], -c[2][1], c[3][0]
    B, q = A/R**3, p/R**3
    d4, d5 = A-p-64*h, B-q
    assert (A, p, h, u, d4, d5) == (
        F(639,416), F(8496,53261), F(207,106522), F(279,53261),
        F(2134143,1704352), F(2346111,6981025792))
    assert K+sum(G[a][i][i]/2 for a in range(2) for i in range(4)) == A+B
    S = [[row[:] for row in M] for M in centered]
    S[0][1][0] += p+64*h+d4
    S[0][3][2] += q+d5
    S[1][1][0] += p
    S[1][3][2] += q
    S[1][2][1] += h
    S[1][3][0] -= 2*h
    assert all(v >= 0 for M in S for row in M for v in row)
    assert u-2*h == F(72,53261)
    assert p+q+64*h+d4+d5 == A+B
    return {"A": str(A), "d4": str(d4), "d5": str(d5),
            "cold30_residual": str(u-2*h), "cold02": str(c[0][2])}


def main():
    symbolic_checks()
    assert car_checks()
    point = point_checks()
    # Independent, whole-box analytic cold-residual sign checks.
    assert F(361,100)-F(17,31)*F(21,10)-2 == F(1421,3100) > 0
    assert 2*F(19,35)*F(361,100)+F(19,10)-F(17,31) == F(142977,27125) > 0
    # The 12-term log tails, also checked using rational arithmetic.
    def tail(z):
        return 2*z**25/(25*(1-z*z))
    assert tail(F(11,31)) < F(1,10**11)
    assert 4*tail(F(1,3))+tail(F(1,31)) < F(1,10**11)
    # A fixed bounded grid, including all cell and outer boundaries.
    nr, nR = 64, 8
    lows = {}
    for i, j in product(range(nr), range(nR)):
        r = I(F(19,10)+F(i,5*nr), F(19,10)+F(i+1,5*nr))
        R = I(F(15)+F(2*j,nR), F(15)+F(2*(j+1),nR))
        vals = evaluate_cell(r, R)
        for name, val in vals.items():
            assert val.lo > 0, (i, j, name, str(val.lo))
            lows[name] = min(lows.get(name, val.lo), val.lo)
    # Compress the exact minima downwards to readable six-place rationals.
    bounds = {k: F((v*10**6).__floor__(), 10**6) for k,v in lows.items()}
    assert all(v > 0 for v in bounds.values())
    uniform = {"d4": F(4,5), "d5": F(1,5000),
               "cold30_residual": F(1,1500), "cold02": F(4,5)}
    assert all(lows[k] > v for k,v in uniform.items())
    print(json.dumps({"status": "PASS", "arithmetic": "Fraction; no floating point",
                      "box": {"r": ["19/10", "21/10"], "R": ["15", "17"]},
                      "cells": nr*nR, "atanh_terms": NLOG,
                      "grid": [nr, nR],
                      "uniform_deficit_coefficients": {k: str(v) for k,v in uniform.items()},
                      "certified_lower_bounds": {k: str(v) for k,v in sorted(bounds.items())},
                      "base_point": point}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
