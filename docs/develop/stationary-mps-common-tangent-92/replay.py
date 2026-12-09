#!/usr/bin/env python3
"""Exact physical Laurent-column syzygies; standard library only.

The ring basis is (1, i, sqrt(3), i sqrt(3)).  We scale each actual
transition by 1800, so delta=0,1/2,1 has integral coefficients.
No sampled angles, floating point, or repository mutations are used.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
I = (0, 1, 0, 0)
OMEGA = (F(-1, 2), 0, 0, F(1, 2))

def add(x, y):
    return tuple(a + b for a, b in zip(x, y))

def scale(x, c):
    return tuple(c * a for a in x)

def mul(x, y):
    out = [0] * 4
    for a, xa in enumerate(x):
        for b, yb in enumerate(y):
            ai, ar = a & 1, a >> 1
            bi, br = b & 1, b >> 1
            c = (-1 if ai and bi else 1) * (3 if ar and br else 1)
            out[(ai ^ bi) + 2 * (ar ^ br)] += c * xa * yb
    return tuple(out)

WP = [ONE, OMEGA, mul(OMEGA, OMEGA)]

def edge_polynomial(delta, sigma, i, j):
    lam, kap = 1 + delta, sigma * (1 - delta)
    skew = 0 if i == j else (1 if (i - j) % 3 == 1 else -1)
    return {
        1: scale(WP[(i + j) % 3], 4 * lam),
        0: (616 if i == j else 592, 0, 4 * kap * skew, 0),
        -1: scale(WP[(-i - j) % 3], 4 * lam),
    }

def poly_mul(p, q):
    out = defaultdict(lambda: ZERO)
    for k, a in p.items():
        for l, b in q.items():
            out[k + l] = add(out[k + l], mul(a, b))
    return dict(out)

def row(m, delta, sigma):
    p = {0: ONE}
    for e, count in enumerate(m):
        i, j = divmod(e, 3)
        q = edge_polynomial(delta, sigma, i, j)
        for _ in range(count):
            p = poly_mul(p, q)
    return p

def count_paths(length, start, end):
    states = {(start, (0,) * 9): 1}
    for _ in range(length):
        nxt = defaultdict(int)
        for (j, n), number in states.items():
            for i in range(3):
                nn = list(n)
                nn[3 * i + j] += 1
                nxt[i, tuple(nn)] += number
        states = nxt
    return Counter({n: v for (i, n), v in states.items() if i == end})

def counts_supply(blocks):
    counts = Counter({(0,) * 9: 1})
    for length, start, end in blocks:
        part = count_paths(length, start, end)
        nxt = Counter()
        for a, va in counts.items():
            for b, vb in part.items():
                nxt[tuple(x + y for x, y in zip(a, b))] += va * vb
        counts = nxt
    return counts

def divergence(n):
    out = [0] * 3
    for e, v in enumerate(n):
        i, j = divmod(e, 3)
        out[i] += v
        out[j] -= v
    return out

def gamma_for(eps, blocks):
    boundary = [0] * 3
    for _, start, end in blocks:
        boundary[end] += 1
        boundary[start] -= 1
    de = divergence(eps)
    return mul(I, tuple(sum(F(boundary[j] - de[j], 2) * WP[j][k]
                            for j in range(3)) for k in range(4)))

def rank_mod(rows, prime=10009):
    # 10009 is prime and both i and sqrt(3) exist modulo it.
    assert all(prime % d for d in range(2, 101))
    ii = next(x for x in range(prime) if x * x % prime == prime - 1)
    rr = next(x for x in range(prime) if x * x % prime == 3)
    def scalar(q):
        q = F(q)
        return q.numerator % prime * pow(q.denominator, -1, prime) % prime
    def ev(x):
        return sum(scalar(a) * b for a, b in zip(x, [1, ii, rr, ii * rr])) % prime
    mat = [[ev(x) for x in row] for row in rows]
    pivot = 0
    for col in range(len(mat[0]) if mat else 0):
        k = next((k for k in range(pivot, len(mat)) if mat[k][col]), None)
        if k is None:
            continue
        mat[pivot], mat[k] = mat[k], mat[pivot]
        inv = pow(mat[pivot][col], -1, prime)
        mat[pivot] = [x * inv % prime for x in mat[pivot]]
        for k in range(pivot + 1, len(mat)):
            c = mat[k][col]
            if c:
                mat[k] = [(x - c * y) % prime for x, y in zip(mat[k], mat[pivot])]
        pivot += 1
        if pivot == len(mat):
            break
    return pivot

def main():
    checks = 0
    details = []
    for delta in [F(0), F(1, 2), F(1)]:
        for sigma in [-1, 1]:
            for j in range(3):
                for row_or_column in [0, 1]:
                    sums = {k: ZERO for k in [-1, 0, 1]}
                    for i in range(3):
                        a, b = (i, j) if row_or_column == 0 else (j, i)
                        for k, v in edge_polynomial(delta, sigma, a, b).items():
                            sums[k] = add(sums[k], v)
                    assert sums == {-1: ZERO, 0: (1800, 0, 0, 0), 1: ZERO}
                    checks += 1
    for blocks in [[(4, 0, 0)], [(6, 0, 1)], [(8, 0, 0)],
                   [(3, 0, 1), (3, 2, 0)], [(4, 0, 2), (4, 1, 0)]]:
        counts = counts_supply(blocks)
        groups = defaultdict(list)
        for n, multiplicity in counts.items():
            eps = tuple(x % 2 for x in n)
            groups[eps].append((n, multiplicity))
        row_count = 0
        for eps, group in groups.items():
            gamma = gamma_for(eps, blocks)
            for n, multiplicity in group:
                m = tuple((x - e) // 2 for x, e in zip(n, eps))
                d = sum(m)
                if d < 1:
                    continue
                p0 = row(m, F(0), 1)
                top = p0[d]
                # Remove the + orientation's boundary skew term.
                common_next = add(p0[d - 1], scale(mul(gamma, top), -1))
                for delta in [F(0), F(1, 2), F(1)]:
                    for sigma in [-1, 1]:
                        pd = row(m, delta, sigma)
                        lam, kap = 1 + delta, sigma * (1 - delta)
                        assert pd[d] == scale(top, lam ** d)
                        predicted = scale(add(common_next, scale(mul(gamma, top), kap)),
                                          lam ** (d - 1))
                        assert pd[d - 1] == predicted
                        # Reality gives the negative Laurent identities too.
                        conjugate = lambda x: (x[0], -x[1], x[2], -x[3])
                        assert pd[-d] == conjugate(pd[d])
                        checks += 3
                row_count += 1
        assert sum(counts.values()) == 3 ** (sum(x[0] for x in blocks) - len(blocks))
        details.append({'blocks': blocks, 'count_rows': len(counts),
                        'parities': len(groups), 'checked_positive_degree_rows': row_count})

    # Nontrivial independence in an actual parity block, with exact modular
    # rank certifying rank >= 4 over Q(i,sqrt(3)); this is not a rate test.
    blocks = [(8, 0, 0)]
    nrows = [n for n in counts_supply(blocks) if not any(x % 2 for x in n)]
    cols = []
    all0, allh = [], []
    for n in nrows:
        m = tuple(x // 2 for x in n)
        p0, ph = row(m, F(0), 1), row(m, F(1, 2), 1)
        cols.append([p0[4], p0[3], p0[-3], p0[-4]])
        all0.append([p0[k] for k in range(-4, 5)])
        allh.append([ph[k] for k in range(-4, 5)])
    common_rank = rank_mod(cols)
    assert common_rank == 4
    single_ranks = [rank_mod(all0), rank_mod(allh)]
    union_rank = rank_mod([a+b for a,b in zip(all0,allh)])
    assert single_ranks == [9, 9] and union_rank == 14
    # The four analytic common-column syzygies give union rank <= 18-4.
    # Thus these modular lower bounds are also the exact characteristic-zero
    # ranks, and the actual physical single-orientation intersection is 4D.
    # Gauge-invariant directed cycle flux for the same physical matrices.
    # Check symbolically by Laurent-polynomial multiplication.
    cycle_results = []
    for delta in [F(0), F(1, 2), F(1)]:
        q = lambda i, j: edge_polynomial(delta, 1, i, j)
        forward = poly_mul(poly_mul(q(1, 0), q(2, 1)), q(0, 2))
        backward = poly_mul(poly_mul(q(0, 1), q(1, 2)), q(2, 0))
        diff = {k: add(forward.get(k, ZERO), scale(backward.get(k, ZERO), -1))
                for k in set(forward) | set(backward)}
        assert all(v == ZERO for k, v in diff.items() if k)
        assert diff[0] == (0, 0, (1-delta)*(8411136-1536*delta), 0)
        cycle_results.append({'delta': str(delta), 'scaled_cycle_flux': list(map(str, diff[0]))})
        checks += len(diff)

    out = {'status': 'passed', 'arithmetic': 'exact Q(i,sqrt(3)); modular rank lower bound',
           'checks': checks, 'legal_supplies': details,
           'four_independent_common_columns_at_T8': common_rank,
           'T8_exact_one_orientation_ranks': single_ranks + [union_rank],
           'T8_exact_single_orientation_intersection_dimension': 4,
           'modular_embedding': {'prime': 10009, 'i': 3303, 'sqrt3': 3766},
           'constant_directed_cycle_flux': cycle_results,
           'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           'scope': 'Finite exact identities only; no unrestricted rate bound or counterexample.'}
    print(json.dumps(out, indent=2))

if __name__ == '__main__':
    main()
