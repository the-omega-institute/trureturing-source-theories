"""Exact structural checks and exploratory direct physical replays.
No floating-point computation in this file is an interval certificate.
"""
import sys
assert sys.version_info >= (3, 12)
import json
import sympy as S
import mpmath as mp

# The uniform source congruence, checked in scalar block coefficients.
t,k,q,s=S.symbols('t k q s',positive=True)
L=S.Matrix([[t*S.sqrt(q),k*t],[0,s]])
F=S.Matrix([[0,t],[t,0]])
cong=S.simplify(L.inv()*F*L.inv().T)
assert S.simplify(cong-S.Matrix([[-2*k/(q*s),1/(s*S.sqrt(q))],[1/(s*S.sqrt(q)),0]]))==S.zeros(2)
assert S.simplify(L*L.T-S.Matrix([[t*t*(q+k*k),k*t*s],[k*t*s,s*s]]))==S.zeros(2)

# Exact symbolic physical marginals/Schur complements with noncommuting blocks.
u,v,w,z,c,d,e=S.symbols('u v w z c d e',real=True)
A=S.diag(S.Rational(3,4),S.Rational(1,4))
D=S.Matrix([[0,d],[d,0]])
C=S.Matrix([[c,0],[0,-c]])
U=S.Matrix([[u,S.I*w],[-S.I*w,-u]])
V=S.Matrix([[v,z],[z,-v]])
Z=S.Matrix([[0,1+S.I],[2-S.I,0]])/12
At=A+t*e*V; Ct=A+e*C; B=A+e*D
R00=t*t*(k*k*At+q*Ct); R01=k*t*s*At+t*e*Z; R11=s*s*At
schur=S.simplify((R00-R01*R11.inv()*R01.conjugate().T)/t**2)
expected=q*Ct-k*e/s*(Z+Z.conjugate().T)-e**2/s**2*Z*At.inv()*Z.conjugate().T
assert S.simplify(schur-expected)==S.zeros(2)
assert S.simplify(S.trace(R00)-t*t*(k*k+q))==0
assert S.simplify(S.trace(R01)-k*t*s)==0
assert S.simplify(S.trace(R11)-s*s)==0

# Sharp scalar branch: two independent axes in the squared norm expansion.
p,ee,kk=S.symbols('p ee kk',positive=True)
a=S.Rational(1,2); qq=1-kk**2
norm_axis_p=4*(1+2*S.sqrt(1-p))**2*(1-qq*p)
assert S.simplify(S.diff(norm_axis_p,p).subs(p,0)+(24+36*qq))==0
T=S.sqrt(a)*((a+2*ee)/S.sqrt(a+ee)-(a-2*ee)/S.sqrt(a-ee))
J=-S.log(1-4*ee**2)/2+4*ee**2/(1-4*ee**2)
assert S.series(4*T*T/ee**2,ee,0,4).removeO()==36+84*ee**2
assert S.series(J/ee**2,ee,0,4).removeO()==6+20*ee**2
# Exact marginal/determinant identities, without relying on numerical zeros.
hh=kk*S.sqrt(p*(1-p))
blocks=[]; effects=[]
for sign in [1,-1]:
    bj=a-sign*ee
    X=S.Matrix([[p*(a-sign*qq*ee),a*hh],[a*hh,a*(1-p)]])
    M=S.Matrix([[bj,-sign*kk*S.sqrt(p)*ee],[-sign*kk*S.sqrt(p)*ee,a]])
    assert S.simplify(X.det()-qq*p*(1-p)*a*bj)==0
    assert S.simplify(M.det()-(a*bj-kk**2*p*ee**2))==0
    fj=a-kk**2*p*ee**2/bj
    cj=-sign*kk*S.sqrt(p)*ee
    er00=X[0,0]-p*bj-2*hh*cj-(1-p)*cj**2/bj
    er11=X[1,1]-(1-p)*fj
    er01=a*hh-S.sqrt(fj)*(S.sqrt(bj)*hh+cj*(1-p)/S.sqrt(bj))
    assert S.simplify(S.diff(er00,ee).subs(ee,0)-sign*kk**2*p*(1+2*S.sqrt(1-p)))==0
    assert S.simplify(S.diff(er11,ee).subs(ee,0))==0
    assert S.simplify(S.diff(er01,ee).subs(ee,0)-sign*kk*S.sqrt(p)*(1-p+S.sqrt(1-p)/2))==0
    blocks.append(X); effects.append(M)
