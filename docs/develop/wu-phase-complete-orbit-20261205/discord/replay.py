"""Exact physical Wu certificate separation using Fraction intervals."""

from fractions import Fraction as Q


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = self.lo if hi is None else Q(hi)
        assert self.lo <= self.hi

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Interval) else Interval(value)

    def __add__(self, other):
        other = self.coerce(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __rsub__(self, other):
        return self.coerce(other) + (-self)

    def __mul__(self, other):
        other = self.coerce(other)
        products = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.coerce(other)
        assert not other.lo <= 0 <= other.hi
        return self * Interval(1/other.hi, 1/other.lo)

    def __rtruediv__(self, other):
        return self.coerce(other) / self


def root_bounds(value, degree):
    value = Interval.coerce(value)
    assert value.lo >= 0

    def bound(x):
        lo, hi = Q(0), max(Q(1),x)
        for _ in range(112):
            mid = (lo+hi)/2
            if mid**degree <= x:
                lo = mid
            else:
                hi = mid
        return lo, hi

    return Interval(bound(value.lo)[0], bound(value.hi)[1])


def near_log(x):
    z = (x-1)/(x+1)
    assert 0 <= z <= Q(1,3)
    total = sum(z**(2*i+1)/Q(2*i+1) for i in range(32))
    tail = z**65 / (65*(1-z*z))
    return Interval(2*total, 2*(total+tail))


log2 = near_log(Q(2))


def scalar_log(x):
    assert x > 0
    if x < 1:
        return -scalar_log(1/x)
    scale = 0
    while x > 2:
        scale += 1
        x /= 2
    return near_log(x)+scale*log2


def log_bounds(x):
    x = Interval.coerce(x)
    return Interval(scalar_log(x.lo).lo, scalar_log(x.hi).hi)


def entropy(masses):
    return sum(-x*log_bounds(x) for x in masses)


def eigs(state):
    a,b,c = state
    radius = root_bounds((a-b)**2+4*c*c,2)
    return ((a+b-radius)/2, (a+b+radius)/2)


def power(state, eigenvalues, numerator):
    low, high = eigenvalues
    low_root, high_root = root_bounds(low,3),root_bounds(high,3)
    if numerator == 2:
        low_root, high_root = low_root*low_root,high_root*high_root
    slope = (high_root-low_root)/(high-low)
    offset = low_root-slope*low
    a,b,c = state
    return (slope*a+offset,slope*b+offset,slope*c)


def trace_product(a,b):
    return a[0]*b[0]+a[1]*b[1]+2*a[2]*b[2]


def verify():
    s,w,c = Q(23,100000),Q(1,9),Q(3,2000)
    states = ((w*s,w*(1-s),8*w*c),((1-w)*s,(1-w)*(1-s),-(1-w)*c))
    ea,eb = [eigs(state) for state in states]
    low_a,high_a = ea
    low_b,high_b = eb
    assert high_b.lo > high_a.hi
    assert high_a.lo > low_b.hi
    assert low_b.lo > low_a.hi
    assert low_a.lo > 0
    r = root_bounds(high_b/high_a,3)
    c_root = root_bounds(low_b/high_a,3)
    ratio = root_bounds(low_a/low_b,3)
    assert Q(49,25)<r.lo<=r.hi<Q(51,25)
    assert Q(7,100)<c_root.lo<=c_root.hi<Q(1,5)
    assert Q(4,25)<ratio.lo<=ratio.hi<Q(41,50)

    a1,a2 = [power(states[0],ea,k) for k in (1,2)]
    b1,b2 = [power(states[1],eb,k) for k in (1,2)]
    warm = (8*w+1-w-4*trace_product(a2,b1)-2*trace_product(a1,b2))/4

    alpha = Q(255,1456)/log2
    gamma = Q(9,4*4097)
    cold_hi,cold_lo = root_bounds(1-s,3),root_bounds(s,3)
    diff = 16*cold_lo-cold_hi
    cold = gamma*diff*diff*(16*cold_lo+cold_hi)
    cold_entropy = s*log_bounds(s*4097)+(1-s)*log_bounds((1-s)*Q(4097,4096))
    cold_delta = cold-alpha*cold_entropy

    eig_loss = entropy((w,1-w))+entropy((s,1-s))-entropy((*ea,*eb))
    old = cold_delta+Q(71,156)*warm-alpha*eig_loss
    new = old+alpha*16*c*c
    assert Q(-2,10**6)<old.lo<=old.hi<Q(-1,10**6)
    assert new.lo>Q(7,10**6)
    z = s-low_a-low_b
    assert Q(17,10**6)<z.lo<=z.hi<Q(19,10**6)
    assert z.lo>Q(1,100)*(s-Q(1,4097))**2
    print("PASS original strict faithful root box and actual surplus in (17,19)e-6")
    print("PASS eigenbasis certificate in (-2,-1)e-6")
    print("PASS equatorial certificate above 7e-6 with the exact Pinsker gain")
    print("diagnostics", *(format(float((x.lo+x.hi)/2),'.12g') for x in (warm,cold_delta,old,new)))


if __name__ == "__main__":
    verify()
