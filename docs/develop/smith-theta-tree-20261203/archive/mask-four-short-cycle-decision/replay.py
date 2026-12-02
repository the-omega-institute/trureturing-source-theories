#!/usr/bin/env python3
"""Replay the unicyclic four-substitution strategy on signed physical edges."""
from collections import Counter, deque
from itertools import product
from pathlib import Path
from random import Random
import sys

SOURCE = Path(__file__).resolve().parent.parent / 'mask-adaptive-four-errors'
sys.path.insert(0, str(SOURCE))
import symbolic_replay as local
from verify import incidence, integer_word, inherited, probe_functions, endpoint_read

SCREEN = local.SCREEN
GAIN_PATHS = (0, 3)


class UnresolvedTriangle(Exception):
    """The observed prefix is outside the certified triangle regimes."""


def oriented_cycle(edges, vertices):
    adjacency = [set() for _ in range(vertices)]
    for i, (u, v) in enumerate(edges):
        adjacency[u].add(i)
        adjacency[v].add(i)
    leaves = deque(v for v in range(vertices) if len(adjacency[v]) == 1)
    while leaves:
        v = leaves.popleft()
        if not adjacency[v]:
            continue
        i = adjacency[v].pop()
        u = next(vertex for vertex in edges[i] if vertex != v)
        adjacency[u].remove(i)
        if len(adjacency[u]) == 1:
            leaves.append(u)
    start = next(v for v in range(vertices) if adjacency[v])
    signs = {}
    v = start
    while True:
        i = next(i for i in adjacency[v] if i not in signs)
        u, w = edges[i]
        signs[i] = 1 if v == u else -1
        v = w if v == u else u
        if v == start:
            break
    assert len(signs) >= 3 and 2 * len(signs) == sum(map(len, adjacency))
    return signs


def row_costs(prefix, modulus):
    """Exact cost at each exceptional sum and a common cost for all other sums."""
    readings = [Counter() for _ in range(4)]
    for j, value in prefix:
        readings[j][value] += 1
    # Leaving a path unconstrained permits any sum and forfeits all its matches.
    best_free = max(sum(max(path.values()) for j, path in enumerate(readings) if j != omit)
                    for omit in range(4))
    default = len(prefix) - best_free
    costs = {}
    for values in product(*readings):
        total = sum(values) % modulus
        cost = len(prefix) - sum(path[value] for path, value in zip(readings, values))
        costs[total] = min(costs.get(total, default), cost)
    return default, costs


def candidate_totals(prefixes, cycle, cycle_budget, modulus):
    rows = {}
    exceptional = set()
    for e, sign in cycle.items():
        fallback, by_sum = row_costs(prefixes[e], modulus)
        oriented = {(sign * s) % modulus: c for s, c in by_sum.items()}
        rows[e] = fallback, oriented
        exceptional.update(oriented)

    def viable(total):
        return (sum(costs.get(total, fallback) for fallback, costs in rows.values())
                <= cycle_budget)

    # A pair suffices to test ambiguity. For an ambiguous square or a saturated
    # triangle, a flagged edge bounds the entire candidate set by two.
    candidates = []
    for total in sorted(exceptional):
        if viable(total):
            candidates.append(total)
            if len(candidates) == 2:
                return candidates
    if sum(fallback for fallback, _ in rows.values()) <= cycle_budget:
        for total in range(modulus):
            if total not in exceptional:
                candidates.append(total)
                if len(candidates) == 2:
                    break
    return candidates


def finish_wrong_clean(prefix, read):
    """Three extra horizontal probes for a wrong, unanimous sum with budget 3."""
    first = [value for _, value in prefix[:4]]
    # Exactly one path changed. On a changed gain path all three old
    # readings are false, so all later probes on any path must be truthful.
    new_u = read(0)
    if new_u != first[0]:
        for kind in (1, 2):
            if read(kind) != first[kind]:
                return first[0] + first[3]
        return new_u + first[3]
    new_q = read(3)
    if new_q != first[3] and read(3) != first[3]:
        return first[0] + new_q
    return first[0] + first[3]


