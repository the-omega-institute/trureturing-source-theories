#!/usr/bin/env python3
"""Independent standard-library exact checks; imports no author implementation."""
from collections import Counter, deque
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import factorial, isqrt, prod
from pathlib import Path
import json
import os
import random
import subprocess

OUT = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/dec11-original-frontiers/continuation-dec12/mps-subblinear-block-fibre-audit')
SOURCE_REPO = '/Users/macstudio/omega/trureturing-source-theories'
PIN = '108d29641ac1d238cd89029acfcb62ea00e6d085'
VOLUME = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_II.md'
AUTHOR = OUT.parent / 'mps-subblinear-block-fibre' / 'proof.txt'
BASE = OUT.parent / 'mps-balanced-filtered-rate' / 'proof.txt'
# Column indexing: entry i*3+j is j -> i. Positive cycle 0 -> 1 -> 2 -> 0.
PAIRS = [(1, 0), (2, 1), (0, 2)]


def margins(n):
    return [sum(n[i*3+j] for i in range(3)) for j in range(3)]


def balanced(n):
    return margins(n) == [sum(n[i*3+j] for j in range(3)) for i in range(3)]


def near_symmetric(n):
    assert balanced(n) and all(x % 2 == 0 for x in n)
    ds = [n[i*3+j] - n[j*3+i] for i, j in PAIRS]
    assert len(set(ds)) == 1
    dp = ds[0] % 4
    assert dp in (0, 2)
    qs = [(n[i*3+j]+n[j*3+i]-dp)//2 for i, j in PAIRS]
    assert all(q % 2 == 0 for q in qs)
    result = list(n)
    for (i, j), q in zip(PAIRS, qs):
        result[i*3+j], result[j*3+i] = q+dp, q
    assert balanced(result) and margins(result) == margins(n)
    assert sum(result) == sum(n) and all(x % 2 == 0 for x in result)
    for i in range(3):
        for j in range(3):
            assert abs(F(result[i*3+j])-F(n[i*3+j]+n[j*3+i], 2)) <= 1
    return result, qs, dp


def rounded_pairs(lengths, total):
    den = sum(lengths)
    values = [l*total//den for l in lengths]
    need = total-sum(values)
    eligible = [b for b, l in enumerate(lengths) if l*total % den]
    assert 0 <= need <= len(eligible)
    for b in eligible[:need]:
        values[b] += 1
    assert sum(values) == total
    assert all(abs(F(v)-F(l*total, den)) < 1 for v, l in zip(values, lengths))
    return values


def transport(rows, cols):
    """Round a rank-one table via exact integral unit-capacity flow."""
    den = sum(rows)
    assert den == sum(cols) and den > 0 and min(rows) >= 0
    tab = [[r*c//den for c in cols] for r in rows]
    rd = [r-sum(t) for r, t in zip(rows, tab)]
    cd = [c-sum(t[i] for t in tab) for i, c in enumerate(cols)]
    count = len(rows)
    source, sink = count+3, count+4
    graph = [[] for _ in range(count+5)]

    def edge(a, b, cap):
        graph[a].append([b, cap, len(graph[b])])
        graph[b].append([a, 0, len(graph[a])-1])
        return graph[a][-1]

    for b, deficit in enumerate(rd):
        edge(source, b, deficit)
    cells = []
    for b, r in enumerate(rows):
        for i, c in enumerate(cols):
            if r*c % den:
                cells.append((b, i, edge(b, count+i, 1)))
    for i, deficit in enumerate(cd):
        edge(count+i, sink, deficit)
    value = 0
    while True:
        level = [-1]*len(graph)
        level[source] = 0
        queue = deque([source])
        while queue:
            a = queue.popleft()
            for b, cap, _ in graph[a]:
                if cap and level[b] < 0:
                    level[b] = level[a]+1
                    queue.append(b)
        if level[sink] < 0:
            break
        cursor = [0]*len(graph)

        def send(a, amount):
            if a == sink:
                return amount
            while cursor[a] < len(graph[a]):
                e = graph[a][cursor[a]]
                b, cap, rev = e
                if cap and level[b] == level[a]+1:
                    sent = send(b, min(amount, cap))
                    if sent:
                        e[1] -= sent
                        graph[b][rev][1] += sent
                        return sent
                cursor[a] += 1
            return 0

        while True:
            sent = send(source, sum(rd)-value)
            if not sent:
                break
            value += sent
    assert value == sum(rd) == sum(cd)
    for b, i, e in cells:
        tab[b][i] += 1-e[1]
    assert [sum(t) for t in tab] == rows
    assert [sum(t[i] for t in tab) for i in range(3)] == cols
    for b, r in enumerate(rows):
        for i, c in enumerate(cols):
            assert abs(F(tab[b][i])-F(r*c, den)) < 1
            if r*c % den == 0:
                assert tab[b][i] == r*c//den
    return tab, value


def allocate(n, lengths, roots, reserve_last):
    T, B = sum(n), len(lengths)
    assert T == sum(lengths) and len(roots) == B and min(lengths) >= 1
    assert all(25*x >= 2*T for x in n)
    target, qs, dp = near_symmetric(n)
    L = isqrt(T//B)
    assert L >= 650
    short = [b for b, l in enumerate(lengths) if l < L]
    long = [b for b, l in enumerate(lengths) if l >= L]
    S = sum(lengths[b] for b in short)
    TL = T-S
    assert long and S*S <= T*B and 25*S <= T
    Gi = [n[i*3+i]-sum(lengths[b] for b in short if roots[b] == i) for i in range(3)]
    G = sum(Gi)
    lens = [lengths[b] for b in long]
    qbe = [rounded_pairs(lens, q) for q in qs]
    ub = [0]*len(long)
    ub[-1 if reserve_last else 0] = 1
    R = [l-2*sum(qbe[e][b] for e in range(3))-3*dp*ub[b] for b, l in enumerate(lens)]
    assert sum(R) == G and min(R) > 0
    assert all(abs(F(r)-F(l*G, TL)) <= 12 for r, l in zip(R, lens))
    loops, flow = transport(R, Gi)
    result = [[0]*9 for _ in lengths]
    for b in short:
        result[b][roots[b]*3+roots[b]] = lengths[b]
    max_pair_error, max_loop_error = F(0), F(0)
    for k, b in enumerate(long):
        l = lengths[b]
        for i in range(3):
            result[b][i*3+i] = loops[k][i]
            max_loop_error = max(max_loop_error, abs(F(loops[k][i])-F(l*Gi[i], TL)))
        for e, (i, j) in enumerate(PAIRS):
            result[b][i*3+j] = qbe[e][k]+dp*ub[k]
            result[b][j*3+i] = qbe[e][k]
            max_pair_error = max(max_pair_error, abs(F(qbe[e][k])-F(l*qs[e], TL)))
        assert balanced(result[b]) and sum(result[b]) == l
        assert min(result[b])*50 >= l
        # An exact l1 version of the entropy-comparison estimate.
        dist = sum(abs(F(result[b][i*3+j])-F(l*(n[i*3+j]+n[j*3+i]), 2*T))
                   for i in range(3) for j in range(3))
        assert dist <= 57+F(9*l*(S+1), TL)
    assert max_pair_error < 1 and max_loop_error <= 13
    assert [sum(m[e] for m in result) for e in range(9)] == target
    return {'T': T, 'B': B, 'L': L, 'short_blocks': len(short), 'short_length': S,
            'd_prime': dp, 'reserve_last': reserve_last, 'loop_rounding_flow': flow,
            'max_pair_error': str(max_pair_error), 'max_loop_error': str(max_loop_error),
            'long_blocks_with_odd_entries': sum(any(v % 2 for v in result[b]) for b in long),
            'all_aggregate_counts_even': True, 'all_prescribed_lengths_and_roots_supported': True}


def allocation_checks():
    rng = random.Random(20261212)
    results = []
    for scale, B in [(1000000, 1), (1000000, 2), (1000000, 7),
                     (100000000, 1000), (1000000000, 2000)]:
        for circulation in [0, 2, -2, scale//10*2, -(scale//10*2+2)]:
            n = [2*scale+2*rng.randrange(-scale//100, scale//100+1) for _ in range(9)]
            for i, j in PAIRS:
                n[j*3+i] = n[i*3+j]
                n[i*3+j] += circulation
            T = sum(n)
            L = isqrt(T//B)
            layouts = [[T//B+(b < T % B) for b in range(B)]]
            if B > 1:
                # Nearly all blocks short, all loop consumption at a single root.
                layouts.append([L-1]*(B-1)+[T-(L-1)*(B-1)])
                # Highly skewed long blocks plus lengths 1 and L-1; many odd lengths.
                head = [1 if b % 3 == 0 else L-1 if b % 3 == 1 else L+(b % 7)
                        for b in range(B-1)]
                layouts.append(head+[T-sum(head)])
            for k, lengths in enumerate(layouts):
                roots = [2]*B if k == 1 else [rng.randrange(3) for _ in lengths]
                results.append(allocate(n, lengths, roots, bool(k % 2)))
    # Independent transportation-only fixtures include integral and zero cells.
    for rows, cols in [([0, 2, 7], [0, 3, 6]), ([3, 3, 3], [3, 3, 3]),
                       ([1, 1, 1, 1, 1], [1, 2, 2]), ([4, 7, 11], [5, 8, 9])]:
        transport(rows, cols)
    return results


# Exact Eisenstein arithmetic: a+b*w, w^2+w+1=0, w=exp(2*pi*i/3).
def eadd(x, y):
    return (x[0]+y[0], x[1]+y[1])


def eneg(x):
    return (-x[0], -x[1])


def emul(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d, a*d+b*c-b*d)


def econj(x):
    return (x[0]-x[1], -x[1])


def einv(x):
    a, b = x
    den = a*a-a*b+b*b
    assert den
    c, d = econj(x)
    return (F(c, den), F(d, den))


ZERO, ONE = (0, 0), (1, 0)
WPOW = [ONE, (0, 1), (-1, -1)]


def rinmul(x, y):
    # (a+b*sqrt(3))*(c+d*sqrt(3)), with a,b,c,d in Z[w].
    a, b = x
    c, d = y
    bd = emul(b, d)
    return (eadd(emul(a, c), (3*bd[0], 3*bd[1])), eadd(emul(a, d), emul(b, c)))


@lru_cache(None)
def coefficients(n, alternative):
    poly = {0: (ONE, ZERO)}
    for i in range(3):
        for j in range(3):
            sign = 0 if i == j else 1 if (i-j) % 3 == 1 else -1
            factor = {0: ((148+6*(i == j), 0), (0 if alternative else sign, 0)),
                      1: (tuple((1+alternative)*v for v in WPOW[(i+j) % 3]), ZERO),
                      -1: (tuple((1+alternative)*v for v in WPOW[-(i+j) % 3]), ZERO)}
            for _ in range(n[i*3+j]//2):
                new = {}
                for k, x in poly.items():
                    for h, y in factor.items():
                        z = rinmul(x, y)
                        old = new.get(k+h, (ZERO, ZERO))
                        new[k+h] = (eadd(old[0], z[0]), eadd(old[1], z[1]))
                poly = new
    # Null orientation average is the even part in sqrt(3).
    return tuple(poly.get(k, (ZERO, ZERO))[0] for k in (-1, 0, 1))


def path_hist(length, root):
    hist = Counter()
    for middle in product(range(3), repeat=length-1):
        vertices = (root,)+middle+(root,)
        n = [0]*9
        for j, i in zip(vertices, vertices[1:]):
            n[i*3+j] += 1
        hist[tuple(n)] += 1
    assert sum(hist.values()) == 3**(length-1)
    return hist


def tuple_hist(lengths, roots):
    hist = {tuple([0]*9): 1}
    for l, r in zip(lengths, roots):
        block = path_hist(l, r)
        new = Counter()
        for n, weight in hist.items():
            for m, count in block.items():
                new[tuple(a+b for a, b in zip(n, m))] += weight*count
        hist = new
    return {n: count for n, count in hist.items() if all(v % 2 == 0 for v in n)}


def fibre(n):
    return tuple(n[i*3+i] for i in range(3))+tuple(n[i*3+j]+n[j*3+i] for i, j in PAIRS)


def minv(matrix):
    size = len(matrix)
    tab = [list(row)+[ONE if i == j else ZERO for j in range(size)] for i, row in enumerate(matrix)]
    for i in range(size):
        pivot = next(j for j in range(i, size) if tab[j][i] != ZERO)
        tab[i], tab[pivot] = tab[pivot], tab[i]
        inv = einv(tab[i][i])
        tab[i] = [emul(v, inv) for v in tab[i]]
        for j in range(size):
            if j != i:
                value = tab[j][i]
                tab[j] = [eadd(a, eneg(emul(value, b))) for a, b in zip(tab[j], tab[i])]
    return [row[size:] for row in tab]


def quadratic(row, matrix):
    ans = ZERO
    for i in range(3):
        for j in range(3):
            ans = eadd(ans, emul(emul(row[i], matrix[i][j]), econj(row[j])))
    assert ans[1] == 0
    return ans[0]


def norm2(row):
    value = ZERO
    for v in row:
        value = eadd(value, emul(v, econj(v)))
    assert value[1] == 0
    return value[0]


def physical_case(lengths, roots, full_resolvents):
    hist = tuple_hist(lengths, roots)
    assert hist and all(balanced(n) for n in hist)
    T, B = sum(lengths), len(lengths)
    assert T == 10  # Actual surviving central labels at this T are precisely -1,0,1.
    den = 3**B * 450**T
    ms, yfs = Counter(), {}
    arrays = {}
    A, C, D = [[[ZERO for _ in range(3)] for _ in range(3)] for _ in range(3)]
    for n, count in hist.items():
        upper = 1
        for j, nj in enumerate(margins(n)):
            upper *= factorial(nj)//prod(factorial(n[i*3+j]) for i in range(3))
        assert count <= upper
        z, y = coefficients(n, False), coefficients(n, True)
        f = fibre(n)
        ms[f] += count
        assert f not in yfs or yfs[f] == y
        yfs[f] = y
        arrays[n] = (z, y)
        for i in range(3):
            for j in range(3):
                factor = (F(count, den), 0)
                for matrix, left, right in [(A, z, z), (C, y, y), (D, z, y)]:
                    matrix[i][j] = eadd(matrix[i][j], emul(factor, emul(econj(left[i]), right[j])))
    for matrix in (A, C):
        assert all(matrix[i][j] == econj(matrix[j][i]) for i in range(3) for j in range(3))
    tests = 0
    if full_resolvents:
        for t in (F(1, 10), F(1, 1000), F(1, 100000)):
            inverses = []
            for matrix in (A, C):
                shifted = [[eadd(matrix[i][j], (t, 0) if i == j else ZERO)
                            for j in range(3)] for i in range(3)]
                inverses.append(minv(shifted))
            for n, (z, y) in arrays.items():
                weight = F(hist[n], den)
                a, b = weight*norm2(z), weight*norm2(y)
                ra, rb = weight*quadratic(z, inverses[0]), weight*quadratic(y, inverses[1])
                cap = F(hist[n], ms[fibre(n)])
                assert 0 <= ra <= min(1, a/t)
                assert 0 <= rb <= min(cap, b/t)
                assert t*ra*rb <= min(b, a*cap)
                tests += 1
    # Blockwise-even resetting is impossible if any true length is odd.
    local_even_possible = all(l % 2 == 0 for l in lengths)
    return {'lengths': lengths, 'roots': roots, 'even_counts': len(hist), 'even_words': sum(hist.values()),
            'fibres': len(ms), 'nontrivial_fibres': sum(sum(fibre(n) == f for n in hist) > 1 for f in ms),
            'nonreal_cross_entries': sum(v[1] != 0 for row in D for v in row),
            'diagnostic_exact_two_resolvent_checks': tests,
            'blockwise_even_possible': local_even_possible,
            'exact_gram_sha256': sha256(repr((A, C, D)).encode()).hexdigest()}


def exact_euler_count(n, root):
    @lru_cache(None)
    def count(here, remaining):
        if not any(remaining):
            return int(here == root)
        result = 0
        for dest in range(3):
            edge = dest*3+here
            if remaining[edge]:
                nxt = list(remaining)
                nxt[edge] -= 1
                result += count(dest, tuple(nxt))
        return result
    return count(root, tuple(n))


def last_exit_checks():
    results = []
    for n in [[1]*9, [2]*9, [1, 1, 3, 3, 2, 1, 1, 3, 3]]:
        assert balanced(n) and min(n) > 0
        l, nj = sum(n), margins(n)
        queues = prod(factorial(nj[j])//prod(factorial(n[i*3+j]) for i in range(3)) for j in range(3))
        entropy_exp = F(prod(x**x for x in nj), prod(x**x for x in n))
        assert queues*(l+1)**9 >= entropy_exp
        for root in range(3):
            star_fraction = prod(F(n[root*3+j], nj[j]) for j in range(3) if j != root)
            reserved = queues*star_fraction
            assert reserved.denominator == 1
            actual = exact_euler_count(n, root)
            assert actual >= reserved
            results.append({'counts': n, 'length': l, 'root': root, 'queues': queues,
                            'reserved_last_exit_queues': int(reserved), 'actual_rooted_words': actual})
    return results


def main():
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    data = subprocess.check_output(['git', 'show', f'{PIN}:{VOLUME}'], cwd=SOURCE_REPO, env=env)
    sections = data[data.index(b'## 118. '):]
    assert b'## 119. ' in sections and b'119.12' in sections
    allocations = allocation_checks()
    physical = []
    for roots in product(range(3), repeat=2):
        physical.append(physical_case([3, 7], list(roots), roots in ((0, 0), (0, 2))))
    for lengths, roots in [([4, 6], [0, 1]), ([1, 3, 6], [0, 1, 2]),
                           ([1, 1, 8], [2, 2, 0]), ([2, 3, 5], [0, 1, 2]),
                           ([3, 3, 4], [2, 0, 1]), ([5, 5], [1, 2])]:
        physical.append(physical_case(lengths, roots, True))
    result = {'status': 'pass', 'arithmetic': 'integers and fractions only; exact Q(exp(2*pi*i/3)) Grams',
              'imports_author_code': False,
              'theory_commit': PIN, 'theory_volume_sha256': sha256(data).hexdigest(),
              'sections_118_119_to_eof_sha256': sha256(sections).hexdigest(),
              'extension_sha256': sha256(AUTHOR.read_bytes()).hexdigest(),
              'one_block_base_sha256': sha256(BASE.read_bytes()).hexdigest(),
              'allocation_cases': allocations, 'allocation_case_count': len(allocations),
              'transportation_extra_fixtures': 4,
              'physical_cases': physical, 'last_exit_cases': last_exit_checks(),
              'exact_two_resolvent_checks': sum(c['diagnostic_exact_two_resolvent_checks'] for c in physical),
              'limitations': ['Finite diagnostic ridges are not nonempty original low-band or asymptotic certificates.',
                              'The independent review proves the uniform asymptotic transfer in audit.txt.',
                              'The numerical base bound F>=1/40000 is not tested or approved by this script.']}
    (OUT/'replay.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: result[k] for k in ['status', 'allocation_case_count', 'exact_two_resolvent_checks',
                                           'theory_commit', 'extension_sha256']}, indent=2))


if __name__ == '__main__':
    main()
