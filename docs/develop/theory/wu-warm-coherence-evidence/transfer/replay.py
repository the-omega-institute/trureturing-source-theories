#!/usr/bin/env python3
"""Independent exact replay: physical CAR matrices, SLD, BKM, and LP obstruction.

No author checker is imported. Rational logarithm enclosures use 48 terms.
The analytic conclusions are proved in manuscript.txt, not inferred from sampling.
"""
import json
from fractions import Fraction as F
import sympy as s

Q, ii = s.Rational, s.I
I2, I4 = s.eye(2), s.eye(4)
e, Z = s.Matrix([[0, 1], [0, 0]]), s.diag(1, -1)
b, c, f, d = Q(200, 10001), Q(9999, 10001), Q(128, 4097), Q(4095, 4097)
U, V = s.Matrix([[c, ii*b], [ii*b, c]]), s.Matrix([[d, ii*f], [ii*f, d]])
Q0 = Z + (Q(3, 5)+ii*Q(4, 5))*e
B, C = s.kronecker_product(U, I2), s.diag(I2, V)
K = B*C
roots = [Q(1, 16), Q(1), Q(1, 8), Q(2)]
T, N = sum(x**3 for x in roots), s.Integer(36873)
P = K*s.diag(*(x**3/T for x in roots))*K.adjoint()
Hb = s.BlockMatrix([[s.zeros(2), Q0], [Q0.adjoint(), s.zeros(2)]]).as_explicit()
D = -B*Hb*B.adjoint()/T  # physical derivative of rho_u=P+uD
Jw, Jc = s.kronecker_product(e, I2), s.kronecker_product(Z, e)

def simp(M):
    return M.applyfunc(s.simplify)

def zero(M):
    assert all(s.simplify(x) == 0 for x in M)

def tr_c(M):
    return s.Matrix(2, 2, lambda i,j: sum(M[2*i+k,2*j+k] for k in range(2)))

def tr_w(M):
    return s.Matrix(2, 2, lambda i,j: sum(M[2*k+i,2*k+j] for k in range(2)))

for J in (Jw, Jc):
    zero(J*J); zero(J*J.adjoint()+J.adjoint()*J-I4)
zero(Jw*Jc+Jc*Jw); zero(Jw*Jc.adjoint()+Jc.adjoint()*Jw)
zero(U*U.adjoint()-I2); zero(V*V.adjoint()-I2)
zero(tr_c(D)); zero(tr_w(D))
zero(tr_c(P)-U*s.diag(Q(1,9),Q(8,9))*U.adjoint())
Pprime = simp(B.adjoint()*P*B)
zero(Pprime[:2,2:]); zero(Pprime[2:,:2])
assert s.trace(P) == 1
assert min(x**3/T for x in roots) == 1/N

# SLD computed by the Sylvester equation in the full physical basis.
an, bn = [1,4096], [8,32768]
QV = simp(Q0*V)
Y = simp(s.Matrix(2,2,lambda i,j: QV[i,j]/(an[i]+bn[j]))*V.adjoint())
M = -2*N*Y/T
Lprime = s.BlockMatrix([[s.zeros(2),M],[M.adjoint(),s.zeros(2)]]).as_explicit()
L = B*Lprime*B.adjoint()
zero((P*L+L*P)/2-D)
zero(L-L.adjoint())
assert s.simplify(s.trace(P*L)) == 0
IQ = s.simplify(s.trace(P*L*L))
S = s.Matrix(2,2,lambda i,j:s.simplify(s.expand_complex(QV[i,j]*s.conjugate(QV[i,j]))))
zero(S-s.Matrix([[1-Q(8,5)*d*f,1+Q(8,5)*d*f],[f*f,d*d]]))
assert S[0,0] > Q(19,20)
assert IQ == s.simplify(4/T**2*sum(S[i,j]*N/(an[i]+bn[j]) for i in range(2) for j in range(2)))
assert IQ > 100
comm = simp(Y*Y.adjoint()-Y.adjoint()*Y)
assert comm[0,0] == Q(1261579415170288313550439,111840059925944834531168461824) > 0
detY = s.simplify(s.det(Y))
assert detY == -Q(3393390150833,1155772693046366208)-ii*Q(18839275,334424969052768)
assert detY != 0
YY, YtY = simp(Y*Y.adjoint()), simp(Y.adjoint()*Y)
tau = s.simplify(s.trace(YY))
detYY = s.simplify(s.det(YY))
disc = s.simplify(tau*tau-4*detYY)
h2 = s.simplify((s.trace(YY*YtY)-2*detYY)/disc)
assert tau > 0 and detYY > 0 and disc > 0 and 0 <= h2 < 1
sp, sm = s.sqrt((tau+s.sqrt(disc))/2), s.sqrt((tau-s.sqrt(disc))/2)
g = 2*N/T*s.Min(2*sm, sp-sm)
mu = (1+s.sqrt(h2))/2
delta0 = (1/N)*g*g*(1-mu)/2