def finish_known(edges, vertices, prefixes, totals, flagged, read, vertical, modulus):
    evidence = {e: (1 if e in flagged else 2)
                for e, prefix in enumerate(prefixes)
                if e in flagged or sum(value for _, value in prefix[:4]) % modulus != totals[e]}
    gain = sum(prefix[0][1] + prefix[3][1] for e, prefix in enumerate(prefixes)
               if e not in evidence)
    upper = [0 if e in evidence else prefix[0][1] + prefix[1][1]
             for e, prefix in enumerate(prefixes)]
    offsets = incidence(edges, upper, vertices, modulus)
    for e, charge in evidence.items():
        prefix = prefixes[e]
        wrong = sum(value for _, value in prefix[:4]) % modulus != totals[e]
        budget = 4 - sum(evidence.values()) + charge
        endpoints = iter(v for v in edges[e]
                         if all(v not in edges[j] for j in evidence if j != e))

        def horizontal(kind):
            return read(e, kind)

        def normalized_vertical():
            return endpoint_read(edges[e], next(endpoints), offsets, vertical, modulus)

        if e not in flagged:
            assert wrong and len(prefix) == 10 and budget <= 3
            gain += (finish_wrong_clean(prefix, horizontal) if budget == 3
                     else prefix[0][1] + prefix[3][1])
        else:
            cap, verticals = {4: (15, 2), 3: (12, 1), 2: (10, 0), 1: (10, 0)}[budget]
            if wrong and len(prefix) > 4:
                assert budget <= 3
                verticals = 0
            gain += local.decode(prefix, totals[e], max(2, budget), cap, horizontal,
                                 normalized_vertical, verticals, modulus)
    return gain % modulus


def row_at_one_error(prefix, target_sum, modulus):
    first = [value for _, value in prefix[:4]]
    shift = (target_sum - sum(first)) % modulus
    if shift:
        kind, reply = prefix[-1]
        assert len(prefix) >= 5 and (reply - first[kind]) % modulus == shift
        first[kind] = reply
    return first


def finish_saturated(prefixes, cycle, candidates, flagged, read, modulus):
    """Both different-total candidates use every unit of the combined budget."""
    repeat_flags = [e for e in cycle if e in flagged]
    total = candidates[0]
    if repeat_flags:
        e = repeat_flags[0]
        kind, _ = prefixes[e][-1]
        reply = read(e, kind)
        total, = (t for t in candidates
                  if row_at_one_error(prefixes[e], cycle[e] * t, modulus)[kind] == reply)
    gain = 0
    for e, prefix in enumerate(prefixes):
        first_gain = prefix[0][1] + prefix[3][1]
        if e in repeat_flags:
            row = row_at_one_error(prefix, cycle[e] * total, modulus)
            gain += row[0] + row[3]
        elif e in flagged and len(prefix) == 4:
            # The bridge has one mismatch and a known zero sum.
            delta = -sum(value for _, value in prefix)
            gain += first_gain + sum(delta for kind in GAIN_PATHS if read(e, kind) != prefix[kind][1])
        else:
            gain += first_gain
    return gain % modulus


def decode(edges, vertices, query, modulus, triangle_policy=None):
    """Adapt the inherited subcubic constructor to the signed probe interface."""
    read, vertical, _, _, _ = probe_functions(edges, vertices, query)
    return decode_oracles(edges, vertices, read, vertical, modulus, triangle_policy)


