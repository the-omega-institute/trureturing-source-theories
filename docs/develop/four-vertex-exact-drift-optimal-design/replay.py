#!/usr/bin/env python3
"""High-precision replay of the exact contact and chord certificates."""
from itertools import combinations, product
from math import factorial

import mpmath as mp


mp.mp.dps = 80
CHECK = mp.mpf("1e-52")
GAMMA = mp.mpf(1) / 1024
Q = GAMMA**2
T = mp.mpf(1) / 32
H = mp.mpf(1)
ONES = mp.matrix([1, 1, 1, 1])
PORT = mp.matrix([1, 0, 0, 0])
TARGET = mp.matrix([-3, 0, 1, 2]) / mp.sqrt(14)
P = mp.eye(4) - ONES * ONES.T / 4


def dot(a, b):
    return (a.T * b)[0]


def maximum_abs(vector):
    return max(abs(value) for value in vector)


def positive_part(vector):
    return mp.matrix([max(0, value) for value in vector])


def chebyshev_coefficients(degree):
    previous = [mp.mpf(1)]
    current = [mp.mpf(-1), mp.mpf(2)]
    for order in range(2, degree + 1):
        new = [mp.mpf(0)] * (order + 1)
        for i, coefficient in enumerate(current):
            new[i] -= 2 * coefficient
            new[i + 1] += 4 * coefficient
        for i, coefficient in enumerate(previous):
            new[i] -= coefficient
        previous, current = current, new
    return current


class Port:
    def __init__(self, reflected):
        # These are the raw definitions in FourVertexPortPulses.lean.
        star = mp.matrix(
            [[0, -1, 2, -1], [-1, 1, 0, 0], [2, 0, -2, 0], [-1, 0, 0, 1]]
        )
        hidden = mp.matrix([0, 1, -2, 1])
        end = mp.matrix([0, -1, 0, 1])
        reflection = mp.eye(4) - hidden * hidden.T / 3
        raw = P / 8 + GAMMA * star / 2
        raw += Q * (hidden * end.T + end * hidden.T) / (2 * mp.sqrt(3))
        self.matrix = reflection * raw * reflection.T if reflected else raw
        assert maximum_abs(self.matrix * ONES) < CHECK
        assert all(self.matrix[i, j] < 0 for i, j in product(range(4), repeat=2) if i != j)
        assert maximum_abs(reflection * TARGET - TARGET) < CHECK
        assert maximum_abs(reflection * PORT - PORT) < CHECK
        centered_basis = mp.matrix(
            [
                list(mp.matrix([3, -1, -1, -1]) / mp.sqrt(12)),
                list(hidden / mp.sqrt(6)),
                list(end / mp.sqrt(2)),
            ]
        ).T
        if reflected:
            centered_basis = reflection * centered_basis
        centered_matrix = centered_basis.T * self.matrix * centered_basis
        jacobi = mp.matrix(
            [
                [mp.mpf(1) / 8, -mp.sqrt(2) * GAMMA, 0],
                [-mp.sqrt(2) * GAMMA, mp.mpf(1) / 8 - GAMMA / 2, Q],
                [0, Q, mp.mpf(1) / 8 + GAMMA / 2],
            ]
        )
        assert maximum_abs(centered_matrix - jacobi) < CHECK
        # Diagonalize on E, using the physical port projection as the input.
        self.rates, eigenvectors = mp.eigsy(centered_matrix)
        self.directions = centered_basis * eigenvectors
        self.port_coefficients = self.directions.T * PORT
        assert 0 < self.rates[0] < self.rates[1] < self.rates[2]
        assert all(coefficient != 0 for coefficient in self.port_coefficients)
        self.jets = [(-self.matrix)**i * (P * PORT) / factorial(i) for i in range(6)]

    def feature(self, s, order=0):
        coefficients = mp.matrix(
            [
                self.port_coefficients[i] * (-T * rate)**order * mp.exp(-T * rate * s)
                for i, rate in enumerate(self.rates)
            ]
        )
        return self.directions * coefficients

    def heat_basis(self, degree):
        rows = mp.matrix(
            [list(self.jets[j].T * self.directions) for j in range(degree + 1, degree + 4)]
        )
        basis = self.directions * rows**-1
        return [basis[:, i] for i in range(3)]


