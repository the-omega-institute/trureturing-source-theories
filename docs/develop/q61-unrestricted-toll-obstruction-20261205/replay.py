#!/usr/bin/env python3
"""Exact corroboration for proof.txt; no imports from research predecessors."""
from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from itertools import product
from pathlib import Path
import hashlib
import json


@total_ordering
@dataclass(frozen=True)
class K:
    a: Fraction = Fraction(0)
    b: Fraction = Fraction(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', Fraction(self.a))
        object.__setattr__(self, 'b', Fraction(self.b))

    def __add__(self, other):
        return K(self.a + other.a, self.b + other.b)

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def sign(self):
        a, b = self.a, self.b
        if not a:
            return (b > 0) - (b < 0)
        if not b or (a > 0) == (b > 0):
            return (a > 0) - (a < 0)
        norm = a*a - 2*b*b
        assert norm != 0
        return ((a > 0) - (a < 0)) * ((norm > 0) - (norm < 0))

    def __lt__(self, other):
        return (self-other).sign() < 0


ZERO, ONE, THETA = K(), K(1), K(-1, 1)
C = ((0, 10, 11), (12, 0, 13), (14, 15, 0))
SHIFTS = {
    'I': (ZERO, ZERO, ZERO),
    'X+': (ZERO, THETA, ZERO),
    'X-': (ZERO, THETA-ONE, ZERO),
    'Y+': (ZERO, ZERO, THETA),
    'Y-': (ZERO, ZERO, THETA-ONE),
}
MATRICES = {label: tuple(tuple(K(C[i][j])+d[j] for j in range(3))
                         for i in range(3)) for label, d in SHIFTS.items()}
for index in range(3):
    MATRICES[f'p{index}'] = tuple(tuple(K(-32 if i == index else 1)
                                      for _ in range(3)) for i in range(3))


def step(row, label):
    matrix = MATRICES[label]
    return tuple(min(row[i]+matrix[i][j] for i in range(3)) for j in range(3))


def propagate(word, row=(ZERO, ZERO, ZERO)):
    for label in word:
        row = step(row, label)
    return row


def brute_bob(word):
    """Separate enumeration of original Bob walks, including both endpoints."""
    best = None
    count = 0
    for path in product(range(3), repeat=len(word)+1):
        cost = ZERO
        for index, label in enumerate(word):
            cost = cost + MATRICES[label][path[index]][path[index+1]]
        if best is None or cost < best:
            best = cost
        count += 1
    return best, count


def rotations(count, coordinate):
    x = ZERO
    labels = []
    for _ in range(count):
        raw = x+THETA
        label = coordinate + ('+' if raw < ONE else '-')
        x = raw if raw < ONE else raw-ONE
        labels.append(label)
    return labels, x


def main():
    counts = dict(alice_words=0, independent_bob_walks=0,
                  same_time_grid_states=0, probe_readouts=0,
                  matrix_rowwise_bounds=0, potential_samples=0,
                  strict_reset_samples=0, nonuniform_fee_variants=0)
    labels = tuple(MATRICES)
    horizon_maxima = []
    for n in range(4):
        best = None
        for word in product(labels, repeat=n):
            row = propagate(word)
            actual, number = brute_bob(word)
            assert min(row) == actual
            assert max(row)-min(row) <= K(17)
            assert actual <= ZERO
            best = actual if best is None else max(best, actual)
            counts['alice_words'] += 1
            counts['independent_bob_walks'] += number
        assert best == ZERO
        horizon_maxima.append(0)

    for matrix in MATRICES.values():
        for row in matrix:
            for j, l in product(range(3), repeat=2):
                assert row[j]-row[l] <= K(17)
                counts['matrix_rowwise_bounds'] += 1

    for k in (0, 1, 2, 4, 8, 16):
        reached = set()
        for a, b in product(range(k+1), repeat=2):
            wx, x = rotations(a, 'X')
            wy, y = rotations(b, 'Y')
            word = wx + ['I']*(k-a) + wy + ['I']*(k-b)
            assert len(word) == 2*k
            row = propagate(word)
            assert row == (ZERO, x, y)
            assert x.b == a and y.b == b
            reached.add(row)
            counts['same_time_grid_states'] += 1
            for index, coordinate in ((1, x), (2, y)):
                result = step(row, f'p{index}')
                assert result == (coordinate-K(32),)*3
                assert min(result)-min(row)+K(32) == coordinate
                counts['probe_readouts'] += 1
        assert len(reached) == (k+1)**2

    # Vertices of the projective span<=17 hexagon, plus interior grid samples.
    samples = [(ZERO, K(x), K(y)) for x, y in
               ((0, 0), (17, 0), (17, 17), (0, 17),
                (-17, 0), (-17, -17), (0, -17))]
    samples += [(ZERO, rotations(a, 'X')[1], rotations(b, 'Y')[1])
                for a, b in product(range(5), repeat=2)]
    for row in samples:
        assert max(row)-min(row) <= K(17)
        for label in labels:
            out = step(row, label)
            h = row[0]-min(row)
            hout = out[0]-min(out)
            gain = min(out)-min(row)
            assert h-hout-gain == row[0]-out[0]
            assert h-hout-gain >= ZERO
            counts['potential_samples'] += 1
        for index in range(3):
            designated = row[index]-K(32)
            for j in range(3):
                if j != index:
                    assert row[j]+ONE-designated >= K(16)
            assert step(row, f'p{index}') == (designated,)*3
            counts['strict_reset_samples'] += 1

    principal = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        for label in SHIFTS:
            matrix = MATRICES[label]
            value = matrix[i][i]+matrix[j][j]-matrix[i][j]-matrix[j][i]
            assert value == K(-C[i][j]-C[j][i])
        principal.append(-C[i][j]-C[j][i])
    assert principal == [-22, -25, -28]

    # Independent extreme choices for all six nonuniform switching fees.
    offdiagonal = [(i, j) for i in range(3) for j in range(3) if i != j]
    for fees in product((10, 15), repeat=6):
        variant = [[ZERO for _ in range(3)] for _ in range(3)]
        for (i, j), fee in zip(offdiagonal, fees):
            variant[i][j] = K(fee)
        for d in SHIFTS.values():
            matrix = [[variant[i][j]+d[j] for j in range(3)] for i in range(3)]
            assert all(max(row)-min(row) <= K(17) for row in matrix)
        counts['nonuniform_fee_variants'] += 1

    # One explicit reset-separated path, with growing original idle blocks.
    row = (ZERO, ZERO, ZERO)
    stage = 0
    for total in range(8):
        for a in range(total+1):
            b = total-a
            stage += 1
            row = step(row, 'p0')
            assert row == (K(-32*stage),)*3
            wx, x = rotations(a, 'X')
            wy, y = rotations(b, 'Y')
            row = propagate(wx+wy+['I']*stage, row)
            assert row == (K(-32*stage), K(-32*stage)+x, K(-32*stage)+y)

    root = Path(__file__).resolve().parent
    result = {
        'status': 'PASS', 'arithmetic': 'exact rational pairs in Q(sqrt(2))',
        'counts': counts, 'exhaustive_horizons': [0, 1, 2, 3],
        'exhaustive_horizon_maxima': horizon_maxima,
        'grid_half_horizons': [0, 1, 2, 4, 8, 16],
        'principal_mixed_differences': principal,
        'reset_separated_stages': stage,
        'proof_sha256': hashlib.sha256((root/'proof.txt').read_bytes()).hexdigest(),
        'replay_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Finite exact corroboration. All-length and dimension claims are proved in proof.txt.',
        'lean_kernel': 'not run; builds forbidden',
        'independent_agent_review': 'not run; further delegation forbidden',
    }
    target = root/'verification.json'
    temporary = root/'verification.json.tmp'
    temporary.write_text(json.dumps(result, indent=2)+'\n')
    temporary.replace(target)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
