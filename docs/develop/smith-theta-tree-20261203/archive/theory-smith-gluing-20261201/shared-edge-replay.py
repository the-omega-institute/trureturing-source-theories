"""Exact checks for shared-edge-smith-proof.txt. Python 3.10+, stdlib only."""
from collections import Counter, defaultdict
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from math import gcd
from pathlib import Path
import random
import sys

sys.dont_write_bytecode = True
source = Path(__file__).resolve().parent.parent
reference = source / 'mask-vertex-cover-arbitrary-errors' / 'replay.py'
spec = spec_from_file_location('stretched_reference', reference)
stretch = module_from_spec(spec)
spec.loader.exec_module(stretch)
prior = stretch.prior

BRANCHES = ((0,), (1, 2), (3, 4))
EDGES = ((0, 1), (0, 2), (2, 1), (0, 3), (3, 1))


def mark_labels(gain, paths):
    first = {chain[0] for chain in paths[4:8]}
    second = {chain[0] for chain in paths[12:16]}
    # The first segments in these two chosen rows have increasing vertex
    # labels in both layers, including for a direct path with length one.
    return {e: (int(e in first), int(e in second), a) for e, a in gain.items()}


def physical_cycles(size, labels):
    neighbors = [[] for _ in range(size)]
    for edge, gain in labels.items():
        a, b = edge
        neighbors[a].append((b, edge, gain))
        neighbors[b].append((a, edge, tuple(-g for g in gain)))
    cycles = []

    def search(start, path, support, value):
        for target, edge, gain in neighbors[path[-1]]:
            next_value = tuple(v + g for v, g in zip(value, gain))
            if target == start and len(path) >= 3 and path[1] < path[-1]:
                cycles.append((frozenset((*support, edge)), next_value))
            elif target > start and target not in path:
                search(start, (*path, target), (*support, edge), next_value)

    for start in range(size):
        search(start, (start,), (), (0, 0, 0))
    assert len(cycles) == len({support for support, _ in cycles})
    return cycles


def check_distances():
    checks = 0
    for t in range(1, 5):
        for leaf in (False, True):
            n = 4 + leaf
            edges = EDGES + (((2, 4),) if leaf else ())
            size, gain, vertical, forced, paths, bridges = stretch.stretched(n, edges, t)
            assert not bridges
            labels = mark_labels(gain, paths)
            cycles = physical_cycles(size, labels)
            counts = (t, t, 1, t, 1) + ((0,) if leaf else ())
            first = {e for i, count in enumerate(counts)
                     for path in paths[4*i:4*i+4] for e in path[:count]}
            cover = {0, 1, 2} if leaf else {0, 1}
            assert all(a in cover or b in cover for a, b in edges)
            assert len(cover) == min(len(vs) for j in range(n+1)
                                     for vs in combinations(range(n), j)
                                     if all(a in vs or b in vs for a, b in edges))
            second = set(forced) | {vertical[v] for v in cover}
            assert first <= second and len(first) == 12*t+8
            assert len(second) == 2*len(edges)*(2*t+1)+len(cover)
            data = [[(support, target) for support, target in cycles
                     if any(component % modulus for component in target[:2])]
                    for modulus in (2, 3, 4, 9)]
            for relevant in data:
                assert min(len(first & support) for support, _ in relevant) == 2*t+1
            for p in (2, 3, 5):
                relevant = [support for support, target in cycles if target[2] % p]
                assert min(len(second & support) for support in relevant) == 2*t+1
                assert all(any(len((second-{edge}) & support) <= 2*t
                               for support in relevant) for edge in second)
            checks += len(cycles)
    print(f'{checks} actual simple-mask cycles across eight stretched core/leaf instances')


def repeated_totals(replies, q, t):
    lists = [Counter(row) for row in replies]
    candidates = set()
    for i, j in combinations(range(3), 2):
        for a, b in product(lists[i], lists[j]):
            xs = [0, 0, 0]
            xs[i], xs[j], xs[3-i-j] = a, b, (-a-b) % q
            if sum(sum(freq.values())-freq[x] for freq, x in zip(lists, xs)) <= t:
                candidates.add(tuple(xs))
    assert len(candidates) == 1
    return candidates.pop()


