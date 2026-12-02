#!/usr/bin/env python3
"""Exact replay of the physical three-copy decoder in review.txt §5."""
from itertools import product
from math import comb

from sympy import Matrix, MatrixBase, Rational as Q, eye, kronecker_product, simplify, sqrt, zeros


def exact_eq(lhs, rhs):
    if isinstance(lhs, MatrixBase):
        return (lhs - rhs).applyfunc(simplify).is_zero_matrix
    return simplify(lhs - rhs) == 0


def tensor3(matrix):
    return kronecker_product(matrix, matrix, matrix)


words = list(product((0, 1), repeat=3))
sectors = [[j for j, word in enumerate(words) if sum(word) == k] for k in range(4)]
dicke = [Matrix([1 / sqrt(len(ids)) if j in ids else 0 for j in range(8)]) for ids in sectors]
projectors = [v * v.T for v in dicke]
weights = [sum((eye(8)[:, j] * eye(8)[:, j].T for j in ids), zeros(8)) for ids in sectors]
spin_half = [weights[k] - projectors[k] for k in (1, 2)]
flip = tensor3(Matrix([[0, 1], [1, 0]]))
parity = tensor3(Matrix.diag(1, -1))
a0 = Q(2279, 2496) * projectors[0] + Q(217, 2496) * projectors[1]
a1 = (Q(2095, 44928) * projectors[0] + Q(12101, 44928) * projectors[1]
      + Q(13, 288) * projectors[2] + Q(23, 72) * spin_half[0])
rows = [a0, a1, flip * a1 * flip, flip * a0 * flip]
assert all(exact_eq(row.trace(), 1) and exact_eq(parity * row * parity, row) for row in rows)
for projection in projectors + spin_half:
    assert exact_eq(projection**2, projection)

p = Q(2, 5)
y = Q(1, 10)
h = Matrix([[1 - p, y], [y, p]])
target = tensor3(h)
decoded = sum((comb(3, k) * p**k * (1 - p)**(3 - k) * rows[k] for k in range(4)), zeros(8))
assert exact_eq(tensor3(Matrix([[p, y], [y, 1 - p]])), flip * target * flip)
decoded_other = sum((comb(3, k) * (1 - p)**k * p**(3 - k) * rows[k] for k in range(4)), zeros(8))
assert exact_eq(decoded_other, flip * decoded * flip)

# A concrete common orthonormal Schur basis. The lowering isometry maps
# each spectator weight-one vector to its corresponding weight-two vector.
raise_site = Matrix([[0, 0], [1, 0]])
raise_weight = sum((kronecker_product(*(raise_site if j == site else eye(2) for j in range(3)))
                    for site in range(3)), zeros(8))
first_sector = Matrix.hstack(*(eye(8)[:, j] for j in sectors[1]))
first = first_sector * Matrix([1, -1, 0]) / sqrt(2)
second = first_sector * Matrix([1, 1, -2]) / sqrt(6)
basis = Matrix.hstack(*(dicke[j] for j in (0, 2, 1, 3)),
                      first, raise_weight * first, second, raise_weight * second)
assert exact_eq(basis.T * basis, eye(8))
block = basis.T * target * basis
out = basis.T * decoded * basis
assert exact_eq(block[4:8, :4], zeros(4))
assert exact_eq(block[4:8, 4:8], Matrix.diag(h.det()*h, h.det()*h))
assert exact_eq(out[4:8, 4:8], Matrix.diag(h.det()*Matrix.diag(1-p, p),
                                          h.det()*Matrix.diag(1-p, p)))

b = block[:2, 2:4]
r = sqrt(651)
polar = Matrix([[13*sqrt(3), -12], [12, 13*sqrt(3)]]) / r
g = (polar.T * b).applyfunc(simplify)
assert exact_eq(polar.T * polar, eye(2)) and exact_eq(g, g.T)
assert g[0, 0] > 0 and simplify(g.det()) > 0
z = out[2:4, 2:4] - block[2:4, 2:4]
assert exact_eq(out[:2, :2] - block[:2, :2], polar * z * polar.T)
for sign in (-1, 1):
    compressed = g + sign*z
    assert simplify(compressed[0, 0]) > 0 and simplify(compressed.det()) > 0
floor = simplify(2*g.trace() + 4*h.det()*y)
assert exact_eq(floor, sqrt(651)/125 + Q(23, 250))

for k, expected in enumerate([Q(217, 1248), Q(4123, 22464), Q(4123, 22464), Q(217, 1248)]):
    difference = basis.T * (rows[k] - weights[k]/comb(3, k)) * basis
    assert exact_eq(difference, Matrix.diag(*difference.diagonal()))
    assert exact_eq(sum(abs(x) for x in difference.diagonal()), expected)
    assert expected < floor

print('Physical 8×8 positive-row replay passed at p=2/5 and p=3/5.')
print('Common pointwise recovered floor:', floor)
print('Strict source slack bound:', Q(4123, 22464))
