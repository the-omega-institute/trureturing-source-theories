#!/usr/bin/env python3
"""Exact cyclic-coefficient replay using the published theta transfer.

Run: python3 -I -B -u replay.py
"""
from collections import Counter
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from random import Random
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent / "smith-theta-tree-20261203" / "archive"
SOURCES = (
    'next-smith-theta-tree-transfer-audit-20261203/audit_checks.py',
    'next-smith-theta-tree-transfer-20261203/check_transfer.py',
    'smith-bare-theta-four-adaptive-20261201/replay.py',
    'mask-bare-triangle-four-error-exact/decode.py',
    'mask-adaptive-four-errors/symbolic_replay.py',
)
before = {name: sha256((ROOT/name).read_bytes()).hexdigest() for name in SOURCES}
spec = spec_from_file_location('binary_readonly_audit', ROOT/SOURCES[0])
audit = module_from_spec(spec)
spec.loader.exec_module(audit)
transfer = audit.transfer
U, P, L, Q = range(4)
LENGTHS = (4, 5, 4, 5)


class Frozen(transfer.Transfer):
    """Materialize all signed physical replies before the first query."""
    def __init__(self, modulus, attachments, rows, errors, eps, rng):
        super().__init__(modulus, attachments, rows, errors, eps, rng)
        self.honest = {}
        self.word = {}
        self.coordinates = {}
        boundary = Counter()
        next_vertex = 2*self.n
        physical_gain = 0
        for e, (a, b) in enumerate(self.edges):
            for kind, length in enumerate(LENGTHS):
                layer = self.n if kind >= 2 else 0
                walk = [a+layer, *range(next_vertex, next_vertex+length-1), b+layer]
                next_vertex += length-1
                for i, (tail, head) in enumerate(zip(walk, walk[1:])):
                    key = (e, kind, i)
                    sign = self.path_signs[key]
                    if sign == -1:
                        tail, head = head, tail
                    coefficient = sign*self.rows[e][kind]
                    self.coordinates[key] = (tail, head)
                    self.honest[key] = coefficient
                    self.word[key] = (coefficient+sign*self.errors.get(key, 0)) % modulus
                    boundary[head] += coefficient
                    boundary[tail] -= coefficient
                    if i == 0 and kind in (U, Q):
                        physical_gain += eps[e]*sign*coefficient
        for v, coefficient in enumerate(self.verticals):
            key = ('v', v)
            tail, head = self.n+v, v
            self.coordinates[key] = (tail, head)
            self.honest[key] = coefficient
            self.word[key] = (coefficient+self.errors.get(key, 0)) % modulus
            boundary[head] += coefficient
            boundary[tail] -= coefficient
        assert not any(boundary.values()), boundary
        t = len(attachments)
        assert next_vertex == 78+16*t
        assert len(self.word) == 94+19*t
        assert len(set(frozenset(edge) for edge in self.coordinates.values())) == len(self.word)
        assert physical_gain == sum(self.gain(e, row) for e, row in enumerate(self.rows))
        assert sum(self.honest[key] % modulus != self.word[key]
                   for key in self.word) == len(self.errors) <= 4
        # The full dictionary and its digest are fixed before run() is called.
        self.frozen_digest = tuple(sorted((repr(k), v) for k, v in self.word.items()))

    def read(self, e, kind):
        i = sum(k == kind for k, _ in self.prefix[e])
        key = (e, kind, i)
        assert i < LENGTHS[kind] and key not in self.queried
        self.queried.add(key)
        value = self.path_signs[key]*self.word[key] % self.modulus
        self.prefix[e].append((kind, value))
        return value

    def vertical(self, v):
        key = ('v', v)
        assert key not in self.queried
        self.queried.add(key)
        return self.word[key]


def signed_witnesses():
    """Check critical count patterns and supports at binary and mixed moduli."""
    checked = 0
    moduli = (2, 4, 6, 8, 9, 10, 12, 15, 16, 32)
    for q in moduli:
        c = q//2
        for eps in (-1, 1):
            for a in range(1, 5):
                counts = (a, 5-a, 5-a, a)
                for j in range(4):
                    prior = list(counts)
                    prior[j] -= 1

                    def witness(h):
                        row = [0]*4
                        row[j], row[h] = 1, -1
                        s = row[U]+row[P]
                        return [v % q for v in row+[s, -s]]

                    opposite = [h for h in range(4) if (h in (U, Q)) != (j in (U, Q))]
                    w0, w1 = (witness(h) for h in opposite)
                    for w in (w0, w1):
                        gain = eps*(w[U]+w[Q]) % q
                        assert gain in (1, q-1) and c*gain % q in (c, q-c)
                        assert sum(prior[k] for k in range(4) if w[k]) == 4
                    assert all(not (w0[k] and w1[k]) for k in range(6) if k != j)
                    if LENGTHS[j] == 5 and counts[j] == 1:
                        h, = [h for h in range(4) if h != j and
                              (h in (U, Q)) == (j in (U, Q))]
                        zero_gain = witness(h)
                        assert eps*(zero_gain[U]+zero_gain[Q]) % q == 0
                        assert sum(prior[k] for k in range(4) if zero_gain[k]) == 1
                    checked += 1
    print(f'{checked} signed critical witness/count cases at moduli {moduli}.', flush=True)


