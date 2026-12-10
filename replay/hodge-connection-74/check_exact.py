#!/usr/bin/env python3
"""Exact finite corroboration of Theory §74; Python standard library only.

Run from any directory. The all-parameter proof is in the manuscript.
Group-ring coefficients are integers, never floating-point heat samples.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial
from pathlib import Path
import argparse
import hashlib
import json
import runpy


def reduced(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def inverse(word):
    return tuple(-x for x in reversed(word))


def graph(stages):
    edges = []
    for i in range(stages):
        edges += [(i, stages+1+2*i), (stages+1+2*i, i+1),
                  (i, stages+2+2*i), (stages+2+2*i, i+1)]
    edges.append((stages, 0))
    labels = [0]*len(edges)
    for i in range(stages):
        labels[4*i+2] = i+1
    labels[-1] = stages+1
    vertices = 3*stages+1
    assert len(set(tuple(sorted(e)) for e in edges)) == len(edges)
    assert all(u != v for u, v in edges)
    tree = [e for e, letter in zip(edges, labels) if not letter]
    reached = {0}
    while True:
        new = reached | {v for u, v in tree if u in reached} | {
            u for u, v in tree if v in reached}
        if new == reached:
            break
        reached = new
    assert len(tree) == vertices-1 and len(reached) == vertices
    assert max(Counter(x for e in edges for x in e).values()) == 4
    return vertices, edges, labels


def polygon(bits, edges, labels):
    stages = len(bits)
    indices = [4*i+2*bit+j for i, bit in enumerate(bits) for j in (0, 1)]
    indices += [4*stages]
    path = [edges[j] for j in indices]
    assert all(path[i][1] == path[i+1][0] for i in range(len(path)-1))
    assert path[-1][1] == path[0][0]
    assert len({u for u, _ in path}) == 2*stages+1
    word = tuple(labels[j] for j in indices if labels[j])
    assert word == tuple(i+1 for i, bit in enumerate(bits) if bit)+(stages+1,)
    return word


def patterns(m):
    d = m+1
    zero, one = (0,)*d, (1,)*d
    return ([zero]*m + [tuple(int(i != j) for i in range(d)) for j in range(d)],
            [zero] + [tuple(int(i == j) for i in range(d)) for j in range(d)]
            + [one]*(m-1))


def presentations(m):
    d = m+1
    _, edges, labels = graph(d)
    a, b = patterns(m)
    wa = [polygon(x, edges, labels) for x in a]
    wb = [polygon(x, edges, labels) for x in b]
    c = d+1
    assert (c,) in wa and (c,) in wb
    # Kill c using its actual relator, without abelianizing the other letters.
    ra = [reduced(w+(-c,)) for w in wa[m:]]
    for i in range(1, d):
        prefix = tuple(range(1, i))
        assert reduced(inverse(prefix)+ra[i-1]+inverse(ra[i])+prefix) == (i+1, -i)
    # All relations map to g^m; the map back to C_m is well defined.
    assert all(len(w) == m and len(w) % m == 0 for w in ra)
    assert all(sum(1 for x in w if x != c) % m == 0 for w in wa)
    assert [reduced(w+(-c,)) for w in wb[1:d+1]] == [(i,) for i in range(1, d+1)]
    return {'m': m, 'original_generators': d, 'adjacent_free_word_witnesses': d-1,
            'A_presentation': 'C_m', 'B_presentation': '1'}


def transitions(vertices, edges, charges, hold):
    adj = [[] for _ in range(vertices)]
    for (u, v), a in zip(edges, charges):
        adj[u].append((v, a, 1))
        adj[v].append((u, -a, 1))
    for u in range(vertices):
        weight = hold-len(adj[u])
        if weight:
            adj[u].append((u, 0, weight))
    return adj


def powers(vertices, edges, charges, port, order, hold, modulus):
    """Actual sparse operator powers in Z[C_modulus], including signed holds."""
    adj = transitions(vertices, edges, charges, hold)
    state = {(port, 0): 1}
    out = []
    for j in range(order+1):
        out.append([state.get((port, a), 0) for a in range(modulus)])
        if j == order:
            break
        nxt = defaultdict(int)
        for (u, a), weight in state.items():
            for v, b, step in adj[u]:
                nxt[v, (a+b) % modulus] += weight*step
        state = {key: value for key, value in nxt.items() if value}
    return out


def free_walks(vertices, edges, labels, port):
    adj = transitions(vertices, edges, labels, 4)
    assert all(weight >= 0 for row in adj for _, _, weight in row)
    assert all(sum(weight for _, _, weight in row) == 4 for row in adj)
    state = {(port, ()): 1}
    closed = []
    for j in range(5):
        closed.append(Counter({word: weight for (u, word), weight in state.items()
                               if u == port and weight}))
        assert sum(state.values()) == 4**j
        nxt = defaultdict(int)
        for (u, word), weight in state.items():
            for v, letter, step in adj[u]:
                nxt[v, reduced(word+((letter,) if letter else ()))] += weight*step
        state = nxt
    return closed


def deficit(coeff):
    out = [-x for x in coeff]
    out[0] += sum(coeff)
    return out


def walks(m, tags=0):
    d = m+1
    stages = d+tags
    vertices, edges, labels = graph(stages)
    charges = [int(1 <= x <= d) for x in labels]  # c and every tag map to zero.
    reports = []
    for stage in range(d):
        for branch in (0, 1):
            port = stages+1+2*stage+branch
            closed = free_walks(vertices, edges, labels, port)
            assert all(not (set(row)-{()}) for row in closed[:4])
            assert {w: n for w, n in closed[4].items() if w} == {
                (stage+1,): 1, (-stage-1,): 1}
            pos = powers(vertices, edges, charges, port, 8, 4, m)
            signed = powers(vertices, edges, charges, port, 8, 0, m)
            scalar = powers(vertices, edges, [0]*len(edges), port, 8, 4, m)
            assert all(all(x >= 0 for x in row) for row in pos)
            assert all(sum(row) == scalar[j][0] for j, row in enumerate(pos))
            assert all(pos[j][a] == pos[j][-a % m] for j in range(9) for a in range(m))
            # Independent signed Taylor powers equal the exact shifted exponential convolution.
            for j in range(9):
                convolution = [sum(comb(j, k)*(-4)**(j-k)*pos[k][a]
                                   for k in range(j+1)) for a in range(m)]
                assert convolution == signed[j]
            assert all(deficit(row) == [0]*m for row in signed[:4])
            expected = [0]*m
            expected[0] = 2
            expected[1] -= 1
            expected[-1] -= 1
            assert deficit(signed[4]) == deficit(pos[4]) == expected
            coeff = [str(Fraction(x, factorial(4))) for x in expected]
            reports.append({'stage': stage+1, 'private_path': branch,
                            'M4_return_group_ring': pos[4],
                            'heat_deficit_t4_group_ring': coeff})
    return {'m': m, 'stages': stages, 'vertices': vertices, 'edges': len(edges),
            'ports': reports, 'operator_orders_checked': list(range(9)),
            'nonnegative_shifted_weights': True, 'signed_convolution_exact': True}


def distinct(m):
    a, b = patterns(m)
    d, q = m+1, (4*m-1).bit_length()
    tags = 3*q
    vertices, edges, labels = graph(d+tags)
    syndromes = list(product((0, 1), repeat=q))
    required = [(0,)*q]+[tuple(int(i == j) for i in range(q)) for j in range(q)]
    ordered = required+[s for s in syndromes if s not in required]
    fibres = defaultdict(list)
    for z in product((0, 1), repeat=tags):
        fibres[tuple(sum(z[3*j:3*j+3]) % 2 for j in range(q))].append(z)
    counts = []
    for old, special in ((a, (0,)*d), (b, (1,)*d)):
        rows = []
        for x, n in Counter(old).items():
            chosen = (ordered if x == special else syndromes)[:4*n]
            rows += [x+z for s in chosen for z in fibres[s]]
        rowset = set(rows)
        assert len(rows) == len(rowset) == 4*(2*m+1)*4**q
        assert {x[:d] for x in rows} == set(old)
        base = polygon(special+(0,)*tags, edges, labels)
        for j in range(tags):
            single = special+tuple(int(i == j) for i in range(tags))
            assert single in rowset
            word = polygon(single, edges, labels)
            c = d+tags+1
            assert reduced((c,)+inverse(base)+word+(-c,)) == (d+j+1,)
        for bits in rows:
            word = polygon(bits, edges, labels)
            projected = tuple(x if x <= d else d+1 for x in word
                              if x <= d or x == d+tags+1)
            assert projected == tuple(i+1 for i, bit in enumerate(bits[:d]) if bit)+(d+1,)
        counts.append(len(rows))
    return {'m': m, 'q': q, 'distinct_faces': counts, 'tag_generators_killed': tags,
            'graph_vertices': vertices, 'actual_polygon_words_verified': sum(counts)}


def bridge():
    n, e, _ = graph(3)
    # Two C_2 gadgets, attached by bridges to the two vertices of a path.
    edges = [(0, 1), (0, 2), (1, 2+n)]
    charges = [0, 0, 0]
    for j in range(2):
        edges += [(u+2+j*n, v+2+j*n) for u, v in e]
        charges += [int(j == 1 and k < 12 and k % 4 == 2) for k in range(len(e))]
    vertices = 2+2*n
    port = 2+4  # private baseline vertex of the locally trivial gadget
    assert max(Counter(x for edge in edges for x in edge).values()) <= 4
    coefficients = powers(vertices, edges, charges, port, 14, 4, 2)
    # Distance to the nearest active remote diamond is four, hence length 12.
    first = next(j for j, row in enumerate(coefficients) if row[1])
    assert first == 12 and coefficients[12][1] == 2
    assert deficit(coefficients[4]) == [0, 0]
    assert deficit(coefficients[12]) == [2, -2]
    return {'local_generator': '1', 'remote_generator_order': 2,
            'local_t4_deficit': ['0', '0'], 'first_remote_length': first,
            'remote_leading_group_ring': [str(Fraction(x, factorial(first)))
                                          for x in deficit(coefficients[first])]}


def sections(raw, number):
    marker = ('\n## '+str(number)+'.').encode()
    start = raw.index(marker)+1
    end = raw.index('\n## 追加锚（本行以下为增补区）'.encode(), start)
    return raw[start:end]


def source_check(root, append):
    here = Path(__file__).resolve().parent
    manifest = json.loads((here/'provenance.json').read_text())
    for relative, expected in manifest['author_sha256'].items():
        assert hashlib.sha256((here/relative).read_bytes()).hexdigest() == expected
    for relative, expected in manifest['source_files_sha256'].items():
        assert hashlib.sha256((root/relative).read_bytes()).hexdigest() == expected
    for record in manifest['source_sections']:
        raw = (root/record['path']).read_bytes()
        if record['section'] == 74 and append:
            raw += append.read_bytes()
        actual = hashlib.sha256(sections(raw, record['section'])).hexdigest()
        assert actual == record['sha256'], record
    # Compare the independently reconstructed graph and patterns with §73's
    # published exact implementation, after checking its immutable bytes.
    prior = runpy.run_path(str(root/'replay/hodge-torsion-73/check_exact.py'),
                           run_name='section_73_definitions')
    for stages in (3, 4, 5, 6, 9, 12, 16):
        vertices, edges, labels = graph(stages)
        old_edges, b1, cycle_basis = prior['graph'](stages)
        assert edges == old_edges and vertices == len(b1)
        assert [j for j, letter in enumerate(labels) if letter] == [
            4*i+2 for i in range(stages)]+[4*stages]
        for i in range(stages):
            assert cycle_basis[4*i+2][i+1] == 1
    assert all(patterns(m) == prior['patterns'](m) for m in (2, 3, 4, 5, 8))
    return {'author_bytes_exact': True, 'current_source_sections_exact': [
        record['section'] for record in manifest['source_sections']],
            'published_section_73_graph_and_patterns_exact': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--append', type=Path, help='Audit a prepared append before publication')
    args = parser.parse_args()
    result = {'status': 'PASS', 'sources': source_check(args.source_root, args.append),
              'presentations': [presentations(m) for m in (2, 3, 4, 5, 8)],
              'base_walks': [walks(m) for m in (2, 3, 4, 5, 8)],
              'distinct_boundaries': [distinct(m) for m in (2, 3)],
              'lifted_walks': [walks(m, 3*(4*m-1).bit_length()) for m in (2, 3)],
              'bridge': bridge(),
              'scope': 'Exact finite graph/free-word/group-ring replay; the universal proof is primary.'}
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
