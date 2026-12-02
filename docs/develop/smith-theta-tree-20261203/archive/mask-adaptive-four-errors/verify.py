#!/usr/bin/env python3
"""Physical t=4 decode checks and the inherited integral CSS construction."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
from runpy import run_path

import symbolic_replay as local

SOURCE = Path(__file__).resolve().parent.parent / 'mask-vertex-cover-arbitrary-errors' / 'replay.py'
inherited = run_path(str(SOURCE))


def incidence(edges, values, vertices, modulus=None):
    out = [0] * vertices
    for (u, v), value in zip(edges, values):
        out[u] -= value
        out[v] += value
    return out if modulus is None else [value % modulus for value in out]


def unique_totals(edges, vertices, first, modulus):
    """Find common T when the four-error first-pass record determines it."""
    observed = [sum(value for _, value in row) % modulus for row in first]
    syndrome = incidence(edges, observed, vertices, modulus)

    def solve(support):
        neighbors = [[] for _ in range(vertices)]
        for index in support:
            u, v = edges[index]
            neighbors[u].append((v, index))
            neighbors[v].append((u, index))
        parents = {}
        residual = syndrome.copy()
        correction = {}
        for root in range(vertices):
            if root in parents:
                continue
            parents[root] = (root, None)
            order = [root]
            for vertex in order:
                for other, index in neighbors[vertex]:
                    if other not in parents:
                        parents[other] = (vertex, index)
                        order.append(other)
            for vertex in reversed(order[1:]):
                parent, index = parents[vertex]
                correction[index] = residual[vertex] if vertex == edges[index][1] else -residual[vertex]
                residual[parent] = (residual[parent] + residual[vertex]) % modulus
            if residual[root]:
                return None, False
        totals = tuple((value - correction.get(i, 0)) % modulus
                       for i, value in enumerate(observed))
        return totals, len(correction) < len(support)

    common = None
    for n in range(min(4, len(edges)) + 1):
        for support in combinations(range(len(edges)), n):
            totals, has_cycle = solve(support)
            if totals is None:
                continue
            if has_cycle or (common is not None and common != totals):
                return None
            common = totals
    return common


def probe_functions(edges, vertices, query):
    _, _, verticals, horizontal, chains, _ = inherited['stretched'](vertices, edges, 4)
    signs = []
    for i, chain in enumerate(chains):
        vertex = edges[i // 4][0] + (vertices if i % 4 >= 2 else 0)
        for edge in chain:
            assert vertex in edge
            signs.append(1 if vertex == edge[0] else -1)
            vertex = edge[1] if vertex == edge[0] else edge[0]
    chain_signs = dict(zip(horizontal, signs))
    cursors = [iter(chain) for chain in chains]

    def read(e, kind):
        edge = next(cursors[4 * e + kind])
        return chain_signs[edge] * query(edge)

    def read_vertical(vertex):
        # The construction's canonical edge points upper to lower.
        return -query(verticals[vertex])

    return read, read_vertical, chain_signs, chains, verticals


def endpoint_read(edge, vertex, outside_upper, read_vertical, modulus):
    sign = 1 if vertex == edge[1] else -1
    return (-sign * (read_vertical(vertex) + outside_upper[vertex])) % modulus


def decode(edges, vertices, query, modulus, trace, clean_single_syndrome=False, zero_syndrome=False):
    read, read_vertical, _, _, _ = probe_functions(edges, vertices, query)
    first = [[(kind, read(i, kind) % modulus) for kind in range(4)]
             for i in range(len(edges))]
    if clean_single_syndrome:
        observed = [sum(value for _, value in row) % modulus for row in first]
        syndrome = incidence(edges, observed, vertices, modulus)
        e, = (i for i, (u, v) in enumerate(edges)
              if syndrome[v] and (syndrome[u] + syndrome[v]) % modulus == 0
              and sum(value != 0 for value in syndrome) == 2)
        u, v = edges[e]
        counts = [(3, 2, 2, 3)] * len(edges)
        by_ends = {frozenset(edge): i for i, edge in enumerate(edges)}
        for middle in range(vertices):
            left = by_ends.get(frozenset((u, middle)))
            right = by_ends.get(frozenset((middle, v)))
            if left is not None and right is not None:
                counts[left], counts[right] = (3, 3, 3, 3), (2, 2, 2, 2)
        for i, row in enumerate(first):
            if i != e:
                for (kind, value), count in zip(row, counts[i]):
                    for _ in range(count - 1):
                        assert read(i, kind) % modulus == value
        upper = [sum(value for _, value in row[:2]) for row in first]
        upper[e] = 0
        offsets = incidence(edges, upper, vertices, modulus)
        total = (observed[e] - syndrome[v]) % modulus
        others = sum(row[0][1] + row[3][1] for i, row in enumerate(first) if i != e)
        prefix = first[e] + [(kind, read(e, kind)) for kind in local.DIRECT_PREFIX[4:]]
        endpoints = iter(edges[e])
        read_w = lambda: endpoint_read(edges[e], next(endpoints), offsets, read_vertical, modulus)
        return (others + local.decode(prefix, total, 4, 15,
                                     lambda kind: read(e, kind), read_w, 2, modulus)) % modulus

    if zero_syndrome:
        totals = [sum(value for _, value in row) % modulus for row in first]
        assert not any(incidence(edges, totals, vertices, modulus))
    else:
        totals = unique_totals(edges, vertices, first, modulus)
        if totals is None:
            raise ValueError('the first pass has no unique vector of edge totals')
    flags = {}
    upper = [0] * len(edges)
    gain = 0
    for i, row in enumerate(first):
        if (sum(value for _, value in row) - totals[i]) % modulus:
            flags[i] = row
            continue
        for kind in local.SCREEN[4:]:
            response = read(i, kind) % modulus
            row.append((kind, response))
            if response != row[kind][1]:
                flags[i] = row
                break
        else:
            upper[i] = row[0][1] + row[1][1]
            gain += row[0][1] + row[3][1]
    h = len(flags)
    trace(h)
    if zero_syndrome:
        assert h <= 1
    if h == 0:
        return gain % modulus
    budget, cap, capacity = ((4, 15, 2), (3, 12, 1), (2, 11, 0), (1, 11, 0))[h - 1]
    offsets = incidence(edges, upper, vertices, modulus)
    for i, row in flags.items():
        endpoints = iter(vertex for vertex in edges[i]
                         if all(vertex not in edges[j] for j in flags if i != j))
        read_w = lambda: endpoint_read(edges[i], next(endpoints), offsets, read_vertical, modulus)
        gain += local.decode(row, totals[i], budget, cap,
                             lambda kind: read(i, kind), read_w, capacity, modulus)
    return gain % modulus


def integer_word(edges, vertices, rows):
    def unused(_):
        raise AssertionError('unexpected probe')
    _, _, signs, chains, verticals = probe_functions(edges, vertices, unused)
    path_values = (value for row in rows for value in row)
    values = {edge: signs[edge] * value for chain, value in zip(chains, path_values)
              for edge in chain}
    upper_incidence = incidence(edges, [row[0] + row[1] for row in rows], vertices)
    values.update(zip(verticals, upper_incidence))
    assert not any(incidence(values, values.values(), max(max(e) for e in values) + 1))
    return values, chains, verticals


def check(edges, vertices, word, expected, errors, modulus, flags,
          clean_single_syndrome=False, zero_syndrome=False):
    seen = set()

    def query(edge):
        assert edge not in seen
        seen.add(edge)
        return (word[edge] + errors.get(edge, 0)) % modulus

    result = decode(edges, vertices, query, modulus, lambda h: flags.update([h]),
                    clean_single_syndrome, zero_syndrome)
    assert result == expected % modulus
    assert len(seen) <= 10 * len(edges) + 5
    return len(seen)


def check_triangle():
    edges = [(0, 1), (0, 2), (1, 2)]
    local_rows = [(0, 0, 0, 0), (1, 0, 0, -1), (0, 0, 0, 0)]
    detour_rows = [(0, 1, 0, 0), (0, 0, 0, -1), (0, 1, 0, 0)]
    local_word, chains, verticals = integer_word(edges, 3, local_rows)
    detour, _, _ = integer_word(edges, 3, detour_rows)
    alternate, _, _ = integer_word(edges, 3, [(0, 0, 0, 0), (0, 1, 0, -1), (0, 0, 0, 0)])
    assert all(local_word[edge] == detour[edge] == alternate[edge] for edge in verticals)
    assert sum(row[0] + row[3] for row in local_rows) == 0
    assert sum(row[0] + row[3] for row in detour_rows) == -1
    outside = [edge for j in (0, 2) for k, n in enumerate((3, 2, 2, 3))
               for edge in chains[4 * j + k][:n]]
    transcript = {edge: 0 for edge in outside}
    transcript.update({edge: detour[edge] for chain in chains[4:8] for edge in chain})
    assert sum(value != local_word[edge] for edge, value in transcript.items()) == 4
    assert sum(value != detour[edge] for edge, value in transcript.items()) == 4
    assert {edge for edge, value in transcript.items() if value != alternate[edge]} == set(chains[5])
    errors = {chains[4][0]: -local_word[chains[4][0]]}
    assert check(edges, 3, local_word, 0, errors, 9, Counter(), clean_single_syndrome=True) <= 35
    print('Physical signed triangle detour and asymmetric outside screen checked.')
    first = [[(j, value % 9) for j, value in enumerate(row)] for row in local_rows]
    assert unique_totals(edges, 3, first, 9) is None
    check(edges, 3, local_word, 0, {}, 9, Counter(), zero_syndrome=True)
    check(edges, 3, local_word, 0, {chains[4][1]: 1}, 9, Counter(), zero_syndrome=True)


def verify():
    local.verify()
    one = [(0, 1)]
    row = [(1, 2, -2, -1)]
    word, _, _ = integer_word(one, 2, row)
    flags = Counter()
    cases = 0
    highest = 0
    for count in range(5):
        for changed in combinations(word, count):
            errors = dict.fromkeys(changed, 1)
            highest = max(highest, check(one, 2, word, 0, errors, 9, flags))
            cases += 1
    assert highest == 15
    print(f'{cases} one-edge position patterns around one honest word, q=9, cap={highest}.')
    # The gain-p cycle is invisible even on the entire field reduction.
    for prime in (3, 5):
        scaled, _, _ = integer_word(one, 2, [(prime, -prime, 0, 0)])
        assert all(value % prime == 0 for value in scaled.values())
        assert any(value % (prime ** 2) != 0 for value in scaled.values())

    rng = Random(671)
    tree = [(0, 1), (1, 2), (1, 3), (3, 4)]
    for edges, vertices, flow, modulus in (
        (tree, 5, 0, 9), (tree, 5, 0, 25),
        ([(i, (i + 1) % 9) for i in range(9)], 9, 2, 9),
    ):
        rows = []
        for _ in edges:
            u, p, l = (rng.randrange(-5, 6) for _ in range(3))
            rows.append((u, p, l, flow - u - p - l))
        word, chains, _ = integer_word(edges, vertices, rows)
        expected = sum(row[0] + row[3] for row in rows)
        for n in range(5):
            errors = {chains[4 * i][0]: 1 for i in range(n)}
            check(edges, vertices, word, expected, errors, modulus, flags)
            for _ in range(15):
                errors = {edge: rng.randrange(1, modulus) for edge in rng.sample(list(word), n)}
                check(edges, vertices, word, expected, errors, modulus, flags)
    assert set(flags) == set(range(5))
    print(f'Forest and girth-nine cyclic cases exercised all flag counts: {dict(sorted(flags.items()))}.')
    check_triangle()

    for vertices, edges, p, k in (
        (2, one, 3, 2),
        (3, [(0, 1), (0, 2), (1, 2)], 3, 2),
        (3, [(0, 1), (0, 2), (1, 2)], 5, 2),
    ):
        inherited['replay_homology'](vertices, edges, 4, p, k)


if __name__ == '__main__':
    verify()
