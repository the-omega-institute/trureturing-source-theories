#!/usr/bin/env python3
"""Exact variable-root Wu orientation certificate. Python 3.12+, stdlib only.
Run: python3.12 -B replay.py. All outputs stay beside this script.
No repository, network, subprocess, floating-point sign tests, or CAS needed.
"""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb
from pathlib import Path
import hashlib
import json
import sys

assert sys.version_info >= (3, 12)
assert __debug__, 'Assertions are certificate checks; do not use -O'
N = 4
ZERO = (0,) * N


class P:
    """Sparse Q[a,b,c,d], later Q[x,u,v,w]."""
    def __init__(self, terms=0):
        if not isinstance(terms, dict):
            terms = {ZERO: F(terms)}
        self.t = {e: F(q) for e, q in terms.items() if q}

    def __add__(self, other):
        out = dict(self.t)
        for e, q in poly(other).t.items():
            out[e] = out.get(e, F(0)) + q
        return P(out)
    __radd__ = __add__

    def __neg__(self):
        return P({e: -q for e, q in self.t.items()})

    def __sub__(self, other):
        return self + -poly(other)

    def __rsub__(self, other):
        return poly(other) + -self

    def __mul__(self, other):
        out = {}
        for e, q in self.t.items():
            for f, r in poly(other).t.items():
                g = tuple(a + b for a, b in zip(e, f))
                out[g] = out.get(g, F(0)) + q * r
        return P(out)
    __rmul__ = __mul__

    def __truediv__(self, other):
        return self * (F(1) / other)

    def __pow__(self, n):
        out = P(1)
        for _ in range(n):
            out = out * self
        return out

    def __eq__(self, other):
        return self.t == poly(other).t

    def degree(self):
        return tuple(max((e[j] for e in self.t), default=0) for j in range(N))

    def at(self, point):
        return sum(q * prodval(x ** k for x, k in zip(point, e))
                   for e, q in self.t.items())

    def encode(self):
        return [[*e, str(q)] for e, q in sorted(self.t.items())]


def prodval(xs):
    out = 1
    for x in xs:
        out *= x
    return out


def poly(q):
    return q if isinstance(q, P) else P(q)


def variable(j):
    return P({tuple(int(i == j) for i in range(N)): F(1)})


a, b, c, d = (variable(j) for j in range(N))
roots = [a, b, c]
perms = list(permutations(range(3)))
verts = [[[roots[q[k]] ** j for k in range(3)] for j in (1, 2, 3)]
         for q in perms]
T = a**3 + b**3 + c**3 + d**3
gw, gc = F(1, 4), F(9, 16388)
fw, fc = F(765, 1456), F(765, 364)


def transition(v):
    r, s, m = v
    W, Q = m[0] + m[1], m[0] + m[2]
    return (gw * (T + 7*W - 4*(s[0]*r[2] + d*s[1])
                  - 2*(r[0]*s[2] + d**2*r[1]))
            + gc * (T + 4095*Q - 256*(s[0]*r[1] + d*s[2])
                    - 16*(r[0]*s[1] + d**2*r[2])) - fw*W - fc*Q)


base = transition(verts[0])


def excess(v):
    return transition(v) - base


def bilinear(v, w):
    r, s, _ = v
    u, v2, _ = w
    return -gw*(4*s[0]*u[2] + 2*r[0]*v2[2]) - gc*(256*s[0]*u[1] + 16*r[0]*v2[1])


def linear(v):
    return transition(v) - bilinear(v, v)


coeff = {}
for i in range(6):
    for j in range(i, 6):
        mid = [[(u+v)/2 for u, v in zip(r, s)] for r, s in zip(verts[i], verts[j])]
        C = excess(verts[i]) if i == j else 2*excess(mid) - (excess(verts[i])+excess(verts[j]))/2
        assert all(sum(e) == 3 for e in C.t)
        coeff[i, j] = C
for i in range(6):
    for j in range(6):
        expected = ((linear(verts[i])+linear(verts[j]))/2
                    + (bilinear(verts[i], verts[j])+bilinear(verts[j], verts[i]))/2 - base)
        assert expected == coeff[min(i, j), max(i, j)]
assert coeff[0, 0] == 0


