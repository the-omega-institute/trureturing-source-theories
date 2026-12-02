"""Exact probe subset and integral simplicial homology replay (stdlib only)."""

from collections import defaultdict
from itertools import combinations
from math import gcd


def edge(u, v):
    return min(u, v), max(u, v)


def make_mask(n, input_edges):
    gains = {}

    def add(u, v, gain):
        pair = edge(u, v)
        assert pair not in gains
        gains[pair] = gain if u < v else -gain
        return pair

    vertical = [add(n + v, v, 0) for v in range(n)]
    forced = []
    size = 2 * n
    for u, v in input_edges:
        w, x = size, size + 1
        size += 2
        forced.extend([
            add(u, v, 1), add(u, w, 0), add(w, v, 0),
            add(n + u, n + v, 0), add(n + u, x, 1), add(x, n + v, 0),
        ])
    return size, gains, vertical, forced


def all_simple_cycles(n, gains):
    neighbors = [[] for _ in range(n)]
    for i, ((u, v), gain) in enumerate(gains.items()):
        neighbors[u].append((v, gain, 1 << i))
        neighbors[v].append((u, -gain, 1 << i))
    result = []

    def extend(path, mask, gain):
        start, end = path[0], path[-1]
        for v, a, bit in neighbors[end]:
            if v == start:
                if len(path) >= 3 and path[1] < end:
                    result.append((mask | bit, gain + a))
            elif v > start and v not in path:
                extend(path + [v], mask | bit, gain + a)

    for v in range(n):
        extend([v], 0, 0)
    assert len({mask for mask, _ in result}) == len(result)
    return result


def replay_subsets(n, input_edges, primes):
    size, gains, vertical, forced = make_mask(n, input_edges)
    indices = {e: 1 << i for i, e in enumerate(gains)}
    forced_bits = sum(indices[e] for e in forced)
    constraints = [indices[vertical[u]] | indices[vertical[v]]
                   for u, v in input_edges]
    cycles = all_simple_cycles(size, gains)
    tau = min(sum((bits >> v) & 1 for v in range(n))
              for bits in range(1 << n)
              if all(bits & ((1 << u) | (1 << v)) for u, v in input_edges))
    for p in primes:
        unbalanced = sorted((mask for mask, gain in cycles if gain % p),
                            key=int.bit_count)
        feasible_count = 0
        optimum = len(gains)
        for probes in range(1 << len(gains)):
            actual = all((probes & cycle).bit_count() >= 3
                         for cycle in unbalanced)
            predicted = (probes & forced_bits == forced_bits and
                         all(probes & pair for pair in constraints))
            assert actual == predicted
            if actual:
                feasible_count += 1
                optimum = min(optimum, probes.bit_count())
        assert optimum == 6 * len(input_edges) + tau
        print(f"J={input_edges}, p={p}: {len(cycles)} simple cycles, "
              f"{len(unbalanced)} unbalanced, {1 << len(gains)} subsets, "
              f"{feasible_count} feasible, tau={tau}, optimum={optimum}")


def adjacency(n, edges):
    neighbors = [[] for _ in range(n)]
    for u, v in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)
    return neighbors


def spanning_tree(n, edges):
    graph = adjacency(n, sorted(edges))
    visited = {0}
    queue = [0]
    tree = set()
    for u in queue:
        for v in graph[u]:
            if v not in visited:
                visited.add(v)
                queue.append(v)
                tree.add(edge(u, v))
    assert len(visited) == n
    return tree


def tree_path(graph, start, end):
    parent = {start: None}
    queue = [start]
    for u in queue:
        if u == end:
            result = [end]
            while parent[result[-1]] is not None:
                result.append(parent[result[-1]])
            return result[::-1]
        for v in graph[u]:
            if v not in parent:
                parent[v] = u
                queue.append(v)
    raise AssertionError("tree path missing")


def word_data(n, input_edges, p, k):
    size, gains, _, _ = make_mask(n, input_edges)
    tree = spanning_tree(size, [e for e, a in gains.items() if a == 0])
    bottom = set(gains)
    circles = []
    previous = 0
    for _ in range(1 + k * (p.bit_length() - 1)):
        anchor = size + 3 * len(circles)
        circle = [anchor, anchor + 1, anchor + 2, anchor]
        bottom.update(edge(u, v) for u, v in zip(circle, circle[1:]))
        connector = edge(previous, anchor)
        bottom.add(connector)
        tree.add(connector)
        circles.append(circle)
        previous = anchor
    width = size + 3 * len(circles)
    paths = adjacency(width, tree)

    def excursion(base, index, sign):
        circle = circles[index][::sign]
        connector = tree_path(paths, base, circle[0])
        return connector[:-1] + circle + connector[-2::-1]

    def based_word(factors):
        return [v for i, sign in factors for v in excursion(0, i, sign)[:-1]]

    words = []
    current = 0
    for stage in range(k):
        first = current
        if stage == k - 1:
            penultimate = first
        for bit in bin(p)[3:]:
            factors = [(current, 1), (current, 1)]
            if bit == '1':
                factors.append((first, 1))
            current += 1
            words.append(based_word(factors + [(current, -1)]))
    words.append(based_word([(current, 1)]))
    circuits = []
    for (u, v), a in gains.items():
        if (u, v) in tree:
            assert a == 0
            continue
        circuit = [u] + tree_path(paths, v, u)
        assert len(set(circuit[:-1])) == len(circuit) - 1
        circuits.append((circuit, a))
        word = circuit[:-1]
        if a:
            word += excursion(u, penultimate, -a)[:-1]
        words.append(word)
    assert all(len(word) >= 3 for word in words)
    assert all(edge(u, v) in bottom for word in words
               for u, v in zip(word, word[1:] + word[:1]))
    return width, bottom, words, circuits, circles[0]


