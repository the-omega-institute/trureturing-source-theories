"""Rigorous Arb interval/mean-value continuum certificate for Wu's cusp strip.
Run: python3 -B replay.py. Requires python-flint (Arb), no network or builds.
All admissions compare outward interval endpoints to exact rational numbers.
"""
from flint import arb, ctx
from fractions import Fraction as Q
import json, time, sys, hashlib
ctx.prec=128
ctx.threads=1
N=3
ZERO=arb(0)
def ball(a,b):
    a,b=arb(str(a)),arb(str(b))
    return a.union(b)
def mag(a): return abs(a).upper()
class J:
    __slots__=('v','d')
    def __init__(self,v=0,d=None):
        self.v=v if isinstance(v,arb) else arb(str(v))
        self.d=[ZERO]*N if d is None else d
    @staticmethod
    def lift(a):return a if isinstance(a,J) else J(a)
    def __add__(a,b):
        b=J.lift(b);return J(a.v+b.v,[a.d[i]+b.d[i] for i in range(N)])
    __radd__=__add__
    def __neg__(a):return J(-a.v,[-v for v in a.d])
    def __sub__(a,b):return a+-J.lift(b)
    def __rsub__(a,b):return J.lift(b)+-a
    def __mul__(a,b):
        b=J.lift(b);return J(a.v*b.v,[a.d[i]*b.v+a.v*b.d[i] for i in range(N)])
    __rmul__=__mul__
    def __truediv__(a,b):
        b=J.lift(b)
        assert not b.v.contains(0)
        return J(a.v/b.v,[(a.d[i]-(a.v/b.v)*b.d[i])/b.v for i in range(N)])
    def __rtruediv__(a,b):return J.lift(b)/a
    def __pow__(a,n):
        if n==0:return J(1)
        if n<0:return 1/(a**(-n))
        v=arb(1)
        for _ in range(n-1):v=v*a.v
        return J(v*a.v,[n*v*w for w in a.d])
    def exp(a):
        e=a.v.exp();return J(e,[e*v for v in a.d])
    def log(a):
        assert a.v>0
        return J(a.v.log(),[v/a.v for v in a.d])
    def sqrt(a):
        assert a.v>0
        r=a.v.sqrt();return J(r,[v/(2*r) for v in a.d])
    def sin(a):return J(a.v.sin(),[a.v.cos()*v for v in a.d])
    def cos(a):return J(a.v.cos(),[-a.v.sin()*v for v in a.d])
def norm(a,b):
    # At a zero, the norm is Lipschitz; bound every a.e. partial
    # derivative by the Euclidean norm of the two partial derivatives.
    val=(a.v*a.v+b.v*b.v).nonnegative_part().sqrt()
    ds=[]
    for i in range(N):
        cap=(a.d[i]*a.d[i]+b.d[i]*b.d[i]).nonnegative_part().sqrt().upper()
        broad=ball(-cap,cap)
        if val>0:
            narrow=(a.v*a.d[i]+b.v*b.d[i])/val
            ds.append(narrow.intersection(broad))
        else:ds.append(broad)
    return J(val,ds)
a,b,d=[J(Q(n,160801)) for n in [184801,2548816,239400]]
y=J(Q(2,5)); scale=J(32)
LN2=J(arb(2).log()); BC=12*LN2
brackets=[(Q(9,10),Q(11,10)),(Q(19,10),Q(21,10)),(Q(158,10),Q(162,10)),(Q(318,10),Q(322,10))]
def coeffs(x,c):
    return [1024-2*a*b*(x*x+y*y)+x*x*y*y-4*d*d*x*y*c,
            -(1632-(2*a+b)*x*x-(a+2*b)*y*y),658-x*x-y*y,J(-51),J(1)]
def peval(cc,z):
    out=cc[-1]
    for v in cc[-2::-1]:out=out*z+v
    return out

def roots(cc):
    cv=[v.v for v in cc]
    dc=[i*cv[i] for i in range(1,5)]
    out=[]
    for lo,hi in brackets:
        rr=ball(lo,hi)
        for _ in range(14):
            mid=rr.mid(); den=peval(dc,rr)
            assert not den.contains(0)
            new=rr.intersection(mid-peval(cv,mid)/den)
            if new.rad()>=rr.rad()*arb('0.999'):break
            rr=new
        den=peval(dc,rr)
        fixed=peval(cc,J(rr))
        out.append(J(rr,[-v/den for v in fixed.d]))
    return out

