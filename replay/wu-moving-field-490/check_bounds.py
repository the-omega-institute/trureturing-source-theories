#!/usr/bin/env python3
"""Exact arithmetic for X.490's quantitative corollary and cold product rotation.

Standard library only. The geometric and compactness proofs are in the manuscript.
Run with assertions enabled. No input files or writes.
"""
from fractions import Fraction as F
import json
import sys

if sys.flags.optimize:
    raise SystemExit('Run with assertions enabled (no -O).')

# Independent two-variable rational polynomial arithmetic, variables (R,z).
class P:
    def __init__(self, terms):
        self.d = {k:F(v) for k,v in terms.items() if v}
    @staticmethod
    def of(x):
        return x if isinstance(x,P) else P({(0,0):F(x)})
    def __add__(self,x):
        d=dict(self.d)
        for k,v in P.of(x).d.items():d[k]=d.get(k,F(0))+v
        return P(d)
    __radd__=__add__
    def __neg__(self):return P({k:-v for k,v in self.d.items()})
    def __sub__(self,x):return self+-P.of(x)
    def __rsub__(self,x):return P.of(x)+-self
    def __mul__(self,x):
        d={}
        for k,v in self.d.items():
            for l,w in P.of(x).d.items():
                m=tuple(a+b for a,b in zip(k,l))
                d[m]=d.get(m,F(0))+v*w
        return P(d)
    __rmul__=__mul__
    def __pow__(self,n):
        ans=P.of(1)
        for _ in range(n):ans=ans*self
        return ans

def equal(a,b):assert not (P.of(a)-b).d

R,z=P({(1,0):1}),P({(0,1):1})
# z=sin(theta)^2. Literal Jc has opposite signs in the two warm blocks.
# Each block's squared entries are z(1-z), (1-z)^2, z^2, z(1-z).
# Sum the energy of this cold qubit and subtract its exact relative entropy.
# Multiply by 4(1+R^3)^2(R^2+R+1); this denominator is positive.
energy=9*((1+R**3)*(R-1)**2*(R+1)*z*(1-z)
          +(R**2-1)**2*(R**2+1)*z**2)*(R**2+R+1)
entropy=9*(R**2-1)*(R**3-1)*z*(1+R**3)
expected=9*R*(R**2-1)**2*z**2*(R**2+R+1)
equal(energy-entropy,expected)
# Direct cold Gibbs-distance square: 2 kappa_R^2 z.
# Expand the two diagonal errors +/-kappa_R z and offdiagonal modulus
# kappa_R sqrt(z(1-z)); divide by kappa_R^2.
equal(2*z**2+2*z*(1-z),2*z)

Tmax=(1+F(21,10)**3)*(1+F(1,15**3))
assert Tmax<12
assert F(36873,4096)<10
# (sqrt(8)+4)^2+2^2 = 28+8 sqrt(8) < 64.
assert 8 < F(36,8)**2
# sqrt(2)*8 <= 12, and state-frame error <= 2*8 sqrt(e).
assert 2*8**2 < 12**2
# For 0<=e<=2: 8[(16 sqrt(e))^4+(sqrt(2p))^4]
# <= (16*16^4+32*288)e +64 C02.
linear=16*16**4+32*288
assert linear==1057792 and linear<1100000
cw,cc=F(1,5000),F(4,5)
coherence_denominator=F(12)*2/cw
assert coherence_denominator==120000
assert F(10)*2/F(1,3000)==60000
quartic_denominator=7*10**10
assert F(1100000,quartic_denominator) < cw/12
assert F(64,quartic_denominator) < cc/12
print(json.dumps({
 'status':'PASS', 'arithmetic':'independent Fraction polynomial coefficients and rational comparisons',
 'T_upper_bound':str(Tmax), 'T_less_than':12,
 'coherence_denominator':120000, 'original_odds_coherence_denominator':60000,
 'quartic_intermediate_e_coefficient':linear,
 'quartic_denominator':quartic_denominator,
 'cold_rotation_identity':'9 R (R^2-1)^2 sin(theta)^4 / [4(1+R^3)^2]',
 'cold_rotation_polynomial_identity':True,
 'cold_distance_squared_identity':'2 Tr(d_r^2) [(R^3-1)/(R^3+1)]^2 sin(theta)^2',
 'geometric_and_uniform_tube_proofs':'analytic, in manuscript; not certified by finite arithmetic'
},indent=2,sort_keys=True))