def disc_faces(rim, upper):
    for i in range(len(rim)):
        j = (i + 1) % len(rim)
        yield rim[i], rim[j], upper[j]
        yield rim[i], upper[j], upper[i]
    i, j = 0, len(rim) - 1
    while j > i + 1:
        yield upper[i], upper[i + 1], upper[j]
        i += 1
        if j > i + 1:
            yield upper[i], upper[j - 1], upper[j]
            j -= 1


def make_complex(n, input_edges, p, k):
    width, bottom, words, circuits, survivor = word_data(n, input_edges, p, k)
    levels = len(words)
    edges = {(u + level * width, v + level * width)
             for u, v in bottom for level in range(levels + 1)}
    triangles = []
    for level in range(levels):
        low, high = level * width, (level + 1) * width
        for u, v in sorted(bottom):
            triangles.extend([(low + u, low + v, high + v),
                              (low + u, high + v, high + u)])
    vertices = (levels + 1) * width
    for level, word in enumerate(words, 1):
        rim = [v + level * width for v in word]
        upper = list(range(vertices, vertices + len(rim)))
        vertices += len(rim)
        faces = list(disc_faces(rim, upper))
        assert len(faces) == 3 * len(rim) - 2
        triangles.extend(faces)
    assert all(len(set(t)) == 3 for t in triangles)
    assert len(set(map(frozenset, triangles))) == len(triangles)
    for t in triangles:
        edges.update(edge(u, v) for u, v in zip(t, (*t[1:], t[0])))
    return vertices, edges, triangles, circuits, survivor


def integral_homology(vertices, edges, triangles, circuits, survivor, p, k):
    tree = spanning_tree(vertices, edges)
    chords = sorted(edges - tree)
    indices = {e: i for i, e in enumerate(chords)}

    def coordinates(walk):
        vector = defaultdict(int)
        for u, v in zip(walk, walk[1:]):
            e = edge(u, v)
            if e in indices:
                vector[indices[e]] += 1 if u < v else -1
        return {i: c for i, c in vector.items() if c}

    # Each selected column with coefficient +/-1 eliminates one free
    # generator integrally. No modular or floating point rank test.
    pivots = {}

    def reduce_vector(vector):
        vector = dict(vector)
        for pivot, relation in pivots.items():
            scale = vector.get(pivot, 0)
            if scale:
                for i, c in relation.items():
                    updated = vector.get(i, 0) - scale * c
                    if updated:
                        vector[i] = updated
                    else:
                        vector.pop(i, None)
        return vector

    pending = [coordinates((*face, face[0])) for face in triangles]
    while True:
        old_rank = len(pivots)
        residual = []
        for relation in pending:
            column = reduce_vector(relation)
            if not column:
                continue
            units = [i for i, c in column.items() if abs(c) == 1]
            if units:
                pivot = max(units)
                assert pivot not in pivots
                sign = column[pivot]
                pivots[pivot] = {i: sign * c for i, c in column.items()}
            else:
                residual.append(column)
        pending = residual
        if len(pivots) == old_rank:
            break

    free = set(range(len(chords))) - pivots.keys()
    assert len(free) == 1
    coordinate = free.pop()
    order = 0
    for relation in pending:
        column = reduce_vector(relation)
        assert set(column) <= {coordinate}
        order = gcd(order, column.get(coordinate, 0))
    assert order == p ** k

    def value(walk):
        column = reduce_vector(coordinates(walk))
        assert set(column) <= {coordinate}
        return column.get(coordinate, 0) % order

    x0 = value(survivor)
    assert gcd(x0, order) == 1
    for circuit, gain in circuits:
        target = value(circuit) * pow(x0, -1, order) % order
        assert target == (p ** (k - 1) * gain) % order
        assert target % p == 0
    degree = max(map(len, adjacency(vertices, edges)))
    assert degree <= 58
    print(f"p={p}, k={k}: simplices V/E/F={vertices}/{len(edges)}/{len(triangles)}, "
          f"degree={degree}, H1(Z)=Z/{order}, "
          f"{len(circuits)} mask basis classes checked, x0 generates, "
          "mask image zero over F_p")


if __name__ == '__main__':
    path = [(0, 1), (1, 2)]
    triangle = list(combinations(range(3), 2))
    replay_subsets(3, path, (3, 5, 7))
    replay_subsets(3, triangle, (3, 5))
    for p, k in ((3, 2), (5, 2), (3, 3)):
        integral_homology(*make_complex(3, path, p, k), p, k)
    integral_homology(*make_complex(3, triangle, 3, 2), 3, 2)
