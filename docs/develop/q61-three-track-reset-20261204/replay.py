#!/usr/bin/env python3
"""Light exact replay of the three-track switching/reset theorem.

Standard library only; run with -B. Fraction-pair K arithmetic follows
the previous next-q61-equal-rate-critical-language-20261204/replay.py.
This is standalone and writes only its result beside this script.
The Bob-history enumeration is independent of row propagation.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import json


@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    @staticmethod
    def of(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, other):
        other = self.of(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.of(other)

    def __rsub__(self, other):
        return self.of(other) + -self

    def __mul__(self, other):
        other = self.of(other)
        return K(self.a*other.a + 2*self.b*other.b,
                 self.a*other.b + self.b*other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.of(other)
        norm = other.a*other.a - 2*other.b*other.b
        if not norm:
            raise ZeroDivisionError
        return self*K(other.a/norm, -other.b/norm)

    def sign(self):
        if not self.b:
            return (self.a > 0) - (self.a < 0)
        if not self.a:
            return (self.b > 0) - (self.b < 0)
        if self.a*self.b > 0:
            return (self.a > 0) - (self.a < 0)
        norm = self.a*self.a - 2*self.b*self.b
        return ((norm > 0) - (norm < 0))*((self.a > 0) - (self.a < 0))

    def __lt__(self, other):
        return (self-other).sign() < 0

    def __le__(self, other):
        return (self-other).sign() <= 0

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def pair(self):
        return [str(self.a), str(self.b)]


Z, O = K(), K(1)
IDENTITY = (0, 1, 2)
PERMS = tuple(permutations(range(3)))


def clamp(x, lo, hi):
    return min(max(x, lo), hi)


def row_step(row, matrix):
    return tuple(min(row[i]+matrix[i][j] for i in (0, 1))
                 for j in (0, 1))


def row_word(edges, word, row=(Z, Z)):
    for e in word:
        row = row_step(row, edges[e]["Q"])
    return row


def brute_bob(edges, word):
    return min(sum((edges[e]["Q"][states[t]][states[t+1]]
                    for t, e in enumerate(word)), Z)
               for states in product((0, 1), repeat=len(word)+1))


def physical(e, x):
    p = clamp(x, e["lo"], e["hi"])
    return p+e["k"], e["tau"]-abs(x-p)/2


def maxplus(a, b):
    return [[max(a[i][k]+b[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def assignment(a):
    weights = [sum((a[i][p[i]] for i in range(3)), Z) for p in PERMS]
    best = max(weights)
    return best, [p for p, w in zip(PERMS, weights) if w == best]


def period_bob_matrix(edges, word):
    matrix = edges[word[0]]["Q"]
    for e in word[1:]:
        q = edges[e]["Q"]
        matrix = tuple(tuple(min(matrix[i][k]+q[k][j] for k in (0, 1))
                             for j in (0, 1)) for i in (0, 1))
    return matrix


def fixed_phase(edges, word):
    # Composition has form clamp(x+shift, lower, upper).
    shift, lower, upper = Z, Z, O
    for eid in word:
        e = edges[eid]
        shift += e["k"]
        lower = clamp(lower, e["lo"], e["hi"])+e["k"]
        upper = clamp(upper, e["lo"], e["hi"])+e["k"]
    assert shift != Z  # Irrational n*alpha minus an integer.
    return upper if Z < shift else lower


def legal_words(edges, start, length):
    if not length:
        yield ()
        return
    for eid, e in enumerate(edges):
        if e["i"] == start:
            for suffix in legal_words(edges, e["j"], length-1):
                yield (eid,)+suffix


def fixture(alpha, u, v, w):
    a = [[Z, u, K(-3)], [K(-3), Z, K(-3)], [w, K(-3), Z]]
    b = [[Z, K(-3), K(-3)], [K(-3), Z, v], [K(-3), K(-3), Z]]
    cut = O-alpha
    edges = []
    lookup = {}
    for chart, (lo, hi, k, matrix) in enumerate(
            ((Z, cut, alpha, a), (cut, O, alpha-O, b))):
        for i, j in product(range(3), repeat=2):
            tau = matrix[i][j]
            q = ((tau+k/2, tau-k/2-lo),
                 (tau+k/2+hi, tau-k/2))
            lookup[chart, i, j] = len(edges)
            edges.append(dict(chart=chart, i=i, j=j, lo=lo, hi=hi,
                              k=k, tau=tau, Q=q))
    return a, b, edges, lookup


def check_case(alpha, rewards):
    u, v, w = map(K.of, rewards)
    assert Z < alpha < O/3
    total = u+v+w
    delta = O-3*alpha
    beta = min(total, O/2)
    q = (total-beta)/3
    lam = alpha*beta+q
    assert lam == max(alpha*total, total/3-delta/6)
    offsets = (u-q, Z, u+w-2*q)
    uncut_offsets = (u, Z, u+w)
    a, b, edges, ix = fixture(alpha, u, v, w)
    counts = dict(physical_formula=0, potential=0, uncut_potential=0,
                  contact_outputs=0, assignments=12, alice_words=0,
                  bob_walks=0, closed_periods=0, critical_prefixes=0,
                  product_obstructions=0, period_eigenrows=0)
    assert assignment(a) == (Z, [IDENTITY])
    assert assignment(b) == (Z, [IDENTITY])

    for e in edges:
        points = {Z, O, e["lo"], e["hi"],
                  (e["lo"]+e["hi"])/2}
        if Z < e["lo"]:
            points.add(e["lo"]/2)
        if e["hi"] < O:
            points.add((e["hi"]+O)/2)
        for x in points:
            y, gain = physical(e, x)
            row = row_step((x/2, -x/2), e["Q"])
            assert row[0]-row[1] == y
            assert (row[0]+row[1])/2 == gain
            assert Z <= y <= O
            counts["physical_formula"] += 1
            slack = (lam+beta*x+offsets[e["i"]]-gain
                     -beta*y-offsets[e["j"]])
            assert Z <= slack
            counts["potential"] += 1
            p = clamp(x, e["lo"], e["hi"])
            if total < O/2 and x != p:
                assert Z < slack
            if e["tau"] == K(-3):
                assert K(F(5, 6)) <= slack
        for x in {e["lo"], e["hi"], (e["lo"]+e["hi"])/2}:
            y, gain = physical(e, x)
            assert gain == e["tau"]
            assert Z <= (alpha*total+total*x+uncut_offsets[e["i"]]
                         -gain-total*y-uncut_offsets[e["j"]])
            counts["uncut_potential"] += 1

    for i, j in product(range(3), repeat=2):
        assert physical(edges[ix[0, i, j]], O-alpha)[0] == O
        assert physical(edges[ix[1, i, j]], O-alpha)[0] == Z
        counts["contact_outputs"] += 2

    # AAB is genuinely uncut on the open interval (delta, 1-2 alpha).
    test_phase = (delta+O-2*alpha)/2
    assert delta < test_phase < O-2*alpha
    product_matrix = maxplus(maxplus(a, a), b)
    assert total <= product_matrix[2][2]
    assert total <= assignment(product_matrix)[0]
    cycle = (ix[0, 2, 0], ix[0, 0, 1], ix[1, 1, 2])
    phase, gain = test_phase, Z
    for eid in cycle:
        edge = edges[eid]
        assert edge["lo"] < phase < edge["hi"]
        phase, step_gain = physical(edge, phase)
        gain += step_gain
    assert gain == total
    if Z < total:
        assert Z < assignment(product_matrix)[0]
        counts["product_obstructions"] += 1

    # Critical path from actual Alice vertex 2 and actual zero Bob row.
    state, phase, row, gain, b_count = 2, Z, (Z, Z), Z, 0
    for n in range(1, 257):
        chart = 0 if phase < O-alpha else 1
        if chart == 1:
            assert state == 1
            target = 2
            b_count += 1
        elif state == 2:
            target = 0
        elif state == 0:
            target = 1
        else:
            target = 1
        edge = edges[ix[chart, state, target]]
        assert edge["lo"] <= phase <= edge["hi"]
        phase, step_gain = physical(edge, phase)
        gain += step_gain
        row = row_step(row, edge["Q"])
        state = target
        assert phase == n*alpha-b_count
        assert phase == row[0]-row[1]
        assert gain == (row[0]+row[1])/2
        assert gain == n*alpha*total+u+w-(total*phase+uncut_offsets[state])
        assert min(row) == gain-phase/2
        assert state == (2 if phase < alpha else 0 if phase < 2*alpha else 1)
        counts["critical_prefixes"] += 1

    period_gain = total-delta/2
    assert row_word(edges, cycle) == (period_gain, period_gain)
    assert brute_bob(edges, cycle) == period_gain
    row = (Z, Z)
    for n in range(1, 17):
        row = row_word(edges, cycle, row)
        assert row == (n*period_gain, n*period_gain)
        counts["period_eigenrows"] += 1
    if O/2 <= total:
        assert period_gain/3 == lam
    else:
        assert period_gain/3 < lam

    for start in range(3):
        for length in range(1, 4):
            for word in legal_words(edges, start, length):
                row = row_word(edges, word)
                assert min(row) == brute_bob(edges, word)
                phase, gain = Z, Z
                for eid in word:
                    phase, step_gain = physical(edges[eid], phase)
                    gain += step_gain
                assert row == (gain+phase/2, gain-phase/2)
                end = edges[word[-1]]["j"]
                assert min(row) <= (length*lam+offsets[start]
                                    -(beta*phase+offsets[end])-phase/2)
                counts["alice_words"] += 1
                counts["bob_walks"] += 2**(length+1)
                if end != start:
                    continue
                phase = fixed_phase(edges, word)
                fixed = phase
                gain, strict_clips = Z, 0
                for eid in word:
                    edge = edges[eid]
                    strict_clips += phase != clamp(phase, edge["lo"], edge["hi"])
                    phase, step_gain = physical(edge, phase)
                    gain += step_gain
                assert phase == fixed
                assert strict_clips > 0
                matrix = period_bob_matrix(edges, word)
                bob_cycle_mean = min(matrix[0][0], matrix[1][1],
                                     (matrix[0][1]+matrix[1][0])/2)
                assert gain == bob_cycle_mean
                assert gain/length <= lam
                if total < O/2:
                    assert gain/length < lam
                counts["closed_periods"] += 1

    return dict(alpha=alpha.pair(), rewards=[x.pair() for x in (u, v, w)],
                S=total.pair(), value=lam.pair(), uncut_rate=(alpha*total).pair(),
                clipped_period_rate=(period_gain/3).pair(),
                periodic_optimizer=(O/2 <= total), counts=counts)


def main():
    alphas = (K(1, F(-1, 2)), K(F(-1, 2), F(1, 2)))
    rewards = ((0, 0, 0), (F(1, 12),)*3, (F(1, 6),)*3,
               (F(1, 3),)*3, (F(1, 8), F(1, 4), F(1, 16)),
               (F(1, 8), F(1, 4), F(1, 8)), (1, 0, 0),
               (1, 1, 1), (0, 1, 0))
    results = [check_case(alpha, reward) for alpha in alphas for reward in rewards]
    totals = {key: sum(case["counts"][key] for case in results)
              for key in results[0]["counts"]}
    result = dict(status="PASS", arithmetic="exact Q(sqrt(2)), Fraction pairs",
                  theory_pin="a8c53038192a22997cc00fc18f41615553358ccb",
                  cases=results, totals=totals,
                  scope="Finite corroboration; all-length claims use proof.txt.")
    target = Path(__file__).resolve().with_name("replay-result.json")
    target.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(dict(status="PASS", cases=len(results), totals=totals)))


if __name__ == "__main__":
    main()
