#!/usr/bin/env python3
"""Independent trace-invariant replay. All writes stay beside this script."""
import os
for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import platform
import mpmath as mp
import sympy as sy

mp.mp.dps = 100
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
PIN = '013b719c03379627d4afb6152c666f40ed6ed67f'
checks = []
def ck(name, condition):
    checks.append({'name': name, 'passed': bool(condition)})
    if not condition:
        raise AssertionError(name)
def out(x):
    return mp.nstr(x, 60)
def tr(A):
    return sum(A[i,i] for i in range(A.rows))
def norm(A):
    return max(abs(z) for z in A)
def kron(A,B):
    return mp.matrix([[A[i//B.rows,j//B.cols]*B[i%B.rows,j%B.cols]
                       for j in range(A.cols*B.cols)]
                      for i in range(A.rows*B.rows)])
def hermfun(A,f):
    ev,U = mp.eigh((A+A.H)/2)
    return U*mp.diag([f(x) for x in ev])*U.H
def general_mean(A,B,t):
    P = hermfun(A,mp.sqrt)
    Q = hermfun(A,lambda x: 1/mp.sqrt(x))
    return P*hermfun(Q*B*Q,lambda x: x**t)*P

# In contrast to the author's replay, the working Fock calculation uses only
# determinant/trace invariants, not an eigendecomposition of each mean.
def block_mean(X,Y,t):
    dx,dy = mp.sqrt(mp.det(X)),mp.sqrt(mp.det(Y))
    X,Y = X/dx,Y/dy
    c = tr(X**-1*Y)/2
    ell = mp.acosh(c)
    if abs(ell) < mp.mpf('1e-80'):
        Z = (1-t)*X+t*Y
    else:
        Z = (mp.sinh((1-t)*ell)*X+mp.sinh(t*ell)*Y)/mp.sinh(ell)
    return dx**(1-t)*dy**t*Z
def fock_mean(A,B,t):
    S = mp.zeros(4)
    S[0,0] = A[0,0]**(1-t)*B[0,0]**t
    S[3,3] = A[3,3]**(1-t)*B[3,3]**t
    S[1:3,1:3] = block_mean(A[1:3,1:3],B[1:3,1:3],t)
    return S
def block_log(X):
    q = mp.sqrt(mp.det(X))
    Y = X/q
    ell = mp.acosh(tr(Y)/2)
    if abs(ell) < mp.mpf('1e-80'):
        return mp.log(q)*mp.eye(2)
    return mp.log(q)*mp.eye(2)+(ell/mp.sinh(ell))*(Y-mp.cosh(ell)*mp.eye(2))
def fock_log(A):
    L = mp.zeros(4)
    L[0,0],L[3,3] = mp.log(A[0,0]),mp.log(A[3,3])
    L[1:3,1:3] = block_log(A[1:3,1:3])
    return L
def tree(A,B,E,w,n,mean=fock_mean):
    S = mean(A,E,w)
    for _ in range(n):
        S = mean(mean(S,A,mp.mpf(1)/2),B,w/(2-w))
    return S

# A determinant-one real matrix is a I + z sigma_z + x sigma_x.
# Store (gap at h=0, coefficient of h^2 in a, coefficient of h^2
# in z, coefficient of h in x). This is an independent second-order
# matrix jet, rather than the P,Q logarithmic-defect recurrence.
def leaf(x,s):
    return x,mp.mpf(0),-2*s*s*mp.sinh(x),-2*s*mp.sinh(x)
def matrix_join(X,Y,t):
    x,a2,z2,b1 = X
    y,c2,d2,e1 = Y
    ax,zx,ay,zy = mp.cosh(x),mp.sinh(x),mp.cosh(y),mp.sinh(y)
    c_2 = a2*ay+ax*c2-z2*zy-zx*d2-b1*e1
    ell = abs(y-x)
    if ell == 0:
        aa,bb = 1-t,t
        aa2 = (1-t)*((1-t)**2-1)*c_2/3
        bb2 = t*(t*t-1)*c_2/3
    else:
        aa,bb = mp.sinh((1-t)*ell)/mp.sinh(ell),mp.sinh(t*ell)/mp.sinh(ell)
        ell2 = c_2/mp.sinh(ell)
        aa2 = ((1-t)*mp.cosh((1-t)*ell)-aa*mp.cosh(ell))/mp.sinh(ell)*ell2
        bb2 = (t*mp.cosh(t*ell)-bb*mp.cosh(ell))/mp.sinh(ell)*ell2
    return ((1-t)*x+t*y, aa*a2+bb*c2+aa2*ax+bb2*ay,
            aa*z2+bb*d2+aa2*zx+bb2*zy, aa*b1+bb*e1)
def tree_coefficient(u,v,C,D,w,n):
    A,B,E = leaf(u,C+D),leaf(v,C-1),leaf(v,C+D-1)
    S = matrix_join(A,E,w)
    for _ in range(n):
        S = matrix_join(matrix_join(S,A,mp.mpf(1)/2),B,w/(2-w))
    H,a2,z2,b1 = S
    r = (1-w)/(2-w)
    alpha = [1-w,w*(1-r**n),w*r**n]
    ck('determinant jet constraint',abs(mp.cosh(H)*a2-mp.sinh(H)*z2-b1*b1/2)<mp.mpf('1e-76'))
    logdiag2 = H*z2/mp.sinh(H)+a2/mp.sinh(H)*(1-H/mp.tanh(H))
    K = logdiag2+2*sum(q*x*s*s for q,x,s in zip(alpha,[u,v,v],[C+D,C-1,C+D-1]))
    return K,-b1/(2*mp.sinh(H))
def attenuation(u,v,w):
    d,H = v-u,(1-w)*u+w*v
    z = mp.sinh(w*d)/mp.sinh(d)*mp.sinh(v)/mp.sinh(H)
    r = (1-w)/(2-w)
    chi = mp.sinh(w*d/2)/mp.sinh(w*d)*mp.sinh((1-w)*d)/mp.sinh((1-w/2)*d)
    A = H*z/(w*v)
    threshold = mp.log(A)/mp.log(r/chi)
    return H,z,r,chi,A,threshold
def pair_PQ(u,v,w):
    # Extract Q from a single matrix jet at axes (0,-1); P uses the
    # independent strictly-convex Jensen representation.
    d,H = v-u,(1-w)*u+w*v
    f = lambda x: x/mp.tanh(x)
    P = 4*mp.sinh(u)*mp.sinh(v)/mp.sinh(d)*((1-w)*f(u)+w*f(v)-f(H))
    X = matrix_join(leaf(u,0),leaf(v,-1),w)
    _,a2,z2,_ = X
    Q = H*z2/mp.sinh(H)+a2/mp.sinh(H)*(1-H/mp.tanh(H))+2*w*v
    return P,Q

proof = (HERE/'proof.txt').read_bytes()
ck('immutable original author proof',hashlib.sha256(proof).hexdigest()=='7748c24c2396e4376cd046fb8bc8f721433d552cae56d043237f2b761fbc34be')
sources = {}
for name,size,digest in [
 ('JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md',413905,'944cd02c9147a44e832ebb00db9048704279df68827d665a9be04edb8d98d077'),
 ('JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_I.md',307185,'e91c5a97a27c54b8fe530a37f303e1d24a0ddcf79a17dd025ef4b12647704d6b')]:
    raw = (REPO/'docs/develop/theory'/name).read_bytes()
    ck('source bytes '+name,len(raw)==size and hashlib.sha256(raw).hexdigest()==digest)
    sources[name] = dict(bytes=size,sha256=digest)
proof = (HERE/'proof.txt').read_bytes()
sources['original_author_proof'] = dict(bytes=len(proof),sha256=hashlib.sha256(proof).hexdigest())

# Exact rational fixed-point weights for many finite depths.
for wq in [F(1,100),F(1,7),F(1,2),F(9,10),F(99,100)]:
    beta,rq = wq/(2-wq),(1-wq)/(2-wq)
    weights = [1-wq,F(0),wq]
    for n in range(21):
        ck('exact whole-row leaf weights '+str((wq,n)),weights==[1-wq,wq*(1-rq**n),wq*rq**n])
        weights = [rq*weights[0]+rq,rq*weights[1]+beta,rq*weights[2]]
R = sy.symbols('R',positive=True)
zR = 1-R**2/(R**2+1)**2
chiR = R/(R**2+R+1)
ck('symbolic quartic fixture',sy.factor(sy.Rational(1,2)-2*zR*chiR-(R-1)**4/(2*(R**2+1)**2))==0)
ck('exact e1/log2',sy.factor((sy.Rational(1,2)-2*zR*chiR).subs(R,2))==sy.Rational(1,50))
wS = sy.symbols('w')
chi_log_coefficient = (wS**2/4-wS**2+(1-wS)**2-(1-wS/2)**2)/6
ck('symbolic log(chi/r) quadratic coefficient',sy.simplify(chi_log_coefficient+wS/6)==0)

# Logarithms make the sign classification numerically stable even for
# very small separations or tiny surviving third-label weights.
sign_cases = []
for uu in ['0.0001','0.1','1','10']:
  for dd in ['0.000001','0.01','1','4']:
    for ww in ['0.01','0.3','0.5','0.99']:
      u,d,w = mp.mpf(uu),mp.mpf(dd),mp.mpf(ww)
      v = u+d
      H,z,r,chi,A,t0 = attenuation(u,v,w)
      n = int(mp.floor(t0))+1
      logsign_before = mp.log(A)+(n-1)*mp.log(chi/r)
      logsign_after = mp.log(A)+n*mp.log(chi/r)
      ck('universal attenuation and exact sign threshold '+str((uu,dd,ww)),
         0<chi<r<1 and A>1 and n>=1 and logsign_before>=0 and logsign_after<0)
      sign_cases.append(dict(u=uu,d=dd,w=ww,min_positive_depth=n,threshold=out(t0)))

p,a,C,D = mp.mpf('.4'),mp.mpf('.2'),mp.mpf(100),mp.mpf(3)
delta,V = 1-2*p,p*(1-p)
theta = mp.log(p/(1-p))
xi = -2*theta
u,v = (xi-a)/2,xi/2
I1 = lambda t: mp.log(1-p+p*mp.exp(t))-p*t
I2 = lambda t: mp.log(1+2*V*(mp.cosh(t)-1))
I = I1(a)
b = mp.findroot(lambda t:I2(t)-I,(a/2,a))
f = lambda x: x/mp.tanh(x)
w = mp.findroot(lambda q:mp.diff(f,u+q*(v-u))-(f(v)-f(u))/(v-u),(.4,.6))
H,z,r,chi,A,t0 = attenuation(u,v,w)
n = 8
min_n = int(mp.floor(t0))+1
e_n = w*v*r**n-H*z*chi**n
ck('fixture sign crossing',min_n==7 and e_n>0 and w*v*r**6-H*z*chi**6<0)
K,axis = tree_coefficient(u,v,C,D,w,n)
K0,_ = tree_coefficient(u,v,0,D,w,n)
P,_ = pair_PQ(u,v,w)
slope = (D+1)*P+4*D*e_n
ck('independent trace jet reproduces affine slope',abs(K-K0-C*slope)<mp.mpf('1e-80'))
ck('independent axis response',abs(axis-((1-z)*(C+D)+z*(C-1)+D*z*chi**n))<mp.mpf('1e-85'))
for cc in [-10,2,1000]:
    kc,_ = tree_coefficient(u,v,cc,D,w,n)
    ck('affine C from independent jet '+str(cc),abs(kc-K0-cc*slope)<mp.mpf('1e-76'))
pair_objective = lambda q:(C+D)*(D+1)*pair_PQ(u,v,q)[0]+(D+1)**2*pair_PQ(u,v,q)[1]
w_opt = mp.findroot(lambda q:mp.diff(pair_objective,q),(.4,.6))
Kpair = pair_objective(w_opt)
ck('gain over optimized pair',K>Kpair)
ck('pair local strict maximum',mp.diff(pair_objective,w_opt,2)<0)
# Supplement, not replace, the source's uniform global optimization proof.
for k in range(1,100):
    ck('pair envelope weight grid '+str(k),pair_objective(mp.mpf(k)/100)<=Kpair)

rho = mp.diag([V,(1-p)**2,p*p,V])
logrho = fock_log(rho)
def rel(S):
    return tr(rho*(logrho-fock_log(S)))
def state(j,c,h):
    s = c if j==1 else c-1
    if j==1:
        t = mp.findroot(lambda t:I1(t)+delta*(xi-t)*mp.sin(s*h)**2-I,a)
        qh,ql = 1-p,1/(1+mp.exp(-theta-t))
    else:
        t = mp.findroot(lambda t:I2(t)+delta*xi*mp.sin(s*h)**2-I,b)
        qh,ql = 1/(1+mp.exp(theta-t)),1/(1+mp.exp(-theta-t))
    c0,s0 = mp.cos(s*h),mp.sin(s*h)
    L = mp.matrix([[qh*c0*c0+ql*s0*s0,(ql-qh)*c0*s0],
                   [(ql-qh)*c0*s0,qh*s0*s0+ql*c0*c0]])
    det = qh*ql
    T = mp.zeros(4)
    T[0,0],T[3,3] = (1-qh)*(1-ql),det
    T[1:3,1:3] = L-det*mp.eye(2)
    ck('exact-root full-density entropy',abs(rel(T)-I)<mp.mpf('1e-90'))
    ck('full four-dimensional normalization',abs(tr(T)-1)<mp.mpf('1e-95'))
    return T
alpha = [1-w,w*(1-r**n),w*r**n]
density_rows = []
errors = []
for hh in ['1e-7','5e-8','-5e-8']:
    h = mp.mpf(hh)
    A0,B0,E0 = state(1,C+D,h),state(2,C,h),state(2,C+D,h)
    S = tree(A0,B0,E0,w,n)
    measured = (I-rel(S))/(delta*h*h)
    error = abs(measured-K)
    ck('untruncated full-density trace-invariant replay '+hh,error<mp.mpf('2e-9'))
    defect = fock_log(S)-sum((q*fock_log(T) for q,T in zip(alpha,[A0,B0,E0])),mp.zeros(4))
    ck('vacuum double and middle-trace cancellation',
       max(abs(defect[0,0]),abs(defect[3,3]),abs(defect[1,1]+defect[2,2]))<mp.mpf('1e-90'))
    ck('full Fock delta factor',abs(I-rel(S)-delta*defect[1,1])<mp.mpf('1e-90'))
    ck('branch and null noncommutativity',norm(A0*B0-B0*A0)>0 and norm(rho*A0-A0*rho)>0)
    fixed = tree(A0,B0,B0,w,3)
    ck('exact geodesic fixed point',norm(fixed-fock_mean(A0,B0,w))<mp.mpf('1e-88'))
    density_rows.append(dict(h=hh,K_measured=out(measured),K_error=out(error)))
    errors.append(error)
ck('fourth-order remainder scaling',abs(errors[0]/errors[1]-4)<mp.mpf('1e-7'))
ck('evenness for both signs',abs(errors[1]-errors[2])<mp.mpf('1e-82'))

# Direct 16-dimensional tensor mean, independently diagonalized, plus a
# complex coherent effect. This checks the operator inequality itself.
h = mp.mpf('.0001')
A0,B0,E0 = state(1,C+D,h),state(2,C,h),state(2,C+D,h)
S = tree(A0,B0,E0,w,n)
AA,BB,EE,SS = [kron(T,T) for T in [A0,B0,E0,S]]
direct = tree(AA,BB,EE,w,n,mean=general_mean)
tensor_error = norm(direct-SS)
slack = sum((q*T for q,T in zip(alpha,[AA,BB,EE])),mp.zeros(16))-SS
mineig = min(mp.eigh((slack+slack.H)/2,eigvals_only=True))
ck('nested full tensor multiplicativity',tensor_error<mp.mpf('1e-90'))
ck('whole-row tensor operator bound',mineig>=-mp.mpf('1e-90'))
psi = mp.matrix([mp.mpc((k%5)-2,(k%7)-3) for k in range(16)])
psi /= mp.sqrt((psi.H*psi)[0])
T = psi*psi.H
costs = [mp.re(tr(T*X)) for X in [AA,BB,EE]]
synthetic_cost = mp.re(tr(T*SS))
ck('complex coherent-effect budget',synthetic_cost<=sum(q*c for q,c in zip(alpha,costs)))
ck('effect noncommutation',norm(T*AA-AA*T)>mp.mpf('1e-10'))

# Independent exact scale check: no requirement m h^4=o(sqrt m).
m = sy.symbols('m',positive=True)
hm,Bm = m**(-sy.Rational(1,10)),m**(-1)
Mm = m*hm**2
scale_exponents = dict(M='m^(4/5)',sqrt_m_h2='m^(3/10)',
                      m_h4='m^(3/5) > sqrt(m)',m_B='1',sqrt_m_B='m^(-1/2)')
ck('allowed example has large fourth-order term',sy.limit(m*hm**4/sy.sqrt(m),m,sy.oo)==sy.oo)
ck('fourth-order term negligible at M scale',sy.limit(m*hm**4/Mm,m,sy.oo)==0)
ck('cut cost shift negligible at M scale',sy.limit(m*Bm/Mm,m,sy.oo)==0)
ck('cut null error vanishes',sy.limit(sy.sqrt(m)*Bm,m,sy.oo)==0)

result = dict(status='PASS',theory_pin=PIN,sources=sources,
 methodology='Independent determinant/trace matrix jets and 2x2 functional calculus; direct Hermitian 16x16 tensor calculation; exact Fraction/SymPy identities.',
 precision_digits=mp.mp.dps,python=platform.python_version(),mpmath=mp.__version__,sympy=sy.__version__,
 check_count=len(checks),sign_case_count=len(sign_cases),
 fixture=dict(p=out(p),a=out(a),b=out(b),u=out(u),v=out(v),w_star=out(w),
              optimized_pair_weight=out(w_opt),minimum_positive_depth=min_n,n=n,
              r=out(r),chi=out(chi),e_n=out(e_n),K_pair=out(Kpair),K_three=out(K),
              gain=out(K-Kpair),C_slope_gain=out(4*D*e_n),constant=out(K0),
              density_rows=density_rows,tensor_error=out(tensor_error),
              min_tensor_slack=out(mineig),coherent_synthetic_cost=out(synthetic_cost),
              coherent_original_costs=list(map(out,costs))),
 allowed_scale_example=scale_exponents,
 limits=['Numerical fixtures are not interval certificates or physical inverse-radius certificates.',
         'No new half-line realization or finite actual-cut computation is claimed; these use the pinned analytic hypotheses.',
         'The unrestricted optimum, matching attainment, least-favorable mixture and optimal depth are not determined.'])
(HERE/'independent-check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','check_count','fixture']},indent=2))
