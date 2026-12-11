#!/usr/bin/env python3
"""Independent exact checks of the enlarged interval's published margins."""
from fractions import Fraction as Q
import json

v = Q(79, 10)
H = lambda t: t**3 + 9*t**2 + 49*t - 144
J = lambda t: 73*t**3 + 72*t**2 - 1688*t - 1152
B4 = lambda t: Q(4097, 8)*(1755-H(t))-8*J(t)-19*H(t)
B30 = lambda t: 1170-Q(9, 10)*H(t)
mu = Q(10049677, 14749200000)
eta = mu/4096
nu = (9-v)*B30(v)/2396745
gamma = Q(3969, 16388)
z = v**4-32*v**2+128
assert B4(v) == Q(11876891, 8000)
assert B30(v) == Q(19539, 10000)
assert (9-v)*B4(v)/2396745 == mu
assert 0 < mu and 0 < eta and 0 < nu
assert 128 < z < 3969
# H', J' positive throughout [4sqrt(2),79/10]: both increasing
# there and already positive at 28/5 < 4sqrt(2).
left = Q(28, 5)
assert left**2 < 32
assert 3*left**2+18*left+49 > 0
assert 219*left**2+144*left-1688 > 0
assert 438*left+144 > 0
# Positive factors 9-v, B4 and B30 all decrease, giving endpoint minima.
# The expanded -8 B4 derivative has positive coefficients on v>0.
assert 8*B4(v) == 7875819-100169*v-42849*v*v-8921*v**3
assert 100169 > 0 and 42849 > 0 and 8921 > 0
assert 128*3969/Q(2097664) == gamma
assert z*(4097-z)-128*3969 == (z-128)*(3969-z)
assert (1+1/Q(9, 10))*9 == 19
assert Q(96, 11) < 9
assert 1+3*Q(8, 9) == Q(11, 3)
# Inherited geometric estimate D_HS^4 <= 1100000 eps +64 C02.
assert eta/Q(1100000) < gamma/64
# The old cold-30 residual is already negative at the exact new witness.
w = Q(118, 15)
assert w < v and 1170-H(w) < 0 < B30(w)
print(json.dumps({'status':'PASS','endpoint':str(v),'warm10_margin':str(mu),
 'warm32_margin':str(eta),'cold30_margin':str(nu),'cold02_margin':str(gamma),
 'coherence_factor_before_g_over_T':str(eta/2),
 'quartic_factor_before_g_over_T':str(eta/Q(1100000)),
 'Z0_endpoint':str(z),'old_certificate_fails_at_new_witness':True},indent=2))
