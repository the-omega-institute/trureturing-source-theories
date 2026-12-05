"""Recompute the positive-temperature example from physical CAR matrices."""

from itertools import product

from sympy import Matrix, Rational as Q, Symbol, diag, eye, simplify, sqrt, trace, zeros
from sympy.matrices import kronecker_product


def seed_power(x, y, exponent):
    power = zeros(4)
    high, low = Q(8, 18) ** exponent, Q(1, 18) ** exponent
    for (first, second), coordinate in zip(((0, 3), (1, 2)), (x, y)):
        power[first, first] = (high + low + (high - low) * coordinate) / 2
        power[second, second] = (high + low - (high - low) * coordinate) / 2
        corner = (high - low) * sqrt(1 - coordinate**2) / 2
        power[first, second] = power[second, first] = corner
    return power


warm_jump = zeros(4)
warm_jump[0, 2] = warm_jump[1, 3] = 1
cold_jump = zeros(4)
cold_jump[0, 1], cold_jump[2, 3] = 1, -1
def varying_deficit(x, y, t=Q(3, 2), mixing=Q(1, 2)):
    stay, flip = sqrt(1 - mixing), sqrt(mixing)
    cold_rotation = kronecker_product(eye(2), Matrix([[stay, flip], [flip, -stay]]))
    gamma = Q(9, 4) / (1 + t**3)
    alpha_beta = Q(9, 4) * (t - 1) * (t**2 - 1) / (t**3 - 1)
    density, one_third, two_thirds = [
        cold_rotation * seed_power(x, y, exponent) * cold_rotation.T
        for exponent in (1, Q(1, 3), Q(2, 3))
    ]
    value = 0
    for jump, empty in ((warm_jump, (0, 1)), (cold_jump, (0, 2))):
        occupation = sum(density[i, i] for i in empty)
        forward = trace(two_thirds * jump * one_third * jump.T)
        reverse = trace(one_third * jump * two_thirds * jump.T)
        value += gamma * (1 + (t**3 - 1) * occupation - t**2 * forward - t * reverse)
        value -= alpha_beta * occupation
    return simplify(value)


endpoints = {(x, y): varying_deficit(x, y) for x, y in product((-1, 1), repeat=2)}
constant, a, b, k = [
    sum(value * factor(x, y) for (x, y), value in endpoints.items()) / 4
    for factor in (lambda x, y: 1, lambda x, y: x, lambda x, y: y, lambda x, y: x * y)
]
interference = constant - varying_deficit(0, 0)
assert a == b == Q(537, 5320)
assert k == interference == Q(9, 112)
assert 0 < a < 2 * k and a**2 < 2 * k**2
coordinate = -a / (2 * k)
assert coordinate == Q(-179, 285)
minimum = constant - k - a**2 / (2 * k)
assert varying_deficit(coordinate, coordinate) == minimum

operator = diag(*(endpoints[x, y] for x, y in product((1, -1), repeat=2)))
operator[0, 3] = operator[3, 0] = operator[1, 2] = operator[2, 1] = -k
bell = Matrix([0, 1, 1, 0])
assert operator * bell == (constant - 2 * k) * bell
assert minimum - (constant - 2 * k) == Q(2449, 144400)
g = [value - minimum for value in operator.diagonal()]
s, u = sqrt(g[0] * g[3]), sqrt(g[1] * g[2])
assert min(g) > 0 and s + u == 2 * k
certificate = diag(*g)
certificate[0, 3] = certificate[3, 0] = -s
certificate[1, 2] = certificate[2, 1] = -u
partial_transpose = certificate.copy()
partial_transpose[0, 3] = partial_transpose[3, 0] = -u
partial_transpose[1, 2] = partial_transpose[2, 1] = -s
assert (certificate + partial_transpose) / 2 == operator - minimum * eye(4)
eigenvalue = Symbol("z")
assert simplify(
    operator.charpoly(eigenvalue).as_expr()
    - (eigenvalue - constant) * (eigenvalue - constant + 2 * k)
    * ((eigenvalue - constant - k) ** 2 - 4 * a**2 - k**2)
) == 0

print(f"Rational endpoint table after subtracting the common entropy offset: {endpoints}")
print(f"PASS: A=B={a}, K=L={k}, physical minimizer x=y={coordinate}")
print(f"PASS: exact Bell gap {minimum - (constant - 2 * k)}, PPT certificate saturated")

t = Q(4, 3)
a, k = Q(1059, 13468), Q(9, 104)
constant_at_zero = varying_deficit(0, 0, t, 0)
for mixing, (x, y) in product(
    (0, Q(1, 8), Q(1, 2), Q(2, 3), 1),
    ((-1, -1), (-1, 1), (1, -1), (1, 1), (0, 0), (Q(1, 3), Q(-2, 5))),
):
    w = 1 - 2 * mixing
    coupling = k * (1 - w**2)
    predicted = constant_at_zero + a * ((1 + w) * x + (1 - w) * y)
    predicted += coupling * (x * y - 1 - sqrt(1 - x**2) * sqrt(1 - y**2))
    assert simplify(varying_deficit(x, y, t, mixing) - predicted) == 0
assert 0 < a < k
coordinate = -a / (2 * k)
assert varying_deficit(coordinate, coordinate, t) == constant_at_zero - 2 * k - a**2 / (2 * k)
assert k - a**2 / (2 * k) == Q(354511, 6976424)
print("PASS: all-magnitude coefficient replay and exact global gap 354511/6976424")


def positive_log_bounds(argument):
    ratio = (argument - 1) / (argument + 1)
    assert 0 <= ratio < 1
    terms = 60
    lower = 2 * sum(ratio ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    tail = 2 * ratio ** (2 * terms + 1) / ((2 * terms + 1) * (1 - ratio**2))
    return lower, lower + tail


t = Q(5, 4)
a, k = Q(325, 5124), Q(5, 56)
assert 0 < a < k
offset_free_c = varying_deficit(0, 0, t, 0)
beta_bounds = tuple(3 * value for value in positive_log_bounds(t))
entropy_bounds = [
    2 * (Q(4, 9) * major + Q(1, 18) * minor)
    for major, minor in zip(positive_log_bounds(Q(9, 4)), positive_log_bounds(Q(18)))
]
gibbs_low, gibbs_high = positive_log_bounds(1 + t**3)
numerator_bounds = (entropy_bounds[0] - 2 * gibbs_high, entropy_bounds[1] - 2 * gibbs_low)
alpha_beta = Q(9, 4) * (t - 1) * (t**2 - 1) / (t**3 - 1)
common_offsets = [
    alpha_beta * (2 + numerator / beta)
    for numerator, beta in product(numerator_bounds, beta_bounds)
]
c_low, c_high = offset_free_c + min(common_offsets), offset_free_c + max(common_offsets)
physical_gain = 2 * k + a**2 / (2 * k)
assert Q(37, 1000) < c_low - physical_gain <= c_high - physical_gain < Q(39, 1000)
assert Q(-29, 1000) < c_low - 3 * k <= c_high - 3 * k < Q(-28, 1000)
coordinate = -a / (2 * k)
assert varying_deficit(coordinate, coordinate, t) == offset_free_c - physical_gain
print("PASS: at t=5/4 the actual Wu deficit is positive and the spectral bound is negative")
