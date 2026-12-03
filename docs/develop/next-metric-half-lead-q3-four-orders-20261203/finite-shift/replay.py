#!/opt/homebrew/bin/python3.12
"""Exact algebra and rational interval certificates for proof.txt; no Lean/build.

All kernel certificates use the infinite actual theta product, bounded by
coefficientwise exponential tails. No floating-point decision is made.
"""
import sys
assert sys.version_info >= (3, 12)
from dataclasses import dataclass
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import comb, factorial
import json
import sympy as s


@dataclass(frozen=True)
class I:
    lo: F
    hi: F

    def __init__(self, lo, hi=None):
        object.__setattr__(self, 'lo', F(lo))
        object.__setattr__(self, 'hi', F(lo if hi is None else hi))
        assert self.lo <= self.hi

    @staticmethod
    def cast(v):
        return v if isinstance(v, I) else I(v)

    def __add__(self, v):
        v = self.cast(v)
        return I(self.lo + v.lo, self.hi + v.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, v):
        return self + (-self.cast(v))

    def __rsub__(self, v):
        return self.cast(v) - self

    def __mul__(self, v):
        v = self.cast(v)
        z = [self.lo*v.lo, self.lo*v.hi, self.hi*v.lo, self.hi*v.hi]
        return I(min(z), max(z))

    __rmul__ = __mul__

    def __truediv__(self, v):
        v = self.cast(v)
        assert v.lo > 0 or v.hi < 0
        return self * I(1/v.hi, 1/v.lo)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        if n == 0:
            return I(1)
        if n == 1:
            return self
        if n == 2 and self.lo <= 0 <= self.hi:
            return I(0, max(self.lo**2, self.hi**2))
        return self * self**(n-1)

    def show(self, places=9):
        def out(v, rounding):
            with localcontext() as c:
                c.prec = 70
                z = Decimal(v.numerator)/Decimal(v.denominator)
                return str(z.quantize(Decimal(1).scaleb(-places), rounding=rounding))
        return [out(self.lo, ROUND_FLOOR), out(self.hi, ROUND_CEILING)]


def pd(coeffs, k, w):
    """Exact derivative of a polynomial with ascending rational coefficients."""
    total = F(0)
    for j in range(len(coeffs)-1, k-1, -1):
        total = total*w + coeffs[j]*F(factorial(j),factorial(j-k))
    return total


class Kernel:
    def __init__(self, q, n=28):
        self.q, self.n = F(q), n
        es = [F(1)] + [F(0)]*n
        for j in range(1, n+1):
            z = self.q**(2*j-1)
            lam = 2*z/(1-z)**2  # D=1, exact actual heat factor
            for k in range(j, 0, -1):
                es[k] += lam*es[k-1]
        self.p, self.qpoly = es, es[1:]
        q = self.q
        self.eps = 2*q**(2*n+1)/((1-q)**2*(1-q*q))

    def derivative(self, k, w):
        w = I.cast(w)
        W, e = w.hi, self.eps
        assert w.lo >= 0 and e*W < 1
        r = k+1
        tail = pd(self.p, r, W)*e*W
        tail += sum(F(comb(r,j))*pd(self.p,r-j,W)*e**j
                    for j in range(1,r+1))
        tail /= (k+1)*(1-e*W)
        return I(pd(self.qpoly,k,w.lo), pd(self.qpoly,k,w.hi)+tail)

    def ratios(self, x):
        w = 2-I.cast(x)
        d = {k:self.derivative(k,w) for k in range(1,5)}
        return d[1]/d[2], d[3]/d[2], d[4]/d[2]


checks = []
L, ra, rb, ta, tb = s.symbols('L R_a R_b T_a T_b')
num = -L**2*(tb-ta)+2*L*(tb*ra-ta*rb)-6*(ra-rb)
assert s.expand((3-L*tb)*(L-2*ra)-(3-L*ta)*(L-2*rb)-num) == 0
assert s.expand(num.subs(L,2*ra)-(ra-rb)*(4*ra*ta-6)) == 0
assert s.expand(num.subs(L,2*rb)-(ra-rb)*(4*rb*tb-6)) == 0
checks.append('exact logarithmic derivative numerator and Wronskian factor')

