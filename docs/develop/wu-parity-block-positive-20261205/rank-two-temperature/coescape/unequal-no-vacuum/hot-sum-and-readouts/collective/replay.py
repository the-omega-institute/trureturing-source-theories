#!/usr/bin/env python3
"""Independent exact checks; no builds, Git, network, or shared-file writes."""
import hashlib
import json
from math import comb
from pathlib import Path

import sympy as s

R = s.Rational
checks = 0


def eq(x, y):
    global checks
    if isinstance(x, s.MatrixBase) or isinstance(y, s.MatrixBase):
        assert (x - y).applyfunc(s.simplify).is_zero_matrix, (x, y)
    else:
        assert s.simplify(x - y) == 0, (x, y)
    checks += 1


def yes(condition):
    global checks
    assert condition
    checks += 1


def tensor(*args):
    return s.kronecker_product(*args)


def power_tensor(matrix, n):
    return tensor(*([matrix] * n))


I = s.eye(3)
vp = s.Matrix([1, 1, 1]) / s.sqrt(3)
vm = s.Matrix([1, 1, -1]) / s.sqrt(3)
V = vp * vp.T
PA = I - vm * vm.T
PB = I - V
rp = I / 6 + V / 2
rm = PA / 2
pi = s.diag(-1, -1, 1)
w = s.Matrix([1, -1, 0]) / s.sqrt(2)
a = s.Matrix([1, 1, 2]) / s.sqrt(6)
b = s.Matrix([1, 1, -2]) / s.sqrt(6)
yes(rp.eigenvals() == {R(2, 3): 1, R(1, 6): 2})
yes(rm.eigenvals() == {R(1, 2): 2, s.Integer(0): 1})
eq(s.trace(rp), 1)
eq(s.trace(rm), 1)
eq((vp.T * vm)[0] ** 2, R(1, 9))
eq(pi * PA * pi, PB)
eq(pi * vp, -vm)
eq(pi * vm, -vp)
yes(not (pi * rp - rp * pi).is_zero_matrix)
yes(not (pi * rm - rm * pi).is_zero_matrix)
eq(s.trace(rp**2), R(1, 2))
eq(s.trace(rm**2), R(1, 2))
yes((rp - rm).eigenvals() == {R(1, 3): 1, -R(1, 3): 1, s.Integer(0): 1})
Tminus = w * w.T
eq(Tminus * pi, pi * Tminus)
eq((s.trace(rp * Tminus) + s.trace(rm * (I - Tminus))) / 2, R(1, 3))

# Full signed matrices, not unsigned replacements of the second jump.
e = s.Matrix([[0, 1], [0, 0]])
Z = s.diag(1, -1)
J1, J2 = tensor(e, s.eye(2)), tensor(Z, e)
Pfull = tensor(Z, Z)
embed = s.zeros(4, 3)
embed[1:4, :] = I
rp4, rm4 = embed * rp * embed.T, embed * rm * embed.T
eq(embed.T * Pfull * embed, pi)
eq(J1 * J2 + J2 * J1, s.zeros(4))
eq(J1 * J2.T + J2.T * J1, s.zeros(4))
for j, jump in enumerate((J1, J2)):
    eq(jump * jump.T + jump.T * jump, s.eye(4))
    eq(Pfull * jump * Pfull, -jump)
    compressed = s.zeros(3)
    compressed[j, 2] = 1 if j == 0 else -1
    eq(embed.T * jump * embed, compressed)
    for X in (s.eye(4), jump, jump.T, jump.T * jump):
        eq(s.trace(rp4 * X), s.trace(rm4 * X))


def marginal(rho, keep):
    return s.Matrix(2, 2, lambda i, j: sum(
        rho[2*i+k, 2*j+k] if keep == 0 else rho[2*k+i, 2*k+j]
        for k in range(2)))


for keep in (0, 1):
    eq(marginal(rp4, keep), marginal(rm4, keep))
    eq(marginal(rp4, keep), s.Matrix([[R(1, 3), R(1, 6)], [R(1, 6), R(2, 3)]]))
