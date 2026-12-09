#!/usr/bin/env python3
"""Exact residue ranks for persistent physical heat-star pole coincidences."""
from fractions import Fraction as Q
from itertools import product
import json


def matrix_rank(rows):
    data = [list(row) for row in rows]
    rank = 0
    for col in range(len(data[0])):
        pivot = next((i for i in range(rank, len(data)) if data[i][col]), None)
        if pivot is None:
            continue
        data[rank], data[pivot] = data[pivot], data[rank]
        row = [a / data[rank][col] for a in data[rank]]
        data[rank] = row
        for i in range(rank + 1, len(data)):
            if data[i][col]:
                scale = data[i][col]
                data[i] = [a - scale * b for a, b in zip(data[i], row)]
        rank += 1
    return rank


def residues(types, exp_minus_z):
    y = exp_minus_z
    coth_z = (1 + y**2) / (1 - y**2)
    coth_2z = (1 + y**4) / (1 - y**4)
    csch_z = 2 * y / (1 - y**2)
    csch_2z = 2 * y**2 / (1 - y**4)
    factors = []
    for k, t in types:
        weight_1, weight_2 = k - t, 2 * t
        assert weight_1 > 0 and weight_2 >= 0
        profile_coth = weight_1 * coth_z + weight_2 * coth_2z
        profile_csch = weight_1 * csch_z + weight_2 * csch_2z
        large, small = -k * coth_z, -t / coth_z
        assert large * small == k * t and large + small == -profile_coth
        assert large < small and profile_csch > 0
        numerator = profile_csch**2
        factors.append({
            large: numerator / (large - small),
            small: numerator / (small - large),
        })

    nonzero_poles = sorted({pole for entry in factors for pole in entry if pole})
    return [[entry.get(pole, Q(0)) for entry in factors] for pole in nonzero_poles]


def main():
    types_cycle = list(product((3, 4), (1, 2)))
    fixtures = {
        "pole_cycle": types_cycle,
        "pole_cycle_with_zero_grounds": types_cycle + [(3, 0), (4, 0)],
    }
    results = []
    for name, types in fixtures.items():
        first = residues(types, Q(1, 2))
        second = residues(types, Q(1, 3))
        rank = matrix_rank(first + second)
        assert rank == len(types)
        results.append({
            "fixture": name,
            "types": types,
            "single_frozen_rank": matrix_rank(first),
            "two_frozen_ranks": rank,
            "used_zero_pole": False,
        })
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
