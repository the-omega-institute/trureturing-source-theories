"""Exact interval replay of the eleven-outcome construction in proof.txt."""

from itertools import combinations, combinations_with_replacement

from replay import (
    DELTA, F, H, I, S, T, Z, Z_FULL, arith, certify_invertible, determinant3,
    dot, exact_inverse, multiply,
)


# Rational center and coordinate selections for the eleven-outcome certificate.
# The decimal strings in this file are read as exact rationals.
INPUT_DIRECTION = tuple(map(F, "-0.09065457345638045 0.12087276460850721 -0.030218191152126955 0.022895094705873822 0.030628411860990579 -0.011377436584023404 -0.0032971655354170903 -0.028110161191636673 -0.00070110768913476604".split()))
CENTER = tuple(map(F, """
-0.40807380693041262 -0.96812415514161354 0.47054084424810938 0.21900706228015496 -0.047258553007607396 -0.25342213550721515 0.3921200752986792
-0.38981661570099863 -0.68922879106282153 0.040588606926682723 0.12289256708334031 0.13381365430313358 -0.075801179344805153 1.2870575591396274
-0.38153365560765123 0.3923068441117758 -0.15556484164888221 0.30062079989396939 -0.069160469569392896 -0.74572391002361083 -0.90552747532110311
0.48640941171727448 0.98762053006454786 0.37992480403827356 0.3587355464354493 -0.084404410107215319 0.008988575482332806 0.66352912050540724
-0.47591831236244303 -0.6696333744057692 0.27841181318247221 0.27494945876194909 0.13428823117635827 -1.4837115261295726 1.2495875943739083
-0.54533088835663501 0.44305306864589328 0.057660785431217249 0.62277734460827738 -0.13798279800686489 1.3783398256282076 -1.4201601967522632
0.46948359406740631 0.078118835636770342 -0.19117545881185083 0.46696277361406663 -0.11060124125635652 -1.0763321733327265 -1.4116417914696269
0.13823590805241143 -0.29309255774291987 -0.07789125554233492 0.72502243516880405 -0.1365243975925744 2.0773254245299149 -1.488282884782633
0.17682260976714051 0.016035071456561668
""".split()))
PREPARATION_PIVOTS = (1, 3, 0, 1, 0, 2, 1, 3)
KERNEL_DROPS = (5, 3, 5, 5, 3, 5, 5, 5)
FREE_COORDINATE_OMITTED = 14
RECONSTRUCTION_COORDINATES = (4, 7, 14, 20, 21, 22, 24, 26, 27, 28, 29, 30, 34, 35, 36, 37, 39)
SUPPORT_ROWS = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22)

TAIL = (-2, -1, 1, 2)
PAIRS = tuple(combinations_with_replacement(range(4), 2))
FREE = tuple(j for j in range(58) if j != FREE_COORDINATE_OMITTED)
RADIUS = F(1, 10**10)


def entries(vector):
    return [value.r for value in vector] + [value.i for value in vector]


def input_basis():
    identity = [[Z(i == j) for j in range(3)] for i in range(3)]
    A = [[Z((0, 1, 4)[i] if i == j else 0) for j in range(3)] for i in range(3)]
    B = [[Z(), Z(F(1, 10)), Z(F(1, 5))],
         [Z(F(1, 10)), Z(), Z(0, F(1, 50))],
         [Z(F(1, 5)), Z(0, F(-1, 50)), Z()]]
    K = [[Z(INPUT_DIRECTION[i] if i == j else 0) for j in range(3)] for i in range(3)]
    for m, (i, j) in enumerate(combinations(range(3), 2)):
        entry = Z(*INPUT_DIRECTION[3+2*m:5+2*m])
        K[i][j], K[j][i] = entry, entry.conj()
    assert K[1][2].r.u < 0
    return identity, A, B, K


def positive(value):
    return value.l > 0


