#!/usr/bin/env python3
"""Exact supporting certificates; the continuum proofs are in proof.txt.

Run python3 -B replay.py. Requires SymPy and python-flint; no builds.
The literal complex sandwich is also checked with rigorous Acb balls.
"""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

import sympy as S
from flint import acb, acb_mat, arb, ctx

checks = []


def check(label, condition):
    assert bool(condition), label
    checks.append(label)


def simp(mat):
    return mat.applyfunc(S.simplify)


def qlog_bounds(q, n=128):
    q = Q(q)
    if q < 1:
        lo, hi = qlog_bounds(1/q, n)
        return -hi, -lo
    z = (q-1)/(q+1)
    lo = 2*sum((z**(2*k+1)/Q(2*k+1) for k in range(n)), Q(0))
    return lo, lo+2*z**(2*n+1)/(Q(2*n+1)*(1-z*z))


def rational(x):
    return Q(int(x.p), int(x.q))


Jw = S.zeros(4)
Jw[0, 2] = Jw[1, 3] = 1
Jc = S.zeros(4)
Jc[0, 1], Jc[2, 3] = 1, -1
eye = S.eye(4)
for name, J in [('warm', Jw), ('cold', Jc)]:
    check(name+' nilpotent', J*J == S.zeros(4))
    check(name+' CAR self', J.H*J+J*J.H == eye)
check('CAR cross', Jw*Jc+Jc*Jw == S.zeros(4))
check('CAR adjoint cross', Jw*Jc.H+Jc.H*Jw == S.zeros(4))

zeta = (S.Integer(399)-40*S.I)/401
U = eye+(zeta-1)*S.ones(4)/4
check('exact complex unitarity', simp(U.H*U) == eye)
check('dense complex eigenframe', all(v != 0 for v in U))
mass = 266305
p = [S.Rational(64**k, mass) for k in range(4)]
check('four distinct positive eigenvalues', sum(p) == 1 and all(p[i] < p[i+1] for i in range(3)))
rho = simp(U*S.diag(*p)*U.H)
D = S.diag(1, 4096, 8, 32768)/36873
check('physical reference mass', S.trace(D) == 1)
check('noncommuting physical state', simp(rho*D-D*rho) != S.zeros(4))
check('nonreal physical state', S.im(rho[0, 1]) != 0)
check('rho trace and Hermiticity', S.trace(rho) == 1 and simp(rho.H-rho) == S.zeros(4))
CW = S.diag(1,1,1,-1)
check('signed-Wick D-preserving unitary', CW*CW == eye and CW*D == D*CW)
check('signed-Wick warm jump', CW*Jw*CW == S.kronecker_product(S.Matrix([[0,1],[0,0]]),S.diag(1,-1)))
check('signed-Wick cold jump', CW*Jc*CW == S.kronecker_product(S.eye(2),S.Matrix([[0,1],[0,0]])))

energies = {}
exact_energy = {}
weights = []
for J in [Jw, Jc]:
    F = simp(U.H*J*U)
    W = F.applyfunc(lambda z: S.simplify(z*S.conjugate(z)))
    weights.append(W)
    N = simp(U.H*J.H*J*U)
    check('transition columns '+str(len(weights)), all(sum(W[i,k] for i in range(4)) == N[k,k] for k in range(4)))
    check('transition rows '+str(len(weights)), all(sum(W[i,k] for k in range(4)) == 1-N[i,i] for i in range(4)))

for s in [3, 6]:
    xs = [S.Integer(2)**S.Rational(6*k,s) for k in range(4)]
    check('root masses at '+str(s), sum(x**s for x in xs) == mass)
    K = S.Rational(s*s,s-1)
    E = S.Integer(0)
    for j, bpow in enumerate([3, 12]):
        m = 2**bpow
        u = S.Integer(2)**S.Rational(bpow,s)
        gamma = K/(2*(1+m))
        for i in range(4):
            for k in range(4):
                cell = gamma*(m*xs[i]**s+xs[k]**s-u**(s-1)*xs[i]**(s-1)*xs[k]-u*xs[i]*xs[k]**(s-1))
                E += cell*weights[j][i,k]
    E = S.simplify(E/mass)
    uc = S.Integer(2)**S.Rational(12,s)
    alpha_beta = K*(uc-1)*(4096/uc-1)/(2*4095)
    # coth(beta/(2s))=(u+1)/(u-1), and beta*t' has
    # no numerical logs after multiplication by alpha/beta.
    vc = S.Rational(4096)/uc
    clock_over_beta = ((uc+1)/(uc-1)+(vc+1)/(vc-1))/(4*s*s)
    check('original hyperbolic clock at '+str(s), S.simplify(clock_over_beta*alpha_beta) == S.Rational(1,4*(s-1)))
    exact_energy[s] = E
    energies[s] = S.simplify(E/alpha_beta)
