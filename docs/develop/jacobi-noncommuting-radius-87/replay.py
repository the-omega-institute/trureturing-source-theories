#!/usr/bin/env python3
"""Exact rational checks of proof.txt; no physical inverse or CLT simulation."""
from fractions import Fraction as F
from itertools import product


def zeros(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def diag(v):
    a = zeros(len(v))
    for i, x in enumerate(v):
        a[i][i] = x
    return a


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def pairing(a, b):
    return sum(a[i][j]*b[j][i] for i in range(len(a)) for j in range(len(a)))


def kron(a, b):
    return [[a[i][j]*b[k][l] for j in range(len(a)) for l in range(len(b))]
            for i in range(len(a)) for k in range(len(b))]


def inv(a):
    n = len(a)
    aug = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    for j in range(n):
        k = next(k for k in range(j, n) if aug[k][j])
        aug[j], aug[k] = aug[k], aug[j]
        scale = aug[j][j]
        aug[j] = [x/scale for x in aug[j]]
        for k in range(n):
            if k != j:
                scale = aug[k][j]
                aug[k] = [x-scale*y for x, y in zip(aug[k], aug[j])]
    return [row[n:] for row in aug]


def density(q1, q2, h):
    u, v = (1-q1)*(1-q2), q1*q2
    a, b, z = q1*(1-q2), (1-q1)*q2, h*h
    assert 0 <= z < min(u, v)
    out = diag([u-z, a+z, b+z, v-z])
    out[1][2] = out[2][1] = h
    assert trace(out) == 1
    assert (a+z)*(b+z)-z == (u-z)*(v-z)
    return out, (u, v, a, b)


def constants(masses, z):
    u, v, a, b = masses
    direct = 1+z/min(a, b)
    reverse = (u*v+max(a, b)*z)/((u-z)*(v-z))
    return direct, reverse


p = F(2, 5)
h = F(1, 1000)
# Rational odds shifts. No claim that these particular replay tilts are tied,
# or numerically certified inside a given small physical inverse chart.
odds_a, odds_b = F(51, 50), F(101, 100)
q11 = p*odds_a/(1-p+p*odds_a)
q21 = p*odds_b/(1-p+p*odds_b)
q22 = (1-p)*odds_b/(p+(1-p)*odds_b)
rho, _ = density(p, 1-p, F(0))
tau1, _ = density(q11, 1-p, F(0))
tau2, masses = density(q21, q22, h)
tau_minus, masses_minus = density(1-q22, 1-q21, h)
base2, _ = density(q21, q22, F(0))
q2 = [base2[i][i] for i in range(4)]
direct, reverse = constants(masses, h*h)
assert constants(masses_minus, h*h) == (direct, reverse)
assert direct == max(tau2[i][i]/q2[i] for i in range(4))
tau2_inverse = inv(tau2)
assert reverse == max(q2[i]*tau2_inverse[i][i] for i in range(4))
assert reverse >= direct >= 1
permutation = [3, 1, 2, 0]
assert tau_minus == [[tau2[permutation[i]][permutation[j]] for j in range(4)]
                     for i in range(4)]
assert rho == [[rho[permutation[i]][permutation[j]] for j in range(4)]
               for i in range(4)]
assert mul(rho, tau2)[1][2] != mul(tau2, rho)[1][2]
assert mul(tau1, tau2)[1][2] != mul(tau2, tau1)[1][2]
print('PASS: Fock formula, positivity, inverse ratios, binary symmetry, commutators')

# Exact two-copy checks for non-diagonal rank-one and mixed effects.
rho_m = kron(rho, rho)
alts = [kron(tau1, tau1), kron(tau2, tau2)]
base1 = [tau1[i][i] for i in range(4)]
words = list(product(range(4), repeat=2))
ps = [rho_m[i][i] for i in range(16)]
qs = [[q[i]*q[j] for i, j in words] for q in (base1, q2)]
likelihood = [[ps[k]/q[k] for k in range(16)] for q in qs]
gamma = F(1, 64)  # exp(-g), so 2 exp(-g/2)=1/4 exactly.
effects = []
for pattern in ([F(1)]*16, [F((-1)**i*(i+1)) for i in range(16)],
                [F(i % 3-1) for i in range(16)]):
    norm = sum(x*x for x in pattern)
    proj = [[x*y/norm for y in pattern] for x in pattern]
    effects.append(proj)
    effects.append([[F(1, 3)*proj[i][j]+F(1, 5)*(i == j)
                     for j in range(16)] for i in range(16)])
for effect in effects:
    beta = max(pairing(effect, alt) for alt in alts)
    events = [[likelihood[j][k] <= gamma/(beta*rr**2) for k in range(16)]
              for j, rr in enumerate((F(1), reverse))]
    for j, event in enumerate(events):
        y = diag([ps[k]*event[k] for k in range(16)])
        accepted = pairing(effect, y)
        assert accepted**2 <= beta*trace(mul(mul(y, inv(alts[j])), y))
        assert accepted**2 <= gamma
    union_mass = sum(ps[k] for k in range(16) if events[0][k] or events[1][k])
    alpha = 1-pairing(effect, rho_m)
    assert alpha >= union_mass-F(1, 4)
for er in (F(3, 2), F(2), F(5), F(20)):
    accepted = [likelihood[0][k] >= er and
                likelihood[1][k] >= er*direct**2 for k in range(16)]
    effect = diag([F(x) for x in accepted])
    assert all(pairing(effect, alt) <= 1/er for alt in alts)
print('PASS: two-copy direct and collective converse on rational quantum effects')

# Exact radius equation: E replaces exp(eta/sqrt(m)). Isolate its small
# algebraic root by rational bisection rather than floating-point sqrt.
u, v, a, b = masses
e = F(1001, 1000)
coef = e*(u+v)+max(a, b)
def polynomial(z):
    return e*z*z-coef*z+(e-1)*u*v
assert polynomial(F(0)) > 0 > polynomial(min(u, v))
lo, hi = F(0), min(u, v)
for _ in range(90):
    mid = (lo+hi)/2
    if polynomial(mid) > 0:
        lo = mid
    else:
        hi = mid
assert constants(masses, lo)[1] <= e <= constants(masses, hi)[1]
assert hi-lo == min(u, v)/2**90
print('PASS: exact algebraic radius equation and 90-bit rational root enclosure')
print('All replay checks passed. Physical chart and asymptotic claims use proof.txt.')
