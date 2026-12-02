#!/usr/bin/env python3
"""Exact three-support construction for the physical three-copy Petz experiment."""
from math import comb

from sympy import Matrix, Rational as Q, eye, simplify, sqrt, zeros

SUPPORTS = [Q(97, 200), Q(1, 2), Q(103, 200)]
Y = Q(1, 8)
EVEN = (0, 2)
ODD = (1, 3)


def blocks(p):
    x, z = 1-p, p
    det = x*z - Y**2
    e = Matrix([[x**3, sqrt(3)*x*Y**2], [sqrt(3)*x*Y**2, x*z*z+2*z*Y**2]])
    o = Matrix([[x*x*z+2*x*Y**2, sqrt(3)*z*Y**2], [sqrt(3)*z*Y**2, z**3]])
    b = Matrix([[sqrt(3)*x*x*Y, Y**3], [2*x*z*Y+Y**3, sqrt(3)*z*z*Y]])
    a, t = b.trace(), b[1, 0]-b[0, 1]
    u = Matrix([[a, -t], [t, a]]) / sqrt(a*a+t*t)
    g = (u.T*b).applyfunc(simplify)
    averaging = Matrix.hstack(*(comb(3, k)*p**k*(1-p)**(3-k)*eye(6) for k in range(4)))
    return det, e, o, u, g, averaging


def construct_rows():
    equation_rows, rhs = [], []
    for k in range(4):
        trace = zeros(1, 24)
        for j in range(6):
            trace[6*k+j] = 1
        equation_rows.append(trace)
        rhs.append(1)
    for p in SUPPORTS:
        det, e, o, u, _, averaging = blocks(p)
        target = u*o*u.T - e
        for i, j in ((0, 0), (0, 1), (1, 1)):
            eq = sum((u[i,k]*u[j,k]*averaging[ODD[k], :] for k in range(2)), zeros(1, 24))
            if i == j:
                eq -= averaging[EVEN[i], :]
            scale = sqrt(3) if i != j else 1
            equation_rows.append((eq/scale).applyfunc(simplify))
            rhs.append(simplify(target[i,j]/scale))
        equation_rows.append(averaging[4, :] - averaging[5, :])
        rhs.append(2*det*(1-2*p))
    system = Matrix.vstack(*equation_rows)
    reduced, pivots = system.row_join(Matrix(rhs)).rref()
    free = {5: Q(3738, 100000), 11: Q(518, 100000), 17: Q(66225, 100000),
            19: Q(501, 100000), 20: Q(501, 100000), 21: Q(94257, 100000),
            22: Q(3723, 100000), 23: Q(501, 100000)}
    assert set(pivots).isdisjoint(free) and set(pivots) | set(free) == set(range(24))
    values = dict(free)
    for i, j in enumerate(pivots):
        values[j] = reduced[i, 24] - sum(reduced[i, k]*v for k, v in free.items())
    rows = Matrix([values[j] for j in range(24)])
    assert all(x.is_Rational and x > 0 for x in rows)
    assert system * rows == Matrix(rhs)
    return rows


def equal_matrix(a, b):
    return (a-b).applyfunc(simplify).is_zero_matrix


rows = construct_rows()
# Array entries are weights of the four normalized Dicke projections and
# of the two rank-two weight subspaces, with normalization by two there.
# This makes every array row a physical positive trace-one 8x8 state.
source_rows = [Matrix([1,0,0,0,0,0]), Matrix([0,Q(1,3),0,0,Q(2,3),0]),
               Matrix([0,0,Q(1,3),0,0,Q(2,3)]), Matrix([0,0,0,1,0,0])]
source_bound = max(sum(abs(v) for v in rows[6*k:6*k+6, :] - source_rows[k]) for k in range(4))
assert source_bound < Q(3, 25)
for p in SUPPORTS:
    det, e, o, u, g, averaging = blocks(p)
    assert det > 0 and equal_matrix(u.T*u, eye(2))
    assert g[0, 0] > 0 and simplify(g.det()) > 0
    w = averaging*rows
    z = Matrix.diag(w[1], w[3]) - o
    assert equal_matrix(Matrix.diag(w[0], w[2]) - e, u*z*u.T)
    for sign in (-1, 1):
        residual = g + sign*z
        assert simplify(residual[0, 0]) > 0 and simplify(residual.det()) > 0
    spin_shift = w[5] - 2*det*p
    assert w[4] - 2*det*(1-p) == spin_shift
    assert abs(spin_shift) < 2*det*Y
    floor = simplify(2*g.trace() + 4*det*Y)
    assert floor > Q(3, 25)
    print(f'Support {p} exact pair floor {floor}')

print('All four physical preparation rows are strictly positive.')
print('Three-support simultaneous recovered floor and strict source slack certified.')
