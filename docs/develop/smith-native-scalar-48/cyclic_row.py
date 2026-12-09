#!/usr/bin/env python3
"""Replay the eight-query exceptional-row policy on static whole words."""
import argparse
from collections import Counter
from itertools import combinations, product
import json

PATHS = ("X", "Y", "Z", "W", "V")
CAPACITY = (4, 5, 4, 5, 2)


def majority(replies):
    (value, count), = [(v, n) for v, n in Counter(replies).items()
                       if 2 * n > len(replies)]
    return value


def recover(read, modulus, delta):
    first, second = read("X"), read("X")
    if (first, second) != (delta, delta):
        multiplicity = Counter((delta, first, second, read("X")))
        candidate, count = multiplicity.most_common(1)[0]
        if count <= 2:
            for path in ("Y", "Z"):
                observed = read(path)
                if observed != 0:
                    return -observed % modulus if read(path) == observed else 0
            return 0

        if candidate == 0 or 0 not in multiplicity:
            return (candidate + majority([0] + [read("W") for _ in range(4)])) % modulus
        if read("Y") != 0 or read("Z") != 0:
            return (candidate + majority([read("W") for _ in range(3)])) % modulus
        if read("Y") == read("Z") == 0:
            return 0
        return (candidate + read("W")) % modulus

    if read("Z") != 0:
        return (delta + majority([0] + [read("W") for _ in range(4)])) % modulus
    vertical = read("V")
    negative_delta = -delta % modulus
    if vertical != 0:
        values = [read("W") for _ in range(4)]
        if vertical != delta:
            return (delta + majority([0] + values)) % modulus
        counts = Counter(values)
        if counts[negative_delta] >= 2:
            return 0
        return (delta + majority(values)) % modulus

    y_reply = read("Y")
    if y_reply == negative_delta:
        return delta if negative_delta in [read("Y") for _ in range(3)] else 0
    if y_reply != 0:
        return -majority([read("Y") for _ in range(3)]) % modulus

    vertical = read("V")
    if vertical == 0:
        return delta if negative_delta in (read("Y"), read("Y")) else 0
    if vertical == delta:
        return 0 if negative_delta in (read("W"), read("W")) else delta
    return -read("Y") % modulus


def verify(modulus, delta):
    positions = [tuple((path, index) for index in range(count))
                 for path, count in zip(PATHS, CAPACITY)]
    used = {path_positions[0] for path_positions in positions[:4]}
    fresh = [position for group in positions for position in group if position not in used]
    total = max_queries = 0
    for x, y, z in product(range(modulus), repeat=3):
        w, v = (-x-y-z) % modulus, (x+y) % modulus
        discrepancy = sum(bit != wanted for bit, wanted in zip((x, y, z, w), (delta, 0, 0, 0)))
        if discrepancy > 3:
            continue
        symbols = dict(zip(PATHS, (x, y, z, w, v)))
        allowed = {path: tuple(a for a in range(modulus) if a != value)
                   for path, value in symbols.items()}
        for n in range(4-discrepancy):
            for locations in combinations(fresh, n):
                for replies in product(*(allowed[path] for path, _ in locations)):
                    word = dict(zip(locations, replies))
                    cursor = dict.fromkeys(PATHS, 1)
                    cursor["V"] = 0

                    def read(path):
                        index = cursor[path]
                        assert index < CAPACITY[PATHS.index(path)], (modulus, delta, path, word)
                        cursor[path] += 1
                        return word.get((path, index), symbols[path])

                    result = recover(read, modulus, delta)
                    queries = sum(cursor.values()) - 4
                    assert result == (x+w) % modulus, (modulus, delta, symbols, word, result)
                    assert queries <= 8, (modulus, delta, word, queries)
                    max_queries = max(max_queries, queries)
                    total += 1
    return {"modulus": modulus, "syndrome": delta, "worlds": total, "max_queries": max_queries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=9, help="largest replay modulus")
    args = parser.parse_args()
    results = [verify(d, delta) for d in range(2, args.through+1) for delta in range(1, d)]
    print(json.dumps({"results": results, "total": sum(r["worlds"] for r in results)}, indent=2))


if __name__ == "__main__":
    main()
