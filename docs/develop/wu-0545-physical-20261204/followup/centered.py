"""Exact centered interval evaluation of the same signed physical floor.

Automatic differentiation encloses a.e. partial derivatives of the exact
real formula, including convex hulls at min/max crossings. It differentiates
neither a physical state nor the fixed-point rounding implementation.
"""
from types import SimpleNamespace
from fractions import Fraction as Q
import certificate as C

B=C.I
ZERO=B(0)


def hull(a,b):
    return B(min(a.lo,b.lo),max(a.hi,b.hi),raw=True)


class D:
    def __init__(self,a,b=None):
        if isinstance(a,D):
            assert b is None
            self.x,self.g=a.x,a.g
        else:
            self.x=a if isinstance(a,B) and b is None else B(a,b)
            self.g=(ZERO,ZERO)

    @staticmethod
    def make(x,g):
        z=D(x)
        z.g=tuple(g)
        return z

    @staticmethod
    def lift(x):
        return x if isinstance(x,D) else D(x)

    @property
    def lo(self): return self.x.lo
    @property
    def hi(self): return self.x.hi

    def __add__(self,y):
        y=D.lift(y)
        return D.make(self.x+y.x,[a+b for a,b in zip(self.g,y.g)])
    __radd__=__add__
    def __neg__(self): return D.make(-self.x,[-z for z in self.g])
    def __sub__(self,y): return self+-D.lift(y)
    def __rsub__(self,y): return D.lift(y)+-self
    def __mul__(self,y):
        y=D.lift(y)
        return D.make(self.x*y.x,[a*y.x+self.x*b for a,b in zip(self.g,y.g)])
    __rmul__=__mul__
    def inv(self):
        return D.make(self.x.inv(),[-z/(self.x**2) for z in self.g])
    def __truediv__(self,y): return self*D.lift(y).inv()
    def __rtruediv__(self,y): return D.lift(y)*self.inv()
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        if n==0: return D(1)
        return D.make(self.x**n,[n*self.x**(n-1)*z for z in self.g])

    def sqrt(self):
        x=self.x.sqrt()
        if x.lo==0:
            assert all(z.lo==z.hi==0 for z in self.g)
            return D(x)
        return D.make(x,[z/(2*x) for z in self.g])

    def cbrt(self):
        x=self.x.cbrt()
        assert x.lo>0
        return D.make(x,[z/(3*x**2) for z in self.g])

    def log(self):
        return D.make(self.x.log(),[z/self.x for z in self.g])

    def cap(self,y):
        y=D.lift(y)
        if self.hi<y.lo: return self
        if y.hi<self.lo: return y
        return D.make(self.x.cap(y.x),[hull(a,b) for a,b in zip(self.g,y.g)])

    def maximum(self,y):
        y=D.lift(y)
        if self.lo>y.hi: return self
        if y.lo>self.hi: return y
        x=B(max(self.lo,y.lo),max(self.hi,y.hi),raw=True)
        return D.make(x,[hull(a,b) for a,b in zip(self.g,y.g)])


def variable(a,b,index):
    return D.make(B(a,b),[B(int(j==index)) for j in range(2)])


def entropy(x):
    x=D.lift(x)
    assert 0<x.lo<=x.hi<C.SCALE
    slope=((1-x.x)/x.x).log()
    return D.make(C.R.COLD.entropy(x.x),[slope*z for z in x.g])


def recovery(s,v):
    p0,r0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,r1=s*v,s*v*(2-v)
    def h2(p,r):
        return (p.sqrt()-r.sqrt())**2+((1-p).sqrt()-(1-r).sqrt())**2
    def kl(p,r):
        return p*(p/r).log()+(1-p)*((1-p)/(1-r)).log()
    old=s*(1-s)*v**2*(1-v)**2
    hel=s*h2(p0,r0)+(1-s)*h2(p1,r1)
    rel=s*kl(p0,r0)+(1-s)*kl(p1,r1)
    return old.maximum(hel).maximum(rel)


ns=dict(C.NS)
ns.update(I=D,variable=variable,recovery=recovery,
          COLD=SimpleNamespace(SCALE=C.SCALE,entropy=entropy,
              **{name:D(getattr(C.R.COLD,name)) for name in ('GAMMA','THETA','ALPHA','CC','LAM')}))
# These caps are scalar k_b; the derivative in q uses the separately checked
# original interval-cap function. Recompile to bind all operations to D.
for name in ('coupled_thermal_residual','joint_thermal_bounds'):
    exec(compile(C.P.function_source(name),'<same thermal functions, interval AD>','exec'),ns)
source=C.formula_source
before='s,v,q=I(sa,sb),I(va,vb),I(qa,qb)'
assert source.count(before)==1
source=source.replace(before,'s,v,q=variable(sa,sb,0),variable(va,vb,1),I(qa,qb)')
before='return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)'
assert source.count(before)==1
source=source.replace(before,before+'+COLD.ALPHA*recovery(s,v)')
exec(compile(source,'<same signed floor plus full recovery, exact interval AD>','exec'),ns)
formula=ns['sharp_cold_formula']


def lower(a,b,l,r,qa,qb,ka,kb):
    whole=formula(a,b,l,r,qa,qb,ka,kb)
    s,v=(a+b)/2,(l+r)/2
    # The primal value uses the original interval arithmetic and full recovery.
    midpoint=C.signed(s,s,v,v,qa,qb,ka,kb)+C.R.COLD.ALPHA*C.P.recovery_interval(B(s),B(v))
    radii=((b-a)/2,(r-l)/2)
    error=sum(Q(max(abs(g.lo),abs(g.hi)),C.SCALE)*radius for g,radius in zip(whole.g,radii))
    return max(Q(whole.lo,C.SCALE),Q(midpoint.lo,C.SCALE)-error)
