"""Exact finite checks for three-mode physical parity reductions."""

from itertools import combinations, product

import sympy as sp


def parity(vertex):
    return bin(vertex).count("1") % 2


def jumps(negative_pairs):
    result = []
    for site in range(3):
        matrix = sp.zeros(8)
        for source in range(8):
            if source & (1 << site):
                count = sum(
                    bool(source & (1 << k))
                    for k in range(site)
                    if (k, site) in negative_pairs
                )
                matrix[source ^ (1 << site), source] = (-1) ** count
        result.append(matrix)
    return result


def compare_switching():
    pairs = set(combinations(range(3), 2))
    occupation_parity = sp.diag(*[(-1) ** parity(vertex) for vertex in range(8)])
    basis = [sp.eye(8)[:, vertex] for vertex in range(8)]
    for bits in product((0, 1), repeat=3):
        negative = {pair for pair, bit in zip(sorted(pairs), bits) if bit}
        target = pairs if len(negative) % 2 else set()
        switches = [False] + [((0, j) in negative) != ((0, j) in target) for j in (1, 2)]
        for i, j in pairs:
            assert ((i, j) in negative) ^ switches[i] ^ switches[j] == ((i, j) in target)
        diagonal_signs = []
        for vertex in range(8):
            count = sum(
                switches[i] and bool(vertex & (1 << i)) and bool(vertex & (1 << j))
                for i, j in pairs
            )
            diagonal_signs.append((-1) ** count)
        gauge = sp.diag(*diagonal_signs)
        for j, (old_jump, target_jump) in enumerate(zip(jumps(negative), jumps(target))):
            toggled = occupation_parity * old_jump if switches[j] else old_jump
            assert gauge * toggled * gauge == target_jump
            for x, y in product(range(8), repeat=2):
                if parity(x) == parity(y):
                    unit = basis[x] * basis[y].H
                    assert toggled.H * unit * toggled == old_jump.H * unit * old_jump
                    assert toggled * unit * toggled.H == old_jump * unit * old_jump.H


def compare_majoranas():
    basis = [sp.eye(8)[:, vertex] for vertex in range(8)]
    annihilators = jumps(set(combinations(range(3), 2)))
    majoranas = [g for jump in annihilators for g in (jump + jump.H, sp.I * (jump.H - jump))]
    particle_hole = majoranas[0] * majoranas[2] * majoranas[4]
    assert particle_hole * particle_hole.conjugate() == -sp.eye(8)
    for g in majoranas:
        assert particle_hole * g.conjugate() == g * particle_hole
    for vertex in range(8):
        assert abs(particle_hole[vertex ^ 7, vertex]) == 1
    # Nonreal normalized vectors test the conjugation in the transition law.
    even = [basis[j] for j in range(8) if parity(j) == 0]
    odd = [basis[j] for j in range(8) if parity(j) == 1]
    even.append(sum((c * v for c, v in zip((1, sp.I, -1, -sp.I), even)), sp.zeros(8, 1)) / 2)
    odd.append(sum((c * v for c, v in zip((sp.I, 1, -sp.I, -1), odd)), sp.zeros(8, 1)) / 2)
    for x, y in product(even, odd):
        weights = sum(
            abs((y.H * actual_jump * x)[0]) ** 2
            for jump in annihilators
            for actual_jump in (jump, jump.H)
        )
        assert sp.simplify(weights + abs((y.H * particle_hole * x.conjugate())[0]) ** 2) == 1


def compare_four_point_moments():
    x, y, z, t = sp.symbols("x y z t")
    values = (x + y + z, x - y - z, -x + y - z, -x - y + z)
    variance = x**2 + y**2 + z**2
    assert sp.expand(sum(value**3 for value in values) / 4 - 6*x*y*z) == 0
    assert sp.expand(
        sum(value**4 for value in values) / 4 - 3*variance**2 + 2*(x**4 + y**4 + z**4)
    ) == 0
    numerator = (6*t-2)*(1-sp.Rational(7, 3)*t**2) + sp.Rational(16, 3)*t**3
    assert sp.expand(numerator - sp.Rational(2, 3)*(1-t)*(13*t**2 + 6*t - 3)) == 0
    root = (4*sp.sqrt(3)-3)/13
    assert sp.simplify(numerator.subs(t, root)) == 0
    assert root < sp.Rational(1, 3)


if __name__ == "__main__":
    compare_switching()
    compare_majoranas()
    compare_four_point_moments()
    print("PASS — all eight signed gauges, physical CAR amplitudes, exact four-point moments")
