"""Read-only imports; independent finite challenges for the tree-transfer audit."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from math import gcd
from pathlib import Path
from random import Random
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent


def load(name, relative):
    spec = spec_from_file_location(name, ROOT / relative)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


transfer = load('transfer_audited', 'next-smith-theta-tree-transfer-20261203/check_transfer.py')
short = load('short_audited', 'mask-four-short-cycle-decision/replay.py')
smith = load('smith_audited', 'theory-smith-gluing-20261201/shared-edge-replay.py')
LENGTHS = (4, 5, 4, 5)
ORDER = transfer.ORDER


def check_local():
    transfer.local.verify()
    short.verify_local()
    short.verify_row_calculations()
    assert transfer.old.verify_triangle() == 105


def lower_continuations():
    """All path roles/counts and physical types in the four pending queries."""
    checked = 0
    for a in range(1, 5):
        counts = (a, 5-a, 5-a, a)
        for j in range(4):
            prior = list(counts)
            prior[j] -= 1
            opposite = [k for k in range(4) if (k in (0, 3)) != (j in (0, 3))]

            def witness(k):
                row = [0]*4
                row[j], row[k] = 1, -1
                s = row[0]+row[1]
                return row + [s, -s, 0]

            witnesses = [witness(k) for k in opposite]
            assert all(sum(prior[k] for k in range(4) if w[k]) == 4 for w in witnesses)
            assert all(not (witnesses[0][k] and witnesses[1][k])
                       for k in range(7) if k != j)
            for probes in product(range(7), repeat=4):
                usage = Counter(probes)
                if any(counts[k]+usage[k] > LENGTHS[k] for k in range(4)):
                    continue
                if usage[4] > 1 or usage[5] > 1:
                    continue
                off = next((i for i, k in enumerate(probes) if k != j), None)
                if off is not None:
                    w = next(w for w in witnesses if w[probes[off]] == 0)
                    replies = [1] + [1 if i < off else w[k] for i, k in enumerate(probes)]
                    assert sum(v != 0 for v in replies) <= 4
                    assert all(value == w[k] for value, k in zip(replies, (j,)+probes))
                else:
                    assert LENGTHS[j] == 5 and counts[j] == 1
                    partner, = [k for k in range(4) if k != j and
                                (k in (0, 3)) == (j in (0, 3))]
                    w = witness(partner)
                    assert sum(prior[k] for k in range(4) if w[k]) == 1
                    assert w[0]+w[3] == 0
                    assert all(v[j] == 1 and abs(v[0]+v[3]) == 1 for v in witnesses)
                checked += 1
    print('Independent lower-adversary continuations:', checked, flush=True)


def terminal_join(run, answer):
    """Enumerate actual row coefficients, then enforce real queried verticals."""
    q, m = run.modulus, len(run.edges)
    tables = []
    for e in range(m):
        entries = []
        for row in product(range(q), repeat=4):
            cost = sum(row[k] != v for k, v in run.prefix[e])
            if cost <= 4:
                entries.append((sum(row) % q, (row[0]+row[1]) % q,
                                run.gain(e, row) % q, cost))
        tables.append(set(entries))
    vertical_reads = [(v, (run.verticals[v]+run.errors.get(('v', v), 0)) % q)
                      for v in range(run.n) if ('v', v) in run.queried]
    targets, leaves = set(), 0
    for x, y in product(range(q), repeat=2):
        totals = ((-x-y) % q, x, x, y, y)+(0,)*(m-5)
        choices = [[entry[1:] for entry in table if entry[0] == target]
                   for table, target in zip(tables, totals)]
        if any(not values for values in choices):
            continue
        minima = [min(c for _, _, c in values) for values in choices]
        suffix = [0]*(m+1)
        for e in reversed(range(m)):
            suffix[e] = suffix[e+1]+minima[e]
        if suffix[0] > 4:
            continue

        def visit(e, cost, gain, verticals):
            nonlocal leaves
            if e == m:
                cost += sum(verticals[v] % q != raw for v, raw in vertical_reads)
                if cost <= 4:
                    targets.add(gain % q)
                    leaves += 1
                return
            a, b = run.edges[e]
            for s, h, c in choices[e]:
                if cost+c+suffix[e+1] > 4:
                    continue
                verticals[a] += s
                verticals[b] -= s
                visit(e+1, cost+c, gain+h, verticals)
                verticals[a] -= s
                verticals[b] += s

        visit(0, 0, 0, [0]*run.n)
    assert leaves and targets == {answer % q}, (targets, answer)
    return leaves


def transfer_challenges():
    rng = Random(7319921)
    cases, joins, max_by_t, branches = 0, 0, {}, Counter()
    shapes = [((0, 4),), ((2, 4), (4, 5)), ((1, 4), (1, 5)),
              ((0, 4), (4, 5), (4, 6), (3, 7))]

    def check(q, shape, rows, errors, join=False):
        nonlocal cases, joins
        # Change actual source orientations of attached edges, not only gain signs.
        edges = tuple(edge[::-1] if rng.randrange(2) else edge for edge in shape)
        eps = tuple(rng.choice((-1, 1)) for _ in rows)
        run = transfer.Transfer(q, edges, rows, errors, eps, rng)
        answer, branch = run.run()
        assert answer % q == sum(run.gain(e, row) for e, row in enumerate(run.rows)) % q
        assert len(run.queried) <= 10*len(rows)+5
        if join:
            terminal_join(run, answer)
            joins += 1
        cases += 1
        branches[branch] += 1
        max_by_t[len(shape)] = max(max_by_t.get(len(shape), 0), len(run.queried))

    for q, d in ((3, 1), (5, 1), (7, 1), (9, 3), (27, 9)):
        for shape in shapes:
            m = 5+len(shape)
            zero = [[0]*4 for _ in range(m)]
            for position, k in enumerate(ORDER):
                copy = ORDER[:position].count(k)
                check(q, shape, zero, {(5, k, copy): d}, q == 3)
            # Every sum/repeat flag on the sole tree row, with a corrupted endpoint.
            for k in range(4):
                check(q, shape, zero, {(5, k, 0): d, ('v', shape[0][0]): d}, q == 3)
            # Ambiguous total exits with sum, second-copy and third-copy tree flags.
            core = {(0, 0, 1): -d, (1, 1, 0): d, (1, 1, 1): d}
            for key in ((5, 1, 0), (5, 0, 1), (5, 0, 2), (5, 3, 2)):
                check(q, shape, zero, core | {key: d}, q == 3)
            # Three core flags on either shared triangle, plus the tree sum flag.
            for i, j in ((1, 2), (3, 4)):
                errors = {(0, 0, 1): -d, (i, 1, 0): d, (j, 1, 0): d, (5, 1, 0): d}
                check(q, shape, zero, errors, q == 3)
            # A wrong-sum core repeat with a tree flag: the core uses no vertical.
            check(q, shape, zero, {(0, 0, 0): d, (5, 1, 0): d}, q == 3)
            # Unique total, one wrong clean gain, local budget three.
            rows = [r.copy() for r in zero]
            rows[0][0], rows[0][1] = d, -d
            check(q, shape, rows, {(0, 0, i): -d for i in range(3)} |
                  {(5, 1, 0): d}, q == 3)
            if len(shape) >= 2:
                # Includes adjacent tree flags: distinct free-endpoint providers.
                check(q, shape, zero, {(5, 1, 0): d, (6, 1, 0): d,
                      ('v', shape[0][0]): d}, q == 3)
                # h=2,r=1: both flags have budget two and the clean gain is fixed.
                rows = [r.copy() for r in zero]
                rows[0][1], rows[0][3] = d, -d
                check(q, shape, rows, {(0, 1, 0): -d, (0, 1, 1): -d,
                      (5, 1, 0): d, (6, 1, 0): d}, q == 3)
            for h in (3, 4):
                check(q, shape, zero, {(e, 1, 0): d for e in (5, 0, 1, 3)[:h]}, q == 3)
    print('Additional transfer cases:', cases, '; independent full-residue terminal joins:', joins,
          '; maxima:', max_by_t, flush=True)
    print('Additional branches:', dict(branches), flush=True)


def actual_complex(p, k, attachments):
    """Build actual scalar simplices; independently eliminate their integer faces."""
    prior = smith.prior
    source_edges = smith.EDGES + attachments
    n = 4+len(attachments)
    size, labels = 2*n, {}

    def add(a, b, gain=0):
        edge = prior.edge(a, b)
        assert edge not in labels
        labels[edge] = gain if a < b else -gain

    for v in range(n):
        add(n+v, v)
    for a, b in source_edges:
        for kind, length in enumerate(LENGTHS):
            offset = n if kind >= 2 else 0
            walk = [a+offset, *range(size, size+length-1), b+offset]
            size += length-1
            for i, (u, v) in enumerate(zip(walk, walk[1:])):
                add(u, v, int(i == 0 and kind in (0, 3)))
    assert size == 78+16*len(attachments)
    assert len(labels) == 94+19*len(attachments)
    tree = prior.spanning_tree(size, [edge for edge, a in labels.items() if a == 0])
    graph = prior.adjacency(size, tree)
    circuits = []
    for a, b in sorted(set(labels)-tree):
        walk = [a]+prior.tree_path(graph, b, a)
        gain = sum(labels[prior.edge(u, v)]*(1 if u < v else -1)
                   for u, v in zip(walk, walk[1:]))
        if gain < 0:
            walk, gain = walk[::-1], -gain
        assert gain in (0, 1)
        circuits.append((walk, gain))
    assert len(circuits) == 17+3*len(attachments)
    bottom = set(labels)
    circles = []
    previous = 0
    for _ in range(1+k*(p.bit_length()-1)):
        a = size+3*len(circles)
        circle = [a, a+1, a+2, a]
        connector = prior.edge(previous, a)
        bottom.update((connector, (a, a+1), (a+1, a+2), (a, a+2)))
        tree.update((connector, (a, a+1), (a+1, a+2)))
        circles.append(circle)
        previous = a
    width = size+3*len(circles)
    graph = prior.adjacency(width, tree)

    def based(walk):
        path = prior.tree_path(graph, 0, walk[0])
        return path[:-1]+walk+path[-2::-1]

    def concat(walks):
        return [v for walk in walks for v in based(walk)[:-1]]

    words, current = [], 0
    for stage in range(k):
        first = current
        if stage == k-1:
            penultimate = current
        for bit in bin(p)[3:]:
            factors = [circles[current]]*2
            if bit == '1':
                factors += [circles[first]]
            current += 1
            words.append(concat(factors+[circles[current][::-1]]))
    words.append(concat([circles[current]]))
    mixed = [i for i, (_, gain) in enumerate(circuits) if gain == 1][:2]
    assert len(mixed) == 2
    s, v = [circuits[i][0] for i in mixed]
    x = circles[penultimate]
    words += [concat([s, v, s, v]+[s[::-1]]*3+[x[::-1]]),
              concat([s]*3+[v[::-1]]*5+[x]*2)]
    for i, (walk, gain) in enumerate(circuits):
        if i not in mixed:
            words.append(concat([walk]+[x[::-1]]*gain))
    original = prior.word_data
    prior.word_data = lambda *_: (width, bottom, words, circuits, circles[0])
    try:
        vertices, edges, faces, _, survivor = prior.make_complex(n, source_edges, p, k)
    finally:
        prior.word_data = original
    assert set(labels) <= edges
    ambient_tree = prior.spanning_tree(vertices, edges)
    chord = {edge: i for i, edge in enumerate(sorted(edges-ambient_tree))}

    def coordinates(walk):
        column = Counter()
        for a, b in zip(walk, walk[1:]):
            edge = prior.edge(a, b)
            if edge in chord:
                column[chord[edge]] += 1 if a < b else -1
        return {i: c for i, c in column.items() if c}

    pivots = {}

    def reduce_column(column):
        column = dict(column)
        for pivot, relation in pivots.items():
            scale = column.get(pivot, 0)
            if scale:
                for i, value in relation.items():
                    new = column.get(i, 0)-scale*value
                    if new:
                        column[i] = new
                    else:
                        column.pop(i, None)
        return column

    pending = [coordinates((*face, face[0])) for face in faces]
    while pending:
        start, rest = len(pivots), []
        for column in pending:
            column = reduce_column(column)
            units = [i for i, c in column.items() if abs(c) == 1]
            if units:
                pivot = max(units)
                pivots[pivot] = {i: column[pivot]*c for i, c in column.items()}
            elif column:
                rest.append(column)
        pending = rest
        if start == len(pivots):
            break
    free, = set(range(len(chord)))-pivots.keys()
    residual = [reduce_column(c) for c in pending]
    assert all(set(c) <= {free} for c in residual)
    order = gcd(*(c.get(free, 0) for c in residual))
    assert order == p**k

    def value(walk):
        column = reduce_column(coordinates(walk))
        assert set(column) <= {free}
        return column.get(free, 0)

    u = value(survivor)
    assert gcd(u, order) == 1
    assert all((value(walk)-p**(k-1)*gain*u) % order == 0 for walk, gain in circuits)
    for exponent in range(1, k+3):
        modulus = p**min(k, exponent)
        mask_zero = all(value(walk) % modulus == 0 for walk, _ in circuits)
        assert mask_zero == (exponent <= k-1)
    print(f'Actual scalar complex p={p},k={k},t={len(attachments)}: '
          f'V/E/F={vertices}/{len(edges)}/{len(faces)}, integer H1=Z/{order}, '
          f'{len(circuits)} marked mask generators and s=1..{k+2} checked.', flush=True)


if __name__ == '__main__':
    check_local()
    lower_continuations()
    transfer_challenges()
    for p, k, shape in ((3, 1, ((2, 4),)), (3, 2, ((2, 4),)),
                        (5, 2, ((0, 4), (4, 5)))):
        actual_complex(p, k, shape)
    print('ALL INDEPENDENT AUDIT CHECKS PASSED', flush=True)
