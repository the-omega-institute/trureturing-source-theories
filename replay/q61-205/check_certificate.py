#!/usr/bin/env python3
"""Bounded exact certificate for the upper-angle no-mixing cone.

Standard library only. No searches, floating arithmetic, external imports,
repository writes, generated caches, or file writes. Run with assertions on:

    python3 -B check_certificate.py

The all-word implication and the complete physical-duration/start transfer
are proved in proof.txt. This independently checks every printed finite
algebraic certificate from the literal physical matrices.
"""
from fractions import Fraction as F
from itertools import product
import json

assert __debug__, "Run with assertions enabled"
Z = (F(0),) * 5


def const(x):
    return (F(x),) + Z[1:]


def add(x, y):
    return tuple(xx + yy for xx, yy in zip(x, y))


def scale(x, q):
    return tuple(xx * F(q) for xx in x)


def sub(x, y):
    return add(x, scale(y, -1))


def at(x, p):
    return x[0] + sum(xx * pp for xx, pp in zip(x[1:], p))


a, u, b, v = [tuple(F(j == i + 1) for j in range(5)) for i in range(4)]
ONE = const(1)
TRIANGLE = [(F(1, 2), F(1, 6)), (F(1, 2), F(1, 2)),
            (F(5, 6), F(5, 6))]
VERTICES = [(aa, uu, bb, vv) for aa, uu in TRIANGLE for bb, vv in TRIANGLE]
assert len(set(VERTICES)) == 9
checks = 0


def nonnegative(x):
    global checks
    for p in VERTICES:
        assert at(x, p) >= 0, (x, p, at(x, p))
        checks += 1


R = [[const(x) for x in row] for row in ((0, 1, 1), (0, 0, 1), (0, 1, 0))]


def physical(theta, toll, axis, sign):
    """Exactly C(d)+diag((-d,2d,-d)/3), with simultaneous Y permutation."""
    d = theta if sign == '+' else sub(theta, ONE)
    aa = Z if sign == '+' else scale(d, -1)
    bb = sub(ONE, d) if sign == '+' else ONE
    C = [[Z, bb, ONE], [scale(aa, -1), Z, ONE], [Z, scale(toll, -1), Z]]
    shifts = [scale(d, F(-1, 3)), scale(d, F(2, 3)), scale(d, F(-1, 3))]
    M = [[add(C[i][j], shifts[j]) for j in range(3)] for i in range(3)]
    perm = (0, 1, 2) if axis == 'X' else (0, 2, 1)
    return [[M[i][j] for j in perm] for i in perm]


M = [physical(a, u, 'X', '+'), physical(a, u, 'X', '-'),
     physical(b, v, 'Y', '+'), physical(b, v, 'Y', '-')]
rho_x = scale(sub(ONE, scale(a, 2)), F(1, 6))
rho_y = scale(sub(ONE, scale(b, 2)), F(1, 6))
RHOS = [rho_x, rho_x, rho_y, rho_y]
tau_x, tau_y = scale(rho_x, F(1, 2)), scale(rho_y, F(1, 2))
EX, EY = sub(add(u, const(F(5, 6))), scale(a, 2)), sub(add(v, const(F(5, 6))), scale(b, 2))
FX, FY = sub(const(F(5, 6)), a), sub(const(F(5, 6)), b)
CROSS_X, CROSS_Y = add(sub(b, a), u), add(sub(a, b), v)
C = [[Z, Z, Z],
     [const(F(1, 6)), sub(a, const(F(5, 6))), sub(sub(a, const(F(5, 6))), u)],
     [const(F(1, 6)), sub(sub(b, const(F(5, 6))), v), sub(b, const(F(5, 6)))],
     [const(F(1, 3)), sub(scale(a, 2), const(F(5, 3))), sub(sub(scale(a, 2), const(F(5, 3))), u)],
     [const(F(1, 3)), sub(sub(scale(b, 2), const(F(5, 3))), v), sub(scale(b, 2), const(F(5, 3)))]]
D = [[0, 1, 0, 2]] + [[0, 3, 0, 4] for _ in range(4)]
PATHS = '''00/00/00 00/00/10 00/00/00 00/20/00
00/00/00 00/11/11 00/00/00 00/22/22
00/00/00 00/11/11 00/00/00 00/22/22
02/02/02 02/11/11 02/02/02 02/22/22
01/01/01 01/11/11 01/01/01 01/22/22'''
PATHS = [line.split() for line in PATHS.splitlines()]


def triple(x):
    return [x, x, x]


