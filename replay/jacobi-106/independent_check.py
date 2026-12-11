#!/usr/bin/env python3
"""Independent bounded audit: exact polynomial Schur laws and finite LP dual.
No imports from the author replay. Decimal Cauchy jets supplement exact checks.
"""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
from math import comb,factorial
import json
import mpmath as mp
mp.mp.dps=100
OUT=Path(__file__).resolve().parent
checks=[]
def check(name,condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)
def poly_mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def poly_power(a,n):
    b=[F(1)]
    for _ in range(n): b=poly_mul(b,a)
    return b
def diagonal(d,k,M):
    # Coefficient of e_H^(d-k)e_L^k in the homogeneous polynomial action.
    return poly_mul(poly_power([M[0][0],M[1][0]],d-k),
                    poly_power([M[0][1],M[1][1]],k))[k]
def state(qH,qL,co,si):
    u,w=(1-qH)*(1-qL),qH*qL
    B,A=qH*(1-qL),qL*(1-qH)
    M=((B*co*co+A*si*si,(A-B)*co*si),
       ((A-B)*co*si,B*si*si+A*co*co))
    check('rational rotation',co*co+si*si==1)
    check('rational full Fock determinant',M[0][0]*M[1][1]-M[0][1]**2==A*B==u*w)
    check('rational full Fock normalization',u+A+B+w==1)
    return u,w,B,A,M
p=F(2,5)
P=(p*(1-p),(1-p)**2,p*p,p*(1-p))
states=[state(F(3,5),F(11,26),F(12,13),F(5,13)),
        state(F(9,14),F(4,9),F(15,17),F(8,17))]
