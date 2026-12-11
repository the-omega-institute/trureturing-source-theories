#!/usr/bin/env python3
"""Targeted audit check; no author imports. Run with python3 -I -B."""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
import json

STATS = Counter()


def partitions(n, ceiling=None):
    if not n:
        yield ()
    else:
        for k in range(min(n, ceiling or n), 0, -1):
            for rest in partitions(n-k, k):
                yield (k,)+rest


def multiplicities():
    # All histogram shapes of a marked path, over EVERY alphabet size.
    # Absent symbols cost >=4 and cannot coexist with another marked path.
    profiles = [(length, parts, tuple(length-x for x in parts))
                for length in (4, 5) for parts in partitions(length)
                if len(parts) >= 2]
    for length, parts, costs in profiles:
        if min(costs) == 1:
            assert sum(c <= 2 for c in costs) == 1
            assert all(c >= 3 for c in costs[1:])
            assert sum(c == 3 for c in costs[1:]) <= 1
        assert sum(c == 2 for c in costs) <= 2
    for k, cap in ((2, 4), (3, 2), (4, 1)):
        for ps in product(profiles, repeat=k):
            minimum = sum(min(p[2]) for p in ps)
            if minimum > 4 or (k == 2 and minimum < 3):
                continue
            w = sum(5-sum(cs) for cs in product(*(p[2] for p in ps))
                    if sum(cs) <= 4)
            assert w <= cap, (ps, w, cap)
            STATS['marked_histogram_combinations'] += 1
    return len(profiles)


def check_source(name, rows):
    m, n = len(rows), 1+max(v for e in rows for v in e)
    assert n == m-1
    covers = []
    for k in range(n+1):
        covers = [s for s in combinations(range(n), k)
                  if all(a in s or b in s for a, b in rows)]
        if covers:
            break
    nu = len(covers[0])
    # Build literal physical paths and verticals without a mask helper.
    edges, path_ids = [], []
    next_vertex = 2*n
    for a, b in rows:
        for j, length in enumerate((4, 5, 4, 5)):
            layer = int(j >= 2)
            vertices = [2*a+layer]+list(range(next_vertex, next_vertex+length-1))+[2*b+layer]
            next_vertex += length-1
            ids = tuple(range(len(edges), len(edges)+length))
            path_ids.append(ids)
            edges.extend(zip(vertices, vertices[1:]))
    vertical = tuple(range(len(edges), len(edges)+n))
    edges.extend((2*v+1, 2*v) for v in range(n))
    prefix = {p for ids in path_ids for p in ids[:2]}
    assert len(prefix) == 8*m and len(edges) == 19*m-1

    def physical(coeff, d):
        values = [x % d for x, ids in zip(coeff, path_ids) for _ in ids]
        boundary = [0]*n
        for e, (a, b) in enumerate(rows):
            s = coeff[4*e]+coeff[4*e+1]
            boundary[a] += s
            boundary[b] -= s
        values += [x % d for x in boundary]
        div = [0]*next_vertex
        for (a, b), x in zip(edges, values):
            div[a] -= x
            div[b] += x
        assert all(x % d == 0 for x in div)
        return tuple(values)

    for d in (4, 6, 9):
        # Nonzero translated conserved report, including on every forest row.
        report = []
        for e in range(m):
            u, p, l = 1+e, 2+2*e, 3+e
            report += [u, p, l, -u-p-l]
        baseline = physical(report, d)
        currents = [baseline]
        for e in range(m):
            for i, j in combinations(range(4), 2):
                for alpha in range(1, d):
                    coeff = report.copy()
                    coeff[4*e+i] += alpha
                    coeff[4*e+j] -= alpha
                    currents.append(physical(coeff, d))
        assert len(set(currents)) == 1+6*m*(d-1)
        initial = tuple((i, sum(currents[i][q] != baseline[q] for q in prefix))
                        for i in range(len(currents)))
        assert initial[0][1] == 0 and all(c == 4 for _, c in initial[1:])

        def finish(live, seen):
            w = sum(5-c for _, c in live)
            assert len(seen)+w-1 <= 2*m+nu+4
            if len(live) > 1:
                unused = set(range(len(edges)))-prefix-set(seen)
                assert any(len({currents[i][q] for i, _ in live}) > 1 for q in unused)
            STATS['cover_search_leaves'] += 1
            STATS['maximum_prelude_plus_weight_minus_one'] = max(
                STATS['maximum_prelude_plus_weight_minus_one'], len(seen)+w-1)

        def walk(plan, mode, live, seen):
            if not plan:
                if mode == 'cover':
                    tests = tuple(path_ids[4*e+j][2] for e in range(m) for j in (0, 2))
                    walk(tests, 'same_layer', live, seen)
                else:
                    finish(live, seen)
                return
            q, rest = plan[0], plan[1:]
            assert q not in prefix and q not in seen
            for raw in range(d):
                child = tuple((i, c+(currents[i][q] != raw)) for i, c in live
                              if c+(currents[i][q] != raw) <= 4)
                if not child:
                    continue
                trace = seen+(q,)
                if raw == baseline[q]:
                    walk(rest, mode, child, trace)
                elif mode == 'cover':
                    v = q-vertical[0]
                    neighbors = sorted(b if a == v else a for a, b in rows if v in (a, b))
                    tests = tuple(vertical[u] for u in reversed(neighbors) if vertical[u] not in trace)
                    if gcd((raw-baseline[q]) % d, d) > 1:
                        STATS['nonunit_first_vertical_branches'] += 1
                    if 2*(raw-baseline[q]) % d == 0:
                        STATS['order_two_first_vertical_branches'] += 1
                    walk(tests, 'neighbors', child, trace)
                else:
                    finish(child, trace)

        for cover in covers:
            for order in permutations(cover):
                STATS['minimum_cover_order_ring_cases'] += 1
                walk(tuple(vertical[v] for v in order), 'cover', initial, ())
    return dict(name=name, m=m, n=n, nu=nu,
                degree=max(sum(v in e for e in rows) for v in range(n)),
                minimum_cover_count=len(covers), physical_edges=len(edges))


def main():
    profile_count = multiplicities()
    core = ((0, 1), (0, 2), (2, 1), (0, 3), (3, 1))
    sources = [
        ('degree_eight_star', core+tuple((v, 0) for v in range(4, 9))),
        ('reversed_three_edge_tail', tuple((b, a) for a, b in core)+((4, 3), (4, 5), (6, 5))),
    ]
    results = [check_source(name, rows) for name, rows in sources]
    result = dict(status='PASS', independent_author_imports=False,
                  rings=[4, 6, 9], marked_histogram_profiles=profile_count,
                  histogram_scope='Every partition of physical lengths 4 and 5; every compatible k=2,3,4 combination with minima as used in the proof.',
                  cover_scope='All minimum covers, all their orders, reversed neighbor order, every legal short-prelude reply, nonzero translated conserved reports, literal distinct physical IDs.',
                  fixtures=results, counters=dict(STATS))
    Path(__file__).with_name('independent-result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
