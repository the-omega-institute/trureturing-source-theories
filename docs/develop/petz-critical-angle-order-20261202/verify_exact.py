"""Exact rational checks of the limiting witness comparisons in proof.txt."""
from fractions import Fraction as F
from math import isqrt


def log_interval(x, terms=12):
    """Enclose log(x) for x >= 1 using the atanh series."""
    y = (x - 1) / (x + 1)
    lower = 2 * sum(y ** (2 * j + 1) / F(2 * j + 1) for j in range(terms))
    remainder = 2 * y ** (2 * terms + 1) / ((2 * terms + 1) * (1 - y * y))
    return lower, lower + remainder


def sqrt_interval(x):
    """Enclose a nonnegative rational square root with rational endpoints."""
    scale = 10**9
    numerator = isqrt(x.numerator * scale**2 // x.denominator)
    return F(numerator, scale), F(numerator + 1, scale)


log_bright_low, log_bright_high = log_interval(F(3, 2))
log_rare_low, log_rare_high = log_interval(F(13, 12))
loss_low = F(180, 169) * log_bright_low + F(9, 4) * log_rare_low
loss_high = F(180, 169) * log_bright_high + F(9, 4) * log_rare_high
root_six_low, root_six_high = sqrt_interval(F(6))
energy_low = F(72, 169) / (1 + F(2, 5) * root_six_high) + F(9, 52)
energy_high = F(72, 169) / (1 + F(2, 5) * root_six_low) + F(9, 52)

assert F(6119, 10**4) < loss_low <= loss_high < F(6120, 10**4)
assert F(3882, 10**4) < energy_low <= energy_high < F(3883, 10**4)

root_two_low, root_two_high = sqrt_interval(F(2))
_, rare_fit_high = sqrt_interval(F(2, 13) / loss_low)
new_upper = (root_two_high + 2 * rare_fit_high) ** 2
assert new_upper < F(585, 100)

angle_low, _ = sqrt_interval(1 / loss_high)
energy_fraction_low, _ = sqrt_interval(energy_low / loss_high)
assert angle_low > energy_fraction_low
assert (root_two_low + 2 * energy_fraction_low) ** 2 > 6
assert (root_two_low + 4 * angle_low) ** 2 > 6

# The population cap admits the unconstrained optimizer of (94.1).
assert F(9, 2) > 4 * energy_high / 3
population_lower = 12 * energy_low / loss_high
assert population_lower > F(761, 100)

# The centered norm in actual cell data is sqrt(9/52) in t units.
centered_square = F(9, 52)
assert centered_square < 2 * energy_low
root_residual_low, _ = sqrt_interval(energy_low - centered_square / 2)
root_centered_low, _ = sqrt_interval(centered_square)
centered_lower = 4 * (root_residual_low + root_centered_low) ** 2 / loss_high
assert centered_lower > F(609, 100)

print("Exact rational comparisons passed.")
print(f"New criterion upper bound {float(new_upper):.10f}")
print(f"Theory (94.1) lower enclosure {float(population_lower):.10f}")
print(f"Theory (93.4) with actual centered norm lower enclosure {float(centered_lower):.10f}")