finite=[]
for m in range(1,7):
    rows=[]
    sums=[F(0)]*3
    for n0 in range(m+1):
        for n2 in range(m-n0+1):
            l=m-n0-n2
            patterns=F(factorial(m),factorial(n0)*factorial(n2)*factorial(l))
            for r in range(l//2+1):
                d=l-2*r
                mult=comb(l,r)-(comb(l,r-1) if r else 0)
                for k in range(d+1):
                    pp=patterns*mult*P[0]**n0*P[3]**n2*(P[1]*P[2])**r*P[1]**(d-k)*P[2]**k
                    qq=[]
                    N=(n0,r+d-k,r+k,n2)
                    for j,(u,w,B,A,M) in enumerate(states):
                        Fdk=diagonal(d,k,M)
                        q=patterns*mult*u**n0*w**n2*(A*B)**r*Fdk
                        qq.append(q)
                        sharp=(u,M[0][0],A*B/M[0][0],w)
                        score_ratio=F(1)
                        for x,y,n in zip(P,sharp,N): score_ratio*=(x/y)**n
                        remainder=M[0][0]**d/Fdk*(A*B/M[0][0]**2)**k
                        check('multiplicative exact likelihood m=%d j=%d N=%s'%(m,j,N),pp/q==score_ratio*remainder)
                    rows.append((pp,*qq))
                    for j,value in enumerate((pp,*qq)): sums[j]+=value
    check('exact complete polynomial carrier normalization m=%d'%m,sums==[1,1,1])
    if m<=3:
        finite.append((m,rows))

def dual_opt(rows,budget):
    # Exact LP dual: min budget*(lambda1+lambda2)+sum_y(p_y-lambda.q_y)_+.
    # All arrangement vertices are enumerated, including both nonnegative axes.
    candidates={(F(0),F(0))}
    for p,q1,q2 in rows:
        candidates.add((p/q1,F(0)))
        candidates.add((F(0),p/q2))
    for i,(p,q1,q2) in enumerate(rows):
        for s,r1,r2 in rows[:i]:
            det=q1*r2-q2*r1
            if not det: continue
            x,y=(p*r2-q2*s)/det,(q1*s-p*r1)/det
            if x>=0 and y>=0: candidates.add((x,y))
    def objective(x,y):
        return budget[0]*x+budget[1]*y+sum((max(F(0),p-x*q1-y*q2) for p,q1,q2 in rows),F(0))
    return min((objective(x,y),x,y) for x,y in candidates)

def primal_witness(rows,budget,dual):
    value,x,y=dual
    base=[];ties=[]
    for i,(p,q1,q2) in enumerate(rows):
        diff=p-x*q1-y*q2
        base.append(F(int(diff>0)))
        if diff==0: ties.append(i)
    for nfree in (0,1,2):
        for free in combinations(ties,nfree):
            fixed=[i for i in ties if i not in free]
            for bits in product((0,1),repeat=len(fixed)):
                t=base.copy()
                for i,v in zip(fixed,bits):t[i]=F(v)
                remaining=[budget[j]-sum(row[j+1]*v for row,v in zip(rows,t)) for j in (0,1)]
                assignments=[{}] if nfree==0 else []
                if nfree==1:
                    i=free[0]
                    assignments=[{i:remaining[j]/rows[i][j+1]} for j in (0,1)]
                if nfree==2:
                    i,j=free
                    q1,q2=rows[i][1:];r1,r2=rows[j][1:]
                    det=q1*r2-q2*r1
                    if det:
                        assignments=[{i:(remaining[0]*r2-q2*remaining[1])/det,
                                      j:(q1*remaining[1]-remaining[0]*r1)/det}]
                for assignment in assignments:
                    tt=t.copy()
                    for i,v in assignment.items():tt[i]=v
                    if not all(0<=v<=1 for v in tt):continue
                    if any(sum(row[j+1]*v for row,v in zip(rows,tt))>budget[j] for j in (0,1)):continue
                    if sum(row[0]*v for row,v in zip(rows,tt))==value:return tt
    raise AssertionError('No exact primal witness matching dual')
risks=[]
for m,rows in finite:
    for cutoff in ((F(11,10),F(11,10)),(F(2),F(2)),(F(2),F(21,10)),(F(2),F(5,2)),(F(2),F(3)),(F(2),F(4)),(F(8),F(8)),(F(32),F(32))):
        budget=[1/x for x in cutoff]
        dual=dual_opt(rows,budget)
        t=primal_witness(rows,budget,dual)
        risk=1-dual[0]
        check('exact primal-dual randomized optimum m=%d cutoff=%s'%(m,cutoff),
              sum(row[0]*v for row,v in zip(rows,t))==dual[0])
        accept=[p/q1>=cutoff[0] and p/q2>=cutoff[1] for p,q1,q2 in rows]
        upper=1-sum(p for (p,_,_),ok in zip(rows,accept) if ok)
        for j in (0,1):
            check('exact common likelihood rule cost m=%d j=%d'%(m,j),
                  sum(row[j+1] for row,ok in zip(rows,accept) if ok)<=budget[j])
        for slack in (F(4),F(16)):
            lower=sum(p for p,q1,q2 in rows if p/q1<cutoff[0]/slack or p/q2<cutoff[1]/slack)-2/slack
            check('exact two-sided finite risk sandwich m=%d cutoff=%s slack=%s'%(m,cutoff,slack),lower<=risk<=upper)
        risks.append(dict(m=m,cutoff=str(cutoff),risk=str(risk),upper=str(upper),dual=[str(v) for v in dual]))

# Build a two-fractional-outcome face with both constraints strictly consequential.
def binary_acceptance(rows,budget,j):
    value=F(0)
    for row in sorted(rows,key=lambda r:r[0]/r[j+1],reverse=True):
        weight=min(F(1),budget/row[j+1])
        value+=row[0]*weight
        budget-=row[j+1]*weight
    return value
m,rows=finite[1]
strict_example=None
for i,(p,q1,q2) in enumerate(rows):
    if strict_example:break
    for s,r1,r2 in rows[:i]:
        det=q1*r2-q2*r1
        if not det:continue
        x,y=(p*r2-q2*s)/det,(q1*s-p*r1)/det
        if x<=0 or y<=0:continue
        witness=[F(int(pp>x*a+y*b)) if pp!=x*a+y*b else F(1,2) for pp,a,b in rows]
        budgets=[sum(row[j+1]*t for row,t in zip(rows,witness)) for j in (0,1)]
        common=sum(row[0]*t for row,t in zip(rows,witness))
        binaries=[binary_acceptance(rows,budgets[j],j) for j in (0,1)]
        if not common<min(binaries):continue
        optimal=dual_opt(rows,budgets)
        check('exact two-cost optimum with two fractional outcomes',common==optimal[0])
        check('strict finite common gap against BOTH binary optima',common<min(binaries))
        strict_example=dict(m=m,budgets=[str(v) for v in budgets],acceptance=str(common),
                            binary_acceptances=[str(v) for v in binaries],positive_dual=[str(x),str(y)])
        break
check('strict two-cost fixture found',strict_example is not None)

# Independent quartic extraction from the diagonal entries of physical densities.
# A complex Cauchy coefficient uses implicit roots, not the author's G expansion.
quartics=[]
for ptext,atext in (('0.4','0.02'),('0.48','0.0001')):
    p,a=mp.mpf(ptext),mp.mpf(atext)
    V,delta=p*(1-p),1-2*p
    xi=2*mp.log((1-p)/p)
    theta=mp.log(p/(1-p))
    def I1(t):return mp.log(1-p+p*mp.exp(t))-p*t
    def I2(t):return mp.log(1+2*V*(mp.cosh(t)-1))
    I=I1(a)
    b=mp.acosh(1+mp.expm1(I)/(2*V))
    kap=lambda g:g-1+mp.exp(-g)
    g1,g2=xi-a,xi
    S=mp.sqrt(kap(g2))/(mp.sqrt(kap(g2))-mp.sqrt(kap(g1)))
    Astar=kap(g1)*S*S
    D1=p*mp.exp(a)/(1-p+p*mp.exp(a))-p
    Q1=S**4*(delta*g1*(1-mp.exp(-g1))/D1-(1-mp.exp(-g1))**2/2-kap(g1)/3)
    Q2=(S-1)**4*(-(1-mp.exp(-g2))**2/2-kap(g2)/3)
    def center(j,h):
        angle=(S if j==1 else S-1)*h
        z=mp.sin(angle)**2
        if j==1:
            t=mp.findroot(lambda t:I1(t)+delta*(xi-t)*z-I,a,solver='newton',df=lambda t:p*mp.exp(t)/(1-p+p*mp.exp(t))-p-delta*z)
            qH,qL=1-p,1/(1+mp.exp(-theta-t))
        else:
            t=mp.acosh(1+mp.expm1(I-delta*xi*z)/(2*V))
            qH,qL=1/(1+mp.exp(theta-t)),1/(1+mp.exp(-theta-t))
        u,w=(1-qH)*(1-qL),qH*qL
        B,A=qH*(1-qL),qL*(1-qH)
        bp=B*mp.cos(angle)**2+A*mp.sin(angle)**2
        return V*mp.log(V/u)+V*mp.log(V/w)+(1-p)**2*mp.log((1-p)**2/bp)+p*p*mp.log(p*p*bp/(A*B))
    radius=mp.mpf('1e-6')/S
    for j,Q in ((1,Q1),(2,Q2)):
        coefficients={}
        for order in (2,4):
            coefficient=mp.mpc(0)
            for n in range(24):
                phase=mp.exp(2j*mp.pi*n/24)
                coefficient+=center(j,radius*phase)/phase**order
            coefficient/=24*radius**order
            coefficients[order]=coefficient
        rel2=abs(coefficients[2]/(-delta*Astar)-1)
        rel4=abs(coefficients[4]/(-delta*Q)-1)
        check('independent physical-density Cauchy quadratic p=%s j=%d'%(ptext,j),rel2<mp.mpf('1e-45'))
        check('independent physical-density Cauchy quartic p=%s j=%d'%(ptext,j),rel4<mp.mpf('1e-40'))
        check('strict independent quartic sign p=%s j=%d'%(ptext,j),Q>0 if j==1 else Q<0)
        quartics.append(dict(p=ptext,a=atext,j=j,relative_error_h2=mp.nstr(rel2,20),relative_error_h4=mp.nstr(rel4,20)))
result=dict(checks_passed=len(checks),exact_rational_checks=sum('Cauchy' not in c and 'independent quartic sign' not in c for c in checks),
            imports_author_code=False,method='Exact homogeneous polynomial representation; exact primal and dual LP witnesses; independent complex Cauchy jets of complete physical densities',
            finite_testing=risks,strict_two_cost_example=strict_example,quartics=quartics,checks=checks,
            limitations='No inverse-chart radius certificate, no directed intervals, no finite sampling proof of the continuum or asymptotic theorem.')
(OUT/'independent-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))
