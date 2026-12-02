"""Fraction replay for the uniform cuts and the Gibbs-pinch obstruction."""
from fractions import Fraction as Q


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = self.lo if hi is None else Q(hi)
        assert self.lo <= self.hi

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, other):
        other = as_interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-as_interval(other))

    def __rsub__(self, other):
        return as_interval(other) + (-self)

    def __mul__(self, other):
        other = as_interval(other)
        products = [a * b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_interval(other)
        assert other.lo > 0
        return self * Interval(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return as_interval(other) / self


def as_interval(x):
    return x if isinstance(x, Interval) else Interval(x)


def root(x, n):
    x = as_interval(x)

    def bounds(y):
        assert y >= 0
        lo, hi = Q(0), max(Q(1), y)
        for _ in range(48):
            mid = (lo + hi) / 2
            if mid**n <= y:
                lo = mid
            else:
                hi = mid
        return lo, hi

    return Interval(bounds(x.lo)[0], bounds(x.hi)[1])


def unit_log(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    n = 18
    s = 2 * sum(z**(2*j + 1) / (2*j + 1) for j in range(n))
    return Interval(s, s + 2*z**(2*n + 1) / ((2*n + 1)*(1-z*z)))


LOG2 = unit_log(Q(2))


def log(x):
    x = as_interval(x)

    def bounds(y):
        assert y > 0
        shift = 0
        while y < 1:
            y *= 2
            shift -= 1
        while y > 2:
            y /= 2
            shift += 1
        return unit_log(y) + shift * LOG2

    return Interval(bounds(x.lo).lo, bounds(x.hi).hi)


def phi(x):
    return x * log(x)


def gamma(t):
    return Q(9, 4 * (1 + t**3))


def alpha(t):
    return Q(3, 4) * (t*t - 1) / (t*t + t + 1) / log(t)


def check_constants_and_small_cut():
    assert LOG2.lo > Q(56, 81) and LOG2.hi < Q(25, 36)
    assert (Q(85, 91) * 16 / (12*Q(25, 36))) > Q(179, 100)
    assert Q(4, 9) * alpha(16).hi * Q(4097, 4096) < Q(113, 1000)
    a, mu, y = Q(2, 5), Q(113, 1000), Q(33, 100)
    coeff = 1 + root(a, 3)
    y_root = root(y, 3)
    entropy = -phi(y/a) - phi(1-y/a)
    value = 1 - mu - coeff*y_root + Q(85, 91)*y + mu*(-y*log(a)-a*entropy)
    slope = -coeff/(3*y_root*y_root) + Q(85, 91) + mu*log(y/(a*(a-y)))
    assert (-a*log(a)).hi < 1
    assert min((value-y*slope).lo, (value+(a-y)*slope).lo) > Q(7, 1000)


def tangent(lower, upper, depth, coefficient):
    b = 1-lower
    p = (1+depth/lower)*(b*b+lower*depth)
    p_root = root(p, 3)
    jensen = 0
    derivative = 0
    terms = ((1, upper, Q(1, 3)), (2, b, -Q(1, 3)), (lower, b*b, upper/3))
    for weight, offset, rate in terms:
        denominator = offset+rate*depth
        jensen += weight*depth*depth/denominator
        derivative += weight*depth*(2*offset+rate*depth)/(denominator*denominator)
    value = Q(17, 16) - coefficient*p_root + Q(179, 200)*jensen
    slope = -coefficient*(b*b/lower+lower+2*depth)/(3*p_root*p_root)
    slope += Q(179, 200)*derivative
    return value, slope


def check_large_cut():
    for lower, upper, depth in (
        (Q(91, 500), Q(37, 200), Q(223, 2000)),
        (Q(37, 200), Q(1, 5), Q(227, 2000)),
    ):
        coeff = 1 + root((1-lower)/lower, 3)/16
        value, slope = tangent(lower, upper, depth, coeff)
        assert min((value-depth*slope).lo, (value+(1-lower-depth)*slope).lo) > Q(1, 1000)


def check_bulk():
    q_root = root(Q(1, 500), 3)
    assert (q_root*q_root+q_root/16).hi < Q(27, 1000)
    # Each occupation cell uses a supporting line for the whole depth interval.
    for k in range(2, 200):
        lower, upper = Q(k, 1000), Q(k+1, 1000)
        coeff = 1 + root((1-lower)/lower, 3)/16
        left, right = Q(0), 1-lower
        for _ in range(15):
            depth = (left+right)/2
            value, slope = tangent(lower, upper, depth, coeff)
            floor = min((value-depth*slope).lo, (value+(1-lower-depth)*slope).lo, 0)
            if upper*floor > -Q(27, 1000):
                break
            if slope.hi < 0:
                left = depth
            elif slope.lo > 0:
                right = depth
            else:
                raise AssertionError((k, depth))
        else:
            raise AssertionError(k)


def diagonal_energy(t, u):
    x = t*root(u, 3)
    y = root(1-u, 3)
    return gamma(t)*(x-y)*(x-y)*(x+y)


def check_warm_cuts():
    assert (1-alpha(16)/alpha(Q(9, 4))).lo > Q(11, 25)
    assert 1 - Q(255, 1456)/Q(15, 56) == Q(9, 26)
    floor = Q(243, 64000) + Q(1, 2000)
    assert (Q(11, 25)*diagonal_energy(2, Q(4, 25))).lo > floor
    assert (Q(9, 26)*diagonal_energy(Q(9, 4), Q(4, 25))).lo > floor
    assert (Q(9, 26)*diagonal_energy(4, Q(1, 500))).lo > floor
    assert 1 - Q(255, 1456)/Q(9, 28) == Q(71, 156)
    assert (Q(71, 156)*diagonal_energy(2, Q(1, 14))).lo > floor


def check_benchmark():
    # The cold pinch is exactly Gibbs. Only the (00,11) coherence is added.
    n = 9*4097
    p, b, c, d = [Q(x, n) for x in (1, 8, 4096, 32768)]
    z = Q(64, n)
    q, w = p+b, p+c
    assert p*d > z*z and p+b+c+d == 1
    assert Q(9, 204800) < q < Q(1, 5) and Q(1, 32) < w < Q(1, 5)
    assert Q(2, 5*16**3) < q < Q(91, 500) and Q(1, 14) < w < Q(4, 25)
    gap = root((p-d)**2+4*z*z, 2)
    low, high = (p+d-gap)/2, (p+d+gap)/2
    low_root, high_root = root(low, 3), root(high, 3)

    def diagonal_of_power(low_power, high_power, basis_entry):
        return low_power+(basis_entry-low)*(high_power-low_power)/gap

    p1 = diagonal_of_power(low_root, high_root, p)
    d1 = diagonal_of_power(low_root, high_root, d)
    p2 = diagonal_of_power(low_root*low_root, high_root*high_root, p)
    d2 = diagonal_of_power(low_root*low_root, high_root*high_root, d)
    b1, c1 = root(b, 3), root(c, 3)
    b2, c2 = b1*b1, c1*c1

    def energy(t, occupation, m1, m2):
        return gamma(t)*(t**3*occupation+1-occupation-t*t*m1-t*m2)

    cold = energy(16, q, p2*c1+b2*d1, p1*c2+b1*d2)
    cold -= alpha(16)*(phi(low)+phi(high)-phi(p)-phi(d))
    warm = energy(2, w, p2*b1+c2*d1, p1*b2+c1*d2)
    assert -Q(14, 10**7) < cold.lo and cold.hi < -Q(13, 10**7)
    assert Q(75, 10**7) < warm.lo and warm.hi < Q(77, 10**7)
    assert (cold+warm).lo > Q(6, 10**6)
    assert Q(7, 1000)*gamma(16) > Q(38, 10**7)
    assert q == Q(1, 4097)
    assert Q(91, 500)*gamma(16)*16**2/1000 > Q(25, 10**6)


if __name__ == "__main__":
    check_constants_and_small_cut()
    check_large_cut()
    check_bulk()
    check_warm_cuts()
    check_benchmark()
    print("PASS: both uniform cold cuts, 198 bulk cells, warm cuts, and Gibbs-pinch obstruction")
