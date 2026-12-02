#!/usr/bin/env python3
"""Replay the finite-time coupled calibration certificates on both labels."""
import importlib.util
from pathlib import Path

import mpmath as mp


def load_independent_replay():
    source = Path(__file__).resolve().parent.parent
    source = source / "four-vertex-exact-drift-optimal-design" / "replay.py"
    spec = importlib.util.spec_from_file_location("independent_drift_replay", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


old = load_independent_replay()
TOL = mp.mpf("1e-45")
RHO = mp.mpf(1)


def inverse_jets(graph):
    rows = [
        list(graph.jets[j].T * graph.directions) + [int(j == 2)]
        for j in range(4)
    ]
    return mp.matrix(rows)**-1


def realize_chord(graph, parameters, center, quadratic, offset, slope):
    width, lower_mass = parameters
    chord = graph.directions * center + old.ONES * width / 4
    positive = old.positive_part(chord)
    negative = old.positive_part(-chord)
    reserve = 1 - max(sum(positive), sum(negative))
    assert reserve > 0
    high = positive + reserve * old.ONES / 4
    low = negative + reserve * old.ONES / 4
    assert min(high) > 0 and min(low) > 0
    assert abs(sum(high) - 1) < TOL
    assert abs(sum(low) - lower_mass) < TOL
    high_cal = (offset, slope, quadratic / (1 + lower_mass))
    low_cal = (0, 0, -lower_mass * quadratic / (1 + lower_mass))
    assert abs(high_cal[2]) < RHO
    assert abs(low_cal[2]) < RHO * lower_mass
    return high, low, high_cal, low_cal


def verify(graph, params, noise_scale, comparison_nodes):
    horizon = old.T
    width, lower_mass, eps0, eps1 = params
    delta = noise_scale * horizon**3
    inverse = inverse_jets(graph)
    betas = (old.TARGET.T * graph.directions) * inverse[:3, :]
    assert betas[0] < 0 and betas[1] < 0 and betas[3] > 0
    assert abs(betas[2]) < TOL
    offset = width / 4 + eps0
    gain = mp.matrix([offset, eps1, 0, 0])
    translation = inverse * gain

    def signal_row(s, derivative):
        f = graph.feature(s, derivative)
        t_squared = old.shifted_polynomial([0, 0, horizon**2], s, derivative)
        return mp.matrix([list(f.T * graph.directions) + [t_squared]])

    def residual(coefficients, s, derivative=0):
        row = signal_row(s, derivative)
        correction = old.shifted_polynomial([offset, horizon * eps1], s, derivative)
        translation_residual = (correction - (row * translation)[0]) / (2 * delta)
        scaled = mp.matrix([q / horizon**j for j, q in enumerate(coefficients)])
        return translation_residual + (row * inverse * scaled)[0]

    def chord(coefficients):
        jets = mp.matrix([2 * delta * q / horizon**j for j, q in enumerate(coefficients)])
        coordinates = inverse * (jets - gain)
        return realize_chord(
            graph, (width, lower_mass), coordinates[:3, 0], coordinates[3], eps0, eps1
        )

    def reply_difference(endpoints, s):
        high, low, high_cal, low_cal = endpoints
        raw = graph.feature(s) + old.ONES / 4
        high_reply = old.dot(raw, high) + old.shifted_polynomial(high_cal, horizon * s, 0)
        low_reply = old.dot(raw, low) + old.shifted_polynomial(low_cal, horizon * s, 0)
        return high_reply - low_reply

    coefficients, nodes = old.alternating(
        3, residual, lambda q, s: residual(q, s, 1)
    )
    endpoints = chord(coefficients)
    rows = mp.matrix([list(signal_row(s, 0)) for s in nodes]).T
    weights = mp.lu_solve(rows, mp.matrix(list(old.TARGET.T * graph.directions) + [0]))
    assert all(w * (-1)**(3 - i) > 0 for i, w in enumerate(weights))
    assert old.maximum_abs(
        sum((w * graph.feature(s) for w, s in zip(weights, nodes)), mp.zeros(4, 1))
        - old.TARGET
    ) < TOL
    moments = [sum(w * (horizon * s)**j for w, s in zip(weights, nodes)) for j in range(3)]
    assert moments[0] < 0 and moments[1] < 0 and abs(moments[2]) < TOL
    assert mp.mnorm(rows * weights - mp.matrix(list(old.TARGET.T * graph.directions) + [0])) < TOL

    primal = old.dot(old.TARGET, endpoints[0] - endpoints[1]) / 2
    dual = delta * sum(abs(w) for w in weights) - (offset * moments[0] + eps1 * moments[1]) / 2
    assert abs(primal - dual) < TOL
    for s in [*nodes, *(mp.mpf(i) / 128 for i in range(129))]:
        r = residual(coefficients, s)
        assert abs(r) <= 1 + TOL
        assert abs(reply_difference(endpoints, s) - 2 * delta * r) < TOL

    perturbation = [0, mp.mpf(1) / 2, -mp.mpf(3) / 2, 1]
    wider = [mp.mpf(127) / 128 * (a + b)
             for a, b in zip(old.chebyshev_coefficients(3), perturbation)]
    wider_endpoints = chord(wider)
    for s in comparison_nodes:
        assert abs(reply_difference(wider_endpoints, s)) < 2 * delta
    wider_primal = old.dot(old.TARGET, wider_endpoints[0] - wider_endpoints[1]) / 2
    assert wider_primal > dual

    print("  cubic contact ages/T:", " ".join(mp.nstr(s, 12) for s in nodes))
    print("  risk and six-age lower bound:", mp.nstr(dual, 14), mp.nstr(wider_primal, 14))
    print("  lower moments:", mp.nstr(moments[0], 10), mp.nstr(moments[1], 10))
    return nodes, dual


def main():
    graphs = [old.Port(False), old.Port(True)]
    scale = 1 + max(
        sum(abs(value) for value in graph.directions * inverse[:3, j])
        + abs(inverse[3, j]) / RHO
        for graph in graphs
        for inverse in [inverse_jets(graph)]
        for j in [0, 1, 3]
    )
    margin = 1 / (2048 * scale)
    params = (margin, 1 - margin, margin, margin)
    noise_scale = margin / 2
    for denominator in (32, 256):
        old.T = mp.mpf(1) / denominator
        results = []
        for label, graph in zip(("plus", "minus"), graphs):
            print(f"{label}, T=1/{denominator}")
            _, comparison_nodes, _ = old.refit_unconstrained(graph, 2)
            results.append(verify(graph, params, noise_scale, comparison_nodes))
        assert abs(results[0][1] - results[1][1]) < TOL
        assert old.maximum_abs(mp.matrix(results[0][0]) - mp.matrix(results[1][0])) < TOL
    print("coupled finite-time certificates verified")


if __name__ == "__main__":
    main()
