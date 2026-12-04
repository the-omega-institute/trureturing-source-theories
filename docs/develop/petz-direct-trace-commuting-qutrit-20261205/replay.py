from fractions import Fraction as Q
from math import factorial

A = [[Q(entry, 10) for entry in row] for row in
     [[-113, 57, 142], [57, -123, -83], [142, -83, -178]]]
B = [[Q(-58, 5), 0, 0], [0, 0, 0], [0, 0, -60]]
vector = [-379, -925, 21]
size = 3
identity = [[int(i == j) for j in range(size)] for i in range(size)]

def add(left, right):
    return [[a + b for a, b in zip(left_row, right_row)]
            for left_row, right_row in zip(left, right)]

def scale(matrix, factor):
    return [[factor * entry for entry in row] for row in matrix]

def multiply(left, right):
    columns = tuple(zip(*right))
    return [[sum(a * b for a, b in zip(row, column))
             for column in columns] for row in left]

def row_norm(matrix):
    return max(sum(map(abs, row)) for row in matrix)

def taylor(matrix, degree):
    total = term = identity
    for index in range(1, degree + 1):
        term = scale(multiply(term, matrix), Q(1, index))
        total = add(total, term)
    return total

def trace(matrix):
    return sum(matrix[i][i] for i in range(size))

def projection_expectation(matrix):
    return sum(vector[i] * matrix[i][j] * vector[j]
               for i in range(size) for j in range(size)) / sum(x*x for x in vector)

degree = 520
radius = 101
exponential_error = Q(1, 10**130)
assert Q(radius, degree + 2) < Q(1, 2)
assert Q(2 * radius**(degree+1), factorial(degree+1)) < exponential_error

C = add(A, B)
half_A = scale(A, Q(1, 2))
assert row_norm(C) <= radius
assert row_norm(B) <= 60
assert row_norm(half_A) <= 21
assert row_norm(B) + 2 * row_norm(half_A) <= 101
F = taylor(C, degree)
S = taylor(half_A, degree)
R = multiply(multiply(S, taylor(B, degree)), S)
product_error = 3 * 3**101 * exponential_error
assert (size * exponential_error < Q(1, 10**80)
        and size * product_error < Q(1, 10**80))
delta = Q(1, 10**80)

z_lower, z_upper = trace(F)-delta, trace(F)+delta
r_lower, r_upper = trace(R)-delta, trace(R)+delta
assert z_lower > 0 and r_lower > z_upper
assert z_lower > Q(1, 125) * r_upper
assert z_upper < Q(1, 100) * r_lower
assert projection_expectation(F)-delta > Q(9993, 10000) * z_upper
assert projection_expectation(R)+delta < Q(7, 10000) * r_lower
assert Q(4993, 5000)**2 > 1-Q(1, 125)
print('Exact certificate: Z > 1/125 and the projection gap > 4993/5000.')
print('Squared projection gap > 1-Z, so the proposed trace distance bound fails.')
