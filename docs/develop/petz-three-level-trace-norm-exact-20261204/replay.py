from fractions import Fraction as Q
from math import factorial

A = [[-6, 2, 2], [2, 0, -9], [2, -9, -5]]
B = [[16, 0, 0], [0, -16, 0], [0, 0, 4]]
identity = [[int(i == j) for j in range(3)] for i in range(3)]

def matadd(left, right):
    return [[left[i][j] + right[i][j] for j in range(3)] for i in range(3)]

def matscale(matrix, scalar):
    return [[x * scalar for x in row] for row in matrix]

def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]

def rownorm(matrix):
    return max(sum(map(abs, row)) for row in matrix)

def taylor(matrix, degree):
    total = identity
    term = identity
    for k in range(1, degree + 1):
        term = matscale(matmul(term, matrix), Q(1, k))
        total = matadd(total, term)
    return total

C = matadd(A, B)
halves = [matscale(matrix, Q(1, 2)) for matrix in (C, A, B)]
assert rownorm(C) <= 27
assert all(rownorm(matrix) <= 14 for matrix in halves)
error = Q(1, 10**50)
assert Q(27, 162) < Q(1, 2)
assert Q(2 * 27**161, factorial(161)) < error
assert 3 * 3**28 * error < Q(1, 10**30)

exponentials = [taylor(matrix, 160) for matrix in halves]
product = matmul(matmul(exponentials[0], exponentials[1]), exponentials[2])
column_bounds = [Q(21499), Q(1, 2), Q(1309)]
for j, bound in enumerate(column_bounds):
    assert sum(product[i][j]**2 for i in range(3)) < bound**2
    assert bound + Q(3, 10**30) < [21500, 1, 1310][j]

estimate = taylor(C, 160)
assert sum(estimate[i][i] for i in range(3)) > 31001
assert 3 * error < 1
assert 21500 + 1 + 1310 < 31000
print('Exact rational witness: trace norm < 22811 < 31000 < exponential trace.')
