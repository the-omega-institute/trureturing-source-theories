#!/usr/bin/env python3
"""Fresh exact enclosures for the extension; no author imports or floats.

This supplements the analytic audit. Finite calculations do not prove an
all-stopping-rule statement. All writes belong to the surrounding audit.
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt
import json

SCALE = 10**60


class Box:
    def __init__(self, lo, hi=None):
        lo, hi = F(lo), F(lo if hi is None else hi)
        self.lo = F((lo * SCALE).__floor__(), SCALE)
        self.hi = F((hi * SCALE).__ceil__(), SCALE)
        assert self.lo <= self.hi

    @staticmethod
    def of(x):
        return x if isinstance(x, Box) else Box(x)

    def __add__(self, x):
        x = self.of(x)
        return Box(self.lo + x.lo, self.hi + x.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, x):
        return self + -self.of(x)

    def __rsub__(self, x):
        return self.of(x) - self

    def __mul__(self, x):
        x = self.of(x)
        products = [a*b for a in (self.lo, self.hi) for b in (x.lo, x.hi)]
        return Box(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = self.of(x)
        assert x.lo > 0
        return self * Box(1/x.hi, 1/x.lo)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        result = Box(1)
        for _ in range(n):
            result = result * self
        return result

    def sqrt(self):
        assert self.lo >= 0
        # Every endpoint is a multiple of 1/SCALE.
        low = isqrt(int(self.lo*SCALE) * SCALE)
        high = isqrt(int(self.hi*SCALE) * SCALE)
        if F(high, SCALE)**2 < self.hi:
            high += 1
        return Box(F(low, SCALE), F(high, SCALE))


def atan_bracket(q, n):
    v = sum((F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n)), F(0))
    w = v + F((-1)**n, (2*n+1)*q**(2*n+1))
    return Box(min(v, w), max(v, w))


PI = 16*atan_bracket(5, 100) - 4*atan_bracket(239, 40)
SQ2 = Box(2).sqrt()
L = 1 + SQ2
LOG2 = Box(2*sum((F(1, (2*j+1)*3**(2*j+1)) for j in range(100)), F(0)))
LOG2 = LOG2 + Box(0, F(2, 201*3**201)/(1-F(1, 9)))


def cosine(x):
    assert 0 <= x.lo <= x.hi < 8
    square = x*x
    term = total = Box(1)
    for j in range(1, 101):
        term = term*square/((2*j-1)*(2*j))
        total = total + ((-1)**j)*term
    # Degree 200 Taylor polynomial; valid on the whole input interval.
    error = F(8**201, factorial(201))
    return total + Box(-error, error)


def expminus(x):
    assert 0 < x.lo < x.hi < 1
    term = total = Box(1)
    for j in range(1, 101):
        term = term*x/j
        total = total + ((-1)**j)*term
    error = x.hi**101/factorial(101)
    return total + Box(-error, error)


def series_bound(r, s, count, upper):
    assert r > s > 0
    t = (s/r)**2
    terms, power = Box(1), Box(1)
    for j in range(1, count+1):
        power = power*t
        coeff = F(comb(2*j-2, j-1)*comb(2*j, j),
                  4**(2*j-1)*(2*j)*(2*j-1))
        assert 0 < coeff <= 1
        terms = terms + coeff*power
    if upper:
        terms = terms + Box(0, t**(count+1)/(1-t))
        return (r*terms/PI).hi
    return (r*terms/PI).lo


K = 8*LOG2/(4*PI**2*L**3)
h = 4*F(327, 100)*SQ2/L**2
hh = F(5, 2)*h
u = expminus(16*LOG2/L**3)
v = u**5
assert (F(9, 10)*h).hi < PI.lo
assert (F(9, 10)*hh).lo > 2*PI.hi
assert hh.hi < 3*PI.lo
assert (F(99, 100)*h).lo > PI.hi
assert h.hi < 2*PI.lo


def magnitude(attenuation, phase):
    return (1+attenuation**2-2*attenuation*cosine(phase)).sqrt()


envelopes = [
    series_bound(magnitude(u, F(9, 10)*h).hi, (1+v).hi, 60, True),
    series_bound((1+u).hi, magnitude(v, F(99, 100)*hh).hi, 60, True),
]
for i in range(9900, 10000):
    envelopes.append(series_bound(magnitude(u, F(i, 10000)*h).hi,
                                  magnitude(v, F(i+1, 10000)*hh).hi,
                                  60, True))
assert len(envelopes) == 102
assert max(envelopes) < F(519758, 10**6)
passive = series_bound(1-v.hi, 1-u.hi, 12, False)
assert passive > F(3367, 10000)

# Physical realization and all perturbation/chance constants, independently.
delta, epsilon = F(1, 10**9), F(1, 10**16)
eiglo = ((1+Box(1)/L**2)/L**3).lo
assert eiglo > F(8, 100) and K.hi < F(11, 1000)
assert (8*LOG2-4).hi < F(8, 5)
assert F(99, 100)*eiglo-F(8, 5)*K.hi > F(6, 100)
assert F(99, 100)*eiglo-K.hi > F(6, 100)
C = 4*PI**2*SQ2
assert 55 < C.lo < C.hi < 60
assert 1-delta > F(99, 100)
assert 1/(1-61*delta) < 2
assert (4*PI**2*K).hi < F(2, 5)
assert (8*LOG2/L**3).hi < F(175, 432)
assert (Box(F(327, 100)**2)/(4*L*LOG2)).hi < F(106929, 64000)
assert 2*PI.lo**2*(F(99, 100)*(L**5+Box(1)/L**5).lo-K.hi) > 20
assert sum((C.lo**n/factorial(n) for n in range(200)), F(0)) > 10**24
assert 3**6 < 1024
Ahi = F(1, 10**24)
assert F(10*(1+1024**2), 4)*Ahi < epsilon
t = F(1, 100)
theta = 1+2*t+2*t**4/(1-t)
assert theta**2-1-4*t < 10*t*t
assert 2*2048*Ahi < F(1, 100)
assert 2400*2048**2*Ahi < 1
assert 4*120+1 < 500
bracket = 1-4*F(175, 432)*(F(106929, 64000)+2)/6
assert bracket == F(14377, 1658880) > F(1, 128)
assert F(1, 2**32)/(1-F(1, 16)) < F(1, 128)
assert F(8, 3)*F(1, 2**80)/(1-F(1, 2**80)) < F(1, 10**20)

D = F(519758, 10**6)+epsilon+250*delta
G = F(519850, 10**6)-epsilon-250*delta
P = F(3367, 10000)-epsilon-250*delta
tmin = F(2499, 2500)*(1-F(2, 10**20))
margin = tmin*G+(1-tmin)*P-D
assert G > D > P > 0 and 0 < tmin < 1
assert margin == F(45599999999499990846163, 2500000000000000000000000000)
assert margin > F(1, 60000)
assert (D-P)/(G-P) < tmin

# Exact polynomial identities in Q(sqrt(2)) establish the entire lattice,
# rather than checking a finite lattice box.
def plus(x, y):
    return (x[0]+y[0], x[1]+y[1])


def times(x, y):
    return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def scaled(a, x):
    return (a*x[0], a*x[1])


ell, invell = (F(1), F(1)), (F(-1), F(1))
assert times(ell, invell) == (1, 0)
# z=a+d/L and z'=a-dL. Coefficients of a^2, ad, d^2 in
# L z^2+L^-1 z'^2 are respectively 2sqrt(2), 0, 2sqrt(2).
assert plus(ell, invell) == (0, 2)
assert plus(scaled(2, times(ell, invell)),
            scaled(-2, times(invell, ell))) == (0, 0)
assert plus(times(ell, times(invell, invell)),
            times(invell, times(ell, ell))) == (0, 2)
assert 1*(-5)-(-2)*2 == -1
# mn=2a^2-9ad+10d^2, and |ad|<=(a^2+d^2)/2.
assert 2+F(9, 2) <= 15 and 10+F(9, 2) <= 15

result = {
    'method': 'fresh decimal-grid rational directed intervals; no author imports',
    'envelopes': len(envelopes),
    'independent_envelope_max_upper': str(max(envelopes)),
    'envelope_slack': str(F(519758, 10**6)-max(envelopes)),
    'passive_lower': str(passive),
    'passive_slack': str(passive-F(3367, 10000)),
    'D': str(D), 'G': str(G), 'P': str(P), 'tmin': str(tmin),
    'uniform_margin': str(margin),
    'margin_above_1_over_60000': str(margin-F(1, 60000)),
    'exact_work_bracket': str(bracket),
    'endpoint_correction': 'Equation (18): use <= for all s, strict < for s != 0',
    'all_checks_passed': True,
}
print(json.dumps(result, indent=2))
