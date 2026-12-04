"""Exact rational certificate for failure of the three-level trace-norm bound.
Run: python3 -B certify.py. Uses only the Python standard library.
All assertions are comparisons of integers or fractions, with no floating point.
"""
from fractions import Fraction as Q
from math import factorial

n = 3
I = [[Q(i == j) for j in range(n)] for i in range(n)]
S = [[0, 32, -17], [32, 18, 47], [-17, 47, 47]]
T = [[0, -32, 17], [-32, -129, -47], [17, -47, -456]]
A = [[Q(x, 5) for x in row] for row in S]
B = [[Q(x, 5) for x in row] for row in T]
C = [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]
assert C == [[0, 0, 0], [0, Q(-111, 5), 0], [0, 0, Q(-409, 5)]]
assert all(A[i][j] == A[j][i] and B[i][j] == B[j][i]
           for i in range(n) for j in range(n))

def add(X, Y):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(X, Y)]

def mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(n))
             for j in range(n)] for i in range(n)]

def scale(X, t):
    return [[t * x for x in row] for row in X]

def rownorm(X):
    return max(sum(map(abs, row)) for row in X)

def det(X):
    return (X[0][0] * (X[1][1]*X[2][2] - X[1][2]*X[2][1])
            - X[0][1] * (X[1][0]*X[2][2] - X[1][2]*X[2][0])
            + X[0][2] * (X[1][0]*X[2][1] - X[1][1]*X[2][0]))

def characteristic(X):
    # det(tI-X) = t^3 + a t^2 + b t + c.
    a = -sum(X[i][i] for i in range(n))
    b = sum(X[i][i]*X[j][j] - X[i][j]*X[j][i]
            for i in range(n) for j in range(i+1, n))
    c = -det(X)
    return a, b, c

def discriminant(a, b, c):
    return a*a*b*b - 4*b*b*b - 4*a*a*a*c - 27*c*c + 18*a*b*c

for label, X in [('5A', S), ('5B', T)]:
    p = characteristic(X)
    d = discriminant(*p)
    assert d > 0  # In particular, no repeated roots.
    print(label, 'characteristic coefficients:', (1,) + p,
          'discriminant:', d)

N = 300
R = Q(52)
epsilon = Q(1, 10**99)
# For k >= N+1, the subsequent term ratio is at most 52/302 < 1/2.
assert R / (N+2) < Q(1, 2)
tail = 2 * R**(N+1) / factorial(N+1)
assert tail < epsilon
scalar_poly = sum(R**k / factorial(k) for k in range(N+1))
K = Q(10**23)
assert scalar_poly + epsilon < K  # e^52 < K, rigorously.

half_matrices = [scale(X, Q(1, 2)) for X in [C, A, B]]
assert all(rownorm(H) <= R for H in half_matrices)

def exp_poly(H):
    term = total = I
    for k in range(1, N+1):
        term = scale(mul(term, H), Q(1, k))
        total = add(total, term)
    assert rownorm(total) < K
    return total

EC, EA, EB = map(exp_poly, half_matrices)
P = mul(mul(EC, EA), EB)
frob_squared = sum(x*x for row in P for x in row)
# ||P||_1 <= sqrt(3) ||P||_F < 1/2.
assert 12 * frob_squared < 1
# Product telescoping: ||M-P||_infty < 3 K^2 epsilon.
# Schatten trace norm <= 3 times the induced row-sum norm.
norm_error = 9 * K*K * epsilon
assert norm_error < Q(1, 10**51)
assert Q(1, 2) + norm_error < Q(501, 1000)
# C is diagonal, so Tr exp(C) = 1+exp(-111/5)+exp(-409/5) > 1.
print('CERTIFIED: ||exp(C/2) exp(A/2) exp(B/2)||_1 < 501/1000 < 1 < Tr exp(C).')
print('CERTIFIED: Tr exp(C) - the trace norm > 499/1000.')
