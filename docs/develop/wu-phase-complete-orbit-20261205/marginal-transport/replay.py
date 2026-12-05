"""Exact checks for the (2,16) marginal spectral bound and physical fixture."""
from fractions import Fraction as Q
from itertools import permutations
import sympy as sp

a, b = sp.Rational(1, 9), sp.Rational(8, 9)
roots = (sp.sqrt(b), sp.sqrt(a), 0, 0)
weights = (sp.sqrt(a), sp.sqrt(b))
points = [(left**2+right**2,
           sp.expand(weights[0]*left+weights[1]*right),
           sp.expand(weights[0]*other_left+weights[1]*other_right))
          for left, other_left, right, other_right in set(permutations(roots))]
maxima = {0: (0, 1), a: (sp.sqrt(8)/9, b), b: (b, sp.sqrt(8)/9), 1: (1, 0)}
for level, expected in maxima.items():
    pairs = [(u0, u1) for q, u0, u1 in points if q == level]
    assert expected in pairs
    assert all(u0 <= expected[0] and u1 <= expected[1] for u0, u1 in pairs)
assert len(points) == 12

assert Q(72, 25)**2 > 8
assert Q(71, 25)**2 > 8  # k > 77/100 is sqrt(8) < 71/25.
assert Q(13, 5)**2 < 8  # k < 4/5 is sqrt(8) > 13/5.
assert 8*Q(23, 1000) < Q(2, 5)
theta, alpha_log2, gamma = Q(71, 156), Q(255, 1456), Q(9, 4*4097)
lowest_s, highest_s = Q(11, 2000), Q(23, 1000)
assert Q(77,50) - 6*highest_s > 0
assert theta*(Q(77,50)*lowest_s-3*lowest_s**2) > Q(243,64000)
kappa = 12*alpha_log2 - 3519*gamma
assert 0 < kappa < Q(17,100)
assert theta*Q(77,50) - 3*alpha_log2 - kappa > 0
assert gamma - alpha_log2*Q(3,2)/4096 > Q(48,100000)
assert Q(48,100000) - Q(17,100)/400 - 3*theta*lowest_s**2 > 0

s = sp.Rational(1,1000)
psi = sp.Matrix([sp.I*sp.sqrt(s/b), 0, 0, sp.sqrt(1-s/b)])
varphi = sp.Matrix([0,1,0,0])
assert (psi.H*psi)[0] == 1 and (psi.H*varphi)[0] == 0
e = sp.Matrix([[0,1],[0,0]])
jw, jc = sp.kronecker_product(e,sp.eye(2)), sp.kronecker_product(sp.diag(1,-1),e)
frame = sp.Matrix.hstack(varphi, psi)
assert frame.H * jw * frame == sp.Matrix([[0,sp.sqrt(1-s/b)],[0,0]])
assert frame.H * jc * frame == sp.Matrix([[0,0],[-sp.I*sp.sqrt(s/b),0]])
rho = b*psi*psi.H+a*varphi*varphi.H
cold = sp.Matrix(2, 2, lambda i,j: sum(rho[2*w+i,2*w+j] for w in range(2)))
assert cold == sp.diag(s,1-s)
assert rho[0,0]+rho[1,1] == a+s
# Ratio of the cubic roots of b and a is exactly two.
warm_energy = (1+7*(a+s)-16*a*(1-s/b))/4
cold_energy = sp.Rational(9,4*4097)*(1+4095*s-256*(4*a)*(s/b)-16*(2*a)*(s/b))
assert warm_energy == 9*s/4 and cold_energy == sp.Rational(9,4*4097)*(1+3963*s)
assert theta*Q(warm_energy) < Q(243,64000)
print("PASS exact permutation maxima, both rational strict margins, and literal signed complex rank-two fixture.")