check('exact cubic energy', energies[3] == S.Rational(4687599456029,40486658289135))
check('exact sixth-order energy', energies[6] == S.Rational(148314893798820,920396698439669)-S.Rational(77321781005,2021862408093)*S.sqrt(2))
gap = S.simplify(energies[3]-energies[6])
check('exact obstruction formula', S.simplify(gap+S.Rational(626251992476411,13805950476595035)-S.Rational(77321781005,2021862408093)*S.sqrt(2)) == 0)
gap_lo = S.simplify(gap.subs(S.sqrt(2), S.Rational(7,5)))
check('sqrt lower bound', Q(7,5)**2 < 2)
check('strict normalized gap > beta/125', gap_lo > S.Rational(1,125))

# Entropy is a rational combination of two rational logarithms.
ell = [0,12,3,15]
entropy_coefficient = S.simplify(sum(6*k*p[k] for k in range(4))-sum(ell[k]*rho[k,k] for k in range(4)))
check('exact entropy coefficient', entropy_coefficient == S.Rational(663871281,213576610))
ln2 = qlog_bounds(2)
lnq = qlog_bounds(Q(36873,mass))
Hlo = lnq[0]+rational(entropy_coefficient)*ln2[0]
Hhi = lnq[1]+rational(entropy_coefficient)*ln2[1]
check('rational entropy enclosure', Q(17,100) < Hlo < Hhi < Q(18,100))
sqrt2hi = Q(99,70)
check('sqrt upper bound', sqrt2hi**2 > 2)
E6lo = rational(energies[6].subs(S.sqrt(2),S.Rational(99,70)))
margin6lo = 12*ln2[0]*E6lo-Hhi
margin3lo = 12*ln2[0]*rational(energies[3])-Hhi
check('original s=6 normalized deficit / alpha > 1/2', margin6lo > Q(1,2))
check('original cubic normalized deficit / alpha > 1/2', margin3lo > Q(1,2))

# Exact Majorana word spectrum underlying every complex spectral cut.
majoranas = [Jw+Jw.H, S.I*(Jw-Jw.H), Jc+Jc.H, S.I*(Jc-Jc.H)]
words = []
for mask in range(16):
    W = eye
    for a in range(4):
        if mask & (1 << a):
            W = W*majoranas[a]
    length = bin(mask).count('1')
    eig = length if length % 2 == 0 else 4-length
    L0W = 2*W-sum((m*W*m/2 for m in majoranas), S.zeros(4))
    check('Clifford generator eigenword '+str(mask), L0W == eig*W)
    if mask:
        check('nonempty word traceless '+str(mask), S.trace(W) == 0)
    words.append(W)
check('orthogonal 16-word basis', all(S.trace(words[i].H*words[j]) == (4 if i == j else 0) for i in range(16) for j in range(16)))

delta, Kstar = Q(1,8), Q(64,7)
C = 2*Kstar+1+1/delta
z = delta*Q(2,4097)/(4*C)
check('real band constant', C == Q(191,7) and z == Q(7,12520432))
check('iterated floor power', (2/delta)*(1+2+4) == 112)

# Rigorous complex balls evaluate the literal G L(X) G, independently
# of evaluating energies from squared transition weights.
ctx.prec = 256


def to_acb(z):
    re, im = S.expand_complex(z).as_real_imag()
    return acb(arb(str(re)), arb(str(im)))


def mat(x):
    return acb_mat([[to_acb(x[i,j]) for j in range(x.cols)] for i in range(x.rows)])


def diag_acb(values):
    return acb_mat([[v if i == j else 0 for j,v in enumerate(values)] for i in range(len(values))])


def adj(x):
    return x.conjugate().transpose()


