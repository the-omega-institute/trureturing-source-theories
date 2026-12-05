#!/usr/bin/env python3
"""Independent exact replay; Python >=3.12 and SymPy. No Lean or repository writes.

All determinants below belong to the 3x3 no-vacuum compression. Full signed
4x4 jumps are used for every physical energy and exchange calculation.
"""
import hashlib
import itertools
import json
from pathlib import Path

import sympy as s

R = s.Rational
I3 = s.eye(3)
e = s.Matrix([[0, 1], [0, 0]])
Z = s.diag(1, -1)
J = [s.kronecker_product(e, s.eye(2)), s.kronecker_product(Z, e)]
P = s.diag(0, 1, 1, 1)
results = {}
checks = 0


def eq(a, b=0):
    global checks
    d = a - b
    entries = list(d) if isinstance(d, s.MatrixBase) else [d]
    assert all(s.simplify(x) == 0 for x in entries), (a, b)
    checks += 1


def embed(a):
    return s.diag(s.zeros(1), a)


def marg(a, mode):
    a = embed(a)
    if mode == 0:
        return s.Matrix(2, 2, lambda i, j: sum(a[2*i+k, 2*j+k] for k in range(2)))
    return s.Matrix(2, 2, lambda i, j: sum(a[2*k+i, 2*k+j] for k in range(2)))


def spectral(a):
    vals = a.eigenvals()
    assert all(v.is_nonnegative for v in vals), vals
    eq(a.trace(), 1)
    eq(a, a.H)
    return vals


def root(a):
    vals = list(spectral(a))
    out = s.zeros(3)
    for v in vals:
        proj = I3
        for w in vals:
            if w != v:
                proj = proj * (a - w*I3) / (v-w)
        out += s.sqrt(v)*proj
    out = s.simplify(out)
    eq(out*out, a)
    eq(out, out.H)
    return out


def entropy(a):
    return s.expand_log(-sum(n*v*s.log(v) for v, n in spectral(a).items() if v), force=True)


def energy(a, xs=(1, 1)):
    q = embed(a)
    rt = embed(root(a))
    total = 0
    for k, x in enumerate(xs):
        gamma = R(2)/(1+x)
        z = (q*J[k]*J[k].H).trace()
        mixed = (rt*J[k]*rt*J[k].H).trace()
        eq(mixed, root(a)[2, 2]*root(a)[k, k])
        total += gamma*(1+(x-1)*z) - 2*gamma*s.sqrt(x)*mixed
    return s.simplify(total)


def deficit_difference(a, b, xs=(1, 1), alpha=R(1, 2)):
    # All pairs tested here have identical occupation records. Hence Gibbs
    # log-normalizers and beta*z terms cancel, but intrinsic entropy remains.
    eq(a[0, 0], b[0, 0])
    eq(a[1, 1], b[1, 1])
    return s.simplify(energy(a, xs)-energy(b, xs)+alpha*(entropy(a)-entropy(b)))


# Signed CAR and the full/compressed distinction.
for j in J:
    eq(j*j, s.zeros(4))
    eq(j*j.H+j.H*j, s.eye(4))
eq(J[0]*J[1]+J[1]*J[0], s.zeros(4))
eq(J[0]*J[1].H+J[1].H*J[0], s.zeros(4))
K = [(P*j*P)[1:4, 1:4] for j in J]
eq(K[0], s.Matrix([[0, 0, 1], [0, 0, 0], [0, 0, 0]]))
eq(K[1], s.Matrix([[0, 0, 0], [0, 0, -1], [0, 0, 0]]))
O = s.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
eq(P*(J[0].H*J[1]+J[1].H*J[0])*P, embed(O))
eq(K[0].H*K[1]+K[1].H*K[0], s.zeros(3))

# General complex Hermitian matrix and both partial traces.
d1, d2, ar, ai, br, bi, hr, hi, t = s.symbols('d1 d2 ar ai br bi hr hi t', real=True)
a, b, h = ar+s.I*ai, br+s.I*bi, hr+s.I*hi
d3 = 1-d1-d2
q = s.Matrix([[d1, h, a], [s.conjugate(h), d2, b], [s.conjugate(a), s.conjugate(b), d3]])
eq(marg(q, 0), s.Matrix([[d1, a], [s.conjugate(a), 1-d1]]))
eq(marg(q, 1), s.Matrix([[d2, b], [s.conjugate(b), 1-d2]]))
eq((embed(q)*J[0]).trace(), marg(q, 0)[1, 0])
eq((embed(q)*J[1]).trace(), -marg(q, 1)[1, 0])
m2 = s.expand((q*q).trace())
eq(m2, d1*d1+d2*d2+d3*d3+2*(ar*ar+ai*ai+br*br+bi*bi+hr*hr+hi*hi))
e2 = (1-m2)/2
den = t**3+t**2+e2*t+q.det()
eq((t*I3+q).det(), den)
for k in range(3):
    i, j = [v for v in range(3) if v != k]
    eq((t*I3+q).adjugate()[k, k], (t+q[i, i])*(t+q[j, j])-q[i, j]*q[j, i])
