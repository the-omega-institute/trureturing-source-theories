#!/usr/bin/env python3
"""Independent direct spectral-log audit; standard library, outward integers.

Unlike replay.py's resolvent bounds, this evaluates the actual 2x2 matrix
logarithm through its two eigenvalues. All assertions use exact intervals.
Run after python3 -B replay.py, with Python assertions enabled.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

assert __debug__, 'Run with assertions enabled'
BITS = 640
Q = 1 << BITS


def ceildiv(a, b):
    return -((-a) // b)


class I:
    def __init__(self, x=0, hi=None):
        if hi is not None:
            self.lo, self.hi = x, hi
        elif isinstance(x, I):
            self.lo, self.hi = x.lo, x.hi
        else:
            x = F(x)
            self.lo = x.numerator * Q // x.denominator
            self.hi = ceildiv(x.numerator * Q, x.denominator)
        assert self.lo <= self.hi

    def __add__(self, x):
        x = I(x)
        return I(self.lo + x.lo, self.hi + x.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, x):
        return self + (-I(x))

    def __rsub__(self, x):
        return I(x) - self

    def __mul__(self, x):
        x = I(x)
        products = [a*b for a in (self.lo, self.hi)
                    for b in (x.lo, x.hi)]
        return I(min(products)//Q, ceildiv(max(products), Q))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = I(x)
        assert x.lo > 0
        return self * I(Q*Q//x.hi, ceildiv(Q*Q, x.lo))

    def sqrt(self):
        assert self.lo >= 0
        low = isqrt(self.lo*Q)
        high = isqrt(self.hi*Q)
        return I(low, high + (high*high != self.hi*Q))

    def endpoints(self):
        return [str(F(self.lo, Q)), str(F(self.hi, Q))]


def log_point(x):
    """Range reduction, 220 atanh terms and explicit positive tail."""
    x = F(x)
    shift = 0
    while x < 1:
        x *= 2
        shift -= 1
    while x > 2:
        x /= 2
        shift += 1
    z = I((x-1)/(x+1))
    z2 = z*z
    power, total = z, I(0)
    for j in range(220):
        total += power / (2*j+1)
        power *= z2
    # power now encloses z^441; all omitted terms are nonnegative.
    tail = 2*power / (441*(1-z2))
    out = I(2*total.lo, 2*total.hi + tail.hi)
    return out + shift*LOG2 if shift else out


LOG2 = log_point(F(2))


def log_i(x):
    x = I(x)
    assert x.lo > 0
    return I(log_point(F(x.lo, Q)).lo, log_point(F(x.hi, Q)).hi)


def audit(row):
    t = F(row['t'])
    eps = t**4
    exponent = row['exponent']
    mu, nu = 1/(1+t**exponent), t**exponent/(1+t**exponent)
    a, b = F(4, 5), F(1, 5)
    A, B = a*mu, b*nu
    assert a-b == F(3, 5) and a+b == mu+nu == 1
    assert F(row['epsilon']) == eps
    s = nu/(eps*eps*mu)
    assert s == F(row['spectral_ratio_s']) == t**(exponent-8)
    # E=C/u. Product of its eigenvalues is s(1-t^2).
    gap = (I(1-s)*I(1-s)+4*t*t*s).sqrt()
    lp = (1+s+gap)/2
    lm = I(2*s*(1-t*t))/(1+s+gap)
    assert lm.lo > 0
    logp, logm = log_i(lp), log_i(lm)
    contrast = I(1-s)/gap
    log11 = (logp+logm+contrast*(logp-logm))/2
    log22 = (logp+logm-contrast*(logp-logm))/2
    loss = -A*log11+B*(log_i(s)-log22)
    assert loss.lo > 0
    ratio = loss/(t*t*A)
    oldlo, oldhi = map(F, row['delta_ratio'])
    assert F(ratio.lo, Q) <= oldhi and F(ratio.hi, Q) >= oldlo
    assert I(oldlo*(1-t*t)).lo <= ratio.lo
    assert ratio.hi <= I(oldhi/(1-t*t)).hi
    # Reconstruct the square root and sandwich using real amplitudes;
    # phase drops out of these scalar identities.
    h = F(1, 2**row['n'])
    c = (1-h*h)/(1+h*h)
    assert c*c == 1-t*t
    k = t**((exponent-8)//2)
    root_s = k
    denom = 1+s+2*c*root_s
    n00, n11, n01 = 1+c*root_s, s+c*root_s, t*root_s
    Y00 = (A*n00*n00+(B/s)*n01*n01)/denom
    Y11 = (A*n01*n01+(B/s)*n11*n11)/denom
    off = n01*(A*n00+(B/s)*n11)/denom
    assert Y00+Y11 == A+B
    assert (Y00*Y11-off*off) == A*B*(1-t*t)
    diagonal = A-Y00
    assert Y11-B == diagonal
    e2 = 4*(diagonal*diagonal+off*off)
    mismatch2 = 4*(diagonal*diagonal+(t*A-off)**2)
    assert e2/(4*A*A*t*t) == F(row['residual_squared_ratio'])
    assert mismatch2/(t*t*A) == F(row['mismatch_squared_over_t2L'])
    assert e2*Q < 4*loss.lo
    # The actual purification overlap, squared, is rational here.
    overlap2 = (A*n00+(B/root_s)*n11)**2/denom
    w = A+B
    assert e2 <= 4*(w*w-overlap2)
    score = I(e2)/loss
    print('PASS direct spectral log:', exponent, row['n'],
          'loss ratio', float(F(ratio.lo, Q)),
          'finite score', float(F(score.hi, Q)))
    return dict(exponent=exponent, n=row['n'], direct_loss=loss.endpoints(),
                delta_ratio=ratio.endpoints(), actual_score=score.endpoints(),
                root_sandwich_trace_determinant_and_purification='PASS')


if __name__ == '__main__':
    root = Path(__file__).resolve().parent
    certificate = json.loads((root/'replay.json').read_text())
    rows = [audit(row) for row in certificate['rows']]
    (root/'independent-check.json').write_text(json.dumps(
        dict(status='PASS', bits=BITS, log_terms=220, rows=rows), indent=2)+'\n')
    print('PASS: eight direct spectral-log losses; exact finite scores <4;')
    print('independent square roots, trace-zero residuals and purification bounds.')