def divide_wall(f):
    """Exact polynomial division by c-a, with zero remainder asserted."""
    rem, quo = f, P(0)
    while rem.t and rem.degree()[0] > 0:
        n = rem.degree()[0]
        lead = P({(n-1, *e[1:]): -q for e, q in rem.t.items() if e[0] == n})
        quo += lead
        rem -= (c-a)*lead
    assert rem == 0
    assert f == (c-a)*quo
    return quo


quotients = {ij: divide_wall(coeff[ij]) for ij in [(0, 5), (5, 5)]}
BOX = [(F(0), F(1)), (F(159, 10), F(161, 10)),
       (F(19, 10), F(21, 10)), (F(319, 10), F(321, 10))]


def scaled(f):
    out = {}
    for (i, j, k, l), q in f.t.items():
        e = (i, j, i+k, l)  # a=c*x, no division by c-a at the wall
        out[e] = out.get(e, F(0)) + q
    return P(out)


def affine(f):
    vs = [variable(j) for j in range(N)]
    ss = [lo+(hi-lo)*v for v, (lo, hi) in zip(vs, BOX)]
    out = P(0)
    for e, q in f.t.items():
        out += q*prodval(v**k for v, k in zip(ss, e))
    return out


def bernstein(f):
    deg = f.degree()
    rows = []
    for index in product(*(range(n+1) for n in deg)):
        value = sum(q*prodval(F(comb(i, k), comb(n, k))
                             for i, k, n in zip(index, e, deg))
                    for e, q in f.t.items() if all(k <= i for k, i in zip(e, index)))
        rows.append((index, value))
    # Full independent backward expansion, including zeros.
    restored = P(0)
    vs = [variable(j) for j in range(N)]
    for index, value in rows:
        term = P(value)
        for v, i, n in zip(vs, index, deg):
            term *= comb(n, i)*v**i*(1-v)**(n-i)
        restored += term
    assert restored == f
    return deg, rows


records = []
for ij, C in coeff.items():
    if ij == (0, 0):
        continue
    f = quotients.get(ij, C)
    deg, rows = bernstein(affine(scaled(f)))
    minimum = min(q for _, q in rows)
    assert minimum > 0, (ij, minimum)
    records.append({'pair': list(ij), 'divisor': 'c-a' if ij in quotients else '1',
                    'original_power_a_b_c_d': C.encode(),
                    'certified_power_a_b_c_d': f.encode(),
                    'bernstein_degrees_x_u_v_w': list(deg),
                    'bernstein': [[*i, str(q)] for i, q in rows],
                    'minimum': str(minimum), 'backward_reconstruction': True})

qmin = min(F(r['minimum']) for r in records if r['divisor'] == 'c-a')
omin = min(F(r['minimum']) for r in records if r['divisor'] == '1')
assert qmin > 4
assert omin > 4*BOX[2][1]
assert quotients[0, 5] == ((3967*a**2+1055*a*c-401*c**2)/2912
                          + (d-b)*(18*(d+b)+288*(a+c))/4097)
assert quotients[5, 5] == ((1783*(a**2+c**2)+1055*a*c)/1456
                          + (d-b)*(36*(d+b)+576*(a+c))/4097)

certificate = {
    'pins': {'theory': 'ad03bda3835c8b27d00a98179168aa16661c3a12',
             'main': '7c5e52861a4b3a7d4609d7a937570c79ba2581b8',
             'mathlib': '56a005855ea17e0b0958f73ec801ae140b0a1679'},
    'variables': ['x', 'b', 'c', 'd'], 'a': 'c*x',
    'box': [[str(lo), str(hi)] for lo, hi in BOX],
    'permutations': [list(q) for q in perms], 'simplex_degree': 2,
    'C00': '0', 'coefficients': records,
    'uniform_orientation_constant': '4/3',
    'quotient_minimum': str(qmin), 'other_minimum': str(omin),
}


