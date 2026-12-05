"""Exact arithmetic certificate for the scalar rank-three Wu bound."""
from fractions import Fraction as Q

def log_bracket(x, steps):
    ratio = (x - 1) / (x + 1)
    low = 2 * sum(ratio**(2 * j + 1) / (2 * j + 1) for j in range(steps))
    error = 2 * ratio**(2 * steps + 1) / ((2 * steps + 1) * (1 - ratio**2))
    return low, low + error

log2_low, log2_high = log_bracket(Q(2), 24)
# Round the constants outward to a compact rational grid.
log_grid = 10**16
low_cell = (log2_low * log_grid).__floor__()
upper_cell = (log2_high * log_grid).__ceil__()
log2_low = Q(low_cell, log_grid)
log2_high = Q(upper_cell, log_grid)
log98_high = log_bracket(Q(9, 8), 10)[1]
log_cold_high = log_bracket(Q(4097, 4096), 5)[1]
alpha_low = Q(255, 1456) / log2_high
alpha_high = Q(255, 1456) / log2_low
gamma = Q(9, 16388)
theta = Q(71, 156)
lambda_field = Q(352, 91)
warm_field = Q(765, 364)
cold_constant = gamma - alpha_high * log_cold_high
small_low_mass_coefficient = (3 - warm_field) / 8 - alpha_high * log98_high
large_low_mass_charge = Q(765, 1456) + alpha_high * log98_high
target = Q(1, 100000)
assert small_low_mass_coefficient > 0
assert Q(217, 300)**3 / (1 + Q(7, 4)**3) < Q(1, 10)
assert 256 * Q(217, 300) + 16 * Q(217, 300)**2 < 272

def warm_cell(target, source):
    return (2 * target - source)**2 * (2 * target + source)

low_price = (3 - warm_field) / 2
low_root_cutoff = Q(7, 20)
large_low_root = Q(217, 300)
assert Q(13, 27) - warm_field + Q(12880, 4097) < Q(7, 4)
assert 3 - warm_field > Q(7, 10) and Q(7, 4)**3 > 5
assert 2 * Q(169, 100)**2 * 5 > 5 * warm_field + Q(7, 4) + low_price * low_root_cutoff**3
assert 2 * (2 - large_low_root)**2 > warm_field + low_price * low_root_cutoff**3
assert warm_cell(Q(1, 5), 1) * Q(7, 4)**3 > Q(7, 4) + (warm_field + low_price) * low_root_cutoff**3
assert warm_cell(low_root_cutoff, 1) > (warm_field + low_price) * low_root_cutoff**3
assert 8 - warm_field > low_price and 1 > low_price
kappa = warm_cell(Q(31, 100), 1)
assert Q(13, 27) - warm_field + Q(9504, 4097) < kappa * Q(7, 4)**3
assert Q(7, 4) < 8 * kappa
threshold = Q(9477, 1136000)
for x in (Q(3, 7), Q(4, 7)):
    assert Q(977, 1000) * warm_cell(x, 1) / (4 * (1 + x**3)) > threshold
assert threshold < Q(1, 96) and threshold < Q(121, 1800)
assert (1 + Q(4, 7)**3) / Q(977, 1000) < Q(5, 4)
assert Q(23, 1000) * Q(5, 4) < Q(31, 100)**3
print("PASS exact warm slacks and exhaustive localization constants")


# All operations below are rounded down on an integer dyadic grid.
# Range reduction keeps the series variable in [0,1/3].
dyadic = 2**52
def lower_log(x):
    numerator, denominator = x.numerator, x.denominator
    exponent = numerator.bit_length() - denominator.bit_length()
    if numerator < denominator << exponent:
        exponent -= 1
    reduced_denominator = denominator << exponent
    assert reduced_denominator <= numerator < 2 * reduced_denominator
    ratio = (numerator - reduced_denominator) * dyadic // (numerator + reduced_denominator)
    ratio_squared = ratio * ratio // dyadic
    power = ratio
    series = 0
    for j in range(18):
        series += power // (2 * j + 1)
        power = power * ratio_squared // dyadic
    return exponent * log2_low + Q(2 * series, dyadic)

def box_lower(r_lo, r_hi, c_lo, c_hi, small):
    total_lo = 1 + r_lo**3 + c_lo**3
    total_hi = 1 + r_hi**3 + c_hi**3
    low_mass_lo = c_lo**3 / (1 + r_hi**3 + c_lo**3)
    low_mass_hi = c_hi**3 / (1 + r_lo**3 + c_hi**3)
    if low_mass_lo:
        entropy_lo = low_mass_lo * (1 - low_mass_lo + lower_log(1 / low_mass_lo))
    else:
        entropy_lo = Q(0)
    cold_cross_hi = (256 * c_hi**2 * r_hi + 16 * c_hi * r_hi**2) / total_lo
    diagonal_credit_lo = 272 - 256 * c_hi - 16 * c_hi**2
    distance_to_two = max(0, r_lo - 2, 2 - r_hi)
    warm_margin_lo = theta * distance_to_two**2 * (2 + r_lo) / (4 * total_hi)
    if small:
        low_mass_term = small_low_mass_coefficient * low_mass_lo
    else:
        low_mass_term = -large_low_mass_charge * low_mass_hi
    return (
        cold_constant + warm_margin_lo + alpha_low * entropy_lo + low_mass_term
        - gamma * (cold_cross_hi + lambda_field**2 / (4 * diagonal_credit_lo))
    )

def verify(c_left, c_right, small):
    stack = [(Q(7, 4), Q(7, 3), c_left, c_right, 0)]
    count = 0
    max_depth = 0
    minimum = None
    while stack:
        r_lo, r_hi, c_lo, c_hi, depth = stack.pop()
        bound = box_lower(r_lo, r_hi, c_lo, c_hi, small)
        if bound > target:
            count += 1
            max_depth = max(max_depth, depth)
            minimum = bound if minimum is None else min(minimum, bound)
            continue
        assert depth < 35, (r_lo, r_hi, c_lo, c_hi, bound)
        if r_hi - r_lo >= c_hi - c_lo:
            middle = (r_lo + r_hi) / 2
            stack.append((r_lo, middle, c_lo, c_hi, depth + 1))
            stack.append((middle, r_hi, c_lo, c_hi, depth + 1))
        else:
            middle = (c_lo + c_hi) / 2
            stack.append((r_lo, r_hi, c_lo, middle, depth + 1))
            stack.append((r_lo, r_hi, middle, c_hi, depth + 1))
    assert minimum is not None and minimum > target
    print(f"PASS c in [{c_left},{c_right}] on {count} exact closed boxes, depth {max_depth}")
    print("strict lower bound 1/100000 verified by rational comparison")

verify(Q(0), Q(7, 20), True)
verify(Q(7, 20), Q(217, 300), False)
