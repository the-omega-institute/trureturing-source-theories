#!/usr/bin/env python3
"""Replay the path counts and rational inequalities in proof.txt."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product


def bridge_profiles(start, end):
    witnesses = defaultdict(lambda: defaultdict(set))
    for interior in product(range(3), repeat=6):
        path = (start, *interior, end)
        backbone = [start]
        loops = [0, 0, 0]
        for source, target in zip(path, path[1:]):
            if source == target:
                loops[source] += 1
            else:
                backbone.append(target)

        if len(set(backbone)) != 3:
            continue
        padding = None
        if len(backbone) == 3:
            odd = [vertex for vertex in range(3) if loops[vertex] % 2]
            if len(odd) != 1:
                continue
            padding = odd[0]
            loops[padding] -= 1
        elif len(backbone) != 4:
            continue

        if sorted(loops) in ([0, 0, 4], [0, 2, 2]):
            witnesses[tuple(backbone), padding][tuple(loops)].add(path)
    return witnesses


def squared_norms(profiles):
    pure = [len(paths) for profile, paths in profiles.items() if 4 in profile]
    mixed = [len(paths) for profile, paths in profiles.items() if 2 in profile]
    assert len(pure) == len(mixed) == 3
    norm_u = sum(Q(1, count) for count in pure)
    norm_v = sum(Q(4, count) for count in mixed)
    return norm_u, norm_v


r = Q(1, 75)
m = Q(8, 25)
trace = 1 + 2 * r
# An exact physical delta=1 transition with the symmetric angular part L_0.
l0 = ((Q(-1, 3), Q(2, 3), Q(-1, 3)),
      (Q(2, 3), Q(-1, 3), Q(-1, 3)),
      (Q(-1, 3), Q(-1, 3), Q(2, 3)))
matrix = [[Q(1, 3) + r * (int(i == j) - Q(1, 3) + l0[i][j])
           for j in range(3)] for i in range(3)]
p_star = trace**4 * (Q(90, 133) * m**3 + Q(2, 15) * m**2)
assert p_star == Q(224336663936, 5635986328125)

for start in range(3):
    weighted_success = 0
    for end in range(3):
        witnesses = bridge_profiles(start, end)
        assert sum(padding is None for _, padding in witnesses) == 2
        assert sum(padding is not None for _, padding in witnesses) == (
            0 if start == end else 3
        )
        used = set()
        sector_success = 0
        for (backbone, padding), profiles in witnesses.items():
            norms = squared_norms(profiles)
            assert norms == ((Q(11, 5), Q(20, 3)) if padding is None else (3, 12))
            for paths in profiles.values():
                assert not (used & paths)
                used.update(paths)
            path_weight = Q(1)
            for source, target in zip(backbone, backbone[1:]):
                path_weight *= matrix[target][source]
            if padding is not None:
                path_weight *= matrix[padding][padding]
            sector_success += trace**4 * path_weight / sum(norms)
        assert len(used) == (28 if start == end else 46)
        sector_bound = trace**4 * Q(30, 133) * m**3
        if start != end:
            sector_bound += trace**4 * Q(1, 15) * m**2
        assert sector_success >= sector_bound
        weighted_success += sector_success
    assert weighted_success >= p_star

a, b = Q(24, 25), Q(79, 75)
deficit = b * r**2 / (8 * a**2)
pair_upper = 2 * deficit / (1 - deficit)
assert pair_upper == Q(158, 3110321)
fraction = Q(1, 29)
u = Q(1, 7)
log_upper = u - u**2 / 2 + u**3 / 3
tail_lower = p_star / 8 - fraction * log_upper
assert 0 < fraction < p_star
assert log_upper == Q(275, 2058)
assert tail_lower == Q(41237118964723, 112122312011718750)
assert tail_lower > Q(73, 200000) > 7 * pair_upper
assert fraction / Q(1, 2000) > 68

for h in (Q(1, 2), Q(1)):
    c_null = Q(1, 3) + r**2 / (6 * trace**2)
    c_alt = Q(1, 3) + r**2 * (1 + h)**2 / (6 * trace**2)
    assert 0 < c_null < c_alt < 1
    for norm_u, norm_v in ((Q(11, 5), Q(20, 3)), (Q(3), Q(12))):
        norm_null = norm_u * (1 - c_null)**2 + norm_v * c_null**2
        norm_alt = norm_u * (1 - c_alt)**2 + norm_v * c_alt**2
        dot = norm_u * (1 - c_null) * (1 - c_alt) + norm_v * c_null * c_alt
        angle_squared = dot**2 / (norm_null * norm_alt)
        assert 0 < angle_squared < 1
        assert 1 - angle_squared == (
            norm_u * norm_v * (c_alt - c_null)**2 / (norm_null * norm_alt)
        )

print("All nine path sectors, physical witness weights, plane angles, and rational thresholds passed.")
