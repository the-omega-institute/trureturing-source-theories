#!/usr/bin/env python3
"""Bounded reviewer arithmetic on the literal mask; no author-code imports.

Enumerates prefix discrepancies from incidence equations rather than the
author's three-family list. All output stays in this assigned audit directory.
The ambient simplicial boundary and Bockstein statements are checked in prose,
not asserted to be numerical matrix computations by this script.
"""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import json
import time

OUT = Path(__file__).resolve().parent
ROWS = (("a", "b"), ("a", "c"), ("c", "b"), ("a", "d"), ("d", "b"))
NAMES = "UPLQ"
LENGTHS = (4, 5, 4, 5)
EDGES, PATHS = [], []
for row, (a, b) in enumerate(ROWS):
    for kind, length in enumerate(LENGTHS):
        layer = "+" if kind < 2 else "-"
        vertices = [(a, layer)] + [(row, kind, j) for j in range(1, length)] + [(b, layer)]
        ids = []
        for tail, head in zip(vertices, vertices[1:]):
            ids.append(len(EDGES))
            EDGES.append((tail, head))
        PATHS.append(tuple(ids))
for v in "abcd":
    EDGES.append(((v, "-"), (v, "+")))
VERTICES = set(v for e in EDGES for v in e)
assert len(EDGES) == 94 and len(VERTICES) == 78

# Exactly C55's prescribed order, with original segment identifiers.
PREFIX = [ids[0] for ids in PATHS]
used = [1] * 20
for row in range(5):
    for kind in (0, 2, 3, 0, 1, 3):
        q = 4 * row + kind
        if row == 0 and kind in (0, 3) and used[q] == 2:
            continue
        PREFIX.append(PATHS[q][used[q]])
        used[q] += 1
assert used == [2] * 4 + [3, 2, 2, 3] * 4
assert len(PREFIX) == len(set(PREFIX)) == 48
FRESH = tuple(i for i in range(94) if i not in PREFIX)
POOL = (2, 3, 6, 11, 12, 15, 16, 17)
assert all(i in FRESH for i in POOL)


