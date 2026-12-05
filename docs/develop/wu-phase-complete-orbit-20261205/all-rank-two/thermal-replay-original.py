#!/usr/bin/env python3
"""Exact algebra replay for proof.txt; finite fixtures do not prove universality."""
from pathlib import Path
import hashlib,json,os,subprocess
import sympy as S
R=S.Rational
PIN='421d8ffe00c880fb37aded0665bc8961088cc540'
ROOT=Path('/Users/macstudio/omega/trureturing-source-theories')
env=dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0')
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,env=env,text=True).strip()
assert head==PIN,(head,PIN)
print('Pinned source HEAD:',head)
for name in ['WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md','WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md','WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md']:
 p=ROOT/'docs/develop/theory/ContextualSpacetimeQuantum'/name
 data=p.read_bytes()
 pinned=subprocess.check_output(['git','show',PIN+':'+str(p.relative_to(ROOT))],cwd=ROOT,env=env)
 assert data==pinned,('mutable working source differs',name)
 print('source sha256',name,hashlib.sha256(data).hexdigest(),'bytes match pinned Git object')

e=S.Matrix([[0,1],[0,0]]);z=S.diag(1,-1);I2=S.eye(2)
jw=S.kronecker_product(e,I2);jc=S.kronecker_product(z,e)
assert jw*jw.H+jw.H*jw==S.eye(4)
assert jc*jc.H+jc.H*jc==S.eye(4)
assert jw*jc+jc*jw==S.zeros(4)
assert jw.H*jc+jc*jw.H==S.zeros(4)
abs2=lambda x:S.expand_complex(x*S.conjugate(x)).expand()
vs=[]
for label in 'abcdxyzt':
 re,im=S.symbols(label+'r '+label+'i',real=True)
 vs.append(re+S.I*im)
a,b,c,d,x,y,zz,t=vs
u=S.Matrix([a,b,c,d]);v=S.Matrix([x,y,zz,t])
transition=sum(abs2((left.H*jump*right)[0]) for left,right in [(u,v),(v,u)] for jump in [jw,jc])
normu=sum(abs2(h) for h in u);normv=sum(abs2(h) for h in v)
sos=abs2(a*t-d*x-b*zz+c*y)+abs2(S.conjugate(a)*x+S.conjugate(d)*t)+abs2(S.conjugate(b)*y+S.conjugate(c)*zz)
assert S.expand(normu*normv-transition-sos)==0
print('PASS: full complex 16-real-variable CAR transition identity = three squares')

W=S.Matrix(4,4,lambda i,j:S.Symbol('W%d%d'%(i+1,j+1),real=True))
deg=[sum(W[i,j]+W[j,i] for j in range(4)) for i in range(4)]
r=[2,1,0,0]
k=S.Matrix(4,4,lambda i,j:(2*r[i]-r[j])**2*(2*r[i]+r[j]))
assert k==S.Matrix([[24,45,64,64],[0,3,8,8],[8,1,0,0],[8,1,0,0]])
energy36=sum(k[i,j]*W[i,j] for i in range(4) for j in range(4))
w=(8*sum(W[0,j] for j in range(4))+sum(W[1,j] for j in range(4)))/9
rhs1=8*W[0,0]+45*W[0,1]+56*(W[0,2]+W[0,3])+W[1,1]+7*(W[1,2]+W[1,3])
assert S.expand(energy36+9*(W[0,1]+W[1,0])-8*deg[0]-deg[1]-rhs1)==0
rhs2=24*W[0,1]+40*(W[0,2]+W[0,3])+6*W[1,1]+8*(W[1,2]+W[1,3])+8*(W[2,0]+W[3,0])+4*(W[2,1]+W[3,1])
assert S.expand(energy36-27*(w-R(1,9))-rhs2-3*(1-deg[1]))==0
print('PASS: both nonnegative warm identities, with exact degree-equation residuals')

root1=[2,1];root2=[4,1]
weights=S.Matrix(2,2,lambda i,j:256*root2[i]*root1[j]+16*root1[i]*root2[j])
assert weights==S.Matrix([[2176,1056],[576,272]])
q1,q2=S.symbols('q1 q2',real=True);q=(8*q1+q2)/9
assert S.expand(q*(1-q)-(8*q1*(1-q1)+q2*(1-q2))/9-R(8,81)*(q1-q2)**2)==0
print('PASS: exact supported cold weights and same-occupation Jensen square')

gamma=R(9,4*4097);f=R(765,1456);fc=4*f;lam=R(352,91)
B=R(62189,1491308);coef=R(1408,3)
assert fc/gamma-3823==lam
assert 1-R(4,3)*f-coef*gamma==B>0
qstar=lam/544
assert qstar==R(11,1547)
low_c0=gamma-R(3,2)*R(255,1456)/4096
low_m=low_c0-gamma*lam**2/1088
assert low_c0==R(23702787,48867180544)
assert low_m==R(36097261857,75597528301568)>R(19,40000)
q=S.Symbol('q',real=True)
assert S.expand((-gamma*lam*q+272*gamma*q*q)-(-gamma*lam**2/1088+272*gamma*(q-qstar)**2))==0
print('PASS: B =',B,'>0; qstar =',qstar)
print('PASS: strict floor m >',low_m,'> 19/40000; excess =',low_m-R(19,40000))
# Entropy constant identity at the two fixed joint eigenvalues.
h=S.log(9)-R(8,9)*S.log(8)
w0,q0=S.symbols('w q',real=True)
ent=-h+S.log(9)-(1-w0)*S.log(8)+S.log(4097)-(1-q0)*S.log(4096)
assert S.expand_log(ent-((w0-R(1,9))*S.log(8)+S.log(R(4097,4096))+12*q0*S.log(2)),force=True).expand()==0
print('PASS: fixed-spectrum full entropy identity')

