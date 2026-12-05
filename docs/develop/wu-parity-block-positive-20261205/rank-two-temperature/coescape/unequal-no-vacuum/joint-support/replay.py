"""Exact finite checks for the physical spectral-layer formula and its cutoff."""
from itertools import product
from math import comb
import sympy as s

Q = s.Rational
half = Q(1, 2)
identity = s.eye(3)
v_plus = s.Matrix([1, 1, 1])
v_minus = s.Matrix([1, 1, -1])
high = v_plus * v_plus.T / 3
low = identity - high
rare = v_minus * v_minus.T / 3
common = identity - rare


def tensor(factors):
    return s.kronecker_product(*factors) if len(factors) > 1 else factors[0]


def count_projectors(pair, size):
    projections = [s.zeros(3**size) for _ in range(size + 1)]
    for positions in product((0, 1), repeat=size):
        projections[sum(positions)] += tensor([pair[x] for x in positions])
    return projections


def tilted_layer(size, count, a, b, c, d):
    common_mass = (8*a + 10*b) / 9
    rare_mass = (a + 8*b) / 9
    p = 8*a/(9*common_mass)
    q = a/(9*rare_mass)
    expectation = Q(0)
    for common_high in range(size-count+1):
        common_weight = comb(size-count, common_high)*p**common_high*(1-p)**(size-count-common_high)
        for rare_high in range(count+1):
            k = common_high + rare_high
            rare_weight = comb(count, rare_high)*q**rare_high*(1-q)**(count-rare_high)
            ratio = c**(size-count)*d**count/(a**k*b**(size-k))
            expectation += common_weight*rare_weight*min(1, ratio)
    return comb(size,count)*common_mass**(size-count)*rare_mass**count*expectation


for row, column, expected in ((high, common, Q(8,9)), (high, rare, Q(1,9)),
                              (low, common, Q(10,9)), (low, rare, Q(8,9))):
    assert s.trace(row*column) == expected

for size in (1, 2, 3):
    a_projections = count_projectors((low, high), size)
    b_projections = count_projectors((common, rare), size)
    for epsilon in (Q(1, 7), Q(1, 16), Q(1, 50)):
        a, b = (2-epsilon)/3, (1+epsilon)/6
        c, d = (3-epsilon)/6, epsilon/3
        a_values = [a**k*b**(size-k) for k in range(size+1)]
        for count, projection in enumerate(b_projections):
            b_value = c**(size-count)*d**count
            direct = sum(min(av,b_value)*s.trace(ap*projection)
                         for av, ap in zip(a_values,a_projections))
            assert direct == tilted_layer(size,count,a,b,c,d)

assert Q(8,9)*Q(2,3) + Q(10,9)*Q(1,6) == Q(7,9)
assert Q(1,9)*Q(2,3) + Q(8,9)*Q(1,6) == Q(2,9)
assert Q(8,9)*Q(2,3)/Q(7,9) == Q(16,21)
assert 4**16 < 3**21

# A one-layer cutoff with a nontrivial retained line. The B line has weight
# 1/64 in the high-A line, which is below the 1/16 cutoff when J=1.
A = s.diag(Q(3,4), Q(1,4))
v = s.Matrix([1,s.sqrt(63)])/8
Q1 = v*v.T
B = Q1
F1 = s.zeros(2)   # Both A eigenvalues are at most the nonzero B eigenvalue.
assert (Q1*F1*Q1).is_zero_matrix
assert s.trace(A*Q1) == sum(min(1,A[i,i])*Q1[i,i] for i in range(2))
# Lower the B weight to exercise the nonzero filter. The unretained other
# spectral layer makes the full B a density, but need not be used by the test.
b1 = Q(2,5)
B = b1*Q1 + (1-b1)*(s.eye(2)-Q1)
assert B*v == b1*v
F1 = s.diag(1,0)
assert Q1*F1*Q1 == Q1/64
U = (s.eye(2)-F1)*v
T = U*U.T/(U.T*U)[0]
assert T*T == T and T == s.diag(0,1)
assert s.trace(Q1*(s.eye(2)-T)) == Q(1,64)
assert all(value >= 0 for value in (Q(16,9)*(U*U.T)-T).eigenvals())
print("PASS: physical overlaps and exact finite spectral layers through three copies")
print("PASS: logarithmic threshold sign and projected measurement example")
