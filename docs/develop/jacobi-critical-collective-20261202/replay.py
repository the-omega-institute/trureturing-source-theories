"""Exact algebra checks for the geometric-mean and spin formulas in proof.txt."""

from itertools import combinations
from math import comb

import sympy as sp


# For determinant-one matrices, the normalized sum solves G A^(-1) G = B.
diagonal = sp.diag(sp.Rational(3, 2), sp.Rational(2, 3))
rotation = sp.Matrix([[3, -4], [4, 3]]) / 5
rotated = rotation * sp.diag(2, sp.Rational(1, 2)) * rotation.T
matrix_sum = diagonal + rotated
assert matrix_sum * diagonal.inv() * matrix_sum == matrix_sum.det() * rotated

# Expand the log of the normalized sum in an arbitrary direction.
angle, relative, null = sp.symbols("angle relative null", real=True)
weight, euclidean_weight, gap = sp.symbols("w w0 H", positive=True)
sine, cosine = sp.symbols("sinhH coshH", positive=True)
x_coordinate = (1 - weight) + weight * (1 - 2 * relative**2 * angle**2)
y_coordinate = 2 * weight * relative * angle
length = sp.series(sp.sqrt(x_coordinate**2 + y_coordinate**2), angle, 0, 3)
ratio = (sine / cosine) * length.removeO()
# The derivative of artanh at tanh(H) is cosh(H)^2.
log_eigenvalue = gap + cosine**2 * (ratio - sine / cosine)
null_projection = (x_coordinate * (1 - 2 * null**2 * angle**2)
                   + y_coordinate * 2 * null * angle)
mean_log = gap * ((1 - euclidean_weight) * (1 - 2 * null**2 * angle**2)
                 + euclidean_weight * (1 - 2 * (null - relative)**2 * angle**2))
log_difference = log_eigenvalue * null_projection / length.removeO() - mean_log
coefficient = sp.series(log_difference, angle, 0, 3).removeO().coeff(angle, 2)
expected = (4 * gap * (weight - euclidean_weight) * null * relative
            + (2 * gap * (euclidean_weight - weight**2)
               - 2 * weight * (1 - weight) * sine * cosine) * relative**2)
assert sp.expand(coefficient - expected) == 0

# Compare the pinched spin diagonal with a direct tensor matrix element.
a, b, z = sp.symbols("a b z", real=True)
matrix = sp.Matrix([[a, z], [z, b]])
for degree in range(1, 6):
    tensor = sp.kronecker_product(*([matrix] * degree)) if degree > 1 else matrix
    for excitation in range(degree + 1):
        indices = [sum(1 << slot for slot in occupied)
                   for occupied in combinations(range(degree), excitation)]
        diagonal_element = sum(tensor[i, j] for i in indices for j in indices)
        diagonal_element /= len(indices)
        formula = sum(comb(degree - excitation, swaps) * comb(excitation, swaps)
                      * a**(degree - excitation - swaps) * b**(excitation - swaps)
                      * z**(2 * swaps)
                      for swaps in range(min(degree - excitation, excitation) + 1))
        assert sp.expand(diagonal_element - formula) == 0

print("Exact geometric-mean, critical coefficient, and spin-diagonal checks passed.")