def decode_oracles(edges, vertices, read_physical, vertical, modulus, triangle_policy=None):
    """Use fresh signed path probes and lower-to-upper vertical probes."""
    cycle = oriented_cycle(edges, vertices)

    def read(e, kind):
        return read_physical(e, kind) % modulus

    prefixes = [None] * len(edges)
    sums = [None] * len(edges)
    flagged = set()

    def initial(e):
        row = [(kind, read(e, kind)) for kind in range(4)]
        prefixes[e] = row
        sums[e] = sum(value for _, value in row) % modulus

    def screen(e, sequence=SCREEN):
        for kind in sequence[4:]:
            reply = read(e, kind)
            prefixes[e].append((kind, reply))
            if reply != prefixes[e][kind][1]:
                flagged.add(e)
                return

    bridges = [e for e in range(len(edges)) if e not in cycle]
    for e in bridges:
        initial(e)
        if sums[e]:
            flagged.add(e)
        else:
            screen(e)
    bridge_flags = len(flagged)
    if len(cycle) == 3 and not bridge_flags and triangle_policy is not None:
        bridge_gain = sum(prefixes[e][0][1] + prefixes[e][3][1] for e in bridges)
        bridge_upper = [0 if e in cycle else prefixes[e][0][1] + prefixes[e][1][1]
                        for e in range(len(edges))]
        offset = incidence(edges, bridge_upper, vertices, modulus)
        index = tuple(cycle)
        cycle_vertices = sorted({v for e in cycle for v in edges[e]})
        labels = {v: j for j, v in enumerate(cycle_vertices)}
        triangle = [tuple(labels[v] for v in edges[i]) for i in index]

        def triangle_horizontal(i, kind):
            return read(index[i], kind)

        def triangle_vertical(i):
            vertex = cycle_vertices[i]
            return (vertical(vertex) + offset[vertex]) % modulus

        result = triangle_policy(triangle, triangle_horizontal, triangle_vertical, modulus)
        return (result + bridge_gain) % modulus, 'triangle simulation'

    outside_cost = 0
    for e in bridges:
        fallback, exceptional = row_costs(prefixes[e], modulus)
        outside_cost += exceptional.get(0, fallback)
    for e in cycle:
        initial(e)

    def candidates():
        return candidate_totals(prefixes, cycle, 4 - outside_cost, modulus)

    def complete(t, branch):
        totals = [(cycle.get(e, 0) * t) % modulus for e in range(len(edges))]
        return (finish_known(edges, vertices, prefixes, totals, flagged, read, vertical, modulus),
                branch)

    first_candidates = candidates()
    assert first_candidates
    if len(first_candidates) == 1:
        t = first_candidates[0]
        for e, sign in cycle.items():
            if sums[e] == sign * t % modulus:
                screen(e)
            else:
                flagged.add(e)
        return complete(t, 'early unique')

    multiplicity = Counter(cycle[e] * sums[e] % modulus for e in cycle)
    protected = next((e for e in cycle if multiplicity[cycle[e] * sums[e] % modulus] == 1
                      and max(multiplicity.values()) == len(cycle) - 1), None)
    others = [e for e in cycle if e != protected]
    if len(cycle) == 3 and not bridge_flags and protected is not None:
        # The asymmetric unanimous branch reuses the earlier 12/8 allocation.
        for e, sequence in zip(others, ((0, 1, 2, 3) * 3, (0, 1, 2, 3) * 2)):
            screen(e, sequence)
            if e in flagged:
                raise UnresolvedTriangle('asymmetric majority screen disagreed')
        t, = candidates()
        flagged.add(protected)
        return complete(t, 'triangle asymmetric unanimous')

    for e in others:
        screen(e)
    if protected is not None:
        possible = candidates()
        if len(possible) == 1:
            t = possible[0]
            if sums[protected] != cycle[protected] * t % modulus:
                flagged.add(protected)
            else:
                screen(protected)
            return complete(t, 'protected unique')
        assert flagged
        screen(protected)

    possible = candidates()
    assert possible
    if len(possible) == 1:
        return complete(possible[0], 'late unique')
    if len(cycle) == 4 or bridge_flags:
        assert len(cycle) == 4 and not bridge_flags or len(cycle) == 3 and bridge_flags == 1
        return (finish_saturated(prefixes, cycle, possible, flagged, read, modulus),
                'saturated')
    assert len(cycle) == 3
    if not flagged:
        gain = sum(row[0][1] + row[3][1] for row in prefixes)
        return gain % modulus, 'triangle distinct unanimous'
    raise UnresolvedTriangle('triangle total ambiguity after a repeat flag')


def verify_local():
    checked = 0
    for budget, cap in ((2, 10), (3, 12)):
        for wrong in (False, True):
            state = local.start(budget, 0)
            for length, kind in enumerate(SCREEN[3:], 4):
                remaining, families, fresh, unequal = state
                options = local.branches(families, kind, fresh, unequal, budget)
                assert options is not None
                expected = None if wrong and length == 4 else (1,) if wrong and kind == 3 else ()
                remaining = local.consume(remaining, kind)
                for value, child in options:
                    if value != expected and not (length == 4 and (wrong or budget == 3)):
                        # The length-four budget-three case uses one endpoint.
                        assert local.strategy(remaining, cap - length, *child, budget) is not None
                        checked += 1
                    if value == expected:
                        state = (remaining, *child)
            if budget == 2:
                target, = local.targets(state[1])
                assert target == ((-1,) if wrong else ())
            local.strategy.cache_clear()
    print(f'{checked} symbolic horizontal completions, including every equality branch after a wrong sum.')


