#!/usr/bin/env python3
"""Exact bounded replay, Q(i) arithmetic only; no numerical heat subtraction.

Literal unit Kirchhoff graph of pinned Theory section 77. Edge elimination
is performed on its spectral-parameter-dependent interval admittance,
not on a discrete diffusion generator. All writes stay next to this file.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE
ROOT.mkdir(parents=True, exist_ok=True)
PIN = '2fba20d035998416ada971aa25f377d643cbb477'


class Q:
    """Gaussian rationals."""
    def __init__(self, a=0, b=0):
        if isinstance(a, Q):
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = F(a), F(b)
    def __add__(self, z):
        z = Q(z)
        return Q(self.a + z.a, self.b + z.b)
    __radd__ = __add__
    def __neg__(self):
        return Q(-self.a, -self.b)
    def __sub__(self, z):
        return self + -Q(z)
    def __rsub__(self, z):
        return Q(z) + -self
    def __mul__(self, z):
        z = Q(z)
        return Q(self.a*z.a-self.b*z.b, self.a*z.b+self.b*z.a)
    __rmul__ = __mul__
    def __truediv__(self, z):
        z = Q(z)
        norm = z.a*z.a + z.b*z.b
        assert norm
        return self * Q(z.a/norm, -z.b/norm)
    def __eq__(self, z):
        z = Q(z)
        return (self.a, self.b) == (z.a, z.b)
    def __bool__(self):
        return bool(self.a or self.b)
    def conj(self):
        return Q(self.a, -self.b)
    def __pow__(self, n):
        if n < 0:
            return (Q(1)/self)**(-n)
        out = Q(1)
        for _ in range(n):
            out = out*self
        return out
    def serial(self):
        return [str(self.a), str(self.b)]


def zero(n, m=None):
    return [[Q() for _ in range(n if m is None else m)] for _ in range(n)]


def inverse(a):
    n = len(a)
    rows = [[Q(x) for x in row]+[Q(i == j) for j in range(n)]
            for i, row in enumerate(a)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        v = rows[j][j]
        rows[j] = [x/v for x in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                v = rows[i][j]
                rows[i] = [x-v*y for x, y in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


def rank(a):
    a = [[Q(x) for x in row] for row in a]
    i = 0
    for j in range(len(a[0])):
        pivot = next((h for h in range(i, len(a)) if a[h][j]), None)
        if pivot is None:
            continue
        a[i], a[pivot] = a[pivot], a[i]
        v = a[i][j]
        a[i] = [x/v for x in a[i]]
        for h in range(i+1, len(a)):
            v = a[h][j]
            if v:
                a[h] = [x-v*y for x, y in zip(a[h], a[i])]
        i += 1
        if i == len(a):
            break
    return i


def block(a, ii, jj):
    return [[a[i][j] for j in jj] for i in ii]


def add(a, b, sign=1):
    return [[x+sign*y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(a, s):
    return [[s*x for x in row] for row in a]


def matmul(a, b):
    return [[sum((x*y for x, y in zip(row, col)), Q())
             for col in zip(*b)] for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def serial(a):
    return [[x.serial() for x in row] for row in a]


def quadratic(C, v):
    return sum((v[i].conj()*C[i][j]*v[j]
                for i in range(len(v)) for j in range(len(v))), Q())/2


def packet_polarization(C, Z):
    """Exact block algebra after subtracting the known Dirichlet baseline."""
    M = matmul(matmul(Z, C), transpose(Z))
    pI, pJ = M[0][0], M[1][1]
    assert not pI.b and not pJ.b
    pR = (pI+pJ)/2+Q(M[0][1].a)
    pP = (pI+pJ)/2-Q(M[0][1].b)
    recovered = [[pI, Q((pR-(pI+pJ)/2).a, ((pI+pJ)/2-pP).a)],
                 [Q((pR-(pI+pJ)/2).a, -((pI+pJ)/2-pP).a), pJ]]
    assert recovered == M
    assert matmul(matmul(inverse(Z), recovered), inverse(transpose(Z))) == C


def graph(m, tags=0):
    d, D = m+1, m+1+tags
    vertices = [('v', i) for i in range(D+1)]
    vertices += [(letter, i) for i in range(1, D+1) for letter in ('a', 'b')]
    number = {v: i for i, v in enumerate(vertices)}
    edges = []
    for i in range(1, D+1):
        edges += [(('v', i-1), ('b', i), 0),
                  (('b', i), ('v', i), 0),
                  (('v', i-1), ('a', i), int(i <= d)),
                  (('a', i), ('v', i), 0)]
    edges.append((('v', D), ('v', 0), 0))
    edges = [(number[u], number[v], h) for u, v, h in edges]
    B = [number['a', 2], number['v', 2]]
    port = (B[0], B[1], 0)
    assert port in edges
    deg = [0]*len(vertices)
    for u, v, _ in edges:
        deg[u] += 1
        deg[v] += 1
    assert [deg[x] for x in B] == [2, 4]
    assert len(edges) == 4*D+1 and len(vertices) == 3*D+1
    return vertices, edges, deg, B, D


def admittance(n, edges, z, attenuation):
    """Full vertex interval DN divided by k; attenuation=exp(-k)."""
    r = F(attenuation)
    c, s = (1+r*r)/(1-r*r), 2*r/(1-r*r)
    a = zero(n)
    for u, v, h in edges:
        a[u][u] += c
        a[v][v] += c
        a[u][v] -= s*z**(-h)
        a[v][u] -= s*z**h
    return a


def schur(a, B):
    interior = [i for i in range(len(a)) if i not in B]
    return add(block(a, B, B),
               matmul(matmul(block(a, B, interior),
                             inverse(block(a, interior, interior))),
                      block(a, interior, B)), -1)


def fixture(m, tags, z, attenuation):
    vertices, edges, deg, B, D = graph(m, tags)
    assert z**m == 1
    complement = [e for e in edges if e != (B[0], B[1], 0)]
    afull = admittance(len(vertices), edges, z, attenuation)
    acomp = admittance(len(vertices), complement, z, attenuation)
    edge = admittance(2, [(0, 1, 0)], Q(1), attenuation)
    lam = schur(acomp, B)   # true complementary Lambda/k
    C = block(inverse(afull), B, B)  # k times actual endpoint resolvent
    assert C == inverse(add(edge, lam))
    assert inverse(C) == schur(afull, B)
    if attenuation <= F(1, 4):
        # Exact scalar check of the dimension-free high-frequency bound.
        error = -lam[1][0]/Q(F(attenuation)**3)-z**(-1)
        assert error.a**2+error.b**2 <= (128*F(attenuation))**2
    # Independent leading-coefficient calculation from the actual graph.
    A = zero(len(vertices))
    degc = [0]*len(vertices)
    for u, v, h in complement:
        A[u][v] += z**(-h)
        A[v][u] += z**h
        degc[u] += 1
        degc[v] += 1
    interior = [v for v in range(len(vertices)) if v not in B]
    assert A[B[0]][B[1]] == 0
    length2 = sum((A[B[1]][i]*A[i][B[0]]/degc[i]
                   for i in interior), Q())
    length3 = sum((A[B[1]][i]*A[i][j]*A[j][B[0]]/(degc[i]*degc[j])
                   for i in interior for j in interior), Q())
    assert length2 == 0 and length3 == z**(-1)/8
    # Actual vertex-zero eigenfunctions vanishing on the whole port cable.
    dark = {}
    for parity in (1, -1):
        incidence = zero(len(vertices), len(complement))
        for j, (u, v, h) in enumerate(complement):
            incidence[u][j] = 1
            incidence[v][j] = -parity*z**h
        dim = len(complement)-rank(incidence)
        predicted = D-1+int(parity == 1 and z == 1)
        assert dim == predicted
        dark['even' if parity == 1 else 'odd'] = dim
    return lam, C, edge, {
        'm': m, 'tags': tags, 'D': D, 'vertices': len(vertices),
        'edges': len(edges), 'holonomy': z.serial(),
        'exp_minus_k': str(attenuation),
        'boundary_DN_divided_by_k': serial(lam),
        'shortest_complement_path_weight': length3.serial(),
        'invisible_sine_mode_dimensions': dark,
        'cut_glue_resolvent_identity': 'PASS',
        'high_frequency_bound': 'PASS' if attenuation <= F(1, 4) else 'not in range',
    }


def main():
    reports = []
    data = {}
    profile_data = {}
    for m, tags, z, r in [
            (2, 0, Q(1), F(1, 2)), (2, 0, Q(-1), F(1, 2)),
            (4, 0, Q(1), F(1, 2)), (4, 0, Q(-1), F(1, 2)),
            (4, 0, Q(0, 1), F(1, 2)), (4, 0, Q(0, -1), F(1, 2)),
            (2, 9, Q(-1), F(1, 2)),
            (4, 0, Q(0, 1), F(1, 256)),
            (4, 0, Q(0, -1), F(1, 256))]:
        lam, C, edge, report = fixture(m, tags, z, r)
        reports.append(report)
        if m == 4 and r == F(1, 2):
            data[z.a, z.b] = lam, C, edge
        if m == 4 and r == F(1, 256):
            profile_data[z.b] = C
    plus, minus = data[0, 1], data[0, -1]
    assert plus[0] != minus[0]
    assert plus[0] == [[x.conj() for x in row] for row in minus[0]]
    assert plus[0][1][0].b != 0
    l1, c1, edge = data[1, 0]
    lm, cm, _ = data[-1, 0]
    cbar = scale(add(c1, cm), F(1, 2))
    lbar = scale(add(l1, lm), F(1, 2))
    leff = add(inverse(cbar), edge, -1)
    assert leff != lbar
    mismatch = add(leff, lbar, -1)
    # Actual packet endpoint integrals at exp(-k/8)=1/2 factor as scalar*Z.
    q = F(1, 2)
    a, b = q**(-6)-q**5, q**(-3)-q**2
    Z = [[Q(a), Q(b)], [Q(b), Q(a)]]
    assert a > b > 0
    # This is the rational part of W, not a substitute preparation.
    assert a == F(2047, 32) and b == F(31, 4)
    assert a*a-b*b == F(4128705, 1024)
    vp = [Q(a, b), Q(b, a)]
    vm = [v.conj() for v in vp]
    # The omitted common factor is the SAME nonzero exact profile factor.
    assert quadratic(profile_data[1], vp) == quadratic(profile_data[-1], vm)
    assert quadratic(profile_data[1], vp) != quadratic(profile_data[-1], vp)
    packet_polarization(profile_data[1], Z)
    packet_polarization(scale(add(profile_data[1], profile_data[-1]), F(1, 2)), Z)
    proof = HERE/'author/proof.txt'
    report = {
        'status': 'PASS', 'theory_pin': PIN,
        'arithmetic': 'exact fractions in Q(i), no sampled heat kernels',
        'fixtures': reports,
        'unknown_handedness_witness': {
            'm': 4, 'f': 1, 'U': 'i versus -i',
            'DN_10_imaginary_part_divided_by_k': str(plus[0][1][0].b),
            'equality_of_all_heat_probabilities':
                'proved by conjugation in proof.txt, with detector phase reversed',
        },
        'trace_inverse_obstruction': {
            'm': 4, 'f': 2, 'multiplicities': [1, 0, 1, 0],
            'effective_minus_average_DN_divided_by_k': serial(mismatch),
            'nonzero': True,
        },
        'packet_W_rational_factor': serial(Z),
        'packet_W_rational_determinant': str(a*a-b*b),
        'four_packet_polarization_and_compliance_reconstruction': 'PASS',
        'actual_profile_phase_quadratics': {
            'exp_minus_k_over_8': '1/2',
            'conjugate_source_and_reversed_detector': 'identical exactly',
            'conjugate_sources_with_same_detector': 'different exactly',
            'scope': 'common profile scalar retained analytically in proof.txt; comparison cancels it',
        },
        'proof_sha256': hashlib.sha256(proof.read_bytes()).hexdigest() if proof.exists() else None,
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Bounded corroboration. All parameters, tail estimates, physical noise and literature limits require the written proof.',
    }
    (ROOT/'replay.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'fixtures': len(reports),
                      'trace_inverse_nonzero': True,
                      'signed_DN_nonzero': str(plus[0][1][0].b)}))


if __name__ == '__main__':
    main()
