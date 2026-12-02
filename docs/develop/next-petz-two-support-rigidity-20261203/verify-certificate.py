#!/usr/bin/env python3
"""Independent exact 8x8 verification of the literal rational certificate.

No numerical search, eigensolver, or import of either supplied replay script.
Only stdout is written. Run with the existing SymPy installation.
"""
from itertools import product
from json import loads
from math import comb
from pathlib import Path

from sympy import Matrix, MatrixBase, Rational as Q, diag, eye, kronecker_product, simplify, sqrt, zeros


def eq(a, b):
    if isinstance(a, MatrixBase):
        assert (a-b).applyfunc(simplify).is_zero_matrix
    else:
        assert simplify(a-b) == 0


def cube(a):
    return kronecker_product(a, a, a)


def rational_lower(expr):
    """Rational enclosure using 769 < sqrt(592249) < 770."""
    expr = simplify(expr).expand()
    radical = sqrt(592249)
    a = expr.coeff(radical)
    b = simplify(expr-a*radical)
    assert a.is_Rational and b.is_Rational
    assert 769**2 < 592249 < 770**2
    return b+a*(769 if a >= 0 else 770)


cert = loads(Path(__file__).with_name('three-support-certificate.json').read_text())
den = cert['common_denominator']
masses = [[Q(n, den) for n in row] for row in cert['mass_numerators']]
assert all(sum(row) == 1 and all(v > Q(1, 200) for v in row) for row in masses)

words = list(product((0, 1), repeat=3))
unit = [eye(8)[:, j] for j in range(8)]
ids = [[j for j, w in enumerate(words) if sum(w) == k] for k in range(4)]
qproj = [sum((unit[j]*unit[j].T for j in group), zeros(8)) for group in ids]
dicke = [sum((unit[j] for j in group), zeros(8, 1))/sqrt(len(group)) for group in ids]
pi = [v*v.T for v in dicke]
rproj = [qproj[k]-pi[k] for k in (1, 2)]
orthogonal = pi+rproj
for i, p in enumerate(orthogonal):
    eq(p*p, p)
    eq(p.trace(), 1 if i < 4 else 2)
    for j, q in enumerate(orthogonal):
        if i != j:
            eq(p*q, zeros(8))
eq(sum(orthogonal, zeros(8)), eye(8))
rows = [sum((v*p/(1 if j < 4 else 2) for j, (v, p) in enumerate(zip(row, orthogonal))), zeros(8))
        for row in masses]
parity = cube(diag(1, -1))
for a in rows:
    eq(a.trace(), 1)
    eq(parity*a*parity, a)
# Every eigenvalue is >1/400, including the two rank-two multiplicities.
print('All four literal 8x8 states satisfy A_k > I_8/400.')

f1 = (unit[1]-unit[2])/sqrt(2)
g1 = (unit[5]-unit[6])/sqrt(2)
f2 = (unit[1]+unit[2]-2*unit[4])/sqrt(6)
g2 = (2*unit[3]-unit[5]-unit[6])/sqrt(6)
schur = Matrix.hstack(dicke[0], dicke[2], dicke[1], dicke[3], f1, g1, f2, g2)
eq(schur.T*schur, eye(8))

source_mass = [[1, 0, 0, 0, 0, 0], [0, Q(1, 3), 0, 0, Q(2, 3), 0],
               [0, 0, Q(1, 3), 0, 0, Q(2, 3)], [0, 0, 0, 1, 0, 0]]
source_dist = []
for k, a in enumerate(rows):
    b = qproj[k]/comb(3, k)
    sd = schur.T*(a-b)*schur
    eq(sd, diag(*sd.diagonal()))
    exact_norm = sum(abs(v) for v in sd.diagonal())
    eq(exact_norm, sum(abs(v-w) for v, w in zip(masses[k], source_mass[k])))
    source_dist.append(exact_norm)
bound = max(source_dist)
eq(bound, Q(cert['source_bound']))
eq(bound, Q(115277457, 1000900000))
assert bound < Q(3, 25)
print('Exact four source row distances:', ', '.join(map(str, source_dist)))
print('Uniform source bound:', bound, '< 3/25.')