eq(q.det(), (1-3*m2+2*(q**3).trace())/6)
xb = s.Matrix(3, 3, lambda i, j: s.Symbol(f'b{i}{j}'))
xr = s.Matrix(3, 3, lambda i, j: s.Symbol(f'r{i}{j}'))
for k in range(2):
    eq((embed(xb)*J[k]*embed(xr)*J[k].H).trace(), xr[2, 2]*xb[k, k])
    eq((embed(xr)*J[k]*embed(xb)*J[k].H).trace(), xb[2, 2]*xr[k, k])
results['general_complex_reconstruction'] = 'partial traces, CAR sign, purity, adjugates, characteristic cubic, Newton identity, both directed orders: exact'

# Every fixture is defined afresh here rather than imported from owner code.
D = I3/3
H = D.copy(); H[0, 1] = H[1, 0] = R(1, 3)
A = D.copy(); A[0, 2] = A[2, 0] = R(1, 3)
B = D.copy(); B[1, 2] = B[2, 1] = R(1, 3)
Plus = s.ones(3)/6+I3/6
Minus = Plus.copy(); Minus[0, 1] = Minus[1, 0] = -R(1, 6)
Q0 = s.diag(R(1, 2), R(1, 2), 0)
Q1 = Q0.copy(); Q1[0, 1] = Q1[1, 0] = R(1, 4)
fixtures = {'D': D, 'H': H, 'A': A, 'B': B, 'plus': Plus, 'minus': Minus, 'Q0': Q0, 'Q1': Q1}
results['fixtures'] = {}
for name, state in fixtures.items():
    spec = spectral(state)
    results['fixtures'][name] = {
        'spectrum': {str(v): n for v, n in spec.items()},
        'purity': str((state**2).trace()), 'det_nv': str(state.det()),
        'm3': str((state**3).trace()), 'energy_beta0': str(energy(state)),
        'sqrt_diagonal': [str(root(state)[k, k]) for k in range(3)]}

eq(A.charpoly().as_expr(), B.charpoly().as_expr())
alpha_log4 = 4*s.sinh(s.log(4)/4)**2/(s.log(4)*s.sinh(s.log(4)/2))
eq(alpha_log4.rewrite(s.exp), R(2, 3)/s.log(4))
eq(2*R(2)/(1+1)*s.sqrt(1), 2)
eq(2*R(2)/(1+4)*s.sqrt(4), R(8, 5))
eq(deficit_difference(A, B, (1, 4), R(2, 3)/s.log(4)), (s.sqrt(2)-1)/15)
for j in range(2):
    eq(marg(D, j), marg(H, j))
    eq(marg(Plus, j), marg(Minus, j))
    eq(marg(Q0, j), marg(Q1, j))
eq(deficit_difference(H, D), (4-2*s.sqrt(2)-s.log(2))/3)
eq((Plus**2).trace(), R(1, 2)); eq((Minus**2).trace(), R(1, 2))
eq(energy(Minus)-energy(Plus), R(8, 27))
eq(entropy(Minus)-entropy(Plus), R(4, 3)*s.log(2)-s.log(3))
matched_gap = R(8, 27)+R(2, 3)*s.log(2)-s.log(3)/2
eq(deficit_difference(Minus, Plus), matched_gap)
eq(Q0.det(), Q1.det())
eq(deficit_difference(Q1, Q0), (4*s.log(2)-3*s.log(3))/8)
# Stronger coordinate witnesses: removing either full marginal while retaining
# the other marginal, both occupations and the entire spectrum also fails.
eq(marg(A, 1), marg(H, 1)); eq(marg(B, 0), marg(H, 0))
eq(A.charpoly().as_expr(), H.charpoly().as_expr())
eq(B.charpoly().as_expr(), H.charpoly().as_expr())
eq(deficit_difference(A, H), (s.sqrt(2)-1)/3)
eq(deficit_difference(B, H), (s.sqrt(2)-1)/3)
results['deficit_gaps'] = {
    'occupations_plus_spectrum_A_minus_B': str((s.sqrt(2)-1)/15),
    'both_marginals_without_spectrum_H_minus_D': str((4-2*s.sqrt(2)-s.log(2))/3),
    'both_marginals_and_purity_minus_minus_plus': str(matched_gap),
    'both_marginals_and_determinant_Q0_minus_Q1': '(3*log(3)-4*log(2))/8',
    'each_single_missing_marginal_with_spectrum': str((s.sqrt(2)-1)/3)}

