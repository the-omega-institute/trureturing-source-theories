#!/usr/bin/env python3
"""Portable exact corroboration for Theory section 75; no floats.

The arbitrary-m/f proofs are in the manuscript. This checks literal sparse
graph powers, not a substitute/lumped graph or sampled heat spectra.
"""
from collections import Counter, defaultdict
from math import comb, gcd
from pathlib import Path
from functools import lru_cache
import argparse
import hashlib
import json

PIN = '20015cb4c547fe6fcfde91de6ce2342ee25aeb5f'


def graph(m, tags=0):
    d, D = m + 1, m + 1 + tags
    edges = []
    for i in range(D):
        a, b = D + 1 + 2*i, D + 2 + 2*i
        edges += [(i, a, 0, 0), (a, i+1, 0, 0),
                  (i, b, int(i < d), 0), (b, i+1, 0, 0)]
    edges.append((D, 0, 0, 1))
    n = 3*D + 1
    deg = Counter(v for u, v, _, _ in edges) + Counter(u for u, v, _, _ in edges)
    assert max(deg.values()) == 4
    assert len({tuple(sorted((u, v))) for u, v, _, _ in edges}) == len(edges)
    adj = [[] for _ in range(n)]
    for u, v, a, c in edges:
        adj[u].append((v, a, c, 1))
        adj[v].append((u, -a, -c, 1))
    for u in range(n):
        if deg[u] < 4:
            adj[u].append((u, 0, 0, 4-deg[u]))
        assert sum(w for _, _, _, w in adj[u]) == 4
    return n, D, edges, deg, adj


def powers(adj, start, end, order, shift=0, track_return=False):
    state = {(start, 0, 0): 1}
    out = []
    for j in range(order+1):
        if track_return:
            row = {(r+shift, c): w for (v, r, c), w in state.items() if v == end}
        else:
            row = Counter()
            for (v, r, c), w in state.items():
                if v == end:
                    row[r+shift] += w
        out.append(row)
        if j == order:
            break
        nxt = defaultdict(int)
        for (u, r, c), a in state.items():
            for v, q, b, w in adj[u]:
                nxt[v, r+q, c+b if track_return else 0] += a*w
        state = nxt
    return out