def physical_word(n, paths, rows, q):
    horizontal = [[value] * len(path)
                  for row, paths_of_row in zip(rows, paths)
                  for value, path in zip(row, paths_of_row)]
    vertical = [0] * n
    for (a, b), (u, detour, _, _) in zip(EDGES, rows):
        vertical[a] += u + detour
        vertical[b] -= u + detour
    return [x for path in horizontal for x in path] + [v % q for v in vertical]


def decode(rows, vertical, t, q):
    lists = [[], [], []]
    for i, branch in enumerate(BRANCHES):
        for j in branch:
            count = (t, t, 1, t, 1)[j]
            lists[i].extend(sum(vals) % q for vals in zip(*(r[:count] for r in rows[j])))
    total = repeated_totals(lists, q, t)
    row_totals = [total[0], total[1], total[1], total[2], total[2]]
    candidates = []
    for replies, row_total in zip(rows, row_totals):
        feasible = set()
        for indices in combinations(range(4), 3):
            missing = 6-sum(indices)
            for chosen in product(*(set(replies[i]) for i in indices)):
                new_row = [0, 0, 0, 0]
                for i, val in zip(indices, chosen):
                    new_row[i] = val
                new_row[missing] = (row_total-sum(chosen)) % q
                cost = sum(x != val for val, observed in zip(new_row, replies) for x in observed)
                if cost <= t:
                    feasible.add(tuple(new_row))
        assert feasible
        candidates.append(feasible)
    ambiguous = [i for i, choices in enumerate(candidates) if len(choices) > 1]
    assert len(ambiguous) <= 1
    if ambiguous:
        i, = ambiguous
        v = next(v for v in EDGES[i] if v in (0, 1))
        def contribution(vertex, edge, row):
            return (int(vertex == edge[0])-int(vertex == edge[1])) * (row[0]+row[1])
        outside = sum(contribution(v, edge, next(iter(choices)))
                      for j, (edge, choices) in enumerate(zip(EDGES, candidates)) if j != i)
        candidates[i] = {row for row in candidates[i]
                         if (outside + contribution(v, EDGES[i], row)) % q == vertical[v]}
    assert all(len(choices) == 1 for choices in candidates)
    return tuple(next(iter(choices)) for choices in candidates), bool(ambiguous)


def check_decoders():
    rng = random.Random(813621)
    checks = ambiguous = 0
    for t, q in ((1, 4), (1, 9), (2, 4), (3, 8), (4, 9), (7, 25)):
        _, _, _, _, paths, _ = stretch.stretched(4, EDGES, t)
        paths_by_row = [paths[i:i+4] for i in range(0, len(paths), 4)]
        lengths = [(t, t+1, t, t+1)] * len(EDGES)
        width = sum(map(sum, lengths))
        queried = list(range(width)) + [width, width + 1]
        for _ in range(15):
            x, y = (rng.randrange(q) for _ in range(2))
            row_total = [(-x-y) % q, x, x, y, y]
            truth = []
            for total in row_total:
                head = [rng.randrange(q) for _ in range(3)]
                truth.append(tuple(head + [(total-sum(head)) % q]))
            ideal = physical_word(4, paths_by_row, truth, q)
            fixed_cases = [()]
            if t == 1:
                fixed_cases += [((i, d),) for i in queried for d in range(1, q)]
            else:
                # Imitate a competing row differing on U and L. The vertical
                # will distinguish them once the entire budget is spent.
                for row in range(len(EDGES)):
                    for start in (0, 2*t+1):
                        offset = row*(4*t+2)+start
                        fixed_cases.append(tuple((offset+j, (1 if start == 0 else -1) % q)
                                                 for j in range(t)))
                fixed_cases += [tuple((i, rng.randrange(1, q)) for i in rng.sample(queried, r))
                                for r in range(1, t+1) for _ in range(15)]
            for errors in fixed_cases:
                observed = ideal[:]
                for i, d in errors:
                    observed[i] = (observed[i]+d) % q
                rows = []
                pos = 0
                for lens in lengths:
                    row = []
                    for length in lens:
                        row.append(observed[pos:pos+length])
                        pos += length
                    rows.append(row)
                found, was_ambiguous = decode(rows, observed[width:], t, q)
                assert tuple(truth) == found
                checks += 1
                ambiguous += was_ambiguous
    assert ambiguous
    print(f'{checks} exact static-transcript decoder checks, {ambiguous} requiring a vertical')


