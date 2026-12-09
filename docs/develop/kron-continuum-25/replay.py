#!/usr/bin/env python3
"""Standard-library rational certificate for the PDE obstruction in Theory §25."""
from fractions import Fraction as F
import json


def add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a): out[i]+=x
    for i,x in enumerate(b): out[i]+=x
    return out


def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out


def scale(a,c): return [x*c for x in a]
def integral(a): return sum((x/F(i+1) for i,x in enumerate(a)),F(0))


def solve(a,b):
    n=len(b); a=[list(row)+[b[i]] for i,row in enumerate(a)]
    for col in range(n):
        pivot=next(i for i in range(col,n) if a[i][col])
        a[col],a[pivot]=a[pivot],a[col]
        p=a[col][col]; a[col]=[x/p for x in a[col]]
        for i in range(n):
            if i!=col:
                c=a[i][col]; a[i]=[x-c*y for x,y in zip(a[i],a[col])]
    return [row[-1] for row in a]


def graph_calculation(xs):
    nodes=['a','b','h1','h2','h3','ta','tb']; ix={v:i for i,v in enumerate(nodes)}
    v=F(25,76); q={'a':v,'b':-v,'ta':F(1),'tb':F(-1)}
    q.update({f'h{i+1}':v*x for i,x in enumerate(xs)})
    edges=[]
    for i,x in enumerate(xs):
        edges += [('a',f'h{i+1}',1+x,F(1,4)),('b',f'h{i+1}',1-x,F(1,4))]
    edges += [('a','a',F(5,2),F(1,4)),('b','b',F(5,2),F(1,4))]
    edges += [(f'h{i}',f'h{i}',F(1),F(1,4)) for i in range(1,4)]
    edges += [('ta','a',F(1),F(1)),('tb','b',F(1),F(1))]
    n=len(nodes); L=[[F(0) for _ in nodes] for _ in nodes]; load=[F(0) for _ in nodes]
    for u,w,c,tau in edges:
        i,j=ix[u],ix[w]
        L[i][i]+=c; L[j][j]+=c; L[i][j]-=c; L[j][i]-=c
        load[i]+=tau*c*(2*q[u]+q[w])/6
        load[j]+=tau*c*(q[u]+2*q[w])/6
    assert sum(load)==0
    phi=[F(0)]+solve([row[1:] for row in L[1:]],load[1:])
    assert all(sum(L[i][j]*phi[j] for j in range(n))==load[i] for i in range(n))
    capacity=sum(c*tau for _,_,c,tau in edges)
    energy=cubic=mean=F(0)
    for u,w,c,tau in edges:
        qe=[q[u],q[w]-q[u]]
        derivative=[phi[ix[w]]-phi[ix[u]]+tau*(q[u]/2+(q[w]-q[u])/6),
                    -tau*q[u],-tau*(q[w]-q[u])/2]
        energy+=c*integral(mul(derivative,derivative))
        cubic+=c*integral(mul(qe,mul(derivative,derivative)))
        mean+=c*tau*integral(qe)
        assert F(1,5)<=c<=F(5,2)
        assert F(1,20)<=c*tau<=1
    assert mean==0 and capacity==F(11,2)
    return phi,energy/capacity,-cubic/capacity


v=F(25,76); B=-F(15875,15504)
g0=F(137966227,518453760); kappa=F(8375,3731296); K=F(1046875,179102208)

# The displayed polynomial identities have degree at most four in r.
# Exact evaluation at five points certifies them as polynomial identities.
for r in [F(-2),F(-1),F(0),F(1),F(2)]:
    ph=B/2+r*(-B/2+v/4)
    e=cc=F(0)
    for c,qu,pu in [(1+r,v,F(0)),(1-r,-v,B)]:
        qw=v*r; qe=[qu,qw-qu]
        der=[ph-pu+F(1,4)*(qu/2+(qw-qu)/6),-qu/4,-(qw-qu)/8]
        e+=c*integral(mul(der,der))
        cc+=c*integral(mul(qe,mul(der,der)))
    der=[v*r/8,-v*r/4]
    e+=integral(mul(der,der)); cc+=v*r*integral(mul(der,der))
    assert e==F(84053375,160249344)-F(163229875,320498688)*r*r
    assert cc==F(11515625,358204416)*r**3-F(2046875,75411456)*r
assert (3*F(84053375,160249344)-F(163229875,320498688)*F(24,25)
        +F(3125,1108992)+F(65183,173280))/F(11,2)==g0
assert F(11515625,358204416)/F(11,2)==K
assert K*F(48,125)==kappa

# Independent check: equilibrium local norm from the exact common conormal
# response, using only Taylor arithmetic at s=0 in the contrast channel.
def trunc(a,n=3): return (a+[F(0)]*n)[:n]
def prod(a,b): return trunc(mul(a,b))
def reciprocal(a):
    a=trunc(a); out=[1/a[0],F(0),F(0)]
    for n in (1,2): out[n]=-sum(a[k]*out[n-k] for k in range(1,n+1))/a[0]
    return out
h=[F(0),F(1),F(1,48)]
Fseries=[F(1),-F(1,24),F(7,5760)]
Aseries=[F(1),F(1,3),-F(1,45)]
Sseries=add([F(3),F(1),F(1,48)],scale(reciprocal(add([F(2)],scale(h,F(1,2)))),-F(48,25)))
core=prod(Fseries,Sseries)
rseries=prod(add(core,Aseries),reciprocal(add(prod(Aseries,core),[F(0),F(1)])))
# f=(51/76)(1,-1); q=N^{-1} C^*f in the mean-zero form sense.
# Hence integral rho q N^{-1}q = 2(51/76)^2 [s^2]r(s).
assert 2*F(51,76)**2*rseries[2]/F(11,2)==g0

out={}
for name,xs in [('B',[F(4,5),-F(2,5),-F(2,5)]),
                ('minus_B',[-F(4,5),F(2,5),F(2,5)])]:
    assert sum(xs)==0 and sum(x*x for x in xs)==F(24,25)
    C=[[1+x for x in xs],[1-x for x in xs]]
    G=[[sum(C[i][k]*C[j][k] for k in range(3)) for j in range(2)] for i in range(2)]
    assert G==[[F(99,25),F(51,25)],[F(51,25),F(99,25)]]
    phi,g,gp=graph_calculation(xs)
    assert g==g0 and gp==-K*sum(x**3 for x in xs)
    assert phi[1]==B and phi[5]==F(59,152) and phi[6]==-F(21893,15504)
    assert all(phi[2+i]==B/2+x*(-B/2+v/4) for i,x in enumerate(xs))
    out[name]={'x':list(map(str,xs)),'g0':str(g),'gprime0':str(gp),'potential':list(map(str,phi))}

Delta=kappa/1000-2*g0/999000
assert Delta==F(8422586687,4920385409280000)>0
out.update({'status':'PASS','capacity':'11/2','g0':str(g0),'kappa':str(kappa),
            'third_moment_coefficient':str(K),'explicit_offset':'1/1000',
            'certified_tensor_gap':str(Delta),
            'checks':['rational conormal moment G','positive coefficient box',
                      'zero-mean harmonic probability preparation',
                      'independent vertex Poisson solve',
                      'edge/loop/lead polynomial integrations',
                      'degree-four polynomial identity from five exact points',
                      'equilibrium local norm from common exact response series',
                      'exact contraction-remainder gap']})
print(json.dumps(out,indent=2))