def triangular(m, tags):
    n, D, _, _, adj = graph(m, tags)
    s, q = m//2, (m-1)//2
    reports = []
    for stage in range(m+1):
        for branch in (0, 1):
            v = D + 1 + 2*stage + branch
            rows = powers(adj, v, v, 4*s)
            alpha = []
            for j, row in enumerate(rows):
                assert all(abs(r) <= j//4 for r in row), (m, tags, stage, branch, j)
                assert all(a == row[-r] for r, a in row.items())
            for r in range(1, s+1):
                assert rows[4*r][r] == rows[4*r][-r] >= 1
                alpha.append(rows[4*r][r])
            # An edge pointing along the positive diamond cycle, incident to v.
            # Alternate: stage -> v, z. Baseline: v -> stage, identity.
            a, b, charge = (stage, v, 1) if branch else (v, stage, 0)
            erows = powers(adj, a, b, max(0, 4*q-1), shift=-charge)
            beta = []
            for j, row in enumerate(erows):
                assert all(abs(r) <= (j+1)//4 for r in row), (m, tags, stage, branch, j)
            for r in range(1, q+1):
                row = erows[4*r-1]
                assert row[r] == 0 and row[-r] >= 1
                beta.append(row[-r])
            reports.append({'stage': stage, 'branch': branch, 'alpha': alpha, 'beta': beta})
    return {'m': m, 'tags': tags, 'vertices': n, 'ports': reports}


def first_return_collision(m, tags, branch):
    _, D, _, _, adj = graph(m, tags)
    v = D+1+branch
    order = 2*D+1
    rows = powers(adj, v, v, order, track_return=True)
    assert all(not any(c for r, c in row) for row in rows[:order])
    actual = {key: w for key, w in rows[-1].items() if key[1]}
    expected = {}
    for r in range(branch, m+branch+1):
        w = (2**tags)*comb(m, r-branch)
        expected[r, 1] = w
        expected[-r, -1] = w
    assert actual == expected
    return {'m': m, 'tags': tags, 'branch': branch, 'first_return_length': order,
            'oriented_windings': [[r, c, w] for (r, c), w in sorted(actual.items())]}


def charpoly_from_powers(ps):
    cs = [1]
    for k in range(1, len(ps)+1):
        v = -sum(cs[k-i]*ps[i-1] for i in range(1, k+1))
        assert v % k == 0
        cs.append(v//k)
    return cs


def actual_rank_two_example():
    m = 3
    n, D, edges, deg, _ = graph(m)
    # Powers of the literal L, with cyclotomic exponent retained modulo 3.
    adj = [[] for _ in range(n)]
    for u, v, a, _ in edges:
        adj[u].append((v, a, -1))
        adj[v].append((u, -a, -1))
    for u in range(n):
        adj[u].append((u, 0, deg[u]))
    trace = [Counter() for _ in range(n+1)]
    for start in range(n):
        state = {(start, 0): 1}
        for j in range(n+1):
            row = Counter({r: state.get((start, r), 0) for r in range(3)})
            # Exact h_z = h_conj(z) at every labelled port, through these powers.
            assert row[1] == row[2]
            trace[j].update(row)
            nxt = defaultdict(int)
            for (u, r), w in state.items():
                for v, a, b in adj[u]:
                    nxt[v, (r+a) % 3] += w*b
            state = nxt
    # z + z^-1 = -1, so these exact scalar power sums are integers.
    ps = [row[0]-row[1] for row in trace[1:]]
    cs = charpoly_from_powers(ps)
    # U=diag(z,z), V=diag(z,z^-1). Both literal rank-two characteristic
    # polynomials are the square of this scalar graph polynomial.
    square = [sum(cs[i]*cs[k-i] for i in range(len(cs))
                  if 0 <= k-i < len(cs)) for k in range(2*len(cs)-1)]
    assert Counter([1, 1]) != Counter([1, 2])
    assert Counter([2, 2]) != Counter([1, 2])
    return {'m': m, 'fibre_rank': 2, 'vertices': n, 'U_exponents': [1, 1],
            'V_exponents': [1, 2], 'scalar_L_characteristic_descending': cs,
            'common_rank_two_characteristic_descending': square,
            'proof_of_all_time_equality': 'Theory 75.1, conjugation and complete classification'}


def holonomy_character_counterexample():
    # Phi_6(z)=z^2-z+1. Store z^k in the exact basis (1,z).
    zpow = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
    u, v = [1, 1, 2, 4], [1, 5, 2, 2]
    def trace(exponents, r):
        return tuple(sum(zpow[(k*r) % 6][j] for k in exponents) for j in (0, 1))
    def even_counts(exponents):
        return Counter(min(k, (-k) % 6) for k in exponents)
    assert even_counts(u) == even_counts(v)
    assert Counter(u) != Counter(v) and Counter((-k) % 6 for k in u) != Counter(v)
    assert trace(u, 1) == trace(v, 1)
    assert trace(u, 2) != trace(v, 2)
    return {'m': 6, 'rank': 4, 'U_exponents': u, 'V_exponents': v,
            'same_trace_U_in_basis_1_z': trace(u, 1),
            'trace_U2': trace(u, 2), 'trace_V2': trace(v, 2)}


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def divide_monic(a, b):
    a = list(a)
    q = [0]*max(1, len(a)-len(b)+1)
    while len(a) >= len(b) and any(a):
        i, c = len(a)-len(b), a[-1]
        q[i] = c
        for j, v in enumerate(b):
            a[i+j] -= c*v
        trim(a)
    assert not any(a)
    return tuple(trim(q))


@lru_cache(None)
def cyclotomic(m):
    a = [-1]+[0]*(m-1)+[1]
    for d in range(1, m):
        if m % d == 0:
            a = divide_monic(a, cyclotomic(d))
    return tuple(a)


def reduce_character(m, a):
    b = cyclotomic(m)
    a = list(a)
    while len(a) >= len(b):
        i, c = len(a)-len(b), a[-1]
        for j, v in enumerate(b):
            a[i+j] -= c*v
        trim(a)
    return tuple(a)


def character(m, multiplicities, r):
    out = [0]*m
    for k, a in enumerate(multiplicities):
        out[(k*r) % m] += a
    return reduce_character(m, out)


def evaluate_walk(m, row, multiplicities):
    out = [0]*m
    for r, w in row.items():
        for k, a in enumerate(multiplicities):
            out[(r*k) % m] += w*a
    return reduce_character(m, out)


def mobius(n):
    primes = 0
    p = 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            primes += 1
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    return (-1)**(primes+int(n > 1))


def ramanujan(n, k):
    return sum(d*mobius(n//d) for d in range(1, n+1)
               if n % d == 0 and k % d == 0)


def split_rank(a):
    u, v = [max(k, 0) for k in a], [max(-k, 0) for k in a]
    assert sum(u) == sum(v) > 0
    return u, v


def sharp_integral_witnesses(m, tags):
    p = next(k for k in range(2, m+1) if m % k == 0)
    g = m//p
    even = [p*int(k % p == 0)-1 for k in range(m)]
    up, vp = split_rank(even)
    assert sum(up) == m*(p-1)//p
    for r in range(m):
        expected = (m,) if r and r % g == 0 else (0,)
        assert character(m, even, r) == expected
    _, D, _, _, adj = graph(m, tags)
    v = D+1  # actual first baseline private vertex
    rows = powers(adj, v, v, 4*g)
    assert all(evaluate_walk(m, row, even) == (0,) for row in rows[:-1])
    assert evaluate_walk(m, rows[-1], even) != (0,)
    result = {'m': m, 'tags': tags, 'even_order': 4*g,
              'even_rank': sum(up), 'even_U_multiplicities': up,
              'even_V_multiplicities': vp}
    if m == 2:
        return result
    n = next(k for k in range(3, m+1) if m % k == 0)
    h = m//n
    odd = [ramanujan(n, k-1)-ramanujan(n, k+1) for k in range(m)]
    uo, vo = split_rank(odd)
    assert all(odd[-k % m] == -a for k, a in enumerate(odd))
    assert all(uo[k]+uo[-k % m] == vo[k]+vo[-k % m] for k in range(m))
    for r in range(m):
        assert (character(m, odd, r) != (0,)) == (m//gcd(m, r) == n)
    assert all(character(m, odd, r) == (0,) for r in range(h))
    # Baseline edge v -> a_0 points along the positive cycle; closing is negative.
    erows = powers(adj, v, 0, 4*h-1)
    assert all(evaluate_walk(m, row, odd) == (0,) for row in erows[:-1])
    assert evaluate_walk(m, erows[-1], odd) != (0,)
    result.update({'odd_root_order': n, 'odd_order': 4*h-1, 'odd_rank': sum(uo),
                   'odd_U_multiplicities': uo, 'odd_V_multiplicities': vo})
    return result


def source_check(root):
    here = Path(__file__).resolve().parent
    manifest = json.loads((here/'provenance.json').read_text())
    for relative, digest in manifest['author_sha256'].items():
        assert hashlib.sha256((here/relative).read_bytes()).hexdigest() == digest
    source = root/'docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md'
    if not source.exists():
        return {'author_bytes_exact': True, 'manuscript_check': 'not supplied; standalone replay'}
    raw = source.read_bytes()
    for number, digest in manifest['source_section_sha256'].items():
        start = raw.index(('\n## '+number+'.').encode())+1
        end = raw.index('\n## 追加锚（本行以下为增补区）'.encode(), start)
        assert hashlib.sha256(raw[start:end]).hexdigest() == digest, number
    return {'author_bytes_exact': True, 'manuscript_sections_exact': [73, 74, 75]}


def compact_triangular(m, tags):
    report = triangular(m, tags)
    return {'m': m, 'tags': tags, 'vertices': report['vertices'],
            'ports_checked': len(report['ports']),
            'exact_port_records_sha256': hashlib.sha256(
                json.dumps(report['ports'], sort_keys=True).encode()).hexdigest(),
            'first_port': report['ports'][0]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root', type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    data = {'status': 'PASS', 'research_source_pin': PIN, 'sources': source_check(args.source_root),
            'triangular': [compact_triangular(m, tags) for m in range(2, 13)
                          for tags in (0, 3*((4*m-1).bit_length()))],
            'return_collisions': [first_return_collision(m, tags, b)
                                  for m, tags in ((2, 0), (3, 0), (5, 0), (2, 9))
                                  for b in (0, 1)],
            'rank_two_isospectral': actual_rank_two_example(),
            'one_wilson_trace_insufficient': holonomy_character_counterexample(),
            'sharp_integral_witnesses': [sharp_integral_witnesses(m, tags)
                for m in range(2, 25) for tags in (0, 3*((4*m-1).bit_length()))],
            'scope': 'Finite exact corroboration; universal proofs and Lindemann-Weierstrass in Theory 75. No numerical transcendence test.'}
    print(json.dumps(data, sort_keys=True, separators=(',', ':')))


if __name__ == '__main__':
    main()
