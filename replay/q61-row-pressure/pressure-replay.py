"""Check actual edge-word tilings and return costs at critical width over Q(sqrt(2))."""

import argparse
from itertools import product
import json
from pathlib import Path
import runpy


def check(root):
    field = runpy.run_path(str(root / "replay/q61-width-cap-219/replay.py"))
    operations = runpy.run_path(str(Path(__file__).with_name("replay.py")))
    raw_step = operations["raw_step"]
    K, zero, p = (field[name] for name in ("K", "Z", "S"))
    P, N, J = (field[name] for name in ("P", "N", "J"))
    q, rho = K(1), K(3)
    length = p + q
    radius = length / 2
    matrices = field["matrices"](p, q, radius, p / 4, -q / 4, rho)
    anchor = radius - p
    convergents = [(1, 1), (1, 2)]
    while len(convergents) < 8:
        a, b = convergents[-1]
        old_a, old_b = convergents[-2]
        convergents.append((2 * a + old_a, 2 * b + old_b))

    def block(row, n):
        total_charge = zero
        labels = []
        for index in range(n):
            phase = row[0] - row[1]
            canonical = P if phase < anchor else N
            final = index == n - 1
            label = (N if canonical == P else P) if final else canonical
            labels.append(label)
            after = raw_step(row, matrices[label])
            next_phase = after[0] - after[1]
            shift = p if label == P else -q
            overshoot = phase + shift - next_phase
            if final:
                assert abs(next_phase) == radius
                assert abs(overshoot) == abs(phase - anchor)
            else:
                assert overshoot == zero
            total_charge += abs(overshoot) / 2 - overshoot / 4
            row = raw_step(raw_step(after, matrices[J]), matrices[J])
        return row, labels, total_charge, abs(overshoot)

    replayed = []
    reserve = {}
    for k, denominator in convergents[2:]:
        circular_distance = abs(denominator * p - k * length)
        assert circular_distance < length / denominator
        for sign in (-1, 1):
            start = (sign * radius / 2, -sign * radius / 2)
            end, word, charge, overshoot = block(start, denominator)
            assert overshoot == circular_distance
            assert charge <= 3 * circular_distance / 4
            assert len(word) == denominator
            shifted_mean = ((end[0] + end[1]) - (start[0] + start[1])) / 2
            assert shifted_mean == 6 * denominator + (end[0] - end[1] - sign * radius) / 4 - charge
            reserve[sign, denominator] = (end[0] - end[1], word, charge)
        replayed.append({"denominator": denominator, "distance": circular_distance.data()})

    first, second = (denominator for _, denominator in convergents[4:6])
    words = set()
    for order in product(((first, second), (second, first)), repeat=4):
        phase = radius
        choices = []
        for tile in order:
            for count in tile:
                sign = 1 if phase > zero else -1
                phase, word, _ = reserve[sign, count]
                choices.extend(word)
        assert len(choices) == 4 * (first + second)
        words.add(tuple(choices))
    assert len(words) == 2**4
    return {"returns": replayed, "literal_choices": len(words), "tile_word_length": 3 * (first + second)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--theory", type=Path, default=Path(__file__).resolve().parents[2])
    print(json.dumps(check(parser.parse_args().theory), indent=2))