def kj(J, X):
    N = adj(J)*J
    return (N*X+X*N)/2-adj(J)*X*J


ball_cases = []
for s in [3,6]:
    rootT = arb(mass)**(arb(1)/s)
    M = mat(U)*diag_acb([arb(2)**(arb(6*k)/s)/rootT for k in range(4)])*adj(mat(U))
    Gvals = [(arb(str(D[k,k]))**(arb(1)/(2*s))) for k in range(4)]
    G = diag_acb(Gvals)
    Gi = diag_acb([1/g for g in Gvals])
    X = Gi*M*Gi
    LX = acb_mat(4,4)
    for J,bpow in [(Jw,3),(Jc,12)]:
        JJ = mat(J)
        LX += (2*kj(JJ,X)+2*(2**bpow)*kj(adj(JJ),X))/(1+2**bpow)
    Eg = (M**(s-1)*G*LX*G).trace()*arb(s*s)/(4*(s-1))
    expected = exact_energy[s]
    ep = acb(arb(str(expected.subs(S.sqrt(2),0))))
    coeff = S.expand(expected).coeff(S.sqrt(2))
    ep += arb(str(coeff))*arb(2).sqrt()
    residual = Eg-ep
    check('literal signed Lindblad energy enclosure '+str(s), residual.real.contains(0) and residual.imag.contains(0))
    check('literal energy enclosure narrow '+str(s), abs(residual.real) < arb(2)**-190 and abs(residual.imag) < arb(2)**-190)
    # Detailed balance on this actual complex X, with all rate factors.
    Db = mat(D)
    Ds = diag_acb([arb(str(D[k,k])).sqrt() for k in range(4)])
    sigma = Ds*X*Ds
    Lstar_sigma = acb_mat(4,4)
    for J,bpow in [(Jw,3),(Jc,12)]:
        JJ = mat(J)
        NN, PP = adj(JJ)*JJ, JJ*adj(JJ)
        Lstar_sigma += (NN*sigma+sigma*NN+(2**bpow)*(PP*sigma+sigma*PP)-2*JJ*sigma*adj(JJ)-2*(2**bpow)*adj(JJ)*sigma*JJ)/(1+2**bpow)
    R = Lstar_sigma-Ds*LX*Ds
    check('literal trace-dual detailed balance '+str(s), all(R[i,j].real.contains(0) and R[i,j].imag.contains(0) and abs(R[i,j]) < arb(2)**-180 for i in range(4) for j in range(4)))
    ball_cases.append({'s':s,'energy_residual':str(residual)})

# Original clock derivative: t'=beta/(4s^2)(coth(beta/(2s))+
# coth(beta/(2s')))=1/[4(s-1)alpha]. The test is symbolic in the
# two coth terms, so it checks the factor without rounding logs.
s = S.Symbol('s', positive=True)
h = S.Symbol('h', positive=True)  # beta times the coth sum
alpha_inv = h/(s*s/(s-1))
check('original clock factor', S.simplify(h/(4*s*s)-alpha_inv/(4*(s-1))) == 0)
check('norm differential deficit identity', S.simplify(4/(s*s/(s-1))*alpha_inv/(4*(s-1))-alpha_inv/(s*s)) == 0)

result = {
    'status':'PASS',
    'checks':len(checks),
    'labels':checks,
    'energies_divided_by_alpha_beta':{str(k):str(v) for k,v in energies.items()},
    'obstruction_gap_over_beta':str(gap),
    'strict_rational_lower_gap_over_beta':str(gap_lo),
    'entropy_log2_coefficient':str(entropy_coefficient),
    'entropy_interval_decimal_for_orientation':[float(Hlo),float(Hhi)],
    's6_margin_divided_by_alpha_lower_for_orientation':float(margin6lo),
    'uniform_ratio_floor':'(7/12520432)^112',
    'literal_ball_checks':ball_cases,
    'scope':'Exact finite supporting certificates and rigorous literal-matrix enclosures. Universal statements rely on proof.txt, not samples.',
    'proof_sha256':hashlib.sha256(Path(__file__).with_name('proof.txt').read_bytes()).hexdigest(),
    'sympy_version':S.__version__,
    'arb_precision_bits':ctx.prec,
}
print(json.dumps(result,indent=2,sort_keys=True))
