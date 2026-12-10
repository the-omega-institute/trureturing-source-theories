#!/usr/bin/env python3
"""Independent exact algebra audit for section 103; no asymptotic certification."""
from pathlib import Path
import hashlib
import json
import math
import sympy as s

checks=[]
def check(name, value):
    if not value: raise AssertionError(name)
    checks.append(name)
def eq(a,b): return s.factor(a-b)==0
p,z,u=s.symbols('p z u',positive=True)
V=p*(1-p); alpha=p*p; beta=(1-p)**2; delta=beta-alpha
Z1=1-p+p*z; Z2=1+V*(z+1/z-2)
null=[V,beta,alpha,V]
a1=[V,beta,alpha*z,V*z]
a2=[V/z,beta,alpha,V*z]
check('full Fock null normalized',eq(sum(null),1))
for j,(masses,Z) in enumerate([(a1,Z1),(a2,Z2)],1):
    check(f'full Fock branch {j} normalized',eq(sum(masses),Z))
    check(f'quasifree determinant identity branch {j}',eq(masses[0]*masses[3],masses[1]*masses[2]))
    qH=(masses[1]+masses[3])/Z
    qL=(masses[2]+masses[3])/Z
    expectedH=1-p if j==1 else (1-p)*z/(p+(1-p)*z)
    expectedL=p*z/(1-p+p*z)
    check(f'literal logistic symbol branch {j}',eq(qH,expectedH) and eq(qL,expectedL))
    check(f'full Fock reconstruction branch {j}',eq(qH*qL,masses[3]/Z) and eq((1-qH)*(1-qL),masses[0]/Z))
# Fixed H=u_-, L=u_+ to physical-site transform, including rotated targets.
O=s.Matrix([[1,1],[-1,1]])/s.sqrt(2)
check('actual input physical-site correlation',eq((O*s.diag(1-p,p)*O.T)[0,1],p-s.Rational(1,2)))
aH,aL,co,si=s.symbols('aH aL co si',real=True)
rotor=s.Matrix([[co,-si],[si,co]])
site=O*rotor*s.diag(aH,aL)*rotor.T*O.T
check('actual return physical-site covariance',eq(site[0,1],-(aH-aL)*(co**2-si**2)/2))
# Formal logarithms: lgZ, xi and t stand for the exact real logs.
lgZ,xi,t=s.symbols('lgZ xi t',real=True)
# log return high/low entries before rotation.
logB1,logA1=s.symbols('logB1 logA1',real=True)
# Under rotation sin^2(angle)=u, the only changed expectation is the
# middle sector: beta logB+alpha logA -> (beta(1-u)+alpha*u)logB
#                                      +(alpha(1-u)+beta*u)logA.
rot=(beta-(beta*(1-u)+alpha*u))*logB1+(alpha-(alpha*(1-u)+beta*u))*logA1
check('exact entropy rotation penalty',eq(rot,delta*u*(logB1-logA1)))
logBeta,logAlpha=s.symbols('logBeta logAlpha',real=True)
check('branch one middle gap',eq((logBeta-lgZ)-(logAlpha+t-lgZ),(logBeta-logAlpha)-t))
check('branch two middle gap',eq((logBeta-lgZ)-(logAlpha-lgZ),logBeta-logAlpha))
# Full diagonal relative entropy from the literal four masses.
score1=V*lgZ+beta*lgZ+alpha*(lgZ-t)+V*(lgZ-t)
score2=V*(lgZ+t)+beta*lgZ+alpha*lgZ+V*(lgZ-t)
check('exact diagonal entropy branch one',eq(score1,lgZ-p*t))
check('exact diagonal entropy branch two',eq(score2,lgZ))
# Check determinant/scalar exponents directly on small complete blocks.
pp=s.Rational(2,5); zz=s.Rational(7,6)
vv,aa,bb=[s.factor(x.subs(p,pp)) for x in (V,alpha,beta)]
for m in range(1,6):
    null_total=0; top_total=0; envelope_trace=0
    for l in range(m+1):
        for n0 in range(m-l+1):
            n2=m-l-n0
            patterns=math.factorial(m)//(math.factorial(l)*math.factorial(n0)*math.factorial(n2))
            for r in range(l//2+1):
                d=l-2*r
                mult=s.binomial(l,r)-(s.binomial(l,r-1) if r else 0)
                top=vv**(n0+n2)*(aa*bb)**r*bb**d*mult
                geom=sum((aa/bb)**k for k in range(d+1))
                null_total+=patterns*top*geom
                top_total+=patterns*top
                envelope_trace+=patterns*(d+1)*top
                for j,(masses,Z) in enumerate([(a1,Z1),(a2,Z2)],1):
                    U,B,A,W=[s.factor((x/Z).subs({p:pp,z:zz})) for x in masses]
                    qtop=U**n0*W**n2*(A*B)**r*B**d*mult
                    expected=Z.subs({p:pp,z:zz})**m/zz**(n2+r if j==1 else n2-n0)
                    check(f'baseline ratio m={m},l={l},n0={n0},r={r},j={j}',top/qtop==expected)
    check(f'complete scalar multiplicity null normalization m={m}',null_total==1)
    check(f'top sum bound m={m}',0<top_total<=1)
    check(f'source specific envelope trace m={m}',envelope_trace<=(m+1)*top_total<=m+1)
# Coherent vectors, up to nonzero column and row normalization, form a
# Vandermonde matrix. Extremely small positive rational interval included.
for width in (s.Rational(1,10),s.Rational(1,10**50)):
    for d in range(8):
        nodes=[s.Rational(1,3)+width*k/(d+1) for k in range(d+1)]
        matrix=s.Matrix([[x**k for x in nodes] for k in range(d+1)])
        product=s.prod(nodes[j]-nodes[i] for i in range(d+1) for j in range(i+1,d+1))
        check(f'coherent span width={width},degree={d}',matrix.det()==product and product>0)
report={'status':'PASS','checks_passed':len(checks),'checks':checks,
        'arithmetic':'SymPy exact rational and polynomial identities; no tolerance',
        'scope':'Finite algebra supports manuscript proofs; no computational continuum, half-line or asymptotic certification',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(Path(__file__).parent/'independent-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['status','checks_passed','script_sha256']}))
