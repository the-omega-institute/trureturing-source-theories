"""Exact whole-state continuation below .0570; source-bound accepted-strip journal.
Run python3.12 -B replay.py --progress > receipt.json.tmp.
Pinned physical formulas and completed-square coupling are retained.  See proof.txt.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
import sys
import hashlib
from pathlib import Path
import time
import resource

assert sys.version_info >= (3, 12)
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--progress',action='store_true')
parser.add_argument('--q-lower',default='11/200')
parser.add_argument('--checkpoint',default='sharp-partition-0550.jsonl')
parser.add_argument('--resume',action='store_true')
parser.add_argument('--cpu-limit',type=int,default=900)
ARGS=parser.parse_args()
Q0,Q1=Q(ARGS.q_lower),Q(57,1000)
assert Q(11,200)<=Q0<Q1
SC = Q(23, 1000)
S_GAIN, V_GAIN = Q(1,500), Q(19,20)
S_WIDTH = SC / 2**14
S_CUTS = [Q(0), Q(1,2000), Q(1,1250), Q(3,2500), Q(3,2000), Q(1,625), S_GAIN, SC]
TARGET = Q(1, 10_000_000)
FLOOR = Q(11, 100_000_000)
THETA, GAMMA = Q(71, 156), Q(9, 4*4097)
WARM_GAIN = Q(49,2304)  # Proved in warm sibling, proof.txt (9), before rounding.
EXTRA_GAIN = WARM_GAIN-Q(1,50)
LAMBDA = Q(1056, 273)
CEXP = Q(27254048792, 10**12)
TILT = Q(26, 25)
SCALE = 10**12
V_CUTS=[Q(0),Q(4,5),Q(17,20),Q(22,25),Q(9,10),Q(23,25),Q(47,50),Q(19,20),Q(49,50),Q(1)]


def sqrt_up(v):
    """Least multiple of 10^-12 whose square is >= v."""
    assert v >= 0
    n = isqrt(v.numerator*SCALE*SCALE//v.denominator)
    if n*n*v.denominator < v.numerator*SCALE*SCALE:
        n += 1
    ans = Q(n,SCALE)
    assert ans*ans >= v
    assert n == 0 or Q(n-1,SCALE)**2 < v
    return ans


def hellinger_tile(a,b,l,r):
    """Lower bound for weighted measured-recovery Hellinger on a closed tile.

    Uses (p-q)^2/(p+q+2 sqrt(pq)), with factored homogeneous
    complementary terms. All denominators are bounded ABOVE.
    """
    g = min(l*l*(1-l)**2, r*r*(1-r)**2)
    # Row 0, outcome 0: both probabilities increase in s, decrease in v.
    p, q = 1-(1-b)*l, 1-(1-b)*l*(2-l)
    d0 = p+q+2*sqrt_up(p*q)
    # Row 1, outcome 1: both probabilities decrease in s and v.
    p, q = 1-a*l, 1-a*l*(2-l)
    d1 = p+q+2*sqrt_up(p*q)
    # The two other terms combine exactly as
    # 2 s(1-s) v(1-v)^2 / (1+sqrt(2-v))^2.
    h = min(l*(1-l)**2, r*(1-r)**2)
    d2 = (1+sqrt_up(2-l))**2
    return (a*(1-a)**2*g/d0 + a*a*(1-a)*g/d1
            +2*a*(1-a)*h/d2)


def log_series(v):
    assert 1 <= v <= 2
    z = (v-1)/(v+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(16):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(33*(1-z2))


L2, U2 = log_series(Q(2))


@lru_cache(maxsize=512)
def logs(v):
    assert v > 0
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    while v < 1:
        v *= 2
        k -= 1
    lo, hi = log_series(v)
    if k >= 0:
        return lo+k*L2, hi+k*U2
    return lo+k*U2, hi+k*L2


AL, AU = Q(255,1456)/U2, Q(255,1456)/L2
CL = 1-AU/GAMMA*logs(Q(4097,4096))[1]


@lru_cache(maxsize=512)
def cube_up(v):
    assert 0 <= v <= 1
    lo, hi = 0, SCALE
    while lo < hi:
        m = (lo+hi)//2
        if m**3*v.denominator >= v.numerator*SCALE**3:
            hi = m
        else:
            lo = m+1
    ans = Q(lo,SCALE)
    assert ans**3 >= v
    assert lo == 0 or Q(lo-1,SCALE)**3 < v
    return ans


@lru_cache(maxsize=512)
def entropy_lower(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[1]-(1-s)*logs(1-s)[1]


def entropy_upper(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[0]-(1-s)*logs(1-s)[0]


def alpha_lower_times(value):
    return (AL if value >= 0 else AU)*value


def alpha_upper_times(value):
    return (AU if value >= 0 else AL)*value


def cold_cell(a,b):
    """Signed cold nonentropy part, uniformly on [a,b] x [Q0,Q1]."""
    x,y = cube_up(b),cube_up(1-a)
    assert 0 <= x < y <= 1
    A,B = y*y-x*x,y-x
    def f1(v): return (x*x+A*v)*(y-B*v)
    def f2(v): return (x+B*v)*(y*y-A*v)
    def d1(v): return A*y-B*x*x-2*A*B*v
    def d2(v): return B*y*y-A*x-2*A*B*v
    v0,v1 = (Q0-a)/(1-2*a),(Q1-a)/(1-2*a)
    assert 0 <= v0 <= v1 < 1
    assert d1(v1)>0 and d2(v1)>0
    derivative = -LAMBDA+272-(256*d1(v0)+16*d2(v0))/(1-2*a)
    assert derivative > 0
    bound = GAMMA*(CL-LAMBDA*Q0+256*(Q0-f1(v0))+16*(Q0-f2(v0)))
    return bound,derivative


def dual_correction_lower(a):
    """Increasing, analytically cancelled tilted entropy-dual correction."""
    d = CEXP*TILT+(1-CEXP*TILT)*a
    e = 1-(1-1/TILT)*a
    f = -a*logs(d)[1]-(1-a)*logs(e)[1]
    assert f >= 0
    return AL*f


def kl_tile(a,b,l,r):
    # Joint monotonicity of d(p||q) along each ordered coordinate.
    p0, q0 = 1-(1-a)*r, 1-(1-b)*l*(2-l)
    p1, q1 = b*r, a*l*(2-l)
    def lower(p,q):
        return p*logs(p/q)[0]+(1-p)*logs((1-p)/(1-q))[0]
    row0 = lower(p0,q0) if 0<q0<p0<1 else Q(0)
    row1 = lower(p1,q1) if 0<p1<q1<1 else Q(0)
    return a*max(Q(0),row0)+(1-b)*max(Q(0),row1)


def recovery_correction_lower(a,b,l,r):
    """Uniform lower bound for the full entropy/warm cost on a v-cell.

    Two entropy tangents give a function affine in v and concave in s.
    Its four corners suffice. The extra recovery term is bounded below
    on the whole cell, not merely evaluated at its corners.
    """
    assert 0 < a < b <= SC and 0 <= l < r <= 1
    m = (a+b)/2
    anchor = min(r,max(l,Q(994,1000)))
    assert 0 < anchor < 1
    p1,p2 = (1-m)*anchor,m*anchor
    z,w = p1/(1-p1),p2/(1-p2)
    lz = logs(z*w)[0]
    L1,L2v = logs(1+z)[1],logs(1+w)[1]
    # A = 2 theta + alpha log(z*w) >= -4. Then the tangent
    # function has second s-derivative <= -alpha/[s(1-s)]+8 < 0.
    assert 2*THETA+alpha_lower_times(lz) >= -4
    assert AL > Q(1,4) and SC*(1-SC) < Q(1,32)
    corners=[]
    for s in (a,b):
        for v in (l,r):
            u=s*(1-s)*v
            expr=entropy_lower(s)-s*L1-(1-s)*L2v+u*lz
            corners.append(2*THETA*u+alpha_lower_times(expr))
    g=min(l*l*(1-l)*(1-l),r*r*(1-r)*(1-r))
    recovery=AL*max(a*(1-a)*g,hellinger_tile(a,b,l,r),kl_tile(a,b,l,r))
    # Uniform minimum of theta*u/50 on a tile wholly in the gain regime.
    gain = THETA*a*(1-a)*l/50 if b<=S_GAIN and l>=V_GAIN else Q(0)
    return min(corners)+recovery+gain,recovery



def floor24(value):
    return Q(value.numerator*10**24//value.denominator,10**24)

def ceil24(value):
    return -floor24(-value)

def algebra_audit():
    """Exact arithmetic for every finite warm-gain constant and physical CAR."""
    emax=Q(21,10)*S_GAIN
    assert emax==Q(21,5000) < Q(1,3)
    assert emax < Q(13,200)**2
    b2min=1-2*S_GAIN
    t2min=b2min-emax
    assert b2min==Q(249,250) and t2min==Q(4959,5000)
    assert t2min>Q(199,200)**2
    assert Q(199,200)/3-Q(13,200)==Q(4,15)
    amin2=S_GAIN*(1-V_GAIN+S_GAIN*V_GAIN)
    assert amin2==Q(519,5000000) < Q(13,125000) < Q(103,10000)**2
    assert Q(103,10000)+Q(13,200)+Q(1,200) < Q(81,1000)
    gap=Q(4,15)-Q(103,10000)
    assert gap>Q(1,4)
    assert 16*S_GAIN < Q(9,50)**2
    assert 9-18*Q(81,1000)**2 > Q(29,10)**2
    assert Q(189,20)<Q(31,10)**2
    off_floor=Q(29,10)-2*Q(9,50)*Q(31,10)
    assert off_floor==Q(223,125)>Q(7,4)
    assert Q(103,10000)/Q(4,15)<Q(1,25)
    # Cubing 2*(1/25)^(2/3)<1/4 eliminates every irrational.
    assert Q(8,625)<Q(1,64)
    # For 0<=z<=1/2, 2-2z-2z^2-z^3 >=3/8.
    assert 2-2*Q(1,2)-2*Q(1,2)**2-Q(1,2)**3==Q(3,8)>0
    assert Q(1,4)/9==Q(1,36)
    assert Q(1,4)*Q(1,36)==Q(1,144)
    assert Q(1,144)*Q(7,4)**2==Q(49,2304)>Q(1,50)
    assert Q(2)+Q(49,2304)>Q(101,50)

    def poly_mul(a,b):
        out=[Q(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j]+=x*y
        return out
    # 9(1+z)^2(1+z^2)-8(1+z+z^2)^2
    #       = (1-z)^2(1+4z+z^2).
    lhs=[9*x-8*y for x,y in zip(poly_mul([1,2,1],[1,0,1]),
                                       poly_mul([1,1,1],[1,1,1]))]
    assert lhs==poly_mul([1,-2,1],[1,4,1])
    # Difference of numerator and denominator in the second ratio.
    assert [x-y for x,y in zip([1,4,1,0,0],
                               poly_mul([1,1,1],[1,1,1]))]==[0,2,-2,-2,-1]
    # ||Off_Q D||^2 identity: diag coefficients and Re(c00 conj(c11)).
    # m=(c00+sqrt(8)c11)/3; cross coefficients here divide out sqrt(8).
    assert [18-2,18-16,-4]==[16,2,-4]

    jw=[[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]
    jc=[[0,1,0,0],[0,0,0,0],[0,0,0,-1],[0,0,0,0]]
    ident=[[int(i==j) for j in range(4)] for i in range(4)]
    zero=[[0]*4 for _ in range(4)]
    def mm(a,b):
        return [[sum(a[i][k]*b[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    def adj(a): return [list(row) for row in zip(*a)]
    def add(a,b): return [[a[i][j]+b[i][j] for j in range(4)]
                          for i in range(4)]
    for j in (jw,jc):
        assert mm(j,j)==zero
        assert add(mm(j,adj(j)),mm(adj(j),j))==ident
    assert add(mm(jw,jc),mm(jc,jw))==zero
    assert add(mm(jw,adj(jc)),mm(adj(jc),jw))==zero
    d=[Q(1,9*4097),Q(4096,9*4097),Q(8,9*4097),Q(8*4096,9*4097)]
    for jump,t in ((jw,2),(jc,16)):
        for i in range(4):
            for j in range(4):
                if jump[i][j]:
                    assert d[j]==t**3*d[i]
    assert 1-Q(255,1456)/Q(9,28)==THETA
    assert GAMMA==Q(9,4*(1+16**3))
    assert Q(9,4*(1+2**3))==Q(1,4)
    assert Q(8,9)*Q(1,4)==Q(2,9)
    return {'warm_small_energy_cap':str(emax),
            'rare_block_norm_square_upper':str(amin2),
            'spectral_gap_lower':str(gap),
            'crossing_off_norm_coefficient_lower':str(off_floor),
            'proved_energy_gain_coefficient':str(Q(49,2304)),
            'used_energy_gain_coefficient':'1/50',
            'signed_CAR_and_Gibbs_ratios':'PASS',
            'directed_scalar_ratio_identity':'PASS'}

def warm_point_enclosures(s,v,q):
    """Two-sided enclosure of the inherited sufficient scalar bound."""
    assert 0<s<SC and 0<v<1 and s<q<1-s
    u=s*(1-s)*v
    xi=(q-s)/(1-2*s)
    xu,yu=cube_up(s),cube_up(1-s)
    xl,yl=max(Q(0),xu-Q(1,SCALE)),max(Q(0),yu-Q(1,SCALE))
    assert xl**3<=s<=xu**3 and yl**3<=1-s<=yu**3
    def mix(x,y):
        return ((x*x+(y*y-x*x)*xi)*(y-(y-x)*xi),
                (x+(y-x)*xi)*(y*y-(y*y-x*x)*xi))
    m1l,m2l=mix(xl,yl)
    m1u,m2u=mix(xu,yu)
    cu=1-AL/GAMMA*logs(Q(4097,4096))[0]
    cold_lo=GAMMA*(CL-LAMBDA*q+256*(q-m1u)+16*(q-m2u))
    cold_hi=GAMMA*(cu-LAMBDA*q+256*(q-m1l)+16*(q-m2l))
    ilo=entropy_lower(s)-s*entropy_upper(u/s)-(1-s)*entropy_upper(u/(1-s))
    ihi=entropy_upper(s)-s*entropy_lower(u/s)-(1-s)*entropy_lower(u/(1-s))
    bare_lo=cold_lo+2*THETA*u+alpha_lower_times(ilo)
    bare_hi=cold_hi+2*THETA*u+alpha_upper_times(ihi)
    old=s*(1-s)*v*v*(1-v)**2
    def h_upper(p,q):
        def term(x,y):
            root_floor=max(Q(0),sqrt_up(x*y)-Q(1,SCALE))
            assert root_floor**2<=x*y
            return (x-y)**2/(x+y+2*root_floor)
        return term(p,q)+term(1-p,1-q)
    def kl_upper(p,q):
        assert 0<p<1 and 0<q<1
        return p*logs(p/q)[1]+(1-p)*logs((1-p)/(1-q))[1]
    p0,q0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,q1=s*v,s*v*(2-v)
    hhi=s*h_upper(p0,q0)+(1-s)*h_upper(p1,q1)
    khi=s*kl_upper(p0,q0)+(1-s)*kl_upper(p1,q1)
    rlo=max(old,hellinger_tile(s,s,v,v),kl_tile(s,s,v,v))
    rhi=max(old,hhi,khi)
    assert 0<=rlo<=rhi
    prior_lo,prior_hi=bare_lo+AL*rlo,bare_hi+AU*rhi
    gain=THETA*u/50 if s<=S_GAIN and v>=V_GAIN else Q(0)
    new_lo,new_hi=prior_lo+gain,prior_hi+gain
    assert prior_lo <= prior_hi and new_lo <= new_hi
    extra=THETA*u*EXTRA_GAIN if s<=S_GAIN and v>=V_GAIN else Q(0)
    full_lo,full_hi=new_lo+extra,new_hi+extra
    assert full_lo<=full_hi
    return full_lo,full_hi

COLD_SOURCE = r'''
"""Outward fixed-rational continuum certificate for cold_bound.py.

