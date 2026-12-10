"""Exact checks for the passive cable length inverse."""
from math import factorial, prod
import sympy as sp


def check_radau(order, moments):
    if order:
        gram = sp.Matrix(order, order, lambda i, j: moments[i + j + 1])
        rhs = sp.Matrix([-moments[i + order + 1] for i in range(order)])
        coefficients = [*gram.inv().multiply(rhs), 1]
    else:
        coefficients = [1]

    # The Radau moment error at degree 2k+1 is the integral of u P_k(u)^2.
    error = sum(
        left * right * moments[i + j + 1]
        for i, left in enumerate(coefficients)
        for j, right in enumerate(coefficients)
    )
    assert error > 0
    return error


def main():
    z, y, q, s, gamma, x = sp.symbols("z y q s gamma x")
    length = 1 + x
    passive_double = length / 2 + 2 * x / length

    def ratio(load):
        physical = load.subs(x, z**2)
        return (physical + 2 * z) / (physical - 2 * z)

    assert sp.cancel(ratio(passive_double) - ratio(length)**2) == 0
    assert sp.cancel(ratio(sp.Integer(2)) + ratio(2 * x)) == 0
    assert sp.cancel(ratio(length) - ratio(2 * x)**2) == 0
    assert sp.cancel((y + q) / (y - q) + (y - q) / (y + q)
                     - 2 * (y**2 + q**2) / (y**2 - q**2)) == 0
    print("Exact shared divisor and symmetric two-versus-one alias verified")

    tangent = 2 * x - gamma**2 / 2
    robin = gamma + s * tangent - s**2 * gamma * tangent / 2
    robin += s**3 * (gamma**2 * tangent - tangent**2) / 6
    riccati = sp.Poly(sp.expand(sp.diff(robin, s) - (4 * x - robin**2) / 2), s)
    assert all(riccati.nth(i) == 0 for i in range(3))
    assert sp.Poly(robin, s, x).coeff_monomial(s**3 * x**2) == -sp.Rational(2, 3)
    print("Robin transport Taylor expansion and cubic coefficient verified")

    degree = 7
    numerator = sum(x**i / factorial(2 * i + 1) for i in range(degree + 1))
    denominator = sum(x**i / factorial(2 * i) for i in range(degree + 1))
    series = sp.Poly(sp.series(numerator / denominator, x, 0, degree + 1).removeO(), x)
    moments = [(-1)**i * series.nth(i) for i in range(degree + 1)]

    pole_scale = sp.Rational(2, 7)
    for order in range(4):
        assert all(sp.Matrix(n, n, lambda i, j: moments[i + j + 1]).det() > 0
                   for n in range(1, order + 2))
        error = check_radau(order, moments)
        expected_error = sp.Rational(1, (4 * order + 3) * prod(odd**2 for odd in range(3, 4 * order + 3, 2)))
        assert error == expected_error
        n = 2 * order + 2
        shifts = [sp.Rational(i, 3) for i in range(1, n + 2)]
        poles = [sp.Rational(j, 5) for j in range(1, order + 1)]
        Q = sp.sympify(sp.prod((1 + p * x) / (1 + p * shifts[-1]) for p in poles))
        divided_difference = sum(
            shift * Q.subs(x, shift)**2 / (1 + pole_scale * shift)
            / sp.prod(shift - other for other in shifts if other != shift)
            for shift in shifts
        )
        expected = -pole_scale * sp.prod(
            ((pole_scale - p) / (1 + p * shifts[-1]))**2 for p in poles
        ) / sp.prod(1 + pole_scale * shift for shift in shifts)
        assert divided_difference == expected < 0
        print(f"k={order}: positive Radau moment error {error}; divided difference verified")

    for order in range(4):
        reciprocal = sp.Rational(2, 7)
        shifts = [sp.Rational(i, 3) for i in range(1, 2 * order + 3)]
        poles = [sp.Rational(j, 5) for j in range(1, order + 1)]
        q_value = lambda shift: sp.prod((1 + pole * shift) / (1 + pole * shifts[-1])
                                        for pole in poles)
        observed = sum(shift * q_value(shift)**2 / (1 + reciprocal * shift)
                       / sp.prod(shift - other for other in shifts if other != shift)
                       for shift in shifts)
        predicted = sp.prod(((reciprocal - pole) / (1 + pole * shifts[-1]))**2
                            for pole in poles) / sp.prod(1 + reciprocal * shift
                                                         for shift in shifts)
        assert observed == predicted > 0
    print("Fixed zero central mass: odd divided-difference sign and coefficient verified")


if __name__ == "__main__":
    main()