def shifted_polynomial(coefficients, s, order):
    return sum(
        c * factorial(i) / factorial(i - order) * s**(i - order)
        for i, c in enumerate(coefficients)
        if i >= order
    )


def alternating(degree, values, derivatives):
    starts = chebyshev_coefficients(degree)
    interior = [(1 - mp.cos(mp.pi * i / degree)) / 2 for i in range(1, degree)]

    def equations(*unknowns):
        coefficients = unknowns[: degree + 1]
        nodes = (mp.mpf(0), *unknowns[degree + 1 :], mp.mpf(1))
        return [
            *(values(coefficients, s) - (-1)**(degree - i)
              for i, s in enumerate(nodes)),
            *(derivatives(coefficients, s) for s in nodes[1:-1]),
        ]

    result = mp.findroot(
        equations, [*starts, *interior],
        tol=mp.mpf("1e-72"), maxsteps=40,
    )
    nodes = [mp.mpf(0), *result[degree + 1 :], mp.mpf(1)]
    assert nodes == sorted(nodes)
    assert maximum_abs(equations(*result)) < CHECK
    return list(result[: degree + 1]), nodes


def moment_weights(nodes, polynomial_degree, graph, target):
    polynomial_rows = [[s**j for s in nodes] for j in range(polynomial_degree + 1)]
    centered_features = [graph.directions.T * graph.feature(s) for s in nodes]
    heat_rows = [[feature[i] for feature in centered_features] for i in range(3)]
    rhs = [0] * (polynomial_degree + 1) + list(graph.directions.T * target)
    weights = mp.lu_solve(mp.matrix(polynomial_rows + heat_rows), mp.matrix(rhs))
    assert maximum_abs(
        sum((weight * graph.feature(s) for weight, s in zip(weights, nodes)),
            mp.zeros(4, 1)) - target
    ) < CHECK
    return weights


def minimum_contact_count(nodes, d, graph, chord, positive_only=False):
    """Replay the finite conic test by enumerating independent generators."""
    tolerance = mp.mpf("1e-42")
    dimension = d + 4
    target = mp.matrix([0] * (d + 1) + list(graph.directions.T * TARGET))
    contacts = []
    for i, s in enumerate(nodes):
        if positive_only and s == 0:
            continue
        feature = graph.directions.T * graph.feature(s)
        sign = (-1)**(len(nodes) - 1 - i)
        contacts.append(sign * mp.matrix([s**j for j in range(d + 1)] + list(feature)))
    normals = []
    for size in range(1, 4):
        for vertices in combinations(range(4), size):
            if abs(sum(chord[i] for i in vertices) - H) < CHECK:
                normal = mp.matrix([int(i in vertices) for i in range(4)])
                normals.append(mp.matrix([0] * (d + 1) + list(graph.directions.T * normal)))

    for count in range(d + 2, len(contacts) + 1):
        for sample in combinations(contacts, count):
            for face_count in range(min(len(normals), dimension - count) + 1):
                for constraints in combinations(normals, face_count):
                    matrix = mp.matrix([list(column) for column in (*sample, *constraints)]).T
                    try:
                        coefficients, residual = mp.qr_solve(matrix, target)
                    except (ValueError, ZeroDivisionError):
                        continue
                    if residual < tolerance and min(coefficients) >= -tolerance:
                        return count
    return None