# Gaussian-rational literal signed CAR replay (independent of moment algebra).
class C:
    def __init__(self, r=0, i=0):
        self.r, self.i = F(r), F(i)
    def __add__(self, b):
        b = cx(b)
        return C(self.r+b.r, self.i+b.i)
    __radd__ = __add__
    def __neg__(self):
        return C(-self.r, -self.i)
    def __sub__(self, b):
        return self+-cx(b)
    def __rsub__(self, b):
        return cx(b)+-self
    def __mul__(self, b):
        b = cx(b)
        return C(self.r*b.r-self.i*b.i, self.r*b.i+self.i*b.r)
    __rmul__ = __mul__
    def __truediv__(self, b):
        return self*(F(1)/b)
    def conj(self):
        return C(self.r, -self.i)
    def __eq__(self, b):
        b = cx(b)
        return self.r == b.r and self.i == b.i
    def encode(self):
        return [str(self.r), str(self.i)]


def cx(v):
    return v if isinstance(v, C) else C(v)


def eye():
    return [[C(int(i == j)) for j in range(4)] for i in range(4)]


def zero():
    return [[C() for _ in range(4)] for _ in range(4)]


def diag(v):
    return [[C(v[i] if i == j else 0) for j in range(4)] for i in range(4)]


def adj(A):
    return [[A[j][i].conj() for j in range(4)] for i in range(4)]


