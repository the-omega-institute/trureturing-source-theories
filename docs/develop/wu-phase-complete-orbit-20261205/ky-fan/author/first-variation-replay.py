"""Exact first variation on a physical faithful cold-marginal fiber."""

import sympy as sp


def verify():
    q = sp.Rational
    roots = (q(3, 40), q(1, 8), q(1), q(2))
    masses = tuple(x**3 for x in roots)
    total = sum(masses)
    low_mass = (masses[0] + masses[1]) / total
    direction = sp.zeros(4)
    for i, weight in enumerate((1, -1)):
        direction[i, i + 2] = direction[i + 2, i] = weight
    lowering = sp.Matrix([[0, 1], [0, 0]])
    parity = sp.diag(1, -1)
    basis = sp.Matrix([[99, 20], [-20, 99]]) / 101
    assert basis.T * basis == sp.eye(2)
    eta = basis.T * lowering * basis
    jump = sp.kronecker_product(eta, parity)

    def derivative_of_power(k):
        result = sp.zeros(4)
        for i in range(4):
            for j in range(4):
                if direction[i, j]:
                    assert masses[i] != masses[j]
                    result[i, j] = direction[i, j] * (
                        (roots[i]**k - roots[j]**k) / (masses[i] - masses[j])
                    )
        return result

    def derivative_of_mixed(k):
        a = sp.diag(*(x**k for x in roots))
        b = sp.diag(*(x**(3-k) for x in roots))
        da = derivative_of_power(k)
        db = derivative_of_power(3-k)
        return sp.trace(da * jump * b * jump.T + a * jump * db * jump.T) / total

    coefficient = q(9, 4 * (1 + 16**3))
    derivative = -coefficient * (256 * derivative_of_mixed(2) + 16 * derivative_of_mixed(1))
    assert derivative != 0
    assert q(49, 25) < roots[3] < q(51, 25)
    assert q(7, 100) < roots[1] < q(1, 5)
    assert q(4, 25) < roots[0] / roots[1] < q(41, 50)
    empty_occupation = low_mass * basis[0, 0]**2 + (1-low_mass) * basis[0, 1]**2
    assert q(1, 10240) < empty_occupation < q(2724999, 50000000)

    # Since the perturbation splits by warm label, its four eigenvalues
    # are the two pairs of roots from actual two-by-two Hermitian matrices.
    z_squared_coefficient = (
        1 / (masses[2]-masses[0]) + 1 / (masses[3]-masses[1])
    ) / total
    assert z_squared_coefficient > 0
    print(f"cold occupation {empty_occupation}; low marginal mass {low_mass}")
    print(f"exact Delta'(0) {derivative}")
    print(f"exact s-L coefficient at u^2 {z_squared_coefficient}")
    print("PASS physical signed first variation and faithful root box")


if __name__ == "__main__":
    verify()
