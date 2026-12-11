"""Standard-library directed rational replay, independent of Arb/spectral exp.

All endpoints are fractions on a 256-bit dyadic grid. Every arithmetic
operation rounds outwards. log(P) uses a matrix Mercator series and exp(G)
a matrix Taylor series, with explicit operator/row-norm remainder bounds.
This certifies two fixtures, not the general analytic assertions.
"""
from fractions import Fraction as Q
from math import isqrt, factorial
import json

GRID = 1 << 256


class I:
    def __init__(self, lo=0, hi=None):
        if isinstance(lo, I):
            self.lo, self.hi = lo.lo, lo.hi
            return
        lo, hi = Q(lo), Q(lo if hi is None else hi)
        self.lo = Q((lo * GRID).__floor__(), GRID)
        self.hi = Q((hi * GRID).__ceil__(), GRID)

    def __add__(self, other):
        other = I(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -I(other)

    def __rsub__(self, other):
        return I(other) + -self

    def __mul__(self, other):
        other = I(other)
        products = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return I(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = I(other)
        assert not other.lo <= 0 <= other.hi
        return self * I(1/other.hi, 1/other.lo)

    def __pow__(self, n):
        assert n >= 0
        ans, x = I(1), self
        while n:
            if n & 1:
                ans = ans*x
            x, n = x*x, n//2
        return ans

    def sqrt(self):
        assert self.lo >= 0
        def floor_root(x):
            return Q(isqrt((x.numerator * GRID**2)//x.denominator), GRID)
        return I(floor_root(self.lo), floor_root(self.hi) + Q(1, GRID))

    def log(self):
        assert self.lo > 0
        return I(logq(self.lo).lo, logq(self.hi).hi)

    def report(self):
        # Exact machine-readable rational enclosure, plus a display midpoint.
        return {"lo": str(self.lo), "hi": str(self.hi),
                "midpoint": float((self.lo+self.hi)/2),
                "width_upper": float(self.hi-self.lo)}


def log_unit(x):
    assert 1 <= x <= 2
    z = (I(x)-1)/(I(x)+1)
    z2, term, total = z*z, z, I(0)
    n = 100
    for j in range(n):
        total = total + term/(2*j+1)
        term = term*z2
    tail = (2*term/((2*n+1)*(1-z2))).hi
    return 2*total + I(0, tail)


LOG2 = log_unit(Q(2))


def logq(x):
    k = 0
    while x < 1:
        x, k = 2*x, k-1
    while x > 2:
        x, k = x/2, k+1
    return log_unit(x) + k*LOG2


def eye():
    return [[I(i == j) for j in range(2)] for i in range(2)]


def add(a, b):
    return [[a[i][j]+b[i][j] for j in range(2)] for i in range(2)]


def scale(a, x):
    return [[a[i][j]*x for j in range(2)] for i in range(2)]


def mul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def transpose(a):
    return [[a[j][i] for j in range(2)] for i in range(2)]


def trace(a):
    return a[0][0]+a[1][1]


def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def matrix_log_p(p, z):
    # Group the even/odd Mercator terms using the exact identity X^2=r2 I.
    # This avoids interval wrapping from repeated nonpositive matrix powers.
    q = 1-p
    determinant = p*q-z*z
    assert determinant > 0
    r2 = I(1-4*determinant)
    assert r2.hi < Q(99,100)
    x = [[I(2*p-1), I(2*z)], [I(2*z), I(2*q-1)]]
    term, coefficient, n = I(1), I(0), 12000
    for k in range(n):
        coefficient = coefficient + term/(2*k+1)
        term = term*r2
    tail = (term/((2*n+1)*(1-r2))).hi
    coefficient = coefficient + I(0,tail)
    return add(scale(eye(), I(determinant).log()/2), scale(x,coefficient))


def matrix_exp(a):
    radius = max(sum(max(abs(x.lo), abs(x.hi)) for x in row) for row in a)
    assert radius < 16
    term, total, n = eye(), eye(), 220
    for k in range(1, n+1):
        term = scale(mul(term, a), Q(1, k))
        total = add(total, term)
    tail = radius**(n+1)/factorial(n+1)/(1-radius/(n+2))
    return [[total[i][j]+I(-tail, tail) for j in range(2)] for i in range(2)]


def fixture(bright, schur, bridge2, signs, p, z):
    logp, mass, affinity, y_mass, scalar_z = matrix_log_p(p,z), I(0), I(0), I(0), I(0)
    for a, s, u2, sign in zip(bright, schur, bridge2, signs):
        h = [[I(a).sqrt(), I(0)], [sign*I(u2).sqrt(), I(s).sqrt()]]
        pm = [[I(p), I(z)], [I(z), I(1-p)]]
        y = mul(mul(transpose(h),pm),h)
        g = [row[:] for row in logp]
        g[0][0] = g[0][0]+I(a).log()
        g[1][1] = g[1][1]+I(s).log()
        omega = matrix_exp(g)
        mass = mass+trace(omega)
        affinity = affinity+(trace(mul(omega,y))+2*(det(omega)*det(y)).sqrt()).sqrt()
        y_mass = y_mass+trace(y)
        cost = p*I(a).log()+(1-p)*I(s).log()
        scalar_z = scalar_z+matrix_exp([[cost,I(0)],[I(0),cost]])[0][0]
    assert y_mass.lo <= 1 <= y_mass.hi
    assert mass.hi-mass.lo < Q(1,10**40)
    assert affinity.hi-affinity.lo < Q(1,10**40)
    return {"mass":mass,"unnormalized_root_fidelity":affinity,"gap":mass-affinity,
            "return_mass":y_mass,"optimal_diagonal_product_loss":-scalar_z.log()}


def main():
    first = fixture([Q(21,25),Q(4,25)],[Q(1,50),Q(12,25)],
                    [Q(2,25),Q(21,50)],[1,-1],Q(1,5),Q(19,50))
    assert Q(494,1000)<first['mass'].lo<first['mass'].hi<Q(496,1000)
    assert Q(465,1000)<first['unnormalized_root_fidelity'].lo<first['unnormalized_root_fidelity'].hi<Q(467,1000)
    assert first['gap'].lo>Q(28,1000)
    second = fixture([Q(1,4),Q(3,4)],[Q(84,125),Q(7,250)],
                     [Q(9,40),Q(3,40)],[-1,1],Q(1,10),Q(147,500))
    assert second['gap'].lo>Q(43,1000)
    assert Q(434,1000)<second['optimal_diagonal_product_loss'].lo<second['optimal_diagonal_product_loss'].hi<Q(435,1000)
    print(json.dumps({name:{k:v.report() for k,v in value.items()}
                      for name,value in [('first',first),('low_loss',second)]},indent=2))


if __name__=='__main__':
    main()