def mm(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def add(A, B):
    return [[u+v for u, v in zip(r, s)] for r, s in zip(A, B)]


def scale(A, t):
    return [[u*t for u in r] for r in A]


def tr(A):
    return sum(A[i][i] for i in range(4))


def rot(i, j, x, phase=C(1)):
    co, si = (1-x*x)/(1+x*x), 2*x/(1+x*x)
    out = eye()
    out[i][i] = out[j][j] = C(co)
    out[i][j], out[j][i] = -si*phase.conj(), si*phase
    return out


Jw, Jc = zero(), zero()
Jw[0][2] = Jw[1][3] = C(1)
Jc[0][1], Jc[2][3] = C(1), C(-1)
for J in [Jw, Jc]:
    assert mm(J, J) == zero()
    assert add(mm(J, adj(J)), mm(adj(J), J)) == eye()
assert add(mm(Jw, Jc), mm(Jc, Jw)) == zero()
assert add(mm(Jw, adj(Jc)), mm(adj(Jc), Jw)) == zero()


def mode(Y, J, t):
    Y2, Y3 = mm(Y, Y), mm(mm(Y, Y), Y)
    mass = tr(Y3).r
    occupation = tr(mm(Y3, mm(J, adj(J)))).r
    p = tr(mm(mm(mm(Y2, J), Y), adj(J)))
    q = tr(mm(mm(mm(Y, J), Y2), adj(J)))
    assert p.i == q.i == 0
    return F(9, 4*(1+t**3))*(mass+(t**3-1)*occupation-t**2*p.r-t*q.r)


def field(Y):
    M = mm(mm(Y, Y), Y)
    return -fw*(M[0][0].r+M[1][1].r)-fc*(M[0][0].r+M[2][2].r)


U = mm(mm(rot(0, 1, F(1, 200)), rot(0, 2, F(1, 4))), rot(1, 2, F(1, 200), C(0, 1)))
assert mm(U, adj(U)) == eye()
distance = 3-sum(U[i][i].r**2+U[i][i].i**2 for i in range(3))
assert distance > F(1, 10)
fixture_points = [(F(0), F(16), F(2), F(32)),
                  (F(1), F(16), F(2), F(32)),
                  (F(2), F(16), F(2), F(32)),
                  (F(21, 10), F(159, 10), F(21, 10), F(321, 10)),
                  (F(19, 20), F(161, 10), F(19, 10), F(319, 10))]
for point in fixture_points:
    Y = mm(mm(U, diag(point)), adj(U))
    moments = [[M[i][i].r for i in range(3)] for M in [Y, mm(Y, Y), mm(mm(Y, Y), Y)]]
    m1, m2, m3 = moments
    W, Q = m3[0]+m3[1], m3[0]+m3[2]
    mass, dd = sum(r**3 for r in point), point[3]
    energy = (gw*(mass+7*W-4*(m2[0]*m1[2]+dd*m2[1])-2*(m1[0]*m2[2]+dd**2*m1[1]))
              + gc*(mass+4095*Q-256*(m2[0]*m1[1]+dd*m2[2])-16*(m1[0]*m2[1]+dd**2*m1[2])))
    assert energy == mode(Y, Jw, 2)+mode(Y, Jc, 16)
    Y0 = diag(point)
    assert energy+field(Y)-mode(Y0, Jw, 2)-mode(Y0, Jc, 16)-field(Y0) == (
        transition([[P(v) for v in row] for row in moments])-base).at(point)

# A compact extension with an additional rotation into double occupation.
# Analytic operator-norm estimate is proved in proof.txt, inequalities below exact.
Mmax = F(321, 10)
mass_max = F(3, 2)**3 + F(161, 10)**3 + F(21, 10)**3 + Mmax**3
mass_min = F(319, 10)**3 + F(159, 10)**3 + F(19, 10)**3
L = (4*(7*gw+4095*gc)+8*(6*gw+272*gc)+4*(fw+fc))*Mmax**3/mass_min
# Use L < 40 and epsilon=||V-I|| <= 2|s|.
assert L < 40
compact_floor = F(4, 3)*F(2, 5)*F(1, 4)/mass_max
rotation_radius = F(1, 10**8)
assert distance > F(1, 4)
assert compact_floor > F(1, 1000000)
assert compact_floor-80*rotation_radius > F(1, 1000000)

# Witness is isospectral with Gibbs, so full entropy penalty is exactly rational.
V = rot(0, 3, rotation_radius, C(0, 1))
UU = mm(V, U)
assert mm(UU, adj(UU)) == eye()
Y = mm(mm(UU, diag([1, 16, 2, 32])), adj(UU))
Y3 = mm(mm(Y, Y), Y)
rho = scale(Y3, F(1, 36873))
rho_gibbs = diag([F(1, 36873), F(4096, 36873), F(8, 36873), F(32768, 36873)])
entropy_penalty = -(field(Y)-field(diag([1, 16, 2, 32])))/36873
energy = (mode(Y, Jw, 2)+mode(Y, Jc, 16))/36873
deficit = energy-entropy_penalty
assert deficit > F(1, 1000000)
Jc_unsigned = zero()
Jc_unsigned[0][1] = Jc_unsigned[2][3] = C(1)
signed_cold_difference = (mode(Y, Jc, 16)-mode(Y, Jc_unsigned, 16))/36873
assert signed_cold_difference != 0
assert all(rho[i][j] != 0 for i in range(4) for j in range(i+1, 4))
loop = (rho[0][1]*rho[1][2]*rho[2][0]).i
assert loop != 0
assert rho[0][3] != 0 and any(Y[i][3] != 0 for i in range(3))
witness = {'roots': ['1', '16', '2', '32'], 'rotation_parameter': str(rotation_radius),
           'rotation_phase': 'i', 'unitary': [[v.encode() for v in row] for row in UU],
           'rho': [[v.encode() for v in row] for row in rho],
           'energy': str(energy), 'alpha_full_relative_entropy': str(entropy_penalty),
           'deficit': str(deficit), 'imaginary_triangle_loop': str(loop),
           'all_six_coherences_nonzero': True, 'simplex_frame_distance': str(distance),
           'signed_minus_unsigned_cold_energy': str(signed_cold_difference)}
outdir = Path(__file__).resolve().parent
cert_bytes = (json.dumps(certificate, separators=(',', ':'), sort_keys=True)+'\n').encode()
(outdir/'certificate.json').write_bytes(cert_bytes)
(outdir/'witness.json').write_text(json.dumps(witness, indent=2)+'\n')
result = {'status': 'PASS', 'arithmetic': 'exact rational / Gaussian rational',
          'orientation_polynomials': 21, 'wall_quotients': 2,
          'strict_positive_bernstein_coefficients': sum(len(r['bernstein']) for r in records),
          'quotient_minimum': str(qmin), 'other_minimum': str(omin),
          'all_backward_reconstructions': True, 'all_polarizations': True,
          'literal_signed_CAR_fixtures': len(fixture_points), 'wall_fixtures': 2,
          'rotation_lipschitz_bound': str(L), 'compact_uniform_deficit_floor': '1/1000000',
          'rotation_radius': str(rotation_radius), 'witness_deficit_display_only': float(deficit),
          'certificate_sha256': hashlib.sha256(cert_bytes).hexdigest()}
(outdir/'replay-output.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
