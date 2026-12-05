"""Exact independent arithmetic for the exterior-variance audit; no Lean."""
import itertools
import sympy as S

T = S.Integer(36873)
I = S.I
lam = [S.Integer(n) / T for n in (32768, 4096, 8, 1)]
L = 9 / T
g = 4088 / T
z = 1 / T
s = 10 / T
d = 1 - 2 * L
Q = S.diag(1, 0, 1, 0)
R = 2 * Q - S.eye(4)

def clean(a):
    return a.applyfunc(S.simplify) if isinstance(a, S.MatrixBase) else S.simplify(a)

def ptr_cold(a):
    return S.Matrix(2, 2, lambda c, e: sum(a[2*w+c, 2*w+e] for w in range(2)))

def ptr_warm(a):
    return S.Matrix(2, 2, lambda w, v: sum(a[2*w+c, 2*v+c] for c in range(2)))

def cross(a):
    return a.extract([0, 2], [1, 3])

def hs2(a):
    return clean(S.trace(a.H * a))

def additive_exterior_square(a):
    pairs = list(itertools.combinations(range(4), 2))
    h = S.zeros(6)
    def insert(x, y, col, coeff):
        if x != y:
            p = tuple(sorted((x, y)))
            h[pairs.index(p), col] += coeff if x < y else -coeff
    for col, (x, y) in enumerate(pairs):
        for j in range(4):
            insert(j, y, col, a[j, x])
            insert(x, j, col, a[j, y])
    return clean(h), pairs

bmin = S.sqrt(4087) / T
amin = S.diag(1, 4095, 9, 32768) / T
amin[1, 2] = amin[2, 1] = bmin

v = 1 / S.Integer(36855)
h = S.sqrt(v * (1 - v))
amax = S.diag(1 + 32767*v, 4096 - 4088*v,
             8 + 4088*v, 32768 - 32767*v) / T
amax[0, 3] = amax[3, 0] = 32767*h/T
amax[1, 2] = amax[2, 1] = 4088*h/T
bmax = S.sqrt(36854) / T
common = S.diag(s, 1-s)

for name, a, b, active_pairs in [
    ('minimum', amin, bmin, [(1, 2)]),
    ('maximum', amax, bmax, [(0, 3), (1, 2)]),
]:
    assert clean(a - a.H) == S.zeros(4)
    assert clean(S.trace(a)) == 1
    assert clean(ptr_cold(a) - common) == S.zeros(2)
    # Exact characteristic polynomial certifies the full positive joint spectrum.
    t = S.Symbol('t')
    assert S.Poly(a.charpoly(t).as_expr() - S.prod(t-x for x in lam), t).is_zero
    x = cross(a)
    # Each off-diagonal nonzero occupies its own row and column.
    tn = sum(abs(x[i, j]) for i in range(2) for j in range(2))
    assert clean(tn - b) == 0
    pinch = Q*a*Q + (S.eye(4)-Q)*a*(S.eye(4)-Q)
    assert clean(hs2(a-pinch) - 2*hs2(x)) == 0
    assert clean(a - R*a*R - 2*(a-pinch)) == S.zeros(4)
    # Pairwise Helstrom effect, with fair decisions on inactive coordinates.
    effect = S.eye(4)/2
    for i, j in active_pairs:
        effect[i, j] = effect[j, i] = S.Rational(1, 2)
    success = clean(S.trace(effect*a)/2 + S.trace((S.eye(4)-effect)*(R*a*R))/2)
    assert clean(success - S.Rational(1, 2) - b) == 0
    # Determinant vector e_0 wedge e_2 in an orthonormal exterior basis.
    H, pairs = additive_exterior_square(a)
    psi = S.eye(6)[:, pairs.index((0, 2))]
    assert clean((psi.H*H*psi)[0] - s) == 0
    variance = clean(((H-s*S.eye(6))*psi).norm()**2)
    assert clean(variance - hs2(x)) == 0
    # A complex cold-basis change keeps the actual marginal, not a surrogate.
    O = S.Matrix([[99, 20*I], [20*I, 99]])/101
    U = S.kronecker_product(S.eye(2), O)
    assert clean(O.H*O - S.eye(2)) == S.zeros(2)
    ar = clean(U*a*U.H)
    sigmar = clean(O*common*O.H)
    assert clean(ptr_cold(ar)-sigmar) == S.zeros(2)
    assert clean(ptr_warm(ar)-ptr_warm(a)) == S.zeros(2)
    print(name, 'spectrum exact; positive; true marginal exact; Helstrom exact')
    print('  trace cross norm =', b, 'HS squared =', hs2(x))
    print('  determinant variance =', variance)
    print('  rotated common marginal =', sigmar)

assert clean(hs2(cross(amin)) - z*(g-z)) == 0
assert clean(bmax**2 - z*(d-z)) == 0
assert clean((g-S.sqrt(g*g-4*bmin*bmin))/2-z) == 0
assert 0 < z < S.Rational(3,400) < g/2
assert g > S.Rational(207,2000)

# A tie in the cold marginal is allowed; choose and declare its low line.
tie = S.diag(S.Rational(1,2), S.Rational(1,2), 0, 0)
assert ptr_cold(tie) == S.eye(2)/2
assert hs2(cross(tie)) == 0
assert tie.eigenvals() == {S.Rational(1,2): 2, S.Integer(0): 2}

# Counterexample to dropping the inverse's z<g/2 hypothesis.
end = S.diag(1, 8, 4096, 32768)/T
assert clean(ptr_cold(end)[0,0] - L - g) == 0
assert cross(end) == S.zeros(2)
print('inverse branch counterexample: z=g, b=0, s=1/9; outside the faithful box')
print('cold tie example: spectrum (1/2,1/2,0,0), L=0, g=1/2, z=1/2, cross norm=0')
print('all exact assertions passed')
