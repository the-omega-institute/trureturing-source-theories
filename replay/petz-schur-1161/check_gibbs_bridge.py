"""Rigorous scalar-block replay of the proposed Gibbs fidelity bound."""

import json

from flint import arb, ctx


def rational(numerator, denominator):
    return arb(numerator) / denominator


def log_symmetric(a, b, d):
    center = (a + d) / 2
    radius = (((a - d) / 2) ** 2 + b**2).sqrt()
    log_plus = (center + radius).log()
    log_minus = (center - radius).log()
    mean = (log_plus + log_minus) / 2
    slope = (log_plus - log_minus) / (2 * radius)
    return mean + slope * (a - center), slope * b, mean + slope * (d - center)


def exp_symmetric(a, b, d):
    center = (a + d) / 2
    radius = (((a - d) / 2) ** 2 + b**2).sqrt()
    common = center.exp()
    mean = common * radius.cosh()
    slope = common * radius.sinh() / radius
    return mean + slope * (a - center), slope * b, mean + slope * (d - center)


def evaluate(bright, schur, bridge, p, z):
    q = 1 - p
    det_p = p * q - z**2
    assert det_p > 0
    assert abs(sum(a.sqrt() * b for a, b in zip(bright, bridge))) < rational(1, 10**45)
    log_p = log_symmetric(p, z, q)
    mass = arb(0)
    fidelity = arb(0)
    return_mass = arb(0)
    for a, s, b in zip(bright, schur, bridge):
        g00, g01, g11 = exp_symmetric(log_p[0] + a.log(), log_p[1], log_p[2] + s.log())
        y00 = a * p + 2 * a.sqrt() * b * z + b**2 * q
        y01 = s.sqrt() * (a.sqrt() * z + b * q)
        y11 = s * q
        det_g = (log_p[0] + log_p[2] + a.log() + s.log()).exp()
        det_y = a * s * det_p
        trace_product = g00 * y00 + 2 * g01 * y01 + g11 * y11
        fidelity += (trace_product + 2 * (det_g * det_y).sqrt()).sqrt()
        mass += g00 + g11
        return_mass += y00 + y11

    assert abs(return_mass - 1) < rational(1, 10**45)
    loss = -sum((p * a.log() + q * s.log()).exp()
                for a, s in zip(bright, schur)).log()
    return mass, fidelity, return_mass, loss


def report(result):
    mass, fidelity, return_mass, loss = result
    return {
        "gibbs_mass": str(mass),
        "unnormalized_root_fidelity": str(fidelity),
        "mass_minus_fidelity": str(mass - fidelity),
        "ordinary_return_mass": str(return_mass),
        "actual_limiting_product_source_loss": str(loss),
    }


def main():
    ctx.prec = 180
    bright = [rational(21, 25), rational(4, 25)]
    schur = [rational(1, 50), rational(12, 25)]
    bridge = [(bright[1] / 2).sqrt(), -(bright[0] / 2).sqrt()]
    first = evaluate(bright, schur, bridge, rational(1, 5), rational(19, 50))
    assert rational(494, 1000) < first[0] < rational(496, 1000)
    assert rational(465, 1000) < first[1] < rational(467, 1000)
    assert first[0] - first[1] > rational(28, 1000)

    second = evaluate(
        [rational(1, 4), rational(3, 4)],
        [rational(84, 125), rational(7, 250)],
        [-rational(9, 40).sqrt(), rational(3, 40).sqrt()],
        rational(1, 10),
        rational(147, 500),
    )
    assert rational(434, 1000) < second[3] < rational(435, 1000)
    assert second[0] - second[1] > rational(43, 1000)
    print(json.dumps({"first": report(first), "low_loss": report(second)}, indent=2))


if __name__ == "__main__":
    main()
