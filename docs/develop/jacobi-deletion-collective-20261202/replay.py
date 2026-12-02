"""Exact algebra checks for the same-cut product/collective separation."""

import sympy as sp


def check_povm_envelope():
    x, y, dx, dy = sp.symbols('x y dx dy', real=True)
    r = sp.symbols('r', real=True)
    f = x * sp.log(x / y)
    gradient = sp.Matrix([sp.diff(f, variable) for variable in (x, y)])
    direction = sp.Matrix([dx, dy])
    curvature = (direction.T * sp.hessian(f, (x, y)) * direction)[0]
    assert sp.factor(curvature - (dx * y - x * dy)**2 / (x * y**2)) == 0

    alpha, beta, alpha_j, beta_j = sp.symbols(
        'alpha beta alpha_j beta_j', positive=True
    )
    high = sp.Matrix([alpha, alpha_j])
    low = sp.Matrix([beta, beta_j])
    high_sub = {x: alpha, y: alpha_j}
    low_sub = {x: beta, y: beta_j}
    mixture = r * high + (1 - r) * low
    jensen = r * f.subs(high_sub) + (1 - r) * f.subs(low_sub)
    jensen -= f.subs({x: mixture[0], y: mixture[1]}, simultaneous=True)
    grad_difference = gradient.subs(high_sub) - gradient.subs(low_sub)
    gap, alt_gap = alpha - beta, alpha_j - beta_j
    g_difference = sp.log(alpha / beta) - sp.log(alpha_j / beta_j)
    e_coefficient = beta / beta_j - alpha / alpha_j
    expected = gap * g_difference + alt_gap * e_coefficient
    sum_slopes = sp.diff(jensen, r).subs(r, 0) - sp.diff(jensen, r).subs(r, 1)
    assert sp.simplify(sp.expand_log(sum_slopes - expected, force=True)) == 0
    assert sp.simplify(grad_difference - sp.Matrix([g_difference, e_coefficient])) == sp.zeros(2, 1)

    h, measurement_angle, null_angle, alt_angle = sp.symbols('h ell A B', real=True)
    rotation = sp.Matrix([sp.cos(h * measurement_angle), sp.sin(h * measurement_angle)])
    for high_mass, low_mass, angle in [(alpha, beta, null_angle), (alpha_j, beta_j, alt_angle)]:
        offdiagonal = h * (high_mass - low_mass) * angle
        matrix = sp.Matrix([[high_mass, offdiagonal], [offdiagonal, low_mass]])
        shifted = (rotation.T * matrix * rotation)[0]
        coefficient = sp.diff(shifted, h, 2).subs(h, 0) / 2
        expected = (high_mass - low_mass) * (2 * angle * measurement_angle - measurement_angle**2)
        assert sp.simplify(coefficient - expected) == 0


def check_coherence_mismatch():
    a, tau, coth_u, gibbs, recovery, a_second, b_second = sp.symbols(
        'a tau coth_u K_G K_R A_2 B_2', real=True
    )
    null = gibbs * a + a_second * a**2
    alt1 = recovery * a + b_second * a**2
    alt2 = alt1 + tau * a**2
    ratio1, ratio2 = 1 - a * coth_u / 2, 1 + a * coth_u / 2
    minus1 = (null + ratio1 * alt1) / (1 + ratio1)
    minus2 = (null + ratio2 * alt2) / (1 + ratio2)
    coefficient = sp.series(minus2 - minus1, a, 0, 3).removeO().coeff(a, 2)
    assert sp.expand(coefficient - (tau / 2 - (gibbs - recovery) * coth_u / 4)) == 0
    for ratio, alt, sign in [(ratio1, alt1, 1), (ratio2, alt2, -1)]:
        plus = (null - ratio * alt) / (1 - ratio)
        assert sp.simplify(sp.limit(plus, a, 0) - sign * 2 * (gibbs - recovery) / coth_u) == 0

    u = sp.symbols('u', positive=True)
    numerator = sp.sinh(u) * sp.cosh(u) + 2 * sp.tanh(u) - 3 * u
    positive_derivative = 2 * (sp.cosh(u) - 1 / sp.cosh(u))**2
    assert sp.trigsimp(sp.diff(numerator, u) - positive_derivative) == 0


def check_binary_switch():
    a, p, delta, k = sp.symbols('a p Delta k', real=True)
    variance = p * (1 - p)
    alpha, beta = (1 - p)**2, p**2
    q_plus1, q_minus1 = p + variance * a, 1 - p
    q_plus2, q_minus2 = p, 1 - p + variance * a
    for q_plus, q_minus, sign in [(q_plus1, q_minus1, -1), (q_plus2, q_minus2, 1)]:
        alpha_j, beta_j = q_minus * (1 - q_plus), q_plus * (1 - q_minus)
        expected = sign * (1 - 2 * p)
        expression = (alpha_j - beta_j) * (beta / beta_j - alpha / alpha_j)
        assert sp.factor(sp.diff(expression, a).subs(a, 0) - expected) == 0

    b = a + delta * a**2 / 3
    variance_difference = variance * (b**2 + k**2 * a**4 - a**2)
    cubic = sp.expand(variance_difference).coeff(a, 3)
    assert sp.factor(cubic - 2 * variance * delta / 3) == 0

    g, tau, gibbs, recovery, a_second, b_second = sp.symbols('g tau K_G K_R A_2 B_2')
    null = gibbs * a + a_second * a**2
    alt1 = recovery * a + b_second * a**2
    alt2 = alt1 + tau * a**2

    def offset(gap, shift, angle):
        return delta * g * null**2 - 2 * delta * gap * null * angle + (delta * gap + shift) * angle**2

    difference = offset(g + a, delta * a, alt2) - offset(g - a, -delta * a, alt1)
    expected = delta * (recovery - gibbs) * (4 * recovery + 2 * g * tau)
    assert sp.factor(sp.expand(difference).coeff(a, 3) - expected) == 0

    u = sp.symbols('u', positive=True)
    # After positive factors are removed, this is the margin in g*tau < 2*K0.
    margin = sp.sinh(u) * sp.cosh(u) - u - u * (u * sp.coth(u) - 1)
    expected_margin = sp.coth(u) * (sp.sinh(u)**2 - u**2)
    assert sp.trigsimp(margin - expected_margin) == 0


def check_tilt_and_null_effect():
    alpha, beta, v = sp.symbols('alpha beta v', positive=True)
    delta = alpha - beta
    psi = sp.exp(v) / (alpha * (alpha - sp.exp(v) * beta)) - 1 / (alpha * delta)
    assert sp.simplify(psi.subs(v, 0)) == 0
    assert sp.simplify(sp.diff(psi, v).subs(v, 0) - 1 / delta**2) == 0

    s = sp.symbols('s', positive=True)
    identity = sp.eye(2)
    a = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 8)],
                   [sp.Rational(1, 8), sp.Rational(3, 4)]])
    projection = sp.diag(1, 0)
    complement = (a.inv() + s * projection).inv()
    increment = s * a * projection * a / (1 + s * a[0, 0])
    assert (a - complement - increment).applyfunc(sp.factor) == sp.zeros(2)
    assert (identity - (identity + s * projection).inv()).applyfunc(sp.factor) == s * projection / (1 + s)
    assert a * projection != projection * a


if __name__ == '__main__':
    check_povm_envelope()
    check_coherence_mismatch()
    check_binary_switch()
    check_tilt_and_null_effect()
    print('Exact checks passed for the POVM envelope, coherence mismatch, binary switch, tilt, and common effect.')
