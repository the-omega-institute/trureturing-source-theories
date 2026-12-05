"""Exact rational checks for Corollary 140.1; analytic section proof in source."""
from fractions import Fraction as F

r0, r1 = F(49, 25), F(51, 25)
c0, c1 = F(7, 100), F(1, 5)
u0, u1 = F(4, 25), F(41, 50)


def spectrum(r, c, u):
    t = 1 + r**3 + c**3 + (c*u)**3
    return r**3/t, 1/t, (c**3+(c*u)**3)/t, t


# Monotone endpoints of the spectral fractions.
assert spectrum(r0, c1, u1)[0] > F(22, 25)
assert spectrum(r1, c0, u0)[0] < F(179, 200)
assert spectrum(r1, c1, u1)[1] > F(21, 200)
assert spectrum(r0, c0, u0)[1] < F(59, 500)
assert spectrum(r0, c1, u1)[2] < F(3, 2000)
assert spectrum(r1, c1, u1)[3] < F(48, 5)
assert c0*u0 == F(7, 625)
assert (c0*u0)**3/F(48, 5) > F(1, 7000000)
print('PASS root-box spectral fractions and lambda_4 > 1/7000000')

# Every square-root comparison is squared between nonnegative rationals.
assert F(942, 1000)**2 < F(8, 9) < F(943, 1000)**2
assert F(8, 9) < (F(610, 1000)+F(1, 3))**2
x3, x4 = F(307, 10000), F(252, 10000)
assert c1**3/(1+r0**3) < x3*x3
assert (c1*u1)**3/(1+r0**3) < x4*x4
assert F(943, 1000)*x3+x4/3 < F(39, 1000)
assert x3 < F(39, 1000) and x4 < F(39, 1000)
assert F(2743, 1000)**2 < r0**3
assert r1**3 < F(2914, 1000)**2
assert F(2828, 1000)**2 < 8 < F(2829, 1000)**2
assert max(F(2914-2828, 1000), F(2829-2743, 1000)) == F(86, 1000)
assert F(1997, 2000)*(1-F(86, 1000)**2/(9*(1+r0**3))) > F(99, 100)**2
print('PASS simultaneous base ordinate bounds u0* < 39/1000, u1* > 99/100')

# First slope and the three groups of second-ordinate losses.
assert F(3, 2000)/F(21, 200) == F(1, 70)
assert F(200, 21)/(1-F(1, 70))**2 < F(16, 5)**2
assert F(99, 100)-F(39, 1000) > F(37, 50)
assert F(324, 1000)**2 < F(21, 200)
assert (F(324, 1000)-F(39, 1000))/3 == F(95, 1000)
assert F(95, 1000)/F(118, 1000) > F(37, 50)
assert F(59, 500) == F(118, 1000)
assert F(59, 500) < F(344, 1000)**2
assert F(946, 1000)**2 < F(179, 200)
# Derivative of .942 sqrt(v)-.74v is negative on v >= 22/25.
assert F(942, 1000)**2 < (2*F(37, 50))**2*F(22, 25)
assert (F(942, 1000)*F(946, 1000)-F(37, 50)*F(179, 200)
        -F(610, 1000)*F(344, 1000)-F(39, 1000)/3) > 0
print('PASS first slope 16/5 and all three second-slope groups 37/50')

assert 2*F(99, 100)*F(37, 50)-2*F(39, 1000)*F(16, 5) > F(6, 5)
assert F(16, 5)**2+F(37, 50)**2 < 11
assert F(6, 5)-22*F(23, 1000) > 0
assert F(99, 100)-F(37, 50)*F(23, 1000) > 0
z = F(3, 400)
d = F(6, 5)*z-11*z*z
assert d == F(1341, 160000)
assert 0 < d < 1
gap = d-d*d/2-F(9477, 1136000)
assert gap > 0
assert F(3, 2000)+F(3, 400) == F(9, 1000)
print('PASS exact strict warm threshold gap:', gap)
print('PASS s-L < 3/400 and s < 9/1000 conditional on the sourced Theorem 101.1')
print('ALL EXACT MARGINAL CONSTANT CHECKS PASSED')
