"""Exact rational checks for Theorem 43.1 and the credited antecedent bounds."""

from fractions import Fraction as Q


def gamma(t):
    return Q(9, 4 * (1 + t**3))


def mixed_cost(t):
    return gamma(t) * (t**2 + t)


# Three Taylor terms give exp(3/4) > 2, hence log(4) < 3/2.
# The integral for log(2) strictly exceeds 2/3, hence log(16) > 8/3.
assert 1 + Q(3, 4) + Q(3, 4)**2 / 2 > 2
assert 4 * Q(2, 3) == Q(8, 3)
assert 3 * Q(4**2 - 1, 4**2 + 4 + 1) / (4 * Q(3, 2)) == Q(5, 14)
alpha_cap = Q(3, 4) / Q(8, 3)
assert alpha_cap == Q(9, 32)

warm_constant = 1 - Q(4, 9) * alpha_cap * (1 + Q(1, 2**3))
assert warm_constant == Q(55, 64)
assert Q(24, 7)**2 / (4 * 2 * 3) == Q(24, 49) < Q(1, 2)
assert Q(24, 7)**2 / (4 * 3 * 4) == Q(12, 49) < Q(1, 4)
warm_floors = [
    gamma(3) * (warm_constant - Q(1, 2)),
    gamma(4) * (warm_constant - Q(1, 4)),
]
assert warm_floors == [Q(207, 7168), Q(27, 1280)]
assert min(warm_floors) > Q(1, 50)

assert mixed_cost(2) == Q(3, 2)
assert mixed_cost(16) == Q(36, 241)
assert mixed_cost(2) + mixed_cost(16) < Q(5, 3)
assert Q(9, 2) + Q(3, 2) / 4 == Q(39, 8) < 6

root = Q(1, 100)
tail = root**3
endpoint = (1 - tail) / 50 - 6 * tail - Q(5, 3) * root
assert tail == Q(1, 10**6)
assert endpoint == Q(499097, 150000000) > Q(3, 1000)
print(f"Theorem 43.1 endpoint bound: {endpoint} > 3/1000")

coefficient_gap = Q(5, 14) - alpha_cap
assert coefficient_gap == Q(17, 224)
assert coefficient_gap / 65 == Q(17, 14560) > Q(1, 1000)
old_root = Q(1, 20000)
old_tail = old_root**3
old_endpoint = (1 - old_tail) / 1000 - 6 * old_tail - 9 * old_root
assert old_endpoint == Q(4399999993999, 8000000000000000) > Q(1, 2000)
published_bound = (coefficient_gap * (Q(1, 65) - 19 * tail) - 15 * tail) / (1 + 3 * tail)
assert tail / (1 + tail) == Q(1, 1000001)
assert published_bound == Q(3352121, 2912008736) > Q(1, 1000)
print(f"Theory #180 implied bound: {published_bound} > 1/1000")
