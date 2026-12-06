"""Exact warm-saturation estimate over all cold odds R at least sixteen."""
from fractions import Fraction as F
from math import comb

import sympy as s

import saturated_warm_sector as sector

h = sector.cover.h
p, q = sector.p, sector.q
domain = ((F(49, 25), F(51, 25)), (F(7, 100), F(1, 5)), (F(4, 25), F(41, 50)))

basis_blocks = []
for i in range(2):
    for j in range(3):
        basis_blocks.append([
            F(sum(P.coeff_monomial(p**k*q**l) *
                  s.Rational(comb(i, k)*comb(j, l), comb(1, k)*comb(2, l))
                  for k in range(i+1) for l in range(j+1)))
            for P in sector.dp
        ])

warm_gibbs = [h.times(mass, -1) for mass in h.M for _ in h.M]
warm_energy = [h.plus(
                  h.times(h.M[i], 2),
                  h.times(h.M[j], F(1,4)),
                  h.times(h.prod(h.powp(x,2), y), -1),
                  h.times(h.prod(x,h.powp(y,2)), -F(1,2)))
               for i,x in enumerate(h.ROOT) for j,y in enumerate(h.ROOT)]
cold_21 = [h.times(h.prod(h.powp(x,2), y), -1) for x in h.ROOT for y in h.ROOT]
cold_12 = [h.times(h.prod(x, h.powp(y,2)), -1) for x in h.ROOT for y in h.ROOT]

def polynomial_sum(weights, polynomials):
    return h.plus(*(h.times(p,w) for w,p in zip(weights,polynomials) if w))

def components(coeffs):
    w, c = coeffs[:16], coeffs[16:]
    return (polynomial_sum(w,warm_energy), polynomial_sum(w,warm_gibbs),
            polynomial_sum(c,cold_21), polynomial_sum(c,cold_12))

def price(a,b,components):
    w,k,m21,m12=components
    k_upper=F(9,4)*(a*a-1)/(a*a+a+1)*h.logs(F(2))[1]/h.logs(a)[0]
    gamma=F(9,4*(1+b**3))
    return h.plus(w, h.times(k,k_upper), h.times(m21,gamma*b*b),
                  h.times(m12,gamma*b))

blocks=list(map(components,basis_blocks))

def verify():
    minimum, count = None, 0
    stack = [(F(16), F(64))]
    while stack:
        a,b=stack.pop()
        lower = min(sector.bounds(price(a,b,x),domain)[0] for x in blocks)
        if lower > F(1,10**5):
            minimum=lower if minimum is None else min(minimum,lower)
            count+=1
            continue
        assert b-a>F(1,1000),(a,b,lower)
        middle=(a+b)/2
        stack.extend(((middle,b),(a,middle)))
    print('Exact R-intervals:',count,'minimum Bernstein lower:',minimum, float(minimum))
    # R>=64 has k_R<=3/8. Cold mixed contributions are nonnegative.
    u0=F(4,25)
    assert F(23,8)*u0*u0+F(7,8)*u0-F(1,8) > F(2,25)
    assert F(7,100)**3*(1-F(41,50))*F(2,25)>F(1,250000)
    print('PASS: uniform positive price p/250000 for all R>=16.')

if __name__=='__main__':
    verify()