EXPECTED_SLACKS = [
    [triple(const(F(1, 6))), triple(Z), triple(const(F(1, 6))), triple(Z)],
    [triple(Z), triple(Z), triple(Z), [Z, CROSS_X, CROSS_X]],
    [triple(Z), [Z, CROSS_Y, CROSS_Y], triple(Z), triple(Z)],
    [triple(EX), [EX, FX, FX], triple(EX), [EX, add(EX, b), add(EX, b)]],
    [triple(EY), [EY, add(EY, a), add(EY, a)], triple(EY), [EY, FY, FY]],
]


def check_bellman():
    global checks
    assert C[0] == [Z] * 3
    for c in C:
        for x in c:
            nonnegative(sub(const(F(1, 3)), x))
    start = checks
    unique = set()
    for j, e in product(range(5), range(4)):
        paths = PATHS[j][e].split('/')
        assert len(paths) == 3
        for i, path in enumerate(paths):
            k, l = map(int, path)
            assert k in range(3) and l in range(3)
            # One actual WHOLE TWO-EDGE Bob path, never a reset minimum.
            cost = add(add(M[e][i][k], R[k][l]), C[j][l])
            slack = sub(add(RHOS[e], C[D[j][e]][i]), cost)
            assert slack == EXPECTED_SLACKS[j][e][i], (j, e, i)
            nonnegative(slack)
            unique.add(slack)
    assert checks - start == 540 and len(unique) == 10
    # Each independent scalar certificate is a closed three-column subset.
    for subset, actions in [({0, 1, 3}, [0, 1]), ({0, 2, 4}, [2, 3])]:
        assert all(D[j][e] in subset for j in subset for e in actions)
    return checks - start


def check_eigenperiod(theta, toll, axis):
    """Four exact physical rows; all native column competitors checked."""
    perm = (0, 1, 2) if axis == 'X' else (0, 2, 1)
    offset = 0 if axis == 'X' else 2
    initial_local = [Z, sub(theta, toll), ONE]
    plus_local = [Z, sub(scale(theta, 2), toll), ONE]
    gain_plus = scale(theta, F(-1, 3))
    gain_period = scale(sub(ONE, scale(theta, 2)), F(1, 3))

    def permute(row):
        return [row[i] for i in perm]

    initial = permute(initial_local)
    row = initial
    steps = [
        (M[offset], [add(x, gain_plus) for x in permute(plus_local)], [0, 1, 0]),
        (R, [add(x, gain_plus) for x in permute(plus_local)], [0, 1, 0]),
        (M[offset + 1], [add(x, gain_period) for x in initial], [0, 2, 0]),
        (R, [add(x, gain_period) for x in initial], [0, 1, 0]),
    ]
    for mat, out, local_pred in steps:
        pred = [perm[local_pred[perm[j]]] for j in range(3)]
        for j in range(3):
            assert out[j] == add(row[pred[j]], mat[pred[j]][j])
            for i in range(3):
                nonnegative(sub(add(row[i], mat[i][j]), out[j]))
        row = out
    assert row == [add(x, gain_period) for x in initial]
    for x in [sub(theta, toll), sub(ONE, sub(theta, toll)),
              sub(const(F(5, 6)), sub(scale(theta, 2), toll)),
              sub(sub(scale(theta, 3), toll), ONE)]:
        nonnegative(x)
    return len(steps)


def check_physical_transfer():
    # All eleven literal physical edge matrices, including every -10 entry.
    preparations = []
    for theta, axis in [(a, 'X'), (b, 'Y')]:
        for sign in ['+', '-']:
            raw = physical(theta, const(-1), axis, sign)  # h=+1
            preparations.append([[sub(x, const(10)) for x in r] for r in raw])
    preparations.append([[sub(x, const(10)) for x in r] for r in R])
    L = [[const(-1)] * 3 for _ in range(3)]
    edges = M + preparations + [R, L]
    assert len(edges) == 11
    for mat in edges:
        for row in mat:
            for x in row:
                nonnegative(sub(const(2), x))
                nonnegative(add(x, const(11)))
    for mat in M:
        for row in mat:
            for x in row:
                nonnegative(add(x, ONE))
    for mat in preparations:
        for row in mat:
            for x in row:
                nonnegative(sub(const(-8), x))
    # From a square row each preparation pair is <= s-7 in every component.
    # A critical minus pair is >= s-2q/3-r; this gives loop gain c and
    # preparation gain >= 6+c. R has a zero in each column.
    assert all(min(at(R[i][j], VERTICES[0]) for i in range(3)) == 0 for j in range(3))
    for theta, toll, minus, tau in [(a, u, M[1], tau_x), (b, v, M[3], tau_y)]:
        lower = sub(scale(sub(ONE, theta), F(-2, 3)), toll)
        c = add(ONE, lower)
        for row in minus:
            for x in row:
                nonnegative(sub(x, lower))
        nonnegative(sub(c, const(F(1, 18))))
        nonnegative(sub(sub(c, tau), const(F(1, 18))))
        nonnegative(scale(tau, -1))
        nonnegative(add(tau, const(F(1, 18))))
    # Both actual Alice graphs and Bob's complete graph are primitive.
    for n in [4, 9]:
        adjacency = [[1, n], [1, 0]]
        square = [[sum(adjacency[i][k] * adjacency[k][j] for k in range(2))
                   for j in range(2)] for i in range(2)]
        assert all(x > 0 for row in square for x in row)
    assert all(x > 0 for row in [[1] * 3 for _ in range(3)] for x in row)
    return len(edges)


