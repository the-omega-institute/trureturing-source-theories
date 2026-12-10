"""Check exact finite differences and integrated-CDF distances in the capacity slice."""
from fractions import Fraction
from math import comb


def verify(m):
    order = 2 * m - 1
    step = Fraction(1, 10)
    weights = [Fraction((-1)**i * comb(order, i), 2**(order - 1))
               for i in range(order + 1)]
    support = [1 + i * step for i in range(order + 1)]
    assert sum(w for w in weights if w > 0) == 1
    assert -sum(w for w in weights if w < 0) == 1
    for power in range(order):
        assert sum(w * x**power for w, x in zip(weights, support)) == 0
    distance = sum(abs(sum(weights[:i + 1])) * step for i in range(order))
    assert distance == step
    inverse_shift = Fraction(2, 3)
    difference = sum(w / (inverse_shift + x) for w, x in zip(weights, support))
    numerator = Fraction(1)
    for i in range(1, order + 1):
        numerator *= i * step
    denominator = Fraction(2**(order - 1))
    for x in support:
        denominator *= inverse_shift + x
    assert difference == numerator / denominator
    print(f"m={m}: exact moments, W1={distance}, Stieltjes gap={difference}")


if __name__ == "__main__":
    for branch_count in range(1, 6):
        verify(branch_count)