# Rational certificates for every strict logarithmic/radical comparison used.
assert 2 < R(9, 4)  # sqrt(2) < 3/2
assert 1 < 2         # sqrt(2) > 1
assert 1+1+R(1, 2) > 2  # exp(1)>2
exp_lower = sum(R(7, 10)**k/s.factorial(k) for k in range(4))
assert exp_lower > 2  # exp(7/10)>2, hence log(2)<7/10
assert 3 < 4  # log(3)<2log(2)
assert 27 > 16  # 3log(3)>4log(2)
eq(R(8, 27)-R(7, 30), R(17, 270))
results['strict_sign_certificates'] = {
    'exp_7_over_10_cubic_lower_bound': str(exp_lower),
    'matched_gap_lower_bound': '>17/270',
    'Q0_minus_Q1': 'log(27/16)/8 > 0 since 27>16',
    'no_spectrum_gap': '>0 using sqrt(2)<3/2 and log(2)<1'}

# One full-copy attained Helstrom effect, not an assertion about optimum at n=3.
diff = Plus-Minus
eq(diff, O/3)
vplus = s.Matrix([1, 1, 0])/s.sqrt(2)
vminus = s.Matrix([1, -1, 0])/s.sqrt(2)
F = vplus*vplus.H
eq(O*vplus, vplus); eq(O*vminus, -vminus)
eq(F*F, F)
trace_norm = sum(abs(v)*n for v, n in diff.eigenvals().items())
eq(trace_norm, R(2, 3))
err = (1-(F*Plus).trace()+(F*Minus).trace())/2
eq(err, R(1, 3)); eq(err, R(1, 2)-trace_norm/4)
eq(Plus[0, 0]+Plus[1, 1], R(2, 3))
results['helstrom'] = {'trace_norm': str(trace_norm), 'attained_one_full_copy_error': str(err),
                       'classical_adaptive_one_marginal_per_fresh_copy_error': '1/2 (analytic induction in review.txt)'}


def permutation(n, perm):
    basis = list(itertools.product(range(3), repeat=n))
    lookup = {ket: i for i, ket in enumerate(basis)}
    mat = s.zeros(3**n)
    for j, ket in enumerate(basis):
        mat[lookup[tuple(ket[p] for p in perm)], j] = 1
    return mat


swap = permutation(2, (1, 0))
cycle = permutation(3, (2, 0, 1))
cycle_observable = (cycle+cycle.T)/2
eq(swap*swap, s.eye(9))
eq(cycle**3, s.eye(27))
eq(2*cycle_observable**2-cycle_observable-s.eye(27), s.zeros(27))
proj1 = (s.eye(27)+2*cycle_observable)/3
eq(proj1*proj1, proj1)
copy_laws = {}
for name, state in [('plus', Plus), ('minus', Minus)]:
    two = s.kronecker_product(state, state)
    three = s.kronecker_product(state, state, state)
    eq((swap*two).trace(), (state**2).trace())
    eq((cycle*three).trace(), (state**3).trace())
    eq((cycle_observable*three).trace(), (state**3).trace())
    prob1 = s.simplify((proj1*three).trace())
    eq(prob1, (1+2*(state**3).trace())/3)
    copy_laws[name] = {'swap_plus': str((1+(state**2).trace())/2), 'cycle_outcome_1': str(prob1)}
eq((Plus**3).trace(), R(11, 36)); eq((Minus**3).trace(), R(1, 4))
eq((1+2*(Plus**3).trace())/3, R(29, 54))
eq((1+2*(Minus**3).trace())/3, R(1, 2))
results['permutation_readouts'] = copy_laws

# Boundary check on the access model: a full-copy swap instrument followed by
# a local measurement on one of those SAME copies is a stronger experiment.
swap_plus = (s.eye(9)+swap)/2
local_x = s.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]])  # compressed X tensor I
local_plus = (I3+local_x)/2
postswap = {}
for name, state in [('plus', Plus), ('minus', Minus)]:
    two = s.kronecker_product(state, state)
    prob = s.simplify((s.kronecker_product(local_plus, I3)*swap_plus*two*swap_plus).trace())
    eq(prob, ((local_plus*state).trace()+(local_plus*state**2).trace())/2)
    postswap[name] = prob
eq(postswap['plus'], R(19, 36)); eq(postswap['minus'], R(1, 2))
results['stronger_access_not_covered'] = {'swap_plus_then_same_copy_local_X_plus_joint_probabilities': {k: str(v) for k, v in postswap.items()}}

target = Path(__file__).resolve().parent.parent/'marginal-readout.txt'
results['target_sha256'] = hashlib.sha256(target.read_bytes()).hexdigest()
results['exact_assertions'] = checks
results['status'] = 'PASS'
print(json.dumps(results, indent=2, sort_keys=True))
