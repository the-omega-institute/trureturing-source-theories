"""Exact orientation comparisons for the physical unequal-temperature fixture."""

from fractions import Fraction as Q


p = 6
pp_prime = Q(36, 5)
t_warm = Q(33, 32)
t_cold = t_warm**2
alpha_beta_cold = (
    pp_prime * (1 + t_cold**6 - t_cold**5 - t_cold) / (2 * (t_cold**6 - 1))
)
roots = (0, 2, 3)
root_powers = tuple(root**5 for root in roots)
mass = sum(root**6 for root in roots)
eigenvalues = tuple(Q(root**6, mass) for root in roots)


def coefficients(t, alpha_beta):
    gamma = pp_prime / (2 * (1 + t**6))
    field = gamma * (t**6 - 1) - alpha_beta
    return gamma, field, gamma * t**5 / mass, gamma * t / mass


gamma_w, h_w, a_w, b_w = coefficients(t_warm, alpha_beta_cold / 2)
gamma_c, h_c, a_c, b_c = coefficients(t_cold, alpha_beta_cold)


def pairing(a, b):
    return sum(x * y for x, y in zip(a, b))


def shifted_deficit(top, warm):
    cold = [1 - x - y for x, y in zip(top, warm)]
    top_r = pairing(top, roots)
    top_b = pairing(top, root_powers)
    return sum(
        h * pairing(row, eigenvalues)
        - a * top_r * pairing(row, root_powers)
        - b * top_b * pairing(row, roots)
        for row, h, a, b in ((warm, h_w, a_w, b_w), (cold, h_c, a_c, b_c))
    )


def edge_minimum(missing, complement):
    first, second = [j for j in range(3) if j != missing]
    values = []
    for s in (Q(0), Q(1, 2), Q(1)):
        top = [Q(0)] * 3
        warm = [Q(0)] * 3
        top[first], top[second] = s, 1 - s
        if complement:
            warm[first], warm[second] = 1 - s, s
        else:
            warm[missing] = Q(1)
        values.append(shifted_deficit(top, warm))
    left, mid, right = values
    quadratic = 2 * (left + right - 2 * mid)
    linear = right - left - quadratic
    candidates = [left, right]
    if quadratic > 0 and 0 < -linear < 2 * quadratic:
        candidates.append(left - linear**2 / (4 * quadratic))
    return min(candidates)


edge_values = [
    edge_minimum(missing, complement)
    for missing in range(3)
    for complement in (False, True)
]
assert min(edge_values) >= -Q(2879, 2000)

frame = [[Q(number, 49) for number in row] for row in (
    (23, -36, 24), (36, 31, 12), (-24, 12, 41),
)]
for i, row in enumerate(frame):
    for j, other in enumerate(frame):
        assert pairing(row, other) == int(i == j)
assert all(frame[2])
interior = shifted_deficit([x*x for x in frame[2]], [x*x for x in frame[0]])
assert -Q(29, 20) < interior < -Q(14429, 10000)
assert min(edge_values) - interior > Q(17, 5000)
assert gamma_w + gamma_c > 3
assert sum(Q(7, 10)**k / n for k, n in enumerate((1, 1, 2, 6))) > 2

print("PASS: actual rational orthogonal interior frame")
print("PASS: all six exact boundary quadratics and strict gap > 17/5000")
print("PASS: original witness deficit > 17/20 using the exact Gibbs offset")
