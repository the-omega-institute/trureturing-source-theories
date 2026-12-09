#!/usr/bin/env python3
"""Exact Q(sqrt(2)) checks of the sparse comparator and hinge-value family.

No external dependencies; every path enumerated uses the seven actual edges.
The analytic proof, rather than this finite replay, proves the infinite value.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from itertools import product
from pathlib import Path
import hashlib
import json


@total_ordering
@dataclass(frozen=True)
class Q:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    def __add__(self, v):
        v = cv(v)
        return Q(self.a + v.a, self.b + v.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, v):
        return self + -cv(v)

    def __rsub__(self, v):
        return cv(v) - self

    def __mul__(self, v):
        v = cv(v)
        return Q(self.a * v.a + 2 * self.b * v.b,
                 self.a * v.b + self.b * v.a)

    __rmul__ = __mul__

    def __truediv__(self, v):
        v = cv(v)
        d = v.a * v.a - 2 * v.b * v.b
        assert d
        return self * Q(v.a / d, -v.b / d)

    def sign(self):
        a, b = self.a, self.b
        s = lambda x: (x > 0) - (x < 0)
        if not b:
            return s(a)
        if not a:
            return s(b)
        if s(a) == s(b):
            return s(a)
        return s(a) * s(a * a - 2 * b * b)

    def __lt__(self, v):
        return (self - v).sign() < 0

    def __eq__(self, v):
        if not isinstance(v, (Q, int, F)):
            return False
        v = cv(v)
        return self.a == v.a and self.b == v.b

    def encode(self):
        return [str(self.a), str(self.b)]


def cv(x):
    return x if isinstance(x, Q) else Q(x)


ZERO, ONE, TH = Q(), Q(1), Q(-1, 1)
E = ((0, 0), (1, 1), (2, 2), (0, 1), (1, 0), (0, 2), (2, 0))
M = {}
INV = {"I": "I"}


def sparse(d):
    return tuple(tuple(cv(d[i, j]) if (i, j) in d else None
                       for j in range(3)) for i in range(3))


M["I"] = sparse({ij: int(ij[0] == 0 and ij[1] != 0) for ij in E})
M["Z"] = sparse({ij: 0 for ij in E})
M["J"] = sparse({ij: -1 for ij in E})
M["S"] = sparse({ij: (0 if ij in ((0, 1), (1, 0), (2, 2)) else 2)
                 for ij in E})
M["B"] = sparse({ij: (0 if ij[0] == ij[1] or ij == (0, 2) else 2)
                 for ij in E})
DELTAS = {"p": TH, "m": TH - 1, "pi": -TH, "mi": 1 - TH}
for tag, delta in DELTAS.items():
    a, b = max(ZERO, -delta), min(ONE, 1 - delta)
    c = (-delta / 3, 2 * delta / 3, -delta / 3)
    d = {(i, i): c[i] for i in range(3)}
    d.update({(0, 1): b + c[1], (1, 0): -a + c[0],
              (0, 2): 1 + c[2], (2, 0): c[0]})
    M["X" + tag] = sparse(d)
    swap = (0, 2, 1)
    M["Y" + tag] = sparse({(swap[i], swap[j]): v for (i, j), v in d.items()})
for axis in "XY":
    for a, b in (("p", "pi"), ("m", "mi")):
        INV[axis + a], INV[axis + b] = axis + b, axis + a


def step(row, e):
    return tuple(min((row[i] + M[e][i][j] for i in range(3)
                      if row[i] is not None and M[e][i][j] is not None),
                     default=None) for j in range(3))


def run(word, row=(ZERO, ZERO, ZERO)):
    for e in word:
        row = step(row, e)
    return row


def mm(a, b):
    return tuple(tuple(min((a[i][k] + b[k][j] for k in range(3)
                           if a[i][k] is not None and b[k][j] is not None),
                          default=None) for j in range(3)) for i in range(3))


def paths(word, start=None):
    """Independent raw legal Bob walk enumeration, no min-plus recurrence."""
    totals = [None] * 3
    count = 0
    successors = tuple(tuple(j for a, j in E if a == i) for i in range(3))

    def visit(t, i, cost):
        nonlocal count
        if t == len(word):
            count += 1
            if totals[i] is None or cost < totals[i]:
                totals[i] = cost
            return
        for j in successors[i]:
            visit(t + 1, j, cost + M[word[t]][i][j])

    for i in range(3) if start is None else (start,):
        visit(0, i, ZERO)
    return tuple(totals), count


def rotate(axis, n):
    t, word = ZERO, []
    for _ in range(n):
        tag = "p" if t + TH < ONE else "m"
        word.append(axis + tag)
        t += DELTAS[tag]
        assert ZERO <= t < ONE
    return tuple(word), t


def canonical(n, m):
    u, x = rotate("X", n)
    v, y = rotate("Y", m)
    fwd = u + v
    inv = tuple(INV[e] for e in reversed(fwd))
    return fwd + ("S", "B", "S") + inv + ("Z", "Z"), x, y


def main():
    counts = {}
    alphabet = tuple(M)
    words = bob_paths = 0
    # Includes arbitrary violated guards, every literal tie, and all four starts.
    for n in range(4):
        for w in product(alphabet, repeat=n):
            for start in (None, 0, 1, 2):
                row = (ZERO,) * 3 if start is None else tuple(
                    ZERO if i == start else None for i in range(3))
                expected, c = paths(w, start)
                assert run(w, row) == expected, (w, start)
                bob_paths += c
            words += 1
    counts.update(arbitrary_words_through_3=words, raw_legal_bob_walks=bob_paths)

    C = mm(mm(M["S"], M["B"]), M["S"])
    assert C == tuple(tuple(Q(0 if i == j or (i, j) == (1, 2) else 2)
                           for j in range(3)) for i in range(3))
    counts["comparator_product"] = [[v.encode() for v in row] for row in C]
    vals = (ZERO, ONE, TH, 1 - TH, TH / 2, Q(F(1, 3)))
    checks = 0
    for x, y in product(vals, repeat=2):
        row = (ZERO, x, y)
        assert run(("S", "B", "S"), row) == (ZERO, x, min(x, y))
        assert run(("Z", "Z"), row) == (ZERO,) * 3
        checks += 1
    counts["closed_comparator_cases"] = checks

    guards = 0
    for axis in "XY":
        for tag, delta in DELTAS.items():
            a, b = max(ZERO, -delta), min(ONE, 1 - delta)
            for t, other in product((a, b, (a + b) / 2), (ZERO, ONE, TH)):
                x, y = (t, other) if axis == "X" else (other, t)
                row = (-(x + y) / 3, (2 * x - y) / 3, (2 * y - x) / 3)
                out = run((axis + tag,), row)
                assert sum(out, ZERO) == ZERO
                dx, dy = (delta, ZERO) if axis == "X" else (ZERO, delta)
                assert (out[1] - out[0], out[2] - out[0]) == (x + dx, y + dy)
                inv = INV[axis + tag]
                assert run((inv,), out) == row
                guards += 1
    counts["literal_closed_guard_inverse_cases"] = guards

    sample = []
    for n, m in product(range(25), repeat=2):
        w, x, y = canonical(n, m)
        loss = max(ZERO, y - x)
        assert len(w) == 2 * (n + m) + 5
        assert run(w) == (-loss,) * 3, (n, m)
        assert run(w + w) == (-2 * loss,) * 3
        if n < 2 and m < 2:
            direct, c = paths(w)
            assert direct == (-loss,) * 3
            bob_paths += c
        if (n, m) in ((0, 0), (0, 1), (1, 0), (1, 1), (2, 1), (1, 2), (7, 9)):
            sample.append({"n": n, "m": m, "duration": len(w), "x": x.encode(),
                           "y": y.encode(), "gain": (-loss).encode(),
                           "value": (-loss / len(w)).encode()})
    counts["canonical_pairs"] = 625
    counts["raw_legal_bob_walks_including_complete_returns"] = bob_paths
    counts["exact_value_examples"] = sample

    # Independent enumeration of all legal Alice words in small primitive graphs.
    horizons = 0
    for n, m in ((0, 1), (1, 0), (1, 1), (1, 2)):
        w, x, y = canonical(n, m)
        L = len(w)
        q = -max(ZERO, y - x)
        assert q / L > -ONE
        for N in range(2 * L + 4):
            # The exact optimized horizon has a finite expression: k full cycles,
            # r final cycle edges, and j loops at P, kL+r+j=N, 0<=r<L.
            brute = []
            def alice(t, vertex, row):
                if t == N:
                    brute.append(min(row))
                    return
                if vertex == 0:
                    alice(t + 1, 0, step(row, "J"))
                alice(t + 1, (vertex + 1) % L, step(row, w[vertex]))
            alice(0, 0, (ZERO,) * 3)
            candidates = []
            for r in range(min(L - 1, N) + 1):
                tail = min(run(w[:r]))
                for k in range((N - r) // L + 1):
                    j = N - r - k * L
                    candidates.append(k * q - j + tail)
            assert max(brute) == max(candidates)
            horizons += 1
    counts["small_primitive_optimized_horizons"] = horizons
    # The exact test matrices are unequal-toll already, and X_theta recovers §188.
    X = M["Xp"]
    fees = [X[0][i] + X[i][0] - X[0][0] - X[i][i] for i in (1, 2)]
    assert fees == [1 - TH, ONE]
    counts["unequal_pair_invariants"] = [v.encode() for v in fees]

    result = {"status": "PASS", "arithmetic": "exact rational pairs a+b*sqrt(2)",
              "bob_vertices": 3, "bob_edges": [list(x) for x in E],
              "alphabet_size": len(M), "checks": counts,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "scope": "Finite implementation replay; all-length value and rigidity are proved in Theory §189."}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
