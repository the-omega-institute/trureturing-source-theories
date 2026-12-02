from itertools import combinations, permutations, product
from math import comb, factorial


def compose(left, right):
    return tuple(left[image] for image in right)


def inverse(permutation):
    return tuple(sorted(range(len(permutation)), key=permutation.__getitem__))


def moved(permutation):
    return {point for point, image in enumerate(permutation) if point != image}


def subsets(values):
    for size in range(len(values) + 1):
        yield from map(set, combinations(values, size))


def check_triangles():
    count = 0
    for labels in product(permutations(range(3)), repeat=3):
        left, middle, right = labels
        triangle = compose(left, compose(middle, right))
        rotated = compose(middle, compose(right, left))
        reversed_triangle = compose(inverse(right), compose(inverse(middle), inverse(left)))
        assert len(moved(triangle)) == len(moved(rotated))
        assert reversed_triangle == inverse(triangle)
        for point in range(3):
            if sum(point in moved(label) for label in labels) == 1:
                assert point in moved(triangle)
        count += 1
    return count


def check_anchoring_and_compression():
    ambient = tuple(range(7))
    active_alphabet = (1, 4, 6)
    edges = tuple(combinations(range(4), 2))
    triangles = tuple(combinations(range(4), 3))
    chords = tuple(edge for edge in edges if 0 not in edge)
    count = 0
    for labels in product(permutations(active_alphabet), repeat=len(chords)):
        cochain = dict.fromkeys(edges, ambient)
        for edge, label in zip(chords, labels):
            images = dict(zip(active_alphabet, label))
            cochain[edge] = tuple(images.get(point, point) for point in ambient)

        def oriented(i, j):
            if i < j:
                return cochain[i, j]
            return inverse(cochain[j, i])

        def syndrome(edge_labels):
            return [
                len(moved(compose(edge_labels[i, j], compose(
                    edge_labels[j, k], inverse(edge_labels[i, k])
                ))))
                for i, j, k in triangles
            ]

        weights = syndrome(cochain)
        anchored_totals = []
        for root in range(4):
            gauges = [ambient if vertex == root else oriented(root, vertex) for vertex in range(4)]
            anchored = {
                (i, j): compose(gauges[i], compose(cochain[i, j], inverse(gauges[j])))
                for i, j in edges
            }
            assert all(anchored[edge] == ambient for edge in edges if root in edge)
            assert syndrome(anchored) == weights
            total = sum(len(moved(label)) for label in anchored.values())
            anchored_totals.append(total)
            assert total == sum(weight for face, weight in zip(triangles, weights) if root in face)

            active = sorted(set().union(*(moved(label) for label in anchored.values())))
            assert len(active) <= total
            indices = {point: index for index, point in enumerate(active)}
            compressed = {
                edge: tuple(indices[label[x]] for x in active) + tuple(range(len(active), total))
                for edge, label in anchored.items()
            }
            assert syndrome(compressed) == weights
        assert sum(anchored_totals) == 3 * sum(weights)
        count += 1
    return count


def check_incidences():
    vertices = range(4)
    edges = tuple(map(frozenset, combinations(vertices, 2)))
    triangles = tuple(combinations(vertices, 3))
    count = 0
    for support in subsets(edges):
        for faces in subsets(triangles):
            face_counts = [
                sum(frozenset(edge) in support for edge in combinations(face, 2))
                for face in faces
            ]
            incidence = sum(face_counts)
            link_pairs = 0
            for face in faces:
                for vertex in face:
                    left, right = set(face) - {vertex}
                    if (frozenset((vertex, left)) in support
                            and frozenset((vertex, right)) in support):
                        link_pairs += 1
            assert link_pairs == sum(comb(value, 2) for value in face_counts)
            assert face_counts.count(1) == incidence - 2 * link_pairs + 3 * face_counts.count(3)
            count += 1
    return count


def generated_order(generators):
    identity = tuple(range(len(generators[0])))
    seen = {identity}
    pending = [identity]
    while pending:
        element = pending.pop()
        for generator in generators:
            candidate = compose(generator, element)
            if candidate not in seen:
                seen.add(candidate)
                pending.append(candidate)
    return len(seen)


def check_examples():
    for depth in range(1, 7):
        degree = 2 ** depth
        flips = [
            tuple(x ^ (bound // 2) if x < bound else x for x in range(degree))
            for bound in (2 ** (depth - level) for level in range(depth))
        ]
        sizes = [sum(x in moved(flip) for flip in flips) for x in range(degree)]
        assert all(sum(size >= q for size in sizes) == degree // 2 ** (q - 1)
                   for q in range(1, depth + 1))
        assert sum(comb(size, 2) for size in sizes) <= 2 * degree
        if depth <= 3:
            assert generated_order(flips) == 2 ** (degree - 1)

    degree = 7
    colors = [[(0, 1)], [(1, 2), (3, 4), (5, 6)], [(2, 3), (4, 5)]]
    generators = []
    for color in colors:
        label = list(range(degree))
        for i, j in color:
            label[i], label[j] = j, i
        generators.append(tuple(label))
    assert all(sum(x in moved(label) for label in generators) <= 2 for x in range(degree))
    assert generated_order(generators) == factorial(degree)


if __name__ == "__main__":
    print(f"Triangle triples checked: {check_triangles()}")
    print(f"Anchoring and compression cases checked: {check_anchoring_and_compression()}")
    print(f"Support and face set pairs checked: {check_incidences()}")
    check_examples()
    print("Binary flips and transitive sparse examples checked")