eq(s.trace(rp4 * J1), R(1, 6))
eq(s.trace(rp4 * J2), -R(1, 6))

# Exact spectral weights of the moment, with support powers at both ends.
eq(s.trace(V * PA), R(8, 9))
eq(s.trace(PB * PA), R(10, 9))
eq(s.trace(rp * PA), R(7, 9))
eq(s.trace(rp * PB), R(1, 3))
eq(s.trace(I * rm), 1)
eq(s.trace((embed * I * embed.T) * rm4), 1)
yes(4**16 < 3**21)

eq(w.T * a, s.zeros(1))
eq(w.T * b, s.zeros(1))
eq((a.T * b)[0], -R(1, 3))
for vector in (w, a, b):
    eq((vector.T * vector)[0], 1)
eq(PA, w*w.T + a*a.T)
eq(PB, w*w.T + b*b.T)
eq(pi*w, -w)
eq(pi*a, -b)
eq(pi*b, -a)
eq(rp*w, w/6)
eq((a.T*rp*a)[0], R(11, 18))
eq((b.T*rp*b)[0], R(1, 6))
eq((a.T*rp*b)[0], -R(1, 18))

# In each nonempty tensor sector the two-vector Gram eigenvalues are
# 1 +/- 3**(-k). Check the exact uniform lower bound, including its sharpness.
z = s.Symbol('z')
for k in range(1, 33):
    c = (-R(1, 3))**k
    gram = s.Matrix([[1, c], [c, 1]])
    eq(gram.charpoly(z).as_expr(), (z - 1)**2 - R(1, 9)**k)
    yes(1 - abs(c) >= R(2, 3))
eq(1 - R(1, 3), R(2, 3))


def exact_risk(n):
    mass = R(1, 6)**n
    for k in range(1, n + 1):
        mass += comb(n, k) * R(1, 6)**(n-k) * (
            R(11, 18)**k + R(1, 6)**k - 2*R(1, 54)**k
        ) / (1 - R(1, 9)**k)
    return mass / 2


def classical_overlap(n):
    # Spectral-overlap lower bound for every unrestricted binary effect.
    return sum(comb(n, k)*R(8, 9)**k*R(10, 9)**(n-k)*min(
        R(2, 3)**k*R(1, 6)**(n-k), R(1, 2)**n
    ) for k in range(n+1))


direct = []
# Construct the union projection independently from a full-column-rank
# rational basis. These are exact standard-basis matrices, not risk formulas.
ra = s.Matrix.hstack(s.Matrix([1, -1, 0]), s.Matrix([1, 1, 2]))
rb = s.Matrix.hstack(s.Matrix([1, -1, 0]), s.Matrix([1, 1, -2]))
for n in range(1, 4):
    UA, UB = power_tensor(ra, n), power_tensor(rb, n)
    C = UA.row_join(UB[:, 1:])  # remove just the duplicate all-w column
    Q = C * (C.T*C).inv() * C.T
    An, Bn = power_tensor(PA, n), power_tensor(PB, n)
    Pn = power_tensor(pi, n)
    rpn, rmn = power_tensor(rp, n), power_tensor(rm, n)
    In = s.eye(3**n)
    eq(Q.T, Q)
    eq(Q*Q, Q)
    eq(Q*An, An)
    eq(Q*Bn, Bn)
    eq(Q*Pn, Pn*Q)
    eq(s.trace(Q), 2**(n+1)-1)
    domination = R(3, 2)*(An+Bn)-Q
    expected = (z-2)*z**(3**n-(2**(n+1)-1))
    for k in range(1, n+1):
        low = R(1, 2)-R(3, 2)*R(1, 3)**k
        high = R(1, 2)+R(3, 2)*R(1, 3)**k
        expected *= ((z-low)*(z-high))**comb(n, k)
    eq(domination.charpoly(z).as_expr(), s.expand(expected))
    eq(s.trace(rmn*(In-Q)), 0)
    risk = s.trace(rpn*Q)/2
    eq(risk, exact_risk(n))
    yes(risk <= R(3, 4)*(R(7, 9)**n+R(1, 3)**n))
    eq(s.trace(rpn*An), R(7, 9)**n)
    eq(s.trace(rpn*Bn), R(1, 3)**n)
    if n <= 2:
        En = power_tensor(embed, n)
        Qfull = En*Q*En.T
        Pnfull = power_tensor(Pfull, n)
        eq(Qfull*Pnfull, Pnfull*Qfull)
        # The complement includes every tensor containing a vacuum copy.
        eq(Qfull*(s.eye(4**n)-En*En.T), s.zeros(4**n))
        eq(s.trace(power_tensor(rm4, n)*(s.eye(4**n)-Qfull)), 0)
    direct.append({'copies': n, 'rank_Q': str(s.trace(Q)), 'risk': str(risk)})