def setup():
    q, _, _ = arith["witness_data"]()
    m00, m01 = F(388563, 77438), F(31180, 77438)
    r = m01/(1/q-m00)
    k = ((I(10001).sqrt()-1)/2).sqrt()
    y = k*k/100
    kernel_columns = []
    for t in TAIL:
        k1 = Z(r/4+F(t*t, 100), F(-t, 100))/DELTA[t]
        k2 = Z(1+r*F(t*t, 100), r*F(t, 100))/DELTA[t]
        kernel_columns.append((-F(t, 10)*(k1+k2), k1, k2/2))
    kernel = list(zip(*kernel_columns))
    basis = input_basis()
    kernel_maps = [multiply(matrix, kernel) for matrix in basis]
    real_maps = [list(zip(*(entries(column) for column in zip(*matrix)))) for matrix in kernel_maps]

    # F_out projects along h and records the four coordinates away from zero.
    F_out = [[F(t == u) if u else -H[t]/H[0] for u in T] for t in TAIL]
    x = [I(H[t])/(k-t) for t in T]
    w = [t*H[t]/2 for t in T]
    projected_w = [dot(row, w) for row in F_out]
    projected_x = [100*dot(row, x) for row in F_out]
    left = [sum(row) for row in F_out]

    def gram(i, j, weights):
        return sum(F_out[i][v]*F_out[j][v]*weight for v, weight in enumerate(weights))

    ref = [[I(gram(i, j, [1]*5)) for i, j in PAIRS],
           [I(gram(i, j, [F(t*t, 100) for t in T]))-q*left[i]*left[j] for i, j in PAIRS],
           [I(gram(i, j, T)) for i, j in PAIRS],
           [I() for _ in PAIRS]]
    dir_a = [[I(F(a == 1)*projected_w[i]*projected_w[j]) for i, j in PAIRS] for a in range(4)]
    dir_x = [[coefficient*projected_x[i]*projected_x[j] for i, j in PAIRS]
             for coefficient in (1, y, k, 0)]

    # Verify that the 17 chosen coordinates determine any supported tensor.
    other = sorted(set(range(40))-set(RECONSTRUCTION_COORDINATES))
    support = []
    for matrix in kernel_maps:
        for i, j in PAIRS:
            cols = [[Z() for _ in range(4)] for _ in range(3)]
            for row, original in zip(cols, matrix):
                row[j] = original[i]
                row[i] = original[j]
            support.append(entries([entry for row in cols for entry in row]))
    certify_invertible([[support[j][i] for j in other] for i in SUPPORT_ROWS])

    return basis, real_maps, kernel, ref, dir_a, dir_x, k, y, x, w


def unpack(parameters):
    b, c = [], []
    for j, pivot in enumerate(PREPARATION_PIVOTS):
        column = list(parameters[7*j:7*j+3])
        column.insert(pivot, I(1))
        b.append(column)
        c.append(list(parameters[7*j+3:7*j+7]))
    return b, c


def system(parameters, data, jacobian=False):
    _, real_maps, _, ref, dir_a, dir_x, *_ = data
    b, c = unpack(parameters)
    values, rows = [], []
    for atom, pivot in enumerate(PREPARATION_PIVOTS):
        coord = [j for j in range(4) if j != pivot]
        for test in range(6):
            if test == KERNEL_DROPS[atom]:
                continue
            pullbacks = [real_maps[a][test] for a in range(4)]
            vals = [dot(row, b[atom]) for row in pullbacks]
            values.append(dot(c[atom], vals))
            if jacobian:
                derivatives = [dot(c[atom], [row[i] for row in pullbacks]) for i in coord]
                row = [I() for _ in range(58)]
                row[7*atom:7*atom+7] = derivatives+vals
                rows.append(row)

    for select in RECONSTRUCTION_COORDINATES:
        a, pair = divmod(select, 10)
        i, j = PAIRS[pair]
        coeff_a, coeff_x = dir_a[a][pair], dir_x[a][pair]
        values.append(sum(c[atom][a]*column[i]*column[j] for atom, column in enumerate(b))
                      +coeff_a*parameters[-2]+coeff_x*parameters[-1]-ref[a][pair])
        if jacobian:
            row = []
            for atom, pivot in enumerate(PREPARATION_PIVOTS):
                column = b[atom]
                row.extend(c[atom][a]*((column[j] if i == v else I()) +
                                       (column[i] if j == v else I()))
                           for v in range(4) if v != pivot)
                row.extend(column[i]*column[j] if a == m else I() for m in range(4))
            rows.append(row+[coeff_a, coeff_x])
    return values, [[row[j] for j in FREE] for row in rows]


