"""Exact physical obstruction to a proposed warm-density-pinch comparison.

Standard library only. This certifies a proof-route obstruction, NOT a
negative Wu deficit. No repository access, network, subprocesses, or builds.
Run: python3 -B exact_pinching_obstruction.py > exact-receipt.json
Every sign uses outward integer/fraction intervals. The whole computation
is bounded by 3 four-dimensional matrices and finite Sturm bisections.
"""
from fractions import Fraction as Q
from math import gcd, isqrt, lcm
import hashlib
import json
from pathlib import Path

SCALE=10**70
BITS=195
LOG_TERMS=90


def ceildiv(a,b):
    return -((-a)//b)


def icbrt(n):
    assert n>=0
    if n==0: return 0
    x=1 << ((n.bit_length()+2)//3)
    while True:
        y=(2*x+n//(x*x))//3
        if y>=x: break
        x=y
    assert x**3<=n<(x+1)**3
    return x


class I:
    __slots__=('lo','hi')
    def __init__(self,a=0,b=None,raw=False):
        if raw:
            self.lo,self.hi=a,b
        else:
            a=Q(a); b=a if b is None else Q(b)
            self.lo=(a.numerator*SCALE)//a.denominator
            self.hi=ceildiv(b.numerator*SCALE,b.denominator)
        assert self.lo<=self.hi
    @staticmethod
    def lift(x): return x if isinstance(x,I) else I(x)
    def __add__(self,y):
        y=I.lift(y);return I(self.lo+y.lo,self.hi+y.hi,raw=True)
    __radd__=__add__
    def __neg__(self): return I(-self.hi,-self.lo,raw=True)
    def __sub__(self,y): return self+-I.lift(y)
    def __rsub__(self,y): return I.lift(y)+-self
    def __mul__(self,y):
        y=I.lift(y)
        z=[self.lo*y.lo,self.lo*y.hi,self.hi*y.lo,self.hi*y.hi]
        return I(min(z)//SCALE,ceildiv(max(z),SCALE),raw=True)
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0 or self.hi<0
        return I(SCALE*SCALE//self.hi,ceildiv(SCALE*SCALE,self.lo),raw=True)
    def __truediv__(self,y): return self*I.lift(y).inv()
    def __rtruediv__(self,y): return I.lift(y)*self.inv()
    def sqrt(self):
        assert self.lo>=0
        a=isqrt(self.lo*SCALE);b=isqrt(self.hi*SCALE)
        return I(a,b+(b*b<self.hi*SCALE),raw=True)
    def cbrt(self):
        assert self.lo>=0
        a=icbrt(self.lo*SCALE*SCALE);b=icbrt(self.hi*SCALE*SCALE)
        return I(a,b+(b**3<self.hi*SCALE*SCALE),raw=True)
    def log(self):
        assert self.lo>0
        return I(logq(Q(self.lo,SCALE))[0],logq(Q(self.hi,SCALE))[1])
    def show(self): return [str(Q(self.lo,SCALE)),str(Q(self.hi,SCALE))]
    def coarse(self,n=10**12):
        return [str(Q(self.lo*n//SCALE,n)),str(Q(ceildiv(self.hi*n,SCALE),n))]


def logunit(x):
    assert 1<=x<=2
    z=(x-1)/(x+1);z2=z*z;power=z;low=Q(0)
    for j in range(LOG_TERMS):
        low+=2*power/(2*j+1);power*=z2
    high=low+2*power/((2*LOG_TERMS+1)*(1-z2))
    return low,high


LN2=logunit(Q(2))


def logq(x):
    assert x>0
    k=0
    while x>=2: x/=2;k+=1
    while x<1: x*=2;k-=1
    a,b=logunit(x)
    c,d=LN2 if k>=0 else LN2[::-1]
    return a+k*c,b+k*d


# Exact Gaussian rational arithmetic, used to construct the physical density
# and its exact characteristic polynomial; no floating point is used.
def xc(a=0,b=0): return Q(a),Q(b)
def xa(x,y): return x[0]+y[0],x[1]+y[1]
def xm(x,y): return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def xconj(x): return x[0],-x[1]
def xscale(x,a): return x[0]*a,x[1]*a

def xmatmul(A,B):
    return [[sumx([xm(A[i][k],B[k][j]) for k in range(4)]) for j in range(4)] for i in range(4)]
def sumx(xs):
    r=xc()
    for x in xs:r=xa(r,x)
    return r

def xtrace(A):
    z=sumx([A[i][i] for i in range(4)])
    assert z[1]==0
    return z[0]


def primitive(p):
    while len(p)>1 and p[-1]==0:p.pop()
    d=lcm(*(v.denominator for v in p))
    ns=[int(v*d) for v in p]
    g=0
    for n in ns:g=gcd(g,abs(n))
    return [Q(n//g) for n in ns] if g else [Q(0)]

def prem(p,q):
    p=p[:]
    while len(p)>=len(q) and p!=[0]:
        a=p[-1]/q[-1];k=len(p)-len(q)
        for j in range(len(q)):p[k+j]-=a*q[j]
        while len(p)>1 and p[-1]==0:p.pop()
    return p

def peval(p,x):
    out=Q(0)
    for a in p[::-1]:out=out*x+a
    return out

def sturm(p):
    seq=[primitive(p[:]),primitive([j*p[j] for j in range(1,len(p))])]
    while len(seq[-1])>1:
        r=primitive([-x for x in prem(seq[-2],seq[-1])])
        assert r!=[0], 'The explicit matrices must have simple spectra.'
        seq.append(r)
    return seq

def variations(seq,x):
    vals=[peval(p,x) for p in seq]
    signs=[1 if v>0 else -1 for v in vals if v]
    return sum(a!=b for a,b in zip(signs,signs[1:]))

def characteristic(A):
    powers=[];P=A
    for k in range(4):
        powers.append(xtrace(P))
        if k<3:P=xmatmul(P,A)
    e=[Q(1)]
    for k in range(1,5):
        e.append(sum((-1)**(j-1)*e[k-j]*powers[j-1] for j in range(1,k+1))/k)
    return [e[4],-e[3],e[2],-e[1],Q(1)]

def isolate(A):
    p=characteristic(A);seq=sturm(p)
    assert peval(p,Q(0))>0 and peval(p,Q(1))>0
    def count(a,b): return variations(seq,a)-variations(seq,b)
    assert count(Q(0),Q(1))==4
    stack=[(Q(0),Q(1),4)];out=[];nodes=0
    while stack:
        a,b,n=stack.pop();nodes+=1
        assert nodes<2000
        if n==0:continue
        if n==1:
            for _ in range(BITS):
                m=(a+b)/2
                assert peval(p,m)!=0
                if count(a,m)==1:b=m
                else:a=m
            assert count(a,b)==1 and b-a<=Q(1,2**BITS)
            out.append((a,b));continue
        m=(a+b)/2;assert peval(p,m)!=0
        left=count(a,m)
        stack.extend([(m,b,n-left),(a,m,left)])
    out.sort()
    assert len(out)==4 and all(out[i][1]<out[i+1][0] for i in range(3))
    return out,[str(v) for v in p]


class C:
    __slots__=('r','s')
    def __init__(self,r=0,s=0):self.r,self.s=I.lift(r),I.lift(s)
    @staticmethod
    def lift(x):return x if isinstance(x,C) else C(x)
    def __add__(self,z):
        z=C.lift(z);return C(self.r+z.r,self.s+z.s)
    __radd__=__add__
    def __neg__(self):return C(-self.r,-self.s)
    def __sub__(self,z):return self+-C.lift(z)
    def __mul__(self,z):
        z=C.lift(z);return C(self.r*z.r-self.s*z.s,self.r*z.s+self.s*z.r)
    __rmul__=__mul__
    def conj(self):return C(self.r,-self.s)

def mm(A,B):
    return [[sum((A[i][k]*B[k][j] for k in range(4)),C()) for j in range(4)] for i in range(4)]
def madd(A,B):return [[A[i][j]+B[i][j] for j in range(4)] for i in range(4)]
def mscale(A,c):return [[A[i][j]*c for j in range(4)] for i in range(4)]
def eye(c=1):return [[C(c if i==j else 0) for j in range(4)] for i in range(4)]
def dagger(A):return [[A[j][i].conj() for j in range(4)] for i in range(4)]
def tr(A):
    z=sum((A[i][i] for i in range(4)),C())
    assert z.s.lo<=0<=z.s.hi
    return z.r

def power_root(A,intervals,square_root=False):
    M=[[C(*A[i][j]) for j in range(4)] for i in range(4)]
    ls=[I(a,b) for a,b in intervals];Y=eye(0)
    for i in range(4):
        P=eye();den=I(1)
        for j in range(4):
            if j==i:continue
            P=mm(P,madd(M,eye(-ls[j])))
            den=den*(ls[i]-ls[j])
        Y=madd(Y,mscale(P,(ls[i].sqrt() if square_root else ls[i].cbrt())/den))
    return M,Y


Jc=[[C(1 if (i,j) in [(0,2),(1,3)] else 0) for j in range(4)] for i in range(4)]
Jw=[[C(1 if (i,j)==(0,1) else -1 if (i,j)==(2,3) else 0) for j in range(4)] for i in range(4)]


def energy(M,Y,J,t):
    Js=dagger(J);Y2=mm(Y,Y)
    field=madd(mscale(mm(J,Js),t**3),mm(Js,J))
    mixed1=tr(mm(mm(mm(Y2,J),Y),Js))
    mixed2=tr(mm(mm(mm(Y,J),Y2),Js))
    return Q(9,4*(1+t**3))*(tr(mm(M,field))-t*t*mixed1-t*mixed2)


def analyze(A):
    intervals,char=isolate(A)
    M,Y=power_root(A,intervals)
    ent=sum((I(a,b)*I(a,b).log() for a,b in intervals),I(0))
    d=[Q(1,36873),Q(8,36873),Q(4096,36873),Q(32768,36873)]
    rel=ent-sum((I(A[i][i][0])*I(d[i]).log() for i in range(4)),I(0))
    ew=energy(M,Y,Jw,2);ec=energy(M,Y,Jc,16)
    alpha=I(Q(255,1456))/I(*LN2)
    return {'roots':intervals,'characteristic':char,'Ew':ew,'Ec':ec,
            'relative_entropy':rel,'intrinsic_negative_entropy':ent,
            'deficit':ew+ec-alpha*rel}


def main():
    # Cold-first order 00,01,10,11. Every entry below is a Gaussian integer.
    A=[[xc(40),xc(),xc(),xc()],
       [xc(0,1),xc(1),xc(),xc()],
       [xc(-50,60),xc(-180,-320),xc(80),xc()],
       [xc(-880,-90),xc(-110,160),xc(-140,100),xc(100)]]
    A=[[xscale(z,(17,20,17,20)[i]) for z in row] for i,row in enumerate(A)]
    As=[[xconj(A[j][i]) for j in range(4)] for i in range(4)]
    B=xmatmul(A,As);T=xtrace(B)
    assert T==386952900
    rho=[[xscale(z,1/T) for z in row] for row in B]
    q=rho[0][0][0]+rho[1][1][0]
    w=rho[0][0][0]+rho[2][2][0]
    assert Q(1,10240)<q<Q(2724999,50000000)<Q(271,4000)
    assert Q(1,13)<w<Q(3,20)
    # A has strictly positive diagonal, so AA*/T is faithful, with rank four.
    detA=40*1*80*100*17*20*17*20
    assert detA==36992000000
    Pc=[[rho[i][j] if i//2==j//2 else xc() for j in range(4)] for i in range(4)]
    Pw=[[rho[i][j] if i%2==j%2 else xc() for j in range(4)] for i in range(4)]
    r,pw,pc=analyze(rho),analyze(Pw),analyze(Pc)
    delta_difference=r['deficit']-pw['deficit']
    cold_gain=r['Ec']-pw['Ec'];warm_gain_w=r['Ew']-pw['Ew']
    signed_warm_gain=r['Ew']-pc['Ew']
    alpha=I(Q(255,1456))/I(*LN2)
    H=r['intrinsic_negative_entropy']-pw['intrinsic_negative_entropy']
    direct_difference=cold_gain+warm_gain_w-alpha*H
    assert delta_difference.hi < -SCALE*Q(9,10000)
    assert direct_difference.hi < -SCALE*Q(9,10000)
    assert r['deficit'].lo > SCALE*Q(27,10000)
    assert pw['deficit'].lo > SCALE*Q(36,10000)
    assert cold_gain.lo>0 and warm_gain_w.lo>0 and signed_warm_gain.lo>0
    # Exact checks of spectral/physical occupation necessary constraints.
    ev=[I(a,b) for a,b in r['roots']]
    assert ev[0].lo>0
    assert (ev[0]+ev[1]).hi<min(q,w)*SCALE
    assert (ev[2]+ev[3]).lo>max(q,w)*SCALE
    assert (I(1)-ev[3]+ev[0]).hi<(q+w)*SCALE
    assert (ev[3]-ev[0]).lo>abs(q-w)*SCALE
    # Test the actual occupation/signed-gain certificate, not independent
    # optimizing summaries: all quantities below come from this same rho.
    _,V=power_root(rho,r['roots'],square_root=True)
    v=sum((V[i][j].r*V[i][j].r+V[i][j].s*V[i][j].s
           for i in range(2) for j in range(2,4)),I(0))
    qi,bi=I(q),I(1-q)
    entries=[qi-v,v,v,bi-v]
    products=[qi*qi,qi*bi,bi*qi,bi*bi]
    assert all(x.lo>0 for x in entries)
    mutual=sum((x*(x/y).log() for x,y in zip(entries,products)),I(0))
    gamma=Q(9,16388)
    cc=1-alpha/gamma*I(Q(4097,4096)).log()
    m1=(qi*(qi-v)*(bi-v)).cbrt()
    m2=(bi*(qi-v)*(bi-v)).cbrt()
    measured=gamma*(cc-Q(1056,273)*qi+256*(qi-m1)+16*(qi-m2))+alpha*mutual
    wx,wy=I(w).cbrt(),I(1-w).cbrt()
    gap=2*wx-wy
    e_w=Q(1,4)*gap*gap*(2*wx+wy)
    theta=Q(71,156)
    occupation_gain_bound=measured+theta*e_w+(1-theta)*signed_warm_gain
    full_energy_bound=measured+theta*r['Ew']+(1-theta)*signed_warm_gain
    assert occupation_gain_bound.hi < -SCALE*Q(1,50000)
    assert full_energy_bound.lo > 0
    report={'status':'PASS_EXACT_PHYSICAL_PINCHING_ROUTE_OBSTRUCTION',
      'original_Wu_inequality_resolved':False,
      'counterexample_to_original_Wu_inequality':False,
      'coefficient':'255/(1456 log(2))','basis':'cold-first 00,01,10,11',
      'jumps':{'cold':'e tensor I','warm':'Z tensor e'},
      'density':'A A*/386952900','rank':4,'determinant_density':str(Q(detA**2,T**4)),
      'q':str(q),'w':str(w),'q_display':float(q),'w_display':float(w),
      'deficit':r['deficit'].coarse(),'warm_pinched_deficit':pw['deficit'].coarse(),
      'deficit_minus_warm_pinched':delta_difference.coarse(),
      'direct_gain_minus_entropy':direct_difference.coarse(),
      'measured_cold_remainder_bound':measured.coarse(),
      'actual_cold_sqrt_offblock_mass':v.coarse(),
      'occupation_and_actual_signed_gain_bound':occupation_gain_bound.coarse(),
      'full_warm_energy_and_actual_signed_gain_bound':full_energy_bound.coarse(),
      'warm_energy':r['Ew'].coarse(),
      'signed_warm_gain_cold_pinch':signed_warm_gain.coarse(),
      'cold_gain_warm_pinch':cold_gain.coarse(),'warm_gain_warm_pinch':warm_gain_w.coarse(),
      'warm_pinching_entropy':H.coarse(),
      'exact_characteristic_polynomials_ascending':{
         'rho':r['characteristic'],'warm_pinch':pw['characteristic'],'cold_pinch':pc['characteristic']},
      'eigenvalue_enclosures_ascending':{
        name:[[str(a),str(b)] for a,b in data['roots']]
        for name,data in [('rho',r),('warm_pinch',pw),('cold_pinch',pc)]},
      'interval_scale':SCALE,'Sturm_bisection_steps_per_isolated_root':BITS,
      'logarithm_atanh_terms':LOG_TERMS,
      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
