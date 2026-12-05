"""Replay the exact polynomial and rational bounds in hot-sum-proof.txt."""
from fractions import Fraction as Q
from math import comb

coefficients = [Q(0), Q(1, 2), Q(1, 4), -Q(1, 3), -Q(1, 24), Q(2, 15), Q(1, 90)]
center = Q(1, 5)
total_coefficients = [
    sum(c * comb(exponent, degree) * center ** (exponent - degree)
        for exponent, c in enumerate(coefficients) if exponent >= degree)
    * (1 + (-1) ** degree)
    for degree in range(len(coefficients))
]
assert total_coefficients == [
    Q(603619, 2812500), 0, Q(191, 1875), 0, Q(59, 300), 0, Q(1, 45)
]
assert all(coefficient >= 0 for coefficient in total_coefficients)
cap = 2 * center
loss = sum(c * cap ** exponent for exponent, c in enumerate(coefficients))
assert loss == sum(c * center ** exponent for exponent, c in enumerate(total_coefficients))
assert loss == Q(153992, 703125)
occupied_gap = Q(13, 20)
tracial_gap = occupied_gap / 2 - occupied_gap ** 2 / 4
assert tracial_gap == Q(351, 1600)
assert tracial_gap - loss == Q(16387, 45000000) > 0
assert Q(1, 2) - cap**2 - cap**3/6 > 0
print("PASS: cap polynomial, tracial gap, and positive uniform deficit margin")
