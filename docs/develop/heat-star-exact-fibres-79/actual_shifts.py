#!/usr/bin/env python3
"""Exact determinant for the four physical shifts of Example 79.5.

Run: python3 -B replay.py
Uses SymPy for rational identities and Fraction for certified intervals.
No numerical approximation, repository build, network, or file writes.
The replay verifies the stated identities and the determinant sign.
"""
from fractions import Fraction as F

import sympy as sp


def exact_zero(expr):
    assert sp.cancel(expr) == 0


# The row decomposition used in the proof, with independent variables.
k, t, r, rho = sp.symbols("k t r rho")
exact_zero(
    (k - t * rho) ** 2 / (k - t * r)
    - (k + t * (r - 2 * rho) + t**2 * (r - rho) ** 2 / (k - t * r))
)

# Physical half-scale identity, with q=exp(-z).
q, X = sp.symbols("q X")
coth = lambda v: (1 + v**2) / (1 - v**2)
csch = lambda v: 2 * v / (1 - v**2)
h = sp.symbols("h")
exact_zero(coth(h) - coth(h**2) - csch(h**2))

# Four distinct, pairwise nonproportional positive two-length profiles.
types = [(3, 1), (3, 2), (5, 1), (5, 2)]
profiles = [(ki - tl, 2 * tl) for ki, tl in types]
assert all(v > 0 for p in profiles for v in p)
assert all(
    profiles[i][0] * profiles[j][1] != profiles[j][0] * profiles[i][1]
    for i in range(4) for j in range(i)
)
curves = []
for (ki, tl), (w1, w2) in zip(types, profiles):
    C = w1 * coth(q) + w2 * coth(q**2)
    B = w1 * csch(q) + w2 * csch(q**2)
    Q = X**2 + C * X + ki * tl
    exact_zero(C - (ki * coth(q) + tl / coth(q)))
    exact_zero(Q - (X + ki * coth(q)) * (X + tl / coth(q)))
    curves.append(sp.cancel(B**2 / Q))

# Auxiliary frozen-identity certificate. X is independent here;
# this certificate is explicitly not a set of raw physical readings.
frozen_rows = [
    [f.subs({q: qv, X: xv}) for f in curves]
    for qv, xv in [(F(1, 2), 1), (F(1, 2), 2), (F(1, 3), 1), (F(1, 3), 2)]
]
frozen_det = sp.factor(sp.Matrix(frozen_rows).det())
assert frozen_det == sp.Rational(886669051, 223199050395321)

# ACTUAL physical shifts z_n=n*log(2), n=1,2,3,4. At these shifts,
# exp(-z_n)=2^-n. ell is used only to keep log(2) symbolic.
# The real conormal/Schur formula is
# S(z)=z^2+1+sum_j m_j*[z*C_j-z^2*B_j^2/h_j], a=u_0=1.
ell = sp.symbols("ell")
mass_rows = []
for n in range(1, 5):
    qn = sp.Rational(1, 2) ** n
    zn = n * ell
    row = []
    for (ki, tl), (w1, w2) in zip(types, profiles):
        C = w1 * coth(qn) + w2 * coth(qn**2)
        B = w1 * csch(qn) + w2 * csch(qn**2)
        hj = zn**2 + zn * C + ki * tl
        row.append(sp.cancel(zn * C - zn**2 * B**2 / hj))
    mass_rows.append(row)

# Clear positive denominators columnwise to use polynomial determinants.
column_denoms = [
    sp.prod(sp.denom(mass_rows[i][j]) for i in range(4)) for j in range(4)
]
polynomial_matrix = sp.Matrix(4, 4, lambda i, j:
    sp.cancel(mass_rows[i][j] * column_denoms[j]))
mass_det = sp.factor(sp.cancel(
    polynomial_matrix.det(method="domain-ge") / sp.prod(column_denoms)))

p_coeffs = [
    363612978093138278400,
    1447555665906027209280,
    -16286696580815334223920,
    -100058708179867022405224,
    -230028623158174030686892,
    -275783687984342011602908,
    -184697588583283049643293,
    -65351117032868895026320,
    -5882360747977916625225,
    5447840902571672767755,
    2894465346359650648650,
    637469810719696985625,
    52003242249564375000,
]
P = sp.Poly.from_list(p_coeffs, ell).as_expr()
linear_factors = [
    (1, 5), (3, 25), (5, 3), (5, 6), (6, 17), (10, 17),
    (17, 15), (34, 15), (63, 65), (65, 21), (65, 42),
    (189, 325), (204, 257), (340, 257), (514, 255), (1028, 255),
]
expected_det = -2**24 * ell**6 * P / (
    1275 * sp.prod(A * ell + B for A, B in linear_factors))
exact_zero(mass_det - expected_det)

# log(2)=2*sum_{j>=0} (1/3)^(2j+1)/(2j+1).
# The first two terms and a geometric upper tail give these bounds.
v = F(1, 3)
ell_lo = 2 * (v + v**3 / 3)
tail_bound = 2 * v**5 / (5 * (1 - v**2))
ell_hi = ell_lo + tail_bound
assert (ell_lo, ell_hi) == (F(56, 81), F(1123, 1620))

# Directed exact rational interval Horner evaluation of P.
p_lo = p_hi = F(0)
for coef in p_coeffs:
    products = [p_lo * ell_lo, p_lo * ell_hi, p_hi * ell_lo, p_hi * ell_hi]
    p_lo, p_hi = min(products) + coef, max(products) + coef
assert -66180654027763801891609 < p_lo <= p_hi < -64972473725760233637214
assert p_hi < 0
assert all(A > 0 and B > 0 for A, B in linear_factors)

print("PASS: general row identity and physical half-scale identity")
print("PASS: four positive nonproportional profiles, permanent root collisions")
print("PASS: auxiliary frozen determinant =", frozen_det)
print("PASS: exact determinant formula for four ACTUAL shifts n*log(2)")
print("PASS: 56/81 < log(2) < 1123/1620 and exact interval P(log(2)) < 0")
print("PASS: physical mass matrix has strictly positive determinant")
print("No floating-point arithmetic or generated files used.")
