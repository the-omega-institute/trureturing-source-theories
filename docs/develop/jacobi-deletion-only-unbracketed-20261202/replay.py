"""Exact checks of the expansions defining the deletion-only tie and converse."""

import sympy as sp


def series(expression, variable, order):
    return sp.series(expression, variable, 0, order).removeO().expand()


def check_physical_slope():
    t, z = sp.symbols("t z", nonzero=True)
    adjacency = sp.zeros(4)
    for site in range(3):
        adjacency[site, site + 1] = adjacency[site + 1, site] = 1
    green = sum(
        (t**degree * adjacency**degree / z**(degree + 1) for degree in range(7)),
        sp.zeros(4),
    )
    endpoint = green[:, 3]
    transfer = sp.zeros(2, 4)
    transfer[0, 2] = -t**2 / 8
    transfer[1, 1] = 1 - t**2 / 8
    transfer[1, 3] = -5 * t**4 / 384
    delta = transfer * green - green[:2, :]

    for site in range(4):
        bracket = endpoint[site] * (
            endpoint[0] * delta[0, site] - endpoint[1] * delta[1, site]
        )
        assert series(bracket, t, 6) == 0
    last_difference = series(
        endpoint[3] * (endpoint[0] * delta[0, 3] - endpoint[1] * delta[1, 3]),
        t,
        7,
    )
    assert sp.expand(
        last_difference - t**6 * (sp.Rational(5, 384) / z**5 - 1 / z**9)
    ) == 0
    last_gibbs = series(
        endpoint[3] * (endpoint[0] * green[0, 3] - endpoint[1] * green[1, 3]),
        t,
        5,
    )
    assert last_gibbs == -t**4 / z**7
    inverse_coefficient = -sp.Rational(9216, 5)
    gibbs_at_pole = (last_gibbs / t**4).subs(z, sp.I * sp.pi)
    difference_at_pole = (last_difference / t**6).subs(z, sp.I * sp.pi)
    gibbs_limit = sp.re(2 * sp.I * inverse_coefficient * gibbs_at_pole)
    difference_limit = sp.re(2 * sp.I * inverse_coefficient * difference_at_pole)
    assert gibbs_limit == -sp.Rational(18432, 5) / sp.pi**7
    expected_ratio = sp.Rational(5, 384) * sp.pi**2 - 1 / sp.pi**2
    assert sp.simplify(difference_limit / gibbs_limit - expected_ratio) == 0
    assert 3**4 > sp.Rational(384, 5)


