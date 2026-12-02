"""Finite incidence/character checks for the all-prime Smith circuit.

Run with Python >=3.12.  No repository, network, Lean, or third-party imports.
The general proof is in proof.txt; finite checks are not its replacement.
"""
from collections import Counter, defaultdict, deque
import json
import sys


class Graph:
    def __init__(self):
        self.names = {}
        self.edges = []
        self.gain = []

    def vertex(self, name):
        if name not in self.names:
            self.names[name] = len(self.names)
        return self.names[name]

    def edge(self, a, b, gain=0):
        self.edges.append((a, b))
        self.gain.append(gain)
        return len(self.edges) - 1


def reverse(walk):
    return [(e, -s) for e, s in reversed(walk)]


def build(p, k):
    assert p >= 2 and all(p % d for d in range(2, int(p ** 0.5) + 1))
    assert k >= 2
    g = p.bit_length() - 1 + p.bit_count() - 1
    r, modulus = 3 * g - 1, p ** k
    M, L = k * r, k * r + 23
    G = Graph()
    for v in "abcd":
        for layer in "+-":
            G.vertex(v + layer)
    root = G.names["a+"]
    verticals = {v: G.edge(G.names[v + "-"], G.names[v + "+"])
                 for v in "abcd"}
    paths = {}
    for row, (a, b) in enumerate((("a", "b"), ("a", "c"),
                                  ("c", "b"), ("a", "d"), ("d", "b"))):
        for kind, length, layer in (("U", 4, "+"), ("P", 5, "+"),
                                     ("L", 4, "-"), ("Q", 5, "-")):
            vs = [G.names[a + layer]]
            vs += [G.vertex((row, kind, n)) for n in range(1, length)]
            vs += [G.names[b + layer]]
            paths[row, kind] = [G.edge(vs[n], vs[n + 1],
                                      int(kind in "UQ" and n == 0))
                                for n in range(length)]
    assert len(G.names) == 78 and len(G.edges) == 94
    parent = list(range(78))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    tree = set()

    def insert(e):
        a, b = map(find, G.edges[e])
        if a != b:
            parent[a] = b
            tree.add(e)

    prescribed = paths[0, "U"][1:] + paths[0, "P"]
    prescribed += paths[1, "Q"][1:] + paths[1, "L"] + [verticals["a"]]
    for e in prescribed:
        insert(e)
    assert len(tree) == len(prescribed)
    for e, gain in enumerate(G.gain):
        if not gain:
            insert(e)
    assert len(tree) == 77
    adjacency = defaultdict(list)
    for e in tree:
        a, b = G.edges[e]
        adjacency[a].append((b, e, 1))
        adjacency[b].append((a, e, -1))
    treepath = {root: []}
    todo = [root]
    for a in todo:
        for b, e, sign in adjacency[a]:
            if b not in treepath:
                treepath[b] = treepath[a] + [(e, sign)]
                todo.append(b)
    maskloops = {}
    for e, (a, b) in enumerate(G.edges):
        if e not in tree:
            maskloops[e] = treepath[a] + [(e, 1)] + reverse(treepath[b])
    s, v = paths[0, "U"][0], paths[1, "Q"][0]
    assert len(maskloops[s]) == 9 and len(maskloops[v]) == 11
    assert len(maskloops) == 17 and sum(G.gain[e] for e in maskloops) == 10
    bottom_labels = [gain * p ** (k - 1) for gain in G.gain]
    circles, loopwalks, exponents = {}, {}, {}
    stem, last = [], root
    for q in range(M + 1):
        a, b, c = [G.vertex(("circle", q, n)) for n in range(3)]
        stem = stem + [(G.edge(last, a), 1)]
        es = [G.edge(a, b), G.edge(b, c), G.edge(c, a)]
        circles[q] = (a, b, c)
        loopwalks[q] = stem + [(e, 1) for e in es] + reverse(stem)
        assert len(loopwalks[q]) == 2 * q + 5
        bottom_labels += [0, 0, 0, 0]
        last = a
    arithmetic = []
    arithmetic_occurrences = Counter()
    for stage in range(1, k + 1):
        gates, values, current = [], {0: 1}, 0
        for bit in bin(p)[3:]:
            out = len(values)
            values[out] = 2 * values[current]
            gates.append((current, current, out))
            current = out
            if bit == "1":
                out = len(values)
                values[out] = values[current] + 1
                gates.append((current, 0, out))
                current = out
        assert len(gates) == g and values[current] == p
        slots = defaultdict(list)
        for gi, gate in enumerate(gates):
            for position, symbol in enumerate(gate):
                slots[symbol].append((gi, position))
        port_at, equalities = {}, []
        next_port = (stage - 1) * r + 1
        for symbol in values:
            ports = []
            for si, slot in enumerate(slots[symbol]):
                if symbol == 0 and si == 0:
                    port = (stage - 1) * r
                elif symbol == current:
                    assert len(slots[symbol]) == 1
                    port = stage * r
                else:
                    port = next_port
                    next_port += 1
                port_at[slot] = port
                ports.append(port)
                value = values[symbol] * p ** (stage - 1)
                assert port not in exponents or exponents[port] == value
                exponents[port] = value
            equalities += [[(a, 1), (b, -1)] for a, b in zip(ports, ports[1:])]
        assert next_port == stage * r
        words = [[(port_at[gi, j], sign) for j, sign in enumerate((1, 1, -1))]
                 for gi in range(g)] + equalities
        assert len(equalities) == 2 * g - 1 and len(words) == r
        for word in words:
            assert len({q for q, sign in word}) == len(word)
            assert sum(sign * exponents[q] for q, sign in word) == 0
            arithmetic_occurrences.update(q for q, sign in word)
        arithmetic += words
    assert max(arithmetic_occurrences.values()) <= 3
    assert arithmetic_occurrences[0] == 2 and arithmetic_occurrences[M] == 1
    for q in range(M + 1):
        # Last edge of the three-edge circle carries the exponent.
        e, sign = loopwalks[q][q + 3]
        assert sign == 1
        bottom_labels[e] = exponents[q]
    assert len(bottom_labels) == len(G.edges) == 98 + 4 * M
    for q in range(M):
        stage = q // r
        assert exponents[q] % p ** stage == 0
        assert 1 <= exponents[q] // p ** stage < p

    def namedword(terms):
        walk = []
        for name, sign in terms:
            if isinstance(name, tuple):
                part = loopwalks[name[1]]
            else:
                part = maskloops[name]
            walk += part if sign == 1 else reverse(part)
        return walk

    xref = ("x", (k - 1) * r)
    mixed1 = [(s, 1), (v, 1)] * 2 + [(s, -1)] * 3 + [(xref, -1)]
    mixed2 = [(s, 1)] * 3 + [(v, -1)] * 5 + [(xref, 1)] * 2
    rimwalks = [namedword(mixed1), namedword(mixed2)]
    for e in maskloops:
        if e not in (s, v):
            terms = [(e, 1)] + ([(xref, -1)] if G.gain[e] else [])
            rimwalks.append(namedword(terms))
    for word in arithmetic:
        walk = []
        for q, sign in word:
            walk += loopwalks[q] if sign == 1 else reverse(loopwalks[q])
        rimwalks.append(walk)
    rimwalks.append(loopwalks[M])
    assert len(rimwalks) == M + 18
    length_sum = sum(map(len, rimwalks))
    assert length_sum <= 3 * M * M + 52 * M - 36 * r + 2569
    j = 1
    bottom_n = len(G.names)
    edge_values, faces = {}, set()

    def at(vv, h):
        return h * bottom_n + vv

    def edge(a, b, value):
        if a > b:
            a, b, value = b, a, -value
        key, value = (a, b), value % modulus
        assert key not in edge_values or edge_values[key] == value
        edge_values[key] = value

    def value(a, b):
        return edge_values[a, b] if a < b else -edge_values[b, a]

    def triangle(a, b, c):
        key = tuple(sorted((a, b, c)))
        assert len(set(key)) == 3 and key not in faces
        faces.add(key)

    for h in range(L + 1):
        for e, (a, b) in enumerate(G.edges):
            edge(at(a, h), at(b, h), bottom_labels[e])
    for h in range(L):
        for vv in range(bottom_n):
            edge(at(vv, h), at(vv, h + 1), 0)
        for e, (a, b) in enumerate(G.edges):
            aa, bb, cc, dd = at(a, h), at(b, h), at(a, h + 1), at(b, h + 1)
            edge(aa, dd, bottom_labels[e])
            triangle(aa, bb, dd)
            triangle(aa, dd, cc)
    next_vertex = bottom_n * (L + 1)
    for h, walk in enumerate(rimwalks, 6):
        boundary, prefix, where, running = [], [], root, 0
        for e, sign in walk:
            a, b = G.edges[e]
            if sign == -1:
                a, b = b, a
            assert where == a
            boundary.append(at(a, h))
            prefix.append(running % modulus)
            running += sign * bottom_labels[e]
            where = b
        assert where == root and running % modulus == 0
        ell = len(walk)
        zs = list(range(next_vertex, next_vertex + ell))
        next_vertex += ell

        def local_triangle(vertices, frames):
            for ii in range(3):
                edge(vertices[ii], vertices[(ii + 1) % 3],
                     frames[(ii + 1) % 3] - frames[ii])
            triangle(*vertices)

        for a in range(ell):
            b = (a + 1) % ell
            local_triangle((boundary[a], boundary[b], zs[b]),
                           (prefix[a], prefix[b], prefix[b]))
            local_triangle((boundary[a], zs[b], zs[a]),
                           (prefix[a], prefix[b], prefix[a]))
        polygon, side = deque(range(ell)), False
        while len(polygon) > 3:
            if not side:
                indices = (polygon[-1], polygon[0], polygon[1])
                polygon.popleft()
            else:
                indices = (polygon[-2], polygon[-1], polygon[0])
                polygon.pop()
            local_triangle(tuple(zs[a] for a in indices), tuple(prefix[a] for a in indices))
            side = not side
        local_triangle(tuple(zs[a] for a in polygon), tuple(prefix[a] for a in polygon))
    assert h == L
    old_faces = len(faces)
    for a, b, c in faces:
        assert (value(a, b) + value(b, c) + value(c, a)) % modulus == 0
    original = circles[j * r]
    newface = tuple(sorted(original))
    assert newface not in faces
    triangle(*original)
    F = len(faces)
    assert F == 1 + 2 * len(G.edges) * L + 3 * length_sum - 2 * len(rimwalks)
    assert F <= 17 * M * M + 534 * M - 108 * r + 12180
    assert F <= 90 * (M + 2) * L
    edge_degree, vertex_faces, neighbors = Counter(), Counter(), defaultdict(set)
    for a, b, c in faces:
        vertex_faces.update((a, b, c))
        edge_degree.update((tuple(sorted(e)) for e in ((a, b), (b, c), (c, a))))
    for a, b in edge_values:
        neighbors[a].add(b)
        neighbors[b].add(a)
    assert set(edge_values) == set(edge_degree)
    assert max(edge_degree.values()) <= 22
    assert max(vertex_faces.values()) <= 92
    assert max(map(len, neighbors.values())) <= 66
    assert sum(edge_degree.values()) == 3 * F
    # A degree-two circle vertex at empty height one has link C_6.
    test_vertex = at(circles[0][1], 1)
    link_edges = {tuple(vv for vv in face if vv != test_vertex)
                  for face in faces if test_vertex in face}
    link_neighbors = defaultdict(set)
    for a, b in link_edges:
        link_neighbors[a].add(b)
        link_neighbors[b].add(a)
    assert len(link_edges) == len(link_neighbors) == 6
    assert set(map(len, link_neighbors.values())) == {2}
    connected, frontier = set(), [next(iter(link_neighbors))]
    for vv in frontier:
        if vv not in connected:
            connected.add(vv)
            frontier.extend(link_neighbors[vv] - connected)
    assert len(connected) == 6
    for t in range(1, k + 1):
        assert (value(original[0], original[1]) + value(original[1], original[2])
                + value(original[2], original[0])) % p ** t == p ** j % p ** t
        if t > j:
            witnesses = range(j * r, t * r)
            assert len(witnesses) == r * (t - j)
            charge = 0
            for q in witnesses:
                assert exponents[q] % p ** t != 0
                for height in range(L + 1):
                    a, b, c = [at(vv, height) for vv in circles[q]]
                    degrees = [edge_degree[tuple(sorted(e))]
                               for e in ((a, b), (b, c), (c, a))]
                    assert min(degrees) >= (1 if height in (0, L) else 2)
                    charge += min(degrees)
            assert charge >= 2 * L * r * (t - j)
    return dict(p=p, k=k, g=g, r=r, circles=M + 1, levels=L,
                triangles_before=old_faces, triangles_after=F,
                graph_degree=max(map(len, neighbors.values())),
                triangles_per_vertex=max(vertex_faces.values()),
                triangles_per_edge=max(edge_degree.values()),
                empty_height_degree_two_link="C6 (second normalized adjacency eigenvalue 1/2)",
                witnesses_at_j1_tk=r * (k - 1),
                hamming_lower=2 * L * r * (k - 1) / (3 * F),
                repair_defect_ratio_lower=2 * L * r * (k - 1) / 3)


def main():
    assert sys.version_info >= (3, 12)
    cases = [(2, 2), (3, 3), (5, 3), (17, 2), (257, 2)]
    print(json.dumps({"checks": "passed", "cases": [build(p, k) for p, k in cases]}, indent=2))


if __name__ == "__main__":
    main()
