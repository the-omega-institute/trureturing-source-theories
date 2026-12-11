#!/usr/bin/env python3
"""Exact rational-complex supporting replay; no floating point assertions."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import sympy as S

OUT=Path(__file__).resolve().parent
checks=[]
def ck(name,cond):
    if not cond: raise AssertionError(name)
    checks.append(name)
def rat(x):
    x=S.cancel(S.expand_complex(x))
    return F(int(S.numer(x)), int(S.denom(x)))
def norm2(A):
    return S.simplify(S.trace(A.H*A))
def comm(A,B): return A*B-B*A

e=S.Matrix([[0,1],[0,0]]); eye=S.eye(2); Z=S.diag(1,-1)
Jw=S.kronecker_product(e,eye); Jc=S.kronecker_product(Z,e)
ck('literal minus sign',Jc[2,3]==-1)
ck('signed CAR',Jw*Jc+Jc*Jw==S.zeros(4))
ck('adjoint signed CAR',Jw.H*Jc+Jc*Jw.H==S.zeros(4))
P0=S.kronecker_product(eye,S.ones(2)/2)
ck('P0 projection',P0*P0==P0 and S.trace(P0)==2)
ck('warm commutator zero',comm(P0,Jw)==S.zeros(4))
ck('cold commutator exact norm',norm2(comm(P0,Jc))==1)

# General two-argument second derivative, including normalization centering.
a,b,tau,f,g,t=S.symbols('a b tau f g t',positive=True)
mon=(a*(1+t*f))**(1-tau)*(b*(1+t*g))**tau
ans=S.diff(mon,t,2).subs(t,0)
ck('weighted geometric mean exact Hessian',
   S.simplify(ans+tau*(1-tau)*a**(1-tau)*b**tau*(f-g)**2)==0)
ck('loop derivative vanishes',S.simplify(ans.subs(g,f))==0)

# Rational atanh enclosure log 2, with its exact geometric remainder.
x=F(1,3); terms=16
ll=2*sum((x**(2*k+1)/F(2*k+1) for k in range(terms)),F(0))
lu=ll+2*x**(2*terms+1)/(F(2*terms+1)*(1-x*x))
ck('log2 bounds',F(69,100)<ll<lu<F(7,10))
alpha_lower=F(1275,5096)
ck('alpha3 lower bound from log',F(255,1456)/lu>alpha_lower>F(1,4))
ck('cold real-band coefficient',F(4+1024,2*4097)==F(514,4097))
curv_margin=F(1,4)*F(2,9)-F(2,5)*(F(514,4097)*F(51,50)**2+F(1,5000))
ck('continuum margin exact',curv_margin==F(3541,1084500))
ck('continuum margin exceeds 1/400',curv_margin-F(1,400)==F(3319,4338000)>0)

# At the uniform density, U0 satisfies exactly the inherited spectral
# first-order equation; it violates the necessary spectral Hessian test.
H=S.Matrix([[1,1],[1,-1]])
U0=S.kronecker_product(H,H)/2
ck('rational Hadamard unitarity',U0.H*U0==S.eye(4))
Q=S.diag(1,0,1,0)
ck('native cold spectral cut',U0*Q*U0.H==P0)
w0=[]
for J in [Jw,Jc]:
    B=U0.H*J*U0
    w=S.Matrix(4,4,lambda i,l:S.simplify(B[i,l]*S.conjugate(B[i,l])))
    ck('all uniform row sums half '+str(len(w0)),all(sum(w[i,l] for l in range(4))==S.Rational(1,2) for i in range(4)))
    ck('all uniform column sums half '+str(len(w0)),all(sum(w[i,l] for i in range(4))==S.Rational(1,2) for l in range(4)))
    w0.append(w)
# At p_i=1/4 all oriented monomial derivatives give their coefficient
# times their exponent; the row/column identities prove exact spectral
# stationarity for arbitrary U_j,V_j,q_j, hence all real s>1.
th,uu,vv,qq=S.symbols('theta uu vv qq',real=True)
partial=uu*((1-th)/2+th/2)+vv*(th/2+(1-th)/2)+qq/2
ck('symbolic first order spectral stationarity',S.simplify(partial-(uu+vv+qq)/2)==0)

# Explicit complex four-root fixture, with a moved (not fixed) P0 cut.
zeta=(S.Integer(999999)-2000*S.I)/1000001
v=S.Matrix([1,1,1,S.I])/2
V=S.eye(4)+(zeta-1)*v*v.H
U=S.simplify(V*U0)
ck('unit circle phase',S.simplify(zeta*S.conjugate(zeta))==1)
ck('unitary rational complex frame',S.simplify(U.H*U)==S.eye(4))
ks=[40,39,38,37]; masses=[k**6 for k in ks]; total=sum(masses)
ps=[F(k,total) for k in masses]
rho=S.simplify(U*S.diag(*[S.Rational(k,total) for k in masses])*U.H)
P=S.simplify(U*Q*U.H)
ck('faithful explicit four distinct masses',len(set(ps))==4 and min(ps)>0 and sum(ps)==1)
ck('spectral ratio strictly above half',F(37**6,40**6)>F(1,2))
ck('spectral projection',S.simplify(P*P)==P and S.trace(P)==2 and S.simplify(comm(P,rho))==S.zeros(4))
dist2=rat(norm2(P-P0))
ck('cut is moved and strictly within tube',0<dist2<F(1,10000))
ck('explicit uniform cut bound',dist2<=F(32,1000001)<F(1,10000))
D=S.diag(1,4096,8,32768)/36873
ck('physical trace and Hermitian state',S.trace(rho)==1 and rho.H==rho)
ck('noncommuting positive temperature state',S.simplify(comm(rho,D))!=S.zeros(4))
ck('nonreal state entry',any(S.simplify(S.im(rho[i,l]))!=0 for i in range(4) for l in range(4)))

# Exact s=3 curvature, from the literal signed transition weights.
cut=[1,0,1,0]
cut_mass=sum(ps[i] for i in [0,2]); var=cut_mass*(1-cut_mass)
hess_energy=F(0)
weights=[]
for odds,J in [(2,Jw),(16,Jc)]:
    B=S.simplify(U.H*J*U)
    w=[[rat(B[i,l]*S.conjugate(B[i,l])) for l in range(4)] for i in range(4)]
    weights.append(w)
    for i in range(4):
        for l in range(4):
            c=F(odds**2*ks[i]**4*ks[l]**2+odds*ks[i]**2*ks[l]**4,2*(1+odds**3)*total)*w[i][l]
            hess_energy += c*(cut[i]-cut[l])**2
fixture_upper=hess_energy-F(1,4)*var
ck('exact fixture negative curvature',fixture_upper < -F(1,400))
ck('exact cut variance bound',var>=F(2,9))

# Independent s=3 native Lindblad contraction on M=U diag(k^2) U*.
# The transformed generator GL(G^-1 M G^-1)G is rational because the
# actual root odds are 2 and 16. Its derivation uses GJG^-1=t^-1/2 J.
M=S.simplify(U*S.diag(*[k*k for k in ks])*U.H)
Btot=S.zeros(4)
cell_energy=F(0)
for j,(odds,J) in enumerate([(2,Jw),(16,Jc)]):
    N=J.H*J; Qj=J*J.H
    a=S.Rational(1,1+odds**3); b=S.Rational(odds**3,1+odds**3)
    Btot+=a*(N*M+M*N)+b*(Qj*M+M*Qj)-2*a*odds*J.H*M*J-2*b/odds*J*M*J.H
    gamma=F(9,4*(1+odds**3))
    for i in range(4):
        for l in range(4):
            xx,yy=ks[i]**2,ks[l]**2
            cell_energy+=gamma*(odds*xx-yy)**2*(odds*xx+yy)*weights[j][i][l]
direct_energy=rat(S.Rational(9,8)*S.trace(M*M*Btot))
ck('literal transformed Lindblad equals directed energy',direct_energy==cell_energy)
ck('correct native mass',S.simplify(S.trace(M**3))==total)

# Same deficit and second-order expression are symmetric under s <-> s'.
# This is checked only as an identity, with no new endpoint theorem.
z,pi,pl=S.symbols('z pi pl',positive=True)
cell=z**(1-th)*pi**(1-th)*pl**th+z**th*pi**th*pl**(1-th)
ck('conjugate symmetric curvature cell',S.simplify(cell-cell.subs(th,1-th))==0)

result={
 'status':'passed', 'check_count':len(checks), 'checks':checks,
 'arithmetic':'exact rational and Gaussian rational; symbolic derivative identities',
 'theory_pin':'18c7dafc4c75c5f2d8b3f353e89c9a69581ed6a5',
 'log2_enclosure':[str(ll),str(lu)],
 'universal_negative_curvature_margin':str(curv_margin),
 'fixture':{'mass_numerators':masses,'mass_denominator':total,
            'ratio':str(min(ps)/max(ps)), 'projection_distance_squared':str(dist2),
            'exact_s3_energy_curvature':str(hess_energy),
            'cut_variance':str(var),
            'strict_upper_bound_on_native_Phi_second_derivative':str(fixture_upper)},
 'scope':'Supporting exact identities and finite fixture; continuum theorem rests on proof.txt',
 'sympy_version':S.__version__,
 'replay_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
}
(OUT/'replay-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','check_count','universal_negative_curvature_margin','fixture']},indent=2))