def refit_unconstrained(graph, d):
    m = d + 3
    dual_jets = graph.heat_basis(d)
    low_moments = [[dot(graph.jets[i], v) * T**i for i in range(d + 1)] for v in dual_jets]

    def row(s, order):
        feature = graph.feature(s, order)
        return [
            *(shifted_polynomial([0] * i + [1], s, order) for i in range(d + 1)),
            *((dot(feature, v) - shifted_polynomial(moments, s, order)) / T**j
              for j, v, moments in zip(range(d + 1, m + 1), dual_jets, low_moments)),
        ]

    def evaluate(coefficients, s, order):
        return sum(a * b for a, b in zip(coefficients, row(s, order)))

    coefficients, nodes = alternating(
        m, lambda c, s: evaluate(c, s, 0), lambda c, s: evaluate(c, s, 1)
    )
    heat = sum(
        (coefficients[j] * v / T**j for j, v in zip(range(d + 1, m + 1), dual_jets)),
        mp.zeros(4, 1),
    )
    weights = moment_weights(nodes, d, graph, TARGET)
    absolute_sum = sum(abs(weight) for weight in weights)
    assert all(weight * (-1)**(m - i) > 0 for i, weight in enumerate(weights))
    assert abs(dot(TARGET, heat) / absolute_sum - 1) < CHECK
    for j in range(d + 1):
        assert abs(sum(weight * s**j for weight, s in zip(weights, nodes))) < CHECK

    delta_star = H / (2 * sum(positive_part(heat)))
    delta = delta_star / 2
    chord = 2 * delta * heat
    shared = ONES * (H - sum(positive_part(chord))) / 4
    p_plus = positive_part(chord) + shared
    p_minus = positive_part(-chord) + shared
    assert min(p_plus) > 0 and min(p_minus) > 0
    assert abs(sum(p_plus) - H) < CHECK and abs(sum(p_minus) - H) < CHECK
    assert maximum_abs(p_plus - p_minus - chord) < CHECK
    assert abs(dot(TARGET, chord) / (2 * delta * absolute_sum) - 1) < CHECK
    # Each omitted coefficient is nonzero and the exact matrix is invertible.
    # The physical normal vanishes in the interior, so there is no other certificate.
    assert min(abs(weight) for weight in weights) / absolute_sum > mp.mpf("0.04")
    for i in range(257):
        s = mp.mpf(i) / 256
        residual = evaluate(coefficients, s, 0)
        assert abs(residual) <= 1 + CHECK
        instrument_difference = 2 * delta * sum(
            coefficients[j] * s**j for j in range(d + 1)
        )
        instrument_difference -= 2 * delta * sum(
            coefficients[j] / T**j * shifted_polynomial(low, s, 0)
            for j, low in zip(range(d + 1, m + 1), low_moments)
        )
        raw = graph.feature(s) + ONES / 4
        read_plus = dot(raw, p_plus) + instrument_difference / 2 - delta * residual
        read_minus = dot(raw, p_minus) - instrument_difference / 2 + delta * residual
        assert abs(read_plus - read_minus) < CHECK

    weak = dual_jets[-1] / mp.norm(dual_jets[-1])
    c_d = dot(graph.jets[m], weak)
    a_d = dot(TARGET, weak)
    diameter = H / sum(positive_part(weak))
    predicted_delta = c_d * T**m * diameter / (2 * 2**(2 * m - 1))
    assert abs(delta_star / predicted_delta - 1) < mp.mpf("0.03")
    assert c_d > 0 and a_d > 0

    # At first physical contact the face is a facet for this numerical input.
    assert min(abs(value) for value in heat) / mp.norm(heat) > mp.mpf("1e-8")
    normal = P * mp.matrix([int(value > 0) for value in heat])
    normal_weights = moment_weights(nodes, d, graph, normal)
    candidates = [
        (weight / normal_weight, i)
        for i, (weight, normal_weight) in enumerate(zip(weights, normal_weights))
        if weight * normal_weight > 0
    ]
    alpha, index = min(candidates)
    reduced = weights - alpha * normal_weights
    assert abs(reduced[index]) / absolute_sum < CHECK
    assert all(abs(reduced[i]) / absolute_sum > mp.mpf("1e-12")
               for i in range(m + 1) if i != index)
    assert all(value * (-1)**(m - i) >= -CHECK for i, value in enumerate(reduced))
    assert abs(dot(TARGET, heat) - alpha * dot(normal, heat)
               - sum(abs(weight) for weight in reduced)) / absolute_sum < CHECK
    assert index == m  # The reduced certificate here retains age zero.
    assert minimum_contact_count(nodes, d, graph, chord) == m + 1
    assert minimum_contact_count(nodes, d, graph, chord, positive_only=True) is None
    cap_chord = 2 * delta_star * heat
    assert minimum_contact_count(nodes, d, graph, cap_chord) == m
    assert minimum_contact_count(nodes, d, graph, cap_chord, positive_only=True) is None
    return delta_star, nodes, c_d