def main():
    signed_witnesses()
    rng = Random(2026120302)
    branches = Counter()
    maxima = {}
    cases = joins = 0
    shapes = ((), ((0, 4),), ((2, 4), (4, 5)), ((0, 4), (0, 5), (0, 6)))

    def check(q, shape, rows, errors, join=False, wanted=None):
        nonlocal cases, joins
        # Zero residue increments are not substitutions; order-two examples
        # may collapse an old 2d-based test fixture without breaking the policy.
        errors = {key: value for key, value in errors.items() if value % q}
        attachments = tuple(edge[::-1] if rng.randrange(2) else edge for edge in shape)
        eps = tuple(rng.choice((-1, 1)) for _ in rows)
        run = Frozen(q, attachments, rows, errors, eps, rng)
        value, branch = run.run()
        expected = sum(run.gain(e, row) for e, row in enumerate(run.rows)) % q
        assert value % q == expected, (q, shape, errors, branch, value, expected)
        assert len(run.queried) <= 10*len(rows)+5, (q, branch, len(run.queried))
        assert tuple(sorted((repr(k), v) for k, v in run.word.items())) == run.frozen_digest
        if wanted:
            assert branch.startswith(wanted), (q, branch, wanted)
        if join:
            audit.terminal_join(run, value)
            joins += 1
        branches[branch] += 1
        maxima[len(shape)] = max(maxima.get(len(shape), 0), len(run.queried))
        cases += 1

    increments = (
        (2, 1), (4, 1), (4, 2), (8, 1), (8, 2), (8, 4),
        (6, 2), (6, 3), (9, 3), (10, 2), (10, 5), (12, 4), (12, 6), (15, 5),
    )
    for q, d in increments:
        for shape in shapes:
            m = 5+len(shape)
            zero = [[0]*4 for _ in range(m)]
            # Representative bare continuations, including shared verticals,
            # late flags and both exhausted-U alternatives.
            check(q, shape, zero, {}, join=(q == 2))
            core_cases = (
                {(0, U, 0): d, ('v', 0): d},
                {(3, P, 0): d, (3, P, 1): d, (2, L, 2): d},
                {(0, P, 0): d, (0, P, 1): d, (2, U, 2): -d, (2, U, 3): -d},
                {(0, U, 1): d, (0, U, 2): 2*d, (1, P, 1): d, (2, L, 1): d},
            )
            for errors in core_cases:
                check(q, shape, zero, errors, join=(q == 2 and not shape))
            changed = [row.copy() for row in zero]
            changed[0][P], changed[1][P], changed[2][U] = d, -d, -d
            check(q, shape, changed,
                  {(1, P, 0): d, (1, P, 1): d, (2, U, 0): d, (2, U, 1): d},
                  join=(q == 2 and not shape))
            # The B=50 lower construction for this policy: the last third-Q
            # reply is its first nonzero one. One of these two genuine static
            # connector/rectangle inputs forces the sharp cap.
            for opposite in (P, L):
                witness = [row.copy() for row in zero]
                witness[4][Q], witness[4][opposite] = d, -d
                errors = {(4, Q, i): -d for i in range(2)} | {
                    (4, opposite, i): d for i in range(2)}
                check(q, shape, witness, errors, join=(q == 2 and not shape))
            if not shape:
                continue
            # Every possible tree screen flag position. The first four
            # positions become sum flags; all copies are physical and distinct.
            for position, kind in enumerate(transfer.ORDER):
                copy = transfer.ORDER[:position].count(kind)
                check(q, shape, zero, {(5, kind, copy): d},
                      join=(q == 2 and len(shape) == 1))
            # The exact saturation example, including an order-two increment.
            errors = {(0, U, 1): -d, (1, P, 0): d, (1, P, 1): d, (5, P, 0): d}
            check(q, shape, zero, errors, join=(q <= 4 and len(shape) == 1),
                  wanted='tree flag / ambiguous')
            # Three core repeat flags and a tree flag, on each shared triangle.
            for i, j in ((1, 2), (3, 4)):
                errors = {(0, U, 1): -d, (i, P, 0): d, (j, P, 0): d, (5, P, 0): d}
                check(q, shape, zero, errors, wanted='tree flag / ambiguous')
            # Hidden upper offset at a root despite a clean zero-total tree.
            hidden = [row.copy() for row in zero]
            hidden[5][P], hidden[5][L] = d, -d
            errors = {(5, P, 0): -d, (5, P, 1): -d, (5, L, 0): d, (5, L, 1): d}
            check(q, shape, hidden, errors, join=(q <= 4 and len(shape) == 1),
                  wanted='unanimous')
            # The unique-total cap-13 wrong-clean-gain continuation.
            changed = [row.copy() for row in zero]
            changed[0][U], changed[0][P] = d, -d
            errors = {(0, U, i): -d for i in range(3)} | {(5, P, 0): d}
            check(q, shape, changed, errors, join=(q == 2 and len(shape) == 1),
                  wanted='tree flag / unique h=1 r=1')
            # A sum flag with a real endpoint vertical error, plus adjacent
            # flags on chain/star shapes, never duplicating that vertical.
            check(q, shape, zero, {(5, P, 0): d, ('v', shape[0][0]): d})
            if len(shape) >= 2:
                check(q, shape, zero,
                      {(5, P, 0): d, (6, P, 0): d, ('v', shape[0][0]): d})
    assert set(maxima) == {0, 1, 2, 3}
    assert all(maximum == 55+10*t for t, maximum in maxima.items())
    print(f'{cases} frozen signed integer-mask/static-word replays; {joins} independent full-residue terminal joins.', flush=True)
    print('Observed maximum queries by attached-edge count:', dict(sorted(maxima.items())), flush=True)
    print('Branches:', dict(sorted(branches.items())), flush=True)
    assert before == {name: sha256((ROOT/name).read_bytes()).hexdigest() for name in SOURCES}
    print('No repeated physical query; all caps respected; imported helper source hashes unchanged.', flush=True)


if __name__ == '__main__':
    main()