finite = []
for n in range(1, 41):
    risk = exact_risk(n)
    bound = R(3, 4)*(R(7, 9)**n+R(1, 3)**n)
    overlap = classical_overlap(n)
    yes(0 < overlap/4 <= risk <= bound)
    # Exact tilted-binomial representation; handles every zero eigenvalue.
    tilted = R(7, 9)**n * sum(comb(n,k)*R(16,21)**k*R(5,21)**(n-k)*min(
        1, R(3**n, 4**k)
    ) for k in range(n+1))
    eq(overlap, tilted)
    if n <= 8:
        finite.append({'copies': n, 'risk': str(risk), 'upper_bound': str(bound),
                       'unrestricted_lower_bound': str(overlap/4)})
eq(exact_risk(1), R(1, 2))
eq(exact_risk(2), R(16, 45))
eq(exact_risk(3), R(4177, 16380))

# Single-copy twirling changes the preparation model. It is not total
# twirling after forming a tensor power, and has a different exponent.
tp, tm = (rp+pi*rp*pi)/2, (rm+pi*rm*pi)/2
eq(tp*tm, tm*tp)
U = s.Matrix.hstack(s.Matrix([1,1,0])/s.sqrt(2), w, s.Matrix([0,0,1]))
eq(U.T*tp*U, s.diag(R(1,2), R(1,6), R(1,3)))
eq(U.T*tm*U, s.diag(R(1,6), R(1,2), R(1,3)))
yes(not ((power_tensor(rp,2)+power_tensor(pi*rp*pi,2))/2-power_tensor(tp,2)).is_zero_matrix)
yes(s.sqrt(3)/3 + R(1,3) > R(7,9))

target = Path(__file__).resolve().parent.parent/'marginal-collective-testing.txt'
import os
import subprocess

source_ref = ("35bb2b06a3847e1a424a004c90520fb8bb20ddb7:"
              "docs/develop/theory/ContextualSpacetimeQuantum/"
              "WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md")
repository = Path(os.environ.get("WU_THEORY_REPO", Path(__file__).resolve().parent))
source = subprocess.check_output(
    ["git", "--no-optional-locks", "show", source_ref],
    cwd=repository,
    env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_OPTIONAL_LOCKS": "0"},
)
print(json.dumps({
    'status': 'PASS', 'exact_assertions': checks,
    'target_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
    'local_theory_source_sha256': hashlib.sha256(source).hexdigest(),
    'moment': '(4/9)*(4/3)^s+(5/9)*(1/3)^s',
    'minimum_moment': '7/9', 'minimizer': 's=1 (support endpoint)',
    'optimal_total_parity_exponent': 'log(9/7)',
    'endpoint_integer_gap_3pow21_minus_4pow16': 3**21-4**16,
    'direct_projection_checks': direct,
    'finite_risks': finite,
    'all_N_proof': 'See review.txt; finite replay supplements the tensor-sector proof.'
}, indent=2, sort_keys=True))
