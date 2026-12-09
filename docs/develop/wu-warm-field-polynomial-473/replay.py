#!/usr/bin/env python3
"""Exact physical CAR check and outward-Arb scalar checks. No repo writes."""
import sympy as sp
from flint import arb, ctx
ctx.prec = 192
Q=sp.Rational
I=sp.I

def rot(i,j,c,s,z):
    assert c*c+s*s==1 and sp.simplify(z*sp.conjugate(z))==1
    V=sp.eye(4)
    V[i,i]=V[j,j]=c
    V[i,j]=-sp.conjugate(z)*s
    V[j,i]=z*s
    assert V.H*V==sp.eye(4)
    return V

def aq(x):
    x=Q(x)
    return arb(int(x.p))/arb(int(x.q))

Jc,Jw=sp.zeros(4),sp.zeros(4)
Jc[0,2]=Jc[1,3]=1
Jw[0,1],Jw[2,3]=1,-1
for J in [Jc,Jw]:
    assert J*J==sp.zeros(4)
    assert J.H*J+J*J.H==sp.eye(4)
assert Jc*Jw+Jw*Jc==sp.zeros(4)
assert Jc*Jw.H+Jw.H*Jc==sp.zeros(4)

warm_local=sp.Matrix([[Q(99,101),-Q(20,101)],[Q(20,101),Q(99,101)]])
U=(sp.kronecker_product(sp.eye(2),warm_local)
   *rot(0,3,Q(40,41),Q(9,41),I)
   *rot(0,1,Q(3,5),Q(4,5),1)
   *rot(1,2,Q(5,13),Q(12,13),1)
   *rot(0,2,Q(15,17),Q(8,17),I))
x=[sp.Integer(v) for v in [1,2,4,200]]
U=sp.simplify(U)
assert sp.simplify(U.H*U)==sp.eye(4)
M=sp.simplify(U*sp.diag(*x)*U.H)
T=sum(v**3 for v in x)
rho=sp.simplify(M**3/T)
assert T==8000073 and sp.trace(rho)==1
rows=[]
for J in [Jc,Jw]:
    row=tuple(sp.simplify(v) for v in [sp.trace(rho*J*J.H),
      sp.trace(M**2*J*M*J.H)/T,sp.trace(M*J*M**2*J.H)/T])
    rows.append(row)
    print('ACTUAL (q,A,B)',tuple(str(v) for v in row))
    print('APPROX (not acceptance)',tuple(float(v) for v in row))
cycle=sp.simplify(sp.im(rho[0,1]*rho[1,2]*rho[2,0]))
print('IMAGINARY CYCLE 012',cycle)
print('PARITY MIXING',rho*sp.diag(1,-1,-1,1)!=sp.diag(1,-1,-1,1)*rho)

# Exact no-interior polynomial, including every coefficient-box vertex.
v,z,a,q,A,B=sp.symbols('v z a q A B', real=True)
P=(-4*a*q*v**6+3*A*v**5+6*B*v**4+(9-4*a)*(2*q-1)*v**3
   -6*A*v**2-3*B*v+4*a*(1-q))
f=Q(9,4)*(q*v**3+1-q-A*v**2-B*v)/(1+v**3)-a*(3*q*sp.log(v)+sp.log(1+v**-3))
assert sp.simplify(sp.diff(f,v)-3*P/(4*v*(1+v**3)**2))==0
t=sp.symbols('t',nonnegative=True)
H=lambda zz: -2*a*(zz**2-1)+3*t*(zz+2)
assert sp.factor(P.subs({q:Q(1,2),A:t,B:t})-(v-1)*(v+1)*v**2*H(v+1/v))==0
c=sp.Poly(P.subs(v,1+z),z)
bounds=[-Q(79,20),-Q(171,10),-Q(423,25),-Q(693,125),-Q(3,100),-Q(141,500),-Q(9,125)]
from itertools import product
vertices=list(product([Q(9,40),Q(1,2)],[Q(2,25),Q(9,100)],[0,Q(1,20)],[0,Q(1,20)]))
for i,bd in enumerate(bounds):
    vals=[c.nth(i).subs(dict(zip([a,q,A,B],p))) for p in vertices]
    assert max(vals)==bd<0
assert sum(Q(3)**k/sp.factorial(k) for k in range(9))>20
assert Q(143,157)>Q(9,10)
assert Q(9,40)*Q(2,25)/27==Q(1,1500)
print('EXACT SHIFTED COEFFICIENT UPPER BOUNDS',*[str(vv) for vv in bounds])

# All inequalities here use actual rational invariants of this same rho.
qc,Ac,Bc=rows[0]; qw,Aw,Bw=rows[1]
assert Q(2,25)<qw<Q(9,100)
assert 0<Aw<Q(1,20) and 0<Bw<Q(1,20)
assert Q(4819,100000)<qc<Q(4820,100000)
assert Q(8362,100000)<qw<Q(8363,100000)
assert Q(3832,100000)<Aw<Q(3834,100000)
assert Q(4737,100000)<Bw<Q(4738,100000)
assert Q(1,13)<qw<Q(3,20) and Q(1,100)<qc<Q(3,40)
assert cycle!=0
parity=sp.diag(1,-1,-1,1)
assert rho*parity!=parity*rho

