"""Independent 40-decimal outward rationals and automatic q differentiation.

No author interval, logarithm, residual, signed-formula or derivative code is
called here.  Used for exact endpoint/interior spots, not as a full validator.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

S = 10**40


class H:
    def __init__(self, a, b=None):
        a, b = Q(a), Q(a if b is None else b)
        self.lo = Q(a.numerator*S//a.denominator, S)
        self.hi = Q(-((-b.numerator*S)//b.denominator), S)
        assert self.lo <= self.hi

    @staticmethod
    def lift(x):
        return x if isinstance(x, H) else H(x)

    def __add__(self, y):
        if not isinstance(y, (H,int,Q)):
            return NotImplemented
        y = H.lift(y)
        return H(self.lo+y.lo, self.hi+y.hi)
    __radd__ = __add__

    def __neg__(self):
        return H(-self.hi, -self.lo)

    def __sub__(self, y):
        if not isinstance(y, (H,int,Q)):
            return NotImplemented
        return self + -H.lift(y)

    def __rsub__(self, y):
        return H.lift(y) + -self

    def __mul__(self, y):
        if not isinstance(y, (H,int,Q)):
            return NotImplemented
        y = H.lift(y)
        p = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return H(min(p), max(p))
    __rmul__ = __mul__

    def __truediv__(self, y):
        y = H.lift(y)
        assert y.lo > 0 or y.hi < 0
        return self*H(1/y.hi, 1/y.lo)

    def __rtruediv__(self, y):
        return H.lift(y)/self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        if n == 2:
            return H(0 if self.lo <= 0 <= self.hi else min(self.lo**2,self.hi**2),
                     max(self.lo**2,self.hi**2))
        z = H(1)
        for _ in range(n):
            z = z*self
        return z

    def sqrt(self):
        assert self.lo >= 0
        a = isqrt(self.lo.numerator*S*S//self.lo.denominator)
        b = isqrt(self.hi.numerator*S*S//self.hi.denominator)
        return H(Q(a,S), Q(b+(Q(b,S)**2 < self.hi),S))

    def cbrt(self):
        assert self.lo >= 0
        def floor_root(x):
            lo, hi = 0, S
            while Q(hi,S)**3 < x:
                hi *= 2
            while lo < hi:
                m = (lo+hi+1)//2
                if Q(m,S)**3 <= x:
                    lo = m
                else:
                    hi = m-1
            return lo
        a, b = floor_root(self.lo), floor_root(self.hi)
        return H(Q(a,S),Q(b+(Q(b,S)**3 < self.hi),S))

    def cap(self, y):
        y = H.lift(y)
        return H(min(self.lo,y.lo), min(self.hi,y.hi))

    def log(self):
        assert self.lo > 0
        return H(log_point(self.lo).lo, log_point(self.hi).hi)

    def show(self):
        return [str(self.lo),str(self.hi)]


def reduced_log(x):
    assert 1 <= x <= 2
    z = H((x-1)/(x+1))
    square, power, total = z*z, z, H(0)
    for j in range(64):
        total += 2*power/(2*j+1)
        power *= square
    remainder = 2*power/(129*(1-square))
    return H(total.lo, total.hi+remainder.hi)


LOG2 = reduced_log(Q(2))


@lru_cache(maxsize=4096)
def log_point(x):
    j = 0
    while x >= 2:
        x /= 2
        j += 1
    while x < 1:
        x *= 2
        j -= 1
    return reduced_log(x)+j*LOG2


@lru_cache(maxsize=4096)
def hp(x):
    if x == 0 or x == 1:
        return H(0)
    return -H(x)*log_point(x)-H(1-x)*log_point(1-x)


def entropy(x):
    x = H.lift(x)
    assert 0 <= x.lo <= x.hi <= 1
    a,b = hp(x.lo),hp(x.hi)
    return H(min(a.lo,b.lo), LOG2.hi if x.lo <= Q(1,2) <= x.hi else max(a.hi,b.hi))


class D:
    """Dual intervals: value plus derivative, differentiated by chain rules."""
    def __init__(self, x, dx=0):
        self.x,self.dx = H.lift(x),H.lift(dx)

    @staticmethod
    def lift(x):
        return x if isinstance(x,D) else D(x)

    def __add__(self,y):
        y = D.lift(y)
        return D(self.x+y.x,self.dx+y.dx)
    __radd__ = __add__

    def __neg__(self):
        return D(-self.x,-self.dx)

    def __sub__(self,y):
        return self+-D.lift(y)

    def __rsub__(self,y):
        return D.lift(y)+-self

    def __mul__(self,y):
        y = D.lift(y)
        return D(self.x*y.x,self.dx*y.x+self.x*y.dx)
    __rmul__ = __mul__

    def __truediv__(self,y):
        y = D.lift(y)
        return D(self.x/y.x,(self.dx*y.x-self.x*y.dx)/(y.x*y.x))

    def __rtruediv__(self,y):
        return D.lift(y)/self

    def __pow__(self,n):
        return D(self.x**n,n*self.x**(n-1)*self.dx)

    def sqrt(self):
        root = self.x.sqrt()
        return D(root,self.dx/(2*root))

    def cap(self,y):
        y = D.lift(y)
        if self.x.hi < y.x.lo:
            dx = self.dx
        elif self.x.lo > y.x.hi:
            dx = y.dx
        else:
            dx = H(min(self.dx.lo,y.dx.lo),max(self.dx.hi,y.dx.hi))
        return D(self.x.cap(y.x),dx)


def recovery(s,v):
    p0,r0 = 1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,r1 = s*v,s*v*(2-v)
    def hell(p,r):
        return (p.sqrt()-r.sqrt())**2+((1-p).sqrt()-(1-r).sqrt())**2
    def kl(p,r):
        assert 0 < p.lo <= p.hi < 1 and 0 < r.lo <= r.hi < 1
        return p*(p/r).log()+(1-p)*((1-p)/(1-r)).log()
    values = [s*(1-s)*v**2*(1-v)**2,
              s*hell(p0,r0)+(1-s)*hell(p1,r1),
              s*kl(p0,r0)+(1-s)*kl(p1,r1)]
    return H(max(x.lo for x in values),max(x.hi for x in values))


def signed_point(sa,va,qa,ka,kb):
    s,v,q = H(sa),H(va),D(qa,1)
    u,eta = s*(1-s)*v,s*(1-(1-s)*v)
    b0 = 1-s-u
    w = H(kb)*u
    t = (b0-w).sqrt()
    delta = eta.sqrt()+w.sqrt()+1-t
    for _ in range(3):
        w = w.cap((H(kb)-2+2*delta**2)*u)
        t = (b0-w).sqrt()
        delta = delta.cap((eta.sqrt()+w.sqrt())/t)
    w = w.cap((H(kb)-2)*u/(1-4*u/b0))
    t = (b0-w).sqrt()
    beta = (t-H(8).sqrt()*w.sqrt())/3
    gap = beta-eta.sqrt()
    dg = (gap**2+4*u).sqrt()
    eps = (2*u/(dg*(dg+gap))).sqrt().cap(s.sqrt()/beta)
    g = eps/(1-eps**2).sqrt()
    m = beta**2-eta
    rootk = ((1-s-m)/m).sqrt()
    tau2 = ((1+H(8).sqrt())/3)**2
    product = (w*(tau2*b0-(2*tau2-2)*w)/2).sqrt()
    d = 2*(product+s/2)*(1/m+1/(1-s-eta-m)).sqrt()
    xi = (q-s)/(1-2*s)
    aa = (xi*(1-xi)).sqrt()
    bb,cc = 1-xi,xi
    f1,f2 = bb+cc*rootk+aa*g,bb*rootk+cc+aa*g
    over = (272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()
            +s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2))
    B = (bb+2*aa*eps+cc*eps**2).cap(1)
    C = (cc+2*aa*eps+bb*eps**2).cap(1)
    L = (aa*(1+eps**2)+eps).cap(1)
    er = eta.cbrt()
    cross = (256*er**2+16*er)*B**2+(256*er+16*er**2)*C**2+272*eta*L**2
    alpha,gamma,theta = H(Q(255,1456))/LOG2,H(Q(9,4*4097)),H(Q(71,156))
    c0 = 1-alpha/gamma*H(Q(4097,4096)).log()
    base = c0-Q(1056,273)*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    correction = alpha*(entropy(s)-s*entropy((1-s)*v)-(1-s)*entropy(s*v)+recovery(s,v))
    return gamma*(base-over-cross)+theta*ka*u+correction