def certify_fixed_point(data):
    center = [I(value) for value in CENTER]
    radius = I(RADIUS)
    box = [value+I.box(-radius.u, radius.u) if j in FREE else value
           for j, value in enumerate(center)]
    residual, jacobian = system(center, data, jacobian=True)
    _, box_jacobian = system(box, data, jacobian=True)
    inv = exact_inverse([[entry.mid() for entry in row] for row in jacobian])
    offset = max(dot(row, residual).abs_units() for row in inv)
    assert 500*10**10*offset < S
    product = multiply(inv, box_jacobian)
    norm = max(sum((I(i == j)-x).abs_units() for j, x in enumerate(row))
               for i, row in enumerate(product))
    assert 10000*norm < S
    print("Center displacement / radius < 1/500 and derivative error < 1/10000.")
    return box


def certify_effects(box, data):
    basis, _, kernel, _, _, _, k, y, x, w = data
    b, c = unpack(box)
    assert all(row[3].l*row[3].u > 0 for row in c)
    for atom, column in enumerate(b):
        n = [dot(row, column) for row in kernel]
        # Im(n* X n)=0 recovers the untested real kernel equation.
        drop = KERNEL_DROPS[atom]
        identity_coeff = entries([-Z(0, 1)*v for v in n])[drop]
        assert identity_coeff.l*identity_coeff.u > 0
        matrix = [[sum(c[atom][a]*basis[a][i][j] for a in range(4)) for j in range(3)]
                  for i in range(3)]
        pairs = ((0, 1), (1, 2), (0, 1), (0, 1), (1, 2), (0, 1), (0, 1), (0, 1))
        i, j = pairs[atom]
        assert positive(matrix[i][i].r)
        assert positive(matrix[i][i].r*matrix[j][j].r-matrix[i][j].norm())
    for a, b_ in combinations(b, 2):
        assert any((a[i]*b_[j]-a[j]*b_[i]).l*(a[i]*b_[j]-a[j]*b_[i]).u > 0
                   for i, j in combinations(range(4), 2))
    projector_rows = [PAIRS[j] for j in (4, 5, 0, 7, 2, 9, 3)]
    certify_invertible([[column[i]*column[j] for column in b[:7]]
                        for i, j in projector_rows])

    eps = I.box(0, I(F(1, 10**8)).u)
    rho = dot(list(H.values()), x)
    assert positive(rho)
    z_x = sum(Z_FULL[t].conj()*x[i] for i, t in enumerate(T))
    c_w = Z(F(1, 2), F(1, 2))
    scalar = (-Z(F(1, 50)) + eps*c_w*z_x)/rho
    a, b_scaled = box[-2:]
    assert positive(a) and positive(b_scaled)
    delta_a = scalar.norm()/(a+eps*F(1, 2))
    delta_plus = 1/(10000*b_scaled*rho*rho)
    assert positive(delta_a) and positive(delta_plus)

    s_minus = 1/(2*k*rho)
    s_plus = dot(x, x)/(rho*rho)-s_minus
    s_d = (-sum((t+k)*H[t]*x[i] for i, t in enumerate(T))/100+eps*z_x.norm())/(rho*rho)
    h_coeff = (s_plus-delta_plus+s_minus,
               s_d-delta_a+y*(s_plus-delta_plus+s_minus),
               k*(s_plus-delta_plus-s_minus))
    h_effect = [[sum(h_coeff[a]*basis[a][i][j] for a in range(3)) for j in range(3)]
                for i in range(3)]
    assert positive(h_effect[0][0].r)
    assert positive(h_effect[0][0].r*h_effect[1][1].r-h_effect[0][1].norm())
    assert positive(determinant3(h_effect).r)

    # The preparation lines of w and x in the quotient are independent.
    # This also certifies that neither outside preparation is on h.
    ratios = [(w[i]-H[t]*w[2]/H[0], x[i]-H[t]*x[2]/H[0])
              for i, t in enumerate(T) if t != 0]
    assert any((u*y_-v*x_).l*(u*y_-v*x_).u > 0
               for (u, v), (x_, y_) in combinations(ratios, 2))
    print("Eight rank-two effects and all three outside effects certified for the closed interval.")


if __name__ == "__main__":
    data = setup()
    certified_box = certify_fixed_point(data)
    certify_effects(certified_box, data)
