#!/usr/bin/env python3
"""Small literal-mask replay; imports the archived, read-only core decoder.

Run: /opt/homebrew/bin/python3.12 -I -B check_transfer.py
This is finite evidence for the proof, not a proof by sampling.
"""
from collections import Counter
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
from random import Random
import sys

ROOT = Path(__file__).resolve().parent.parent
spec = spec_from_file_location('archived_theta', ROOT / 'smith-bare-theta-four-adaptive-20261201/replay.py')
old = module_from_spec(spec)
spec.loader.exec_module(old)
local = old.local
U, P, L, Q = range(4)
CORE = old.EDGES
ORDER = old.STANDARD
LENGTHS = (4, 5, 4, 5)


@lru_cache(maxsize=2048)
def costs(modulus, prefix):
    """Exact minimum horizontal discrepancies at every row total."""
    counts = [Counter(v for j, v in prefix if j == k) for k in range(4)]
    per_path = [[sum(c.values()) - c[v] for v in range(modulus)] for c in counts]
    result = [100] * modulus
    for row in product(range(modulus), repeat=4):
        value = sum(per_path[k][row[k]] for k in range(4))
        total = sum(row) % modulus
        result[total] = min(result[total], value)
    return tuple(result)


class Transfer:
    def __init__(self, modulus, attachments, rows, errors, eps, rng):
        self.modulus = modulus
        self.edges = CORE + attachments
        x, y = sum(rows[1]) % modulus, sum(rows[3]) % modulus
        lifted_totals = (-x-y, x, x, y, y) + (0,) * len(attachments)
        assert all((sum(row)-target) % modulus == 0 for row, target in zip(rows, lifted_totals))
        self.rows = [list(row[:3]) + [target-sum(row[:3])]
                     for row, target in zip(rows, lifted_totals)]
        self.errors = errors.copy()
        assert len(errors) <= 4 and all(delta % modulus for delta in errors.values())
        self.eps = eps
        self.n = 1 + max(v for edge in self.edges for v in edge)
        self.prefix = [[] for _ in self.edges]
        self.queried = set()
        self.flags = {}
        self.path_signs = {(e, k, i): rng.choice((-1, 1)) for e in range(len(rows))
                           for k, length in enumerate(LENGTHS) for i in range(length)}
        self.verticals = [0] * self.n
        for (a, b), row in zip(self.edges, self.rows):
            self.verticals[a] += row[U] + row[P]
            self.verticals[b] -= row[U] + row[P]

    def read(self, e, k):
        i = sum(j == k for j, _ in self.prefix[e])
        assert i < LENGTHS[k]
        key = (e, k, i)
        assert key not in self.queried
        self.queried.add(key)
        sign = self.path_signs[key]
        raw = sign * (self.rows[e][k] + self.errors.get(key, 0))
        value = sign * raw % self.modulus
        self.prefix[e].append((k, value))
        return value

    def vertical(self, v):
        key = ('v', v)
        assert key not in self.queried
        self.queried.add(key)
        return (self.verticals[v] + self.errors.get(key, 0)) % self.modulus

    def first_four(self, e):
        return [self.read(e, k) for k in range(4)]

    def screen(self, e):
        for k in ORDER[4:]:
            if self.read(e, k) != self.first[e][k]:
                self.flags[e] = k
                break

    def gain(self, e, row):
        return self.eps[e] * (row[U] + row[Q])

    def local_gain(self, e, total, budget, cap, endpoints=()):
        endpoints = iter(endpoints)

        def vertical():
            v = next(endpoints)
            outside = 0
            for i, (a, b) in enumerate(self.edges):
                if i != e:
                    outside += ((v == b) - (v == a)) * (self.first[i][U] + self.first[i][P])
            a, b = self.edges[e]
            sigma = (v == b) - (v == a)
            return -sigma * (self.vertical(v) + outside) % self.modulus

        count = 2 if budget == 4 else int(budget == 3 and sum(self.first[e]) % self.modulus == total)
        if budget == 3 and self.flags[e] is None:
            count = 1
        return self.eps[e] * local.decode(tuple(self.prefix[e]), total, budget, cap,
                                         lambda k: self.read(e, k), vertical,
                                         count, self.modulus)

    def wrong_clean_gain(self, e):
        first = self.first[e]
        u = self.read(e, U)
        if u != first[U]:
            changed = all(self.read(e, k) == first[k] for k in (P, L))
            return self.gain(e, first) + self.eps[e] * (u - first[U]) * changed
        q = self.read(e, Q)
        changed = q != first[Q] and self.read(e, Q) != first[Q]
        return self.gain(e, first) + self.eps[e] * (q - first[Q]) * changed

    def run(self):
        m = len(self.edges)
        self.first = [None] * m
        for e in range(5, m):
            self.first[e] = self.first_four(e)
            if sum(self.first[e]) % self.modulus:
                self.flags[e] = None  # known-zero sum flag at four
            else:
                self.screen(e)
        if not self.flags:
            branch_gain = sum(self.gain(e, self.first[e]) for e in range(5, m))
            offsets = [0] * 4
            induced = set()
            for e in range(5, m):
                a, b = self.edges[e]
                estimated = self.first[e][U] + self.first[e][P]
                actual = self.rows[e][U] + self.rows[e][P]
                for v, sigma in ((a, -1), (b, 1)):
                    if v < 4:
                        offsets[v] += sigma * estimated
                        if (estimated - actual) % self.modulus:
                            induced.add(v)
            branch_cost = sum(self.errors.get(key, 0) % self.modulus != 0 for key in self.queried)
            assert len(induced) <= branch_cost
            horizontal = lambda e, k: self.eps[e] * self.read(e, k)
            vertical = lambda v: (self.vertical(v) + offsets[v]) % self.modulus
            answer, branch = old.Theta(self.modulus, horizontal, vertical, self.eps[:5]).run()
            return branch_gain + answer, 'unanimous / ' + branch

        for e in range(5):
            self.first[e] = self.first_four(e)
            self.screen(e)
        tables = [costs(self.modulus, tuple(prefix)) for prefix in self.prefix]
        feasible = []
        for x, y in product(range(self.modulus), repeat=2):
            totals = ((-x-y) % self.modulus, x, x, y, y) + (0,) * (m-5)
            weight = sum(tables[e][totals[e]] for e in range(m))
            if weight <= 4:
                feasible.append((totals, weight))
        assert feasible
        clean = [e for e in range(m) if e not in self.flags]
        if len(feasible) > 1:
            assert all(weight == 4 for _, weight in feasible)
            for totals, _ in feasible:
                assert all(tables[e][totals[e]] == 1 for e in self.flags)
            answer = sum(self.gain(e, self.first[e]) for e in clean)
            for e, kind in self.flags.items():
                if kind is None:
                    answer += self.eps[e] * sum(self.read(e, k) for k in (U, Q))
                else:
                    count = sum(k == kind for k, _ in self.prefix[e])
                    if count == 2:
                        actual = self.read(e, kind)
                    else:
                        actual = Counter(v for k, v in self.prefix[e] if k == kind).most_common(1)[0][0]
                    row = self.first[e].copy()
                    row[kind] = actual
                    answer += self.gain(e, row)
            return answer, 'tree flag / ambiguous saturated'

        totals, _ = feasible[0]
        wrong = [e for e in clean if sum(self.first[e]) % self.modulus != totals[e]]
        answer = sum(self.gain(e, self.first[e]) for e in clean if e not in wrong)
        h, r = len(self.flags), len(wrong)
        for e in wrong:
            budget = 4 - h - 2*(r-1)
            assert budget <= 3
            answer += self.wrong_clean_gain(e) if budget == 3 else self.gain(e, self.first[e])
        for e in self.flags:
            if r or h >= 3:
                answer += self.local_gain(e, totals[e], 2, 10)
            elif h == 1:
                answer += self.local_gain(e, totals[e], 4, 15, self.edges[e])
            else:
                other, = [i for i in self.flags if i != e]
                free, = [v for v in self.edges[e] if v not in self.edges[other]][:1]
                answer += self.local_gain(e, totals[e], 3, 12, (free,))
        return answer, f'tree flag / unique h={h} r={r}'


