#!/usr/bin/env python3
"""Exact sparse-Bob threshold/equality separation. Python 3, standard library only."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from itertools import product
from pathlib import Path
import hashlib
import json
import math


@total_ordering
@dataclass(frozen=True)
class Q:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    def __add__(self, other):
        other = cv(other)
        return Q(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, other):
        return self + -cv(other)

    def __rsub__(self, other):
        return cv(other) - self

    def __mul__(self, other):
        other = cv(other)
        return Q(self.a * other.a + 2 * self.b * other.b,
                 self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = cv(other)
        norm = other.a * other.a - 2 * other.b * other.b
        assert norm
        return self * Q(other.a / norm, -other.b / norm)

    def sign(self):
        a, b = self.a, self.b
        sg = lambda t: (t > 0) - (t < 0)
        if not b:
            return sg(a)
        if not a:
            return sg(b)
        if sg(a) == sg(b):
            return sg(a)
        return sg(a) * sg(a * a - 2 * b * b)

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __eq__(self, other):
        if not isinstance(other, (Q, int, F)):
            return False
        other = cv(other)
        return self.a == other.a and self.b == other.b

    def __str__(self):
        return f"({self.a})+({self.b})*sqrt(2)"


def cv(x):
    return x if isinstance(x, Q) else Q(x)


ZERO, ONE, TH = Q(), Q(1), Q(-1, 1)
E = ((0, 0), (1, 1), (2, 2), (0, 1), (1, 0), (0, 2), (2, 0))
DELTAS = {"p": TH, "m": TH - ONE, "pi": -TH, "mi": ONE - TH}
SCALARS = {"s+1": ONE / 3, "s-1": -ONE / 3,
           "s+t": TH / 3, "s-t": -TH / 3}
M = {}
INV = {"I": "I"}


def sparse(entries):
    return tuple(tuple(entries.get((i, j)) for j in range(3)) for i in range(3))


BASE = {(i, j): Q(int(i == 0 and j != 0)) for i, j in E}
M["I"] = sparse(BASE)
M["Z"] = sparse({ij: ZERO for ij in E})
for tag, delta in DELTAS.items():
    low, high = max(ZERO, -delta), min(ONE, ONE - delta)
    center = (-delta / 3, 2 * delta / 3, -delta / 3)
    entries = {(i, i): center[i] for i in range(3)}
    entries.update({(0, 1): high + center[1], (1, 0): -low + center[0],
                    (0, 2): ONE + center[2], (2, 0): center[0]})
    M["X" + tag] = sparse(entries)
    swap = (0, 2, 1)
    M["Y" + tag] = sparse({(swap[i], swap[j]): v for (i, j), v in entries.items()})
for axis in "XY":
    for first, second in (("p", "pi"), ("m", "mi")):
        INV[axis + first], INV[axis + second] = axis + second, axis + first
for name, shift in SCALARS.items():
    M[name] = sparse({ij: v + shift for ij, v in BASE.items()})
ALPHABET = tuple(M)


def step(row, letter):
    matrix = M[letter]
    out = []
    for j in range(3):
        candidates = [row[i] + matrix[i][j] for i in range(3)
                      if row[i] is not None and matrix[i][j] is not None]
        out.append(min(candidates) if candidates else None)
    return tuple(out)


def run(word, row=(ZERO, ZERO, ZERO)):
    for letter in word:
        row = step(row, letter)
    return row


def payoff(row):
    return min(x for x in row if x is not None)


def mu(row):
    return sum(row, ZERO) / 3


def phase(row):
    return row[1] - row[0], row[2] - row[0]


def rotate_word(axis, count):
    x, word = ZERO, []
    for _ in range(count):
        tag = "p" if x + TH < ONE else "m"
        word.append(axis + tag)
        x += DELTAS[tag]
        assert ZERO <= x < ONE
    return tuple(word), x


def grid(k):
    out = []
    for a, b in product(range(k + 1), repeat=2):
        wx, x = rotate_word("X", a)
        wy, y = rotate_word("Y", b)
        word = wx + ("I",) * (k - a) + wy + ("I",) * (k - b)
        row = run(word)
        assert mu(row) == ZERO and phase(row) == (x, y)
        inverse = tuple(INV[e] for e in reversed(word))
        assert run(inverse, row) == (ZERO,) * 3
        out.append(((a, b), word, row, inverse))
    assert len({r for _, _, r, _ in out}) == (k + 1) ** 2
    return out


def scalar_word(g):
    # g=(a+b*theta)/3, so a=3*(g.a+g.b), b=3*g.b.
    a, b = 3 * (g.a + g.b), 3 * g.b
    assert a.denominator == b.denominator == 1
    a, b = int(a), int(b)
    return (("s+1" if a >= 0 else "s-1",) * abs(a)
            + ("s+t" if b >= 0 else "s-t",) * abs(b))


def floor_q(x):
    # Binary exact search, including negative x.
    lo, hi = -1, 1
    while x < lo:
        lo *= 2
    while not x < hi:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if x < mid:
            hi = mid
        else:
            lo = mid
    return lo


def convergent(bound):
    p0, q0, p1, q1 = 0, 1, 1, 2
    while q1 < bound:
        p0, q0, p1, q1 = p1, q1, 2 * p1 + p0, 2 * q1 + q0
    assert math.gcd(p1, q1) == 1
    assert q1 < 3 * bound
    assert abs_q(TH - Q(F(p1, q1))) < Q(F(1, q1 * q1))
    return p1, q1


def abs_q(x):
    return -x if x < ZERO else x


def shift_above(tau, k):
    _, q = convergent(192 * k)
    for b in range(q):
        a = floor_q(3 * tau - b * TH) + 1
        g = (Q(a) + b * TH) / 3
        if tau < g < tau + Q(F(1, 144 * k)):
            word = scalar_word(g)
            assert len(word) < 3 * abs_q(tau) + 1152 * k + 2
            return g, word
    raise AssertionError("Convergent covering lemma violated")


def main():
    evidence = {"arithmetic": "exact rational pairs in Q(sqrt(2)); no floating comparisons",
                "alphabet_size": len(M), "bob_edges": E}
    assert len(M) == 14
    assert all(any((i, h) in E and (h, j) in E for h in range(3))
               for i, j in product(range(3), repeat=2))
    for matrix in M.values():
        assert {(i, j) for i, j in product(range(3), repeat=2)
                if matrix[i][j] is not None} == set(E)
        for i, j in E:
            cost = matrix[i][j]
            assert (3 * cost.a).denominator == (3 * cost.b).denominator == 1
            assert abs_q(cost) <= Q(F(4, 3))
            assert abs(3 * cost.a) <= 5 and abs(3 * cost.b) <= 2
    # The proof's sharper coefficient bound is in the (1,theta) basis.
    for matrix in M.values():
        for i, j in E:
            cost = matrix[i][j]
            assert abs(3 * (cost.a + cost.b)) <= 4 and abs(3 * cost.b) <= 4
    evidence["primitive_exponent"] = 2
    for b in range(3):
        initial = tuple(ZERO if j == b else None for j in range(3))
        assert run(("Z", "Z"), initial) == (ZERO,) * 3
    assert run(("Z", "Z")) == (ZERO,) * 3

    # Independent complete enumeration of legal Bob walks, both indices retained.
    alice_count, bob_count = 0, 0
    for n in range(4):
        walks = [p for p in product(range(3), repeat=n + 1)
                 if all((p[t], p[t + 1]) in E for t in range(n))]
        for word in product(ALPHABET, repeat=n):
            all_starts = [[None] * 3 for _ in range(3)]
            for p in walks:
                value = sum((M[word[t]][p[t]][p[t + 1]] for t in range(n)), ZERO)
                old = all_starts[p[0]][p[-1]]
                if old is None or value < old:
                    all_starts[p[0]][p[-1]] = value
                bob_count += 1
            for b in range(3):
                initial = tuple(ZERO if j == b else None for j in range(3))
                assert run(word, initial) == tuple(all_starts[b])
            free = tuple(min(all_starts[b][j] for b in range(3)
                             if all_starts[b][j] is not None) for j in range(3))
            assert run(word) == free
            assert payoff(free) <= Q(F(n, 3))
            alice_count += 1
    evidence["offline_enumeration"] = {"alice_words_through_length_3": alice_count,
                                       "legal_bob_paths_evaluated": bob_count,
                                       "starts": ["free", 0, 1, 2],
                                       "checked": "all three terminal scores, then free terminal minimum"}
    print("offline enumeration passed", alice_count, bob_count, flush=True)

    guard_checks = 0
    points = [Q(F(i, 4)) for i in range(-4, 9)]
    points += [ZERO, ONE, TH, ONE - TH]
    for name in ("I",) + tuple(axis + tag for axis in "XY" for tag in DELTAS):
        for x, y in product(points, repeat=2):
            row = (-(x + y) / 3, (2 * x - y) / 3, (2 * y - x) / 3)
            new = step(row, name)
            expected = ZERO <= x <= ONE and ZERO <= y <= ONE
            if name != "I":
                delta = DELTAS[name[1:]]
                active = x if name[0] == "X" else y
                expected = expected and ZERO <= active + delta <= ONE
            assert mu(new) <= mu(row)
            assert (mu(new) == mu(row)) == expected
            guard_checks += 1
    evidence["closed_guard_checks"] = guard_checks

    cross_count, exact_matrix = 0, None
    for k in range(1, 7):
        gs = grid(k)
        table = []
        for index, _, row, _ in gs:
            line = []
            for target, _, _, inverse in gs:
                result = run(inverse, row)
                value = payoff(result)
                assert (value == ZERO) == (index == target)
                if index != target:
                    assert value < -Q(F(1, 144 * k))
                    cross_count += 1
                line.append(str(value))
            table.append(line)
        if k == 3:
            exact_matrix = {"k": k, "indices": [ij for ij, *_ in gs],
                            "entry": "W(u_row inverse(u_column))", "values": table}
        print("grid cross-separation passed", k, len(gs), flush=True)
    Path("separation-matrix-k3.json").write_text(json.dumps(exact_matrix, indent=2) + "\n")
    evidence["grid_checks"] = {"k": list(range(1, 7)), "strict_ordered_cross_pairs": cross_count,
                               "uniform_gap": "-W>1/(144*k)"}

    witnesses = []
    k = 3
    gs = grid(k)
    for tau in (Q(F(1, 2)), Q(F(-2, 7), F(3, 5)), TH / 3, ZERO):
        in_lattice = ((3 * tau.a).denominator == (3 * tau.b).denominator == 1)
        g, scalars = (tau, scalar_word(tau)) if in_lattice else shift_above(tau, k)
        first, second = gs[1], gs[-2]
        suffix = first[3] + scalars
        target_value = payoff(run(suffix, first[2]))
        other_value = payoff(run(suffix, second[2]))
        assert target_value == g and target_value >= tau and other_value < tau
        for b in (None, 0, 1, 2):
            initial = (ZERO,) * 3 if b is None else tuple(ZERO if j == b else None for j in range(3))
            assert payoff(run(("Z", "Z") + first[1] + suffix, initial)) == target_value
            assert payoff(run(("Z", "Z") + second[1] + suffix, initial)) == other_value
        witnesses.append({"tau": str(tau), "tau_in_Gamma": in_lattice, "shift": str(g),
                          "first_grid_index": first[0], "second_grid_index": second[0],
                          "first_prefix": ("Z", "Z") + first[1],
                          "second_prefix": ("Z", "Z") + second[1], "common_suffix": suffix,
                          "first_payoff": str(target_value), "second_payoff": str(other_value),
                          "first_is_exact_equality": target_value == tau,
                          "all_four_start_conventions_replayed": True})
    evidence["literal_witnesses"] = witnesses
    evidence["status"] = "PASS"
    Path("exact-replay-result.json").write_text(json.dumps(evidence, indent=2) + "\n")
    fixture = {"basis": "a+b*sqrt(2)", "bob_edges": E,
               "matrices": {e: [[None if x is None else [str(x.a), str(x.b)] for x in row]
                                  for row in matrix] for e, matrix in M.items()}}
    Path("fixture.json").write_text(json.dumps(fixture, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "alice_words": alice_count,
                      "legal_bob_paths": bob_count, "guard_checks": guard_checks,
                      "strict_cross_pairs": cross_count}), flush=True)


if __name__ == "__main__":
    main()
