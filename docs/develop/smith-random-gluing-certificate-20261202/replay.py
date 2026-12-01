#!/usr/bin/env python3
"""Small exact checks for the signed triangle and field arguments in proof.txt."""

from fractions import Fraction
from itertools import combinations, product


def signed_rows(vertices, faces):
    chords = list(combinations(range(1, vertices), 2))
    rows = []
    for i, j, k in faces:
        signed_boundary = {(i, j): 1, (j, k): 1, (i, k): -1}
        rows.append([signed_boundary.get(edge, 0) for edge in chords])
    return chords, rows


def rank_mod(rows, prime):
    matrix = [[entry % prime for entry in row] for row in rows]
    rank = 0
    for column in range(len(matrix[0])):
        pivot = next(
            (i for i in range(rank, len(matrix)) if matrix[i][column]), None
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, prime)
        for i in range(rank + 1, len(matrix)):
            factor = matrix[i][column] * inverse
            matrix[i] = [
                (entry - factor * reference) % prime
                for entry, reference in zip(matrix[i], matrix[rank])
            ]
        rank += 1
    return rank


def determinant(rows):
    matrix = [list(map(Fraction, row)) for row in rows]
    value = Fraction(1)
    for column in range(len(matrix)):
        pivot = next(
            (i for i in range(column, len(matrix)) if matrix[i][column]), None
        )
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            value = -value
        pivot_value = matrix[column][column]
        value *= pivot_value
        for i in range(column + 1, len(matrix)):
            factor = matrix[i][column] / pivot_value
            matrix[i] = [
                entry - factor * reference
                for entry, reference in zip(matrix[i], matrix[column])
            ]
    return value


def verify_informative_faces(prime):
    vertices = 5
    edges = list(combinations(range(vertices), 2))
    faces = list(combinations(range(vertices), 3))
    chords, rows = signed_rows(vertices, faces)
    potentials = [(0,) + tail for tail in product(range(prime), repeat=vertices - 1)]
    gauges = [tuple(p[i] - p[j] for i, j in edges) for p in potentials]
    profiles = []
    for labels in product(range(prime), repeat=len(chords)):
        by_chord = dict(zip(chords, labels))
        actual_labels = tuple(by_chord.get(edge, 0) for edge in edges)
        support = min(
            sum((label + shift) % prime != 0 for label, shift in zip(actual_labels, gauge))
            for gauge in gauges
        )
        bad_faces = 0
        for i, row in enumerate(rows):
            if sum(x * y for x, y in zip(row, labels)) % prime:
                bad_faces |= 1 << i
        bad_count = bin(bad_faces).count("1")
        assert vertices * support <= 3 * bad_count
        assert bad_count <= (vertices - 2) * support
        profiles.append((bad_faces, support))

    for selected in range(1 << len(faces)):
        informative = max_support = kernel_size = 0
        for bad_faces, support in profiles:
            if selected & bad_faces == 0:
                kernel_size += 1
                informative |= bad_faces
                max_support = max(max_support, support)
        dimension = 0
        while kernel_size > 1:
            kernel_size, remainder = divmod(kernel_size, prime)
            assert remainder == 0
            dimension += 1
        actual_rows = [row for i, row in enumerate(rows) if selected & (1 << i)]
        rank = rank_mod(actual_rows, prime) if actual_rows else 0
        assert dimension == len(chords) - rank
        assert selected & informative == 0
        assert 3 * bin(informative).count("1") >= vertices * max(dimension, max_support)
    print(f"F_{prime}, K_5: {len(profiles)} classes and {1 << len(faces)} face sets")


def verify_minor_transfer():
    """A rank-deficient example whose exceptional prime really adds a class."""
    projective_faces = [
        (1, 2, 3), (1, 2, 4), (1, 3, 5), (1, 4, 6), (1, 5, 6),
        (2, 3, 6), (2, 4, 5), (2, 5, 6), (3, 4, 5), (3, 4, 6),
    ]
    for edge in combinations(range(1, 7), 2):
        assert sum(set(edge).issubset(face) for face in projective_faces) == 2

    faces = projective_faces + [(1, i, 7) for i in range(2, 6)]
    faces = [tuple(i - 1 for i in face) for face in faces]
    chords, rows = signed_rows(7, faces)
    isolated_column = chords.index((5, 6))
    assert all(row[isolated_column] == 0 for row in rows)

    pivot_minor = [row[:isolated_column] + row[isolated_column + 1:] for row in rows]
    assert abs(determinant(pivot_minor)) == 2
    assert rank_mod(rows, 2) == len(rows) - 1
    for prime in (3, 5, 7, 11):
        assert rank_mod(rows, prime) == len(rows)
    print("Signed K_7 minor: |det|=2, nullity 1 over Q and odd test primes, 2 over F_2")


def main():
    for prime in (2, 3):
        verify_informative_faces(prime)
    verify_minor_transfer()


if __name__ == "__main__":
    main()