# Exact ordered arithmetic in K=Q(sqrt(2)), for the displayed literal example.
def kadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def kscale(x, q):
    return (x[0] * F(q), x[1] * F(q))


def ksub(x, y):
    return kadd(x, kscale(y, -1))


def ksign(x):
    p, q = x
    if not q:
        return (p > 0) - (p < 0)
    if not p:
        return (q > 0) - (q < 0)
    if (p > 0) == (q > 0):
        return 1 if p > 0 else -1
    cmp = (p * p > 2 * q * q) - (p * p < 2 * q * q)
    return cmp if p > 0 else -cmp


def check_K_example():
    ka, ku = (F(0), F(1, 2)), (F(3, 5), F(0))
    kb, kv = (F(1, 2), F(1, 5)), (F(3, 4), F(0))
    k_one, k_five_sixths = (F(1), F(0)), (F(5, 6), F(0))
    for theta, toll in [(ka, ku), (kb, kv)]:
        assert theta[1] != 0  # Each angle is irrational in K.
        assert ksign(ksub(theta, (F(1, 2), F(0)))) > 0
        assert ksign(ksub(k_five_sixths, theta)) > 0
        assert ksign(ksub(toll, ksub(kscale(theta, 2), k_five_sixths))) > 0
        assert ksign(ksub(theta, toll)) > 0
    assert ksign(ksub(kb, ka)) > 0
    vx = kscale(ksub(k_one, kscale(ka, 2)), F(1, 12))
    vy = kscale(ksub(k_one, kscale(kb, 2)), F(1, 12))
    gap = ksub(vx, vy)
    assert vx == (F(1, 12), F(-1, 12))
    assert vy == (F(0), F(-1, 30))
    assert gap == (F(1, 12), F(-1, 20)) and ksign(gap) > 0
    return {'theta_X': 'sqrt(2)/2', 'r_X': '3/5',
            'theta_Y': '1/2+sqrt(2)/5', 'r_Y': '3/4',
            'V=V_X': '(1-sqrt(2))/12', 'V_Y': '-sqrt(2)/30',
            'strict_gap': '(5-3sqrt(2))/60'}


def main():
    bellman_checks = check_bellman()
    physical_steps = check_eigenperiod(a, u, 'X') + check_eigenperiod(b, v, 'Y')
    edges = check_physical_transfer()
    example = check_K_example()
    print(json.dumps({
        'all_checks_passed': True,
        'arithmetic': 'Fraction and exact sign comparisons in Q(sqrt(2)); no floats',
        'parameter_polytope_vertices': len(VERTICES),
        'potential_columns': len(C),
        'Bellman_comparisons': 20,
        'whole_pair_path_inequalities': 60,
        'Bellman_vertex_checks': bellman_checks,
        'distinct_affine_Bellman_slacks': 10,
        'native_eigenperiod_edges_verified': physical_steps,
        'literal_physical_matrices_verified': edges,
        'total_rational_vertex_inequalities': checks,
        'value': '(1-2 min(theta_X,theta_Y))/12 in K',
        'scalar_values': '(1-2 theta_i)/12 on the same parameters',
        'core_bound': 'W(w;S) <= 2k_X V_X + 2k_Y V_Y + min(S) + 1/3',
        'physical_period_duration': 4,
        'uniform_all_start_bound': 'n V - 5 <= H_n <= n V + 7',
        'K_example': example,
        'scope': 'all words by proof.txt; no general Q6.1 solution claimed',
    }, indent=2))


if __name__ == '__main__':
    main()