def check_smith_fold():
    cases = 0
    for p, k in ((2, 3), (3, 2), (5, 2)):
        q = p**k
        for d in range(1, 2*q+1):
            kernel = [(x, y) for x, y in product(range(q), repeat=2)
                      if (x+y) % q == (x+(1-d)*y) % q == 0]
            order = gcd(d, q)
            assert set(kernel) == {((-h) % q, h) for h in range(0, q, q//order)}
            if order > 1:
                for alpha, beta in product(range(p), repeat=2):
                    values = {(alpha*x+beta*y) % q for x, y in kernel}
                    assert (len(values) == order) == ((beta-alpha) % p != 0)
            cases += 1
    print(f'{cases} exact folded Smith-kernel checks')


def det3(a, b, c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
               for i in range(3))


def compose(g, h):
    return tuple(g[i] for i in h)


def inverse(g):
    return tuple(g.index(i) for i in range(len(g)))


def check_simplicial(p, k, t):
    size, scalar_gains, _, _, paths, _ = stretch.stretched(4, EDGES, t)
    gains = mark_labels(scalar_gains, paths)
    tree = prior.spanning_tree(size, [edge for edge, gain in scalar_gains.items() if gain == 0])
    bottom = set(gains)
    circuits = []
    for a, b in sorted(bottom-tree):
        walk = [a] + prior.tree_path(prior.adjacency(size, tree), b, a)
        vector = [0, 0, 0]
        for v, w in zip(walk, walk[1:]):
            for i, gain in enumerate(gains[prior.edge(v, w)]):
                vector[i] += gain if v < w else -gain
        circuits.append((walk, vector))

    circles = []
    previous = 0
    family_size = 1 + k * (p.bit_length()-1)
    for _ in range(3*family_size):
        node = size + 3*len(circles)
        circles.append([node, node+1, node+2, node])
        connector = prior.edge(previous, node)
        tree.update((connector, (node, node+1), (node+1, node+2)))
        bottom.update((connector, (node, node+1), (node+1, node+2), (node, node+2)))
        previous = node
    width = size + 3*len(circles)
    tree_graph = prior.adjacency(width, tree)

    def at_root(walk):
        path = prior.tree_path(tree_graph, 0, walk[0])
        return path[:-1] + walk + path[-2::-1]

    def concatenate(walks):
        return [vertex for walk in walks for vertex in walk[:-1]]

    words, survivors, penultimate = [], [], []
    for root in range(0, len(circles), family_size):
        survivors.append(circles[root])
        j = root
        for stage in range(k):
            first = j
            if stage == k-1:
                penultimate.append(first)
            for bit in bin(p)[3:]:
                factors = [circles[j], circles[j]]
                if bit == '1':
                    factors.append(circles[first])
                j += 1
                words.append(concatenate(map(at_root, factors + [circles[j][::-1]])))
        words.append(at_root(circles[j])[:-1])

    def compensator(vector):
        return [at_root(circles[j][::-1] if value > 0 else circles[j])
                for j, value in zip(penultimate, vector) for _ in range(abs(value))]

    s, a = circuits[0]
    v, b = circuits[1]
    s, v = at_root(s), at_root(v)
    words.append(concatenate([s, v, s, v, s[::-1], s[::-1], s[::-1]] +
                             compensator([-h+2*j for h, j in zip(a, b)])))
    words.append(concatenate([s]*3 + [v[::-1]]*5 +
                             compensator([3*h-5*j for h, j in zip(a, b)])))
    for walk, vector in circuits[2:]:
        words.append(concatenate([at_root(walk)] + compensator(vector)))

    identity = tuple(range(5))
    s_label = (2, 1, 4, 3, 0)
    t_label = compose(inverse(s_label), (1, 0, 3, 2, 4))
    group = {identity}
    changed = True
    while changed:
        generated = group | {compose(g, h) for g in group for h in (s_label, t_label)}
        changed = len(group) != len(generated)
        group = generated
    assert len(group) == 60
    oriented_chords = {tuple(circuits[i][0][:2]): label
                       for i, label in enumerate((s_label, t_label))}
    for word in words:
        value = identity
        for a, b in zip(word, word[1:]+word[:1]):
            assert prior.edge(a, b) in bottom
            label = oriented_chords.get((a, b), inverse(oriented_chords.get((b, a), identity)))
            value = compose(value, label)
        assert value == identity

    original_word_data = prior.word_data
    prior.word_data = lambda *_: (width, bottom, words, circuits, survivors)
    try:
        n, edges, faces, _, _ = prior.make_complex(4, EDGES, p, k)
    finally:
        prior.word_data = original_word_data
    ambient_tree = prior.spanning_tree(n, edges)
    chord_pos = {edge: i for i, edge in enumerate(sorted(edges-ambient_tree))}

    def coordinates(walk):
        result = defaultdict(int)
        for a, b in zip(walk, walk[1:]):
            edge = prior.edge(a, b)
            if edge in chord_pos:
                result[chord_pos[edge]] += 1 if a < b else -1
        return {i: value for i, value in result.items() if value}

    def reduce_vector(vector, pivots):
        for pivot, relation in pivots.items():
            scale = vector.get(pivot, 0)
            if scale:
                for i, value in relation.items():
                    value = vector.get(i, 0)-scale*value
                    if value:
                        vector[i] = value
                    else:
                        vector.pop(i, None)
        return vector

    pivots = {}
    columns = [coordinates((*face, face[0])) for face in faces]
    while columns:
        start = len(pivots)
        keep = []
        for column in columns:
            column = reduce_vector(column, pivots)
            units = [i for i, value in column.items() if abs(value) == 1]
            if units:
                pivot = max(units)
                pivots[pivot] = {i: column[pivot]*value for i, value in column.items()}
            elif column:
                keep.append(column)
        columns = keep
        if start == len(pivots):
            break
    free = sorted(set(range(len(chord_pos)))-pivots.keys())
    assert len(free) == 3
    modulus = p**k
    residual = [tuple(col.get(i, 0) for i in free) for col in columns]
    assert all(v % modulus == 0 for col in residual for v in col)
    residual = {tuple(v//modulus for v in col) for col in residual}
    assert gcd(*(det3(*triple) for triple in combinations(residual, 3))) == 1

    def reduced(walk):
        vector = reduce_vector(coordinates(walk), pivots)
        return tuple(vector.get(i, 0) for i in free)

    survivor_columns = [reduced(walk) for walk in survivors]
    assert gcd(det3(*survivor_columns), modulus) == 1
    for walk, gain in circuits:
        expected = [p**(k-1)*sum(a*col[i] for a, col in zip(gain, survivor_columns))
                    for i in range(3)]
        assert all((a-b) % modulus == 0 for a, b in zip(expected, reduced(walk)))
    print(f'Simplicial p={p}, k={k}, t={t}: {n} vertices, {len(faces)} triangles, '
          f'Smith factors {modulus} x 3, {len(circuits)} marked circuits, A5 relators checked')


def check_adaptive_four_errors():
    reference = source / 'mask-four-short-cycle-decision' / 'replay.py'
    spec = spec_from_file_location('short_cycle_reference', reference)
    short = module_from_spec(spec)
    spec.loader.exec_module(short)
    # The two square cycles share edge 0. Edge 7 is a tree attachment.
    edges = [(0, 1), (0, 2), (2, 3), (3, 1), (0, 4), (4, 5), (5, 1), (3, 6)]
    n = 7

    def decode_four(query, modulus):
        read, vertical, _, _, _ = short.probe_functions(edges, n, query)

        def horizontal(e, kind):
            return read(e, kind) % modulus

        prefixes = [[(kind, horizontal(e, kind)) for kind in range(4)]
                    for e in range(len(edges))]
        sums = [sum(value for _, value in prefix) % modulus for prefix in prefixes]
        flags = set()
        syndrome = short.incidence(edges, sums, n, modulus)
        reserve = None
        total_vectors = [((-x-y) % modulus, x, x, x, y, y, y, 0)
                         for x, y in product(range(modulus), repeat=2)]

        def possible():
            costs = [short.row_costs(prefix, modulus) for prefix in prefixes]
            return [totals for totals in total_vectors
                    if sum(by_sum.get(v, default) for v, (default, by_sum) in zip(totals, costs)) <= 4]

        def screen(e, known):
            if known is not None and sums[e] != known[e]:
                flags.add(e)
                return
            for kind in short.SCREEN[4:]:
                value = horizontal(e, kind)
                prefixes[e].append((kind, value))
                if value != prefixes[e][kind][1]:
                    flags.add(e)
                    return

        compatible = possible()
        assert compatible
        if len(compatible) == 1:
            for e in range(len(edges)):
                screen(e, compatible[0])
        else:
            if sum(value != 0 for value in syndrome) == 2:
                reserve = next((i for i, (u, v) in enumerate(edges)
                                if syndrome[u] and syndrome[v]), None)
            for e in range(len(edges)):
                if e != reserve:
                    screen(e, None)
            if reserve is not None:
                compatible = possible()
                assert compatible
                screen(reserve, compatible[0] if len(compatible) == 1 else None)
        compatible = possible()
        assert compatible
        if len(compatible) == 1:
            answer = short.finish_known(edges, n, prefixes, compatible[0], flags,
                                        horizontal, vertical, modulus)
            return answer, 'known'
        gain = 0
        for e, prefix in enumerate(prefixes):
            u, _, _, q = [value for _, value in prefix[:4]]
            if e in flags:
                kind = prefix[-1][0]
                observed = [value for j, value in prefix if j == kind]
                if len(observed) == 2:
                    observed.append(horizontal(e, kind))
                assert len(observed) == 3
                value, count = Counter(observed).most_common(1)[0]
                assert count >= 2
                if kind == 0:
                    u = value
                if kind == 3:
                    q = value
            gain += u + q
        return gain % modulus, 'saturated'

    _, _, signs, chains, vertical = short.probe_functions(edges, n, lambda _: None)

    def replay(rows, modulus, errors):
        word, _, _ = short.integer_word(edges, n, rows)
        seen = set()

        def query(edge):
            assert edge not in seen
            seen.add(edge)
            return (word[edge]+errors.get(edge, 0)) % modulus

        answer, branch = decode_four(query, modulus)
        assert answer == sum(row[0]+row[3] for row in rows) % modulus
        assert len(seen) <= 10*len(edges)+5
        return branch

    rng = random.Random(317731)
    checked = Counter()
    for modulus in (9, 25):
        rows = [(0, 0, 0, 0)]*len(edges)
        # Two wrong unanimous P paths on one four-cycle. A candidate in
        # which the other two rows are wrong spends four errors as well.
        errors = {edge: sign*signs[edge] for row, sign in ((0, 1), (1, -1))
                  for edge in chains[4*row+1][:2]}
        assert replay(rows, modulus, errors) == 'saturated'
        checked['saturated'] += 1
        # A repeat flag on each of the four square rows. The true and
        # alternate total each explain all four flags with one error per row.
        errors = {chains[4*row+1][1]: sign*signs[chains[4*row+1][1]]
                  for row, sign in enumerate((1, -1, -1, -1))}
        assert replay(rows, modulus, errors) == 'saturated'
        checked['saturated'] += 1
        # All four errors on the shared row, and one error on every other
        # possible row in turn, to exercise deferred sum and repeat flags.
        for e in range(len(edges)):
            errors = {first: signs[first] for chain in chains[4*e:4*e+4]
                      for first in chain[:1]}
            checked[replay(rows, modulus, errors)] += 1
        for error_count in range(5):
            for _ in range(16):
                x, y = (rng.randrange(modulus) for _ in range(2))
                totals = (-x-y, x, x, x, y, y, y, 0)
                rows = []
                for total in totals:
                    first = [rng.randrange(modulus) for _ in range(3)]
                    rows.append(tuple(first+[total-sum(first)]))
                support = rng.sample(list(signs)+list(vertical), error_count)
                errors = {edge: rng.randrange(1, modulus) for edge in support}
                checked[replay(rows, modulus, errors)] += 1
    print(f'{sum(checked.values())} adaptive four-error transcripts, '
          f'{checked["saturated"]} with distinct compatible total vectors')


if __name__ == '__main__':
    check_distances()
    check_decoders()
    check_smith_fold()
    check_adaptive_four_errors()
    check_simplicial(2, 2, 1)
    check_simplicial(3, 2, 2)
    print('ALL EXACT REPLAY ASSERTIONS PASSED')