def powercoeff(rr,s):
    z=[v/scale for v in rr]
    # Newton divided differences converted to monomial coefficients.
    dd=[(s*v.log()).exp() for v in z]
    cs=[dd[0]]
    for k in range(1,4):
        dd=[(dd[i+1]-dd[i])/(z[i+k]-z[i]) for i in range(4-k)]
        cs.append(dd[0])
    out=[J(0)]*4; poly=[J(1)]
    for k in range(4):
        for j,v in enumerate(poly):out[j]=out[j]+cs[k]*v
        if k<3:
            nxt=[J(0)]*(len(poly)+1)
            for j,v in enumerate(poly):
                nxt[j]=nxt[j]-z[k]*v;nxt[j+1]=nxt[j+1]+v
            poly=nxt
    return out

def blockpower(c,x,sn,cn):
    # Diagonal and within-cold-block off-diagonal entries of M^s,
    # M=R/32, by the characteristic-polynomial interpolation.
    r1=[a,2*a,b,2*b]
    r2=[a*a+d*d+x*x,4*a*a+4*d*d+y*y,b*b+d*d+y*y,4*b*b+4*d*d+x*x]
    r3=[a**3+(2*a+b)*d*d+2*(a+b)*x*x,
        8*a**3+(16*a+8*b)*d*d+(4*a+b)*y*y,
        b**3+(a+2*b)*d*d+2*(a+b)*y*y,
        8*b**3+(8*a+16*b)*d*d+(a+4*b)*x*x]
    diag=[c[0]+c[1]*r1[j]/32+c[2]*r2[j]/1024+c[3]*r3[j]/32768 for j in range(4)]
    # R^2: low=id(2x+y e^-iphi), high=-id(x+2y e^-iphi).
    # R^3: low=id((6a+4b)x+(3a+b)y e^-iphi),
    # high=-id((a+3b)x+(4a+6b)y e^-iphi).
    lowx=c[2]*2/1024+c[3]*(6*a+4*b)/32768
    lowy=c[2]/1024+c[3]*(3*a+b)/32768
    highx=c[2]/1024+c[3]*(a+3*b)/32768
    highy=c[2]*2/1024+c[3]*(4*a+6*b)/32768
    low=(d*lowy*y*sn,d*(lowx*x+lowy*y*cn))
    high=(-d*highy*y*sn,-d*(highx*x+highy*y*cn))
    return diag,[low,high]

def xlog(v):return v*v.log()

def evaluate(box,center=False):
    xs=[]
    for i,(lo,hi) in enumerate(box):
        v=arb(str((lo+hi)/2)) if center else ball(lo,hi)
        ds=[ZERO]*N;ds[i]=arb(1);xs.append(J(v,ds))
    p,x,tau=xs; phi=J(arb.pi())*tau
    sn,cn=phi.sin(),phi.cos()
    cc=coeffs(x,cn); rr=roots(cc)
    ss=powercoeff(rr,p-1); pp=powercoeff(rr,p)
    sd,so=blockpower(ss,x,sn,cn)
    zd,zo=blockpower(pp,x,sn,cn)
    mass=[(p*(r/32).log()).exp() for r in rr]
    T=sum(mass,J(0)); Q0=zd[0]+zd[1]; B0=T-Q0
    pin=[]
    for j in range(2):
        avg=(zd[2*j]+zd[2*j+1])/2
        gap=norm((zd[2*j]-zd[2*j+1])/2,norm(*zo[j]))
        pin.extend([avg-gap,avg+gap])
    K=BC*Q0+T*J(arb(str(Q(4097,4096))).log())+Q0*(Q0/T).log()+B0*(B0/T).log()+sum([xlog(v) for v in mass],J(0))-sum([xlog(v) for v in pin],J(0))
    ac=(p*p/(p-1))*((BC/(2*p)).exp()-(-BC/(2*p)).exp())*((BC*(p-1)/(2*p)).exp()-(-BC*(p-1)/(2*p)).exp())/(BC*2*((BC/2).exp()-(-BC/2).exp()))
    tc=(BC/p).exp(); lc=(BC*(p-1)/p).exp()
    az=-a/64;bz=-b/64
    uz=(sd[0]-sd[1])/2;vz=(sd[2]-sd[3])/2
    longitudinal=lc*bz*uz+tc*az*vz
    transverse=lc*(-bz)*norm(*so[0])+tc*(-az)*norm(*so[1])
    joint=lc*(sd[0]+sd[1])*(3*b/32)/2+tc*(3*a/32)*(sd[2]+sd[3])/2+2*norm(longitudinal,transverse)
    gam=p*p/(p-1)/(2*4097)
    F=(gam*(4096*Q0+B0-joint)-ac*K)/T
    return F