# Exact rational-complex physical fixtures. U columns are joint eigenvectors.
def givens(i,j,parameter,phase=1):
 co=(1-parameter**2)/(1+parameter**2);si=2*parameter/(1+parameter**2)
 G=S.eye(4);G[i,i]=G[j,j]=co;G[i,j]=-S.conjugate(phase)*si;G[j,i]=phase*si
 assert G.H*G==S.eye(4)
 return G

def simplify_matrix(M): return M.applyfunc(S.simplify)

def evaluate(U):
 U=simplify_matrix(U);assert simplify_matrix(U.H*U)==S.eye(4)
 rho=simplify_matrix(U*S.diag(8,1,0,0)*U.H/9)
 rootA=simplify_matrix(U*S.diag(2,1,0,0)*U.H)
 rootB=simplify_matrix(U*S.diag(4,1,0,0)*U.H)
 def actual_energy(J,odds):
  lin=S.trace(rho*(odds**3*J*J.H+J.H*J))
  m1=S.trace(rootB*J*rootA*J.H)/9
  m2=S.trace(rootA*J*rootB*J.H)/9
  return S.simplify(R(9,4*(1+odds**3))*(lin-odds**2*m1-odds*m2))
 ew=actual_energy(jw,2);ec=actual_energy(jc,16)
 unsigned_difference=S.simplify(ec-actual_energy(S.kronecker_product(I2,e),16))
 warm=S.simplify(S.trace(rho*jw*jw.H));q=S.simplify(S.trace(rho*jc*jc.H))
 K=simplify_matrix(U.H*jw*U);C=simplify_matrix(U.H*jc*U)
 assert ew==S.simplify(sum(k[i,j]*abs2(K[i,j]) for i in range(4) for j in range(4))/36)
 cross=S.simplify(abs2(C[0,1])+abs2(C[1,0]));assert 4*ew-cross>=0
 coldgap=S.simplify(ec-gamma*(1+3823*q+272*q*q-coef*ew));assert coldgap>=0
 # Delta-F(q)-B Ew; all logarithms cancel exactly here.
 gap=S.simplify((1-B)*ew+ec-f*(warm-R(1,9))-fc*q-gamma+gamma*lam*q-272*gamma*q*q)
 assert gap>=0
 # Same-marginal gain formula (G) cancels to this same cold gap,
 # for completely arbitrary exact marginal mixed traces M1,M2.
 M1,M2=S.symbols('M1 M2',real=True)
 marg=gamma*(1+4095*q-256*M1-16*M2)
 gainrhs=gamma*(256*M1+16*M2-272*q*(1-q)-coef*ew)
 assert S.simplify((ec-marg)-gainrhs-coldgap)==0
 sigma=S.Matrix([[sum(rho[2*i+j,2*i+l] for i in range(2)) for l in range(2)] for j in range(2)])
 sm=S.simplify((1-S.sqrt(1-4*sigma.det()))/2)
 return dict(signed_minus_unsigned=str(unsigned_difference),q=str(q),s_decimal=str(S.N(sm,12)),Ew=str(ew),transition_margin=str(4*ew-cross),T1_gap=str(gap),cold_gap=str(coldgap))

# Base product with genuinely imaginary cold coherence, q=400/10201.
V=S.Matrix([[99,20*S.I],[20*S.I,99]])/101
assert V.H*V==I2
U0=S.kronecker_product(I2,V)*S.Matrix.hstack(S.eye(4)[:,3],S.eye(4)[:,1],S.eye(4)[:,2],S.eye(4)[:,0])
base=evaluate(U0);assert base['Ew']=='0' and base['T1_gap']=='0' and base['cold_gap']=='0'
fixtures=[('product',U0),('high-null-open',U0*givens(0,3,R(1,31),S.I)),('low-null-open',U0*givens(1,2,R(1,29),1)),('complex-physical',givens(0,2,R(1,37),S.I)*givens(1,2,R(1,41))*U0*givens(0,3,R(1,53),S.I))]
for name,U in fixtures:
 result=evaluate(U)
 if name=='complex-physical':
  assert result['signed_minus_unsigned']!='0'
  qs=S.Rational(result['q']);assert R(1,10240)<qs<R(2724999,50000000)
  # The decimal s is only output; an exact determinant test below proves
  # both strict upper cuts needed for the requested residual rectangle.
  rr=simplify_matrix(U*S.diag(8,1,0,0)*U.H/9)
  sig=S.Matrix([[sum(rr[2*i+j,2*i+l] for i in range(2)) for l in range(2)] for j in range(2)])
  tcut=min(R(11,2000),qs-R(1,400));assert 0<tcut<R(1,2)
  assert S.simplify(sig.det())<tcut*(1-tcut)
  print('PASS: complex signed fixture lies strictly inside requested q,s rectangle')
 print('PASS exact physical fixture',name,json.dumps(result,sort_keys=True))
# Product identity for every q: compressed cold is diagonal, so the
# warm energy and the complete gap vanish algebraically.
Q=S.Symbol('Q',real=True)
assert S.expand(gamma*(1+4095*Q-272*Q*(1-Q))-fc*Q-(gamma-gamma*lam*Q+272*gamma*Q**2))==0
print('PASS: product attainment for every q; unique equality follows from Ew=0')
print('ALL EXACT REPLAY CHECKS PASSED. Universal inequalities are the analytic proof in proof.txt.')
