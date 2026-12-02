from fractions import Fraction
from itertools import product


count = 0
for depth in range(1, 4):
    paths = list(product((0, 1), repeat=depth))
    prefixes = [prefix for size in range(depth) for prefix in product((0, 1), repeat=size)]
    for answers in product((0, 1), repeat=len(prefixes)):
        truth = dict(zip(prefixes, answers))
        actual = ()
        while len(actual) < depth:
            actual += (truth[actual],)
        possible = [
            path for path in paths
            if all(not bit or truth[path[:i]] for i, bit in enumerate(path))
        ]
        assert max(possible) == actual
        count += 1

k = 4
for left_dimension, right_dimension in product(range(k + 1), repeat=2):
    assert (k + 1) * 3 + left_dimension < (k + 1) * 4 + right_dimension

first = Fraction(1, 4)
second = Fraction(1, 2)
estimator = Fraction(3, 8)
assert max(abs(first - estimator), abs(second - estimator)) == Fraction(1, 8)
print(f"Exact tests passed on {count} oracle trees, dimension padding and minimax midpoint.")
