#!/usr/bin/env python3
"""Exact native nonconserved-48 fibre, small lower game, literal upper replay.

Standard library only. No repository access or full-domain native search.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb
import json

ROWS = ((0, 1), (0, 2), (2, 1), (0, 3), (3, 1))
LENGTHS = (4, 5, 4, 5) * 5 + (1,) * 4
USED = (2,) * 4 + (3, 2, 2, 3) * 4 + (0,) * 4
OFFSETS = tuple(sum(LENGTHS[:q]) for q in range(24))
SCREEN = (0, 1, 2, 3, 0, 2, 3, 0, 1, 3)


def current(horizontal, d=None):
    boundary, upper = [0] * 4, [0] * 4
    for q, value in enumerate(horizontal):
        a, b = ROWS[q // 4]
        boundary[a] -= value
        boundary[b] += value
        if q % 4 < 2:
            upper[a] -= value
            upper[b] += value
    assert all(x == 0 if d is None else x % d == 0 for x in boundary)
    answer = tuple(horizontal) + tuple(-x for x in upper)
    return answer if d is None else tuple(x % d for x in answer)


def physical(w):
    return tuple(x for x, n in zip(w, LENGTHS) for _ in range(n))


BASE = [current([0] * 20)]
for j in (1, 2, 3):
    h = [0] * 20
    h[0], h[j] = 1, -1
    BASE.append(current(h))
BASE = tuple(BASE)


def classified_fibre(d, delta):
    """Full normalized fibre: received delta on U_ab, zero elsewhere."""
    assert 0 < delta < d
    received = [0] * 20
    received[0] = delta
    out = {}

    def add(errors):
        h = [(r - errors.get(q, 0)) % d for q, r in enumerate(received)]
        w = current(h, d)
        cost = sum(USED[q] for q, a in errors.items() if a % d)
        assert cost <= 4
        assert sum(USED[q] for q in range(20) if w[q] != received[q]) == cost
        out[w] = cost

    for i in range(4):
        add({i: delta})
    for i, j in combinations(range(4), 2):
        for alpha in range(1, d):
            beta = (delta-alpha) % d
            if beta:
                add({i: alpha, j: beta})
    for left, right in ((1, 2), (3, 4)):
        for i, j in product((1, 2), repeat=2):
            add({4*left+i: delta, 4*right+j: delta})
    assert len(out) == 6*d
    assert Counter(out.values()) == Counter({2: 4, 4: 6*d-4})
    return out


def lower_shapes():
    # Deliberately omit L_left/P_right: its middle vertical has the opposite
    # sign, so keeping it would give THREE symbols except at order two.
    words = list(BASE)
    for left, right in ((1, 2), (3, 4)):
        for i, j in ((1, 1), (1, 2), (2, 2)):
            h = [0] * 20
            h[0], h[4*left+i], h[4*right+j] = 1, -1, -1
            words.append(current(h))
    return tuple(words)


class BinaryGame:
    def __init__(self):
        self.words = lower_shapes()
        self.limits = (2,) * 4 + (0,) * 6
        grouped = {}
        for q, length in enumerate(LENGTHS):
            capacity = length - USED[q]
            raw = tuple(w[q] for w in self.words)
            if not capacity or len(set(raw)) < 2:
                continue
            values = sorted(set(raw))
            assert len(values) == 2 and 0 in values and abs(values[1]-values[0]) == 1
            # Bit 0 is the zero current's reply; bit 1 is the other reply.
            prediction = tuple(int(x != 0) for x in raw)
            grouped.setdefault(prediction, []).append((q, capacity))
        self.predictions = tuple(grouped)
        self.groups = tuple(tuple(grouped[p]) for p in self.predictions)
        self.caps = tuple(sum(n for _, n in group) for group in self.groups)
        self.win = cache(self._win)

    def live(self, costs):
        return tuple(i for i, c in enumerate(costs) if c <= self.limits[i])

    def volume(self, costs, h):
        return sum(sum(comb(h, j) for j in range(min(h, self.limits[i]-costs[i])+1))
                   for i in self.live(costs))

    def choices(self, caps, costs):
        live = self.live(costs)
        qs = [q for q, n in enumerate(caps) if n and
              len({self.predictions[q][i] for i in live}) > 1]
        qs.sort(key=lambda q: abs(sum((1 if self.predictions[q][i] else -1)*
                                      (self.limits[i]+1-costs[i]) for i in live)))
        return qs

    def successor(self, caps, costs, q, reply):
        return (tuple(n-(j == q) for j, n in enumerate(caps)),
                tuple(min(self.limits[i]+1, c+(p != reply))
                      for i, (c, p) in enumerate(zip(costs, self.predictions[q]))))

    def _win(self, caps, costs, h):
        if len(self.live(costs)) <= 1:
            return True
        if not h or self.volume(costs, h) > 2**h:
            return False
        assert self.win.cache_info().misses < 50000, 'small-replay state bound'
        for q in self.choices(caps, costs):
            if all(self.win(*self.successor(caps, costs, q, a), h-1) for a in (0, 1)):
                return True
        return False

    def certificate(self, horizon):
        """Construct a losing DAG, then check it without consulting win()."""
        dag = {}

        def build(caps, costs, h):
            key = caps, costs, h
            if key in dag:
                return
            if self.volume(costs, h) > 2**h:
                dag[key] = None
                return
            branches = []
            for q in self.choices(caps, costs):
                for a in (0, 1):
                    child = (*self.successor(caps, costs, q, a), h-1)
                    if not self.win(*child):
                        branches.append((q, a, child))
                        build(*child)
                        break
                else:
                    raise AssertionError('A winning question invalidates the lower bound')
            dag[key] = tuple(branches)

        root = self.caps, (0,) * 10, horizon
        assert not self.win(*root)
        build(*root)
        # Independent inductive certificate check: every possible separating
        # question has an explicitly certified losing reply. Constant questions
        # have a cost-free common reply and cannot help at any later live subset.
        for (caps, costs, h), branches in dag.items():
            assert len(self.live(costs)) >= 2
            if branches is None:
                assert self.volume(costs, h) > 2**h
            else:
                assert h > 0
                assert {q for q, _, _ in branches} == set(self.choices(caps, costs))
                for q, a, child in branches:
                    assert child == (*self.successor(caps, costs, q, a), h-1)
                    assert child in dag
        return {"nodes": len(dag), "sphere_leaves": sum(v is None for v in dag.values()),
                "horizons": dict(sorted(Counter(k[2] for k in dag).items()))}


def recover(word, d):
    """Literal 48+11 upper policy for the unanimous ab-column branch.

    Derives its comparison current from the actual prefix; no totals or
    candidate identity are supplied. Returns the full 94-coordinate current.
    """
    assert d >= 2 and len(word) == 94
    used, trace = [0] * 24, []
    first = []

    def read(q):
        assert used[q] < LENGTHS[q]
        p = OFFSETS[q] + used[q]
        used[q] += 1
        trace.append(p)
        return word[p] % d

    first = [read(q) for q in range(20)]
    for e in range(5):
        for kind in SCREEN[4:]:
            q = 4*e+kind
            if used[q] < USED[q]:
                assert read(q) == first[q], 'Outside the unanimous branch'
    assert len(trace) == 48 and tuple(used) == USED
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
    live = classified_fibre(d, delta)

    def observe(q):
        r = (read(q)-baseline[q]) % d
        for w in list(live):
            live[w] += (w[q] != r)
            if live[w] > 4:
                del live[w]
        assert live, 'Illegal four-substitution word'
        return r

    a = observe(20)  # Actual V_a.
    if a not in (0, delta):
        observe(21)  # Actual V_b.
    elif a == 0:
        if observe(0) == delta and observe(1) == 0:
            observe(21)
    else:
        if observe(2) == 0 and observe(3) == 0:
            observe(21)
    weight = sum(5-c for c in live.values())
    assert len(trace)-48+weight-1 <= 11
    while len(live) > 1:
        q = next(q for q in range(24) if used[q] < LENGTHS[q] and
                 len({w[q] for w in live}) > 1)
        old_weight = sum(5-c for c in live.values())
        observe(q)
        assert sum(5-c for c in live.values()) < old_weight
    answer = next(iter(live))
    assert len(trace) <= 59 and len(trace) == len(set(trace))
    return physical(tuple((b+x) % d for b, x in zip(baseline, answer))), trace


def received(w, d, delta, suffix_errors=(), shift=None):
    out = list(physical(w))
    for q in range(20):
        for j in range(USED[q]):
            out[OFFSETS[q]+j] = delta if q == 0 else 0
    for p, value in suffix_errors:
        out[p] = value % d
    if shift is not None:
        out = [(a+b) % d for a, b in zip(out, physical(shift))]
    return tuple(out)


def main():
    assert sum(LENGTHS) == 94 and sum(USED) == 48
    game = BinaryGame()
    lower = game.certificate(10)
    assert len(game.predictions) == 16
    fibre_cases = 0
    translated_cases = 0
    for d in range(2, 13):
        h = [0]*20
        h[0], h[1], h[6], h[7] = 2, -2, 3, -3
        shift = current(h, d)
        for delta in range(1, d):
            fibre = classified_fibre(d, delta)
            for w in game.words:
                assert tuple(delta*x % d for x in w) in fibre
            for w, cost in fibre.items():
                answer, _ = recover(received(w, d, delta, shift=shift), d)
                expected = physical(tuple((a+b) % d for a, b in zip(w, shift)))
                assert answer == expected
                translated_cases += 1
            fibre_cases += 1
    fresh = tuple(OFFSETS[q]+j for q in range(24) for j in range(USED[q], LENGTHS[q]))
    assert len(fresh) == 46
    binary_cases, maximum = 0, 0
    witness = None
    for w, cost in classified_fibre(2, 1).items():
        full = physical(w)
        for number in range(5-cost):
            for error_positions in combinations(fresh, number):
                errors = tuple((p, 1-full[p]) for p in error_positions)
                word = received(w, 2, 1, errors)
                answer, trace = recover(word, 2)
                assert answer == full
                binary_cases += 1
                if len(trace) > maximum:
                    maximum = len(trace)
                    witness = {"honest_types": w, "changed_suffix": errors,
                               "received_word": word, "query_positions": trace}
    assert binary_cases == 4336 and maximum == 59
    # Third-value corruptions and nonunit/order-two delta at varied moduli.
    third_cases = 0
    for d in (3, 4, 6, 9, 12):
        for delta in range(1, d):
            for base in BASE:
                w = tuple(delta*x % d for x in base)
                for a, b in product(range(d), repeat=2):
                    errors = ((90, a), (91, b))  # Original V_a,V_b.
                    answer, _ = recover(received(w, d, delta, errors), d)
                    assert answer == physical(w)
                    third_cases += 1
    output = {"result": "Exact continuation 11, fixed-prefix total 59",
              "scope": "unanimous 48-prefix with nonzero syndrome delta*D_ab",
              "lower": {"integer_currents": 10, "binary_types": 16,
                        "horizon_10_wins": False, "certificate": lower,
                        "solver_cache": game.win.cache_info()._asdict()},
              "fibre_checks": {"moduli": [2, 12], "nonzero_delta_cases": fibre_cases,
                               "translated_honest_suffix_cases": translated_cases},
              "upper": {"complete_binary_words": binary_cases,
                        "third_value_cases": third_cases, "maximum_total": maximum,
                        "incorrect_currents": 0, "repeated_coordinates": 0},
              "longest_binary_witness": witness}
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
