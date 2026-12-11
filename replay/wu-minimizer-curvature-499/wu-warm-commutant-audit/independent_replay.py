#!/usr/bin/env python3
"""Independent exact audit support; writes only beside this file; no builds."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sympy as S

OUT = Path(__file__).resolve().parent
ROOT = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '88a0f6fefcc0336b510499074308610a5435762b'
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
checks = []

def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, env=ENV)

def ck(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

def simp(a):
    return S.simplify(a)

def zero(a):
    return a.applyfunc(simp) == S.zeros(*a.shape)

def comm(a, b):
    return a*b-b*a

def hs2(a):
    return simp(S.trace(a.H*a))

def frac(a):
    a = S.cancel(a)
    return F(int(S.numer(a)), int(S.denom(a)))

def receipt(data):
    return {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}

ck('single Theory checkout at requested HEAD', git('rev-parse', 'HEAD').decode().strip() == PIN)
initial_status = git('status', '--porcelain=v1')
ck('Theory checkout initially clean', initial_status == b'')
inputs = {}
for p in [OUT.parent/'wu-warm-commutant-cut.txt', OUT.parent/'wu-minimal-sign/proof.txt']:
    inputs[str(p)] = receipt(p.read_bytes())
theory = {}
for path in [
    'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md',
    'docs/develop/theory/ContextualSpacetimeQuantum/WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md',
]:
    data = git('show', PIN+':'+path)
    ck('working source equals pinned blob '+path, data == (ROOT/path).read_bytes())
    theory[path] = receipt(data)

eye = S.eye(2)
e = S.Matrix([[0, 1], [0, 0]])
Z = S.diag(1, -1)
X = S.Matrix([[0, 1], [1, 0]])
Y = S.Matrix([[0, -S.I], [S.I, 0]])
Jw = S.kronecker_product(e, eye)
Jc = S.kronecker_product(Z, e)
Dg = S.diag(1, 4096, 8, 32768)/36873
C = S.diag(1, 1, 1, -1)
ck('literal cold CAR sign', Jc[0, 1] == 1 and Jc[2, 3] == -1)
ck('physical CAR anticommutator', zero(Jw*Jc+Jc*Jw))
ck('physical adjoint CAR anticommutator', zero(Jw.H*Jc+Jc*Jw.H))
ck('Wick gauge preserves Gibbs density', zero(comm(C, Dg)))
ck('warm Wick transport', C*S.kronecker_product(e, Z)*C == Jw)
ck('cold Wick transport', C*S.kronecker_product(eye, e)*C == Jc)
for j, J in enumerate([Jw, Jc]):
    ck('jump norm squared is one '+str(j), set((J.H*J).eigenvals()) == {S.Integer(0), S.Integer(1)})

# Generic Hermitian warm blocks, with no hidden real-frame assumption.
a0, a1, ar, ai, d0, d1, dr, di = S.symbols('a0 a1 ar ai d0 d1 dr di', real=True)
br = S.symbols('br0:4', real=True)
bi = S.symbols('bi0:4', real=True)
A = S.Matrix([[a0, ar+S.I*ai], [ar-S.I*ai, a1]])
D = S.Matrix([[d0, dr+S.I*di], [dr-S.I*di, d1]])
B = S.Matrix(2, 2, lambda i, j: br[2*i+j]+S.I*bi[2*i+j])
P = A.row_join(B).col_join(B.H.row_join(D))
N = (A+D)/2
EP = S.kronecker_product(eye, N)
ck('exact warm commutator block matrix', comm(P, Jw) == (-B.H).row_join(A-D).col_join(S.zeros(2).row_join(B.H)))
ck('generic complex warm HS identity', simp(hs2(comm(P, Jw))-hs2(A-D)-2*hs2(B)) == 0)
ck('generic HS projection distance', simp(hs2(P-EP)-hs2(A-D)/2-2*hs2(B)) == 0)
ck('distance dominated by warm commutator', simp(hs2(comm(P, Jw))-hs2(P-EP)-hs2(A-D)/2) == 0)
nr = S.symbols('nr0:4', real=True)
ni = S.symbols('ni0:4', real=True)
T = S.Matrix(2, 2, lambda i, j: nr[2*i+j]+S.I*ni[2*i+j])
ck('orthogonality to all I tensor M2', simp(S.trace((P-EP).H*S.kronecker_product(eye, T))) == 0)
ck('projection preserves trace', simp(S.trace(EP)-S.trace(P)) == 0)
beta = S.symbols('beta', real=True)
ck('rank-two distance from projection traces', S.expand(2-2*(beta**2+(1-beta)**2)-4*beta*(1-beta)) == 0)
ck('rank-two product rounding exact identity', S.expand(4*beta*(1-beta)+4*(1-beta)**2-4*(1-beta)) == 0)
ck('rounding factor two residual', S.expand(2*4*beta*(1-beta)-4*(1-beta)-4*(1-beta)*(2*beta-1)) == 0)

# The physical cold basis is fixed. Complex phases cover the entire Bloch sphere.
x, y, z = S.symbols('x y z', real=True)
q = (eye+x*X+y*Y+z*Z)/2
sphere = x*x+y*y+z*z
ck('rank-one Bloch projector identity', zero(q*q-q-(sphere-1)*eye/4))
ck('all cold Bloch directions exact commutator', simp(hs2(comm(q, e))-(x*x+y*y)/2-z*z) == 0)
ck('Bloch unit-sphere reduction', simp(hs2(comm(q, e))-(1+z*z)/2-(sphere-1)/2) == 0)
ck('signed cold product factor two', simp(hs2(comm(S.kronecker_product(eye, q), Jc))-2*hs2(comm(q, e))) == 0)
for name, qc, expected in [('north', (eye+Z)/2, 2), ('south', (eye-Z)/2, 2), ('equator real', (eye+X)/2, 1), ('equator imaginary', (eye+Y)/2, 1)]:
    ck('physical cold norm '+name, hs2(comm(S.kronecker_product(eye, qc), Jc)) == expected)

# All real exponents: symbolic derivative identity plus analytic interval proof.
u, v = S.symbols('u v', positive=True)
f, g, theta, t = S.symbols('f g theta t', real=True)
mon = (u*(1+t*f))**(1-theta)*(v*(1+t*g))**theta
ck('eigenmass monomial second derivative', simp(S.diff(mon, t, 2).subs(t, 0)+theta*(1-theta)*u**(1-theta)*v**theta*(f-g)**2) == 0)
ck('loop second derivative zero', simp(S.diff(mon.subs(g, f), t, 2).subs(t, 0)) == 0)
ck('native K cancellation', simp((1/theta)**2/(1/theta-1)*theta*(1-theta)) == 1)
ck('alpha3 exact physical normalization', S.Rational(9,2)*S.Rational(15,8)*S.Rational(255,32)/(12*S.Rational(4095,128)) == S.Rational(255,1456))

def log_bounds(q, terms=12):
    q = F(q)
    if q < 1:
        lo, hi = log_bounds(1/q, terms)
        return -hi, -lo
    r = (q-1)/(q+1)
    lo = 2*sum((r**(2*k+1)/F(2*k+1) for k in range(terms)), F(0))
    hi = lo+2*r**(2*terms+1)/(F(2*terms+1)*(1-r*r))
    return lo, hi

log2lo, log2hi = log_bounds(2)
ck('exact rational log2 enclosure', F(69,100) < log2lo < log2hi < F(7,10))
ck('one-term log2 upper certificate', log_bounds(2, 1)[1] == F(25,36) < F(7,10))
alpha_lo = F(255,1456)/log2hi
alpha_hi = F(255,1456)/log2lo
ck('strict entropy coefficient bound', alpha_lo > F(1275,5096) > F(1,4))
hc = F(8+512, 2*4097)
ck('cold s4 exact endpoint', hc == F(260,4097))
ck('cold s3 coefficient below s4', F(16+256, 2*4097) < hc)
upper = F(2,5)*(hc*2*F(51,50)**2+F(1,20000))-F(1,18)
excess = -F(1,400)-upper
ck('final rational upper bound', upper == -F(294511,108450000))
ck('final rational margin', excess == F(11693,54225000) > 0)
ck('mass maximum bound is sharp', F(2,5)+3*F(1,5) == 1)
ck('rank-two variance bound is sharp', 2*F(1,3)+2*F(1,6) == 1 and F(1,3)*F(2,3) == F(2,9))

# Actual density region comparison, not just a comparison of named cut pairs.
P0 = S.kronecker_product(eye, (eye+X)/2)
Qnorth = S.kronecker_product(eye, (eye+Z)/2)
rho_new = S.diag(8, 6, 7, 5)/26
ck('new-only faithful distinct-root density', len(rho_new.eigenvals()) == 4 and S.Rational(5,8) > S.Rational(1,2))
ck('new-only top-two spectral cut', zero(comm(Qnorth, rho_new)) and hs2(comm(Qnorth, Jw)) == 0)
all_cuts = [S.diag(*[int(i in ids) for i in range(4)]) for ids in combinations(range(4), 2)]
ck('new-only density has no old cut', all(hs2(Q-P0) == 2 for Q in all_cuts))

r = S.Rational(1,250)
c = (1-r*r)/(1+r*r)
b = 2*r/(1+r*r)
qp = (eye+c*X+b*Z)/2
qm = (eye+c*X-b*Z)/2
Pold = S.diag(qp, qm)
rho_old = S.diag((8*qp+6*(eye-qp))/26, (7*qm+5*(eye-qm))/26)
ck('old-only faithful distinct masses', sorted(rho_old.eigenvals()) == sorted([S.Rational(k,26) for k in [8,6,7,5]]))
ck('old-only top-two spectral projection', Pold*Pold == Pold and S.trace(Pold) == 2 and zero(comm(Pold, rho_old)))
old_distance2 = frac(hs2(Pold-P0))
old_warm2 = frac(hs2(comm(Pold, Jw)))
ck('old-only cut in previous tube', old_distance2 == F(4,62501) < F(1,10000))
ck('old-only cut outside new tube', old_warm2 == F(500000,3906375001) > F(1,10000))
eigprojectors = [S.diag(qp,S.zeros(2)), S.diag(eye-qp,S.zeros(2)), S.diag(S.zeros(2),qm), S.diag(S.zeros(2),eye-qm)]
old_all_warm2 = [frac(hs2(comm(eigprojectors[i]+eigprojectors[j],Jw))) for i,j in combinations(range(4),2)]
ck('old-only density has no new cut', min(old_all_warm2) == old_warm2 > F(1,10000))

# A complex nonproduct near-warm cut and literal native physical differentiation.
r = S.Rational(1,1000)
c = (1-r*r)/(1+r*r)
b = 2*r/(1+r*r)
U = S.eye(4)
U[0,0] = U[3,3] = c
U[0,3] = U[3,0] = S.I*b
ck('complex fixture unitarity', U.H*U == S.eye(4))
P = U*Qnorth*U.H
ks = [40,39,38,37]
k = 3
Tmass = sum(h**k for h in ks)
mass = [S.Rational(h**k, Tmass) for h in ks]
rho = U*S.diag(*mass)*U.H
ck('complex fixture physical spectral cut', P*P == P and S.trace(P) == 2 and zero(comm(P,rho)))
cw2 = frac(hs2(comm(P,Jw)))
ck('complex fixture within warm threshold', 0 < cw2 < F(1,10000))
ck('complex fixture spectral ratio', F(37**3,40**3) > F(1,2))
ck('complex fixture nonreal and noncommuting', S.im(rho[0,3]) != 0 and not zero(comm(rho,Dg)))
N = (P[:2,:2]+P[2:,2:])/2
EP = S.kronecker_product(eye,N)
betafix = N[0,0]
ck('fixture partial trace is cold diagonal', N[0,1] == N[1,0] == 0 and betafix > S.Rational(1,2))
ck('fixture projection trace identity', hs2(P-EP) == 4*betafix*(1-betafix))
ck('fixture rounding and threshold factor', hs2(P-Qnorth) == 4*(1-betafix) <= 2*S.Rational(cw2.numerator,cw2.denominator))

def diss(J, M):
    H = J.H*J
    return (H*M+M*H)/2-J.H*M*J

def L(M):
    ans = S.zeros(4)
    for odds,J in [(8,Jw),(4096,Jc)]:
        ans += S.Rational(2,1+odds)*(diss(J,M)+odds*diss(J.H,M))
    return ans

# G's common scalar cancels in G L(G^-1 M G^-1) G.
G = S.diag(1,4,S.sqrt(2),4*S.sqrt(2))
Gi = G.inv()
def physical_B(M):
    return (G*L(Gi*M*Gi)*G).applyfunc(simp)

cut = [1,0,1,0]
a = sum(mass[i]*cut[i] for i in range(4))
fs = [h-a for h in cut]
M0 = U*S.diag(*ks)*U.H
M1 = U*S.diag(*[S.Rational(1,3)*ks[i]*fs[i] for i in range(4)])*U.H
M2 = U*S.diag(*[-S.Rational(2,9)*ks[i]*fs[i]**2 for i in range(4)])*U.H
A0 = U*S.diag(*[h*h for h in ks])*U.H
A1 = U*S.diag(*[S.Rational(2,3)*ks[i]**2*fs[i] for i in range(4)])*U.H
A2 = U*S.diag(*[-S.Rational(2,9)*ks[i]**2*fs[i]**2 for i in range(4)])*U.H
physical_hess = simp(S.Rational(9,8*Tmass)*S.trace(A2*physical_B(M0)+2*A1*physical_B(M1)+A0*physical_B(M2)))
directed_hess = 0
for root,J in [(2,Jw),(16,Jc)]:
    W = U.H*J*U
    for i in range(4):
        for j in range(4):
            directed_hess += S.Rational(root**2*ks[i]**2*ks[j]+root*ks[i]*ks[j]**2,2*(1+root**3)*Tmass)*W[i,j]*S.conjugate(W[i,j])*(cut[i]-cut[j])**2
ck('literal signed physical second derivative equals eigenlabel formula', simp(physical_hess-directed_hess) == 0)
variance = simp(a*(1-a))
fixture_upper = frac(physical_hess-variance/4)
ck('complex fixture native curvature strict margin', fixture_upper < -F(1,400))
H = rho*(P-a*S.eye(4))
ck('actual variation trace zero Hermitian commuting', S.trace(H) == 0 and H == H.H and zero(comm(H,rho)))
ck('tie fixture admits every cold cut', zero(comm(S.eye(4)/4,Qnorth)))

# Direct value-versus-Hessian illustration, at the same physical s=3 state.
unif_energy = frac(S.Rational(9,8)*S.trace(physical_B(S.eye(4)))/4)
ck('uniform physical energy normalization', unif_energy == F(3,8)+F(9,8)*F(3825,4097))
l3,u3 = log_bounds(3)
le,ue = log_bounds(F(4097,4096))
entropy_hi = 2*u3+F(5,2)*log2hi+ue
phi_lower = unif_energy-alpha_hi*entropy_hi
ck('positive native deficit at negative-curvature point', phi_lower > F(43,100))
ck('same point polar cut negative Hessian', F(68,4097)-alpha_lo/4 < -F(1,25))

for p,rec in inputs.items():
    ck('input unchanged '+p, receipt(Path(p).read_bytes()) == rec)
ck('Theory HEAD unchanged', git('rev-parse','HEAD').decode().strip() == PIN)
ck('Theory status unchanged', git('status','--porcelain=v1') == initial_status)
result = {
    'status':'passed', 'check_count':len(checks), 'checks':checks,
    'theory_pin':PIN, 'theory_sources':theory, 'inputs':inputs,
    'arithmetic':'Exact rational, Gaussian rational, symbolic identities and exact radicals; no floating-point assertions.',
    'log2_enclosure':[str(log2lo),str(log2hi)],
    'alpha3_coefficient_of_inverse_log2':'255/1456',
    'alpha_uniform_strict_lower_bound':'1/4',
    'cold_coefficient_upper':'260/4097',
    'curvature_strict_upper_bound':str(upper),
    'excess_below_negative_one_over_400':str(excess),
    'scope_witnesses':{
        'new_only_density':'diag(8,6,7,5)/26',
        'new_only_all_old_distance_squared':'2',
        'old_only_parameter':'1/250',
        'old_only_projection_distance_squared':str(old_distance2),
        'old_only_minimum_warm_commutator_squared':str(min(old_all_warm2)),
        'old_only_all_warm_commutator_squared':[str(h) for h in old_all_warm2],
    },
    'complex_fixture':{'parameter':'1/1000','mass_numerators':[h**3 for h in ks],
        'warm_commutator_squared':str(cw2), 'literal_energy_second_derivative':str(frac(physical_hess)),
        'cut_variance':str(frac(variance)), 'native_curvature_strict_upper':str(fixture_upper)},
    'uniform_state':{'native_deficit_rational_lower_bound':str(phi_lower),
        'deficit_lower_bound_exceeds':'43/100','polar_curvature_upper_is_below':'-1/25'},
    'scope':'Finite exact checks support the independent analytic continuum audit in audit.txt; they are not a grid proof.',
    'sympy_version':S.__version__, 'replay_sha256':receipt(Path(__file__).read_bytes())['sha256']
}
(OUT/'replay-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({key:result[key] for key in ['status','check_count','theory_pin','cold_coefficient_upper','curvature_strict_upper_bound','excess_below_negative_one_over_400','scope_witnesses','complex_fixture']},indent=2))
