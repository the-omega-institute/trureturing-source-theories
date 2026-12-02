"""Exact checks for proof.txt. Run with python3 -B replay.py."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
from runpy import run_path

import sympy as sp


PARENT = Path(__file__).resolve().parent.parent / "theory-ppt-rank14-length-20261201"
arith = run_path(str(PARENT / "replay.py"))
I, Z, S = (arith[name] for name in ("I", "Z", "S"))
T = tuple(range(-2, 3))
DELTA = arith["DELTA"]
Z_FULL = arith["Z_FULL"]
H = dict(zip(T, (DELTA[t]*d for t, d in zip(T, (1, -4, 6, -4, 1)))))


def check_maximal_z():
    """Exact supported-product exclusion after maximal subtraction at z."""
    y, v, x = sp.symbols("y v x", real=True)
    imaginary = sp.I
    Q0 = sp.Matrix([[sp.Rational(1, 4), (v-imaginary*y)/100],
                    [(v+imaginary*y)/100, 1]])
    Q1 = sp.Matrix([[y/4, (x-imaginary*v)/100],
                    [(x+imaginary*v)/100, y]])
    minor = sp.expand(Q0[:, 0].row_join(Q1*sp.ones(2, 1)).det())
    equations = [y*y+v*v-2500, sp.re(minor), sp.im(minor)]
    basis = sp.groebner(equations, x, y, v, domain=sp.QQ)
    assert list(basis) == [x-y*v, y*y-v, v*v+v-2500]

    z = sp.Matrix([DELTA[t]*(re+imaginary*im) for t, re, im in
                   zip(T, arith["Z_RE"], arith["Z_IM"])])
    h = sp.Matrix([H[t] for t in T])
    assert sp.expand((z.H*z)[0]) < sp.Rational(5, 2)
    for i, j in combinations(range(5), 2):
        difference = z[i]-z[j]
        assert sp.expand(difference*sp.conjugate(difference)) > sp.Rational(1, 9)
    zbar = z.conjugate()
    Vandermonde = sp.Matrix(4, 5, lambda j, i: T[i]**j/DELTA[T[i]])
    square = sp.ones(5, 1).row_join(sp.Matrix(T))
    square = square.row_join(zbar).row_join(sp.diag(*T)*zbar)
    assert sp.expand(square[:4, :].det()) == (-1165689-4285691*imaginary)/625000
    b = sp.Matrix([h[i]/zbar[i] for i in range(5)]).applyfunc(sp.simplify)
    r = sp.symbols("r", real=True)
    lower = sp.Matrix([[r/4, -imaginary/100, sp.Rational(1, 100), 0],
                       [sp.Rational(1, 2), r*imaginary/200, r/200, 0]])
    contracted = lower*Vandermonde*b.row_join(b.conjugate())
    assert sp.expand(contracted.det()) == (
        -4877283725*r**2/sp.Integer(5996643844)
        -152251250*r/sp.Integer(1499160961)
        -sp.Rational(4877283725, 1499160961))
    print("Maximal z residual: rational elimination and both exclusions pass.")


def dot(left, right):
    return sum(x*y for x, y in zip(left, right))


def exact_inverse(matrix):
    size = len(matrix)
    rows = [list(row) + [F(i == j) for j in range(size)]
            for i, row in enumerate(matrix)]
    for i in range(size):
        pivot = next(j for j in range(i, size) if rows[j][i] != 0)
        rows[i], rows[pivot] = rows[pivot], rows[i]
        scale = rows[i][i]
        rows[i] = [entry/scale for entry in rows[i]]
        for j in range(size):
            if i != j:
                scale = rows[j][i]
                rows[j] = [a-scale*b for a, b in zip(rows[j], rows[i])]
    return [row[size:] for row in rows]


def certify_invertible(matrix):
    """Invert the rational midpoint and bound the remaining operator."""
    size = len(matrix)
    inverse = exact_inverse([[x.mid() for x in row] for row in matrix])
    errors = [[I(i == j) - dot(inverse[i], [row[j] for row in matrix])
               for j in range(size)] for i in range(size)]
    bound = max(sum(x.abs_units() for x in row) for row in errors)
    assert bound < S//100
    return F(bound, S)


def nonzero_complex(x):
    return x.r.l > 0 or x.r.u < 0 or x.i.l > 0 or x.i.u < 0


def gram_blocks():
    return {t: [[Z(F(1, 4))/DELTA[t], Z(F(t*t, 100), F(-t, 100))/DELTA[t]],
                [Z(F(t*t, 100), F(t, 100))/DELTA[t], Z(1)/DELTA[t]]] for t in T}


def inverse_blocks():
    gram = gram_blocks()
    return {t: [[-F(t, 10)*(row[0]+row[1]), row[0], row[1]/2] for row in gram[t]]
            for t in T}


def update_inverse(eps):
    lam00, lam01, lam11 = F(1249, 500), F(349, 5000), F(1249, 125)
    p00, p01, p11 = 1+eps*lam00, eps*lam01, 1+eps*lam11
    determinant = p00*p11-p01*p01
    return [[p11/determinant, -p01/determinant],
            [-p01/determinant, p00/determinant]]


def certify_coordinates():
    q, _, _ = arith["witness_data"]()
    m00, m01, m11 = (F(x, 77438) for x in (388563, 31180, 1554252))
    r = m01/(1/q-m00)
    alpha = 1/(2/q-m00-m11)
    eps = I.box(0, I(F(1, 10**8)).u)
    s, u = (r, 1), (1, -r)

    # The matrices R_t are E* F_full(t)^(-1).
    R = inverse_blocks()
    uU = [dot(u, col) for col in zip(*update_inverse(eps))]

    pairs = list(combinations(range(3), 2))
    monomials = list(combinations_with_replacement(range(4), 2))
    selections = {
        -2: [5, 2, 3, 0, 4, 8, 10, 13, 6, 7],
        -1: [2, 5, 3, 0, 4, 8, 10, 1, 6, 7],
        0: [2, 5, 0, 3, 4, 10, 8, 1, 6, 7],
    }
    bounds = []
    for c in T:
        labels = [t for t in T if t != c]
        scalar = {t: Z_FULL[c]*Z_FULL[t].conj() for t in labels}
        row_s = [[dot(s, col) for col in zip(*R[t])] for t in labels]
        row_u = [[dot(u, col) for col in zip(*R[t])] for t in labels]
        row_U = [[dot(uU, col) for col in zip(*R[t])] for t in labels]
        coeffs = [[row_s[i],
                   [x-(eps/alpha)*scalar[t].r*y for x, y in zip(row_u[i], row_U[i])],
                   [(t-c)*H[t]*x for x in row_U[i]]]
                  for i, t in enumerate(labels)]

        # Coefficients of the nine minors of a 3-by-3 row matrix.
        # These are homogeneous quadratics in the four real b coordinates.
        minor_rows = []
        for a, b in pairs:
            for m, n in pairs:
                terms = []
                for i, j in monomials:
                    value = coeffs[i][a][m]*coeffs[j][b][n] - coeffs[i][a][n]*coeffs[j][b][m]
                    if i != j:
                        value += (coeffs[j][a][m]*coeffs[i][b][n]
                                  - coeffs[j][a][n]*coeffs[i][b][m])
                    terms.append(value)
                minor_rows.append(terms)
        real_rows = [[x.r for x in row] for row in minor_rows]
        imag_rows = [[x.i for x in row] for row in minor_rows]
        rows = real_rows + imag_rows
        bounds.append(certify_invertible([rows[i] for i in selections[-abs(c)]]))

        # Exceptional normal. Work in coordinates p1,p2 with u(v)=ell(v)=0.
        # The two rows use the same real plane vector (0,r/2,1).
        norm = 1+r*r/4
        beta = (1-r*r/4)/(100*norm)
        kappa = (1-r)/(1000*beta)
        p0_coeff = -(r/50)/norm
        p3_coeff = -((1+r/4)/10+kappa/100)*1000/(1+r)
        moment_inverse = exact_inverse([[F(t**j)/DELTA[t] for t in labels]
                                        for j in range(4)])
        b_columns = [[a[1]+a[3]*p3_coeff for a in moment_inverse],
                     [a[0]*p0_coeff+a[2] for a in moment_inverse]]
        plane_vector = (0, r/2, 1)
        first = [dot(row_u[i], plane_vector) - (eps/alpha)*scalar[t]*dot(row_U[i], plane_vector)
                 for i, t in enumerate(labels)]
        second = [(dot(row_u[i], plane_vector) -
                   (eps/alpha)*scalar[t].conj()*dot(row_U[i], plane_vector)).conj()
                  for i, t in enumerate(labels)]
        a, b = [dot(first, column) for column in b_columns]
        d, e = [dot(second, column) for column in b_columns]
        value = a*e-b*d
        assert nonzero_complex(value)

    print("All five coordinate residuals: real quadratic systems invertible over the full interval.")
    assert max(bounds) < F(1, 10000)
    print("All five coordinate residuals: exceptional complex systems invertible over the full interval.")


def determinant3(matrix):
    row0, row1, row2 = matrix
    return sum(row0[i]*(row1[(i+1) % 3]*row2[(i+2) % 3]
                        - row1[(i+2) % 3]*row2[(i+1) % 3]) for i in range(3))


def pencil_determinant(constant, linear, eps):
    coefficients = [I() for _ in range(4)]
    for degree in range(4):
        for rows in combinations(range(3), degree):
            coefficients[degree] += determinant3(
                [linear[i] if i in rows else constant[i] for i in range(3)])
    value = coefficients[3]
    for entry in reversed(coefficients[:3]):
        value = entry+eps*value
    return value


def certify_two_input_rays():
    k_abs = ((I(10001).sqrt()-1)/2).sqrt()
    eps = I.box(0, I(F(1, 10**8)).u)
    R = inverse_blocks()
    G = gram_blocks()
    for k in (k_abs, -k_abs):
        # Columns span the range of I + (k²/100) A + k B.
        plane = [[Z(1), Z(k/10), Z(k/5)], [Z(), Z(1), Z(-k*k/50, -k/50)]]
        projections = {t: [[dot(row, a) for a in plane] for row in R[t]] for t in T}
        x = {t: H[t]/(k-t) for t in T}

        def weighted_matrix(weights, preparation):
            return [[sum(weights[t]*preparation[t]*projections[t][i][j] for t in T)
                     for j in range(2)] for i in range(2)]

        def gram(a, b, metric):
            return [[sum(a[j][i].conj()*metric[j][l]*b[l][m]
                         for j in range(2) for l in range(2))
                     for m in range(2)] for i in range(2)]

        def coefficients(weights, sign, metric):
            h = weighted_matrix(weights, H)
            xmat = weighted_matrix(weights, x)
            hh = gram(h, h, metric)
            hx = gram(h, xmat, metric)
            xx = gram(xmat, xmat, metric)
            xh = [[hx[j][i].conj() for j in range(2)] for i in range(2)]
            rows = []
            for i, j, part in ((0, 0, "r"), (0, 1, "r"), (0, 1, "i")):
                entries = (hh[i][j], hx[i][j]+xh[i][j],
                           Z(0, sign)*(xh[i][j]-hx[i][j]), xx[i][j])
                rows.append([getattr(entry, part) for entry in entries])
            return rows

        def difference(metric):
            plus = coefficients({t: Z_FULL[t].conj() for t in T}, 1, metric)
            minus = coefficients(Z_FULL, -1, metric)
            return [[a-b for a, b in zip(row1, row2)]
                    for row1, row2 in zip(plus, minus)]

        # Multiplication by the positive det(I + eps*Lambda) removes
        # the common denominator. Its adjugate is affine in eps.
        constant = difference([[1, 0], [0, 1]])
        linear = difference([[F(1249, 125), -F(349, 5000)],
                             [-F(349, 5000), F(1249, 500)]])
        def choose(matrix, columns):
            return [[-row[1] if i == 1 else row[i] for i in columns] for row in matrix]

        def minor(columns):
            return pencil_determinant(choose(constant, columns), choose(linear, columns), eps)

        determinant = minor((0, 2, 3))
        assert determinant.l*determinant.u > 0

        # At the only matching phase b=z/(k-t), test proportionality
        # to the identity in the two columns factoring X_k.
        z_square = {t: Z_FULL[t].norm() for t in T}
        lower_a = (Z(1), Z(-k*k/100, -k/100))

        def full_quadratic(t, first, tail):
            return Z(first*first) + sum(tail[i].conj()*G[t][i][j]*tail[j]
                                        for i in range(2) for j in range(2))

        difference_0 = sum(
            z_square[t]/((k-t)*(k-t)) *
            (full_quadratic(t, 1, [Z((k-t)/10)]*2) - full_quadratic(t, 0, lower_a)).r
            for t in T)
        L_b = weighted_matrix({t: Z_FULL[t].conj() for t in T},
                              {t: Z_FULL[t]/(k-t) for t in T})
        correction = gram(L_b, L_b, update_inverse(eps))
        difference_eps = difference_0 - eps*(correction[0][0]-correction[1][1]).r
        assert difference_eps.l > I(F(7, 100)).u
    print("Both input-span rays: the paired phase is unique and the maximal effect lies off the ray.")


def adjoint(matrix):
    return [[entry.conj() for entry in row] for row in zip(*matrix)]


def multiply(left, right):
    return [[dot(row, col) for col in zip(*right)] for row in left]


def subtract(left, right):
    return [[a-b for a, b in zip(row, other)] for row, other in zip(left, right)]


def inverse_hermitian3(matrix):
    determinant = determinant3(matrix).r
    return [[(matrix[(j+1) % 3][(i+1) % 3]*matrix[(j+2) % 3][(i+2) % 3]
              - matrix[(j+1) % 3][(i+2) % 3]*matrix[(j+2) % 3][(i+1) % 3])/determinant
             for j in range(3)] for i in range(3)]


def determinant4(matrix):
    result = I()
    for columns in permutations(range(4)):
        term = I((-1)**sum(i > j for i, j in combinations(columns, 2)))
        for i, j in enumerate(columns):
            term *= matrix[i][j]
        result += term
    return result


def certify_four_dimensional_relation_support():
    G = gram_blocks()
    k_abs = ((I(10001).sqrt()-1)/2).sqrt()
    unit = [[Z(i == j) for j in range(3)] for i in range(3)]
    first = [[Z(i == j == 0) for j in range(3)] for i in range(3)]
    lower = [[Z(), Z()], [Z(1), Z()], [Z(), Z(2)]]
    w = {t: t*H[t]/2 for t in T}
    inverse = {}
    for t in T:
        tail = [[Z(F(-t, 10)), Z(1), Z()], [Z(F(-t, 10)), Z(), Z(F(1, 2))]]
        correction = multiply(adjoint(tail), multiply(G[t], tail))
        inverse[t] = [[a+b for a, b in zip(row, other)]
                      for row, other in zip(first, correction)]

    def pair(left, right):
        a, a_in = left
        b, b_in = right
        weighted = [[sum(a[t]*b[t]*inverse[t][i][j] for t in T)
                     for j in range(3)] for i in range(3)]
        return multiply(adjoint(a_in), multiply(weighted, b_in))

    h_term = (H, unit)
    h_inverse = inverse_hermitian3(pair(h_term, h_term))

    def quotient_pair(left, right):
        correction = multiply(pair(left, h_term), multiply(h_inverse, pair(h_term, right)))
        return subtract(pair(left, right), correction)

    for k in (k_abs, -k_abs):
        plane = [[Z(1), Z()], [Z(k/10), Z(1)], [Z(k/5), Z(-k*k/50, -k/50)]]
        x = {t: H[t]/(k-t) for t in T}
        a_term, x_term = (w, lower), (x, plane)
        F_a = quotient_pair(a_term, a_term)
        F_x = quotient_pair(x_term, x_term)
        Q = quotient_pair(a_term, x_term)
        assert nonzero_complex(Q[0][0]*Q[1][1]-Q[0][1]*Q[1][0])
        Qh = adjoint(Q)
        unit_two = [row[:2] for row in unit[:2]]
        cols = [unit_two, F_a, multiply(Q, Qh), multiply(multiply(Q, F_x), Qh)]
        coords = [(0, 0, "r"), (1, 1, "r"), (0, 1, "r"), (0, 1, "i")]
        determinant = determinant4([[getattr(col[i][j], part) for col in cols]
                                    for i, j, part in coords])
        assert determinant.l*determinant.u > 0
    print("The four-dimensional relation-support branch has residual rank at least ten.")


if __name__ == "__main__":
    check_maximal_z()
    certify_coordinates()
    certify_two_input_rays()
    certify_four_dimensional_relation_support()
