"""Replay the scalar-chain coefficient and allocation identities over Q."""

from fractions import Fraction
from itertools import combinations
from math import isqrt


def scalar_row(arrow, a, b, size):
    source, target = arrow
    row = [0] * size
    row[source] = a
    row[target] = -b
    return row


def solve_representation(rows, target):
    """Solve sum(v[e] * rows[e]) = target by exact elimination."""
    size = len(target)
    system = [
        [Fraction(row[coordinate]) for row in rows] + [Fraction(target[coordinate])]
        for coordinate in range(size)
    ]
    for column in range(size):
        pivot = next(
            (index for index in range(column, size) if system[index][column]), None
        )
        if pivot is None:
            return None
        system[column], system[pivot] = system[pivot], system[column]
        divisor = system[column][column]
        system[column] = [entry / divisor for entry in system[column]]
        for index, row in enumerate(system):
            if index != column and row[column]:
                factor = row[column]
                system[index] = [
                    entry - factor * basis_entry
                    for entry, basis_entry in zip(row, system[column])
                ]
    return tuple(row[-1] for row in system)


def reading_costs(arrow):
    source, target = arrow
    cost = (1 + (3 * source + target) % 5) ** 2
    sigma = Fraction(2 + (source + 2 * target) % 7, 3)
    return cost, sigma


def weighted_norm(weights, coefficients):
    return sum(weight * abs(value) for weight, value in zip(weights, coefficients))


def replay_chain(n, length):
    a, b = n - 2, n
    r = Fraction(a, b)
    size = length + 1
    target = [1] + [0] * length
    arrows = [(i, j) for i in range(size) for j in range(size) if i != j]
    rows = {arrow: scalar_row(arrow, a, b, size) for arrow in arrows}
    chain = [(t, t + 1) for t in range(length)]
    chain_rows = [rows[arrow] for arrow in chain]
    kernel = [r**t for t in range(size)]
    assert all(sum(row[i] * kernel[i] for i in range(size)) == 0 for row in chain_rows)
    assert sum(target[i] * kernel[i] for i in range(size)) == 1

    # These cost squares and rational noise scales give rational design weights.
    weights = {}
    for arrow in arrows:
        cost, sigma = reading_costs(arrow)
        weights[arrow] = sigma * isqrt(cost)
        assert weights[arrow] ** 2 == cost * sigma**2

    augmentation_cases = 0
    equal_weight_values = {}
    weighted_values = {}
    for arrow in arrows:
        if arrow in chain:
            continue
        i, j = arrow
        s = a * r**i - b * r**j
        assert s
        solved = solve_representation(chain_rows + [rows[arrow]], target)
        expected = [
            (1 - (a * r**i * (i <= t) - b * r**j * (j <= t)) / s) / (a * r**t)
            for t in range(length)
        ] + [1 / s]
        assert solved == tuple(expected), (n, length, arrow)

        menu = chain + [arrow]
        menu_weights = [weights[edge] for edge in menu]
        objective = weighted_norm(menu_weights, solved)
        positive_terms = [
            weight * abs(value) for weight, value in zip(menu_weights, solved) if value
        ]
        fractions = [term / objective for term in positive_terms]
        assert sum(fractions) == 1
        assert sum(term**2 / p for term, p in zip(positive_terms, fractions)) == objective**2
        equal_weight_values[arrow] = sum(map(abs, solved))
        weighted_values[arrow] = objective

        if i == j + 1:
            assert equal_weight_values[arrow] ** 2 == (2 * r**(-j) - 1) ** 2 / 4
            if j == 0:
                assert abs(solved[-1]) / equal_weight_values[arrow] == Fraction(b, a + b)
                assert abs(solved[0]) / equal_weight_values[arrow] == Fraction(a, a + b)
        augmentation_cases += 1

    assert min(equal_weight_values.values()) == equal_weight_values[1, 0] == Fraction(1, 2)
    assert all(abs(sum(row) * Fraction(1, 2)) <= 1 for row in rows.values())
    quotient = (equal_weight_values[length, length - 1] / equal_weight_values[1, 0]) ** 2
    assert quotient == (2 * r ** (-(length - 1)) - 1) ** 2

    basis_cases = 0
    if length <= 3:
        best_unit = None
        best_weighted = None
        # An independent optimal support can be extended to a basis of the full menu.
        for basis in combinations(arrows, size):
            solved = solve_representation([rows[edge] for edge in basis], target)
            basis_cases += 1
            if solved is None:
                continue
            unit = sum(map(abs, solved))
            weighted = weighted_norm([weights[edge] for edge in basis], solved)
            best_unit = unit if best_unit is None else min(best_unit, unit)
            best_weighted = weighted if best_weighted is None else min(best_weighted, weighted)
        assert best_unit == Fraction(1, 2)
        assert best_weighted is not None and best_weighted <= min(weighted_values.values())

    return augmentation_cases, basis_cases


def main():
    augmentation_cases = 0
    basis_cases = 0
    for n in range(3, 13):
        for length in range(1, 9):
            augmentations, bases = replay_chain(n, length)
            augmentation_cases += augmentations
            basis_cases += bases
    print(f"{augmentation_cases} exact augmented-chain cases")
    print(f"{basis_cases} exhaustive candidate bases on full menus")
    print("Dimensions 3–12 and chain lengths 1–8. Full-menu enumeration through length 3.")


if __name__ == "__main__":
    main()