def verify_row_calculations():
    checked = 0
    for modulus in (3, 9, 25):
        prefix = [(kind, 0) for kind in SCREEN]
        remaining = (1, 3, 2, 2)
        labels = [(kind, copy) for kind, capacity in enumerate(remaining)
                  for copy in range(capacity)]
        for changed in range(4):
            for difference in range(1, modulus):
                honest = [difference if kind == changed else 0 for kind in range(4)]
                words = [{}]
                if changed not in GAIN_PATHS:
                    words += [{label: value} for label in labels for value in range(modulus)
                              if value != honest[label[0]]]
                for word in words:
                    used = Counter()

                    def read(kind):
                        key = (kind, used[kind])
                        assert key in labels
                        used[kind] += 1
                        return word.get(key, honest[kind])

                    assert finish_wrong_clean(prefix, read) == honest[0] + honest[3]
                    assert sum(used.values()) <= 3
                    checked += 1

    modulus = 3
    possible_rows = list(product(range(modulus), repeat=4))
    for first in possible_rows:
        for flag in range(4, len(SCREEN) + 1):
            for shift in (1, 2):
                prefix = [(kind, (first[kind] + (shift if j + 1 == flag > 4 else 0)) % modulus)
                          for j, kind in enumerate(SCREEN[:flag])]
                fallback, exceptional = row_costs(prefix, modulus)
                for target in range(modulus):
                    exact = min(sum(row[kind] != value for kind, value in prefix)
                                for row in possible_rows if sum(row) % modulus == target)
                    assert exceptional.get(target, fallback) == exact
    print(f'{checked} unanimous wrong-sum finish cases and exhaustive ternary row-cost tables checked.')


def check_case(edges, vertices, rows, errors, modulus):
    word, chains, verticals = integer_word(edges, vertices, rows)
    changed = {}
    _, _, signs, _, _ = probe_functions(edges, vertices, lambda _: None)
    for e, kind, copy, delta in errors:
        physical = verticals[e] if kind is None else chains[4 * e + kind][copy]
        assert physical not in changed
        # Use path orientation for horizontal deltas supplied to the fixture.
        changed[physical] = delta if kind is None else delta * signs[physical]
    seen = {}

    def query(physical):
        assert physical not in seen
        seen[physical] = (word[physical] + changed.get(physical, 0)) % modulus
        return seen[physical]

    gain, branch = decode(edges, vertices, query, modulus)
    assert gain == sum(row[0] + row[3] for row in rows) % modulus
    assert len(seen) <= 10 * len(edges) + 5
    return branch, seen