# Independent original-observable generator readback, not the invariant formula.
R,warm=Q(16),Q(2)
G0=sp.diag(1,sp.sqrt(warm),sp.sqrt(R),sp.sqrt(R*warm))
X0=sp.simplify(G0.inv()*M*G0.inv())
LX=sp.zeros(4)
expected=0
for J,u,row in zip([Jc,Jw],[R,warm],rows):
    N,QQ=J.H*J,J*J.H
    LX+=((N*X0+X0*N-2*J.H*X0*J)
          +u**3*(QQ*X0+X0*QQ-2*J*X0*J.H))/(1+u**3)
    qq,aa,bb=row
    expected+=Q(9,4)*(u**3*qq+1-qq-u**2*aa-u*bb)/(1+u**3)
assert sp.simplify(Q(9,8)*sp.trace(M**2*G0*LX*G0)/T-expected)==0
print('ORIGINAL SIGNED GENERATOR READBACK exact equality')

# Outward scalar check of the actual original deficit, with exact eigenvalues.
def alpha(u):
    return 3*(u*u-1)/(4*(u*u+u+1)*u.log())
S=-sum(aq(xx**3/T)*aq(xx**3/T).log() for xx in x)
def energy(u,row):
    qq,aa,bb=map(aq,row)
    return aq(Q(9,4))*(u**3*qq+1-qq-u**2*aa-u*bb)/(1+u**3)
def field(u,row):
    return 3*aq(row[0])*u.log()+(1+u**(-3)).log()
def delta(R,u):
    return energy(R,rows[0])+energy(u,rows[1])-alpha(R)*(-S+field(R,rows[0])+field(u,rows[1]))
d16_2,d16_16=delta(arb(16),arb(2)),delta(arb(16),arb(16))
assert d16_2>aq(Q(1,750)) and d16_16>0
assert arb(3).log()>1 and arb(8).log()>2
print('ARBITRARY-RANK SECTOR MARGIN (16,2) > 1/750')
print('ACTUAL DEFICIT (16,2)',d16_2)
print('ACTUAL DEFICIT (16,16)',d16_16)
print('ACTUAL FIELD IMPROVEMENT',d16_2-d16_16)

# Check only the named prior general middle-gap comparison at this witness.
R,u=arb(16),arb(2)
K=3*R**3/(2*(R+1)*(1+R**3)**3)
sep=(R/u).log()
mu=K*sep**2*(u.log()+sep/4)**2
d=aq(Q(4**3-2**3,200**3))
old_bound=mu-d*(aq(Q(9,2))+alpha(R)*(4*arb(1).exp()/d).log())
assert old_bound<0
print('PRIOR (36.2) SUFFICIENT LOWER BOUND',old_bound)

# Equal-field near-hot check: genuine original one-mode first-chaos observable,
# passive Gibbs factor, both actual fields at r. Outward arithmetic only.
def hot_ray(eps):
    r=1+eps; k=eps**2
    disc=((r-1)**2+4*r*k*k).sqrt()
    lp=(1+r+disc)/2; lm=(1+r-disc)/2
    tm=1+r**3+3*r*(1+r)*k*k
    n1=r**3+r*k*k*(1+2*r)
    ent=3*(lp**3*lp.log()+lm**3*lm.log())-tm*tm.log()+tm*(1+r**3).log()-3*n1*r.log()
    en=aq(Q(9,4))*r*(1+r)*k*k
    de=(1+r**3)*(en-alpha(r)*ent)/(r**3*lp**3)
    invr=1/r; mr=lm/lp
    dist=invr-mr
    spread=1-invr*mr
    scale=dist*(2*eps+dist)
    return de/(scale*scale),de/(dist*dist),de/(spread**4)
ctx.prec=384
for n in [5,6,7]:
    eps=aq(Q(1,10**n))
    assert 3*(1+eps).log()<aq(Q(1,3600))
    vals=hot_ray(eps)
    assert vals[0]>aq(Q(2,5)) and vals[0]<aq(Q(3,5))
    print('NEAR-HOT r=1+10^(-%d), k=10^(-%d)'%(n,2*n),*[str(xx) for xx in vals])
# Full-ball rational perturbation budget.
assert 199**3>7000000
assert Q(18*201**2,7000000*100)<Q(11,10000)
assert Q(24*201**2,7000000*100)<Q(14,10000)
assert Q(8362,100000)-Q(11,10000)>Q(2,25)
assert Q(8363,100000)+Q(11,10000)<Q(9,100)
assert Q(3834,100000)+Q(14,10000)<Q(1,20)
assert Q(4738,100000)+Q(14,10000)<Q(1,20)
print('FULL HERMITIAN ROOT BALL radius 1/100 certified')
print('PASS: exact physical, all-field coefficient, and outward checks')
