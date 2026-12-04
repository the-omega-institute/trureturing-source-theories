"""Rational certificates for the scalar inequalities in proof.txt."""
from fractions import Fraction as F
from math import isqrt


def log_series(y, terms=500):
    z = (y - 1) / (y + 1)
    z_squared = z * z
    power = z
    partial = F(0)
    for j in range(terms):
        partial += 2 * power / (2 * j + 1)
        power *= z_squared
    error = 2 * abs(power) / ((2 * terms + 1) * (1 - z_squared))
    return partial - error, partial + error


def root_bounds(y):
    scale = 10**12
    numerator = isqrt((y * scale**2).numerator // (y * scale**2).denominator)
    return F(numerator, scale), F(numerator + 1, scale)


def log_bounds(lo, hi):
    return log_series(lo, 40)[0], log_series(hi, 40)[1]


a, c, t, lam, b = F(1, 2), F(1, 6), F(1, 100), F(6, 5), F(-99, 100)
u, v = (1 + b) * a, (1 - b) * c
d_lo, d_hi = root_bounds((a - c)**2 + 4*t*t)
log_plus_lo, log_plus_hi = log_bounds((a + c + d_lo)/2, (a + c + d_hi)/2)
log_minus_lo, log_minus_hi = log_bounds((a + c - d_hi)/2, (a + c - d_lo)/2)
mean_lo, mean_hi = (log_plus_lo + log_minus_lo)/2, (log_plus_hi + log_minus_hi)/2
split_lo = (a - c) * (log_plus_lo - log_minus_hi) / (2 * d_hi)
split_hi = (a - c) * (log_plus_hi - log_minus_lo) / (2 * d_lo)
plus_lo, plus_hi = log_bounds(1 + lam*t/v, 1 + lam*t/v)
minus_lo, minus_hi = log_bounds(1 - lam*t/v, 1 - lam*t/v)
loga_lo, loga_hi = log_bounds(a, a)
logc_lo, logc_hi = log_bounds(c, c)
loss_lo = (u * (loga_lo - mean_hi - split_hi)
           + v * (logc_lo - mean_hi + split_lo)
           + (v + lam*t) * plus_lo + (v - lam*t) * minus_lo)
loss_hi = (u * (loga_hi - mean_lo - split_lo)
           + v * (logc_hi - mean_lo + split_hi)
           + (v + lam*t) * plus_hi + (v - lam*t) * minus_hi)
det_lo, det_hi = root_bounds(a*c - t*t)
off_lo = t * (1+b - 2*b*(c+det_lo)/(a+c+2*det_hi))
off_hi = t * (1+b - 2*b*(c+det_hi)/(a+c+2*det_lo))
score_lo, score_hi = 4*(off_lo + lam*t)**2, 4*(off_hi + lam*t)**2
assert F(7054438, 10**10) < loss_lo <= loss_hi < F(7054439, 10**10)
assert F(14971581, 10**10) < score_lo <= score_hi < F(14971582, 10**10)
assert score_lo / loss_hi > F(106, 50)

sqrt3_lo, sqrt3_hi = root_bounds(F(3))
log3_lo, log3_hi = log_series(F(3), 40)
asym_lo = F(4, 3) + 4*(4 - 2*sqrt3_hi)/(6 - 3*log3_lo)
asym_hi = F(4, 3) + 4*(4 - 2*sqrt3_lo)/(6 - 3*log3_hi)
assert F(2126034599, 10**9) < asym_lo <= asym_hi < F(2126034600, 10**9)
assert log_series(F(1993, 7), 1000)[0] > F(28, 5)
assert log_series(F(250, 21), 80)[0] > F(99, 40)
root_cutoff = F(21, 250)
assert 2*(root_cutoff - 1 + F(99, 40))/(1 - root_cutoff)**2 > F(63, 17)

# Machin's formula and alternating arctangent series give pi > 3.14.
pi_lower = 16*(F(1, 5) - F(1, 3*5**3)) - F(4, 239)
assert pi_lower**2 > F(49, 5)

cutoff = F(117, 100)
alpha, beta = F(12, 25), F(21, 50)
constant = F(49, 5)*alpha - F(19, 6)
quadratic_0 = F(49, 5)*beta - 1
quadratic_1 = F(49, 5)*beta - (F(11, 6)*cutoff**2 + F(2, 3)*cutoff - 1)
assert 4*constant*quadratic_0 > F(25, 4)
assert 4*constant*quadratic_1 > F(100, 9)
assert alpha + beta*cutoff**2 > (1 + 2*cutoff)/(2 + cutoff)
print("Verified finite loss and score, asymptotic witness, and upper-bound scalars.")
