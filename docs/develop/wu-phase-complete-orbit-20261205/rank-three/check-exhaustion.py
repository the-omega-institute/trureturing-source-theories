"""Exact supplementary checks for the expanded rank-three exhaustion proof."""
from fractions import Fraction as Q

# Ascending coefficients of (a-b)^4(a^2+4ab+b^2), after b=1.
def mul(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out

left = mul([1, 2, 1], [1, 0, 1])
square = mul([1, 1, 1], [1, 1, 1])
inner = [9*x - 8*y for x, y in zip(left, square)]
assert inner == mul([1, -2, 1], [1, 4, 1])
assert Q(49, 50)**2 < 1 - Q(23, 1000)
assert 8 * Q(23, 1000) < Q(43, 100)**2
assert Q(49, 50) - Q(43, 100) == Q(11, 20)
assert Q(2, 9) * Q(11, 20)**2 == Q(121, 1800)
assert Q(121, 1800) > Q(9477, 1136000)
gamma = Q(9, 16388)
assert 4095 - 272 - Q(765, 364)/gamma == -Q(352, 91)
print('PASS exact square-root coercivity factorization, strict B-pairing exclusion and original Gibbs q coefficient')