y = Q(1, 8)
c = sqrt(15)/4
eq(c*c, 1-4*y*y)
supports = [Q(p) for p in cert['supports']]
assert supports == [Q(97, 200), Q(1, 2), Q(103, 200)]
for p, expected_m in zip(supports, [Q(4, 3)-9/(50*sqrt(15)), Q(4, 3), Q(4, 3)+9/(50*sqrt(15))]):
    x = 1-p
    b = (1-2*p)/c
    m = Q(3, 2)*(1-Q(1, 9)-b)
    eq(m, expected_m)
    assert 0 < m < Q(17, 6) and abs(b) < 1
    eq(p, (1-c*(1-2*m/3-Q(1, 9)))/2)
    assert (1-c+c/9)/2 < p < (1+c)/2
    h = Matrix([[x, y], [y, p]])
    delta = h.det()
    eq(delta, c*c*(1-b*b)/4)
    assert delta > 0
    target = cube(h)
    other = cube(diag(1, -1)*h*diag(1, -1))
    eq(other, parity*target*parity)
    target_schur = schur.T*target*schur
    eq(target_schur[:4, 4:], zeros(4))
    eq(target_schur[4:, 4:], diag(delta*h, delta*h))
    e, o, bb = target_schur[:2, :2], target_schur[2:4, 2:4], target_schur[:2, 2:4]
    eq(e, Matrix([[x**3, sqrt(3)*x*y*y], [sqrt(3)*x*y*y, x*p*p+2*p*y*y]]))
    eq(o, Matrix([[x*x*p+2*x*y*y, sqrt(3)*p*y*y], [sqrt(3)*p*y*y, p**3]]))
    eq(bb, Matrix([[sqrt(3)*x*x*y, y**3], [2*x*p*y+y**3, sqrt(3)*p*p*y]]))
    aa, tt = bb.trace(), bb[1, 0]-bb[0, 1]
    polar = Matrix([[aa, -tt], [tt, aa]])/sqrt(aa*aa+tt*tt)
    g = (polar.T*bb).applyfunc(simplify)
    eq(polar.T*polar, eye(2))
    eq(g, g.T)
    assert rational_lower(g[0, 0]) > Q(3, 40)
    assert rational_lower(g.det()) > Q(1, 400)
    probabilities = [comb(3, k)*p**k*x**(3-k) for k in range(4)]
    output = sum((prob*a for prob, a in zip(probabilities, rows)), zeros(8))
    w = [sum(prob*masses[k][j] for k, prob in enumerate(probabilities)) for j in range(6)]
    out_schur = schur.T*output*schur
    eq(out_schur, diag(w[0], w[2], w[1], w[3], w[4]/2, w[5]/2, w[4]/2, w[5]/2))
    zz = diag(w[1], w[3])-o
    eq(diag(w[0], w[2])-e, polar*zz*polar.T)
    # A literal orthogonal 8x8 diagonalization into four sign blocks.
    rotate = diag(polar, eye(2))
    mix = Matrix.vstack(Matrix.hstack(eye(2), eye(2)), Matrix.hstack(eye(2), -eye(2)))/sqrt(2)
    transform = diag(rotate*mix, Matrix([[1, 1], [1, -1]])/sqrt(2),
                     Matrix([[1, 1], [1, -1]])/sqrt(2))
    eq(transform.T*transform, eye(8))
    residual = transform.T*(target_schur-out_schur)*transform
    shift = simplify(w[5]-2*delta*p)
    eq(w[4]-2*delta*x, shift)
    assert abs(shift) < 2*delta*y
    eq(residual, diag(g-zz, -g-zz, delta*y-shift/2, -delta*y-shift/2,
                     delta*y-shift/2, -delta*y-shift/2))
    for sign in (-1, 1):
        positive = g+sign*zz
        assert rational_lower(positive[0, 0]) > Q(1, 20)
        assert rational_lower(positive.det()) > Q(1, 500)
    # The block signs prove both trace norms, with no floating eigenvalues.
    floor = simplify(2*g.trace()+4*delta*y)
    exact_floor = Q(47, 128) if p == Q(1, 2) else (4683+13*sqrt(592249))/40000
    eq(floor, exact_floor)
    assert rational_lower(floor) >= Q(367, 1000) and floor > Q(367, 1000)
    eq(parity*output*parity, output)
    print('p =', p, '; m =', simplify(m), '; det H =', delta,
          '; spin shift =', shift, '; floor =', floor)

# Independent exact evaluation of the scalar reduction and boundary samples.
for p in [Q(79, 100), Q(17, 25)]:
    x, z, yy = 1-p, p, Q(4, 25)
    r2 = x*x+z*z
    delta = x*z-yy
    av, beta = 2*x*z*delta/r2, delta*(x-z)/r2
    gamma = r2-av
    basis = Matrix([[z, x], [-x, z]])/sqrt(r2)
    eq(basis.T*Matrix([[x*x, yy], [yy, z*z]])*basis, Matrix([[av, beta], [beta, gamma]]))
    eq(av*av+beta*beta, delta*delta)
    assert Q(11, 40) < p < Q(4, 5)  # actual N=2 domain at q=3/5
    if p == Q(79, 100):
        assert av+delta <= x*x*(1-gamma) and beta*beta <= av*x*x*gamma
        eq((2*yy/x-1)/r2, Q(55000, 70161))
    else:
        eq(2*yy/x-1, 0)
        eq((1-2*p)/delta, -2/x)
        eq(av+delta+beta*beta/av, Q(9, 68))
        assert Q(9, 68) > x*x
print('Scalar reduction and both rational boundary examples verified.')
print('EXACT_CERTIFICATE_PASSED: attainable N=3 lower bound three; no sharp cap inferred.')
