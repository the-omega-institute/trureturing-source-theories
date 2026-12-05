#!/usr/bin/env python3
"""Exact closed-interval certificate and rational endpoints for all rank-two Wu.
Requires SymPy; finite floating-point searches play no role.
"""
import sympy as S
r, t, x, q = S.symbols('r t x q', real=True)
R = S.Rational
k = lambda u, v: (2*u-v)**2*(2*u+v)
gamma, f, v = R(9,16388), R(765,1456), R(19,20)
a, b = R(7,4), R(7,3)
T, af, Dc = r**3+1, 4*f, 4*gamma*(256*r**2+16*r)
mu = v*k(1,r)-af+Dc
roots = (r,S.Integer(1),S.Integer(0),S.Integer(0))
slacks = S.Matrix(4,4,lambda i,j:S.expand(v*k(roots[i],roots[j])-af*roots[i]**3
  +(Dc if {i,j}=={0,1} else 0)-(mu if i==0 else 0)-(mu if j==0 else 0)))
assert slacks[1,0] == 0
assert S.expand(slacks[0,1]-(r-1)*(v*(7*r*r+5*r+7)-af*(r*r+r+1))) == 0
# Bernstein basis: p(a+(b-a)t)=sum B_j binom(n,j)t^j(1-t)^(n-j).
# Every B_j>0 proves p>0 on the ENTIRE CLOSED interval, not just samples.
def bernstein(poly):
    p = S.Poly(S.expand(poly.subs(r,a+(b-a)*t)),t)
    n = p.degree()
    cs = [p.nth(i) for i in range(n+1)]
    return [S.factor(sum(cs[i]*S.binomial(j,i)/S.binomial(n,i)
                        for i in range(j+1))) for j in range(n+1)]
for i in range(4):
    for j in range(4):
        if (i,j)==(1,0) or (i>=2 and j>=2):
            assert slacks[i,j] == 0
        else:
            bs = bernstein(slacks[i,j]); assert all(c>0 for c in bs)
            print('slack',i+1,j+1,'Bernstein lower bound',min(bs))
W = S.Matrix(4,4,lambda i,j:S.Symbol('W%d%d'%(i+1,j+1)))
deg = [sum(W[i,j]+W[j,i] for j in range(4)) for i in range(4)]
raw = sum(k(roots[i],roots[j])*W[i,j] for i in range(4) for j in range(4))
wT = r**3*sum(W[0,j] for j in range(4))+sum(W[1,j] for j in range(4))
cross = W[0,1]+W[1,0]
slacksum = sum(slacks[i,j]*W[i,j] for i in range(4) for j in range(4))
assert S.expand(v*raw-af*wT+Dc*cross-mu*deg[0]-slacksum)==0
# Thus slacksum>=0 is precisely 4T times adjusted inequality (3).
assert S.expand(v*(raw-k(1,r))-af*(wT-1)-Dc*(1-cross)-slacksum-mu*(deg[0]-1))==0
print('PASS exact directed-degree residual identity')
# Resolve the Pro objection against the literal author expansion, all phases.
cs=[]
for lab in 'abcdxyzt':
    re,im=S.symbols(lab+'r '+lab+'i',real=True);cs.append(re+S.I*im)
aa,bb,cc,dd,xx,yy,zz,tt=cs
abs2=lambda h:S.expand(h*S.conjugate(h))
amplitudes=[S.conjugate(aa)*zz+S.conjugate(bb)*tt,
 S.conjugate(xx)*cc+S.conjugate(yy)*dd,
 S.conjugate(aa)*yy-S.conjugate(cc)*tt,
 S.conjugate(xx)*bb-S.conjugate(zz)*dd]
transition=sum(abs2(h) for h in amplitudes)
AA,BB=abs2(aa)+abs2(dd),abs2(bb)+abs2(cc)
CC,DD=abs2(xx)+abs2(tt),abs2(yy)+abs2(zz)
LL=bb*zz-cc*yy
original=AA*DD+BB*CC+2*S.re(S.conjugate(aa)*S.conjugate(tt)*LL-dd*xx*S.conjugate(LL))
squares=abs2(aa*tt-dd*xx-bb*zz+cc*yy)+abs2(S.conjugate(aa)*xx+S.conjugate(dd)*tt)+abs2(S.conjugate(bb)*yy+S.conjugate(cc)*zz)
assert S.expand_complex(transition-original).expand()==0
assert S.expand_complex((AA+BB)*(CC+DD)-transition-squares).expand()==0
fixture={}
for term,val in zip(cs,[0,0,1,S.I,1,S.I,0,0]):
    re,im=term.as_real_imag(); fixture[re]=S.re(val); fixture[im]=S.im(val)