def verify_physical():
    square = [(0, 1), (1, 2), (2, 3), (3, 0)]
    triangle_tree = [(0, 1), (1, 2), (2, 0), (1, 3)]
    for modulus, step in ((9, 1), (9, 3), (25, 5), (27, 9)):
        for edges, errors, alternate in (
            (square, ((0, 0, 0, step), (1, 1, 1, step),
                      (3, 1, 0, step), (3, 1, 1, step)),
             [(step, 0, 0, 0)] + [(0, step, 0, 0)] * 3),
            (triangle_tree, ((0, 0, 0, step), (2, 1, 0, step),
                             (2, 1, 1, step), (3, 1, 0, step)),
             [(step, 0, 0, 0), (0, step, 0, 0), (0, step, 0, 0), (0, 0, 0, 0)]),
        ):
            branch, seen = check_case(edges, 4, [(0, 0, 0, 0)] * len(edges), errors, modulus)
            assert branch == 'saturated'
            alt_word, chains, _ = integer_word(edges, 4, alternate)
            discriminator = chains[0][2]
            assert (sum(alt_word[edge] % modulus != value for edge, value in seen.items())
                    == 5)
            prefix = list(seen.items())[:list(seen).index(discriminator)]
            assert sum(alt_word[edge] % modulus != value for edge, value in prefix) == 4

    triangle = [(0, 1), (1, 2), (2, 0)]
    assert check_case(triangle, 3, [(0, 0, 0, 0)] * 3, ((2, 0, 0, 1),), 9)[0] == (
        'triangle asymmetric unanimous')
    two_corrections = ((1, 1, 0, 1), (1, 1, 1, 1), (2, 2, 0, 2), (2, 2, 1, 2))
    assert check_case(triangle, 3, [(0, 0, 0, 0)] * 3, two_corrections, 9)[0] == (
        'triangle distinct unanimous')

    rng = Random(35146)
    counts = Counter()
    triangle_skipped = 0
    for length in (3, 4, 5, 6, 7, 8, 9):
        edges = [(i, (i + 1) % length) if i % 2 else ((i + 1) % length, i)
                 for i in range(length)]
        edges += [(1, length), (length, length + 1), (0, length + 2)]
        vertices = length + 3
        orientation = oriented_cycle(edges, vertices)
        for modulus in (9, 25, 27):
            for repeat in range(160):
                t = rng.randrange(-2 * modulus, 2 * modulus)
                rows = []
                for i in range(len(edges)):
                    values = tuple(rng.randrange(-modulus, modulus) for _ in range(3))
                    rows.append((*values, t * orientation.get(i, 0) - sum(values)))
                positions = [(e, j, z) for e in range(len(edges))
                             for j, cap in enumerate(local.CAPACITY[:4]) for z in range(cap)]
                positions.extend((v, None, 0) for v in range(vertices))
                errors = [(*position, rng.randrange(1, modulus)) for position in
                          rng.sample(positions, repeat % 5)]
                try:
                    branch, _ = check_case(edges, vertices, rows, errors, modulus)
                except UnresolvedTriangle:
                    assert length == 3
                    triangle_skipped += 1
                else:
                    counts[branch] += 1
    print(f'Signed physical replay: {sum(counts.values())} decoded samples; '
          f'{triangle_skipped} triangle samples outside the certified regimes; {dict(counts)}.')
    print('Explicit square and triangle transcripts saturated the combined radius-eight budget.')


def verify_bridge_simulation():
    edges = [(1, 0), (2, 1), (0, 2), (0, 3), (3, 4)]
    vertices = 5
    rows = [(2, -1, 1, 3), (3, 2, -2, 2), (0, -2, 4, 3),
            (2, 1, -2, -1), (-1, -2, 1, 2)]
    word, chains, verticals = integer_word(edges, vertices, rows)
    bare, _, bare_verticals = integer_word(edges[:3], 3, rows[:3])
    _, _, signs, _, _ = probe_functions(edges, vertices, lambda _: None)
    modulus = 27
    seen = set()
    corruption_cases = (
        {edge: signs[edge] * step for kind, step in ((1, 9), (2, -9))
         for edge in chains[4 * 3 + kind][:2]},
        {verticals[v]: 8 for v in range(3)}
        | {chains[0][0]: 4},
    )
    for i, errors in enumerate(corruption_cases):
        seen.clear()

        def query(edge):
            assert edge not in seen
            seen.add(edge)
            return (word[edge] + errors.get(edge, 0)) % modulus

        def test_policy(triangle, horizontal, vertical, q):
            # Replay probes a fixed legal prefix of a bare triangle policy.
            # The proof covers every continuation of this simulated word.
            edge_to_index = {edge: j for j, edge in enumerate(edges[:3])}
            observed = [horizontal(j, kind) for j in range(3) for kind in range(4)]
            expected = [value % q for edge in triangle for value in rows[edge_to_index[edge]]]
            deviations = sum(a != b for a, b in zip(observed, expected))
            discrepant_vertices = [v for v, edge in enumerate(bare_verticals)
                                    if vertical(v) != -bare[edge] % q]
            assert deviations == i
            assert discrepant_vertices == ([0] if i == 0 else [0, 1, 2])
            return sum(row[0] + row[3] for row in rows[:3])

        gain, branch = decode(edges, vertices, query, modulus, test_policy)
        assert branch == 'triangle simulation'
        assert gain == sum(row[0] + row[3] for row in rows) % modulus
        assert len(seen) == 20 + 12 + 3
    print('Bare triangle simulation checked with one induced vertical discrepancy '
          'and with four distinct physical substitutions.')


if __name__ == '__main__':
    verify_local()
    verify_row_calculations()
    verify_physical()
    verify_bridge_simulation()
    inherited['replay_homology'](4, [(0, 1), (1, 2), (2, 3), (3, 0)], 4, 3, 2)
    inherited['replay_homology'](4, [(0, 1), (1, 2), (2, 0), (1, 3)], 4, 5, 2)
