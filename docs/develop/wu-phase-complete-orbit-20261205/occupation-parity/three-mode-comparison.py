"""Rational comparison of a parity-even state to its diagonal orbit."""

from fractions import Fraction as Q
from itertools import combinations


def comparison(t):
    gamma = Q(9, 4) / (1 + t**3)
    entropy_field = Q(9, 4) * (t**2 - 1) / (t**2 + t + 1)

    def cell(target, source):
        return gamma * (t * target - source)**2 * (t * target + source)

    def score(high_high, high_target, high_source):
        return (
            high_high * cell(2, 2)
            + (high_target - high_high) * cell(2, 1)
            + (high_source - high_high) * cell(1, 2)
            + (4 - high_target - high_source + high_high) * cell(1, 1)
            + entropy_field * (4 + 7 * high_source)
        )

    coherent = 3 * score(Q(1, 2), 1, 1)
    diagonal = {}
    for pair in combinations(range(8), 2):
        total = 0
        for mask in (1, 2, 4):
            targets = sum(vertex & mask == 0 for vertex in pair)
            high_high = int(pair[0] ^ pair[1] == mask)
            total += score(high_high, targets, 2 - targets)
        diagonal[pair] = total
    best = min(diagonal.values())
    assert all(coherent < value for value in diagonal.values())
    return (best - coherent) / 22, [pair for pair in diagonal if diagonal[pair] == best]


for odds in (Q(1), Q(101, 100)):
    gap, minimizers = comparison(odds)
    print(f"root odds {odds}: exact normalized gap {gap}; diagonal minimizers {minimizers}")
