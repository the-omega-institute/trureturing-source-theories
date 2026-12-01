"""Exact algebra for the critical ordinary Petz witness in proof.txt."""

from sympy import I, Matrix, Rational, diag, expand, eye, kronecker_product
from sympy import simplify, sqrt, symbols, trace


def trace_out(matrix, environment):
    if environment:
        return Matrix(2, 2, lambda i, j: sum(matrix[2*i+k, 2*j+k] for k in range(2)))
    return Matrix(2, 2, lambda i, j: sum(matrix[2*k+i, 2*k+j] for k in range(2)))


def assert_equal(left, right):
    assert (left - right).applyfunc(simplify) == Matrix.zeros(*left.shape)


def verify_family():
    t = symbols("t", positive=True)
    x, y, kappa = Rational(12, 13), Rational(5, 13), Rational(1, 8)
    s0, s1 = Rational(3, 5), Rational(2, 5)
    assert x*x + y*y == 1
    p, q = kappa*t**2, t**8
    retained_high = diag(1, 0)
    identity = eye(2)
    flip = Matrix([[0, 1], [1, 0]])
    phase = Matrix([[0, -I], [I, 0]])
    sign = diag(1, -1)
    tau = diag(s0, s1)
    tau_root = diag(sqrt(s0), sqrt(s1))
    eta = tau - y*t*flip
    rotation = Matrix([[sqrt(1-t*t), -t], [t, sqrt(1-t*t)]])
    assert_equal(rotation.T*rotation, identity)
    retained_source = rotation*diag(1-p, p)*rotation.T
    retained_reference = diag(1-q, q)
    alpha = (1+kappa)*t*t - 2*kappa*t**4
    z = (1-2*p)*t*sqrt(1-t*t)
    assert_equal(retained_source, Matrix([[1-alpha, z], [z, alpha]]))

    source_base = kronecker_product(retained_source, eta)
    source = source_base + t**4*kronecker_product(phase, sign)
    link = sqrt(q*(1-q))*y*tau_root*flip*tau_root
    reference = Matrix.vstack(
        Matrix.hstack((1-q)*tau, link),
        Matrix.hstack(link, q*tau),
    )
    assert_equal(trace_out(source, True), retained_source)
    assert_equal(trace_out(reference, True), retained_reference)
    assert_equal(trace_out(source, False), eta)
    assert_equal(trace_out(reference, False), tau)
    assert_equal(q*tau-link*((1-q)*tau).inv()*link, q*x*x*tau)
    assert_equal(retained_source*retained_reference-retained_reference*retained_source,
                 (2*q-1)*Matrix([[0, z], [-z, 0]]))

    # Verify the normalized positive root on the two invariant pairs.
    # The scalar positive square roots carry their exact algebraic arguments.
    for index, (s, u) in enumerate(((s0, s1), (s1, s0))):
        positions = [index, 3-index]
        block = reference.extract(positions, positions)
        determinant_root = x*sqrt(q*(1-q)*s*u)
        assert simplify(block.det() - determinant_root**2) == 0
        denominator = sqrt(trace(block) + 2*determinant_root)
        numerator = block + determinant_root*identity
        assert_equal(numerator**2, denominator**2 * block)
        diagonal_root = diag(sqrt(1-q), t**4)
        normalized = numerator*diagonal_root.inv()/denominator
        expected = Matrix([
            [(sqrt(1-q)*s+t**4*x*sqrt(s*u))/denominator,
             sqrt(1-q)*y*sqrt(s*u)/denominator],
            [t**4*y*sqrt(s*u)/denominator,
             (t**4*u+sqrt(1-q)*x*sqrt(s*u))/denominator],
        ])
        assert_equal(normalized, expected)
        assert_equal(expected.subs(t, 0), Matrix([[sqrt(s), y*sqrt(u)],
                                                 [0, x*sqrt(u)]]))

    inverse_marginal_root = kronecker_product(diag(1/sqrt(1-q), 1/t**4), identity)
    column_gram = inverse_marginal_root*reference*inverse_marginal_root
    constant_link = y*tau_root*flip*tau_root
    assert_equal(column_gram, Matrix.vstack(
        Matrix.hstack(tau, constant_link),
        Matrix.hstack(constant_link, tau),
    ))
    assert_equal(trace_out(column_gram, True), identity)

    normalized_limit = Matrix.vstack(
        Matrix.hstack(tau_root, y*flip*tau_root),
        Matrix.hstack(Matrix.zeros(2), x*tau_root),
    )
    baseline = kronecker_product(retained_high, tau)
    assert_equal(normalized_limit*kronecker_product(retained_high, identity)
                 *normalized_limit.T, baseline)
    return_slope = normalized_limit*kronecker_product(flip, identity)*normalized_limit.T
    source_slope = kronecker_product(flip, tau) - y*kronecker_product(retained_high, flip)
    zero = Matrix.zeros(2)
    end = (1-x)*tau
    residual_slope = Matrix.vstack(
        Matrix.hstack(-2*y*flip, end), Matrix.hstack(end, zero)
    )
    assert_equal(source_slope-return_slope, residual_slope)
    assert_equal(trace_out(return_slope, False), y*flip)
    plus_projector = (identity + flip)/2
    assert simplify(trace(plus_projector*eta) - (Rational(1, 2)-y*t)) == 0
    path = residual_slope.extract([2, 0, 1, 3], [2, 0, 1, 3])
    odd_even_block = path.extract([0, 2], [1, 3])
    assert path.extract([0, 2], [0, 2]) == zero
    assert path.extract([1, 3], [1, 3]) == zero
    slope_norm_squared = 4*(trace(odd_even_block.T*odd_even_block)
                            + 2*abs(odd_even_block.det()))
    assert slope_norm_squared == Rational(404, 169)

    # Loewner bounds for the source and the two logarithmic expansions.
    assert s1 - y/16 > Rational(9, 25)
    assert kappa*Rational(9, 25)-Rational(1, 256) > Rational(1, 64)
    assert s0 + Rational(5, 4)/256 < Rational(2, 3)
    assert Rational(15, 16)*x*x*s0*s1 > Rational(1, 8)
    assert Rational(2, 5)-Rational(1, 16) > Rational(1, 3)
    assert Rational(28) + Rational(120, 256) < 30