c0,c1,c2,c3 = s.symbols('c0:4')
G = 3*(2*L*c2-2*c1)**2-2*(L*c1-c0)*(6*L*c3-6*c2)
quad = (c2*c2-c1*c3)*L*L+(c0*c3-c1*c2)*L+c1*c1-c0*c2
assert s.expand(G-12*quad) == 0
p1,p2,p3 = s.symbols('p1 p2 p3')
subs = {c0:1,c1:p1,c2:p1*p1-p2,c3:p1**3-3*p1*p2+2*p3}
disc = 4*(c1*c1-c0*c2)*(c2*c2-c1*c3)-(c1*c2-c0*c3)**2
assert s.expand(disc.subs(subs)-4*(p2**3-p3*p3)) == 0
checks.append('strict divided-product cubic inequality algebra')

# Translation of ordinary coefficients becomes the Laguerre differential flow
# after their exponential Borel transform.
z,w = s.symbols('z w')
cc = s.symbols('a0:7')
poly = sum(cc[k]*(z+w)**k for k in range(7))
borel = sum(s.expand(poly).coeff(z,k)*z**k/s.factorial(k) for k in range(7))
assert s.expand(s.diff(borel,w)-z*s.diff(borel,z,2)-s.diff(borel,z)) == 0
checks.append('Borel translation flow identity')

ka, kb = Kernel(F(1,4)), Kernel(F(1,2))
A = F('73.31694')


def values(x):
    x = I.cast(x)
    ra,ta,ua = ka.ratios(x)
    rb,tb,ub = kb.ratios(x)
    ell = A+x
    dr,dt,C = ra-rb,tb-ta,tb*ra-ta*rb
    N = -ell**2*dt+2*ell*C-6*dr
    rax,rbx = ra*ta-1,rb*tb-1
    tax,tbx = ta**2-ua,tb**2-ub
    Nx = (-2*ell*dt-ell**2*(tbx-tax)+2*C
          +2*ell*(tbx*ra+tb*rax-tax*rb-ta*rbx)-6*(rax-rbx))
    return dict(N=N,Nx=Nx,convex_a=ell-2*ra,convex_b=ell-2*rb)


left, right = values(F('.09')), values(F('.11'))
whole = values(I('.09','.11'))
assert left['N'].hi < 0 < right['N'].lo
assert whole['Nx'].lo > 0
assert whole['convex_a'].hi < 0 < whole['convex_b'].lo
checks.append('strict physical Wronskian sign change with unique simple root')

# The curvature signs persist over the full J=(0,1/5).
full = values(I(0,F(1,5)))
assert full['convex_a'].hi < 0 < full['convex_b'].lo
checks.append('opposite nonzero curvatures on the entire physical node interval')

# Explicit new universal theorem endpoints, not sampled sufficiency tests.
low = 2*kb.ratios(F(1,5))[0]-F(1,5)
high = 2*ka.ratios(F(0))[0]
assert low.lo > 16 and low.hi < F('16.049')
assert high.lo > F('512.874') and high.hi < F('512.875')

# A very small certified bracket for the first leading-Wronskian rank failure.
rootlo, roothi = F('.0999981'),F('.0999982')
assert values(rootlo)['N'].hi < 0 < values(roothi)['N'].lo
checks.append('simple order-four osculating rank failure bracket')

print(json.dumps({
    'status':'PASS', 'arithmetic':'exact Fraction intervals; outward decimal display',
    'checks':checks,
    'actual_parameters':{'D':'1','tau':'1','Lambda':'1/5',
                         'a':'1/(4 log 4)','b':'1/(4 log 2)','A':str(A),
                         'q_a':'1/4','q_b':'1/2','factors':ka.n},
    'certified_low_shift_endpoint':low.show(),
    'certified_convex_shift_endpoint':high.show(),
    'N_at_x_009':left['N'].show(), 'N_at_x_011':right['N'].show(),
    'N_derivative_on_009_011':whole['Nx'].show(),
    'curvature_factors_on_J':{k:full[k].show() for k in ['convex_a','convex_b']},
    'unique_root_in_009_011':[str(rootlo),str(roothi)],
    'scope':'Ordinary proof in proof.txt. Criterion failure is not a DC recovery counterexample.'
},indent=2))