assert S.simplify(transition.subs(fixture))==S.simplify(original.subs(fixture))==4
misquoted=AA*DD+BB*CC+2*S.re(S.conjugate(aa)*S.conjugate(tt)*LL-S.conjugate(dd)*xx*S.conjugate(LL))
assert S.simplify(misquoted.subs(fixture))==0
print('PASS full complex original expansion and three squares; Pro counterexample gives 4, misquoted conjugation gives 0')
# Supported cold coefficients: rows target, columns source.
weights = S.Matrix(2,2,lambda i,j:256*roots[i]**2*roots[j]+16*roots[i]*roots[j]**2)
assert weights==S.Matrix([[272*r**3,256*r*r+16*r],[256*r+16*r*r,272]])
q1,q2=S.symbols('q1 q2',real=True)
qb=(r**3*q1+q2)/T
assert S.cancel(qb*(1-qb)-(r**3*q1*(1-q1)+q2*(1-q2))/T-r**3*(q1-q2)**2/T**2)==0
print('PASS exact supported cold coefficients and occupation Jensen square')
# Correct six raw costs (the first two triangle entries repair the worker list).
H=((3*r**3+2)/2,(2*r**3+3)/2,(k(1,r)+T)/2,(k(1,r)+T)/2)
from itertools import combinations
derived_H=tuple(S.expand((sum(k(roots[l],roots[j]) for j,l in combinations([j for j in range(4) if j!=i],2))+3*roots[i]**3)/2) for i in range(4))
assert all(S.expand(h-dh)==0 for h,dh in zip(H,derived_H))
for name,p in [('B-A',T-k(1,r))]+[('H%d-A'%(i+1),h-k(1,r)) for i,h in enumerate(H)]:
    bs=bernstein(p);assert all(c>0 for c in bs)
    print(name,'Bernstein lower bound',min(bs))
assert k(1,a)==R(15,64) and k(1,b)==R(13,27)
assert S.factor(S.diff(k(1,r),r))==(r-2)*(3*r+2)
# Analytic coarse estimates used in the prose, including every slack type.
ub=v*R(13,27)-af+R(12880,4097)
assert ub<R(7,4) and 3*v-af>R(7,10) and a**3>5 and 5*v>af
assert Dc.subs(r,b)==R(12880,4097)
print('mu upper bound',ub,'<7/4; 3v-af=',3*v-af,'>7/10')
hstar=R(9477,1136000);theta=R(71,156)
assert theta*hstar==R(243,64000) and hstar<R(1,96)<R(1,4)
fa=(2*x-1)**2*(2*x+1)/(4*(1+x**3))
assert S.factor(S.diff(fa,x)-(2*x-1)*(2*x**3+3*x*x+12*x+2)/(4*(1+x**3)**2))==0
for xx in [R(3,7),R(4,7)]:
    val=fa.subs(x,xx);assert val>hstar
    print('endpoint',xx,'cost',val,'excess over h*',val-hstar)
lam=R(352,91);qstar=lam/544
lowc=gamma-R(3,2)*R(255,1456)/4096
lowm=lowc-gamma*lam**2/1088
assert af/gamma-3823==lam and qstar==R(11,1547)
assert lowm==R(36097261857,75597528301568)>R(19,40000)
assert S.expand(-gamma*lam*q+272*gamma*q*q+gamma*lam**2/1088-272*gamma*(q-qstar)**2)==0
assert R(9,28)-R(255,1456)==R(213,1456)>0
assert 1-R(4,3)*f-R(1408,3)*gamma==R(62189,1491308)>0
print('pure-cold strict floor',lowm,'>19/40000; q*',qstar)
print('ALL EXACT ALL-RATIO REPLAY CHECKS PASSED')
