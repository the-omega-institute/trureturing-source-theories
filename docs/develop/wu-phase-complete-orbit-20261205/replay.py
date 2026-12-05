"""Exact generator and complex orbit replays for signed-spin matrices."""
from itertools import product

import sympy as s

I = s.I
Id = s.eye(2)
lower = s.Matrix([[0, 1], [0, 0]])
Z = s.diag(1, -1)
P = (lower + lower.H, -I * (lower - lower.H), Z)
pairs = ((0, 1), (0, 2), (1, 2))
odds = (2, 4, 16)
mass = sum(x**3 for x in odds + (3, 0, 5, 1, 6))


def on_site(site, operator, parity=()):
    return s.kronecker_product(*[
        operator if k == site else Z if k in parity else Id for k in range(3)
    ])


def dissipator(jump, state):
    support = jump.H * jump
    return (support * state + state * support) / 2 - jump.H * state * jump


def rates(site):
    t = s.Integer(odds[site])
    return 1 / (1 + t**3), t**3 / (1 + t**3)


def gate(x, y, real, imaginary):
    matrix = s.eye(8)
    matrix[x, x] = matrix[y, y] = real
    matrix[x, y] = matrix[y, x] = I * imaginary
    assert matrix.H * matrix == s.eye(8)
    return matrix


frame = gate(0, 7, s.Rational(3, 5), s.Rational(4, 5))
frame = gate(2, 5, s.Rational(5, 13), s.Rational(12, 13)) * frame
frame = gate(1, 3, s.Rational(4, 5), s.Rational(3, 5)) * frame
roots = (2, 4, 16, 3, 0, 5, 1, 6)
root_powers = [frame * s.diag(*(v**k for v in roots)) * frame.H for k in (1, 2, 3)]
R = root_powers[2].applyfunc(s.expand) / mass
assert s.expand(s.trace(R)) == 1
assert frame.H * frame == s.eye(8)
V = s.Matrix([[1 + 2*I, 2], [-2, 1 - 2*I]]) / 3
assert (V.H * V).applyfunc(s.expand) == Id


def form(j, B, C):
    t = odds[j]
    a, _ = rates(j)
    R13, R23, _ = root_powers
    return s.Rational(9, 4) * a * s.expand(
        t**2 * s.trace(R23 * B * R13 * C.H)
        + t * s.trace(R13 * B * R23 * C.H)
    ) / mass


def verify_generator(negative):
    right = [on_site(j, lower, [k for k in range(j+1, 3) if (j, k) in negative])
             for j in range(3)]
    left = [on_site(j, lower, [k for k in range(j) if (k, j) in negative])
            for j in range(3)]
    bits = list(product((0, 1), repeat=3))
    W = s.diag(*[(-1)**sum(x[i]*x[j] for i, j in negative) for x in bits])
    assert [W * operator * W for operator in right] == left
    local = []
    for j in range(3):
        a, _ = rates(j)
        centered = on_site(j, lower * lower.H - a * Id)
        local.append((s.eye(8), left[j].H, left[j], centered))
    for indices in product(range(4), repeat=3):
        word = local[0][indices[0]] * local[1][indices[1]] * local[2][indices[2]]
        degree = sum((0, 1, 1, 2)[k] for k in indices)
        total = s.zeros(8)
        for j, A in enumerate(right):
            a, b = rates(j)
            total += 2*a*dissipator(A, word) + 2*b*dissipator(A.H, word)
        assert total == degree * word
    return [left, right]


def verify_orbit(jumps, site):
    U = on_site(site, V)
    n = s.Matrix([s.expand(s.trace(p * V.H * Z * V)/2) for p in P])
    assert s.expand(n.dot(n)) == 1
    assert s.expand(s.trace(U*R*U.H*on_site(site, Z))) == s.expand(s.trace(
        R*sum((n[k]*on_site(site, P[k]) for k in range(3)),s.zeros(8))
    ))
    for j, J in enumerate(jumps):
        transformed = (U.H * J * U).applyfunc(s.expand)
        exact = form(j, transformed, transformed)
        if j == site:
            parity = on_site(j, lower+lower.H)*J + J*on_site(j, lower+lower.H)
            axes = [on_site(j,p)*parity for p in P]
            gram = s.Matrix(3, 3, lambda k, l: form(j, axes[k], axes[l]))
            S = gram.applyfunc(s.re)
            Igram = gram.applyfunc(s.im)
            axial = s.Matrix([Igram[1, 2], Igram[2, 0], Igram[0, 1]])
            expected = (s.trace(S)-n.dot(S*n)+2*axial.dot(n))/4
        elif transformed != J:
            # Remove the local Z factor and insert each of the three Pauli axes.
            base = on_site(site, Z) * J
            axes = [on_site(site, p)*base for p in P]
            S = s.Matrix(3, 3, lambda k, l: s.re(form(j, axes[k], axes[l])))
            expected = n.dot(S*n)
        else:
            expected = form(j, J, J)
        assert s.expand(exact - expected) == 0, (site,j,s.expand(exact-expected))


for bits in product((0, 1), repeat=3):
    negative = tuple(edge for edge, flag in zip(pairs, bits) if flag)
    models = verify_generator(negative)
    for jumps in models:
        for i in range(3):
            verify_orbit(jumps, i)
    print(f"PASS signs {bits}: 64 Wick words, both generators, all three physical orbits", flush=True)