def verify_certificate():
    t = Rational(1, 2**20)
    delta = t**4
    y = Rational(5, 13)
    # The lower and upper log comparisons are u/(1+u) < log(1+u) < u.
    entropy_lower = 5*y*y/3 + Rational(9, 4)/13
    entropy_upper = 5*y*y/2 + Rational(9, 4)/12
    assert entropy_lower == Rational(125, 507) + Rational(9, 52)
    assert entropy_upper == Rational(125, 338) + Rational(3, 16)
    entropy_error = (60*20+70)*t*t

    residual_lower = Rational(77, 50)
    residual_upper = Rational(31, 20)
    residual_sq = Rational(404, 169)
    assert (residual_lower + 30*t)**2 < residual_sq
    assert residual_sq < (residual_upper - 30*t)**2

    c_upper = Rational(5, 6)*Rational(99, 70)*y
    assert Rational(99, 70)**2 > 2
    assert Rational(51, 10)**2 > 26
    logistic_sq_upper = (1+320*delta)*(
        (c_upper+20*t**3)**2
        + Rational(9, 8)*(Rational(51, 130)+c_upper*t+20*delta)**2
    )
    logistic_root_cap = Rational(5, 8) - 8*t*t
    assert logistic_root_cap > 0 and logistic_sq_upper < logistic_root_cap**2

    assert entropy_lower - entropy_error > 0
    assert 4*(entropy_upper + entropy_error) < residual_lower**2
    assert 6*(entropy_lower - entropy_error) > residual_upper**2
    assert 6*Rational(5, 8)**2 < residual_lower**2

    # Exact algebra for the asymptotic population threshold.
    u = (sqrt(6)-sqrt(3))/3
    assert expand(u*u/4 - (3-2*sqrt(2))/12) == 0
    assert u > 0 and u < 2/sqrt(3)
    assert sqrt(Rational(3, 2)) > u
    assert expand((sqrt(Rational(3, 2))-u)**2 - (1-u*u/2)) == 0


if __name__ == "__main__":
    verify_family()
    verify_certificate()
    print("Exact marginals, ordinary Petz roots, residual, and finite score bounds passed.")