def approximation(graph, d, chord):
    m = d + 1
    derivative_at_zero = factorial(m) * dot(graph.jets[m], chord)
    rate_max = graph.rates[2]
    derivative_variation = (
        mp.norm(chord) * mp.norm(P * PORT) * rate_max**m * (-mp.expm1(-T * rate_max))
    )
    assert derivative_at_zero > derivative_variation
    if d == 0:
        return (dot(graph.feature(1) - graph.feature(0), chord) / 2,
                [mp.mpf(0), mp.mpf(1)])

    # Solve four alternating value conditions and two stationary conditions.
    # Subtract the low Taylor terms and normalize by the leading coefficient.
    low = [dot(graph.jets[j], chord) * T**j for j in range(m)]
    scale = dot(graph.jets[m], chord) * T**m
    assert scale > 0

    def high(s, order):
        return (dot(graph.feature(s, order), chord)
                - shifted_polynomial(low, s, order)) / scale

    def equations(*unknowns):
        correction = unknowns[:m]
        amplitude, first, second = unknowns[m:]
        nodes = (0, first, second, 1)
        return [
            *(high(s, 0) + shifted_polynomial(correction, s, 0) - amplitude * (-1)**(m - i)
              for i, s in enumerate(nodes)),
            *(high(s, 1) + shifted_polynomial(correction, s, 1) for s in nodes[1:-1]),
        ]

    result = mp.findroot(
        equations, [mp.mpf(-1) / 32, mp.mpf(9) / 16, mp.mpf(-3) / 2,
                    mp.mpf(1) / 32, mp.mpf(1) / 4, mp.mpf(3) / 4],
        tol=mp.mpf("1e-72"), maxsteps=40,
    )
    assert maximum_abs(equations(*result)) < CHECK
    assert 0 < result[4] < result[5] < 1
    return result[3] * scale, [mp.mpf(0), result[4], result[5], mp.mpf(1)]


def verify_saturation(graph, d, delta_star):
    edge = H * mp.matrix([-mp.mpf(1) / 2, -mp.mpf(1) / 2, 0, 1])
    global_chord = H * mp.matrix([-1, 0, 0, 1])
    edge_norm, nodes = approximation(graph, d, edge)
    global_norm, _ = approximation(graph, d, global_chord)
    edge_delta, global_delta = edge_norm / 2, global_norm / 2
    assert 0 < delta_star < edge_delta < global_delta
    m = d + 1
    divided_weights = mp.matrix(
        [1 / mp.fprod((s - other) * T for j, other in enumerate(nodes) if i != j)
         for i, s in enumerate(nodes)]
    )
    for j in range(m):
        assert abs(sum(weight * (T * s)**j for weight, s in zip(divided_weights, nodes))) < CHECK
    measurement = sum(
        (weight * graph.feature(s) for weight, s in zip(divided_weights, nodes)),
        mp.zeros(4, 1),
    )
    alpha = (TARGET[1] - TARGET[0]) / (measurement[1] - measurement[0])
    normal = TARGET - alpha * measurement
    assert alpha > 0 and abs(normal[0] - normal[1]) < CHECK
    assert normal[3] > normal[2] > normal[1]
    assert abs(dot(TARGET, edge) - 2 * edge_delta * alpha * sum(abs(w) for w in divided_weights)
               - H * (normal[3] - normal[0])) < CHECK
    assert minimum_contact_count(nodes, d, graph, edge) == d + 2
    assert minimum_contact_count(nodes, d, graph, edge, positive_only=True) is None
    return edge_delta, global_delta


def number(value):
    return mp.nstr(value, 12)


def main():
    for reflected, d in product((False, True), (0, 2)):
        graph = Port(reflected)
        delta_star, nodes, c_d = refit_unconstrained(graph, d)
        edge_delta, global_delta = verify_saturation(graph, d, delta_star)
        label = "-" if reflected else "+"
        print(f"graph {label}, drift degree {d}, horizon {number(T)}")
        print("  alternating relative ages", ", ".join(map(number, nodes)))
        print(f"  c_d {number(c_d)}")
        print(f"  first cap {number(delta_star)}, reduced support {d + 3}, retains zero")
        print(f"  edge calibration {number(edge_delta)}, closed support {d + 2}, requires zero")
        print(f"  final saturation {number(global_delta)}, support 0")
    print("All four physical primal-dual replays passed.")


if __name__ == "__main__":
    main()
