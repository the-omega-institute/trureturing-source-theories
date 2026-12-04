"""Separate arithmetic: no import of any author or inherited checker module.

Fraction endpoint operations rounded outward at 10^-40; radicals verified
by exact integer powers, natural logs by a 60-term atanh series/remainder.
Checks complete physical proof records and the literal signed floor.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from functools import lru_cache
import json

ROOT=Path(__file__).resolve().parent
S=10**40
RADICALS=0
def ceil(x):return -((-x.numerator)//x.denominator)
def down(x):return F(x.numerator*S//x.denominator,S)
def up(x):return F(ceil(x*S),S)

class J:
    def __init__(self,a,b=None):
        if isinstance(a,J):self.a,self.b=a.a,a.b;return
        self.a=down(F(a));self.b=up(F(a if b is None else b));assert self.a<=self.b
    @classmethod
    def pair(cls,a,b):return cls(a,b)
    def __add__(self,o):
        o=J(o);return J(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return J(-self.b,-self.a)
    def __sub__(self,o):return self+-J(o)
    def __rsub__(self,o):return J(o)+-self
    def __mul__(self,o):
        o=J(o);v=[self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b];return J(min(v),max(v))
    __rmul__=__mul__
    def inv(self):
        assert self.a>0 or self.b<0
        return J(1/self.b,1/self.a)
    def __truediv__(self,o):return self*J(o).inv()
    def __rtruediv__(self,o):return J(o)*self.inv()
    def __pow__(self,n):
        assert n>=0
        if n==0:return J(1)
        if n==2:
            return J(0 if self.a<=0<=self.b else min(self.a*self.a,self.b*self.b),max(self.a*self.a,self.b*self.b))
        out=J(1)
        for _ in range(n):out=out*self
        return out
    def root(self,n):
        global RADICALS
        assert self.a>=0 and n in (2,3)
        ans=[]
        for x in (self.a,self.b):
            target=x.numerator*S**n//x.denominator
            if n==2:k=isqrt(target)
            else:
                lo,hi=0,1<<((target.bit_length()+2)//3)
                while lo<hi:
                    m=(lo+hi+1)//2
                    if m**3<=target:lo=m
                    else:hi=m-1
                k=lo
            assert k**n*x.denominator<=x.numerator*S**n<(k+1)**n*x.denominator
            ans.append((F(k,S),F(k+(k**n*x.denominator<x.numerator*S**n),S)))
            RADICALS+=1
        return J(ans[0][0],ans[1][1])
    def sqrt(self):return self.root(2)
    def cbrt(self):return self.root(3)
    def cap(self,o):
        o=J(o);return J(min(self.a,o.a),min(self.b,o.b))
    def maximum(self,o):
        o=J(o);return J(max(self.a,o.a),max(self.b,o.b))
    def log(self):
        assert self.a>0
        return J(logpoint(self.a)[0],logpoint(self.b)[1])
    def show(self):return [str(self.a),str(self.b)]

def series(x):
    z=(x-1)/(x+1);assert 0<=z<=F(1,3)
    t=z*z;term=z;total=F(0)
    for k in range(60):total+=2*term/(2*k+1);term*=t
    return total,total+2*term/(121*(1-t))
L2=series(F(2))
@lru_cache(maxsize=8192)
def logpoint(x):
    k=0
    while x<1:x*=2;k-=1
    while x>=2:x/=2;k+=1
    a,b=series(x);c,d=L2 if k>=0 else L2[::-1]
    return a+k*c,b+k*d
def entropy(x):
    x=J(x);assert 0<=x.a<=x.b<=1
    def h(t):
        if t in (0,1):return J(0)
        t=J(t);return -t*t.log()-(1-t)*(1-t).log()
    a,b=h(x.a),h(x.b)
    return J(min(a.a,b.a),J(*L2).b if x.a<=F(1,2)<=x.b else max(a.b,b.b))

def parameters(s,v,w,chi):
    u=s*(1-s)*v;eta=s*(1-(1-s)*v);b0=1-s-u;d=1-4*u/b0
    assert u.a>0 and eta.a>0 and d.a>0 and (b0-w).a>0
    beta=((b0-w).sqrt()-J(8).sqrt()*w.sqrt())/3
    g=beta-eta.sqrt();assert g.a>0
    D=(g*g+4*u).sqrt()
    eps=(2*u/(D*(D+g))).sqrt().cap(s.sqrt()/beta)
    assert 0<=eps.a<=eps.b<F(1,2) and 0<=chi.a<=chi.b<1
    z=J(2).sqrt()*(eta.sqrt()/beta).cbrt();assert z.b<1
    kap=(1-z)**2*(1+4*z+z*z)/(36*(1+z+z*z)**2)
    a2=9*(1-4*eps**2)*(1-chi);assert a2.a>0 and kap.a>0
    return dict(beta=beta,epsilon=eps,d=d,kappa=kap,a2=a2,a=a2.sqrt(),b=6*eps,
                completed_gain=kap*a2*d/(d+36*kap*eps**2))

def thermal(s,v,k):
    u=s*(1-s)*v;eta=s*(1-(1-s)*v);b0=1-s-u
    assert (k*u).b<=F(1,3)
    w=k*u;t=(b0-w).sqrt();delta=eta.sqrt()+w.sqrt()+1-t
    for _ in range(3):
        w=w.cap((k-2+2*delta**2)*u);t=(b0-w).sqrt()
        delta=delta.cap((eta.sqrt()+w.sqrt())/t)
    d=1-4*u/b0;R=(k-2)*u/d
    w=w.cap(R);chi=(2*R/(b0+R)).cap(delta**2)
    return R,w,chi

def verify_proof(cell,proof):
    s=J(*map(F,cell['s']));v=J(*map(F,cell['v']));k=F(proof['cap'])
    R,w,chi=thermal(s,v,k);p=parameters(s,v,w,chi);records=[]
    for step in proof['records']:
        root=step['root'];A,B,d,K=map(F,[root[n] for n in ('A','B','d0','K')])
        assert A<=p['a'].a and B>=p['b'].b and d<=p['d'].a and K<=p['kappa'].a
        H=d+K*B*B;m=K*A*A*d/H;e=k-2
        assert H==F(root['H']) and m==F(root['minimum'])
        if root['case']=='strict_minimum_exclusion':assert e<m;break
        x=F(root['x_upper'])
        if B and e<d*A*A/(B*B):assert H*x>=K*A*B and (H*x-K*A*B)**2>=H*e-K*d*A*A
        else:assert d*x*x>=e-(K*A*A if B==0 else 0)
        rho=F(step['rho']);assert rho<=x*x
        u=s*(1-s)*v;b0=1-s-u;rbar=rho*u
        p=parameters(s,v,rbar,2*rbar/(b0+rbar))
        for name in ('beta','epsilon','completed_gain'):
            lo,hi=map(F,step[name]);assert lo<=p[name].a<=p[name].b<=hi,(name,p[name].show(),step[name])
        records.append(dict(step=step['step'],rho=str(rho),beta=p['beta'].show(),epsilon=p['epsilon'].show(),completed_gain=p['completed_gain'].show()))
        if F(step['completed_gain'][0])>e:assert p['completed_gain'].a>e;break
    return records

def fresh_confine(s,v,k):
    R,w,chi=thermal(s,v,k);p=parameters(s,v,w,chi)
    u=s*(1-s)*v;b0=1-s-u
    off=p['a']-p['b']*(R/u).sqrt();assert off.a>0
    gain=max((p['kappa']*off**2).a,p['completed_gain'].a)
    rho=None
    for _ in range(3):
        A,B,d,K=p['a'].a,p['b'].b,p['d'].a,p['kappa'].a
        H=d+K*B*B;e=k-2;m=K*A*A*d/H
        if e<m:return dict(excluded=True,gain=str(gain),rho=None if rho is None else str(rho))
        if not B:x=J((e-K*A*A)/d).sqrt().b
        elif e<d*A*A/(B*B):x=(K*A*B+J(H*e-K*d*A*A).sqrt().b)/H
        else:x=J(e/d).sqrt().b
        x=F(ceil(x*10**12),10**12)
        rho=x*x if rho is None else min(rho,x*x)
        rbar=rho*u;p=parameters(s,v,rbar,2*rbar/(b0+rbar))
        gain=max(gain,p['completed_gain'].a)
        if gain>e:return dict(excluded=True,gain=str(gain),rho=str(rho))
    return dict(excluded=False,gain=str(gain),rho=str(rho))

def recovery(s,v):
    p0,r0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,r1=s*v,s*v*(2-v)
    def h(p,r):return (p.sqrt()-r.sqrt())**2+((1-p).sqrt()-(1-r).sqrt())**2
    def kl(p,r):return p*(p/r).log()+(1-p)*((1-p)/(1-r)).log()
    return (s*(1-s)*v**2*(1-v)**2).maximum(s*h(p0,r0)+(1-s)*h(p1,r1)).maximum(s*kl(p0,r0)+(1-s)*kl(p1,r1))

ALPHA=J(F(255,1456))/J(*L2)
GAMMA=F(9,4*4097);THETA=F(71,156)
CC=1-ALPHA/GAMMA*J(F(4097,4096)).log()
def signed(s,v,q,ka,kb,rho,derivative=False):
    u=s*(1-s)*v;eta=s*(1-(1-s)*v);b0=1-s-u
    R,w,chi=thermal(s,v,kb)
    if rho is not None:R=R.cap(rho*u);w=w.cap(R)
    beta=((b0-w).sqrt()-J(8).sqrt()*w.sqrt())/3
    gap=beta-eta.sqrt();assert gap.a>0
    D=(gap**2+4*u).sqrt();eps=(2*u/(D*(D+gap))).sqrt().cap(s.sqrt()/beta)
    assert eps.b<1
    g=eps/(1-eps**2).sqrt();m=beta**2-eta;assert m.a>0
    kap=(1-s-m)/m;assert kap.a>=1 and (1-s-eta-2*m).a>0
    rk=kap.sqrt();tau0=(1+J(8).sqrt())/3
    t2=tau0**2;c=2*t2-2;assert c.a>0 and (t2*b0-2*c*w).a>=0
    product=(w*(t2*b0-c*w)/2).sqrt()
    d=2*(product+s/2)*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s);assert 0<xi.a<=xi.b<F(1,2)
    a=(xi*(1-xi)).sqrt();b,cc=1-xi,xi
    f1=b+cc*rk+a*g;f2=b*rk+cc+a*g
    over=272*a*eta+2*a*(176*cc+96*b)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*a**2*rk-272*a**2)
    bd=b+2*a*eps+cc*eps**2;cd=cc+2*a*eps+b*eps**2;ld=a*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt();cb=256*er**2+16*er;cx=256*er+16*er**2
    cross=cb*B**2+cx*C**2+272*eta*L**2
    if not derivative:
        base=CC-F(1056,273)*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
        H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)
        return GAMMA*(base-over-cross)+THETA*ka*u+ALPHA*(entropy(s)-H+recovery(s,v))
    dx=1/(1-2*s);da=dx*(1-2*xi)/(2*a)
    df1=-dx+dx*rk+da*g;df2=-dx*rk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*b)+80*a*dx)+s*(352*f1*df1+192*f2*df2+(1088*rk-544)*a*da)
    def cap_der(x,d):
        if x.b<=1:return d
        if x.a>=1:return J(0)
        return J(min(F(0),d.a),max(F(0),d.b))
    dB=cap_der(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_der(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_der(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*cx*C*dC+544*eta*L*dL
    return GAMMA*(-F(1056,273)+544*(xi-s)/(1-2*s)-dover-dcross)

def boundary_tests():
    # d=K=A=B=1 gives m=1/2 and j=1. Test exact minimizer,
    # strict contradiction, positive part, junction and zero-region cases.
    out=[]
    for A,B,d,K,e in [(F(1),F(1),F(1),F(1),F(1,2)),(F(1),F(1),F(1),F(1),F(1,2)-F(1,1000)),(F(1),F(1),F(1),F(1),F(3,4)),(F(1),F(1),F(1),F(1),F(1)),(F(1),F(1),F(1),F(1),F(2)),(F(1),F(0),F(1),F(1),F(1)),(F(1),F(0),F(1),F(1),F(2))]:
        H=d+K*B*B;m=K*A*A*d/H
        if e<m:out.append(dict(case='strict_exclusion',excess=str(e)));continue
        if not B:x=J((e-K*A*A)/d).sqrt()
        elif e<d*A*A/(B*B):x=(K*A*B+J(H*e-K*d*A*A).sqrt())/H
        else:x=J(e/d).sqrt()
        # The upper root must lie at/above the minimizer and on the upper
        # polynomial boundary (unless outward radical rounding enlarges it).
        assert H*x.b>=K*A*B
        assert d*x.b*x.b+K*max(F(0),A-B*x.b)**2>=e
        out.append(dict(case='root',excess=str(e),root=x.show()))
    return out

def main():
    samples=json.loads((ROOT/'chosen-physical-samples.json').read_text())
    report={};compared=0
    for name,sample in samples.items():
        cell=sample['cell'];s=J(*map(F,cell['s']));v=J(*map(F,cell['v']))
        if 'record' in sample:
            rec=sample['record'];proof=rec['proof'];p=verify_proof(cell,proof)
            report[name]=dict(parent=sample['parent'],physical_record_steps=p,excluded=proof['excluded'])
            if name.startswith('confined'):
                ka,kb=map(F,rec['energy']);rho=F(proof['rho'])
                deriv=signed(s,v,J(F(109,2000),F(11,200)),ka,kb,rho,True)
                lo,hi=map(F,rec['q_derivative']);assert lo<=deriv.a<=deriv.b<=hi
                q=J(F(109,2000)) if lo>=0 else J(F(109,2000),F(11,200))
                value=signed(s,v,q,ka,kb,rho)
                assert value.a>=F(rec['floor'])>F(1,10**8)
                # Explicit direct values at both q endpoints also obey the margin.
                endpoints=[signed(s,v,J(q0),ka,kb,rho) for q0 in (F(109,2000),F(11,200))]
                assert all(x.a>F(1,10**8) for x in endpoints)
                report[name].update(q_derivative=deriv.show(),signed_floor=value.show(),endpoint_floors=[x.show() for x in endpoints],recovery_count=1)
                compared+=4
        else:
            g=cell['energy']['physical_all_energy_gain'];checked=[]
            for r in g['records']:
                if 'accepted' not in r:continue
                cap=F(r['cap']);proof=fresh_confine(s,v,cap)
                floor=cap-2 if proof['excluded'] else min(cap-2,F(proof['gain']))
                assert F(r['accepted'])<=floor
                checked.append(dict(cap=r['cap'],accepted=r['accepted'],independent_gain=str(floor),proof=proof))
            report[name]=dict(parent=sample['parent'],cap_splits=checked)
    boundaries=boundary_tests()
    result=dict(status='PASS',arithmetic='independent Fraction intervals, 10^-40 directed rounding, 60-term rational atanh logs, integer-power checked square/cube roots',author_modules_imported=False,radical_endpoints_verified=RADICALS,examples=report,root_boundary_tests=boundaries,full_independent_second_backend_slab_replay=False)
    p=ROOT/'exact-challenges.json';tmp=p.with_suffix('.json.tmp');tmp.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');tmp.replace(p)
    print(json.dumps(result,sort_keys=True,indent=2))

if __name__=='__main__':main()