def main():
    rng = Random(20261203)
    branches = Counter()
    maxima_by_t = Counter()
    maximum = 0
    total = 0
    shapes = [((root, 4),) for root in range(4)] + [
        ((0, 4), (4, 5), (5, 6)), ((2, 4), (2, 5), (2, 6)),
        ((0, 4), (1, 5), (5, 6))]

    def check(q, attachments, rows, errors, wanted=None):
        nonlocal total, maximum
        eps = tuple(rng.choice((-1, 1)) for _ in rows)
        run = Transfer(q, attachments, rows, errors, eps, rng)
        result, branch = run.run()
        assert result % q == sum(run.gain(e, row) for e, row in enumerate(rows)) % q, (q, branch)
        assert len(run.queried) <= 10*len(rows) + 5, (branch, len(run.queried))
        if wanted:
            assert branch.startswith(wanted), (branch, wanted)
        branches[branch] += 1
        maximum = max(maximum, len(run.queried))
        maxima_by_t[len(attachments)] = max(maxima_by_t[len(attachments)], len(run.queried))
        total += 1

    for q, d in ((3, 1), (9, 1), (9, 3), (25, 5), (27, 9)):
        for attachments in shapes:
            m = 5 + len(attachments)
            zero = [[0]*4 for _ in range(m)]
            # The unresolved core triangle, with exactly one external sum flag.
            errors = {(0, U, 1): -d, (1, P, 0): d, (1, P, 1): d, (5, P, 0): d}
            check(q, attachments, zero, errors, 'tree flag / ambiguous')
            # A clean branch whose wrong upper contribution affects its core root.
            rows = [row.copy() for row in zero]
            rows[5][P], rows[5][L] = d, -d
            errors = {(5, P, 0): -d, (5, P, 1): -d, (5, L, 0): d, (5, L, 1): d}
            check(q, attachments, rows, errors, 'unanimous')
            # One tree flag, one wrong clean core gain: tests the cap-13 exit.
            rows = [row.copy() for row in zero]
            rows[0][U], rows[0][P] = d, -d
            errors = {(0, U, i): -d for i in range(3)} | {(5, P, 0): d}
            check(q, attachments, rows, errors, 'tree flag / unique h=1 r=1')
            for count in range(5):
                for _ in range(3):
                    x, y = rng.randrange(q), rng.randrange(q)
                    totals = ((-x-y) % q, x, x, y, y) + (0,) * (m-5)
                    rows = []
                    for target in totals:
                        first = [rng.randrange(q) for _ in range(3)]
                        rows.append(first + [(target-sum(first)) % q])
                    positions = [(e, k, i) for e in range(m) for k, length in enumerate(LENGTHS)
                                 for i in range(length)] + [('v', v) for v in range(4+len(attachments))]
                    errors = {key: rng.randrange(1, q) for key in rng.sample(positions, count)}
                    check(q, attachments, rows, errors)
    # The archived hard core continuations, with genuinely honest tree rows.
    for q, d in ((3, 1), (9, 1), (9, 3), (25, 5), (27, 9)):
        for attachments in (shapes[0], shapes[4]):
            for rows, errors, _ in old.targeted(q, d):
                errors = {('v', key[0]) if len(key) == 1 else key: value
                          for key, value in errors.items()}
                check(q, attachments, rows + [[0]*4 for _ in attachments], errors, 'unanimous')
    print(f'{total} literal static-word cases; maximum {maximum}; no duplicate physical query.')
    print('Maximum by attached-edge count:', dict(sorted(maxima_by_t.items())))
    print(dict(sorted(branches.items())))
    print('All tested screen total sets enumerated over the entire residue ring on tree-flag exits.')


if __name__ == '__main__':
    main()