# Derive both product experiments from full physical projectors.
sx = s.Matrix([[0,1],[1,0]])
scores, probs = [], []
for sign in [-1,1]:
    for cold in [0,1]:
        E = s.kronecker_product(U*(I2+sign*sx)*U.adjoint()/2,
                                s.diag(int(cold==0),int(cold==1)))
        probs.append(s.simplify(s.trace(P*E)))
        scores.append(s.simplify(s.trace(D*E)))
q = s.simplify(tr_w(P)[0,0])
assert q == Q(76423169,68769820673)
assert Q(1,1000) < q < Q(1,2)
assert probs == [q/2,(1-q)/2,q/2,(1-q)/2]
assert scores == [1/T,-1/T,-1/T,1/T]
Iresolved = s.simplify(sum(v*v/p for v,p in zip(scores,probs)))
assert Iresolved == s.simplify(4/T**2*(1/q+1/(1-q))) < 100
parity = s.kronecker_product(U*sx*U.adjoint(),Z)
assert s.simplify(s.trace(P*parity)) == 0
assert s.simplify(s.trace(D*parity)) == -4/T
Iparity = 16/T**2
assert Iparity < Q(1,4)
assert Iparity < Iresolved < IQ

# BKM curvature, keeping exact log(2) coefficients.
Llog = s.Matrix([[Q(3,7),Q(15,32767)],[Q(9,4088),Q(3,28672)]])
for i in range(2):
    for j in range(2):
        # an,bn are powers of two: their log divided difference.
        pa, pb = int(an[i]).bit_length()-1, int(bn[j]).bit_length()-1
        assert Llog[i,j] == Q(pa-pb,an[i]-bn[j])
chi_log2 = s.simplify(N/T**2*sum(S[i,j]*Llog[i,j] for i in range(2) for j in range(2)))
assert chi_log2 == Q(30518165965909897216,164496792121429943)

# Full mixed-power gradient at P0, derived by self-adjoint Frechet maps.
F1, F2 = s.diag(*roots), s.diag(*(x*x for x in roots))
def dd(A, power):
    return simp(s.Matrix(4,4,lambda i,j: A[i,j]*(1 if power==1 else roots[i]+roots[j])/
                         (roots[i]**2+roots[i]*roots[j]+roots[j]**2)))

def mixed_gradients(J):
    j = simp(K.adjoint()*J*K)
    grad21 = dd(j*F1*j.adjoint(),2)+dd(j.adjoint()*F2*j,1)
    grad12 = dd(j*F2*j.adjoint(),1)+dd(j.adjoint()*F1*j,2)
    return simp(C*grad21*C.adjoint())[:2,2:], simp(C*grad12*C.adjoint())[:2,2:]

gw21, gw12 = mixed_gradients(Jw)
gc21, gc12 = mixed_gradients(Jc)
Gw, G2, G1 = simp(-gw21-gw12/2), simp(-Q(9,4)*gc21), simp(-Q(9,4)*gc12)
pref = Q(3,5)*81920*b*c*d*f/4330529
ks = [pref*(8-19*b*b),pref*(1-2*b*b)*42*(8-15*f*f),pref*(1-2*b*b)*90*(64-85*f*f)]
for G,k in zip([Gw,G2,G1],ks):
    assert s.simplify(2*s.re(s.trace(G.adjoint()*Q0))/T-k) == 0
