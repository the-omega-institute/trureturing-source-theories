"""Exact moment calculation for the confluent ordinary Petz coefficient."""
from fractions import Fraction
from math import comb, factorial


def even_moments(highest):
    series = [Fraction(1)]
    for degree in range(1, highest + 1):
        series.append(-sum(series[degree - j] / factorial(2 * j + 1)
                           for j in range(1, degree + 1)))
    return [(-1)**n * factorial(2 * n) * coefficient
            for n, coefficient in enumerate(series)]


def evaluation_norm(dimension, moments):
    matrix = [[moments[i + j] for j in range(dimension)] + [Fraction(i == 0)]
              for i in range(dimension)]
    for pivot_index, row in enumerate(matrix):
        pivot = row[pivot_index]
        assert pivot > 0
        for next_row in matrix[pivot_index + 1:]:
            scale = next_row[pivot_index] / pivot
            for column in range(pivot_index, dimension + 1):
                next_row[column] -= scale * row[column]
    coordinates = [Fraction(0)] * dimension
    for i in reversed(range(dimension)):
        coordinates[i] = (matrix[i][-1] - sum(
            matrix[i][j] * coordinates[j] for j in range(i + 1, dimension)
        )) / matrix[i][i]
    return coordinates[0]


def main():
    max_dimension = 12
    moments = even_moments(2 * max_dimension)
    for degree_limit in range(1, 2 * max_dimension + 1):
        last_even_index = (degree_limit - 1) // 2
        exact = evaluation_norm(last_even_index + 1, moments)
        closed_form = sum(Fraction((4 * m + 1) * comb(2 * m, m)**4, 256**m)
                          for m in range(last_even_index + 1))
        assert exact == closed_form
        if degree_limit % 2:
            print(f"r={degree_limit}: {exact}")
    print("PASS: 24 exact confluent dimensions from independent characteristic moments")


if __name__ == "__main__":
    main()
