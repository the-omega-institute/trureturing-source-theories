#!/usr/bin/env python3
"""Check the kernel and loss coefficient exactly for roots of unity."""
import json

import sympy as sp


def replay():
    k = 3
    n = 8
    probabilities = [sp.Rational(3, 10), sp.Rational(2, 5), sp.Rational(3, 10)]
    sigma_zero = sp.zeros(2 * k)
    expected_kernel = sp.zeros(2 * k)
    source = sp.diag(*(probabilities + probabilities)) / 2

    # Averaging z^r over all n roots of unity retains differences divisible by n.
    for a in range(2):
        for r in range(k):
            for b in range(2):
                for s in range(k):
                    if (a + r - b - s) % n == 0:
                        sigma_zero[a*k + r, b*k + s] = sp.sqrt(
                            probabilities[r] * probabilities[s]
                        ) / 2

    for r in range(1, k):
        vector = sp.zeros(2 * k, 1)
        vector[r] = sp.sqrt(probabilities[r - 1])
        vector[k + r - 1] = -sp.sqrt(probabilities[r])
        expected_kernel += vector * vector.T / (
            probabilities[r] + probabilities[r - 1]
        )

    assert expected_kernel**2 == expected_kernel
    assert sigma_zero * expected_kernel == sp.zeros(2 * k)
    assert sigma_zero.rank() == k + 1
    fraction = 2 * sp.trace(source * expected_kernel)
    assert fraction == sum(
        2 * p * q / (p + q) for p, q in zip(probabilities, probabilities[1:])
    )

    assert fraction == sp.Rational(24, 35) > sp.Rational(2, 3)

    k = 4
    n = 8
    uniform = sp.Rational(k - 1, k)
    classical = sp.Rational(k - 1, n)
    a = sp.symbols(f'a0:{k}')
    p = [x*x for x in a]
    error = (p[0] + p[-1]) / 2 + sum(
        (x - y)**2 / (2 * (x + y)) for x, y in zip(p, p[1:])
    )
    assert sp.cancel(
        sum(p) - error - sum(2*x*y/(x+y) for x, y in zip(p, p[1:]))
    ) == 0
    return {
        "three_program_fraction": str(fraction),
        "uniform_four_program_fraction": str(uniform),
        "optimal_four_classical_records_for_eight_phases": str(classical),
    }


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2))
