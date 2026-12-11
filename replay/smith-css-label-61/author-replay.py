#!/usr/bin/env python3
"""Small exact native replay. Standard library; writes only beside this file.

The new four-query checks do not import antecedent algorithms. The optional
attributed eleven-query certificate check executes the published source in
memory, under a non-main name, without touching the source checkout.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import time

HERE = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
RESEARCH = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d')
PIN = '8b9e42838d2f5511ccfb5bfa266de8257502de63'
ROWS = ((0, 1), (0, 2), (2, 1), (0, 3), (3, 1))
LENGTHS = (4, 5, 4, 5) * 5 + (1,) * 4
USED = (2,) * 4 + (3, 2, 2, 3) * 4 + (0,) * 4
OFFSETS = tuple(sum(LENGTHS[:q]) for q in range(24))
PREFIX = tuple(OFFSETS[q]+j for q in range(24) for j in range(USED[q]))
POOL = (2, 3, 6, 11, 12, 15, 16, 17)
assert sum(LENGTHS) == 94 and len(PREFIX) == 48
assert not set(POOL).intersection(PREFIX)


def current(h, d):
    boundary, upper = [0] * 4, [0] * 4
    for q, value in enumerate(h):
        a, b = ROWS[q // 4]
        boundary[a] -= value
        boundary[b] += value
        if q % 4 < 2:
            upper[a] -= value
            upper[b] += value
    assert all(x % d == 0 for x in boundary)
    return tuple(x % d for x in h) + tuple(-x % d for x in upper)


def physical(c):
    return tuple(x for x, length in zip(c, LENGTHS) for _ in range(length))


def gain(c, modulus):
    return sum(c[q] for q in range(20) if q % 4 in (0, 3)) % modulus


def prefix_word(honest, delta):
    word = list(honest)
    for q in range(20):
        for j in range(USED[q]):
            word[OFFSETS[q]+j] = delta if q == 0 else 0
    return word


def fibre(d, delta):
    reports = [delta] + [0] * 19
    out = {}

    def add(errors):
        h = [(x - errors.get(q, 0)) % d for q, x in enumerate(reports)]
        c = current(h, d)
        cost = sum(USED[q] for q in range(20) if h[q] != reports[q])
        assert cost in (2, 4)
        out[c] = cost

    for i in range(4):
        add({i: delta})
    for i, j in combinations(range(4), 2):
        for alpha in range(1, d):
            if alpha != delta:
                add({i: alpha, j: (delta-alpha) % d})
    for left, right in ((1, 2), (3, 4)):
        for i, j in product((1, 2), repeat=2):
            add({4*left+i: delta, 4*right+j: delta})
    assert len(out) == 6*d
    assert Counter(out.values()) == {2: 4, 4: 6*d-4}
    return out


def label_tree(word, p, baseline=None):
    trace = []
    baseline = baseline or (0,) * 94

    def read(pos):
        assert pos in POOL and pos not in trace and pos not in PREFIX
        trace.append(pos)
        return (word[pos]-baseline[pos]) % p

    x = read(2)
    if x == 0:
        y = read(15)
        if y == 0:
            return 0, trace
        if read(16) != y:
            return 0, trace
        return (y if read(17) == y else 0), trace
    s = read(6)
    if s == -x % p:
        return (x if read(3) == x else 0), trace
    if s != 0:
        return 0, trace
    t = read(11)
    if t != -x % p:
        return 0, trace
    return (x if read(12) == -x % p else 0), trace


def translated_current(d):
    # Genuine nonzero comparison circulation, not arbitrary coordinate noise.
    x, y = 2, 3
    totals = (-x-y, x, x, y, y)
    h = []
    for row, total in enumerate(totals):
        u, pp, ll = row+1, 2*row+1, 3*row+2
        h.extend((u, pp, ll, total-u-pp-ll))
    return current(h, d)


def translated(word, base, d):
    return tuple((x+y) % d for x, y in zip(word, base))


def check_case(p, k, delta):
    d = p**k
    assert 0 < delta < d and delta % p == 0
    live = fibre(d, delta)
    reduced_pairs = set()
    for i, j in combinations(range(4), 2):
        for beta in range(1, p):
            h = [0] * 20
            h[i], h[j] = beta, -beta
            reduced_pairs.add(current(h, p))
    base = physical(translated_current(d))
    counts = Counter()
    histogram = Counter()
    maximum = 0
    for c, cost in live.items():
        honest = physical(c)
        reduced = tuple(x % p for x in c)
        if cost == 2:
            assert not any(reduced)
        else:
            assert not any(reduced) or reduced in reduced_pairs
        histogram[gain(c, p)] += 1
        word = prefix_word(honest, delta)
        assert sum(x != y for x, y in zip(honest, word)) == cost
        answer, trace = label_tree(word, p)
        assert answer == gain(c, p) and len(trace) <= 4
        maximum = max(maximum, len(trace))
        counts['all_fibre_static_honest_suffix_words'] += 1
        answer2, trace2 = label_tree(translated(word, base, d), p, base)
        assert answer2 == answer and trace2 == trace
        counts['nonzero_translation_static_words'] += 1
        if cost == 4:
            continue
        # All observable <=2 errors: a nonzero reduced reply is represented
        # by that residue; every honest low-cost suffix coefficient is 0 mod p.
        for number in range(3):
            for positions in combinations(POOL, number):
                for values in product(range(1, p), repeat=number):
                    altered = list(word)
                    for pos, value in zip(positions, values):
                        altered[pos] = value
                    assert sum(x != y for x, y in zip(honest, altered)) == 2+number
                    answer, trace = label_tree(altered, p)
                    assert answer == 0 and len(trace) <= 4
                    maximum = max(maximum, len(trace))
                    counts['low_cost_static_observable_error_words'] += 1
    assert maximum == 4
    assert dict(histogram) == {h: 4*(d//p)+(2*d if h == 0 else 0)
                              for h in range(p)}
    return dict(p=p, k=k, delta=delta, currents=len(live), label_counts=dict(histogram),
                maximum_extra_queries=maximum, counters=dict(counts))


def lower_words(p, k, delta, first):
    d = p**k
    beta = 1
    h0, h1 = [0]*20, [0]*20
    # If the first coordinate is on L or Q, select the disjoint UP pair.
    if first in set(range(9, 18)):
        h1[0], h1[1] = beta, -beta
        family = 'UP'
    else:
        h0[0], h0[2] = delta, -delta
        h1[0], h1[2], h1[3] = delta, -beta, beta-delta
        family = 'LQ'
    c0, c1 = current(h0, d), current(h1, d)
    p0, p1 = physical(c0), physical(c1)
    support = tuple(i for i in range(94) if p0[i] != p1[i])
    assert first not in support
    assert gain(c0, p) == 0 and gain(c1, p) == 1
    assert len(support) == 9
    unread_support = sorted((i for i in support if i not in PREFIX),
                            key=lambda i: (i not in (15, 16), i))
    trace = [first]+unread_support[:2]
    assert len(set(trace)) == 3 and not set(trace).intersection(PREFIX)
    w1 = prefix_word(p1, delta)
    w0 = prefix_word(p0, delta)
    for pos in trace:
        w0[pos] = w1[pos]
    assert sum(x != y for x, y in zip(p0, w0)) == 4
    assert sum(x != y for x, y in zip(p1, w1)) == 4
    assert [w0[i] for i in trace] == [w1[i] for i in trace]
    assert [w0[i] for i in PREFIX] == [w1[i] for i in PREFIX]
    return dict(p=p, k=k, delta=delta, family=family, trace=trace,
                current0=list(p0), current1=list(p1), word0=w0, word1=w1,
                relative_label_coordinates=[0, 1], substitution_counts=[4, 4])


def inherited_certificate():
    volume_path = REPO/'docs/develop/theory/SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_I.md'
    volume = volume_path.read_text()
    section = volume.index('### 55.5.')
    start = volume.index('```python\n', section)+len('```python\n')
    code = volume[start:volume.index('```', start)]
    original = RESEARCH/'petz-smith-jacobi-dec11/smith/nonconserved_replay.py'
    assert code.rstrip() == original.read_text().rstrip()
    ns = {'__name__': 'attributed_non_main_antecedent', '__file__': str(original)}
    exec(compile(code, str(original), 'exec'), ns)
    game = ns['BinaryGame']()
    certificate = game.certificate(10)
    assert certificate['nodes'] == 13843 and certificate['sphere_leaves'] == 9909
    gains = [sum(w[q] for q in range(20) if q % 4 in (0, 3)) for w in game.words]
    assert gains == [0, 1, 1, 0, 1, 1, 1, 1, 1, 1]
    # Therefore all ten labels are baseline at every nonunit delta, all p,k.
    return dict(attribution='C 55.3, sibling native-label-obstruction N2',
                original_source=str(original), source_sha256=hashlib.sha256(original.read_bytes()).hexdigest(),
                published_code_matches_original=True, certificate=certificate,
                integer_gains=gains, interpretation='Inherited full-current lower bound, not new label lower bound')


def run():
    started = time.monotonic()
    cases = []
    for p, k in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (5, 2), (7, 2)):
        for delta in range(p, p**k, p):
            cases.append(check_case(p, k, delta))
    for p in (11, 13):
        cases.append(check_case(p, 2, p))
    fresh = sorted(set(range(94))-set(PREFIX))
    for p, k, delta in ((2, 2, 2), (3, 2, 3), (5, 2, 20)):
        for first in fresh:
            lower_words(p, k, delta, first)
    witnesses = [lower_words(2, 2, 2, 2), lower_words(3, 2, 3, 2)]
    for witness in witnesses:
        p = witness['p']
        a0, t0 = label_tree(witness['word0'], p)
        a1, t1 = label_tree(witness['word1'], p)
        assert a0 == 0 and a1 == 1 and len(t0) == len(t1) == 4
        assert t0[:3] == t1[:3] == [2, 15, 16]
        assert [witness['word0'][i] for i in t0[:3]] == [witness['word1'][i] for i in t1[:3]]
        witness['optimal_policy_traces'] = [t0, t1]
    inherited = inherited_certificate()
    totals = Counter()
    for case in cases:
        totals.update(case['counters'])
    result = dict(status='PASS', theory_pin=PIN, cases=cases, counters=dict(totals),
                  independent_new_label_policy=True, first_coordinate_lower_witness_checks=3*len(fresh),
                  physical_edges=94, prefix_queries=48, label_extra_exact=4,
                  inherited_current_and_modular_response_extra_exact=11,
                  inherited_clean_baseline_label_certificate=inherited,
                  finite_testing_scope='All nonzero nonunit deltas at (p,k)=(2,2),(2,3),(2,4),(3,2),(3,3),(5,2),(7,2); delta=p at (11,2),(13,2). All 6d currents and all observable <=2 reduced substitutions on the eight possible new physical coordinates for every low-cost input; honest suffix for saturated inputs. Universal proof is proof.txt.',
                  seconds=round(time.monotonic()-started, 3))
    (HERE/'verification.json').write_text(json.dumps(result, indent=2)+'\n')
    (HERE/'static-witnesses.json').write_text(json.dumps(witnesses, indent=2)+'\n')
    print(json.dumps({k: result[k] for k in ('status','theory_pin','counters',
                     'first_coordinate_lower_witness_checks','label_extra_exact',
                     'inherited_current_and_modular_response_extra_exact','seconds')}, indent=2))


if __name__ == '__main__':
    run()
