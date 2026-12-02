#!/usr/bin/env python3
"""Exact replay of the two-coordinate threshold and projection construction."""

import argparse
from dataclasses import dataclass
from fractions import Fraction
from functools import cmp_to_key
from itertools import product
from math import isqrt


ZERO = (0, 0)
ONE = (1, 0)
ALPHA = (-1, 1)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def subtract(a, b):
    return a[0] - b[0], a[1] - b[1]


def times(n, a):
    return n * a[0], n * a[1]


def sign(a):
    p, q = a
    if p >= 0 and q >= 0:
        return int(a != ZERO)
    if p <= 0 and q <= 0:
        return -1
    norm = p * p - 2 * q * q
    return 1 if (p > 0) == (norm > 0) else -1


ORDER = cmp_to_key(lambda a, b: sign(subtract(a, b)))


def phase(n):
    """Unscaled fractional part, with no floating point."""
    return (-isqrt(2 * n * n), n)


def wrap_count(n):
    return isqrt(2 * n * n) - n


def pair_value(a, duration=1):
    return f"({Fraction(a[0], 3 * duration)}, {Fraction(a[1], 3 * duration)})"


def template(shifts=(ZERO, ZERO), box=((ZERO, ONE), (ZERO, ONE)), joint=False):
    """Matrix entries are pairs encoding three times each fee."""
    (lo_x, hi_x), (lo_y, hi_y) = box
    b = (
        (ZERO, hi_x, hi_y),
        (times(-1, lo_x), ZERO, ZERO if joint else ONE),
        (times(-1, lo_y), ONE, ZERO),
    )
    total = add(*shifts)
    diagonal = tuple(subtract(times(3, d), total) for d in (ZERO, *shifts))
    return tuple(
        tuple(add(diagonal[j], times(3, b[i][j])) for j in range(3))
        for i in range(3)
    )


BOX = (ZERO, ONE)
WRAPS = {
    "+": (ALPHA, (ZERO, subtract(ONE, ALPHA))),
    "-": (subtract(ALPHA, ONE), (subtract(ONE, ALPHA), ONE)),
    "undo+": (times(-1, ALPHA), (ALPHA, ONE)),
    "undo-": (subtract(ONE, ALPHA), (ZERO, ALPHA)),
}

MATRICES = {
    "hold": template(),
    "test": template(joint=True),
    "reset": ((ZERO, ZERO, ZERO),) * 3,
}
for axis, coordinate in enumerate(("x", "y")):
    for name, (shift, interval) in WRAPS.items():
        shifts = [ZERO, ZERO]
        box = [BOX, BOX]
        shifts[axis] = shift
        box[axis] = interval
        MATRICES[coordinate + name] = template(shifts, box)

ROTATIONS = ("x+", "x-", "y+", "y-")
BODY = (*ROTATIONS, "hold", "test")
INITIAL = (ZERO,) * 3


def step(scores, matrix):
    return tuple(
        min((add(score, row[j]) for score, row in zip(scores, matrix)), key=ORDER)
        for j in range(len(matrix))
    )


def evaluate(matrices, initial):
    scores = initial
    for matrix in matrices:
        scores = step(scores, matrix)
    return scores


def offline(matrices, dimension, prescribed=None):
    """Brute force all compatible Bob walks and keep each terminal minimum."""
    assert matrices
    starts = range(dimension) if prescribed is None else (prescribed,)
    minima = [None] * dimension
    for start in starts:
        for destinations in product(range(dimension), repeat=len(matrices)):
            total = ZERO
            source = start
            for matrix, target in zip(matrices, destinations):
                total = add(total, matrix[source][target])
                source = target
            if minima[source] is None or sign(subtract(total, minima[source])) < 0:
                minima[source] = total
    return tuple(minima)


def names_score(names, initial=INITIAL):
    return evaluate((MATRICES[name] for name in names), initial)


def coordinates(scores):
    return subtract(scores[1], scores[0]), subtract(scores[2], scores[0])


def centered(x, y):
    baseline = times(-1, add(x, y))
    return baseline, add(baseline, times(3, x)), add(baseline, times(3, y))


def prepare(axis, n):
    return tuple(
        axis + ("-" if wrap_count(j + 1) > wrap_count(j) else "+")
        for j in range(n)
    )


def inverse(forward):
    return tuple(label[0] + "undo" + label[1] for label in reversed(forward))


def period_slots(n, m):
    return (
        (("x+", "x-"),) * n
        + (("y+", "y-"),) * m
        + (("test",),)
        + (("yundo+", "yundo-"),) * m
        + (("xundo+", "xundo-"),) * n
        + (("reset",),)
    )


