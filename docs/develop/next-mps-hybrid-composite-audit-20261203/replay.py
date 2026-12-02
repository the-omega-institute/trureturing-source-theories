"""Exact arithmetic witnesses for the ordinary proof audit; no builds or network."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import sys

assert sys.version_info >= (3, 12)


@dataclass(frozen=True)
class Q3:
    a: F = F(0)
    b: F = F(0)

    @staticmethod
    def of(x):
        return x if isinstance(x, Q3) else Q3(F(x))

    def __add__(self, other):
        other = self.of(other)
        return Q3(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q3(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.of(other)

    def __rsub__(self, other):
        return self.of(other) + -self

    def __mul__(self, other):
        other = self.of(other)
        return Q3(self.a * other.a + 3 * self.b * other.b,
                  self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.of(other)
        denominator = other.a**2 - 3 * other.b**2
        assert denominator
        return self * Q3(other.a / denominator, -other.b / denominator)

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = Q3(F(1))
        for _ in range(n):
            out *= self
        return out

    def sign(self):
        if not self.b:
            return (self.a > 0) - (self.a < 0)
        if not self.a:
            return (self.b > 0) - (self.b < 0)
        if self.a * self.b > 0:
            return (self.a > 0) - (self.a < 0)
        diff = self.a**2 - 3 * self.b**2
        return ((diff > 0) - (diff < 0)) * (1 if self.a > 0 else -1)


def mm(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(3)), Q3())
             for j in range(3)] for i in range(3)]


def mpow(A, n):
    out = [[Q3(F(i == j)) for j in range(3)] for i in range(3)]
    for _ in range(n):
        out = mm(out, A)
    return out


r, a, b = F(1, 75), F(24, 25), F(79, 75)
umax = 3 * b * r**2 / (4 * a**2)
kappa = b**2 / (2 * a**3 * (1 - umax))
assert umax == F(79, 518400)
assert kappa == F(3900625, 6219852) < F(2, 3)
assert a / (4 * b) == F(18, 79)
assert a / (12 * b) == F(6, 79)
assert F(3, 79) * r**2 == F(1, 148125)
print('Exact constants PASS:', umax, kappa, 'gap witness >', F(1, 148125))

s = Q3(F(0), F(1))
M = [[x / 450 for x in row] for row in [
    [154+s, 148+s, 148-2*s],
    [148-s, 154-s, 148+2*s],
    [Q3(F(148)), Q3(F(148)), Q3(F(154))]]]
N = [[x / 450 for x in row] for row in [
    [154+2*s, Q3(F(148)), 148-2*s],
    [Q3(F(148)), 154-2*s, 148+2*s],
    [148-2*s, 148+2*s, Q3(F(154))]]]
P = [[Q3(F(1, 3)) for _ in range(3)] for _ in range(3)]
Q = [[Q3(F(i == j)) - P[i][j] for j in range(3)] for i in range(3)]
AA = [[1, 1, -2], [-1, -1, 2], [0, 0, 0]]
U = [[s * F(x, 6) for x in row] for row in AA]
V = [[U[j][i] for j in range(3)] for i in range(3)]
for i, j in product(range(3), repeat=2):
    assert M[i][j] == P[i][j] + r * Q[i][j] + r * U[i][j]
    assert N[i][j] == P[i][j] + r * Q[i][j] + r * (U[i][j] + V[i][j])
distance_squared = sum(((M[i][j]-N[i][j])**2
                        for i, j in product(range(3), repeat=2)), Q3())
assert distance_squared == Q3(r**2)
for A in [M, N]:
    assert all(sum(row, Q3()) == Q3(F(1)) for row in A)
    assert all(sum((A[i][j] for i in range(3)), Q3()) == Q3(F(1))
               for j in range(3))
    assert all((A[i][j] - a/3).sign() >= 0 and (b/3 - A[i][j]).sign() >= 0
               for i, j in product(range(3), repeat=2))
print('Actual physical reference pair, entry band, stochasticity, distance PASS')

for ell in range(1, 6):
    Mpower, Npower = mpow(M, ell), mpow(N, ell)
    for i, j in product(range(3), repeat=2):
        assert Mpower[i][j] == P[i][j] + r**ell * (Q[i][j] + ell*U[i][j])
        assert Npower[i][j] == P[i][j] + (2*r)**ell/2 * (Q[i][j]+U[i][j]+V[i][j])
    counts = defaultdict(int)
    direct = [defaultdict(Q3), defaultdict(Q3)]
    for path in product(range(3), repeat=ell+1):
        m = [0]*9
        for t in range(1, ell+1):
            m[3*path[t]+path[t-1]] += 1
        key = (path[-1], path[0], tuple(m))
        counts[key] += 1
        for which, A in enumerate([M, N]):
            weight = Q3(F(1, 3))
            for t in range(1, ell+1):
                weight *= A[path[t]][path[t-1]]
            direct[which][key] += weight
    for which, A in enumerate([M, N]):
        sector = defaultdict(Q3)
        for (i, j, m), multiplicity in counts.items():
            weight = Q3(F(multiplicity, 3))
            for e, exponent in enumerate(m):
                weight *= A[e//3][e%3]**exponent
            assert weight == direct[which][i, j, m]
            sector[i, j] += weight
        Apower = [Mpower, Npower][which]
        assert all(sector[i, j] == Apower[i][j]/3
                   for i, j in product(range(3), repeat=2))
        assert sum(sector.values(), Q3()) == Q3(F(1))
    print(f'ell={ell}: exact path-count multiplicities, both endpoint masses, powers PASS')

M2, N2 = mpow(M, 2), mpow(N, 2)
assert M2[0][0]/3 == Q3(F(1, 9)) + (2+s)/50625
assert N2[0][0]/3 == Q3(F(1, 9)) + 2*(2+s)/50625
R1 = M[0][0]**2 / N[0][0]**2
R3 = M[0][2]*M[2][0] / (N[0][2]*N[2][0])
assert (1-R1).sign() > 0 and (R3-1).sign() > 0
assert 148*(154+s)**2 - (148-2*s)*(154+2*s)**2 == 2364+1872*s
assert (R1*R3-1).sign() > 0
print('Finite ell=2 witness: unequal actual endpoint masses and nonparallel positive vectors PASS')
