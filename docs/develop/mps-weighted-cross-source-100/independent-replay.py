"""Reconstruct all actual seven-edge witness vectors, using exact arithmetic."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
EXPECTED_REPLAY = "5df66f23c35265c1ba3c50eea10a7ce4fa4d64e44138544ccc8033ec9f8230ec"
actual_hashes = {"replay.py": sha256((ROOT / "replay.py").read_bytes()).hexdigest()}
assert actual_hashes["replay.py"] == EXPECTED_REPLAY, "Exact companion replay changed"

cells = Counter()
planes = defaultdict(lambda: defaultdict(list))
cell_planes = defaultdict(set)
for path in product(range(3), repeat=8):
    counts = [0] * 9
    loops = [0] * 3
    backbone = [path[0]]
    for source, target in zip(path, path[1:]):
        counts[3 * target + source] += 1
        if source == target:
            loops[source] += 1
        else:
            backbone.append(target)
    start, end = path[0], path[-1]
    cell = (end, start, tuple(n % 2 for n in counts))
    cells[cell] += 1
    if start == end:
        other = [v for v in range(3) if v != start]
        backbones = [(start, *other, end), (start, *other[::-1], end)]
    else:
        middle = 3 - start - end
        backbones = [(start, middle, start, end),
                     (start, end, middle, end)]
    key = remainder = None
    if tuple(backbone) in backbones and sorted(loops) in ([0, 0, 4], [0, 2, 2]):
        key = ("backbone", tuple(backbone))
        remainder = tuple(loops)
    elif (start != end and tuple(backbone) == (start, 3 - start - end, end)
          and sum(loops) == 5 and sum(n % 2 for n in loops) == 1):
        padding = next(v for v in range(3) if loops[v] % 2)
        remainder = tuple(loops[v] - (v == padding) for v in range(3))
        assert sorted(remainder) in ([0, 0, 4], [0, 2, 2])
        key = ("padded", tuple(backbone), padding)
    if key is not None:
        planes[key][remainder].append(path)
        cell_planes[cell].add(key)

assert len(planes) == 36
assert all(len(keys) == 1 for keys in cell_planes.values())
distribution = Counter()
vectors = []
for key, profiles in sorted(planes.items()):
    assert len(profiles) == 6
    # A profile's basis-word average gives coefficient 1/N on every word.
    # The vector v uses twice that average. Build the vectors explicitly.
    u, v = {}, {}
    for profile, words in profiles.items():
        target, numerator = (u, 1) if sorted(profile) == [0, 0, 4] else (v, 2)
        for word in words:
            assert word not in target
            target[word] = F(numerator, len(words))
    assert not (u.keys() & v.keys())
    unorm = sum((coefficient**2 for coefficient in u.values()), F(0))
    vnorm = sum((coefficient**2 for coefficient in v.values()), F(0))
    usum = sum(u.values(), F(0))
    vsum = sum(v.values(), F(0))
    expected = (F(11, 5), F(20, 3)) if key[0] == "backbone" else (F(3), F(12))
    assert (unorm, vnorm) == expected
    assert (usum, vsum) == (3, 6)
    # Explicit exact sum of all entries of uu*/||u||²+vv*/||v||².
    projector_sum = sum((a * b / unorm for a in u.values() for b in u.values()), F(0))
    projector_sum += sum((a * b / vnorm for a in v.values() for b in v.values()), F(0))
    assert projector_sum == usum**2 / unorm + vsum**2 / vnorm
    plane_cells = [cell for cell, keys in cell_planes.items() if key in keys]
    assert len(plane_cells) == 1
    cell = plane_cells[0]
    support = len(u) + len(v)
    distribution[(cells[cell], support, str(unorm), str(vnorm), str(projector_sum))] += 1
    vectors.append({
        "plane": key,
        "endpoint": list(cell[:2]),
        "parity": list(cell[2]),
        "cell_words": cells[cell],
        "support_words": support,
        "norm_squared": [str(unorm), str(vnorm)],
        "vector_sums": [str(usum), str(vsum)],
        "projector_entry_sum": str(projector_sum),
        "profile_multiplicities": [
            {"extra_even_loops": list(profile), "words": len(words)}
            for profile, words in sorted(profiles.items())
        ],
    })

assert {(words, support): count for (words, support, *_), count in distribution.items()} == {
    (21, 14): 6, (23, 14): 12, (19, 6): 12, (15, 6): 6,
}
ratio = max(F(item["projector_entry_sum"]) / item["cell_words"] for item in vectors)
ratio *= F(79, 72)**7
assert ratio == F(556913360598611, 643631001108480) < 1
print(json.dumps({
    "passed": True,
    "theory_pin": "364c86a4a837c3310f64ba1da35d90b0bdace64f",
    "reviewed_sha256": actual_hashes,
    "independent_checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "vertex_words": 3**8,
    "planes": len(planes),
    "at_most_one_plane_per_local_parity_cell": True,
    "cell_distribution": [
        {"cell_words": key[0], "support_words": key[1],
         "norm_squared": list(key[2:4]), "projector_entry_sum": key[4],
         "cells": count}
        for key, count in sorted(distribution.items())
    ],
    "universal_complement_cross_ratio_bound": str(ratio),
    "plane_details": vectors,
}, indent=2))
