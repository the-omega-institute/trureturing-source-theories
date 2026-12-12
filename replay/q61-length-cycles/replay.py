"""Exact fixtures using the accepted Q(sqrt(2)) and raw Bob matrices."""

from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "q61-width-cap-219" / "q61-three-next"))
from replay import K, P, N, J, S, Z, matrices

radius = K(5) / 4
p = S
q = K(1)
matrix = matrices(p, q, radius, K(1), K(1), Z)


def raw_step(row, edge):
    return tuple(min(row[i] + matrix[edge][i][j] for i in range(2)) for j in range(2))


def best_score(edges, start, horizon):
    states = {start: {(Z, Z)}}
    for _ in range(horizon):
        next_states = {}
        for source, target, label in edges:
            if source not in states:
                continue
            target_rows = next_states.setdefault(target, set())
            target_rows.update(raw_step(row, label) for row in states[source])
        states = next_states
    return max(min(row) for rows in states.values() for row in rows)


def cycle_edges(size):
    return [(u, (u + 1) % size, letter) for u in range(size) for letter in (P, N)]


def length_graphs(size, edges):
    translation = {(u, v) for u, v, e in edges if e != J}
    reflections = {(u, v) for u, v, e in edges if e == J}
    sites = {v for _, v in reflections}
    power = {(u, u) for u in range(size)}
    seen = set()
    while frozenset(power) not in seen:
        seen.add(frozenset(power))
        graph = {(u, v) for u, w in power if u in sites for z, v in reflections if z == w}
        yield graph
        power = {(u, v) for u, w in power for z, v in translation if z == w}


def has_cycle(graph):
    vertices = {u for edge in graph for u in edge}
    paths = set(graph)
    for _ in vertices:
        if any(u == v for u, v in paths):
            return True
        paths = {(u, v) for u, w in paths for z, v in graph if z == w}
    return False


four = cycle_edges(4) + [(0, 2, J), (2, 0, J)]
three = cycle_edges(3) + [(0, 1, J), (1, 2, J), (2, 0, J), (0, 0, J)]
acyclic = [(0, 1, P), (0, 1, N), (1, 0, J), (0, 0, J)]
separator = [(1, 2, P), (1, 2, N), (0, 1, J), (2, 0, J), (0, 0, J)]
four_lengths = list(length_graphs(4, four))
three_lengths = list(length_graphs(3, three))
assert [bool(g) for g in four_lengths] == [True, False, True, False]
assert all(has_cycle(g) for g in three_lengths)
assert (0, 1) in three_lengths[0] and (1, 0) not in three_lengths[0]
assert [has_cycle(g) for g in list(length_graphs(2, acyclic))[:2]] == [True, True]
assert [has_cycle(g) for g in list(length_graphs(3, separator))[:2]] == [True, False]
checked = []
for blocks in range(1, 13):
    for edges, start, block_length in ((acyclic, 0, 2), (separator, 1, 3)):
        score = best_score(edges, start, block_length * blocks)
        assert K(blocks) - radius / 2 <= score <= K(blocks)
        checked.append((block_length, blocks, score.data()))
print(json.dumps({"pass": True, "raw_horizon_scores": checked}, indent=2))