assert S.simplify(sum(blocks,S.zeros(2))-S.Matrix([[p,hh],[hh,1-p]]))==S.zeros(2)
assert sum(effects,S.zeros(2))==S.eye(2)
print('EXACT SYMBOLIC: source congruence, physical Schur complement, marginals, scalar determinants and both norm axes PASS')

mp.mp.dps=200

def tr(X): return sum(X[i,i] for i in range(X.rows))
def fn(X,f):
    vals,U=mp.eighe(X)
    return U*mp.diag([f(x) for x in vals])*U.H

def block(B,C,D):
    n=B.rows
    return mp.matrix([[B[i,j] if i<n and j<n else C[i,j-n] if i<n else mp.conj(C[j,i-n]) if j<n else D[i-n,j-n] for j in range(2*n)] for i in range(2*n)])
def diaglift(P,n):
    return mp.matrix([[P[i//n,j//n] if i%n==j%n else 0 for j in range(2*n)] for i in range(2*n)])
def norm1(X): return sum(abs(x) for x in mp.eighe(X,eigvals_only=True))
def partial(X,n): return mp.matrix([[sum(X[i*n+l,j*n+l] for l in range(n)) for j in range(2)] for i in range(2)])
def maxabs(X): return max(abs(x) for x in X)
def logquad(A,H):
    av,U=mp.eighe(A); HH=U.H*H*U
    return mp.re(sum(abs(HH[i,j])**2*(1/av[i] if av[i]==av[j] else (mp.log(av[i])-mp.log(av[j]))/(av[i]-av[j])) for i in range(A.rows) for j in range(A.rows)))
def sqrtder(A,H):
    av,U=mp.eighe(A); HH=U.H*H*U
    return U*mp.matrix([[HH[i,j]/(mp.sqrt(av[i])+mp.sqrt(av[j])) for j in range(A.rows)] for i in range(A.rows)])*U.H

AA=mp.diag([mp.mpf(3)/4,mp.mpf(1)/4]); DD=mp.matrix([[0,mp.mpf(1)/4],[mp.mpf(1)/4,0]])
CC=DD; kval=1/mp.sqrt(2); WW=kval*DD
UU=mp.matrix([[mp.mpf(1)/8,mp.j/10],[-mp.j/10,-mp.mpf(1)/8]])
VV=mp.matrix([[-mp.mpf(1)/10,mp.mpf(1)/12+mp.j/16],[mp.mpf(1)/12-mp.j/16,mp.mpf(1)/10]])
ZZ=mp.matrix([[0,mp.mpf(1)/8+mp.j/20],[-mp.mpf(1)/16+mp.j/20,0]])

def asym(A,D,C,U,V,W,k):
    sd=sqrtder(A,D); ew=mp.re(tr(W.H*fn(A,lambda x:1/x)*W))
    G=k*k*logquad(A,D)/2+(1-k*k)*logquad(A,C-D)/2+ew+logquad(A,V-U)/2
    T=k*sd*fn(A,mp.sqrt)+fn(A,lambda x:1/mp.sqrt(x))*W*fn(A,mp.sqrt)
    RR=block(mp.zeros(A.rows),-T,V-U)
    NN=norm1(RR)
    beta=4*mp.re(tr(sd*sd))/logquad(A,D)
    return G,NN**2/G,beta

G,limit,beta=asym(AA,DD,CC,UU,VV,WW,kval)
print('ALIGNED LIMIT',mp.nstr(limit,30),'BOUND',mp.nstr(4+2*beta,30),'G',mp.nstr(G,30))
assert limit <= 4+2*beta < 6

def replay(t,e,A,D,C,U,V,W,Z,k):
    n=A.rows; ss=mp.sqrt(1-t*t); q=1-k*k
    At=A+t*e*V; Ct=A+e*C
    rho=block(t*t*(k*k*At+q*Ct),k*t*ss*At+t*e*Z,ss*ss*At)
    M=block(A+e*D,t*e*W,A+t*e*U)
    tau=(t*e)**12
    P=mp.matrix([[t*t,k*t*ss],[k*t*ss,ss*ss]])
    Q=mp.diag([1-tau,tau]); sq=diaglift(fn(Q,mp.sqrt),n)
    sigma=sq*M*sq
    likelihood=diaglift(fn(Q,lambda x:1/mp.sqrt(x))*P*fn(Q,lambda x:1/mp.sqrt(x)),n)
    roots=fn(sigma,mp.sqrt); Y=roots*likelihood*roots
    loss=mp.re(tr(rho*(fn(rho,mp.log)-fn(sigma,mp.log)))-tr(P*(fn(P,mp.log)-fn(Q,mp.log))))
    score=norm1(rho-Y)**2/loss
    assert loss>0
    assert min(mp.eighe(rho,eigvals_only=True))>0
    assert min(mp.eighe(sigma,eigvals_only=True))>0
    assert max(maxabs(partial(rho,n)-P),maxabs(partial(sigma,n)-Q))<mp.mpf('1e-120')
    assert abs(tr(Y)-1)<mp.mpf('1e-90')
    return {'t':mp.nstr(t,8),'e':mp.nstr(e,8),'score':mp.nstr(score,35),'loss_scaled':mp.nstr(loss/(t*t*e*e),25),'marginal_error':mp.nstr(max(maxabs(partial(rho,n)-P),maxabs(partial(sigma,n)-Q)),4),'trace_Y_error':mp.nstr(abs(tr(Y)-1),4),'min_rho_eigenvalue':mp.nstr(min(mp.eighe(rho,eigvals_only=True)),8),'min_sigma_eigenvalue':mp.nstr(min(mp.eighe(sigma,eigvals_only=True)),8)}

out={'warning':'EXPLORATORY high-precision arithmetic, not interval certificates','aligned_limit':mp.nstr(limit,40),'aligned_bound':mp.nstr(4+2*beta,40),'G':mp.nstr(G,40),'aligned':[],'nonaligned':[],'sharp_scalar':[]}
for power in [mp.mpf('.5'),mp.mpf(1),mp.mpf(2)]:
    for estr in ['.03','.003']:
        e0=mp.mpf(estr); t0=e0**power
        row=replay(t0,e0,AA,DD,CC,UU,VV,WW,mp.zeros(2),kval)
        out['aligned'].append(row)
        print('ALIGNED',power,row)
for estr in ['.03','.003','.0003']:
    e0=mp.mpf(estr); t0=e0
    row=replay(t0,e0,AA,DD,CC,UU,VV,WW,ZZ,kval)
    row['logarithmic_loss_ratio']=mp.nstr(mp.mpf(row['loss_scaled'])/mp.log(t0**-2),25)
    out['nonaligned'].append(row)
    print('NONALIGNED',row)
out['nonaligned_expected_log_coefficient']=mp.nstr(mp.re(tr(ZZ*fn(AA,lambda x:1/x)*ZZ.H)),40)
A0=mp.eye(2)/2; D0=mp.diag([-1,1]); O=mp.zeros(2)
for power in [mp.mpf('.5'),mp.mpf(1),mp.mpf(2)]:
    e0=mp.mpf('.01'); t0=e0**power
    row=replay(t0,e0,A0,D0,D0,O,O,kval*D0,O,kval)
    prediction=6-6*e0**2-4*(1-kval*kval)*t0**2
    row['signed_prediction']=mp.nstr(prediction,30)
    row['score_minus_prediction']=mp.nstr(mp.mpf(row['score'])-prediction,15)
    out['sharp_scalar'].append(row)
    assert mp.mpf(row['score'])<6
    print('SHARP SCALAR',power,row)
with open('checks.json','w') as f: json.dump(out,f,indent=2)