def period_maximum(n, m, check_offline=False):
    best = None
    words = paths = 0
    slots = period_slots(n, m)
    for names in product(*slots):
        matrices = tuple(MATRICES[name] for name in names)
        scores = evaluate(matrices, INITIAL)
        assert scores == (scores[0],) * 3
        if check_offline:
            assert scores == offline(matrices, 3)
            paths += 3 ** (len(matrices) + 1)
        gain = min(scores, key=ORDER)
        if best is None or sign(subtract(gain, best)) > 0:
            best = gain
        words += 1
    return best, len(slots), words, paths


def check_preparation():
    limit = 16
    checks = 0
    for n, m in product(range(limit + 1), repeat=2):
        forward = prepare("x", n) + prepare("y", m)
        padded = ("hold",) + forward + ("hold",) * (2 * limit - n - m)
        scores = names_score(padded)
        x, y = phase(n), phase(m)
        assert scores == centered(x, y)
        delta = subtract(y, x)
        test = names_score(("test",), scores)
        loss = delta if sign(delta) > 0 else ZERO
        assert test == (scores[0], scores[1], subtract(scores[2], times(3, loss)))
        returned = names_score((*inverse(forward), "reset"), test)
        assert returned == (times(-3, loss),) * 3
        checks += 1

    # Both branches and both actual endpoints at the weak wrap cuts.
    for axis, other in (("x", "y"), ("y", "x")):
        for name, (shift, interval) in WRAPS.items():
            for endpoint in interval:
                values = {axis: endpoint, other: ALPHA}
                start = centered(values["x"], values["y"])
                values[axis] = add(endpoint, shift)
                assert names_score((axis + name,), start) == centered(values["x"], values["y"])
    print(f"Reachable same-horizon preparations, coupled tests and returns: {checks}")


def check_periods():
    games = words = paths = 0
    examples = {}
    for total in range(6):
        for n in range(total + 1):
            m = total - n
            best, duration, word_count, path_count = period_maximum(n, m, total <= 2)
            assert (sign(best) >= 0) == (sign(subtract(phase(n), phase(m))) >= 0)
            assert sign(best) <= 0
            assert sign(add(best, (6 * duration, 0))) >= 0
            examples[n, m] = pair_value(best, duration)
            games += 1
            words += word_count
            paths += path_count
    print(f"Exact periods: {games} games, {words} complete words, {paths} brute-force Bob walks")
    for index in ((0, 1), (1, 1), (1, 2), (2, 1), (3, 2)):
        print(f"  V{index} coefficients = {examples[index]}")


def check_congruences():
    pairs = 0
    for modulus in range(1, 11):
        outcomes = {}
        for n in range(100, 12_000):
            comparison = sign(subtract(phase(n), ALPHA))
            residues = n % modulus, wrap_count(n) % modulus
            outcomes.setdefault(residues, set()).add(comparison)
        assert len(outcomes) == modulus ** 2
        assert all(result == {-1, 1} for result in outcomes.values())
        pairs += len(outcomes)
    print(f"Residue pairs exhibiting both strict outcomes: {pairs}")


@dataclass(frozen=True)
class Edge:
    source: int
    target: int
    matrix: tuple
    projection: int
    label: str


def projected_wing(old, cycle, first_new, groups, tax):
    length = len(cycle)
    phases = range(first_new, first_new + length)

    def lifted(label):
        matrix = MATRICES[label]
        return tuple(
            tuple(add(matrix[i][j], (-3 * tax, 0)) for j in groups)
            for i in groups
        )

    base = old[cycle[0]].source
    entry = Edge(base, phases[1 % length], lifted("reset"), cycle[0], "entry")
    exit_edge = Edge(phases[-1], base, lifted("reset"), cycle[-1], "exit")
    body = tuple(
        Edge(phases[j], phases[(j + 1) % length], lifted(name), original, name)
        for j, original in enumerate(cycle)
        for name in BODY
    )
    return (entry, *body, exit_edge)


def legal_words(edges, start, length):
    if length == 0:
        yield ()
        return
    for edge in edges:
        if edge.source == start:
            for tail in legal_words(edges, edge.target, length - 1):
                yield (edge, *tail)


