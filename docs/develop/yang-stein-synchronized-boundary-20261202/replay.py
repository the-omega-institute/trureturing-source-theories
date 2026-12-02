from decimal import Decimal, localcontext
from fractions import Fraction
from math import isqrt


def as_decimal(rational):
    return Decimal(rational.numerator) / Decimal(rational.denominator)


def poisson_cdf(mean, last):
    point_mass = (-mean).exp()
    total = point_mass
    for index in range(1, last + 1):
        point_mass *= mean / index
        total += point_mass
    return total, point_mass


def binomial_cdf(trials, probability, last):
    point_mass = (1 - probability) ** trials
    total = point_mass
    for index in range(1, last + 1):
        point_mass *= (trials - index + 1) * probability / (index * (1 - probability))
        total += point_mass
    return total


def discrepancy(cutoff, ratio, last, offset=None):
    rare_weight = Fraction(3, 10)
    mean = rare_weight * ratio
    limit, point_mass = poisson_cdf(as_decimal(mean), last)
    population = ratio * cutoff
    if offset is None:
        trials = population.numerator // population.denominator
    else:
        population += offset
        assert population.denominator == 1
        trials = population.numerator
    shift = trials - ratio * cutoff
    lag = isqrt(cutoff)
    probability = as_decimal(rare_weight / (cutoff + 1)) * (1 - Decimal(2) ** (-lag))
    error = binomial_cdf(trials, probability, last) - limit
    critical_shift = (1 - rare_weight / 2) * ratio + Fraction(last, 2)
    first = as_decimal(rare_weight * (critical_shift - shift)) * point_mass
    second = as_decimal(
        rare_weight ** 2 * (last ** 2 + last * mean + 2 * last - 2 * mean ** 2)
        / (24 * mean)
    ) * point_mass
    if first != 0:
        assert abs(cutoff * error / first - 1) < Decimal("0.02")
        return "first-order", int(error > 0)
    assert second != 0
    assert abs(cutoff ** 2 * error / second - 1) < Decimal("0.02")
    return "second-order", int(error > 0)


with localcontext() as context:
    context.prec = 90
    for cutoff in (4**9, 4**10):
        assert discrepancy(cutoff, Fraction(7, 3), 0) == ("first-order", 1)
        assert discrepancy(cutoff, Fraction(1), 4, 0) == ("first-order", 1)
        assert discrepancy(cutoff, Fraction(1), 4, 4) == ("first-order", 0)
        assert discrepancy(cutoff, Fraction(10), 1, 9) == ("second-order", 0)
        assert discrepancy(cutoff, Fraction(20), 10, 22) == ("second-order", 1)
    print("The rounded, shifted, and two exactly aligned binomial comparisons passed.")
