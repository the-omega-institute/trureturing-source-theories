#!/usr/bin/env python3
"""Single-process replay for the three-label Jacobi comparison construction.

Shared Theory is read only. All outputs go beside this file. Uses mpmath;
the rational checks are exact and the matrix checks use 100-digit arithmetic.
The finite density fixture does not certify a physical inverse-chart radius.
"""
import os
for _key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_key] = "1"
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import platform
import mpmath as mp

mp.mp.dps = 100
OUT = Path(__file__).resolve().parent
REPO = OUT.parents[1]
PIN = '013b719c03379627d4afb6152c666f40ed6ed67f'
CHECKS = []


def check(name, condition, detail=None):
    CHECKS.append(dict(name=name, passed=bool(condition), detail=detail))
    if not condition:
        raise AssertionError(name + ': ' + str(detail))


def fmt(x):
    return mp.nstr(x, 45)


def norm(A):
    return max(abs(A[i, j]) for i in range(A.rows) for j in range(A.cols))


def trace(A):
    return sum(A[i, i] for i in range(A.rows))


def fun(A, f):
    ev, U = mp.eigsy(A)
    return U * mp.diag([f(x) for x in ev]) * U.T


def mean(A, B, w):
    Q, Qinv = fun(A, mp.sqrt), fun(A, lambda x: 1/mp.sqrt(x))
    return Q * fun(Qinv * B * Qinv, lambda x: x**w) * Q


def rot(x):
    return mp.matrix([[mp.cos(x), -mp.sin(x)], [mp.sin(x), mp.cos(x)]])


def dens(L):
    V, D = mp.det(mp.eye(2)-L), mp.det(L)
    A = mp.zeros(4)
    A[0, 0], A[3, 3] = V, D
    for i in range(2):
        for j in range(2):
            A[i+1, j+1] = L[i, j] - (D if i == j else 0)
    return A


def relative(rho, S):
    return trace(rho*(fun(rho, mp.log)-fun(S, mp.log)))