assert ks[0] > Q(1,2**15) and ks[1] > 0 and ks[2] > 0
G16 = simp(Gw+(256*G2+16*G1)/4097)

# Six real directions span all complex traceless off-blocks. Independently
# differentiate the four original mixed traces, without the gradient formula.
for Xtest in [Z,ii*Z,e,ii*e,e.adjoint(),ii*e.adjoint()]:
    Htest=s.BlockMatrix([[s.zeros(2),Xtest],[Xtest.adjoint(),s.zeros(2)]]).as_explicit()
    Hroot=simp(C.adjoint()*Htest*C)
    L1,L2=dd(Hroot,1),dd(Hroot,2)
    direct=0
    for J,t in [(Jw,2),(Jc,16)]:
        j=simp(K.adjoint()*J*K)
        m21=s.trace(L2*j*F1*j.adjoint()+F2*j*L1*j.adjoint())
        m12=s.trace(L1*j*F2*j.adjoint()+F1*j*L2*j.adjoint())
        direct-=Q(9,4)/(1+t**3)*(t*t*m21+t*m12)
    assert s.simplify(direct-2*s.re(s.trace(G16.adjoint()*Xtest))) == 0

# K^{-1}(G-lambda I), computed exactly over rational multiples of 1/log 2.
# 'bar' means log(2)*K^{-1}; hence H=Hbar/log 2 and b^2=bbar^2/log 2.
def invKbar(X):
    XV = simp(X*V)
    return simp(s.Matrix(2,2,lambda i,j: XV[i,j]/(N*Llog[i,j]))*V.adjoint())

lam = s.simplify(s.trace(invKbar(G16))/s.trace(invKbar(I2)))
Hbar = invKbar(G16-lam*I2)
assert s.simplify(s.trace(Hbar)) == 0
def Kbar(X):
    XV = simp(X*V)
    return simp(s.Matrix(2,2,lambda i,j: XV[i,j]*N*Llog[i,j])*V.adjoint())
zero(Kbar(Hbar)-(G16-lam*I2))
bbar2 = s.simplify(s.trace(Hbar.adjoint()*Kbar(Hbar)))
assert bbar2 > 0

# Independent rational log enclosure: no original COST/EQ/logbounds imported.
def log_interval(x):
    x=F(x)
    if x<1:
        lo,hi=log_interval(1/x); return -hi,-lo
    k=0
    while x>=2:
        x/=2; k+=1
    z=(x-1)/(x+1)
    low=sum((2*z**(2*j+1)/F(2*j+1) for j in range(48)),F(0))
    high=low+2*z**97/(97*(1-z*z))
    if k:
        z2=F(1,3)
        l2=sum((2*z2**(2*j+1)/F(2*j+1) for j in range(48)),F(0))
        h2_=l2+2*z2**97/(97*(1-z2*z2))
        low+=k*l2; high+=k*h2_
    return low,high

W=[[F(0),0,0,0],[F(1),0,0,0],[F(0),0,F(1,12),0],[F(0),0,F(5,6),F(1,12)]]
Ctab=[[F(1,4),0,0,0],[F(0),F(1,12),0,0],[F(1,2),F(1,3),0,0],[F(0),F(1,2),F(1,6),F(1,6)]]
p=[F(0),F(1,12),F(1,12),F(5,6)]
for table in (W,Ctab):
    assert all(x>=0 for row in table for x in row)
    assert all(sum(table[i])+sum(table[j][i] for j in range(4))==1 for i in range(4))
assert all(W[i][i]+Ctab[i][i]<=F(1,4) for i in range(4))
assert all(W[i][j]+W[j][i]+Ctab[i][j]+Ctab[j][i]<=1 for i in range(4) for j in range(i))
a,bt = list(map(sum,W)),list(map(sum,Ctab))
occupations=[[pp,aa-pp,bb-pp,1-aa-bb+pp] for aa,bb,pp in zip(a,bt,p)]
assert all(min(row)>=0 and sum(row)==1 for row in occupations)
assert all(sum(row[j] for row in occupations)==1 for j in range(4))
x=[F(2),F(1),F(2,25),F(2,25)*F(49,100)]
m=[z**3 for z in x]; total=sum(m)
linear=sum((gamma*(t*x[i]-x[j])**2*(t*x[i]+x[j])-field*m[i])*table[i][j]
           for t,gamma,field,table in [(2,F(1,4),F(765,1456),W),
                                      (16,F(9,16388),F(765,364),Ctab)]
           for i in range(4) for j in range(4))
