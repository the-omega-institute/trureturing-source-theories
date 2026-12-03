"""Replay the five-edge identity and enumerate the shorter parity classes."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import cos, pi, sqrt


VERTICES = (0, 1, 2)
EDGES = tuple(product(VERTICES, repeat=2))
WORDS = ("111112", "111222", "122222", "123232", "131312", "121212")


def counts(word):
    edges = Counter(zip(word, word[1:]))
    return tuple(edges[edge] for edge in EDGES)


def twice_counts_are_supported(word_length):
    classes = defaultdict(set)
    for word in product(VERTICES, repeat=word_length + 1):
        vector = counts(word)
        parity = tuple(entry % 2 for entry in vector)
        classes[(word[0], word[-1], parity)].add(
            tuple(entry // 2 for entry in vector)
        )
    for (start, end, parity), members in classes.items():
        degree = (word_length - sum(parity)) // 2
        if degree == 0:
            assert len(members) == 1
        if degree == 1 and len(members) > 1:
            assert all(member.index(1) % 4 == 0 for member in members)
        if degree == 2:
            assert word_length == 4 and start == end
            for member in members:
                reduced_edges = [
                    edge for edge, multiplicity in zip(EDGES, member)
                    for _ in range(multiplicity)
                ]
                first, second = reduced_edges
                assert first == second == (start, start) or (
                    first == second[::-1] and first[0] != first[1]
                    and start in first
                )
    return len(classes)


def main():
    r = Fraction(1, 75)
    lower = Fraction(24, 25)
    upper = Fraction(79, 75)
    trace = 1 + 2 * r
    shifted_trace = trace - r
    skew_square = r * r / 12
    square_sum = trace * trace / 3 + r * r / 6
    shift = r * r - skew_square
    beta = (trace * trace - square_sum - 2 * trace * shift / r) / (
        shifted_trace * shifted_trace - skew_square
        - 2 * shifted_trace * shift / r
    )
    alpha = (trace - shifted_trace * beta) / r
    coefficients = (2-alpha-beta, 2-2*beta, 2-alpha-beta, alpha, alpha, beta)
    assert (alpha, beta) == (Fraction(1732267, 67639), Fraction(45736, 67639))
    assert r * alpha + shifted_trace * beta == trace
    assert 2 * alpha * shift + beta * (shifted_trace**2 - skew_square) == (
        trace * trace - square_sum
    )

    def edge_vector(edges):
        return tuple(edges.get(edge, 0) for edge in EDGES)

    base = {(0, 1): 1}
    totals = [
        {**base, (0, 0): 4},
        {**base, (0, 0): 2, (1, 1): 2},
        {**base, (1, 1): 4},
        {**base, (1, 2): 2, (2, 1): 2},
        {**base, (0, 2): 2, (2, 0): 2},
        {(0, 1): 3, (1, 0): 2},
    ]
    for word, total in zip(WORDS, totals):
        path = tuple(int(vertex) - 1 for vertex in word)
        assert len(path) == 6 and path[0] == 0 and path[-1] == 1
        assert counts(path) == edge_vector(total)

    norm_squared = sum(coefficient**2 for coefficient in coefficients)
    derivative = r * r * (2 + 2 * alpha + beta) / 6
    bridge_lower = lower / upper * derivative**2 / norm_squared
    assert bridge_lower > 0
    for contrast in (0, Fraction(1, 163), Fraction(1, 3), Fraction(1, 1)):
        residual = r*r*contrast * (
            (2 + contrast) / 6 + (2*alpha + beta) * (2 - contrast) / 12
        )
        assert (residual > 0) == (contrast > 0)
        for orientation in (-1, 1):
            for angle in (0, 0.17, 0.91, 1.9, 3.3):
                diagonal = [
                    float(trace / 3) + float(r * (1 + contrast) / 3)
                    * cos(angle + vertex * 2 * pi / 3)
                    for vertex in VERTICES
                ]
                skew = orientation * float(r * (1 - contrast)) / (2 * sqrt(3))
                entries = {}
                for source, destination in EDGES:
                    if source == destination:
                        entries[source, destination] = diagonal[source]
                    else:
                        remaining = 3 - source - destination
                        sign = 1 if (destination - source) % 3 == 1 else -1
                        entries[source, destination] = (
                            diagonal[remaining] - float(r) + sign * skew
                        )
                weighted = 0
                for word, coefficient in zip(WORDS, coefficients):
                    path = tuple(int(vertex) - 1 for vertex in word)
                    amplitude = 1.0
                    for edge in zip(path, path[1:]):
                        amplitude *= sqrt(entries[edge])
                    weighted += float(coefficient) * amplitude
                target = sqrt(entries[0, 1]) * float(residual)
                assert abs(weighted - target) < 5e-14

    short_classes = [twice_counts_are_supported(length) for length in range(1, 5)]
    print("Physical path counts and exact rational identities passed.")
    print("Parity classes at lengths 1–4", short_classes)
    print("Conditional squared contrast derivative lower bound", bridge_lower)


if __name__ == "__main__":
    main()
