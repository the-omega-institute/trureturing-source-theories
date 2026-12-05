#!/usr/bin/env python3
"""Finite exact algebra for the Wu support-leakage append; requires SymPy.

Run: python3 replay.py
This checks identities and fixtures, not continuum inequalities by sampling.
"""

import sympy as sp


def eq(lhs, rhs):
    difference = lhs - rhs
    if isinstance(difference, sp.MatrixBase):
        assert difference.applyfunc(sp.simplify) == sp.zeros(*difference.shape)
    else:
        assert sp.simplify(difference) == 0, difference


I2, I4 = sp.eye(2), sp.eye(4)
e = sp.Matrix([[0, 1], [0, 0]])
Z = sp.diag(1, -1)
jumps = [sp.kronecker_product(e, I2), sp.kronecker_product(Z, e)]
creations = [J.H for J in jumps]
f, v01, v10, g = [I4[:, k] for k in range(4)]

for j in range(2):
    for k in range(2):
        eq(jumps[j] * jumps[k] + jumps[k] * jumps[j], sp.zeros(4))
        eq(jumps[j] * creations[k] + creations[k] * jumps[j],
           I4 if j == k else sp.zeros(4))

s, u1, u2, z = sp.symbols('s u1 u2 z')
columns = sp.Matrix([[s, 0, 0], [u1, s, 0],
                     [u2, 0, s], [z, u2, -u1]])
row_sets = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
minors = [columns.extract(rows, [0, 1, 2]).det() for rows in row_sets]
assert minors == [s**3, -s**2 * u1, -s**2 * u2, s**2 * z]
eq(sum(sp.conjugate(m) * m for m in minors),
   (sp.conjugate(s) * s)**2 * sum(sp.conjugate(x) * x for x in (s, u1, u2, z)))


def projection(*vectors):
    V = sp.Matrix.hstack(*vectors)
    eq(V.H * V, sp.eye(len(vectors)))
    return V * V.H


def leakage(rho, support, operators):
    Q = I4 - support
    return sp.simplify(sum(sp.trace(rho * A.H * Q * A) for A in operators))


psi, chi = (f + v10) / sp.sqrt(2), (v01 - g) / sp.sqrt(2)
support = projection(psi, chi)
eq(leakage(support / 2, support, jumps + creations), sp.Rational(1, 2))
for vector in (psi, chi):
    eq((vector.H * jumps[0].H * (I4 - support) * jumps[0] * vector)[0], sp.Rational(1, 4))
    eq((vector.H * creations[0].H * (I4 - support) * creations[0] * vector)[0], sp.Rational(1, 4))
    for A in (jumps[1], creations[1]):
        eq((I4 - support) * A * vector, sp.zeros(4, 1))

for numerator, denominator, other in [(3, 5, 4), (5, 13, 12), (8, 17, 15)]:
    ss, bb = sp.Rational(numerator, denominator), sp.Rational(other, denominator)
    psi, chi = ss * f + bb * v10, ss * v01 - bb * g
    support = projection(psi, chi)
    rho = (1 - ss**4) * psi * psi.H + ss**4 * chi * chi.H
    eq(leakage(rho, support, creations), ss**4)
    eq((g.H * (I4 - support) * g)[0], ss**2)
    witness = f * v10.H + v10 * f.H
    eq(sp.trace(witness * rho), 2 * (1 - ss**4) * ss * bb)

# A rank-one member of the union can have positive actual-support leakage.
pure = v10 * v10.H
eq(leakage(pure, pure, creations), 1)

# Nonreal one-particle plane and nonreal qubit eigenframe, at p=3.
a1, a2 = sp.Rational(3, 5), 4 * sp.I / 5
u = a1 * v01 + a2 * v10
V = sp.Matrix.hstack(u, g)
eq(V.H * V, I2)
U = sp.Matrix([[3, 4 * sp.I], [4 * sp.I, 3]]) / 5
eq(U.H * U, I2)
tau = U * sp.diag(sp.Rational(27, 35), sp.Rational(8, 35)) * U.H
tau_r = U * sp.diag(3, 2) * U.H / sp.real_root(35, 3)
tau_b = U * sp.diag(9, 4) * U.H / sp.real_root(35, 3)**2
rho, rho_r, rho_b = [V * T * V.H for T in (tau, tau_r, tau_b)]
P1 = sp.diag(0, 1)
weights = [sp.Rational(9, 25), sp.Rational(16, 25)]
eq(V.H * jumps[0] * V, sp.conjugate(a1) * e)
eq(V.H * jumps[1] * V, -sp.conjugate(a2) * e)


def energy(T, Tr, Tb, J, t):
    P = sp.Rational(9, 2)
    X = t**3
    empty = sp.trace(T * J * J.H)
    return sp.simplify(P / (2 * (1 + X)) * (
        1 + (X - 1) * empty
        - t**2 * sp.trace(Tb * J * Tr * J.H)
        - t * sp.trace(Tr * J * Tb * J.H)))


for J, weight, t in zip(jumps, weights, (sp.Integer(2), sp.Integer(3))):
    eq(sp.trace(rho * J * J.H), weight * tau[0, 0])
    eq(sp.trace(rho_b * J * rho_r * J.H),
       weight * sp.trace(tau_b * e * tau_r * e.H))
    eq(sp.trace(rho_r * J * rho_b * J.H),
       weight * sp.trace(tau_r * e * tau_b * e.H))
    eq(energy(rho, rho_r, rho_b, J, t),
       weight * energy(tau, tau_r, tau_b, e, t)
       + (1 - weight) * energy(P1, P1, P1, e, t))

# Entropy appears once in each bracket; Gibbs fields are the actual occupations.
H, beta1, beta2, log1, log2 = sp.symbols('H beta1 beta2 log1 log2')
z = tau[0, 0]
D_physical = -H + beta1 * weights[0] * z + beta2 * weights[1] * z + log1 + log2
D_split = weights[0] * (-H + beta1 * z + log1 + log2) + weights[1] * (-H + beta2 * z + log1 + log2)
eq(D_physical, D_split)

# Bookkeeping identities in the finite-cap and weighted thermal proofs.
X, zz, ell_plus, ell_minus = sp.symbols('X zz ell_plus ell_minus')
eq(1 + (X - 1) * zz - X * (zz - ell_plus) - (1 - zz - ell_minus),
   X * ell_plus + ell_minus)
A, ell, rr, BB, ss = sp.symbols('A ell rr BB ss')
eq(zz - A * (zz - ell) - 2 * rr * A - BB - ss
   - (1 - A) * zz - rr * ss,
   A * ell - 2 * rr * A - BB - (1 + rr) * ss)

print('Exact signed CAR and four exterior minors: PASS')
print('Bidirectional 1/2 saturation at actual rank two: PASS')
print('Sharp rank-two leakage/witness fixtures and rank-one distinction: PASS')
print('Complex invariant-plane directed traces, physical energies and entropy split: PASS')
print('Finite-cap and weighted thermal cancellation identities: PASS')
print('ALL_FINITE_CHECKS_PASSED')