def check_tie_and_sign():
    a, r, u, b_cubic, displacement = sp.symbols("a r u b_cubic Delta", real=True)
    variance, logit_adjustment = sp.symbols("V k", real=True)
    gibbs, recovery, gibbs_hessian, recovery_hessian = sp.symbols("KG KR TA TB")
    first_entropy = variance * (a**2 / 2 + displacement * a**3 / 6)
    second_radial_shift = r * a + b_cubic * a**2
    second_entropy = variance * (
        (logit_adjustment * a**2)**2 / 2
        + second_radial_shift**2 / 2
        - displacement * second_radial_shift**3 / 6
    )
    entropy_difference = series(second_entropy - first_entropy, a, 4)
    assert sp.factor(entropy_difference.coeff(a, 2)) == variance * (r - 1) * (r + 1) / 2
    tie_cubic = entropy_difference.subs(r, 1).coeff(a, 3)
    assert sp.solve(tie_cubic, b_cubic) == [displacement / 3]

    second_shift = a + displacement * a**2 / 3
    first_log_gap = u - a / 2
    second_log_gap = u + (second_shift - logit_adjustment * a**2) / 2
    mean_log_gap = (first_log_gap + second_log_gap) / 2
    hyperbolic_weight = sp.sinh(second_log_gap) / (
        sp.sinh(first_log_gap) + sp.sinh(second_log_gap)
    )
    linear_weight = second_log_gap / (first_log_gap + second_log_gap)
    linear_cross_term = series(
        4 * mean_log_gap * (hyperbolic_weight - linear_weight), a, 2
    )
    assert sp.simplify(linear_cross_term - (u * sp.coth(u) - 1) * a) == 0
    squared_term = (
        2 * mean_log_gap * (linear_weight - hyperbolic_weight**2)
        - 2 * hyperbolic_weight * (1 - hyperbolic_weight)
        * sp.sinh(mean_log_gap) * sp.cosh(mean_log_gap)
    )
    negative_limit = (u - sp.sinh(u) * sp.cosh(u)) / 2
    assert sp.simplify(squared_term.subs(a, 0) - negative_limit) == 0

    tau, gain, loss = sp.symbols("tau K J_star", positive=True)
    angle_tuning = (tau - recovery_hessian) / recovery - displacement / 3
    recovered_separation = recovery * (logit_adjustment + displacement / 3)
    recovered_separation += recovery_hessian
    assert sp.simplify(recovered_separation.subs(logit_adjustment, angle_tuning)) == tau
    gibbs_separation = gibbs * (angle_tuning + displacement / 3) + gibbs_hessian
    first_choice = gain / (2 * loss)
    second_choice = gain / (3 * loss)
    assert sp.simplify(
        gibbs_separation.subs(tau, first_choice) - gibbs_separation.subs(tau, second_choice)
    ) == gain * gibbs / (6 * loss * recovery)
    sign_coefficient = gain * tau - loss * tau**2
    angular_expression = (
        linear_cross_term * (gibbs - recovery) * a * (tau * a**2)
        + negative_limit * (tau * a**2)**2
    )
    expected_coefficient = sign_coefficient.subs({
        gain: (u * sp.coth(u) - 1) * (gibbs - recovery),
        loss: -negative_limit,
    })
    assert sp.simplify(angular_expression.expand().coeff(a, 4) - expected_coefficient) == 0
    assert sign_coefficient.subs(tau, first_choice).simplify() == gain**2 / (4 * loss)
    assert sign_coefficient.subs(tau, second_choice).simplify() == 2 * gain**2 / (9 * loss)

    b = sp.symbols("b", positive=True)
    shifts = sp.Matrix([[a, 0], [logit_adjustment * a**2, b]])
    assert (-shifts).det() == a * b
    covariance = variance * shifts * shifts.T
    assert sp.factor(covariance.det() - variance**2 * a**2 * b**2) == 0


def check_entropy_expansion():
    high, low, alt_high, alt_low = sp.symbols("alpha beta alpha_j beta_j", positive=True)
    null_angle, alt_angle = sp.symbols("A B", real=True)
    shift = sp.symbols("q", real=True)
    null_gap, alt_gap = high - low, alt_high - alt_low
    pinched_high = high - shift * null_gap * null_angle**2
    pinched_low = low + shift * null_gap * null_angle**2
    pinched_alt_high = alt_high - shift * alt_gap * alt_angle**2
    pinched_alt_low = alt_low + shift * alt_gap * alt_angle**2
    pinched_entropy = (
        pinched_high * sp.log(pinched_high / pinched_alt_high)
        + pinched_low * sp.log(pinched_low / pinched_alt_low)
    )
    aligned_entropy = high * sp.log(high / alt_high) + low * sp.log(low / alt_low)
    relative_angle_coefficient = null_gap * sp.log(alt_high / alt_low) * (null_angle - alt_angle)**2
    true_entropy = aligned_entropy + shift * relative_angle_coefficient
    offset = sp.diff(true_entropy - pinched_entropy, shift).subs(shift, 0)
    expected = (
        relative_angle_coefficient
        + null_gap * (sp.log(high / low) - sp.log(alt_high / alt_low)) * null_angle**2
        - alt_gap * (high / alt_high - low / alt_low) * alt_angle**2
    )
    assert sp.simplify(sp.expand_log(offset - expected, force=True)) == 0


if __name__ == "__main__":
    check_physical_slope()
    check_tie_and_sign()
    check_entropy_expansion()
    print("Exact slope, tie, geometric-mean sign, covariance and Umegaki checks passed.")
