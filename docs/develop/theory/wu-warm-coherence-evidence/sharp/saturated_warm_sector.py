"""Exact scalar bounds on rotation of the residual warm pair at a saturated CAR edge."""
from fractions import Fraction as F
from math import comb

import sympy as s

import sharp_cover as cover
from integer_bernstein import bounds

p, q = s.symbols('p q')
loop = q*(1-q)
z = p*(1-p)
W = [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, z, p*p, 0, 0, (1-p)**2, z]
C = [
    loop, 0, (1-p)*q*q, p*q*q,
    0, loop, p*q*q, (1-p)*q*q,
    (1-p)*(1-q)**2, p*(1-q)**2, loop*(1-2*p)**2, 4*loop*z,
    p*(1-q)**2, (1-p)*(1-q)**2, 4*loop*z, loop*(1-2*p)**2,
]
pp = [s.Poly(x,p,q) for x in W+C]
dp = [s.Poly(s.cancel((P.as_expr()-P.as_expr().subs(p,0))/p),p,q) for P in pp]
rows = []
for i in range(2):
 for j in range(3):
    terms = []
    for cost,P in zip(cover.h.COST, dp):
        scalar = sum(P.coeff_monomial(p**k*q**l) *
                     s.Rational(comb(i,k)*comb(j,l),comb(1,k)*comb(2,l))
                     for k in range(i+1) for l in range(j+1))
        terms.append(cover.h.times(cost,F(scalar)))
    rows.append(cover.h.plus(*terms))


if __name__ == '__main__':
    domain = ((F(49,25),F(51,25)), (F(7,100),F(1,5)), (F(4,25),F(41,50)))
    lower_bounds = [bounds(row,domain)[0] for row in rows]
    assert min(lower_bounds) > F(1, 20000)
    for index, value in enumerate(lower_bounds):
        print(index, value)
    print('PASS: strict unnormalized rotation price p/20000 on the full original spectral box.')
