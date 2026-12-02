from decimal import Decimal, localcontext
from fractions import Fraction
from math import isqrt


def is_high_spectrum(index):
    return (index.bit_length() - 1) % 2 == 0


def number_cells(cutoff, lag):
    tail_mass = Decimal(1) / Decimal(2 * (cutoff + 1))
    rate = Decimal(5) / Decimal(24)
    cells = []
    for offset in range(1, lag + 1):
        index = cutoff + offset
        source = Decimal(cutoff + 1) / Decimal(index * (index + 1))
        recovered = Decimal(2) ** (-offset)
        delta = (-rate * index).exp() / 2
        high_spectrum = is_high_spectrum(index)
        beta = Decimal(3) / 5 if high_spectrum else Decimal(2) ** (-index) / Decimal(2).sqrt()
        cells.append((tail_mass * source * delta, tail_mass * recovered * beta, high_spectrum))
        cells.append((tail_mass * source * (1 - delta), tail_mass * recovered * (1 - beta), False))
    source_merged = Decimal(cutoff + 1) / Decimal(cutoff + lag + 1)
    cells.extend(((tail_mass * source_merged, tail_mass / (Decimal(2) ** lag), False),
                  (1 - tail_mass, 1 - tail_mass, False)))
    return cells


def measure_error(cutoff):
    lag = isqrt(cutoff)
    source_mass = Fraction(lag, cutoff + lag + 1)
    assert sum(Fraction(cutoff + 1, (cutoff + i) * (cutoff + i + 1))
               for i in range(1, lag + 1)) == source_mass
    cells = number_cells(cutoff, lag)
    assert abs(sum(a for a, _, _ in cells) - 1) < Decimal("1e-85")
    assert abs(sum(b for _, b, _ in cells) - 1) < Decimal("1e-85")
    rate = Decimal(5) / Decimal(24)
    rare_probability = sum(b for _, b, mark in cells if mark)
    expected = sum((Fraction(3, 10 * (cutoff + 1) * 2 ** offset)
                    for offset in range(1, lag + 1)
                    if is_high_spectrum(cutoff + offset)), Fraction())
    expected_probability = Decimal(expected.numerator) / Decimal(expected.denominator)
    assert abs(rare_probability - expected_probability) < Decimal("1e-85")
    target = expected_probability * (cutoff + 1)
    reverse = sum(b * (b / a).ln() for a, b, _ in cells)
    forward = sum(a * (a / b).ln() for a, b, _ in cells)
    mismatch = sum(b * abs((b / a).ln() - rate * cutoff * mark)
                   for a, b, mark in cells)
    no_jump = (1 - rare_probability) ** cutoff
    return abs(reverse - rate * target), forward, mismatch, abs(no_jump - (-target).exp())


with localcontext() as context:
    context.prec = 96
    for cutoff in (2**9 - 2, 2**10 - 2):
        lag = isqrt(cutoff)
        assert {is_high_spectrum(cutoff + i) for i in range(1, lag + 1)} == {False, True}
        measure_error(cutoff)
    for high_spectrum in (False, True):
        previous = None
        scale = 1 if high_spectrum else 2
        for cutoff in (256 * scale, 4096 * scale, 65536 * scale):
            errors = measure_error(cutoff)
            if previous is not None:
                assert all(current <= old for current, old in zip(errors, previous))
            previous = errors
        assert max(previous) < Decimal("0.003")
        print(f"high spectrum = {high_spectrum}, errors =",
              ", ".join(f"{value:.3E}" for value in previous))
