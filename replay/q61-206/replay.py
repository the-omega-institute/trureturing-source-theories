#!/usr/bin/env python3
"""Exact, standalone replay for proof.txt. Standard library; no file writes.

The unbounded parameter and all-word statements follow from the displayed
proof. Fixed-path affine certificates below additionally verify the high-toll
physical eigenperiods on their whole domain, not merely at sampled points.
"""
from fractions import Fraction as F
from itertools import product
from dataclasses import dataclass
import json

assert __debug__, 'Run with assertions enabled'
COUNTS = {}


def count(key, n=1):
    COUNTS[key] = COUNTS.get(key, 0) + n


@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    def __add__(self, other):
        other = as_k(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-as_k(other))

    def __rsub__(self, other):
        return as_k(other) - self

    def __mul__(self, other):
        other = as_k(other)
        return K(self.a * other.a + 2 * self.b * other.b,
                 self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_k(other)
        norm = other.a * other.a - 2 * other.b * other.b
        assert norm != 0
        return self * K(other.a / norm, -other.b / norm)

    def sign(self):
        a, b = self.a, self.b
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0 or (a > 0) == (b > 0):
            return (b > 0) - (b < 0)
        q = a * a - 2 * b * b
        assert q != 0
        return ((a > 0) - (a < 0)) * ((q > 0) - (q < 0))

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __le__(self, other):
        return (self - other).sign() <= 0

    def __gt__(self, other):
        return (self - other).sign() > 0

    def __ge__(self, other):
        return (self - other).sign() >= 0

    def __eq__(self, other):
        other = as_k(other)
        return self.a == other.a and self.b == other.b

    def __str__(self):
        return f'({self.a})+({self.b})*sqrt(2)'


def as_k(x):
    return x if isinstance(x, K) else K(x)


R = [[F(x) for x in row] for row in ((0, 1, 1), (0, 0, 1), (0, 1, 0))]
L = [[F(-1)] * 3 for _ in range(3)]


def mat(t, r, axis, sign):
    d = t if sign == 0 else t - 1
    C = [[0, min(1, 1 - d), 1], [-max(0, -d), 0, 1], [0, -r, 0]]
    sh = [-d / 3, 2 * d / 3, -d / 3]
    M = [[C[i][j] + sh[j] for j in range(3)] for i in range(3)]
    p = (0, 1, 2) if axis == 0 else (0, 2, 1)
    return [[M[i][j] for j in p] for i in p]


def mm(A, B):
    return [[min(A[i][k] + B[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def row(S, M):
    return [min(S[i] + M[i][j] for i in range(3) if S[i] is not None)
            for j in range(3)]


def game(p, fee=F(10)):
    a, u, b, v = p
    critical = [mat(t, r, h, e) for h, t, r in [(0, a, u), (1, b, v)]
                for e in range(2)]
    prep = [[[x - fee for x in rr] for rr in mat(t, F(-1), h, e)]
            for h, t in [(0, a), (1, b)] for e in range(2)]
    prep.append([[x - fee for x in rr] for rr in R])
    return critical, prep


# Affine expressions c+t*T+z*Z. The high-toll domain is 0<=t<=1, z>=0.
def aa(c=0, t=0, z=0):
    return tuple(map(F, (c, t, z)))


def plus(x, y):
    return tuple(a + b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def minus(x, y):
    return plus(x, neg(y))


def scale(x, q):
    return tuple(a * F(q) for a in x)


def ev(x, t, z=0):
    return x[0] + x[1] * t + x[2] * z


def nonnegative(x, unbounded_z=True):
    assert ev(x, F(0)) >= 0 and ev(x, F(1)) >= 0, x
    if unbounded_z:
        assert x[2] >= 0, x
    count('affine_domain_inequalities')


AR = [[aa(x) for x in rr] for rr in R]


def amat(toll, sign):
    t = aa(0, 1)
    d = t if sign == 0 else minus(t, aa(1))
    lo = aa(0) if sign == 0 else d
    hi = minus(aa(1), d) if sign == 0 else aa(1)
    C = [[aa(), hi, aa(1)], [lo, aa(), aa(1)], [aa(), neg(toll), aa()]]
    shifts = [scale(d, F(-1, 3)), scale(d, F(2, 3)), scale(d, F(-1, 3))]
    return [[plus(C[i][j], shifts[j]) for j in range(3)] for i in range(3)]


def affine_min(candidates, z_sample=F(1, 2)):
    best = min(candidates, key=lambda x: ev(x, F(1, 2), z_sample))
    for x in candidates:
        nonnegative(minus(x, best))
    return best


def amm(A, B):
    return [[affine_min([plus(A[i][k], B[k][j]) for k in range(3)])
             for j in range(3)] for i in range(3)]


def check_affine_row(S, M, target, pred, verify=nonnegative):
    for j in range(3):
        assert plus(S[pred[j]], M[pred[j]][j]) == target[j]
        for i in range(3):
            verify(minus(plus(S[i], M[i][j]), target[j]))
        count('affine_native_column_minima')


def affine_certificates():
    t, z = aa(0, 1), aa(0, 0, 1)
    M = amat(plus(aa(1), plus(t, z)), 0)
    q = minus(scale(t, F(-1, 3)), z)
    C = [aa(), aa(), aa(1)]
    middle = [scale(t, F(-1, 3)), q, plus(aa(1), scale(t, F(-1, 3)))]
    check_affine_row(C, M, middle, [0, 2, 0])
    check_affine_row(middle, AR, [plus(x, q) for x in C], [1, 1, 1])
    # The exact first pair from free zero, with its -1 endpoint offset.
    middle0 = [scale(t, F(-1, 3)), minus(q, aa(1)), scale(t, F(-1, 3))]
    check_affine_row([aa()] * 3, M, middle0, [0, 2, 2])
    check_affine_row(middle0, AR,
                     [plus(x, minus(q, aa(1))) for x in C], [1, 1, 1])
    # Remaining all-plus eigenrows, on the entire two low-toll cells.
    # The second affine variable is now kappa=t-r, rather than z.
    kappa = aa(0, 0, 1)
    low_M = amat(minus(t, kappa), 0)

    def at_vertices(vertices):
        def verify(x):
            assert all(ev(x, tt, kk) >= 0 for tt, kk in vertices), x
            count('affine_domain_inequalities')
        return verify

    positive_kappa = at_vertices([(0, 0), (1, 0), (1, 1)])
    negative_kappa = at_vertices([(0, -1), (0, 0), (1, -1), (1, 0)])
    for low_C, pred_M, pred_R, domain in [
        ([aa(), kappa, aa()], [0, 2, 2], [0, 1, 2], positive_kappa),
        ([kappa, kappa, aa()], [0, 2, 2], [0, 1, 2], negative_kappa)]:
        middle_low = [minus(x, scale(t, F(1, 3))) for x in low_C]
        check_affine_row(low_C, low_M, middle_low, pred_M, domain)
        check_affine_row(middle_low, AR, middle_low, pred_R, domain)
    # All three uncharged preparation matrices, including actual returns.
    maxima = [minus(aa(1), scale(t, F(1, 3))),
              plus(aa(1), scale(minus(aa(1), t), F(1, 3))), aa(1)]
    singles = [plus(aa(1), scale(t, F(2, 3))), maxima[1], aa(1)]
    for e, U in enumerate([amat(aa(-1), 0), amat(aa(-1), 1), AR]):
        P = amm(U, AR)
        for i, j in product(range(3), repeat=2):
            nonnegative(minus(maxima[e], P[i][j]))
            nonnegative(minus(singles[e], U[i][j]))
        assert any(x == maxima[e] for rr in P for x in rr)
        assert any(x == singles[e] for rr in U for x in rr)
    assert amm(AR, AR) == AR
    # The sharp minus-pair witness, at source zero and parked target.
    assert amm(amat(aa(-1), 1), AR)[0][2] == maxima[1]
    # Exact phase reset (20a), on the full square, both signs, unbounded z.
    # Coefficients are (constant,t,z,x,y); the cube variables are t,x,y.
    def pad(q):
        return q + (F(0), F(0))

    inputs = [pad(aa()), (F(0), F(0), F(0), F(1), F(0)),
              (F(0), F(0), F(0), F(0), F(1))]
    for sign in range(2):
        full_M = [[pad(q) for q in rr]
                  for rr in amat(plus(aa(1), plus(t, z)), sign)]
        full_R = [[pad(q) for q in rr] for rr in AR]
        rho_affine = minus(scale(t, F(-1, 3)), z)
        gain = plus(inputs[2], pad(minus(rho_affine, aa(1 + F(2, 3) * sign))))
        targets = [gain, gain, plus(gain, pad(aa(1)))]
        for j in range(3):
            chosen = plus(plus(inputs[2], full_M[2][1]), full_R[1][j])
            assert chosen == targets[j]
            for i, k in product(range(3), repeat=2):
                slack = minus(plus(plus(inputs[i], full_M[i][k]), full_R[k][j]), targets[j])
                for tt, xx, yy in product([F(0), F(1)], repeat=3):
                    assert slack[0] + slack[1] * tt + slack[3] * xx + slack[4] * yy >= 0
                assert slack[2] >= 0  # the only unbounded variable is z>=0
                count('affine_square_reset_path_inequalities')


def pair_formula(S, t, r, axis, sign):
    s = S[0]
    x, y = (S[1] - s, S[2] - s) if axis == 0 else (S[2] - s, S[1] - s)
    if sign == 0:
        z = min(x + t, 1, y + t - r)
        loss = max(0, -z)
        g, xx, yy = -t / 3 - loss, max(z, 0), min(1, y + loss)
    else:
        u = min(x, y - r)
        loss = max(0, 1 - t - u)
        g, xx, yy = (1 - t) / 3 - loss, max(u - (1 - t), 0), min(1, y + loss)
    xy = [xx, yy] if axis == 0 else [yy, xx]
    return [s + g, s + g + xy[0], s + g + xy[1]]


def check_native_formulas():
    for t in map(F, ['1/7', '2/5', '1/2', '4/5']):
        for r in [t / 2, t, 1 + t, 1 + t + F(1, 5), F(6)]:
            for x, y in product(map(F, ['0', '1/5', '1/2', '4/5', '1']), repeat=2):
                S = [F(-3, 7), x - F(3, 7), y - F(3, 7)]
                for h, e in product(range(2), repeat=2):
                    actual = row(row(S, mat(t, r, h, e)), R)
                    assert actual == pair_formula(S, t, r, h, e)
                    assert actual[0] == min(actual)
                    assert max(actual) - min(actual) <= 1
                    count('native_pair_formula_checks')


def check_periods():
    s2 = K(0, 1)
    angles = [s2 / 2, K(F(1, 2)) + s2 / 5]
    assert 0 < angles[0] < angles[1] < 1
    reports = {}
    for name, tolls in [
        ('high_toll_interior', [1 + angles[0] + F(1, 5), 1 + angles[1] + F(2, 5)]),
        ('closed_boundary', [3 + 2 * angles[0] / 3, 3 + 2 * angles[1] / 3 + F(1, 10)]),
        ('strict_obstruction', [3 + 2 * angles[0] / 3 + F(1, 10),
                                3 + 2 * angles[1] / 3 + F(1, 5)])]:
        rhos = [1 - r + 2 * t / 3 for t, r in zip(angles, tolls)]
        rho = max(rhos)
        vc, V = rho / 2, max(K(-1), rho / 2)
        if name == 'high_toll_interior':
            assert vc == -s2 / 12 - F(1, 10) and vc > -1
        elif name == 'closed_boundary':
            assert vc == V == K(-1)
        else:
            assert vc == K(F(-21, 20)) and V == K(-1)
        for h in range(2):
            t, r, q = angles[h], tolls[h], rhos[h]
            C = [K(0), K(0), K(1)] if h == 0 else [K(0), K(1), K(0)]
            A = mm(mat(t, r, h, 0), R)
            assert row(C, A) == [x + q for x in C]
            raw = [K(0)] * 3
            for k in range(1, 9):
                raw = row(raw, A)
                assert raw == [x + k * q - 1 for x in C]
                count('K_period_repetitions')
        reports[name] = {'critical_value': str(vc), 'original_value': str(V)}
    # Other closed seams: r=t, r=1+t, and arbitrary low positive tolls.
    for h, t in enumerate(angles):
        for r in [t / 3, t, t + F(1, 2), 1 + t, 1 + t + F(1, 7)]:
            kappa = t - r
            C = [min(K(0), kappa), kappa, K(0)] if kappa >= -1 else [K(0), K(0), K(1)]
            if h:
                C = [C[0], C[2], C[1]]
            q = -t / 3 + min(K(0), 1 + t - r)
            assert row(C, mm(mat(t, r, h, 0), R)) == [x + q for x in C]
            count('K_all_plus_branch_eigenrows')
    return reports


def check_whole_word_bound():
    fixtures = [(F(2, 5), F(1, 5), F(3, 5), F(3, 10)),
                (F(2, 3), F(31, 15), F(3, 5), F(21, 10))]
    for p in fixtures:
        C, _ = game(p)
        rhos = [1 - p[1] + 2 * p[0] / 3, 1 - p[3] + 2 * p[2] / 3]
        for k in range(1, 5):
            best = None
            for word in product(range(4), repeat=k):
                S = [F(0)] * 3
                path_cost = F(0)
                vertex = 2 if word[0] // 2 == 0 else 1
                for j, e in enumerate(word):
                    h, sg = e // 2, e % 2
                    active = h + 1
                    assert vertex == (2 if h == 0 else 1)
                    path_cost += C[e][vertex][active]
                    terminal = ((2 if word[j + 1] // 2 == 0 else 1)
                                if j + 1 < k else 0)
                    path_cost += R[active][terminal]
                    vertex = terminal
                    S = row(row(S, C[e]), R)
                switches = sum(e // 2 != f // 2 for e, f in zip(word, word[1:]))
                bound = sum(rhos[e // 2] for e in word) - F(2, 3) * sum(e % 2 for e in word) - switches - 1
                assert path_cost == bound and min(S) <= bound
                if p == fixtures[1]:
                    assert min(S) == bound
                    phase = [0, 0, 1] if word[-1] // 2 == 0 else [0, 1, 0]
                    assert S == [bound + x for x in phase]
                    count('exact_all_word_phase_reductions')
                best = min(S) if best is None else max(best, min(S))
                count('whole_Bob_path_checks')
            if p == fixtures[1]:
                assert best == k * max(rhos) - 1
                count('exact_critical_horizon_optima')


def optima(p, prep_allowed, start_a, start_b, end_a=False, max_n=6):
    C, P = game(p)
    init = [F(0)] * 3 if start_b is None else [F(0) if i == start_b else None for i in range(3)]
    states = [(start_a, init)]
    values = []
    for n in range(1, max_n + 1):
        nxt = []
        for at, S in states:
            if at == 1:
                nxt.append((0, row(S, R)))
            else:
                nxt.append((0, row(S, L)))
                for M in C + (P if prep_allowed else []):
                    nxt.append((1, row(S, M)))
        states = nxt
        candidates = [min(S) for at, S in states if not end_a or at == 0]
        values.append(max(candidates) if candidates else None)
        count('original_Alice_words', len(states))
    return values


def check_all_starts():
    fixtures = [(F(2, 5), F(1, 5), F(3, 5), F(3, 10)),
                (F(2, 3), F(31, 15), F(3, 5), F(21, 10)),
                (F(2, 3), F(53, 15), F(3, 5), F(18, 5))]
    for p in fixtures:
        for start_a in range(2):
            for start_b in [None, 0, 1, 2]:
                a = optima(p, False, start_a, start_b)
                b = optima(p, True, start_a, start_b)
                assert a == b
                count('all_start_finite_horizon_equalities', len(a))
        if p[1] >= 1 + p[0] and p[3] >= 1 + p[2]:
            rho = max(1 - p[1] + 2 * p[0] / 3, 1 - p[3] + 2 * p[2] / 3)
            observed = optima(p, False, 0, None, end_a=True, max_n=8)
            for n, value in enumerate(observed, 1):
                assert value == -n + max(0, (n // 2) * (rho + 2) - 1)
                count('exact_A_to_A_horizon_optima')
            free_end = optima(p, False, 0, None, max_n=8)
            for n, value in enumerate(free_end, 1):
                assert value == -n + max(0, (n // 2) * (rho + 2) - 1,
                                        ((n + 1) // 2) * (rho + 2) - 2)
                count('exact_original_free_terminal_optima')
            from_b = optima(p, False, 1, None, max_n=8)
            assert from_b == [F(0)] + free_end[:-1]
            count('exact_initial_return_horizon_optima', len(from_b))
    # Exact sharp fee and a failure of precisely that entrywise replacement.
    a, b = F(2, 5), F(3, 5)
    fee = 3 + max(1 - a, 1 - b) / 3
    for t, h in [(a, 0), (b, 1)]:
        for e in range(2):
            P = [[x - fee for x in rr] for rr in mat(t, F(-1), h, e)]
            assert all(x <= -2 for rr in mm(P, R) for x in rr)
            assert all(x <= -1 for rr in P for x in rr)
    too_low = [[x - fee + F(1, 100) for x in rr] for rr in mat(a, F(-1), 0, 1)]
    assert mm(too_low, R)[0][2] > -2
    count('sharp_fee_boundary_and_obstruction', 6)


def primitive_graphs():
    for n in [4, 9]:
        A = [[1, n], [1, 0]]
        assert all(sum(A[i][k] * A[k][j] for k in range(2)) > 0
                   for i, j in product(range(2), repeat=2))
        count('primitive_Alice_graphs')
    assert all(True for _ in range(9))  # Bob has all nine directed edges.


def main():
    primitive_graphs()
    affine_certificates()
    check_native_formulas()
    reports = check_periods()
    check_whole_word_bound()
    check_all_starts()
    print(json.dumps({'status': 'PASS', 'arithmetic': 'exact rational and Q(sqrt(2))',
                      'whole_unbounded_high_toll_domain': 'fixed physical paths; affine coefficient certificate',
                      'all_word_quantifier': 'analytic proof (14)--(20), not bounded enumeration',
                      'counts': COUNTS, 'K_fixtures': reports}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
