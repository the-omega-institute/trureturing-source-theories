"""Exact field and independent native matrix primitives, no prior checker imports."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering

@total_ordering
@dataclass(frozen=True)
class K:
    a:F=F(0)
    b:F=F(0)
    def __post_init__(self):
        object.__setattr__(self,'a',F(self.a));object.__setattr__(self,'b',F(self.b))
    @staticmethod
    def of(x):return x if isinstance(x,K) else K(x)
    def __add__(self,x):
        x=K.of(x);return K(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self):return K(-self.a,-self.b)
    def __sub__(self,x):return self+-K.of(x)
    def __rsub__(self,x):return K.of(x)+-self
    def __mul__(self,x):
        x=K.of(x);return K(self.a*x.a+2*self.b*x.b,self.a*x.b+self.b*x.a)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=K.of(x);n=x.a*x.a-2*x.b*x.b
        if not n:raise ZeroDivisionError
        return K((self.a*x.a-2*self.b*x.b)/n,(self.b*x.a-self.a*x.b)/n)
    def __eq__(self,x):
        if not isinstance(x,(K,int,F)):return False
        x=K.of(x);return self.a==x.a and self.b==x.b
    def __lt__(self,x):
        a,b=(self-K.of(x)).a,(self-K.of(x)).b
        if not a:return b<0
        if not b:return a<0
        if (a<0)==(b<0):return a<0
        return a*a<2*b*b if a>0 else a*a>2*b*b
    def __str__(self):return f'{self.a} + ({self.b})sqrt(2)'
    def data(self):return [str(self.a),str(self.b)]
    def approx(self):return float(self.a)+float(self.b)*2**.5
Z=K();O=K(1)
R=tuple(tuple(K(x) for x in row) for row in ((0,1,1),(0,0,1),(0,1,0)))
L=tuple((K(-1),)*3 for _ in range(3))

def matrix(t,r,sg=0,swap=False,prep=False):
    h=t-sg
    c=((Z,min(O,1-h),O),(-max(Z,-h),Z,O),(Z,O if prep else -r,Z))
    shifts=(-h/3,2*h/3,-h/3)
    m=tuple(tuple(c[i][j]+shifts[j]-(10 if prep else 0) for j in range(3)) for i in range(3))
    if swap:m=tuple(tuple(m[i][j] for j in (0,2,1)) for i in (0,2,1))
    return m

def row(s,m):
    return tuple(min(s[i]+m[i][j] for i in range(3) if s[i] is not None) for j in range(3))
def norm(s):
    g=min(s);return tuple(x-g for x in s),g

def apply(s,word,matrices):
    for e in word:s=row(s,matrices[e])
    return s

def product(ms):
    m=ms[0]
    for n in ms[1:]:m=tuple(row(s,n) for s in m)
    return m

def floor(x):
    lo,hi=-1,1
    while K(lo)>x:lo*=2
    while K(hi)<=x:hi*=2
    while hi-lo>1:
        mid=(lo+hi)//2
        if K(mid)<=x:lo=mid
        else:hi=mid
    return lo

def frac(x):return x-floor(x)

def field_json(x):
    if isinstance(x,K):return x.data()
    if isinstance(x,dict):return {k:field_json(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [field_json(v) for v in x]
    return x