Only Python's integer arithmetic is used for certificate inequalities.
Run: python3 exact_replay.py
"""
from fractions import Fraction as Q
from math import isqrt
import hashlib
import json
import sys
from pathlib import Path
from functools import lru_cache

sys.dont_write_bytecode=True

SCALE=10**24


def floor_ratio(n,d):
    return n//d


def ceil_ratio(n,d):
    return -((-n)//d)


def icbrt(n):
    assert n>=0
    a,b=0,1 << ((n.bit_length()+2)//3)
    while a+1<b:
        m=(a+b)//2
        if m**3<=n:
            a=m
        else:
            b=m
    return b if b**3<=n else a


class I:
    __slots__=('lo','hi')
    def __init__(self,a,b=None,raw=False):
        if raw:
            self.lo,self.hi=a,b
        else:
            a=Q(a)
            b=a if b is None else Q(b)
            self.lo=floor_ratio(a.numerator*SCALE,a.denominator)
            self.hi=ceil_ratio(b.numerator*SCALE,b.denominator)
        assert self.lo<=self.hi
    @staticmethod
    def lift(x):
        return x if isinstance(x,I) else I(x)
    def __add__(self,y):
        y=I.lift(y)
        return I(self.lo+y.lo,self.hi+y.hi,raw=True)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo,raw=True)
    def __sub__(self,y):
        return self+-I.lift(y)
    def __rsub__(self,y):
        return I.lift(y)+-self
    def __mul__(self,y):
        y=I.lift(y)
        z=[self.lo*y.lo,self.lo*y.hi,self.hi*y.lo,self.hi*y.hi]
        return I(floor_ratio(min(z),SCALE),ceil_ratio(max(z),SCALE),raw=True)
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0 or self.hi<0
        return I(floor_ratio(SCALE*SCALE,self.hi),ceil_ratio(SCALE*SCALE,self.lo),raw=True)
    def __truediv__(self,y):
        return self*I.lift(y).inv()
    def __rtruediv__(self,y):
        return I.lift(y)*self.inv()
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        if n==0:
            return I(1)
        if n==2:
            a,b=self.lo,self.hi
            low=0 if a<=0<=b else min(a*a,b*b)
            return I(floor_ratio(low,SCALE),ceil_ratio(max(a*a,b*b),SCALE),raw=True)
        z=I(1)
        for _ in range(n):
            z=z*self
        return z
    def sqrt(self):
        assert self.lo>=0
        a=isqrt(self.lo*SCALE)
        b=isqrt(self.hi*SCALE)
        return I(a,b+(b*b<self.hi*SCALE),raw=True)
    def cbrt(self):
        assert self.lo>=0
        a=icbrt(self.lo*SCALE*SCALE)
        b=icbrt(self.hi*SCALE*SCALE)
        return I(a,b+(b**3<self.hi*SCALE*SCALE),raw=True)
    def log(self):
        assert self.lo>0
        a=log_point(Q(self.lo,SCALE))
        b=log_point(Q(self.hi,SCALE))
        return I(a[0],b[1])
    def cap(self,upper):
        upper=I.lift(upper)
        return I(min(self.lo,upper.lo),min(self.hi,upper.hi),raw=True)
    def show(self):
        return [str(Q(self.lo,SCALE)),str(Q(self.hi,SCALE))]


def log_series(x):
    z=(x-1)/(x+1)
    z2=z*z
    p=z
    sm=Q(0)
    for j in range(24):
        sm+=2*p/(2*j+1)
        p*=z2
    return sm,sm+2*p/(49*(1-z2))


LOG2=log_series(Q(2))


@lru_cache(maxsize=2048)
def log_point(x):
    j=0
    while x>=2:
        x/=2
        j+=1
    while x<1:
        x*=2
        j-=1
    a,b=log_series(x)
    c,d=LOG2 if j>=0 else LOG2[::-1]
    return a+j*c,b+j*d


LN2=I(*LOG2)
ALPHA=I(Q(255,1456))/LN2
GAMMA=I(Q(9,4*4097))
THETA=I(Q(71,156))
LAM=I(Q(1056,273))
CC=1-ALPHA/GAMMA*I(Q(4097,4096)).log()


@lru_cache(maxsize=2048)
def hpoint(x):
    if x==0 or x==1:
        return I(0)
    x=I(x)
    return -x*x.log()-(1-x)*(1-x).log()


def entropy(x):
    """Range from endpoint concavity/monotonicity, including zero."""
    assert 0<=x.lo<=x.hi<=SCALE
    a,b=Q(x.lo,SCALE),Q(x.hi,SCALE)
    ha,hb=hpoint(a),hpoint(b)
    low=min(ha.lo,hb.lo)
    high=LN2.hi if 2*x.lo<=SCALE<=2*x.hi else max(ha.hi,hb.hi)
    return I(low,high,raw=True)


def cell_bounds(sa,sb,va,vb,qa,qb,ka,kb):
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    Ehi=I(kb)*u
    # Lower and upper energy ratios are independent of the physical variables.
    Elo=I(ka)*u
    ell=s-u
    # s-u = s[1-(1-s)v] has dependency; this form keeps ell nonnegative.
    ell=s*(1-(1-s)*v)
    assert ell.lo>=0
    beta=(1-s-u-Ehi).sqrt()/3-Ehi.sqrt()
    rare=ell.sqrt()
    assert beta.lo>rare.hi
    angle=(u.sqrt()/(beta-rare)).cap(s.sqrt()/beta)
    assert angle.hi<SCALE
    graph=angle/(1-angle**2).sqrt()
    m=beta**2-ell
    assert m.lo>0
    kappa=(1-s-m)/m
    assert kappa.lo>=SCALE
    rootk=kappa.sqrt()
    traceL=(1+I(8).sqrt())/3
    tau=traceL+(2-traceL**2).sqrt()*Ehi.sqrt()
    z=tau*(Ehi/2).sqrt()+s/2
    d=2*z*(1/m+1/(1-s-ell-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<xi.hi<SCALE//2
    a=(xi*(1-xi)).sqrt()
    b,c=1-xi,xi
    coef=(176*(b+c*rootk+a*graph)**2
          +96*(b*rootk+c+a*graph)**2
          +544*a*a*rootk-272*a*a)
    assert coef.lo>0
    over=(272*a*ell+2*a*(176*c+96*b)*d*s.sqrt()+s*coef)
    lhigh=(b+2*a*angle+c*angle**2).cap(1)
    hlow=(c+2*a*angle+b*angle**2).cap(1)
    ll=(a*(1+angle**2)+angle).cap(1)
    eroot=ell.cbrt()
    cross=((256*eroot**2+16*eroot)*lhigh**2
           +(256*eroot+16*eroot**2)*hlow**2+272*ell*ll**2)
    x,y=s.cbrt(),(1-s).cbrt()
    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2
             +(256*x*y*y+16*x*x*y)*xi**2)
    cold=GAMMA*(surplus-over-cross)
    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)
    deficit=GAMMA*(base-over-cross)+THETA*Elo+ALPHA*(entropy(s)-H)
    return cold,deficit


def warm_only(sa,sb,va,vb,qa,qb,k):
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    xi=(q-s)/(1-2*s)
    x,y=s.cbrt(),(1-s).cbrt()
    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2
             +(256*x*y*y+16*x*x*y)*xi**2)
    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)
    return GAMMA*(base-surplus)+THETA*k*s*(1-s)*v+ALPHA*(entropy(s)-H)


def uniform_grid(a,b,n):
    return [a+(b-a)*i/n for i in range(n+1)]


def certify(domain,energy_intervals,cold_target=None,delta_target=None):
    """A partition proves entire closed cells; unsuccessful cells bisect."""
    # The widths normalize bisection, not any analytic estimate.
    widths=[b-a for a,b in domain]
    stack=[tuple(domain)]
    count=0
    mincold=None
    mindelta=None
    mincoldcell=None
    mindeltacell=None
    maxdepth=0
    total_volume=Q(0)
    depths=[0]
    while stack:
        box=stack.pop()
        depth=depths.pop()
        (sa,sb),(va,vb),(qa,qb)=box
        cs=[]
        ds=[]
        for ka,kb in energy_intervals:
            c,d=cell_bounds(sa,sb,va,vb,qa,qb,ka,kb)
            cs.append(c.lo)
            ds.append(d.lo)
        if delta_target is not None:
            ds.append(warm_only(sa,sb,va,vb,qa,qb,energy_intervals[-1][1]).lo)
        cmin,dmin=min(cs),min(ds)
        ok=(cold_target is None or Q(cmin,SCALE)>cold_target)
        ok=ok and (delta_target is None or Q(dmin,SCALE)>delta_target)
        if ok:
            count+=1
            volume=Q(1)
            for aa,bb in box:
                volume*=bb-aa
            total_volume+=volume
            if mincold is None or cmin<mincold:
                mincold,mincoldcell=cmin,box
            if mindelta is None or dmin<mindelta:
                mindelta,mindeltacell=dmin,box
            maxdepth=max(maxdepth,depth)
            continue
        if depth>=24:
            raise AssertionError(('uncertified',box,Q(cmin,SCALE),Q(dmin,SCALE)))
        dim=max(range(3),key=lambda i:(box[i][1]-box[i][0])/widths[i])
        left,right=list(box),list(box)
        a,b=box[dim]
        m=(a+b)/2
        left[dim]=(a,m)
        right[dim]=(m,b)
        stack.extend([tuple(left),tuple(right)])
        depths.extend([depth+1,depth+1])
    domain_volume=Q(1)
    for aa,bb in domain:
        domain_volume*=bb-aa
    assert total_volume==domain_volume
    result=dict(accepted_closed_cells=count,max_bisection_depth=maxdepth,
                exact_partition_volume=str(total_volume))
    if cold_target is not None:
        result.update(min_cold_lower_exact=str(Q(mincold,SCALE)),
                      cold_minimum_cell=[[str(a),str(b)] for a,b in mincoldcell])
    if delta_target is not None:
        result.update(min_deficit_lower_exact=str(Q(mindelta,SCALE)),
                      deficit_minimum_cell=[[str(a),str(b)] for a,b in mindeltacell])
    return result

'''

INHERITED_FUNCTION_AST_SHA256 = {'sqrt_up': 'ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d', 'hellinger_tile': '211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313', 'log_series': '4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959', 'logs': '4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96', 'cube_up': '9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682', 'entropy_lower': 'aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2', 'entropy_upper': 'ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04', 'alpha_lower_times': '3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4', 'alpha_upper_times': 'e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab', 'cold_cell': '94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148', 'dual_correction_lower': '69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec', 'kl_tile': 'f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996', 'recovery_correction_lower': '634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4', 'algebra_audit': '9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52'}

COLD_PREFIX_AST_SHA256 = '20ca9c3beb3322c15e5c169c418e28f1a45359c4e4cc009472869f172750de2d'

_cold_namespace={'__name__':'embedded_cold_replay'}
exec(compile(COLD_SOURCE,'<pinned cold exact replay>','exec'),_cold_namespace)
from types import SimpleNamespace
COLD=SimpleNamespace(**_cold_namespace)
I=COLD.I


def variable_warm_gain(a,b,l,r):
    """Proved finite coefficient g with E >= (2+g)u on a whole tile.

    The small-energy branch is E<=21u/10; its complementary branch
    gives g=1/10. The directed cubic spectral-ratio gap decreases in z.
    No sample or floating value enters the coefficient.
    """
    assert 0<a<=b<=SC and 0<=l<=r<=1
    fixed=WARM_GAIN if b<=S_GAIN and l>=V_GAIN else Q(0)
    if b>Q(1,500) or l<Q(4,5):
        return fixed
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    cap=I(Q(21,10))*u
    assert 3*cap.hi<COLD.SCALE
    amin=eta.sqrt()
    tmin=(1-s-u-cap).sqrt()
    beta=tmin/3-cap.sqrt()
    if beta.lo<=amin.hi:
        return fixed
    eps=(u.sqrt()/(beta-amin)).cap(s.sqrt()/beta)
    if eps.hi>=COLD.SCALE:
        return fixed
    delta=amin+cap.sqrt()+1-tmin
    offsq=9-18*delta**2
    if offsq.lo<=0:
        return fixed
    off=offsq.sqrt()-2*eps*I(Q(189,20)).sqrt()
    z=I(2).sqrt()*(amin/beta).cbrt()
    if off.lo<=0 or z.hi>=COLD.SCALE:
        return fixed
    # f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3 <= 0 on [0,1].
    zu=I(Q(z.hi,COLD.SCALE))
    gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
    gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
    # Round down to keep all subsequent energy endpoints small rationals.
    rounded=Q(gain.lo*10**6//COLD.SCALE,10**6)
    return max(fixed,min(Q(1,10),rounded))



def coupled_thermal_residual(s,v,k,rounds=3):
    """Upper bound for the dominant-block thermal residual, at E<=k*u.

    The exact projection identity gives F^2 <= (k-2+2*delta^2)*u.
    Each finite update uses only a previously proved trace bound delta.
    The returned intervals enclose the pointwise bound functions.
    """
    assert k>=2 and rounds>=0
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    fbar=I(k)*u
    assert 3*fbar.hi<=COLD.SCALE
    tmin=(1-s-u-fbar).sqrt()
    assert tmin.lo>0
    delta=eta.sqrt()+fbar.sqrt()+1-tmin
    for _ in range(rounds):
        fbar=fbar.cap((I(k-2)+2*delta**2)*u)
        tmin=(1-s-u-fbar).sqrt()
        assert tmin.lo>0
        delta=delta.cap((eta.sqrt()+fbar.sqrt())/tmin)
    return fbar,tmin,delta

def residual_warm_gain(a,b,l,r,details=False):
    """All-energy gain from a finite residual upper bound in a low-energy branch.

    Every candidate cap K is considered independently: E>K*u implies
    gain K-2; E<=K*u supplies coupled_thermal_residual, a sharper high
    eigenvalue floor, and a smaller trace obstruction. Orthogonal HS splitting further reduces
    the crossing loss, using only the diagonal residual. The proof of the
    directed relative gain is otherwise exactly Lemma 69.2.
    """
    inherited=variable_warm_gain(a,b,l,r)
    best=inherited
    records=[]
    if a<=0 or l<=0:
        return (best,records) if details else best
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    amin=eta.sqrt()
    for cap in (Q(41,20),Q(21,10),Q(11,5)):
        try:
            w,t,delta=coupled_thermal_residual(s,v,cap)
            beta=t/3-w.sqrt()
            assert beta.lo>amin.hi
            eps=(u.sqrt()/(beta-amin)).cap(s.sqrt()/beta)
            assert eps.hi<COLD.SCALE
            offsq=9-18*delta**2
            assert offsq.lo>0
            total_off=offsq.sqrt()-2*eps*(I(Q(9,2)*cap)).sqrt()
            orth_off=None
            if 2*eps.hi<COLD.SCALE:
                orth_off=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*((8*eta+9*w)/u).sqrt()
            offlower=total_off.lo if orth_off is None else max(total_off.lo,orth_off.lo)
            off=I(Q(offlower,COLD.SCALE))
            z=I(2).sqrt()*(amin/beta).cbrt()
            assert off.lo>0 and z.hi<COLD.SCALE
            zu=I(Q(z.hi,COLD.SCALE))
            gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
            gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
            rounded=Q(gain.lo*10**6//COLD.SCALE,10**6)
            accepted=max(Q(0),min(cap-2,rounded))
            best=max(best,accepted)
            records.append(dict(cap=str(cap),gain=str(accepted),
                residual_ratio=(w/u).show(),trace_ratio=delta.show(),
                beta=beta.show(),epsilon=eps.show(),z=z.show(),
                crossing_norm_lower=off.show(),total_crossing_enclosure=total_off.show(),
                orthogonal_crossing_enclosure=None if orth_off is None else orth_off.show(),
                gap=gap.show()))
        except (AssertionError,ZeroDivisionError):
            records.append(dict(cap=str(cap),gain='0',domain_certified=False))
    return (best,records) if details else best


def cap_derivative(value,derivative):
    """Interval for the a.e. derivative of min(1,value)."""
    if value.hi<=COLD.SCALE:
        return derivative
    if value.lo>=COLD.SCALE:
        return I(0)
    return I(min(0,derivative.lo),max(0,derivative.hi),raw=True)


def joint_thermal_bounds(s,v,cap):
    """Bound BOTH diagonal thermal residuals by the excess E-2u.

    X=A-Tr(LA)L, F=B-Tr(LB)L, r=||X||^2+||F||^2.
    Marginal diagonality gives (a+t)c=-Tr((X+F)(C-cL)), hence
    |c|^2 <= 2*r*u/(1-s-u+r).  The exact projection identity gives
    E >= p >= 2*u + (1-4*u/(1-s-u))*r.
    The returned R bounds r in the branch E<=cap*u.
    """
    assert cap>=2
    u=s*(1-s)*v
    b0=1-s-u
    d=1-4*u/b0
    assert b0.lo>0 and d.lo>0
    R=I(cap-2)*u/d
    trace2=2*R/(b0+R)
    oldw,oldt,olddelta=coupled_thermal_residual(s,v,cap)
    w=oldw.cap(R)
    t=(b0-w).sqrt()
    assert t.lo>0
    trace2=trace2.cap(olddelta**2)
    return R,w,t,trace2


def joint_warm_gain(a,b,l,r,details=False):
    """All-energy directed warm gain using the combined residual.

    Diag_Q D_w=D(X) direct-sum D(F), so its squared norm is <=9*R.
    The exact off-block identity and |Tr(LC)|^2<=||diag C||^2 give
    ||Off_Q D_w||^2 >= 9*(1-trace2)*u.
    Other spectral steps are the inherited orthogonal-crossing proof.
    """
    best=variable_warm_gain(a,b,l,r)
    records=[]
    if a<=0 or l<=0:
        return (best,records) if details else best
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    for cap in (Q(41,20),Q(21,10),Q(11,5)):
        try:
            assert (I(cap)*u).hi*3<=COLD.SCALE
            R,w,t,trace2=joint_thermal_bounds(s,v,cap)
            beta=t/3-w.sqrt()
            assert beta.lo>eta.sqrt().hi
            eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
            assert 2*eps.hi<COLD.SCALE
            offsq=9*(1-trace2)
            assert offsq.lo>0
            off=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*(9*R/u).sqrt()
            z=I(2).sqrt()*(eta.sqrt()/beta).cbrt()
            assert off.lo>0 and z.hi<COLD.SCALE
            zu=I(Q(z.hi,COLD.SCALE))
            gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
            direct_gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
            # Retain the SAME actual residual r in both p>=2u+d*r and
            # ||Off_P D||/sqrt(u)>=(a-6*eps*sqrt(r/u))_+.
            # The minimum over x>=0 of d*x^2+(f/4)*(a-6*eps*x)_+^2
            # is (f/4)*a^2*d/(d+9*f*eps^2).  These are terms in one
            # directed spectral energy inequality, not added energy bounds.
            d=1-4*u/(1-s-u)
            completion_gain=gap*(1-4*eps**2)*offsq*d/(4*d+36*gap*eps**2)
            gainlo=max(direct_gain.lo,completion_gain.lo)
            accepted=max(Q(0),min(cap-2,Q(gainlo*10**6//COLD.SCALE,10**6)))
            best=max(best,accepted)
            records.append(dict(cap=str(cap),gain=str(accepted),
                joint_residual_ratio=(R/u).show(),cold_residual_ratio=(w/u).show(),
                trace_ratio_square=trace2.show(),beta=beta.show(),epsilon=eps.show(),
                z=z.show(),crossing_norm=off.show(),gap=gap.show(),
                direct_gain=direct_gain.show(),completion_gain=completion_gain.show(),
                residual_coercivity=d.show()))
        except (AssertionError,ZeroDivisionError):
            records.append(dict(cap=str(cap),gain='0',domain_certified=False))
    return (best,records) if details else best


def cold_formula(sa,sb,va,vb,qa,qb,ka,kb,derivative=False):
    """Residual-refined physical signed deficit floor, plus q derivative.

    The q derivative is that of the same explicit sufficient expression,
    with the coupled thermal residual from E<=kb*u; theta*ka*u stays total energy. It proves continuum
    monotonicity when used over [Q0,Q1]; no derivative of rho is taken.
    """
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    ebar,tmin,_=coupled_thermal_residual(s,v,kb)
    beta=tmin/3-ebar.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert eps.hi<COLD.SCALE
    g=eps/(1-eps**2).sqrt()
    m=beta**2-eta
    assert m.lo>0
    kap=(1-s-m)/m
    assert kap.lo>=COLD.SCALE
    assert (1-s-eta-2*m).lo>0
    rootk=kap.sqrt()
    tau0=(1+I(8).sqrt())/3
    tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()
    zz=tau*(ebar/2).sqrt()+s/2
    d=2*zz*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<COLD.SCALE//2
    aa=(xi*(1-xi)).sqrt()
    bb,cc=1-xi,xi
    f1=bb+cc*rootk+aa*g
    f2=bb*rootk+cc+aa*g
    over=272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2)
    bd=bb+2*aa*eps+cc*eps**2
    cd=cc+2*aa*eps+bb*eps**2
    ld=aa*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt()
    cb,ccross=256*er**2+16*er,256*er+16*er**2
    cross=cb*B**2+ccross*C**2+272*eta*L**2
    base=COLD.CC-COLD.LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    if not derivative:
        H=s*COLD.entropy((1-s)*v)+(1-s)*COLD.entropy(s*v)
        return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)
    dx=1/(1-2*s)
    da=dx*(1-2*xi)/(2*aa)
    df1=-dx+dx*rootk+da*g
    df2=-dx*rootk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*bb)+80*aa*dx)+s*(352*f1*df1+192*f2*df2+(1088*rootk-544)*aa*da)
    dB=cap_derivative(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_derivative(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_derivative(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*ccross*C*dC+544*eta*L*dL
    dbase=-COLD.LAM+544*(xi-s)/(1-2*s)
    return COLD.GAMMA*(dbase-dover-dcross)


def predecessor_cold_formula(sa,sb,va,vb,qa,qb,ka,kb,derivative=False):
    """Theorem 65.1's actual signed deficit floor, plus q derivative.

    The q derivative is that of the same explicit sufficient expression,
    with Ebar=kb*u and the energy cost theta*ka*u. It proves continuum
    monotonicity when used over [Q0,Q1]; no derivative of rho is taken.
    """
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    ebar=I(kb)*u
    beta=(1-s-u-ebar).sqrt()/3-ebar.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert eps.hi<COLD.SCALE
    g=eps/(1-eps**2).sqrt()
    m=beta**2-eta
    assert m.lo>0
    kap=(1-s-m)/m
    assert kap.lo>=COLD.SCALE
    assert (1-s-eta-2*m).lo>0
    rootk=kap.sqrt()
    tau0=(1+I(8).sqrt())/3
    tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()
    zz=tau*(ebar/2).sqrt()+s/2
    d=2*zz*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<COLD.SCALE//2
    aa=(xi*(1-xi)).sqrt()
    bb,cc=1-xi,xi
    f1=bb+cc*rootk+aa*g
    f2=bb*rootk+cc+aa*g
    over=272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2)
    bd=bb+2*aa*eps+cc*eps**2
    cd=cc+2*aa*eps+bb*eps**2
    ld=aa*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt()
    cb,ccross=256*er**2+16*er,256*er+16*er**2
    cross=cb*B**2+ccross*C**2+272*eta*L**2
    base=COLD.CC-COLD.LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    if not derivative:
        H=s*COLD.entropy((1-s)*v)+(1-s)*COLD.entropy(s*v)
        return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)
    dx=1/(1-2*s)
    da=dx*(1-2*xi)/(2*aa)
    df1=-dx+dx*rootk+da*g
    df2=-dx*rootk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*bb)+80*aa*dx)+s*(352*f1*df1+192*f2*df2+(1088*rootk-544)*aa*da)
    dB=cap_derivative(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_derivative(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_derivative(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*ccross*C*dC+544*eta*L*dL
    dbase=-COLD.LAM+544*(xi-s)/(1-2*s)
    return COLD.GAMMA*(dbase-dover-dcross)


SECTORS=[
 ('cold_original_1',Q(1,1250),Q(3,2500),Q(19,20),Q(1),Q(1,25),Q(17,250),Q(1,50000)),
 ('cold_original_2',Q(3,2500),Q(1,500),Q(49,50),Q(1),Q(1,25),Q(17,250),Q(1,100000)),
 ('cold_extra_B',Q(1,1250),Q(3,2000),Q(47,50),Q(1),Q(8,125),Q(17,250),Q(1,100000)),
]


def sector(a,b,l,r):
    for name,sa,sb,vl,vr,ql,qr,margin in SECTORS:
        if sa<=a<b<=sb and vl<=l<r<=vr and ql<=Q0<=Q1<=qr:
            return name,margin
    return None


def entropy_warm_lower(a,b,l,r):
    value,recovery=recovery_correction_lower(a,b,l,r)
    # Remove the inherited primitive's fixed gain; all energy is accounted
    # by ka in the calling code, using the newly proved variable floor.
    if b<=S_GAIN and l>=V_GAIN:
        value-=THETA*a*(1-a)*l/50
    return value,recovery


def energy_cover(a,b,l,r,cold,correction,recovery,gain):
    """Exact closed energy-ratio cover with an unbounded warm tail."""
    ulow=a*(1-a)*l
    start=2+gain
    baseline=cold+correction
    def warm(k):
        return baseline+THETA*(k-2)*ulow
    if warm(start)>FLOOR:
        return floor24(warm(start)),dict(method='variable_warm',gain=str(gain))
    if warm(Q(4))<=FLOOR:
        return None
    todo=[(start,Q(4),0)]
    accepted=[]
    minimum=None
    md=None
    while todo:
        ka,kb,depth=todo.pop()
        value=warm(ka)
        method='warm_energy'
        deriv=None
        if value<=FLOOR:
            try:
                # All q dependence of the cold expression is monotone,
                # proved with the exact derivative on this whole q slab.
                deriv=cold_formula(a,b,l,r,Q0,Q1,ka,kb,True)
                if deriv.lo>0:
                    bound=cold_formula(a,b,l,r,Q0,Q0,ka,kb)
                    cv=Q(bound.lo,COLD.SCALE)+recovery
                    if cv>value:
                        value=cv
                        method='joint_cold_recovery'
            except (AssertionError,ZeroDivisionError):
                pass
        if value>FLOOR:
            value=floor24(value)
            if value<=FLOOR:
                return None
            accepted.append((ka,kb,value,method,depth))
            minimum=value if minimum is None else min(minimum,value)
            if method=='joint_cold_recovery':
                dl=Q(deriv.lo,COLD.SCALE)
                md=dl if md is None else min(md,dl)
        elif depth<11:
            m=(ka+kb)/2
            todo.extend([(m,kb,depth+1),(ka,m,depth+1)])
        else:
            return None
    accepted.sort()
    end=start
    for ka,kb,value,method,depth in accepted:
        assert ka==end and value>FLOOR
        end=kb
    assert end==4
    minimum=min(minimum,floor24(warm(Q(4))))
    return minimum,dict(method='joint_energy',gain=str(gain),energy_cells=len(accepted),
                        max_energy_depth=max(t[4] for t in accepted),
                        cold_energy_cells=sum(t[3]=='joint_cold_recovery' for t in accepted),
                        q_derivative_lower=str(md),
                        energy_partition_sha256=hashlib.sha256(repr(accepted).encode()).hexdigest())


def tile_cover(a,b,cold,raw):
    todo=[(l,r,0) for l,r in zip(V_CUTS,V_CUTS[1:])]
    todo.sort(key=lambda x:-abs((x[0]+x[1])/2-Q(179,200)))
    accepted=[]
    tested=0
    while todo:
        l,r,depth=todo.pop()
        tested+=1
        sec=sector(a,b,l,r)
        if sec:
            name,value=sec
            details=dict(method=name)
        elif raw>FLOOR:
            value,details=raw,dict(method='tilted_dual')
        else:
            correction,recovery=entropy_warm_lower(a,b,l,r)
            gain=joint_warm_gain(a,b,l,r)
            result=energy_cover(a,b,l,r,cold,correction,recovery,gain)
            value,details=(Q(-1),{}) if result is None else result
        value=floor24(value)
        if value>FLOOR:
            accepted.append((l,r,value,depth,details))
        elif depth<11:
            mid=(l+r)/2
            todo.extend([(mid,r,depth+1),(l,mid,depth+1)])
        else:
            return None,tested
    accepted.sort()
    end=Q(0)
    for l,r,_,_,_ in accepted:
        assert l==end
        end=r
    assert end==1
    assert sum(r-l for l,r,_,_,_ in accepted)==1
    return accepted,tested


def full_cover():
    code_hash=hashlib.sha256(Path(__file__).read_bytes()+Path('fast_log.py').read_bytes()).hexdigest()
    journal=Path(ARGS.checkpoint)
    assert journal.resolve().parent == Path.cwd().resolve(), 'checkpoint must stay in this directory'
    header=dict(schema=1,code_sha256=code_hash,q=[str(Q0),str(Q1)])
    cached={}; resume_end=Q(0); restored_vtested=restored_failed=0
    chain=hashlib.sha256(json.dumps(header,sort_keys=True).encode()).hexdigest()
    if ARGS.resume:
        data=journal.read_text().splitlines()
        assert json.loads(data[0])==header
        for line in data[1:]:
            row=json.loads(line)
            old_chain=row.pop('chain')
            chain=hashlib.sha256(bytes.fromhex(chain)+json.dumps(row,sort_keys=True).encode()).hexdigest()
            assert chain==old_chain
            a,b=map(Q,row['s'])
            assert a==resume_end<b
            cover=[(Q(l),Q(r),Q(value),vd,detail) for l,r,value,vd,detail in row['cover']]
            cached[a,b]=cover
            resume_end=b
            restored_vtested=row['vtested'];restored_failed=row['failed']
        out=journal.open('a')
    else:
        out=journal.open('x')
        out.write(json.dumps(header,sort_keys=True)+'\n');out.flush()
    roots=list(zip(S_CUTS,S_CUTS[1:]))
    stack=[(a,b,0) for a,b in reversed(roots)]
    endpoint=Q(0)
    tested=leaves=vtested=maxsd=maxvd=failed=0
    vtested=restored_vtested;failed=restored_failed
    counts={};areas={};minima={};gain_range=[]
    energy_cells=cold_energy_cells=max_energy_depth=0
    mind=None
    minimum=None
    digest=hashlib.sha256()
    while stack:
        a,b,depth=stack.pop()
        tested+=1
        assert tested<=12000, 'bounded s-cell budget exhausted'
        replayed=(a,b) in cached
        if b<=resume_end and not replayed:
            assert depth<26
            mid=(a+b)/2
            stack.extend([(mid,b,depth+1),(a,mid,depth+1)])
            continue
        cover=cached.get((a,b))
        cold,derivative=cold_cell(a,b)
        raw=cold+dual_correction_lower(a)
        if not replayed and (raw>FLOOR or (a>0 and b-a<=S_WIDTH)):
            cover,nt=tile_cover(a,b,cold,raw)
            vtested+=nt
            assert vtested<=250000, 'bounded v-cell budget exhausted'
            failed+=cover is None
        if cover is None:
            assert depth<26,('uncovered s strip',str(a),str(b))
            mid=(a+b)/2
            stack.extend([(mid,b,depth+1),(a,mid,depth+1)])
            continue
        assert a==endpoint
        assert cover[0][0]==0 and cover[-1][1]==1
        assert all(x[1]==y[0] for x,y in zip(cover,cover[1:]))
        assert all(l<r and value>FLOOR for l,r,value,_,_ in cover)
        if not replayed:
            row=dict(s=[str(a),str(b)],s_depth=depth,
                     cover=[[str(l),str(r),str(value),vd,detail] for l,r,value,vd,detail in cover],
                     vtested=vtested,failed=failed)
            chain=hashlib.sha256(bytes.fromhex(chain)+json.dumps(row,sort_keys=True).encode()).hexdigest()
            row['chain']=chain
            out.write(json.dumps(row,sort_keys=True)+'\n');out.flush()
        endpoint=b
        leaves+=1
        maxsd=max(maxsd,depth)
        for l,r,value,vd,detail in cover:
            method=detail['method']
            counts[method]=counts.get(method,0)+1
            areas[method]=areas.get(method,Q(0))+(b-a)*(r-l)
            if method not in minima or value<minima[method][0]:
                minima[method]=(value,[str(x) for x in (a,b,l,r)])
            maxvd=max(maxvd,vd)
            if minimum is None or value<minimum[0]:
                minimum=(value,[str(x) for x in (a,b,l,r)],detail)
            if 'gain' in detail:
                gain_range.append(Q(detail['gain']))
            if method=='joint_energy':
                energy_cells+=detail['energy_cells']
                cold_energy_cells+=detail['cold_energy_cells']
                max_energy_depth=max(max_energy_depth,detail['max_energy_depth'])
                if detail['q_derivative_lower']!='None':
                    dl=Q(detail['q_derivative_lower'])
                    mind=dl if mind is None else min(mind,dl)
            digest.update(json.dumps([*[str(x) for x in (a,b,l,r,value)],detail],sort_keys=True).encode()+b'\n')
        if ARGS.progress and leaves%100==0:
            print('accepted s',leaves,'endpoint',str(endpoint),'v tiles',sum(counts.values()),file=sys.stderr,flush=True)
    assert endpoint==SC
    assert tested==2*leaves-len(roots)
    assert sum(areas.values(),Q(0))==SC
    assert areas['cold_original_1']==Q(1,50000)
    assert areas['cold_original_2']==Q(1,62500)
    assert areas.get('cold_extra_B',Q(0))==0
    out.close()
    value,cell,detail=minimum
    assert value>FLOOR>TARGET
    return dict(status='PASS',closed_q_interval=[str(Q0),str(Q1)],
                accepted_s_cells=leaves,tested_s_cells=tested,
                accepted_v_tiles=sum(counts.values()),tested_v_tiles=vtested,
                discarded_partial_v_covers=failed,
                max_s_depth=maxsd,max_v_depth=maxvd,
                accepted_tiles_by_method=counts,
                exact_sv_area_by_method={k:str(v) for k,v in areas.items()},
                exact_total_sv_area=str(SC),exact_total_sqv_volume=str(SC*(Q1-Q0)),
                minimum_lower_exact=str(value),minimum_s_v_cell=cell,minimum_detail=detail,
                minimum_by_method={k:dict(lower_exact=str(v[0]),s_v_cell=v[1]) for k,v in minima.items()},
                gain_range=[str(min(gain_range)),str(max(gain_range))],
                energy_cells=energy_cells,cold_energy_cells=cold_energy_cells,
                max_energy_depth=max_energy_depth,minimum_cold_q_derivative_exact=str(mind),
                partition_sha256=digest.hexdigest(),journal_sha256=hashlib.sha256(journal.read_bytes()).hexdigest(),
                journal_chain=chain,journal_path=str(journal),resumed_s_strips=len(cached),
                code_and_arithmetic_sha256=code_hash)


SOURCE_AUDIT = {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': 'a8c53038192a22997cc00fc18f41615553358ccb', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': 'a8c53038192a22997cc00fc18f41615553358ccb', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 196420, 'sha256': '8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': 'a8c53038192a22997cc00fc18f41615553358ccb', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md', 'bytes': 216616, 'sha256': '452aa57493332fc16156d0a9977de0062a650798f1605b1f26a633f414db998d', 'working_file_equal_to_pin': True}], 'inherited_source_read_audit': {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '6c765e0b69787d4144d0c37b71a4c2d802f8f917', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '6c765e0b69787d4144d0c37b71a4c2d802f8f917', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 196420, 'sha256': '8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5', 'working_file_equal_to_pin': True}], 'predecessor_artifacts': {'../next-wu-explicit-cold-warm-deficit-20261204/proof.txt': 'a72a7b448fbb98f1561790345a467e2ba3e9573279014604266cbf11c3a2d341', '../next-wu-explicit-cold-warm-deficit-20261204/replay.py': 'c3a577dd35fb5b4d825036b86a927ca5761cd7af284fb38c8bc32aad9600322e', '../next-wu-explicit-cold-warm-deficit-20261204/receipt.json': 'd8381d931e4784328e83b31800fab71881c7ceac7298d48a66d08bba3f5f32db'}, 'inherited_source_read_audit': {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '48ffab4addfefa3f160ee6b6b9448a857b72efcd', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '48ffab4addfefa3f160ee6b6b9448a857b72efcd', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 130406, 'sha256': 'cecc4f68ee933eca57a6402a8b881800ca19395c278f99fe287170beb05beccb', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing', 'pin': '215ec50cd34bbfafe3a88b03651ff473afb5e2ad', 'path': 'D5/S3/Quantum/Semigroups/TwistedTwoModeOUComparison.lean', 'bytes': 6232, 'sha256': 'c4666606e3304a2a1009214ef36ee7ae5efddeae417b92a5e75f954ab7a9422b', 'working_file_equal_to_pin': True}], 'artifact_sha256': {'../next-wu-cold-warm-lower-fibers-20261204/proof.txt': '64bff000199398577ba05d0c587b367fd2f6f673417923d100e5a365502de12f', '../next-wu-cold-warm-lower-fibers-20261204/replay.py': '7c0302f7993127fdbbbc1a40b480a71516bc52129fef705a3ee145a900499e9c', '../next-wu-cold-warm-lower-fibers-20261204/receipt.json': '569e0571ab83de2d5fdf6e4a442993b340cc953ce3e0841e00e00ad66a7b6da4', '../next-wu-cold-warm-combined-fibers-20261204/proof.txt': '6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8', '../next-wu-cold-warm-combined-fibers-20261204/replay.py': '36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356', '../next-wu-cold-warm-combined-fibers-20261204/receipt.json': '2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93', '../next-wu-conditional-power-ancilla-obstruction-20261203/audit/wu-v1-Arakiv2_copy.tex': 'c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c'}, 'paper': {'author': 'Jinsong Wu', 'title': 'Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups', 'version': 'arXiv:2610.33686v1', 'url': 'https://arxiv.org/html/2610.33686v1#S3.E54', 'checked_tex_labels': ['qubit:entropy', 'qubit:energy', 'qubit:main-theorem', 'spin:relations', 'spin:state', 'spin:Sblocks', 'spin:factor', 'con:hyper', 'same:spin-lsi', 'same:alpha'], 'scope': 'Cubic exponent s=3, cap beta=12 log 2, two CAR signs -1, root odds 2 and 16; not the deformation q in the paper title. The finite signed-spin LSI is a sufficient condition for Conjecture 3.14, not the full conjecture.'}}}}


ADDITIONAL_UNCHANGED_AST_SHA256 = {'variable_warm_gain': '22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e', 'cap_derivative': '9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe', 'entropy_warm_lower': 'f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da', 'energy_cover': '6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557', 'predecessor_cold_formula': '346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6'}

PREDECESSOR_UNCHANGED_AST_SHA256 = {'sqrt_up': 'ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d', 'hellinger_tile': '211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313', 'log_series': '4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959', 'logs': '4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96', 'cube_up': '9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682', 'entropy_lower': 'aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2', 'entropy_upper': 'ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04', 'alpha_lower_times': '3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4', 'alpha_upper_times': 'e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab', 'cold_cell': '94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148', 'dual_correction_lower': '69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec', 'kl_tile': 'f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996', 'recovery_correction_lower': '634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4', 'floor24': 'db652a45483e49929177218ecf5937416c5738ed765fd6ade2e55304ee3bc583', 'ceil24': 'd121eacf58b026479b6c8463e5252d7bb1a4fe9481aac3637b17c55e2ab22ea1', 'algebra_audit': '9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52', 'warm_point_enclosures': '72d37a4dd2c5950233c82b387dd2588b0ed64005ed13538a56b37056cfee98c6', 'variable_warm_gain': '22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e', 'coupled_thermal_residual': 'b143545137f326f5388eca80795c6a7aad424caec19d08a92b5cca3070cff638', 'residual_warm_gain': '390b002805272d6f3371c85dc2bf813ba5c1efbe1a8333923339d035558f80bd', 'cap_derivative': '9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe', 'cold_formula': 'a9c7cd564626e82f2a8bc960f549580e74658d51947cc694ca725d97d23476f5', 'predecessor_cold_formula': '346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6', 'sector': '4da353b6c9bcecc02541bbd702f309e6cd7c312be9cced5b44100f0db15ee5db', 'entropy_warm_lower': 'f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da', 'energy_cover': '6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557', 'full_cover': 'f707f45a4d9b4b6d6d0c4aebf5ec0d4db84402a0f574f4609a93ffd7a6a7719f', 'analytic_audit': '8d1dae85afbb5bfd20d2035d18b9935b08dadc0020da43be60f1ac70d795e540', 'direct_recovery_interval': 'bbcb093349522004a92562c145a428a773273a9f6a142b62f9f512c7a7d211c1', 'coupling_audit': '8e02af1dd2cd0f83e7d168ca94a7314701e55ce0be18c7146cb0788aa8c8339f', 'relative_gain_expression': 'b49a4e9413c0768a7ebef10e1e02593cf9fad8edc8db0adbdc77f8ed3314f71c', 'new_gain_audit': '6be3154afe37faadfc8590404e12c3ddab730dbd002b7642c290d5ed53c26529'}


def provenance_audit():
    import ast
    def digest(node):
        return hashlib.sha256(ast.dump(node,include_attributes=False).encode()).hexdigest()
    own=ast.parse(Path(__file__).read_text())
    actual={node.name:digest(node) for node in own.body
            if isinstance(node,ast.FunctionDef) and node.name in INHERITED_FUNCTION_AST_SHA256}
    assert actual==INHERITED_FUNCTION_AST_SHA256 and len(actual)==14
    assert digest(ast.parse(COLD_SOURCE))==COLD_PREFIX_AST_SHA256
    extra={node.name:digest(node) for node in own.body
        if isinstance(node,ast.FunctionDef) and node.name in ADDITIONAL_UNCHANGED_AST_SHA256}
    assert extra==ADDITIONAL_UNCHANGED_AST_SHA256
    pinned={node.name:digest(node) for node in own.body
        if isinstance(node,ast.FunctionDef) and node.name in PREDECESSOR_UNCHANGED_AST_SHA256 and node.name != 'full_cover'}
    assert pinned=={k:v for k,v in PREDECESSOR_UNCHANGED_AST_SHA256.items() if k!='full_cover'}
    new={node.name:digest(node) for node in own.body
        if isinstance(node,ast.FunctionDef) and node.name in
        ('joint_thermal_bounds','joint_warm_gain','joint_coupling_audit')}
    return dict(status='PASS',unchanged_inherited_functions=actual,
                verbatim_cold_prefix_ast_sha256=COLD_PREFIX_AST_SHA256,additional_unchanged_functions=extra,
                immediate_predecessor_unchanged_functions=pinned,new_functions=new,
                runtime_log_replacement='fast_log.fixed_logs, see fast_log_audit',
                runtime_cold_replacement='sharp_cold_formula; orthogonal thermal floor, trace and graph angle; sharpening.txt',
                modified_cover='same closed energy/occupation cover with analytically sharpened signed cold parameters')


def analytic_audit():
    # The original entropy-dual hypotheses, unchanged from the predecessor.
    assert CEXP.numerator**765*2**3976>CEXP.denominator**765
    assert 2*THETA/Q(255,1456)==Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA==272-LAMBDA
    assert 0<CEXP*TILT<1 and TILT>1
    assert CEXP*TILT+(1-CEXP*TILT)*SC<Q(1,16)
    assert L2>Q(1,2) and FLOOR>TARGET
    assert Q0<Q1<=Q(629,10000)
    def mul(a,b):
        z=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                z[i+j]+=x*y
        return z
    def diff(a):
        return [i*a[i] for i in range(1,len(a))]
    p=mul([1,-2,1],[1,4,1])
    den=[1,1,1]
    lhs=mul(diff(p),den)
    rhs=mul(p,diff(den))
    assert [x-2*y for x,y in zip(lhs,rhs)]==[0,-18,0,18,0,0]
    # This identity proves f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3.
    box=[Q(7,5000),Q(3,2000),Q(22,25),Q(47,50)]
    box_gain=variable_warm_gain(*box)
    assert box_gain==Q(15463,500000)>Q(3,100)
    s,v,q=Q(143,100000),Q(91,100),Q(657,10000)
    oldlo,oldhi=warm_point_enclosures(s,v,q)
    coldold=COLD.cell_bounds(s,s,v,v,q,q,Q(2),Q(17,8))[1]
    gain=variable_warm_gain(s,s,v,v)
    assert gain==Q(36651,1000000)
    newlo,newhi=oldlo+THETA*gain*s*(1-s)*v,oldhi+THETA*gain*s*(1-s)*v
    assert oldhi<-Q(3,10_000_000) and coldold.hi<0
    assert newlo>Q(1,50000)
    return dict(status='PASS',directed_spectral_gap_derivative_identity='PASS',
                entropy_dual_hypotheses='PASS',
                uniform_warm_gain=dict(s=[str(x) for x in box[:2]],v=[str(x) for x in box[2:]],
                    exact_gain=str(box_gain),simple_proved_energy_coefficient='203/100',
                    all_warm_energies=True),
                same_point_improvement=dict(q=str(q),s=str(s),v=str(v),
                    old_warm_enclosure=[str(floor24(oldlo)),str(ceil24(oldhi))],
                    old_16_bin_cold_floor_enclosure=coldold.show(),
                    new_gain=str(gain),
                    new_warm_enclosure=[str(floor24(newlo)),str(ceil24(newhi))],
                    new_strict_floor='1/50000',
                    interpretation='sufficient estimates at the same coordinates, not physical attainment or a negative state'))



def direct_recovery_interval(s,v):
    """Two-sided enclosure of the unchanged complete recovery maximum.

    Used only for the uniform analytic improvement witness, interior to
    the probability domain. The full cover retains the inherited tile
    lower bounds, which also handle all its boundary cases.
    """
    p0,r0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,r1=s*v,s*v*(2-v)
    def H(p,r):
        return (p.sqrt()-r.sqrt())**2+((1-p).sqrt()-(1-r).sqrt())**2
    def KL(p,r):
        return p*(p/r).log()+(1-p)*((1-p)/(1-r)).log()
    old=s*(1-s)*v**2*(1-v)**2
    hel=s*H(p0,r0)+(1-s)*H(p1,r1)
    kl=s*KL(p0,r0)+(1-s)*KL(p1,r1)
    return I(max(old.lo,hel.lo,kl.lo),max(old.hi,hel.hi,kl.hi),raw=True)


def coupling_audit():
    Q0,Q1=Q(629,10000),Q(643,10000)
    sa,sb,vl,vr=Q(14999,10**7),Q(15001,10**7),Q(8999,10**4),Q(9001,10**4)
    ka,kb=Q(51,25),Q(41,20)
    s,v=I(sa,sb),I(vl,vr)
    u=s*(1-s)*v
    recovery=COLD.ALPHA*direct_recovery_interval(s,v)
    old=predecessor_cold_formula(sa,sb,vl,vr,Q0,Q0,ka,kb)+recovery
    new=cold_formula(sa,sb,vl,vr,Q0,Q0,ka,kb)+recovery
    residual,tmin,trace=coupled_thermal_residual(s,v,kb)
    residual_ratio=residual/u
    derivative=cold_formula(sa,sb,vl,vr,Q0,Q1,ka,kb,True)
    assert Q(old.hi,COLD.SCALE)<-Q(1,100000)
    assert Q(new.lo,COLD.SCALE)>Q(3,5000)
    assert Q(residual_ratio.hi,COLD.SCALE)<Q(51,1000)
    assert Q(derivative.lo,COLD.SCALE)>Q(1,80)
    # The witness is separated from boundary/domain ambiguity on its
    # entire closed rectangle, not merely evaluated at a midpoint.
    assert sa<sb and vl<vr and ka<kb and Q0<Q1
    return dict(status='PASS',finite_residual_updates=3,
        projection_identity='p=||A_perp||^2+||F||^2+2u-2|Tr(LC)|^2',
        trace_identity='t Tr(LC)=-Tr((A+F)C)',
        witness=dict(s=[str(sa),str(sb)],v=[str(vl),str(vr)],
            q=str(Q0),energy_ratio=[str(ka),str(kb)],
            old_joint_enclosure=old.show(),new_joint_enclosure=new.show(),
            identical_complete_recovery_enclosure=recovery.show(),
            refined_residual_ratio_enclosure=residual_ratio.show(),
            refined_cold_q_derivative_enclosure=derivative.show(),
            old_upper_less_than='-1/100000',new_lower_greater_than='3/5000',
            residual_ratio_upper_less_than='51/1000',
            q_derivative_lower_greater_than='1/80',
            interpretation='uniform sufficient bin-floor comparisons; no physical attainment or negative state asserted'),
        residual_usage='only cold beta,tau,d; positive theta*ka*u remains total energy',
        variable_warm_gain='unchanged predecessor',recovery='unchanged max of old,Hellinger,KL')


ANTECEDENT_ARTIFACT_AUDIT = {'directory': '/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/next-wu-full-slab-below-629-20261204', 'proof.txt': '07d804e2f6c75e189e4f479d406e0917b6638ebfd82960854c446cc19fc80261', 'replay.py': 'e7a2f43e4db2174578aaaf00f9e4577a330d1e45bee910fb6cce3e7bc83f2685', 'receipt.json': '71081b9e83ddb8c5349e4b25ebe1decab264694045e4b71dbb5e7518f10daf3f', 'independent/audit.txt': '316c7416c624ad95363ab6aecfb71ce902a458ca163f84a641cee12fd4082472', 'independent/replay-receipt.json': 'fad7ffb623edee8e945e630840e1d870a154c7b5305d83595493e8a2fc84dc4a', 'actual_pre_run_hash_checks': 'PASS', 'fresh_inherited_replay': 'inherited-replay.json', 'fresh_replay_nonobservational_fields_equal': True, 'scope': 'immediate antecedent audited PASS as recorded in theory Section 71.9; no independent audit claimed for current extension'}


def relative_gain_expression(s,v,cap,kind):
    """Two-sided interval for the explicit scalar sufficient gain function.

    Used for a uniform witness only. The cover uses certified rounded
    constant gains and independently checked whole-tile domains.
    """
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    if kind=='original':
        w=I(cap)*u
        t=(1-s-u-w).sqrt()
        delta=eta.sqrt()+w.sqrt()+1-t
    else:
        w,t,delta=coupled_thermal_residual(s,v,cap)
    beta=t/3-w.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert 2*eps.hi<COLD.SCALE
    offsq=9-18*delta**2
    assert offsq.lo>0
    off=offsq.sqrt()-2*eps*I(Q(9,2)*cap).sqrt()
    if kind=='orthogonal':
        orth=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*((8*eta+9*w)/u).sqrt()
        off=I(max(off.lo,orth.lo),max(off.hi,orth.hi),raw=True)
    assert off.lo>0
    z=I(2).sqrt()*(eta.sqrt()/beta).cbrt()
    assert z.hi<COLD.SCALE
    f=(1-z)**2*(1+4*z+z**2)/(9*(1+z+z**2)**2)
    return (f*off**2/4).cap(cap-2)


def new_gain_audit():
    sa,sb=Q(14999,10**7),Q(15001,10**7)
    va,vb=Q(8999,10**4),Q(9001,10**4)
    s,v=I(sa,sb),I(va,vb)
    cap=Q(21,10)
    old=relative_gain_expression(s,v,cap,'original')
    residual=relative_gain_expression(s,v,cap,'residual')
    orth=relative_gain_expression(s,v,cap,'orthogonal')
    assert Q(old.hi,COLD.SCALE)<Q(17,500)
    assert Q(residual.lo,COLD.SCALE)>Q(21,500)
    assert Q(orth.lo,COLD.SCALE)>Q(11,200)
    assert Q(orth.lo-old.hi,COLD.SCALE)>Q(21,1000)
    gain,records=residual_warm_gain(sa,sb,va,vb,details=True)
    assert gain>Q(11,200)
    return dict(status='PASS',s=[str(sa),str(sb)],v=[str(va),str(vb)],
        comparison_cap=str(cap),original_gain_expression=old.show(),
        residual_gain_expression=residual.show(),orthogonal_gain_expression=orth.show(),
        original_gain_upper_less_than='17/500',residual_gain_lower_greater_than='21/500',
        orthogonal_gain_lower_greater_than='11/200',
        orthogonal_minus_original_lower_greater_than='21/1000',
        rounded_all_energy_gain=str(gain),proved_simple_energy_floor='E >= (411/200) u',
        finite_cap_records=records,
        new_inequality='||Off_P D|| >= sqrt(1-4 eps^2)||Off_Q D|| - 2 eps||Diag_Q D||',
        diagonal_residual_bound='||Diag_Q D_w||^2 <= 8 eta + 9 w3',
        interpretation='uniform sufficient gain expressions; no state attainability or negative physical state asserted')


def joint_coupling_audit():
    # A formal polynomial identity for the unconstrained square completion.
    # Variables are d,kappa,a,b,x; exact integer coefficient dictionaries.
    def add(p,q,scale=1):
        z=p.copy()
        for key,c in q.items():
            z[key]=z.get(key,0)+scale*c
            if z[key]==0:del z[key]
        return z
    def mul(p,q):
        z={}
        for x,c in p.items():
            for y,e in q.items():
                key=tuple(a+b for a,b in zip(x,y))
                z[key]=z.get(key,0)+c*e
        return {key:c for key,c in z.items() if c}
    var=[{tuple(int(i==j) for j in range(5)):1} for i in range(5)]
    d,k,a,b,x=var
    den=add(d,mul(k,mul(b,b)))
    ax=add(a,mul(b,x),-1)
    total=add(mul(d,mul(x,x)),mul(k,mul(ax,ax)))
    square=add(mul(den,x),mul(k,mul(a,b)),-1)
    identity=add(add(mul(den,total),mul(square,square),-1),mul(k,mul(mul(a,a),d)),-1)
    assert identity=={}
    assert 1-6*SC==Q(431,500)>0
    sa,sb=Q(14999,10**7),Q(15001,10**7)
    va,vb=Q(8999,10**4),Q(9001,10**4)
    s,v=I(sa,sb),I(va,vb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    cap=Q(21,10)
    old_gain=residual_warm_gain(sa,sb,va,vb)
    new_gain,records=joint_warm_gain(sa,sb,va,vb,True)
    R,w,t,trace2=joint_thermal_bounds(s,v,cap)
    oldw,_,_=coupled_thermal_residual(s,v,cap)
    old_diag=(8*eta+9*oldw)/u
    new_diag=9*R/u
    assert old_gain==Q(55047,10**6)
    assert new_gain>Q(69,1000)
    assert new_gain-old_gain>Q(13,1000)
    assert Q(old_diag.lo,COLD.SCALE)>Q(17,10)
    assert Q(new_diag.hi,COLD.SCALE)<1
    assert Q(trace2.hi,COLD.SCALE)<Q(1,3000)
    return dict(status='PASS',
        new_identity='(a+t)c=-Tr((A-aL+B-tL)(C-cL))',
        trace_bound='|c|^2 <= 2*r*u/(1-s-u+r)',
        residual_coercivity='E >= p >= 2u+[1-4u/(1-s-u)]r',
        diagonal_norm_bound='||Diag_Q D_w||^2 <= 9r',
        offdiagonal_norm_bound='||Off_Q D_w||^2 >= 9(u-|c|^2)',
        square_completion_polynomial_identity='PASS',
        positive_part_proof='weighted Cauchy-Schwarz, a <= (a-bx)_+ + bx',
        global_small_s_denominator_lower='431/500',
        s=[str(sa),str(sb)],v=[str(va),str(vb)],comparison_cap=str(cap),
        old_rounded_all_energy_gain=str(old_gain),new_rounded_all_energy_gain=str(new_gain),
        simple_proved_energy_coefficient='2069/1000',
        new_minus_old_gain_lower_greater_than='13/1000',
        old_diagonal_norm_square_over_u=old_diag.show(),
        new_diagonal_norm_square_over_u=new_diag.show(),
        joint_residual_ratio=(R/u).show(),trace_ratio_square=trace2.show(),
        finite_cap_records=records,all_complex_psd_ranks=True,all_warm_energies=True,
        interpretation='whole-rectangle sufficient bounds for the same physical energy and residual; no state attainment asserted')


def main():
    resource.setrlimit(resource.RLIMIT_CPU,(ARGS.cpu_limit,ARGS.cpu_limit))
    started=time.monotonic()
    provenance=provenance_audit()
    analytic=analytic_audit()
    audit=algebra_audit()
    audit['used_energy_gain_coefficient']='maximum of inherited and new combined-residual direct and square-completion gains'
    coupling=coupling_audit()
    new_gain=new_gain_audit()
    joint_audit=joint_coupling_audit()
    result=full_cover()
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert min(large_e,large_s)>FLOOR
    result.update(fast_log_audit=FAST_LOG_AUDIT, recovery=json.loads(Path('recovery.json').read_text()),strict_full_fiber_margin=str(TARGET),
                  verification='analytic physical signed proof plus exact rational interval replay; no Lean or official acceptance claim',
                  root_odds=[2,16],physical_jumps=['|0><1| tensor I','diag(1,-1) tensor |0><1|'],
                  scope='all complex trace-one PSD two-mode densities; all warm occupations and energies, joint multiplicities, phases and ranks 1-4',
                  predecessor_closed_q_interval=['57/1000','271/4000'],
                  predecessor_strict_margin=str(TARGET),
                  combined_closed_q_interval=[str(Q0),'271/4000'],
                  lower_endpoint_extension=str(Q(57,1000)-Q0),
                  provenance_audit=provenance,source_read_audit=SOURCE_AUDIT,
                  inherited_all_energy_sectors=[dict(name=n,s=[str(a),str(b)],v=[str(l),str(r)],q=[str(ql),str(qr)],strict_margin=str(m)) for n,a,b,l,r,ql,qr,m in SECTORS if ql<=Q0<=Q1<=qr],
                  inherited_sector_certificates_newly_replayed=False,
                  excluded_sector='cold_extra_B: q>=8/125 does not contain the new whole q slab',
                  inherited_variable_gain_audit=analytic,inherited_residual_coupling_audit=coupling,
                  inherited_relative_gain_audit=new_gain,antecedent_artifact_audit=ANTECEDENT_ARTIFACT_AUDIT,
                  new_combined_residual_audit=joint_audit,
                  new_gain_caps=['41/20','21/10','11/5'],
                  computational_budget=dict(cpu_seconds_hard_limit=ARGS.cpu_limit,max_tested_s_cells=12000,max_tested_v_tiles=250000,
                    max_s_depth=26,max_v_depth=11,max_energy_depth=11),
                  all_tile_floors_exceed=str(FLOOR),
                  large_energy_lower_exact=str(large_e),
                  inherited_large_s_lower_exact=str(large_s),
                  literal_CAR_audit=audit,
                  elapsed_seconds_display_only=time.monotonic()-started,
                  python_version=sys.version.split()[0],
                  maximum_resident_set_size_platform_units=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  resource_platform=sys.platform,
                  arithmetic='integer and rational outward intervals, roots and logarithm series; no floating mathematical decisions',
                  implementation='standard library; one CPU process; writes local resumable partition only; no network or subprocesses',
                  replay_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(result,indent=2))


from fast_log import install_fast_logs, arithmetic_audit
FAST_LOG_AUDIT=arithmetic_audit()
install_fast_logs(globals())

def sharp_cold_formula(sa,sb,va,vb,qa,qb,ka,kb,derivative=False):
    """Sharper orthogonal thermal floor and graph angle; see sharpening.txt.

    The q derivative is that of the same explicit sufficient expression,
    with the coupled thermal residual from E<=kb*u; theta*ka*u stays total energy. It proves continuum
    monotonicity when used over [Q0,Q1]; no derivative of rho is taken.
    """
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    _,ebar,tmin,_=joint_thermal_bounds(s,v,kb)
    beta=(tmin-I(8).sqrt()*ebar.sqrt())/3
    assert beta.lo>eta.sqrt().hi
    gap=beta-eta.sqrt()
    dg=(gap**2+4*u).sqrt()
    eps=(2*u/(dg*(dg+gap))).sqrt().cap(s.sqrt()/beta)
    assert eps.hi<COLD.SCALE
    g=eps/(1-eps**2).sqrt()
    m=beta**2-eta
    assert m.lo>0
    kap=(1-s-m)/m
    assert kap.lo>=COLD.SCALE
    assert (1-s-eta-2*m).lo>0
    rootk=kap.sqrt()
    tau0=(1+I(8).sqrt())/3
    tau=tau0*(1-s-u).sqrt()+(2-tau0**2).sqrt()*ebar.sqrt()
    zz=tau*(ebar/2).sqrt()+s/2
    d=2*zz*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<COLD.SCALE//2
    aa=(xi*(1-xi)).sqrt()
    bb,cc=1-xi,xi
    f1=bb+cc*rootk+aa*g
    f2=bb*rootk+cc+aa*g
    over=272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2)
    bd=bb+2*aa*eps+cc*eps**2
    cd=cc+2*aa*eps+bb*eps**2
    ld=aa*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt()
    cb,ccross=256*er**2+16*er,256*er+16*er**2
    cross=cb*B**2+ccross*C**2+272*eta*L**2
    base=COLD.CC-COLD.LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    if not derivative:
        H=s*COLD.entropy((1-s)*v)+(1-s)*COLD.entropy(s*v)
        return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)
    dx=1/(1-2*s)
    da=dx*(1-2*xi)/(2*aa)
    df1=-dx+dx*rootk+da*g
    df2=-dx*rootk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*bb)+80*aa*dx)+s*(352*f1*df1+192*f2*df2+(1088*rootk-544)*aa*da)
    dB=cap_derivative(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_derivative(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_derivative(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*ccross*C*dC+544*eta*L*dL
    dbase=-COLD.LAM+544*(xi-s)/(1-2*s)
    return COLD.GAMMA*(dbase-dover-dcross)

INHERITED_COLD_FORMULA=cold_formula
cold_formula=sharp_cold_formula

if __name__=='__main__':
    main()