def incidence(horizontal):
    ans = dict.fromkeys("abcd", 0)
    for q, value in enumerate(horizontal):
        a, b = ROWS[q // 4]
        ans[a] -= value
        ans[b] += value
    return ans


def physical(horizontal, modulus=None):
    upper = [value if q % 4 < 2 else 0 for q, value in enumerate(horizontal)]
    upper_boundary = incidence(upper)
    word = [0] * 94
    for ids, value in zip(PATHS, horizontal):
        for i in ids:
            word[i] = value
    word[90:] = [-upper_boundary[v] for v in "abcd"]
    boundary = dict.fromkeys(VERTICES, 0)
    for (tail, head), value in zip(EDGES, word):
        boundary[tail] -= value
        boundary[head] += value
    assert all(v == 0 if modulus is None else v % modulus == 0 for v in boundary.values())
    return tuple(word if modulus is None else [v % modulus for v in word])


def integral_lift(horizontal, d):
    totals = [sum(horizontal[4*r:4*r+4]) % d for r in range(5)]
    x, y = totals[1], totals[3]
    exact_totals = (-x-y, x, x, y, y)
    assert all((a-b) % d == 0 for a, b in zip(totals, exact_totals))
    lifted = list(horizontal)
    for r in range(5):
        lifted[4*r+3] = exact_totals[r] - sum(lifted[4*r:4*r+3])
    result = physical(lifted)
    assert tuple(v % d for v in result) == physical(horizontal, d)
    return result


def independent_fibre(d, delta):
    reported = [delta] + [0] * 19
    target = incidence(reported)
    found = {}

    def admit(errors):
        h = tuple((value-errors.get(q, 0)) % d for q, value in enumerate(reported))
        if any(v % d for v in incidence(h).values()):
            return
        word = physical(h, d)
        integral_lift(h, d)
        cost = sum(used[q] for q in errors)
        assert cost <= 4
        found[word] = (h, cost)

    # A nonzero changed path costs its literal 2 or 3 sampled segments.
    # Solve the last coefficient using its unit endpoint incidence.
    for i in range(20):
        a, _ = ROWS[i // 4]
        value = -target[a] % d
        if value:
            admit({i: value})
    for i, j in combinations(range(20), 2):
        if used[i] + used[j] > 4:
            continue
        a, b = ROWS[i // 4]
        c, _ = ROWS[j // 4]
        for first in range(1, d):
            residual = dict(target)
            residual[a] += first
            residual[b] -= first
            second = -residual[c] % d
            if second:
                admit({i: first, j: second})
    assert len(found) == 6*d
    assert Counter(cost for _, cost in found.values()) == {2: 4, 4: 6*d-4}
    return found


def gain(h, p):
    return sum(h[q] for q in range(20) if q % 4 in (0, 3)) % p


def prefix_word(word, delta):
    ans = list(word)
    for q, ids in enumerate(PATHS):
        for i in ids[:used[q]]:
            ans[i] = delta if q == 0 else 0
    return ans


def tree(word, p):
    trace = []

    def read(kind, segment):
        pos = PATHS[NAMES.index(kind)][segment-1]
        assert pos in FRESH and pos not in trace
        trace.append(pos)
        return word[pos] % p

    x = read("U", 3)
    if not x:
        y = read("Q", 3)
        if not y:
            return 0, trace
        if read("Q", 4) != y:
            return 0, trace
        return (y if read("Q", 5) == y else 0), trace
    s = read("P", 3)
    if s == (-x) % p:
        return (x if read("U", 4) == x else 0), trace
    if s:
        return 0, trace
    t = read("L", 3)
    if t != (-x) % p:
        return 0, trace
    return (x if read("L", 4) == (-x) % p else 0), trace


def audit_case(p, k, delta):
    d = p**k
    fibre = independent_fibre(d, delta)
    counts, labels, depths = Counter(), Counter(), Counter()
    for word, (h, cost) in fibre.items():
        reduced = tuple(v % p for v in h)
        active = [q for q, v in enumerate(reduced) if v]
        assert not active or (len(active) == 2 and max(active) < 4 and sum(reduced) % p == 0)
        labels[gain(h, p)] += 1
        received = prefix_word(word, delta)
        assert sum(a != b for a, b in zip(word, received)) == cost
        answer, trace = tree(received, p)
        assert answer == gain(h, p) and len(trace) <= 4
        depths[len(trace)] += 1
        counts["honest_suffix_words"] += 1
        if cost != 2:
            continue
        assert all(v % p == 0 for v in word)
        for n in range(3):
            for positions in combinations(POOL, n):
                for values in product(range(1, p), repeat=n):
                    altered = list(received)
                    for pos, value in zip(positions, values):
                        altered[pos] = value
                    assert sum(a != b for a, b in zip(word, altered)) == 2+n
                    answer, trace = tree(altered, p)
                    assert answer == 0 and len(trace) <= 4
                    counts["observable_error_words"] += 1
    assert labels == {i: 4*d//p + (2*d if i == 0 else 0) for i in range(p)}
    return dict(p=p, k=k, delta=delta, currents=len(fibre), counters=dict(counts),
                label_counts=dict(labels), truthful_depths=dict(depths))


def lower_transcripts(p, k, delta):
    d = p**k
    checked = 0
    # Every actual first fresh physical coordinate and every label translation.
    # All unordered choices of the two remaining queries are considered. Their
    # order and adaptivity cannot alter this fixed-word indistinguishability.
    for hb in range(p):
        beta = 1 if hb == 0 else (-hb) % p
        for first in FRESH:
            h0, h1 = [0]*20, [0]*20
            if first in PATHS[0] or first in PATHS[1]:
                h0[0], h0[2] = delta, -delta
                h1[0], h1[2], h1[3] = delta, -beta, beta-delta
            else:
                h1[0], h1[1] = beta, -beta
            c0, c1 = physical(h0, d), physical(h1, d)
            assert c0[first] == c1[first]
            assert gain(h0, p) == 0 and gain(h1, p) == beta
            assert ((hb+gain(h0, p)) % p == 0) != ((hb+gain(h1, p)) % p == 0)
            w1 = prefix_word(c1, delta)
            initial0 = prefix_word(c0, delta)
            assert sum(a != b for a, b in zip(c1, w1)) == 4
            assert sum(a != b for a, b in zip(c0, initial0)) == 2
            for q2, q3 in combinations((q for q in FRESH if q != first), 2):
                trace = (first, q2, q3)
                w0 = list(initial0)
                for q in trace:
                    w0[q] = w1[q]
                errors = sum(a != b for a, b in zip(c0, w0))
                assert errors <= 4
                # Complete to exactly four substitutions at unqueried originals.
                for q in FRESH:
                    if errors == 4:
                        break
                    if q not in trace and w0[q] == c0[q]:
                        w0[q] = (c0[q]+1) % d
                        errors += 1
                assert sum(a != b for a, b in zip(c0, w0)) == 4
                assert all(w0[q] == w1[q] for q in PREFIX+list(trace))
                checked += 1
    return dict(p=p, k=k, delta=delta, label_translations=p,
                complete_static_three_query_transcripts=checked,
                off_mask_scope="Analytic: both currents and honest completions are zero off-mask; any such first query misses both disjoint supports. Off-mask queries among the last two only decrease mismatches.")


def main():
    start = time.monotonic()
    cases = []
    for p, k in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (5, 2), (7, 2)):
        for delta in range(p, p**k, p):
            cases.append(audit_case(p, k, delta))
    for p in (11, 13):
        cases.append(audit_case(p, 2, p))
    lower = [lower_transcripts(*case) for case in ((2, 2, 2), (3, 2, 3), (5, 2, 20))]
    counts = Counter()
    for case in cases:
        counts.update(case["counters"])
    result = dict(status="PASS", imports_author_code=False, vertices=78, edges=94,
                  prefix_order=PREFIX, cases=cases, counters=dict(counts), lower=lower,
                  static_lower_transcripts=sum(r["complete_static_three_query_transcripts"] for r in lower),
                  seconds=round(time.monotonic()-start, 3),
                  scope="Literal mask incidence, integral lifts, independent support enumeration, displayed label tree and full-residue static lower words. Ambient Bockstein and current/response equivalence are analytic audit items.")
    (OUT/"independent-verification.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: result[k] for k in ("status", "vertices", "edges", "counters", "static_lower_transcripts", "seconds")}, indent=2))


if __name__ == "__main__":
    main()