def check_projection():
    groups = (0, 1, 2, 1)
    dimension = len(groups)
    old = tuple(
        Edge(
            source,
            target,
            tuple(
                tuple((i - 2 * j + index, (i + j + index) % 3 - 1) for j in range(dimension))
                for i in range(dimension)
            ),
            index,
            "old",
        )
        for index, (source, target) in enumerate(((0, 1), (1, 0), (1, 1)))
    )
    cycle = (0, 1)
    wing = projected_wing(old, cycle, first_new=2, groups=groups, tax=6)
    augmented = (*old, *wing)
    vertex_map = (0, 1, 0, 1)
    for edge in wing:
        projected = old[edge.projection]
        assert vertex_map[edge.source] == projected.source
        assert vertex_map[edge.target] == projected.target
        assert all(
            sign(subtract(old_fee, fee)) > 0
            for row, old_row in zip(edge.matrix, projected.matrix)
            for fee, old_fee in zip(row, old_row)
        )

    projection_checks = path_checks = prescribed_checks = 0
    initial = (ZERO,) * dimension
    for horizon in range(1, 5):
        old_optima = []
        for start in range(2):
            old_gains = (
                min(evaluate((e.matrix for e in word), initial), key=ORDER)
                for word in legal_words(old, start, horizon)
            )
            old_optima.append(max(old_gains, key=ORDER))
        new_optima = []
        for start in range(4):
            new_gains = []
            for word in legal_words(augmented, start, horizon):
                matrices = tuple(e.matrix for e in word)
                scores = evaluate(matrices, initial)
                projected = tuple(old[e.projection].matrix for e in word)
                projected_scores = evaluate(projected, initial)
                assert all(sign(subtract(b, a)) >= 0 for a, b in zip(scores, projected_scores))
                if horizon <= 3:
                    assert scores == offline(matrices, dimension)
                    assert projected_scores == offline(projected, dimension)
                    path_checks += 2 * dimension ** (horizon + 1)
                    for bob_start in range(dimension):
                        fixed = offline(matrices, dimension, prescribed=bob_start)
                        fixed_projection = offline(projected, dimension, prescribed=bob_start)
                        assert fixed == evaluate(matrices[1:], matrices[0][bob_start])
                        assert fixed_projection == evaluate(projected[1:], projected[0][bob_start])
                        assert all(sign(subtract(b, a)) >= 0 for a, b in zip(fixed, fixed_projection))
                        prescribed_checks += 1
                    path_checks += 2 * dimension ** (horizon + 1)
                new_gains.append(min(scores, key=ORDER))
                projection_checks += 1
            new_optima.append(max(new_gains, key=ORDER))
        assert new_optima[:2] == old_optima
        assert max(new_optima, key=ORDER) == max(old_optima, key=ORDER)

    entered = step(evaluate((old[0].matrix, old[1].matrix), initial), wing[0].matrix)
    assert len(set(entered)) == 1
    body = {(edge.source, edge.label): edge for edge in wing[1:-1]}
    prepared = 0
    seen = set()
    for n, m in product(range(7), repeat=2):
        phase_id, scores = wing[0].target, entered
        for label in prepare("x", n) + prepare("y", m):
            edge = body[phase_id, label]
            scores, phase_id = step(scores, edge.matrix), edge.target
        assert scores[1] == scores[3]
        assert coordinates(scores) == (times(3, phase(n)), times(3, phase(m)))
        for label in ROTATIONS:
            axis, name = label[0], label[1:]
            shift, (lo, hi) = WRAPS[name]
            value = phase(n if axis == "x" else m)
            if sign(subtract(value, lo)) <= 0 or sign(subtract(hi, value)) <= 0:
                continue
            advance = body[phase_id, label]
            hold = body[advance.target, "hold"]
            assert hold.target == phase_id
            after = evaluate((advance.matrix, hold.matrix), scores)
            x, y = coordinates(scores)
            displacement = times(3, shift)
            expected = (add(x, displacement), y) if axis == "x" else (x, add(y, displacement))
            assert coordinates(after) == expected
            seen.add((phase_id, label))
        prepared += 1
    assert len(seen) == 2 * len(ROTATIONS)
    print(f"Projection: {projection_checks} words, {path_checks} brute-force Bob walks")
    print(f"Projection with Bob start prescribed: {prescribed_checks} word-start pairs")
    print(f"Four-state lift: {prepared} grid states and {len(seen)} closed-walk shift witnesses")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--value", nargs=2, type=int, metavar=("N", "M"))
    options = parser.parse_args()
    if options.value is not None:
        n, m = options.value
        if min(n, m) < 0:
            parser.error("N and M must be nonnegative")
        best, duration, words, _ = period_maximum(n, m)
        print(f"V({n}, {m}) coefficients in (1, sqrt(2)) = {pair_value(best, duration)}")
        print(f"V >= 0: {sign(best) >= 0}")
        print(f"Full reset words evaluated: {words}")
        return
    check_preparation()
    check_periods()
    check_congruences()
    check_projection()
    print("Exact replay passed.")


if __name__ == "__main__":
    main()
