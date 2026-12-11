#!/usr/bin/env python3
"""Check the NEW 40-read early-vertical route; do not rerun the old minimax.

Uses only standard-library helpers from the saved, pinned Section 55 replay.
No solver, build, network, repository mutation, or native-domain search.
"""
from collections import Counter
from hashlib import sha256
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parents[1] / 'petz-smith-jacobi-dec11/smith/nonconserved_replay.py'
EXPECTED = '06094a96d392f7aaa25305eef74e29c947d8a315eaa5f54cd2db7064a0a795e4'
assert sha256(PREVIOUS.read_bytes()).hexdigest() == EXPECTED
spec = spec_from_file_location('saved_section55', PREVIOUS)
old = module_from_spec(spec)
spec.loader.exec_module(old)  # The old main()/minimax is NOT called.
ROWS, LENGTHS, OFFSETS = old.ROWS, old.LENGTHS, old.OFFSETS
USED = (2,) * 20 + (0,) * 4
current, physical = old.current, old.physical


def geometry():
    """Independent literal incidence: 8 endpoints + 70 private vertices."""
    edges, nxt = [], 8
    for q, length in enumerate(LENGTHS[:20]):
        a, b = ROWS[q // 4]
        layer = int(q % 4 >= 2)  # upper 0, lower 1
        vertices = [2*a + layer]
        vertices += list(range(nxt, nxt+length-1))
        nxt += length-1
        vertices += [2*b + layer]
        edges.extend(zip(vertices, vertices[1:]))
    edges.extend((2*v+1, 2*v) for v in range(4))
    assert nxt == 78 and len(edges) == 94 and len(set(edges)) == 94
    return tuple(edges)


EDGES = geometry()


def check_current(w, d):
    boundary = [0] * 78
    for (a, b), value in zip(EDGES, physical(w)):
        boundary[a] -= value
        boundary[b] += value
    assert not any(v % d for v in boundary)


@cache
def fibre(d, delta):
    """COMPLETE 40-read fibre, including all 32 detours (not the old 8)."""
    out = {}
    received = [0] * 20
    received[0] = delta

    def add(errors):
        h = [(r-errors.get(q, 0)) % d for q, r in enumerate(received)]
        w = current(h, d)
        cost = 2 * sum(value % d != 0 for value in errors.values())
        assert cost == sum(2 for q in range(20) if w[q] != received[q])
        assert cost <= 4
        check_current(w, d)
        out[w] = cost

    for i in range(4):
        add({i: delta})
    for i, j in combinations(range(4), 2):
        for alpha in range(1, d):
            beta = (delta-alpha) % d
            if beta:
                add({i: alpha, j: beta})
    for left, right in ((1, 2), (3, 4)):
        for i in range(4):
            for j in range(4):
                add({4*left+i: delta, 4*right+j: delta})
    assert len(out) == 6*d+24
    assert Counter(out.values()) == Counter({2: 4, 4: 6*d+20})
    return out


def update(live, q, reply):
    return {w: c+(w[q] != reply) for w, c in live.items()
            if c+(w[q] != reply) <= 4}


def weight(live):
    return sum(5-c for c in live.values())


def recover(word, d, details=False):
    """Full-current policy on the stated observable 40-read branch."""
    used, trace = [0] * 24, []

    def read(q):
        assert used[q] < LENGTHS[q]
        p = OFFSETS[q]+used[q]
        used[q] += 1
        trace.append(p)
        return word[p] % d

    first = [read(q) for q in range(20)]
    assert all(read(q) == first[q] for q in range(20)), 'Marked branch'
    assert tuple(used) == USED and len(trace) == 40
    boundary = [0] * 4
    for q, value in enumerate(first):
        a, b = ROWS[q//4]
        boundary[a] -= value
        boundary[b] += value
    delta = boundary[1] % d
    assert delta and tuple(x % d for x in boundary) == (-delta % d, delta, 0, 0)
    h = first.copy()
    h[0] = (h[0]-delta) % d
    baseline = current(h, d)
    live = fibre(d, delta)

    def observe(q):
        nonlocal live
        reply = (read(q)-baseline[q]) % d
        live = update(live, q, reply)
        assert live, 'Not a legal four-substitution word'
        return reply

    a, b = observe(20), observe(21)  # Original V_a=90, V_b=91.
    if a in (0, delta) and b in (0, -delta % d):
        q = 0 if a == 0 else 2
        common = delta if a == 0 else 0
        if observe(q) == common:
            observe(5 if a == 0 else 6)  # Third P_ac=24 or L_ac=29.
    prelude = len(trace)-40
    potential = weight(live)
    assert prelude+potential-1 <= 16
    while len(live) > 1:
        q = next(q for q in range(24) if used[q] < LENGTHS[q] and
                 len({w[q] for w in live}) > 1)
        previous = weight(live)
        observe(q)
        assert weight(live) < previous
    answer = next(iter(live))
    full = physical(tuple((b+x) % d for b, x in zip(baseline, answer)))
    assert len(trace) == len(set(trace)) and len(trace) <= 56
    return (full, trace, (prelude, potential)) if details else (full, trace)


def check_preludes(d, delta):
    """All legal residues on the NEW prelude, without suffix enumeration."""
    initial = fibre(d, delta)
    leaves = []
    for a in range(d):
        la = update(initial, 20, a)
        for b in range(d):
            lab = update(la, 21, b)
            if not lab:
                continue
            if a not in (0, delta):
                assert weight(lab) <= (8 if b == -a % d else 6)
                leaves.append((2, weight(lab)))
                continue
            if b not in (0, -delta % d):
                assert weight(lab) == 6
                leaves.append((2, weight(lab)))
                continue
            assert weight({w: c for w, c in lab.items() if initial[w] == 2}) == 8
            q, common = (0, delta) if a == 0 else (2, 0)
            for r in range(d):
                lr = update(lab, q, r)
                if not lr:
                    continue
                if r != common:
                    assert weight(lr) <= 5
                    leaves.append((3, weight(lr)))
                    continue
                assert weight(lr) == 15
                assert sum(initial[w] == 4 for w in lr) == 8
                detour_q = 5 if a == 0 else 6
                assert sum(initial[w] == 4 and w[detour_q] != 0 for w in lr) == 2
                for s in range(d):
                    ls = update(lr, detour_q, s)
                    if ls:
                        assert weight(ls) == (13 if s == 0 else 5 if s == -delta % d else 3)
                        leaves.append((4, weight(ls)))
    assert all(h+w-1 <= 16 for h, w in leaves)
    return len(leaves), max(h+w-1 for h, w in leaves)


def received(w, d, delta, errors=(), shift=None):
    word = list(physical(w))
    for q in range(20):
        for j in range(2):
            word[OFFSETS[q]+j] = delta if q == 0 else 0
    for p, value in errors:
        word[p] = value % d
    if shift is not None:
        word = [(x+y) % d for x, y in zip(word, physical(shift))]
    return tuple(word)


def main():
    prelude_cases = prelude_leaves = 0
    bounds = Counter()
    for d in (*range(2, 13), 16, 18):
        for delta in range(1, d):
            count, bound = check_preludes(d, delta)
            prelude_cases += 1
            prelude_leaves += count
            bounds[bound] += 1

    fresh = tuple(OFFSETS[q]+j for q in range(24)
                  for j in range(USED[q], LENGTHS[q]))
    assert len(fresh) == 54
    h = [0] * 20
    h[4], h[5], h[14], h[15] = 1, -1, 1, -1
    shift = current(h, 2)
    count, translated, maximum = 0, 0, 0
    histogram = Counter()
    witness = None
    binary_fibre = fibre(2, 1)
    for w, cost in binary_fibre.items():
        honest = physical(w)
        for number in range(5-cost):
            for positions in combinations(fresh, number):
                errors = tuple((p, 1-honest[p]) for p in positions)
                word = received(w, 2, 1, errors)
                assert sum(x != y for x, y in zip(word, honest)) <= 4
                answer, trace, potential = recover(word, 2, details=True)
                assert answer == honest
                count += 1
                histogram[len(trace)] += 1
                if len(trace) > maximum:
                    maximum = len(trace)
                    witness = {'honest_types': w, 'received_word': word,
                               'query_positions': trace, 'prelude_and_weight': potential}
                moved = received(w, 2, 1, errors, shift=shift)
                target = physical(tuple((x+y) % 2 for x, y in zip(w, shift)))
                assert recover(moved, 2)[0] == target
                translated += 1
    assert count == translated == 5976

    # Reuse the OLD saved hard word, not the old game/enumeration.
    saved = json.loads(PREVIOUS.with_name('nonconserved_replay_result.json').read_text())
    old_witness = saved['longest_binary_witness']
    old_word = tuple(old_witness['received_word'])
    answer, trace = recover(old_word, 2)
    assert answer == physical(tuple(old_witness['honest_types']))
    output = {
        'result': 'Certified early vertical route: at most 56 on the full unmarked-40 ab-syndrome fibre',
        'scope': 'Conditional routing/separator theorem, NOT an unrestricted cap',
        'theory_commit': '354387b7e9f2f994d6df26a5a2bc07b94e7ed625',
        'saved_replay_sha256': EXPECTED,
        'physical_geometry': {'vertices': 78, 'edges': 94, 'used': 40, 'fresh': 54},
        'complete_fibre': '6*d+24 currents; 4 at cost 2, 6*d+20 at cost 4',
        'exhaustive_preludes': {'moduli': [*range(2, 13), 16, 18],
                                'nonzero_delta_cases': prelude_cases,
                                'legal_terminal_residue_traces': prelude_leaves,
                                'maximum_continuation_potential': max(bounds)},
        'binary_replay': {'complete_normalized_static_words': count,
                          'specified_integrally_translated_static_words': translated,
                          'total_query_histogram': dict(sorted(histogram.items())),
                          'maximum_total': maximum,
                          'incorrect_currents': 0, 'repeated_coordinates': 0},
        'previous_59_word': {'old_total': len(old_witness['query_positions']),
                            'new_total': len(trace), 'new_query_positions': trace},
        'longest_new_witness': witness,
    }
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