def tensor(A, B):
    return mp.matrix([[A[i//B.rows, j//B.cols]*B[i % B.rows, j % B.cols]
                       for j in range(A.cols*B.cols)]
                      for i in range(A.rows*B.rows)])


def coeff(x, y, w):
    """Signed-gap version of pinned (104.4); x,y are positive half-gaps."""
    d, H = y-x, (1-w)*x+w*y
    if abs(d) < mp.mpf('1e-90'):
        return mp.mpf(0), 2*w*(1-w)*(x-mp.sinh(x)*mp.cosh(x)), w
    a, b = mp.sinh((1-w)*d)/mp.sinh(d), mp.sinh(w*d)/mp.sinh(d)
    ap = ((1-w)*mp.cosh((1-w)*d)-a*mp.cosh(d))/mp.sinh(d)
    bp = (w*mp.cosh(w*d)-b*mp.cosh(d))/mp.sinh(d)
    R = mp.sinh(x)*mp.sinh(y)/mp.sinh(d)
    T = -2*R*(ap*mp.cosh(x)+bp*mp.cosh(y))/mp.sinh(H)
    z = b*mp.sinh(y)/mp.sinh(H)
    return 4*(H*z-w*y), 2*w*y-2*H*z*z-T, z


def join(A, B, w):
    """Quadratic logarithmic-defect jet: (half-gap, axis coefficient, K)."""
    x, s, K = A
    y, t, L = B
    P, Q, z = coeff(x, y, w)
    return ((1-w)*x+w*y, (1-z)*s+z*t,
            (1-w)*K+w*L+P*s*(s-t)+Q*(s-t)**2)


def tree_jet(u, v, C, D, w, N):
    loop_w = w/(2-w)
    A, B, E = (u, C+D, 0), (v, C-1, 0), (v, C+D-1, 0)
    S = join(A, E, w)
    for _ in range(N):
        S = join(join(S, A, mp.mpf('.5')), B, loop_w)
    return S


def tree_matrix(A, B, E, w, N):
    S = mean(A, E, w)
    for _ in range(N):
        S = mean(mean(S, A, mp.mpf('.5')), B, w/(2-w))
    return S


expected_sources = {
    'JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md':
        (413905, '944cd02c9147a44e832ebb00db9048704279df68827d665a9be04edb8d98d077'),
    'JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_I.md':
        (307185, 'e91c5a97a27c54b8fe530a37f303e1d24a0ddcf79a17dd025ef4b12647704d6b')}
sources = {}
for name, expected in expected_sources.items():
    raw = (REPO/'docs/develop/theory'/name).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    check('immutable source bytes: '+name, (len(raw), digest) == expected)
    sources[name] = dict(bytes=len(raw), sha256=digest)

# Exact rational identities, independently of transcendental numerics.
for wq in [F(1, 7), F(1, 2), F(4, 5)]:
    bq, rq = wq/(2-wq), (1-wq)/(2-wq)
    check('exact loop fixed point '+str(wq), (1-bq)*wq/2+bq == wq)
    weights = [1-wq, F(0), wq]
    for n in range(1, 13):
        weights = [rq*weights[0]+(1-bq)/2, rq*weights[1]+bq, rq*weights[2]]
        check('exact three-label weights '+str(wq)+' '+str(n),
              weights == [1-wq, wq*(1-rq**n), wq*rq**n])

# u=log 2, v=3 log 2, w=1/2: all attenuation coefficients are rational.
Rq, rq = F(2), F(1, 3)
zq = ((Rq-Rq**-1)*(Rq**3-Rq**-3)/(Rq**2-Rq**-2)**2)
chiq = Rq/(Rq**2+Rq+1)
check('exact rational hyperbolic fixture', (zq,chiq) == (F(21,25),F(2,7)))
check('exact angular attenuation beats budget survival', chiq < rq)
check('exact E_1 / log(2) = 1/50', F(3, 2)*rq-2*zq*chiq == F(1, 50))
# Polynomial identity behind the corresponding positive expression for any R>1.
# (R^2+1)^2 - 4 R(R^2-R+1) = (R-1)^4.
def polymul(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out
left = polymul([1,0,1],[1,0,1])
subtract = [0]+[4*x for x in [1,-1,1]]+[0]
right = polymul(polymul([-1,1],[-1,1]),polymul([-1,1],[-1,1]))
check('exact quartic positive identity', [x-y for x,y in zip(left,subtract)] == right)
for Rq in [F(101,100), F(3,2), F(2), F(10)]:
    zq = ((Rq-Rq**-1)*(Rq**3-Rq**-3)/(Rq**2-Rq**-2)**2)
    chiq = Rq/(Rq**2+Rq+1)
    eq = F(1,2)-2*zq*chiq
    check('exact positive attenuation fixture at R='+str(Rq),
          eq == (Rq-1)**4/(2*(Rq**2+1)**2) and eq > 0)

p, a = mp.mpf('.4'), mp.mpf('.2')
V, delta = p*(1-p), 1-2*p
xi, theta = 2*mp.log((1-p)/p), mp.log(p/(1-p))
u, v = (xi-a)/2, xi/2
I1 = lambda t: mp.log1p(p*mp.expm1(t))-p*t
I2 = lambda t: mp.log1p(4*V*mp.sinh(t/2)**2)
I = I1(a)
b = mp.findroot(lambda t: I2(t)-I, (a/2, a))
f = lambda x: x/mp.tanh(x)
d = v-u
w = mp.findroot(lambda w: mp.diff(f, u+w*d)-(f(v)-f(u))/d,
                (mp.mpf('.4'), mp.mpf('.6')))
H = u+w*d
P, Q, z = coeff(u, v, w)
loop_w, r = w/(2-w), (1-w)/(2-w)
chi = (mp.sinh(w*d/2)/mp.sinh(w*d)
       *mp.sinh((1-w)*d)/mp.sinh((1-w/2)*d))
check('strict interior optimizing weight', 0 < w < mp.mpf('.5'))
check('strict loop attenuation', 0 < chi < r < 1)
minimum_N = int(mp.floor(mp.log(H*z/(w*v))/mp.log(r/chi)))+1
N, C, D = max(8, minimum_N), mp.mpf(100), mp.mpf(3)
EN = w*v*r**N-H*z*chi**N
check('strict analytic positive slope increment', EN > 0)
jet = tree_jet(u, v, C, D, w, N)
Ktree = jet[2]
constant = tree_jet(u, v, mp.mpf(0), D, w, N)[2]
slope = (D+1)*P+4*D*EN
check('independent closed slope vs recursive full jet',
      abs(Ktree-(C*slope+constant)) < mp.mpf('1e-90'))
for cc in [mp.mpf(2), mp.mpf(1000), mp.mpf(-7)]:
    check('exactly affine C-jet specimen '+fmt(cc),
          abs(tree_jet(u,v,cc,D,w,N)[2]-(cc*slope+constant)) < mp.mpf('1e-88'))

pair_objective = lambda t: (coeff(u,v,t)[0]*(C+D)*(D+1)
                          +coeff(u,v,t)[1]*(D+1)**2)
wCD = mp.findroot(lambda t: mp.diff(pair_objective,t), (w-mp.mpf('.02'),w+mp.mpf('.02')))
Kpair = pair_objective(wCD)
check('three-label coefficient exceeds optimized pair specimen', Ktree > Kpair)
check('pair stationary equation specimen', abs(mp.diff(pair_objective,wCD)) < mp.mpf('1e-85'))

rho = mp.diag([V, (1-p)**2, p*p, V])
logrho = fun(rho, mp.log)
fixtures, errors = [], []
stored = None
for h in [mp.mpf('1e-7'), mp.mpf('5e-8'), mp.mpf('-5e-8')]:
    def state(j,c):
        s = c if j == 1 else c-1
        if j == 1:
            t = mp.findroot(lambda t: I1(t)+delta*(xi-t)*mp.sin(s*h)**2-I, a)
            q = [1-p, 1/(1+mp.exp(-theta-t))]
        else:
            t = mp.findroot(lambda t: I2(t)+delta*xi*mp.sin(s*h)**2-I, b)
            q = [1/(1+mp.exp(theta-t)), 1/(1+mp.exp(-theta-t))]
        R = rot(-s*h)
        S = dens(R*mp.diag(q)*R.T)
        check('exact full-density entropy '+str((j,fmt(c),fmt(h))),
              abs(relative(rho,S)-I) < mp.mpf('1e-92'))
        check('four Fock masses and normalization '+str((j,fmt(c),fmt(h))),
              S[0,0] > 0 and S[3,3] > 0 and abs(trace(S)-1) < mp.mpf('1e-95'))
        return S
    A,B,E = state(1,C+D),state(2,C),state(2,C+D)
    S = tree_matrix(A,B,E,w,N)
    measured = (I-relative(rho,S))/(delta*h*h)
    error = abs(measured-Ktree)
    errors.append(error)
    check('untruncated predicted coefficient '+fmt(h), error < mp.mpf('1e-5'))
    RA,RB,RE = 1-w,w*(1-r**N),w*r**N
    defect = fun(S,mp.log)-RA*fun(A,mp.log)-RB*fun(B,mp.log)-RE*fun(E,mp.log)
    check('full-Fock scalar cancellation '+fmt(h),
          max(abs(defect[0,0]), abs(defect[3,3]), abs(defect[1,1]+defect[2,2])) < mp.mpf('1e-90'))
    check('null-return noncommutativity '+fmt(h), norm(rho*A-A*rho)>0)
    check('selected returns noncommute '+fmt(h), norm(A*B-B*A)>0 and norm(B*E-E*B)>0)
    base = mean(A,B,w)
    fixed = mean(mean(base,A,mp.mpf('.5')),B,loop_w)
    check('noncommutative geodesic fixed point '+fmt(h), norm(fixed-base) < mp.mpf('1e-90'))
    fixtures.append(dict(h=fmt(h), measured_K=fmt(measured), predicted_K=fmt(Ktree),
                         error=fmt(error), commutator_norm=fmt(norm(A*B-B*A))))
    if h > 0:
        stored = A,B,E,S
check('fourth-order full-density remainder', errors[1] < mp.mpf('.251')*errors[0])
check('exact angle reversal parity specimen', abs(errors[1]-errors[2]) < mp.mpf('1e-85'))

# Full 16-dimensional two-copy comparison: no joint classical diagonalization.
A,B,E,S = stored
At,Bt,Et,St = [tensor(X,X) for X in [A,B,E,S]]
bound = (1-w)*At+w*(1-r**N)*Bt+w*r**N*Et
ev = mp.eigsy(bound-St,eigvals_only=True)
check('full two-copy Loewner budget', min(ev) > -mp.mpf('1e-88'))
S2direct = tree_matrix(At,Bt,Et,w,2)
S2 = tree_matrix(A,B,E,w,2)
check('direct tensor multiplicativity of noncommuting nested means',
      norm(S2direct-tensor(S2,S2)) < mp.mpf('1e-86'))
psi = mp.matrix([mp.mpc((i%5)-2, ((i*3)%7)-3) for i in range(16)])
psi /= mp.sqrt((psi.conjugate().T*psi)[0])
T = psi*psi.conjugate().T
costs = [mp.re(trace(X*T)) for X in [At,Bt,Et,St]]
check('coherent effect has separate-budget comparison',
      costs[3] <= (1-w)*costs[0]+w*(1-r**N)*costs[1]+w*r**N*costs[2]+mp.mpf('1e-90'))
check('coherent effect does not commute with original alternative', norm(T*At-At*T)>mp.mpf('1e-8'))

report = dict(
    status='PASS', checks_passed=len(CHECKS), pin=PIN, sources=sources,
    exact_checks='Rational loop/leaf identities; chi=2/7<r=1/3 and E_1/log2=1/50; quartic identity.',
    parameters={k:fmt(x) for k,x in dict(p=p,a=a,b=b,u=u,v=v,w_star=w,C=C,D=D,
        loop_weight=loop_w,survival=r,angular_attenuation=chi,E_N=EN,
        pair_weight=wCD,K_pair=Kpair,K_three=Ktree,coefficient_gain=Ktree-Kpair,
        slope_gain=4*D*EN,constant=constant).items()},
    N=N, minimum_positive_slope_N=minimum_N, full_density_fixtures=fixtures,
    tensor_minimum_slack_eigenvalue=fmt(min(ev)),
    coherent_two_copy_costs=list(map(fmt,costs)),
    tensor_multiplicativity_error=fmt(norm(S2direct-tensor(S2,S2))),
    versions=dict(python=platform.python_version(),mpmath=mp.__version__),
    limitations='Finite matrix checks support the analytic proof, do not certify an infinite physical inverse radius or the unrestricted optimum.',
    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(OUT/'author-output.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
