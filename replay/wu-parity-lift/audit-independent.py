#!/usr/bin/env python3
"""Independent exact audit fixtures; imports no proposal code."""
from fractions import Fraction as F
from itertools import product
import hashlib
from pathlib import Path


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def plus(*matrices):
    return [[sum(m[i][j] for m in matrices) for j in range(len(matrices[0][0]))]
            for i in range(len(matrices[0]))]


def times(c, m):
    return [[c*x for x in row] for row in m]


def mul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def adj(a):
    return [list(row) for row in zip(*a)]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def tensor(a, b):
    return [[a[i//len(b)][j//len(b[0])]*b[i % len(b)][j % len(b[0])]
             for j in range(len(a[0])*len(b[0]))] for i in range(len(a)*len(b))]


def power(a, n):
    out = identity(len(a))
    for _ in range(n):
        out = mul(out, a)
    return out


I = identity(2)
E = [[F(0), F(1)], [F(0), F(0)]]
X = plus(E, adj(E))
Z = [[F(1), F(0)], [F(0), F(-1)]]


def word(factors):
    out = [[F(1)]]
    for factor in factors:
        out = tensor(out, factor)
    return out


def jumps(n):
    return [word([Z]*j+[E]+[I]*(n-j-1)) for j in range(n)]


def lindblad(a, js, odds):
    out = times(0, a)
    for j, z in zip(js, odds):
        for v, weight in ((j, F(2, 1+z)), (adj(j), F(2*z, 1+z))):
            vv = mul(adj(v), v)
            kv = plus(times(F(1, 2), plus(mul(vv, a), mul(a, vv))),
                      times(-1, mul(mul(adj(v), a), v)))
            out = plus(out, times(weight, kv))
    return out


P = tensor(Z, Z)


def odd(a):
    return times(F(1, 2), plus(a, times(-1, mul(mul(P, a), P))))


def encode(a, q):
    am = odd(a)
    return plus(tensor(plus(a, times(-1, am)), identity(len(q))), tensor(am, q))


# Check the full-algebra generator identity, not just positive fixtures.
js = jumps(2)
extended = jumps(3)
for i, j in product(range(4), repeat=2):
    a = [[F(r == i and c == j) for c in range(4)] for r in range(4)]
    assert lindblad(encode(a, X), extended, [8, 4096, 1]) == encode(
        plus(lindblad(a, js, [8, 4096]), odd(a)), X)
print('PASS: generator intertwining on all 16 real matrix units')

# Exact noninteger exponent s=5/2: rho=R^5/Tr R^5, theta=2/5.
# R is positive definite by strict symmetric diagonal dominance.
R = [[F(i+2) if i == j else F(1, i+j+5) for j in range(4)] for i in range(4)]
kappa = F(25, 6)


def density_energy(root, physical_jumps, qs):
    r5, r3, r2 = power(root, 5), power(root, 3), power(root, 2)
    out = F(0)
    for j, q in zip(physical_jumps, qs):
        jt, z = adj(j), q**5
        pure = z*trace(mul(r5, mul(j, jt)))+trace(mul(r5, mul(jt, j)))
        mixed = q**3*trace(mul(mul(mul(r3, j), r2), jt))
        mixed += q**2*trace(mul(mul(mul(r2, j), r3), jt))
        out += kappa*(pure-mixed)/(2*(1+z)*trace(r5))
    return out


def native_energy(root, physical_jumps, qs, diagonal):
    g = [[F(diagonal[i] if i == j else 0) for j in range(len(root))] for i in range(len(root))]
    gi = [[F(1, diagonal[i]) if i == j else F(0) for j in range(len(root))] for i in range(len(root))]
    physical = mul(mul(gi, power(root, 2)), gi)
    readback = mul(mul(g, lindblad(physical, physical_jumps, [q**5 for q in qs])), g)
    return kappa*trace(mul(power(root, 3), readback))/(4*trace(power(root, 5)))


base = density_energy(R, js, [2, 3])
assert native_energy(R, js, [2, 3], [1, 3, 2, 6]) == base
overlap = trace(mul(mul(mul(power(R, 3), P), power(R, 2)), P))/trace(power(R, 5))
for q, n in ((X, 1), (tensor(X, I), 2), (tensor(I, X), 2)):
    k = 2**n
    encoded_root = encode(R, q)
    all_js = jumps(2+n)
    bf = trace(mul(q, lindblad(q, jumps(n), [1]*n)))
    factor = 2*n-bf/k
    assert factor == (3 if q == tensor(I, X) else 1)
    assert density_energy(encoded_root, all_js[:2], [2, 3]) == base
    total = density_energy(encoded_root, all_js, [2, 3]+[1]*n)
    assert total-base == kappa*factor*(1-overlap)/8 > 0
    assert native_energy(encoded_root, all_js, [2, 3]+[1]*n,
                         [g for g in [1, 3, 2, 6] for _ in range(k)]) == total
print('PASS: s=5/2 native Lindblad normalization, active energy and sharp/strict tax; 3 encodings')

# The product-copy correction uses actual cross-copy CAR prefixes.
r5 = power(R, 5)
pure = sum(kappa*(q**5*trace(mul(r5, mul(j, adj(j))))+
                  trace(mul(r5, mul(adj(j), j))))/
           (2*(1+q**5)*trace(r5)) for j, q in zip(js, [2, 3]))
mixed = pure-base
assert mixed > 0 and 0 < overlap < 1
assert density_energy(tensor(R, R), jumps(4), [2, 3, 2, 3]) == 2*base+(1-overlap)*mixed
print('PASS: equation (19), two active CAR copies at s=5/2')

H = plus(tensor(I, X), times(F(3, 20), tensor(X, I)), times(F(1, 5), tensor(Z, X)))
U = tensor(I, X)
V = plus(times(F(3, 5), tensor(X, I)), times(F(4, 5), tensor(Z, X)))
assert power(U, 2) == power(V, 2) == identity(4)
assert mul(U, V) == mul(V, U)
assert trace(U) == trace(V) == trace(mul(U, V)) == 0
assert H == plus(U, times(F(1, 4), V))
assert mul(mul(P, H), P) == times(-1, H)
assert trace(power(H, 2)) == F(17, 4)
norms = []
for j in js:
    c = plus(mul(H, j), times(-1, mul(j, H)))
    norms.append(trace(mul(adj(c), c)))
assert norms == [F(41, 100), F(217, 50)]
print('PASS: four simple rational spectral projectors, odd parity and both signed commutator norms')

# Enumerate a real Pauli basis (ZX is iY); eigenvalues remain exact rational.
count = 0
for n in (1, 2, 3):
    pp = word([Z]*n)
    odd_eigenvalues = []
    for letters in product((I, X, Z, mul(Z, X)), repeat=n):
        w = word(letters)
        lw = lindblad(w, jumps(n), [1]*n)
        r, c = next((r, c) for r in range(2**n) for c in range(2**n) if w[r][c])
        eigenvalue = lw[r][c]/w[r][c]
        assert lw == times(eigenvalue, w)
        assert eigenvalue >= (0 if w == identity(2**n) else 1)
        if mul(mul(pp, w), pp) == times(-1, w):
            assert eigenvalue <= 2*n-1
            odd_eigenvalues.append(eigenvalue)
        count += 1
    assert max(odd_eigenvalues) == 2*n-1
print(f'PASS: tracial gap and sharp odd upper spectrum on {count} Pauli words, n=1,2,3')
print('All checks exact. Finite fixtures supplement the analytic proof, not its quantifiers.')
