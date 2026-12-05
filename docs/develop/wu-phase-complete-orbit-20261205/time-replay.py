"""Exact three-mode product threshold endpoint witness."""
from fractions import Fraction as Q
from itertools import combinations, product

import sympy as s

z = Q(1, 8)
prob = {0: Q(3, 7), 1: Q(4, 7)}
D = s.diag(1, -1)
Id = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -s.I], [s.I, 0]])
e = s.Matrix([[0, 1], [0, 0]])


def on_sites(factors):
    return s.kronecker_product(*(factors.get(site, Id) for site in range(3)))


def dissipator(jump, observable):
    projection = jump.H * jump
    return (projection * observable + observable * projection) / 2 - jump.H * observable * jump


edges = tuple(combinations(range(3), 2))
masses = (s.Rational(1, 5), s.Rational(3, 7), s.Rational(2, 5))
verified = 0
for flags in product((False, True), repeat=3):
    negatives = {edge for edge, flag in zip(edges, flags) if flag}
    jumps = [on_sites({site: e, **{j: D for j in range(site) if (j, site) in negatives}})
             for site in range(3)]
    for site in range(3):
        later_sites = [j for j in range(site + 1, 3) if (site, j) in negatives]
        for size in range(len(later_sites) + 1):
            for subset in combinations(later_sites, size):
                for pauli in (X, Y):
                    dressed = on_sites({site: pauli, **{j: D for j in later_sites}})
                    centered = on_sites({j: D - (2 * masses[j] - 1) * Id for j in subset})
                    word = dressed * centered
                    for k, jump in enumerate(jumps):
                        actual = (2 * masses[k] * dissipator(jump, word)
                                  + 2 * (1 - masses[k]) * dissipator(jump.H, word))
                        degree = int(k == site) + 2 * int(k in subset)
                        assert actual == degree * word, (flags, site, subset, k)
                        verified += 1
print(f"PASS {verified} exact local-generator identities for all three-mode sign patterns.")

m = -Q(1, 7)
damping = s.sqrt(z)
later = s.kronecker_product(Id, D, D)
letter = s.kronecker_product(X, D, D)
centered = D - m * Id
summands = (
    m * m * s.eye(8),
    z * m * s.kronecker_product(Id, centered, Id),
    z * m * s.kronecker_product(Id, Id, centered),
    z * z * s.kronecker_product(Id, centered, centered),
)
assert letter * later == s.kronecker_product(X, Id, Id)
propagated = damping * letter * sum(summands, s.zeros(8))
second, fourth = Q(0), Q(0)
for j, k in product((0, 1), repeat=2):
    i = 2*j + k
    amplitude = propagated[i, i + 4]
    if (j, k) == (1, 1):
        assert amplitude == damping * (2*z)**2
    else:
        assert amplitude == 0
    second += prob[j]*prob[k]*Q(amplitude**2)
    fourth += prob[j]*prob[k]*Q(amplitude**4)

B = 6272
assert second == Q(1, B)
assert fourth == Q(49, 16 * B**2)
assert fourth > Q(2, (B - 1)**2 - 2)
assert z*z < Q(1, 3)
a, b, h = s.symbols("a b h", real=True)
assert s.expand(s.trace(s.Matrix([[a, h], [h, b]])**4)
                - (a**4+b**4+4*(a*a+a*b+b*b)*h*h+2*h**4)) == 0
print("PASS actual three-mode Wick propagation, exact Gibbs moments, and strict fourth-order violation.")
print(f"E[V²]={second}, E[V⁴]={fourth}, comparison={Q(2, (B-1)**2-2)}")
