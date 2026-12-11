#!/usr/bin/env python3
"""Independent exact checks for §§90–91; quantified results use the prose proof."""
import sympy as S
n=0
def eq(a,b,label):
 global n
 assert S.cancel(a-b)==0,label
 n+=1
x,C,g,t=S.symbols('x C g t',positive=True)
# Exact analytic continuation of a cable at zero distributed capacity.
z=S.symbols('z')
a=S.series(z*S.coth(z),z,0,8).removeO()
b=S.series(z/S.sinh(z),z,0,8).removeO()
eq(a,1+z**2/3-z**4/45+2*z**6/945,'cable diagonal series')
eq(b,1-z**2/6+7*z**4/360-31*z**6/15120,'cable off-diagonal series')
eq(a-b,z**2/2-z**4/24+z**6/240,'symmetric cable increment')
eq(a+b-2,z**2/6-z**4/360+z**6/15120,'antisymmetric cable increment')
w=S.symbols('w')
eq((1+w*w)/3+w/3-w*w,(1-w)*(1+2*w)/3,'fixed-mass first cable variation')
# The exact rational leaf realization depends smoothly on load coordinates
# at a fixed physical capacity; compute the entire map before differentiating.
gamma,eta,c,lam=S.symbols('gamma eta c lam',positive=True)
eq(c-c*c/(x*c/lam+c),c*x/(x+lam),'nonnegative internal ground attains exact minimal mass')
M=S.Integer(3); tt=S.Rational(1,10); dd=S.Rational(1,10)
base=eta+(1+tt)**2*c/lam
r=dd**2/(lam*(M-base)-2*(1+tt)*dd)
cs=[r,c-r]; ds=[tt*r+dd,tt*(c-r)]
leaves=[(ci+di,(ci+di)*di/ci,(ci+di)**2/(ci*lam)) for ci,di in zip(cs,ds)]
hub=gamma-sum(ds)
load=eta*x+hub
for gi,hi,mi in leaves:
 load+=gi-gi**2/(gi+hi+x*mi)
eq(sum(mi for gi,hi,mi in leaves)+eta,M,'exact mass in smooth coordinates')
eq(load,gamma+eta*x+c*x/(x+lam),'physical coordinate map equals canonical map')
# No numerical approximation or finite-difference Jacobians.
point={gamma:2,eta:1,c:1,lam:2}
params=[gamma,eta,c,lam]
J=S.Matrix([[S.diff(load,p).subs(point).subs(x,xi) for p in params] for xi in (1,4,9,16)])
assert S.cancel(J.det()) != 0
n+=1
point0={**point,eta:0}
J0=S.Matrix([[S.diff(load,p).subs(point0).subs(x,xi) for p in (gamma,c,lam)] for xi in (1,4,9)])
assert S.cancel(J0.det()) != 0
n+=1
print('k=1 exact opening Jacobian determinant:',S.cancel(J.det()))
print('k=1 exact massless Jacobian determinant:',S.cancel(J0.det()))
# k=2 confluent evaluation with both visible residues positive.
l1,l2,c1,c2=S.symbols('l1 l2 c1 c2',positive=True)
f=gamma+eta*x+c1*x/(x+l1)+c2*x/(x+l2)
q={gamma:2,eta:1,c1:1,c2:3,l1:2,l2:5}
p=[gamma,eta,c1,l1,c2,l2]
for nodes,indices in [(range(1,7),range(6)),(range(1,6),[0,2,3,4,5])]:
 jac=S.Matrix([[S.diff(f,p[j]).subs(q).subs(x,xi) for j in indices] for xi in nodes])
 assert jac.det()!=0
 n+=1
# Physical current-to-temperature weights change with the actual atomic mass.
K=S.Matrix([[3,-2],[-2,4]]); mass=S.diag(1,2)
alpha=S.symbols('alpha',positive=True)
Q=K+x*mass
T=Q.inv()[0,0]
eq((alpha*Q).inv()[0,0],T/alpha,'physical total-current mass scaling')
eq(S.limit(x*(alpha*Q).inv()[0,0],x,S.oo),1/alpha,'heat weight at t=0 is inverse tip mass')
eq((alpha*(K+x*mass)).det()/(alpha*mass).det(),(x+1)*(x+4),'mass-normalized spectrum scaling')
print('PASS:',n,'independent exact assertions; no floating point.')
