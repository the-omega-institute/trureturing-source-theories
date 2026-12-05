from fractions import Fraction as F

cold_odds = 16
gamma = F(9, 4 * (1 + cold_odds**3))
c = gamma * cold_odds * (cold_odds + 1) / 2
e0 = gamma * cold_odds * (cold_odds - 1) / 6
d = 2 * gamma * cold_odds * (cold_odds - 1) * (cold_odds**2 + 4 * cold_odds + 1)
d /= 3 * (cold_odds**2 + cold_odds + 1)
p0 = ((d - 4 * e0)**2 + 4 * (c - 3 * e0) * (c + 3 * e0)) / (8 * c)
q0 = (d**2 + 4 * d * e0 + 2 * c**2 + 22 * e0**2) / (2 * c)
k0 = 3 * (d + 8 * e0)**2 / (8 * c)

# log(2) = 2 atanh(1/3). Bound the tail by a geometric series.
ratio = F(1, 3)
terms = 24
log2_low = 2 * sum(ratio**(2 * j + 1) / (2 * j + 1) for j in range(terms))
log2_high = log2_low + 2 * ratio**(2 * terms + 1) / ((2 * terms + 1) * (1 - ratio**2))
alpha_log2 = F(255, 1456)
alpha_low = alpha_log2 / log2_high
alpha_high = alpha_log2 / log2_low

odds = F(cold_odds)
partition = 1 + odds**3
gap = (odds**3 - 1) / partition
dprime = 2 * p0 * (odds**2 + odds**-2) + q0 * (odds + odds**-1)
dprime -= 2 * k0 * odds / (odds + 1)**2
a_low = odds * (dprime - 9 * alpha_high) / (2 * partition**2)
a_high = odds * (dprime - 9 * alpha_low) / (2 * partition**2)
b_star = c * (odds - 1)**2 * (odds + 1) / (2 * partition)
n_a, n_b = d + 2 * e0, d - 4 * e0
n_value = n_a * (odds**2 + 1) + n_b * odds
assert n_value == 2 * c * (odds**2 - 1)
l_star = -(4 * n_a * odds + n_b * (odds**2 + 1)) / (2 * c * (odds**2 - 1)**2)
assert a_high > a_low > 0 and b_star > 0 and l_star < 0

def coefficient(a):
    return 4 * a * b_star / (gap**4 * (a + b_star * l_star**2))

def optimal_ratio_shift(a):
    return -(2 / gap**2) * b_star * l_star / (a + b_star * l_star**2)

kappa_low, kappa_high = coefficient(a_low), coefficient(a_high)
shift_low, shift_high = optimal_ratio_shift(a_high), optimal_ratio_shift(a_low)
assert kappa_low < kappa_high < 4 * b_star / gap**4
assert kappa_high - kappa_low < F(1, 10**20)
assert shift_high - shift_low < F(1, 10**19)
assert F(1, 2**690) < F(1, 2**280)
assert 54 * F(1, 2**48) < F(1, 2**38)
print(f'PASS optimized quartic coefficient: {float(kappa_low):.12f}')
print(f'PASS optimal root-ratio shift per unit squared distance: {float(shift_low):.12f}')
print(f'PASS unadjusted quartic coefficient: {float(4 * b_star / gap**4):.12f}')

# Evaluate the original physical cells with normalized cube roots independently
# of the completed-square formula. This is a diagnostic for the normalization.
from decimal import Decimal, localcontext

def dec(value):
    return Decimal(value.numerator) / Decimal(value.denominator)

with localcontext() as ctx:
    ctx.prec = 75
    h = Decimal('0.00001')
    y = dec((shift_low + shift_high) / 2)
    x = Decimal(16) + y * h**2
    small_eigenvalue = 1 / (1 + x**3)
    large_eigenvalue = 1 - small_eigenvalue
    small_root = (small_eigenvalue.ln() / 3).exp()
    large_root = x * small_root
    gap_actual = 1 - 2 * small_eigenvalue
    a_gibbs = Decimal(1) / 4097
    b_gibbs = 1 - a_gibbs
    nu = (h**2 - (small_eigenvalue - a_gibbs)**2) / (gap_actual * dec(gap))
    assert 0 < nu < 1

    def warm_order_cold_cell(target, source):
        return (16 * target - source)**2 * (16 * target + source)

    energy = dec(gamma) * (
        (warm_order_cold_cell(small_root, small_root)
         + warm_order_cold_cell(large_root, large_root)) * nu * (1 - nu)
        + warm_order_cold_cell(small_root, large_root) * (1 - nu)**2
        + warm_order_cold_cell(large_root, small_root) * nu**2
    )
    empty_mass = small_eigenvalue + gap_actual * nu
    entropy = (
        small_eigenvalue * small_eigenvalue.ln()
        + large_eigenvalue * large_eigenvalue.ln()
        - empty_mass * a_gibbs.ln()
        - (1 - empty_mass) * b_gibbs.ln()
    )
    physical = (energy - dec(alpha_log2) * entropy / Decimal(2).ln()) / h**4
    assert abs(physical - dec(kappa_low)) < Decimal('0.0000001')
    assert abs(physical - dec(kappa_low) * 4097 / 4913) > Decimal('0.01')
    print(f'PASS physical normalized-cell diagnostic: {physical:.12f}')
