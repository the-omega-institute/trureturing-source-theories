#!/usr/bin/env python3
"""Independent physical-word and set-valued loss-DAG audit; no author imports."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import gzip
import hashlib
import json
import resource
import time

AUDIT = Path(__file__).resolve().parent
SOURCE = AUDIT.parent / 'smith-hodge-bounded-error'
ROWS = ('ab', 'ac', 'cb', 'ad', 'db')
KINDS = ('U', 'P', 'L', 'Q')


def check():
    started = time.monotonic()
    edges, paths, owner = [], {}, {}
    for row in ROWS:
        for kind, length in zip(KINDS, (4, 5, 4, 5)):
            layer = '+' if kind in 'UP' else '-'
            vertices = [(row[0], layer)]
            vertices += [(row, kind, position) for position in range(1, length)]
            vertices += [(row[1], layer)]
            path = []
            for tail, head in zip(vertices, vertices[1:]):
                q = len(edges)
                edges.append((tail, head))
                owner[q] = (row, kind)
                path.append(q)
            paths[row, kind] = tuple(path)
    for vertex in 'abcd':
        q = len(edges)
        edges.append(((vertex, '-'), (vertex, '+')))
        owner[q] = ('vertical', vertex)
        paths['vertical', vertex] = (q,)
    vertices = {v for edge in edges for v in edge}
    assert len(edges) == 94 and len(vertices) == 78

    prefix = [paths[row, kind][0] for row in ROWS for kind in KINDS]
    occurrences = {(row, kind): 1 for row in ROWS for kind in KINDS}
    for row in ROWS:
        for kind in 'ULQUPQ':
            occurrences[row, kind] += 1
            occurrence = occurrences[row, kind]
            if row == 'ab' and kind in 'UQ' and occurrence == 3:
                continue
            prefix.append(paths[row, kind][occurrence - 1])
    assert len(prefix) == len(set(prefix)) == 48
    prefix_set = set(prefix)
    sampled = Counter(owner[q] for q in prefix)
    assert [sampled['ab', kind] for kind in KINDS] == [2] * 4
    assert all([sampled[row, kind] for kind in KINDS] == [3, 2, 2, 3]
               for row in ROWS[1:])
    assert not any(owner[q][0] == 'vertical' for q in prefix)
    fresh = tuple(q for q in range(94) if q not in prefix_set)
    fresh_by_path = {path: tuple(q for q in qs if q in fresh)
                     for path, qs in paths.items()}

    def circulation(horizontal):
        current = [0] * 94
        upper_boundary = Counter()
        for row in ROWS:
            for kind in KINDS:
                value = horizontal.get((row, kind), 0)
                for q in paths[row, kind]:
                    current[q] = value
                if kind in 'UP':
                    upper_boundary[row[0]] -= value
                    upper_boundary[row[1]] += value
        for vertex in 'abcd':
            current[paths['vertical', vertex][0]] = -upper_boundary[vertex]
        boundary = Counter()
        for (tail, head), value in zip(edges, current):
            boundary[tail] -= value
            boundary[head] += value
        assert not any(boundary.values())
        return tuple(current)

    def gain(current):
        return sum(current[paths[row, kind][0]] for row in ROWS for kind in 'UQ')

    horizontal = [{}]
    for kind in 'PLQ':
        horizontal.append({('ab', 'U'): 1, ('ab', kind): -1})
    for detour in (('ac', 'cb'), ('ad', 'db')):
        for left, right in (('P', 'P'), ('P', 'L'), ('L', 'L')):
            horizontal.append({('ab', 'U'): 1, (detour[0], left): -1,
                               (detour[1], right): -1})
    currents = [circulation(h) for h in horizontal]
    gains = [gain(current) for current in currents]
    assert gains == [0, 1, 1, 0, 1, 1, 1, 1, 1, 1]
    prefix_values = {q: int(owner[q] == ('ab', 'U')) for q in prefix}
    prefix_costs = [sum(current[q] != prefix_values[q] for q in prefix)
                    for current in currents]
    assert prefix_costs == [2] * 4 + [4] * 6
    alphabet = {q: tuple(sorted({current[q] for current in currents})) for q in fresh}
    informative = tuple(q for q in fresh if len(alphabet[q]) > 1)
    assert len(informative) == 34
    assert all(alphabet[q][1] - alphabet[q][0] == 1 for q in informative)
    assert all(alphabet[q] == (0,) for q in fresh if q not in informative)

    recipe = {
        0: [('U', 'U'), ('U', 'P'), ('U', 'L'), ('U', 'acP'),
            ('U', 'cbP'), ('U', 'adP'), ('U', 'dbP'), ('L', 'L'),
            ('acP', 'acP'), ('acP', 'cbP'), ('cbP', 'cbP'),
            ('adP', 'adP'), ('adP', 'dbP'), ('dbP', 'dbP')],
        1: [('P', 'P')],
        2: [('L', 'L'), ('L', 'Va'), ('L', 'Vb'), ('Va', 'Vb')],
        3: [('L', 'Va'), ('L', 'Vb'), ('Q', 'Q'), ('Q', 'Va'), ('Q', 'Vb')],
        4: [()], 7: [()],
    }

    def decode(name):
        if len(name) == 1:
            return ('ab', name)
        if name.startswith('V'):
            return ('vertical', name[1])
        return (name[:2], name[2])

    expected, recipe_counts = set(), {}
    for shape, pairs in recipe.items():
        counts = []
        for pair in pairs:
            if not pair:
                variants = [()]
            else:
                left, right = map(decode, pair)
                variants = (combinations(fresh_by_path[left], 2) if left == right
                            else product(fresh_by_path[left], fresh_by_path[right]))
            variants = [tuple(sorted(v)) for v in variants]
            counts.append(len(variants))
            expected.update((shape, v) for v in variants)
        recipe_counts[shape] = counts
    records = json.loads((SOURCE / 'worlds.json').read_bytes())['worlds']
    assert len(records) == len(expected) == 90
    assert {(w['shape'], tuple(sorted(w['flip_edges']))) for w in records} == expected
    assert len({w['id'] for w in records}) == 90
    received, targets, shapes = {}, {}, {}
    for record in records:
        identity, shape = record['id'], record['shape']
        current = currents[shape]
        word = list(current)
        for q, value in prefix_values.items():
            word[q] = value
        for q in record['flip_edges']:
            a, b = alphabet[q]
            assert q in fresh and b - a == 1
            assert current[q] in (a, b)
            word[q] = a + b - current[q]
        discrepancies = [q for q in range(94) if word[q] != current[q]]
        assert len(discrepancies) == 4
        # Integer differences +/-1 cannot collapse after multiplication by
        # any nonzero delta in Z/p^k, including an element of order two.
        assert {word[q] - current[q] for q in discrepancies} <= {-1, 1}
        assert all(word[q] == prefix_values[q] for q in prefix)
        received[identity] = tuple(word)
        targets[identity] = gain(current)
        shapes[identity] = shape
    inverse = {word: identity for identity, word in received.items()}
    assert len(inverse) == 90
    prior_varying = [q for q in fresh if len({word[q] for word in received.values()}) > 1]
    assert prior_varying == [2, 3, 6, 7, 8, 11, 12, 15, 16, 17, 24, 25, 26,
                             42, 43, 44, 60, 61, 62, 78, 79, 80, 90, 91]

    # Direct sparse-fibre enumeration from the incidence equation, with no
    # appeal to the published 6d list. The universal exhaustion is reviewed
    # separately in audit.txt; these cases detect normalization/order errors.
    fibre_checks = []
    fixtures = [(2, 2, 2), (2, 3, 2), (2, 3, 4), (2, 4, 8),
                (3, 2, 3), (3, 2, 6), (3, 3, 9), (5, 2, 5)]
    horizontal_paths = [(row, kind) for row in ROWS for kind in KINDS]
    incidence = {row: tuple((vertex == row[1]) - (vertex == row[0])
                            for vertex in 'abcd') for row in ROWS}
    for p, k, delta in fixtures:
        d = p ** k
        rhs = tuple(delta * value % d for value in incidence['ab'])
        found = set()
        for size in (1, 2):
            for support in combinations(range(20), size):
                if sum(sampled[horizontal_paths[i]] for i in support) > 4:
                    continue
                for values in product(range(1, d), repeat=size):
                    boundary = tuple(sum(value * incidence[horizontal_paths[i][0]][v]
                                         for i, value in zip(support, values)) % d
                                     for v in range(4))
                    if boundary == rhs:
                        error = [0] * 20
                        for i, value in zip(support, values):
                            error[i] = value
                        found.add(tuple(error))
        expected_fibre = set()
        for index in range(4):
            error = [0] * 20
            error[index] = delta
            expected_fibre.add(tuple(error))
        for left, right in combinations(range(4), 2):
            for alpha in range(d):
                if alpha in (0, delta):
                    continue
                error = [0] * 20
                error[left], error[right] = alpha, (delta - alpha) % d
                expected_fibre.add(tuple(error))
        for left, right in (('ac', 'cb'), ('ad', 'db')):
            for left_kind, right_kind in product('PL', repeat=2):
                error = [0] * 20
                error[horizontal_paths.index((left, left_kind))] = delta
                error[horizontal_paths.index((right, right_kind))] = delta
                expected_fibre.add(tuple(error))
        assert found == expected_fibre and len(found) == 6 * d
        for error in found:
            residues = {path: (int(path == ('ab', 'U')) * delta - error[i]) % d
                        for i, path in enumerate(horizontal_paths)}
            row_totals = {row: sum(residues[row, kind] for kind in KINDS) % d for row in ROWS}
            x, y = row_totals['ac'], row_totals['ad']
            integer_totals = dict(zip(ROWS, (-x-y, x, x, y, y)))
            lifted = {path: residues[path] for path in horizontal_paths if path[1] != 'Q'}
            for row in ROWS:
                assert integer_totals[row] % d == row_totals[row]
                lifted[row, 'Q'] = integer_totals[row] - sum(lifted[row, kind] for kind in 'UPL')
                assert lifted[row, 'Q'] % d == residues[row, 'Q']
            lifted_current = circulation(lifted)
            assert gain(lifted_current) % d == sum(residues[row, kind] for row in ROWS for kind in 'UQ') % d
        for shape in recipe:
            actual_error = tuple((int(path == ('ab', 'U')) * delta
                                  - horizontal[shape].get(path, 0) * delta) % d
                                 for path in horizontal_paths)
            assert actual_error in found
        for identity, word in received.items():
            honest = currents[shapes[identity]]
            assert sum((delta * a) % d != (delta * b) % d
                       for a, b in zip(word, honest)) == 4
            assert all((delta * word[q]) % d == delta * prefix_values[q] % d for q in prefix)
        fibre_checks.append({'p': p, 'k': k, 'delta': delta,
                             'complete_fibre_size': len(found), 'full_list_and_every_integral_lift_checked': True,
                             'exact_four_words': 90})

    # Verify the actual physical coordinate action on complete integer words.
    actions = {}
    action_edges = {}
    for token, (left, right) in enumerate(zip(informative, informative[1:])):
        if owner[left] != owner[right]:
            continue
        assert right == left + 1 and left in fresh and right in fresh
        action = {}
        for identity, word in received.items():
            permuted = list(word)
            permuted[left], permuted[right] = permuted[right], permuted[left]
            image = inverse[tuple(permuted)]
            assert shapes[image] == shapes[identity]
            assert targets[image] == targets[identity]
            action[identity] = image
        assert len(set(action.values())) == 90
        assert all(action[action[i]] == i for i in received)
        actions[token] = action
        action_edges[token] = [left, right]

    packed = (SOURCE / 'certificate.json.gz').read_bytes()
    assert hashlib.sha256(packed).hexdigest() == 'ceab804636a9e42423b87a0c0581460ffcabefd7e558f1d2167440224d23c142'
    cert = json.loads(gzip.decompress(packed))
    assert cert['schema'] == 'native-static-word-loss-dag-v1' and cert['horizon'] == 9
    slots, nodes = cert['slots'], cert['nodes']
    assert len(slots) == len(set(slots)) == 90 and set(slots) == set(received)
    states = []
    for node in nodes:
        bits = int(node['state'], 16)
        assert 0 < bits < (1 << 90)
        states.append(frozenset(identity for index, identity in enumerate(slots) if bits & (1 << index)))
    root = cert['root']
    assert states[root] == frozenset(received) and nodes[root]['h'] == 9
    certified = set()
    histogram = Counter()
    edge_count = leaf_count = swaps = nonidentity_edges = max_swap_length = 0
    root_queries = []
    for index in sorted(range(len(nodes)), key=lambda i: nodes[i]['h']):
        node, state = nodes[index], states[index]
        h = node['h']
        assert type(h) is int and 0 <= h <= 9
        assert len({targets[identity] for identity in state}) == 2
        histogram[h] += 1
        if h == 0:
            assert set(node) == {'h', 'state', 'pair'}
            left, right = node['pair']
            assert left in state and right in state and targets[left] != targets[right]
            leaf_count += 1
        else:
            assert set(node) == {'h', 'state', 'branches'}
            available = {q for q in fresh if len({received[i][q] for i in state}) > 1}
            queries = [informative[branch[0]] for branch in node['branches']]
            assert len(queries) == len(set(queries)) and set(queries) == available
            for token, reply, child, transpositions in node['branches']:
                q = informative[token]
                assert type(reply) is int and reply in (0, 1)
                assert type(child) is int and 0 <= child < len(nodes) and child in certified
                value = alphabet[q][reply]
                restricted = {identity for identity in state if received[identity][q] == value}
                assert 0 < len(restricted) < len(state)
                for transposition in transpositions:
                    assert transposition in actions
                    restricted = {actions[transposition][identity] for identity in restricted}
                assert restricted == states[child] and nodes[child]['h'] == h - 1
                edge_count += 1
                swaps += len(transpositions)
                nonidentity_edges += bool(transpositions)
                max_swap_length = max(max_swap_length, len(transpositions))
                if index == root:
                    root_queries.append({'physical_edge': q, 'integer_reply': value,
                                         'child_worlds': len(restricted),
                                         'adjacent_swaps': [action_edges[t] for t in transpositions]})
        certified.add(index)
    reached = {root}
    pending = [root]
    while pending:
        for _, _, child, _ in nodes[pending.pop()].get('branches', []):
            if child not in reached:
                reached.add(child)
                pending.append(child)
    assert len(reached) == len(nodes) == 25629
    assert edge_count == 268639 and leaf_count == 9330 and swaps == 182791
    assert [histogram[h] for h in range(10)] == [9330, 6938, 4568, 2644, 1326, 563, 196, 53, 10, 1]

    # Integer polynomial identity, valid for every ambient integer matrix:
    # (1+pX) sum_s (-pX)^s = 1 + (-1)^(k-1) p^k X^k.
    inverse_checks = []
    for p, k in ((2, 2), (2, 4), (3, 3), (5, 2)):
        coefficients = [0] * (k + 1)
        for s in range(k):
            coefficients[s] += (-p) ** s
            coefficients[s + 1] += p * (-p) ** s
        assert coefficients[0] == 1 and coefficients[1:k] == [0] * (k - 1)
        assert coefficients[k] == (-1) ** (k - 1) * p ** k
        inverse_checks.append({'p': p, 'k': k, 'product_polynomial': coefficients})

    result = {
        'status': 'PASS', 'author_checker_imported': False,
        'theory_commit': '108d29641ac1d238cd89029acfcb62ea00e6d085',
        'geometry': {'vertices': len(vertices), 'edges': len(edges), 'prefix': prefix,
                     'fresh_edges': len(fresh), 'ten_shape_varying_edges': len(informative),
                     'prior_varying_edges': prior_varying},
        'worlds': {'count': 90, 'shape_counts': dict(Counter(shapes.values())),
                   'gain_counts': dict(Counter(targets.values())),
                   'gain_coefficients_recomputed': gains,
                   'recipe_term_counts': recipe_counts,
                   'integer_discrepancies_per_word': 4,
                   'every_nonzero_integer_discrepancy_is_unit_sign': True,
                   'off_mask_received_and_honest_values': 'identically zero'},
        'bounded_complete_fibre_checks': fibre_checks,
        'dag': {'nodes': len(nodes), 'edges': edge_count, 'pair_leaves': leaf_count,
                'horizon_counts': dict(sorted(histogram.items())),
                'adjacent_transpositions': swaps, 'nonidentity_edges': nonidentity_edges,
                'max_swaps_on_one_edge': max_swap_length,
                'physical_swap_generators': action_edges,
                'all_nodes_reachable': True, 'all_available_physical_columns_covered': True,
                'strict_horizon_and_world_count_descent': True, 'root_queries': root_queries},
        'hodge_inverse_polynomial_checks': inverse_checks,
        'risk_lower_bound': {'numerator': 1, 'denominator': 90},
        'elapsed_seconds': time.monotonic() - started,
        'maxrss_bytes_macos': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'limitations': 'Fixtures corroborate the universal symbolic proof; ambient B2/F not numerically reconstructed; no Lean/kernel or exact minimax value claim.'
    }
    return result


if __name__ == '__main__':
    print(json.dumps(check(), indent=2, sort_keys=True))
