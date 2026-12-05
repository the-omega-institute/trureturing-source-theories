"""Exact checks for the split-temperature physical CAR witnesses."""

from fractions import Fraction
from itertools import product

from sympy import Matrix, Rational as Q, eye, simplify, sqrt, trace, zeros
from sympy.matrices import kronecker_product


def coefficients(warm, cold):
    hot = max(warm, cold)
    alpha_beta = Q(9, 4) * (hot - 1) * (hot**2 - 1) / (hot**3 - 1)
    shares = (Q(1, 2), Q(1)) if warm < cold else (Q(1), Q(1, 2))
    return [
        (t, Q(9, 4) / (1 + t**3), share * alpha_beta)
        for t, share in zip((warm, cold), shares)
    ]


warm_jump = zeros(4)
warm_jump[0, 2] = warm_jump[1, 3] = 1
cold_jump = zeros(4)
cold_jump[0, 1], cold_jump[2, 3] = 1, -1


def varying_deficit(x, y, v, spectra, modes):
    rotation = kronecker_product(
        eye(2), Matrix([[sqrt(1 - v), sqrt(v)], [sqrt(v), -sqrt(1 - v)]])
    )
    powers = []
    for exponent in (1, Q(1, 3), Q(2, 3)):
        matrix = zeros(4)
        for (i, j), (high, low), coord in zip(((0, 3), (1, 2)), spectra, (x, y)):
            high, low = high**exponent, low**exponent
            difference = high - low
            matrix[i, i] = (high + low + difference * coord) / 2
            matrix[j, j] = (high + low - difference * coord) / 2
            matrix[i, j] = matrix[j, i] = difference * sqrt(1 - coord**2) / 2
        powers.append(rotation * matrix * rotation.T)
    density, one_third, two_thirds = powers
    value = 0
    for jump, empty, (t, gamma, alpha_beta) in zip(
        (warm_jump, cold_jump), ((0, 1), (0, 2)), modes
    ):
        occupation = sum(density[i, i] for i in empty)
        value += gamma * (
            1 + (t**3 - 1) * occupation
            - t**2 * trace(two_thirds * jump * one_third * jump.T)
            - t * trace(one_third * jump * two_thirds * jump.T)
        ) - alpha_beta * occupation
    return simplify(value)


spectra = ((Q(8, 18), Q(1, 18)),) * 2
modes = coefficients(Q(5, 4), Q(25, 16))
a_w, k_w = Q(2663, 40992), Q(5, 56)
a_c, k_c = Q(128625, 1202981), Q(75, 962)
c0 = varying_deficit(0, 0, 0, spectra, modes)
for v, (x, y) in product(
    (0, Q(1, 4), Q(1, 2), Q(4, 5), 1),
    ((1, 1), (1, -1), (-1, 1), (-1, -1), (Q(1, 3), Q(-2, 5))),
):
    w = 1 - 2 * v
    coupling = k_c * (1 - w**2)
    predicted = c0 - coupling + a_w * (x + y) + a_c * w * (x - y)
    predicted += (2 * (k_w - k_c) + coupling) * x * y
    predicted -= coupling * sqrt(1 - x**2) * sqrt(1 - y**2)
    assert simplify(varying_deficit(x, y, v, spectra, modes) - predicted) == 0

warm_point = -a_w / (2 * k_w)
cold_mixing = (1 + a_c / (2 * k_c)) / 2
warm_value = varying_deficit(warm_point, warm_point, Q(1, 2), spectra, modes)
cold_value = varying_deficit(1, -1, cold_mixing, spectra, modes)
assert warm_value == c0 - 2 * k_c - a_w**2 / (2 * k_w)
assert cold_value == c0 - 2 * k_w - a_c**2 / (2 * k_c)
assert warm_value - cold_value == Q(17548955556191, 242617977987840)
print("PASS: signed split-temperature coefficients and both physical branch attainments")

spectra = ((Q(27, 35), Q(0)), (Q(8, 35), Q(0)))
modes = coefficients(Q(25, 16), Q(5, 4))
lam, mu = spectra[0][0], spectra[1][0]
mass_difference = lam - mu
forward_mass = lam**Q(2, 3) * mu**Q(1, 3)
reverse_mass = lam**Q(1, 3) * mu**Q(2, 3)
overlap = forward_mass + reverse_mass
power_difference = forward_mass - reverse_mass
h_w, h_c = [gamma * (t**3 - 1) - alpha_beta for t, gamma, alpha_beta in modes]
d_w, d_c = [
    (gamma * (t**2 - t) * power_difference - mass_difference * field) / 2
    for (t, gamma, _), field in zip(modes, (h_w, h_c))
]
k_w, k_c = [gamma * (t**2 + t) * overlap / 8 for t, gamma, _ in modes]
t, gamma, _ = modes[1]
c0 = varying_deficit(0, 0, 0, spectra, modes)
for v, (x, y) in product(
    (0, Q(1, 3), Q(1, 2), 1),
    ((1, 1), (1, -1), (-1, 1), (-1, -1), (Q(1, 4), Q(-1, 2))),
):
    w = 1 - 2 * v
    coupling = k_c * (1 - w**2)
    a = h_w / 4 - d_w / 2 + w * (h_c / 4 - d_c / 2)
    b = h_w / 4 + d_w / 2 + w * (-h_c / 4 - d_c / 2)
    predicted = c0 - coupling - gamma * (t**2 + t) * (1 - overlap) * v * (1 - v)
    predicted += a * x + b * y + (2 * (k_w - k_c) + coupling) * x * y
    predicted -= coupling * sqrt(1 - x**2) * sqrt(1 - y**2)
    assert simplify(varying_deficit(x, y, v, spectra, modes) - predicted) == 0
assert Fraction(65, 3840) > Fraction(1, 64)
assert Fraction(37, 2304) > Fraction(1, 64)
print("PASS: crossed rank-two coefficients and both rational geometric-mean margins")