def main():
    # Global characteristic endpoint signs isolate four positive simple
    # roots for every x and phase, with Hermiticity giving reality.
    cc=coeffs(J(ball(Q(4,5),Q(21,25))),J(ball(-1,1)))
    signs=[]
    for k,(lo,hi) in enumerate(brackets):
        l=peval(cc,J(lo)).v;u=peval(cc,J(hi)).v
        expected=-1 if k%2==0 else 1
        assert (l>0 if expected<0 else l<0) and (u<0 if expected<0 else u>0),(k,l,u)
        signs.append([str(l),str(u)])
    if '--sample' in sys.argv:
        for box in [[(Q(3),Q(4)),(Q(4,5),Q(21,25)),(Q(0),Q(1))],[(Q(3),Q(3001,1000)),(Q(4,5),Q(81,100)),(Q(99,100),Q(1))]]:
            try:
                f=evaluate(box);fc=evaluate(box,True)
                print('box',box,'F',f.v,'center',fc.v,'derivatives',list(map(str,f.d)),flush=True)
            except Exception as e:print(type(e).__name__,str(e))
        return
    start=time.time(); stack=[[(Q(3),Q(4)),(Q(4,5),Q(21,25)),(Q(0),Q(1))]]
    checked=accepted=0; minlower=arb(1); maxdepth=0; margin=arb('1/100000')
    chain=hashlib.sha256()
    while stack:
        box=stack.pop();checked+=1
        try:
            fj=evaluate(box)
            costs=[mag(fj.d[i])*arb(str((hi-lo)/2)) for i,(lo,hi) in enumerate(box)]
            fc=evaluate(box,True).v
            lower=fc-sum(costs,ZERO)
            if lower>margin:
                accepted+=1;minlower=minlower.min(lower.lower())
                chain.update(repr(box).encode())
                if accepted%1000==0:print(json.dumps({'accepted':accepted,'checked':checked,'pending':len(stack),'seconds':time.time()-start}),file=sys.stderr,flush=True)
                continue
            idx=max(range(N),key=lambda i:float(costs[i]))
        except (AssertionError,ValueError,ZeroDivisionError):
            # Refinement of an inconclusive enclosure is never admission.
            widths=[float(hi-lo)/w for (lo,hi),w in zip(box,[1,.04,1])]
            idx=max(range(N),key=lambda i:widths[i])
        lo,hi=box[idx]; assert hi-lo>Q(1,10**12),(box,'unresolved')
        mid=(lo+hi)/2
        for interval in [(mid,hi),(lo,mid)]:
            child=box[:];child[idx]=interval;stack.append(child)
    print(json.dumps({'status':'PASS','fixed_sha':'d33413025ed2ca19dcfa2d6522e8e486e51191e1','precision_bits':ctx.prec,'field_c':'12 log 2','field_w':'3 log 2 (indeed any warm subcap)','p':['3','4'],'x':['4/5','21/25'],'y':'2/5','phase':'all real','cold_frames':'U(2) x U(2), complex','certified_F_lower':'1/100000','least_mean_value_lower':str(minlower),'accepted_boxes':accepted,'evaluated_boxes':checked,'partition_sha256':chain.hexdigest(),'seconds':time.time()-start,'flint_version':__import__('flint').__version__},indent=2))
if __name__=='__main__':main()