ref=F(9,8)*F(4097,4096)
Hlo=total*log_interval(total)[0]-sum(mm*log_interval(mm)[1] for mm in m)-total*log_interval(ref)[1]
Hhi=total*log_interval(total)[1]-sum(mm*log_interval(mm)[0] for mm in m)-total*log_interval(ref)[0]
assert Hlo > 0
alpha_lo=F(255,1456)/log_interval(2)[1]
alpha_hi=F(255,1456)/log_interval(2)[0]
vlo,vhi=(linear+alpha_lo*Hlo)/total,(linear+alpha_hi*Hhi)/total
assert vhi < -F(17,100000)
assert -F(170515571587,10**15) < vlo <= vhi < -F(170515571586,10**15)
dt=bt[0]-bt[1]
assert dt == F(1,6)
assert W[0][1]+W[1][0]+dt*dt == F(37,36)
assert W[0][1]+W[1][0]+2*dt*dt-1-dt*dt == F(1,36)
Pw,Pc=Jw*Jw.adjoint(),Jc*Jc.adjoint()
zero(Jw*Pc-Pc*Jw); zero(Jc*Pw-Pw*Jc)
for J in (Jw,Jc):
    flip=J+ii*J.adjoint()
    zero(flip*flip.adjoint()-I4)

def grid_bound(q,upper=False):
    n=10**40
    return str(F(-((-q.numerator*n)//q.denominator) if upper else (q.numerator*n)//q.denominator,n))

def matrix_strings(M):
    return [[str(s.simplify(M[i,j])) for j in range(M.cols)] for i in range(M.rows)]

result=dict(status='PASS: all exact physical-matrix/rational assertions',
    T=str(T),Q=matrix_strings(Q0),Y=matrix_strings(Y),SLD_common_factor=str(-2*N/T),
    S=matrix_strings(S),nonnormal_commutator00=str(comm[0,0]),detY=str(detY),
    IQ=str(IQ),IQ_decimal=str(s.N(IQ,18)),
    q=str(q),Iresolved=str(Iresolved),Iresolved_decimal=str(s.N(Iresolved,18)),
    Iparity=str(Iparity),Iparity_decimal=str(s.N(Iparity,18)),
    chi_over_log2=str(chi_log2),chi_decimal=str(s.N(chi_log2*s.log(2),18)),
    singular_trace=str(tau),singular_det=str(detYY),singular_discriminant=str(disc),
    paired_singular_overlap_squared=str(h2),
    rigorous_delta0_formula='pmin*g^2*(1-mu)/2; pmin=1/36873, mu=(1+sqrt(h2))/2',
    delta0_decimal_diagnostic=str(s.N(delta0,18)),
    G_warm=matrix_strings(Gw),G_cold_R2=matrix_strings(G2),G_cold_R=matrix_strings(G1),
    projection_lambda_at16=str(lam),H_times_log2_at16=matrix_strings(Hbar),
    b_squared_times_log2_at16=str(bbar2),b_at16_decimal=str(s.N(s.sqrt(bbar2/s.log(2)),18)),
    positive_derivative_coefficients=[str(z) for z in ks],
    common_occupation_rows=[[str(z) for z in row] for row in occupations],
    relaxation_linear_numerator=str(linear),relaxation_total=str(total),
    relaxation_deficit_interval=[grid_bound(vlo),grid_bound(vhi,True)],
    relaxation_deficit_decimal_diagnostic=str(float((vlo+vhi)/2)),
    spectator_cut_violation='1/36',
    limitations='No build, no Lean/kernel verification, no official acceptance, no network mutations; continuum proofs in manuscript.txt.')
print(json.dumps({k:result[k] for k in ['status','IQ_decimal','Iresolved_decimal','Iparity_decimal',
      'chi_decimal','b_at16_decimal','delta0_decimal_diagnostic',
      'relaxation_deficit_interval','spectator_cut_violation']},indent=2))
