#!/usr/bin/env python3
"""Exact rational/SymPy replay for proof.txt; no repository writes."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json

# Interval bounds use Fractions; exact complex matrices and divided differences
# use SymPy Rational arithmetic.
G=F(9,16388); fieldw=F(765,1456); fieldc=F(765,364); theta=F(71,156)
slo,shi=F(1,4200),F(1,4000)
xl,xh,yl=F(6197,100000),F(63,1000),F(9999,10000)
assert xl**3<slo and xh**3>shi and yl**3<1-shi
A=(4095*G-fieldc)*(1-2*shi)-272*G+512*G*xl**2*yl+32*G*xl*yl**2
B=272*G*(yl-xh)*(yl**2-xh**2)
assert 4095*G-fieldc>0 and A>-F(1,30000) and B>F(139,1000)
xi0=F(39,4000)
assert (F(1,100)-shi)/(1-2*shi)>xi0
assert 2*F(139,1000)*xi0-F(1,30000)>0
coldfloor=F(139,1000)*xi0**2-F(1,30000)*xi0
assert coldfloor>F(1,80000)
assert 7000000<2**23
loss=F(23*255,1456)
assert loss<F(81,20)
strip=F(1,400000)
margin=F(1,80000)-F(81,20)*strip
assert margin>F(1,500000)
assert F(21,200)-F(3,2000)==F(207,2000)
assert F(179,200)-F(1,7000000)<F(179,200)

# Broader marginal sector, using monotonicity of the linear coefficient A(s).
wide_slo,wide_shi=F(1,5000),F(3,2000)
wide_xl,wide_yl=F(5848,100000),F(9999,10000)
wide_xh,wide_ylo=F(115,1000),F(9994,10000)
assert wide_xl**3<wide_slo and wide_yl**3<1-wide_slo
assert wide_xh**3>wide_shi and wide_ylo**3<1-wide_shi
assert wide_shi<F(1,64) and 2-3*wide_shi>F(7,4)
A_derivative_lower=512*G*F(7,3)-2*(4095*G-fieldc)
assert A_derivative_lower>0
wide_A=(4095*G-fieldc)*(1-2*wide_slo)-272*G+512*G*wide_xl**2*wide_yl+32*G*wide_xl*wide_yl**2
wide_B=272*G*(wide_ylo-wide_xh)*(wide_ylo**2-wide_xh**2)
assert wide_A>-F(1,5000) and wide_B>F(13,100)
wide_xi=F(17,2000)
assert (F(1,100)-wide_shi)/(1-2*wide_shi)>wide_xi
assert 2*F(13,100)*wide_xi-F(1,5000)>0
wide_coldfloor=F(13,100)*wide_xi**2-F(1,5000)*wide_xi
assert wide_coldfloor==F(3077,400000000)>F(3,400000)
wide_margin=F(3,400000)-F(81,20)*F(1,1000000)
assert wide_margin==F(69,20000000)>F(1,300000)

# Arithmetic supporting the analytic Cauchy bounds in proof.txt.
assert F(1,2**23)-3*F(1,2**28)>F(1,2**24)
assert 1+3*F(1,2**28)<2
assert 2**24+1<2**25 and 29<64
assert 2*F(9,4)*(8+8+36+36)+4*2*(64+16)<2**12
assert 2**12*(2**28)**3==2**96
assert 2**12*8==2**15

# Exact thermal quadratic on all marginal-preserving cold off-block directions.
# Matrix normalization: rho(eps)=(N+eps H)/36873, N=diag(1,4096,8,32768).
import sympy as S
Q=S.Rational
roots=[Q(1),Q(16),Q(2),Q(32)]; n=[r**3 for r in roots]; total=sum(n)
Jw=S.zeros(4);Jw[0,2]=Jw[1,3]=1
Jc=S.zeros(4);Jc[0,1]=1;Jc[2,3]=-1

def fd1(i,j,k):
    if n[i]==n[j]:return Q(k,3)*roots[i]**(k-3)
    return (roots[i]**k-roots[j]**k)/(n[i]-n[j])
def fd2(i,j,l,k):
    if n[i]!=n[l]:return (fd1(i,j,k)-fd1(j,l,k))/(n[i]-n[l])
    if n[j]!=n[i]:return (roots[j]**k-roots[i]**k-Q(k,3)*roots[i]**(k-3)*(n[j]-n[i]))/(n[j]-n[i])**2
    return Q(k,3)*(Q(k,3)-1)*roots[i]**(k-6)/2

def pows(H,k):
    return (S.diag(*[r**k for r in roots]),
       S.Matrix(4,4,lambda i,j:fd1(i,j,k)*H[i,j]),
       S.Matrix(4,4,lambda i,j:sum(fd2(i,l,j,k)*H[i,l]*H[l,j] for l in range(4))))
def energy2(H,t,J):
    X=pows(H,1);Y=pows(H,2)
    m1=sum(S.trace(Y[a]*J*X[2-a]*J.H) for a in range(3))
    m2=sum(S.trace(X[a]*J*Y[2-a]*J.H) for a in range(3))
    return S.simplify(-Q(9,4*(1+t**3))*(t*t*m1+t*m2)/total)
def alpha_entropy2(H):
    # All n_i are powers of 2. alpha*log2=255/1456.
    ex=[0,12,3,15]
    return sum(Q(255,1456)*Q(ex[i]-ex[j],n[i]-n[j])*H[i,j]*H[j,i] for i in range(4) for j in range(i+1,4))/total

def Hdir(j,imag=False):
    H=S.zeros(4);val=S.I if imag else S.Integer(1)
    pairs=[[(0,1,1),(2,3,-1)],[(0,3,1)],[(1,2,1)]][j]
    for i,k,sign in pairs:H[i,k]=sign*val;H[k,i]=S.conjugate(sign*val)
    return H
Hs=[Hdir(j,im) for j in range(3) for im in [False,True]]
def deficit2(H):return S.factor(energy2(H,2,Jw)+energy2(H,16,Jc)-alpha_entropy2(H))
quadratic=[deficit2(H) for H in Hs]
assert all(v>0 for v in quadratic)
thermal_hessian_ratios=[quadratic[0]*total**2/2,quadratic[2]*total**2,quadratic[4]*total**2]
assert all(v>1 for v in thermal_hessian_ratios)
for i in range(6):
    assert quadratic[i]==quadratic[2*(i//2)]
    for j in range(i):assert deficit2(Hs[i]+Hs[j])==quadratic[i]+quadratic[j]

# The isospectral complex corner rotation, and a rational cold rotation.
T=sum(r**3 for r in [F(1,16),F(1),F(1,8),F(2)])
width=F(32767,36873)
ew_over_z=F(9207,4228)
full_over_z=2*ew_over_z-fieldw-fieldc
assert full_over_z==F(54279,31408)>0
badlimit=theta*ew_over_z-F(15*255,1456)
assert badlimit==-F(89919,54964)<0

cs=Q(3999999,4000001);sn=Q(4000,4000001)
V=S.eye(4);V[0,0]=V[3,3]=cs;V[0,3]=V[3,0]=S.I*sn
O=S.Matrix([[Q(323,325),-Q(36,325)],[Q(36,325),Q(323,325)]])
U=S.kronecker_product(S.eye(2),O)*V
assert U.H*U==S.eye(4)
X=U*S.diag(*roots)*U.H;Y=X*X;rho=X**3/total
assert rho==rho.H and S.trace(rho)==1
sigma=S.Matrix(2,2,lambda i,j:rho[i,j]+rho[2+i,2+j])
s=Q(9,36873)+Q(32767,36873)*sn**2
L=Q(9,36873);z=s-L
assert sigma.det()==s*(1-s)
assert Q(1,4200)<s<Q(1,4000) and 0<z<Q(1,400000)
q=sigma[0,0];w=rho[0,0]+rho[1,1]
assert Q(1,100)<q<Q(1,50)
def energy(t,J):
    lin=S.trace(rho*(t**3*J*J.H+J.H*J))
    return S.factor(Q(9,4*(1+t**3))*(lin-(t*t*S.trace(Y*J*X*J.H)+t*S.trace(X*J*Y*J.H))/total))
Ew=energy(2,Jw);Ec=energy(16,Jc)
Delta=S.factor(Ew+Ec-Q(765,1456)*(w-Q(1,9))-Q(765,364)*(q-Q(1,4097)))
assert Delta>Q(1,500000)
assert Ew<Q(1,1000)
assert any(S.im(rho[i,j])!=0 for i in range(4) for j in range(4))
assert any(rho[i,j]!=0 for i in range(2) for j in range(2,4))
assert rho[0,2]+rho[1,3]==0
# The same unrotated V must realize all exact corner energy identities.
X0=V*S.diag(*roots)*V.H;Y0=X0*X0;rho0=X0**3/total
for t,J in [(2,Jw),(16,Jc)]:
    val=Q(9,4*(1+t**3))*(S.trace(rho0*(t**3*J*J.H+J.H*J))-(t*t*S.trace(Y0*J*X0*J.H)+t*S.trace(X0*J*Y0*J.H))/total)
    assert S.factor(val/z)==Q(9207,4228)
# Root box and all lower/upper bounds, for its unchanged roots (2,1,1/8,1/16).
assert Q(49,25)<2<Q(51,25) and Q(7,100)<Q(1,8)<Q(1,5)
assert Q(4,25)<Q(1,2)<Q(41,50)
assert rho.det()>0

# First obstruction: cold eigenbasis pinching need not be stationary.
# Reuse exact divided differences after changing the diagonal root assignment.
saved_roots,saved_n=roots,n
roots=[Q(2),Q(16),Q(1),Q(32)];n=[r**3 for r in roots]
H=Hdir(0)
e=S.Matrix([[0,1],[0,0]]);Z=S.diag(1,-1)
Jrot=S.kronecker_product(Z,O.T*e*O)
Xo,dXo,_=pows(H,1);Yo,dYo,_=pows(H,2)
derivative=S.factor(-Q(9,16388)*(256*S.trace(dYo*Jrot*Xo*Jrot.T+Yo*Jrot*dXo*Jrot.T)+16*S.trace(dXo*Jrot*Yo*Jrot.T+Xo*Jrot*dYo*Jrot.T))/total)
assert derivative==-Q(1438894706688,49999467202734765625)<-Q(1,2**26)
z_coefficient=Q(1,total)*(Q(1,4088)+Q(1,32767))
assert z_coefficient==Q(585,78399897016)<Q(1,2**26)
# Cauchy remainder <= 2^15 t^2 on |t|<=1/4, and explicit t=2^-48.
assert -Q(1,2**26)*Q(1,2**48)+2**15*Q(1,2**96)<-Q(1,2**75)
assert z_coefficient<Q(1,1000000)
# Root-box bounds for every real |t|<=1, using its two exact 2x2 blocks.
assert Q(32767,4097)>Q(49,25)**3 and Q(32769,4095)<Q(51,25)**3
assert Q(7,4097)>Q(7,100)**3 and Q(9,4095)<Q(1,5)**3
assert (1-Q(1,32767))/8>Q(4,25)**3
assert 1/(8-Q(1,4088))<Q(41,50)**3
assert (1-Q(1,32767))/total>Q(1,7000000)
obstruction_q=Q(1,4097)+(1-Q(2,4097))*Q(36,325)**2
assert Q(1,100)<obstruction_q<Q(1,50)
roots,n=saved_roots,saved_n

out={'status':'PASS','cold_A_lower':str(A),'cold_B_lower':str(B),'cold_floor':str(coldfloor),
 'broad_strip':{'A_lower':str(wide_A),'B_lower':str(wide_B),'A_derivative_lower':str(A_derivative_lower),'cold_floor':str(wide_coldfloor),'width':'1/1000000','margin':str(wide_margin)},
 'pinching_obstruction':{'derivative':str(derivative),'z_quadratic_upper':str(z_coefficient),'t':'1/281474976710656','deficit_drop_strict_upper':'-1/37778931862957161709568','q':str(obstruction_q)},
 'thermal_hessian_ratios':[str(v) for v in thermal_hessian_ratios],
 'generic_cauchy_bound_checks':{'power_bound': '3','log_bound':'64','delta_bound':'4096','third_derivative_bound':'2^96'},
 'uniform_loss_upper':str(loss),'strip_width':str(strip),'certified_margin':str(margin),
 'thermal_quadratic_coefficients':[str(v) for v in quadratic[::2]],
 'corner_Ew_over_z':str(ew_over_z),'corner_Delta_over_z':str(full_over_z),'corner_bad_limit':str(badlimit),
 'complex_fixture':{'s':str(s),'z':str(z),'q':str(q),'w':str(w),'Ew':str(Ew),'Ec':str(Ec),'Delta':str(Delta)},
 'inputs_sha256':{p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ['pinned-continuation.txt','pinned-occupation.txt','pinned-rank-two.txt','pinned-all-real.txt','../paired-rank-two-frontier/rank-four-marginal-localization.txt','../paired-rank-two-frontier/rank-four-cold-orbit.txt','../antipodal-occupation/controlled-phase-minimum.txt']}}
print(json.dumps(out,indent=2))
