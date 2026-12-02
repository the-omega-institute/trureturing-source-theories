#!/usr/bin/env python3
"""Exact polynomial positivity certificate for the sharp universal N=3 cap."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb

import sympy as sp


def weighted_cramer_polynomial():
    """Build the determinant certificate in elementary symmetric coordinates."""
    variable = sp.Symbol('u')
    elementary = sp.symbols('e1:5', real=True)
    e1, e2, e3, e4 = elementary
    modulus = variable**4 - e1*variable**3 + e2*variable**2 - e3*variable + e4
    imag = sp.I * sp.sqrt(3)
    h_minus = 1 + variable**2 - (2 * imag / 3) * variable
    h_plus = 1 + variable**2 + (2 * imag / 3) * variable
    even = (-variable + imag) * (1 + variable)**2
    odd = (1 + imag * variable) * (1 + variable)**2

    def remainder_coefficients(polynomial):
        remainder = sp.Poly(sp.rem(sp.expand(polynomial), modulus, variable), variable)
        return sp.Matrix([remainder.nth(k) for k in range(4)])

    columns = [h_minus, -3*variable*h_plus,
               3*variable**2*h_minus, -variable**3*h_plus]
    matrix = sp.Matrix.hstack(*(remainder_coefficients(term) for term in columns))
    right_hand_side = remainder_coefficients(h_minus*even - h_plus*odd)
    determinant = sp.expand(matrix.det(method='berkowitz'))
    adjusted_numerators = []
    for index, threshold in [(1, sp.Rational(1, 3)), (2, -sp.Rational(1, 3))]:
        replaced = matrix.copy()
        replaced[:, index] = right_hand_side
        numerator = sp.expand(replaced.det(method='berkowitz') - threshold*determinant)
        real_part, _ = sp.expand(numerator * sp.conjugate(determinant)).as_real_imag()
        adjusted_numerators.append(sp.expand(real_part))
    root_variables = sp.symbols('t1:5')
    elementary_to_roots = {
        e: sum(sp.prod(group) for group in combinations(root_variables, degree))
        for degree, e in enumerate(elementary, 1)
    }
    weighted = e1*adjusted_numerators[0] - e3*adjusted_numerators[1]
    expression = sp.Poly(weighted.subs(elementary_to_roots), *root_variables)
    assert all(coefficient.is_Integer for _, coefficient in expression.terms())
    return {exponents: int(coefficient) for exponents, coefficient in expression.terms()}


def positive_chart(terms, below_one):
    """Use t=1+a or t=1/(1+a), clearing the positive reciprocal denominators."""
    for index in range(4):
        degree = max(powers[index] for powers in terms)
        replaced = defaultdict(int)
        for powers, coefficient in terms.items():
            exponent = degree - powers[index] if index < below_one else powers[index]
            for k in range(exponent + 1):
                key = powers[:index] + (k,) + powers[index+1:]
                replaced[key] += comb(exponent, k) * coefficient
        terms = replaced
    return terms


@lru_cache(maxsize=None)
def power_of_prefix_sum(degree, variables):
    if variables == 1:
        return {(degree, 0, 0, 0): 1}
    result = {}
    for last_degree in range(degree + 1):
        for powers, coefficient in power_of_prefix_sum(degree-last_degree, variables-1).items():
            key = powers[:variables-1] + (last_degree,) + powers[variables:]
            result[key] = comb(degree, last_degree) * coefficient
    return result


def multiply(left, right):
    product = defaultdict(int)
    for left_powers, left_coefficient in left.items():
        for right_powers, right_coefficient in right.items():
            key = tuple(a + b for a, b in zip(left_powers, right_powers))
            product[key] += left_coefficient * right_coefficient
    return product


def ordered_chart(terms, order):
    """Replace ordered deviations by successive sums of nonnegative gaps."""
    result = defaultdict(int)
    zero = (0, 0, 0, 0)
    for powers, coefficient in terms.items():
        if not coefficient:
            continue
        expanded = {zero: coefficient}
        for prefix, index in enumerate(order, 1):
            if powers[index]:
                expanded = multiply(expanded, power_of_prefix_sum(powers[index], prefix))
        for key, value in expanded.items():
            result[key] += value
    return result


def require_positive_coefficients(label, terms):
    assert all(coefficient >= 0 for coefficient in terms.values())
    assert terms[(0, 0, 0, 0)] == 458752
    print(f'{label}: {sum(coefficient > 0 for coefficient in terms.values())} positive terms, constant 458752')


def main():
    terms = weighted_cramer_polynomial()
    assert all(all(0 <= k <= 5 for k in powers) for powers in terms)
    assert terms == {tuple(5-k for k in powers): value for powers, value in terms.items()}
    for index in range(3):
        def adjacent_swap(powers):
            return powers[:index] + (powers[index+1], powers[index]) + powers[index+2:]
        assert terms == {adjacent_swap(powers): value for powers, value in terms.items()}
    require_positive_coefficients('All odds at least one', positive_chart(terms, 0))
    require_positive_coefficients('One odds value below one', positive_chart(terms, 1))
    two_below = positive_chart(terms, 2)
    # Sort deviations inside each pair. Interchanging the two pairs is
    # provided by global inversion and permutation symmetry, leaving three orders.
    for order in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 2, 3, 1)]:
        require_positive_coefficients(f'Two below one, deviation order {order}',
                                      ordered_chart(two_below, order))
    print('Strict positivity over the entire positive orthant certified exactly.')


if __name__ == '__main__':
    main()
