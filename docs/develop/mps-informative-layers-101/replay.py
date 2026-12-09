"""Exact local physical witnesses and the new all-layer gain certificate.

Run: python3 -B replay.py
Standard library only; reads no repository and creates no files.
The all-length operator inequalities are proved in proof.txt.
"""
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
import json

PIN = "7ddd49227ef09d8535a87951d03653f2850b3be1"


def decimal_string(x, digits=40):
    with localcontext() as ctx:
        ctx.prec = digits
        return str(Decimal(x.numerator) / Decimal(x.denominator))


def minus_log_one_minus_bounds(x, terms):
    """Rational bounds from sum x^k/k, 0<=x<1."""
    assert 0 <= x < 1
    lo = sum((x**k / k for k in range(1, terms + 1)), F(0))
    hi = lo + x**(terms + 1) / ((terms + 1) * (1 - x))
    return lo, hi


# Reconstruct actual physical profile-average vectors, not just their norms.
cells = Counter()
planes = defaultdict(lambda: defaultdict(list))
cell_planes = defaultdict(set)
for path in product(range(3), repeat=8):
    counts, loops = [0] * 9, [0] * 3
    backbone = [path[0]]
    for source, target in zip(path, path[1:]):
        counts[3 * target + source] += 1  # edge (i,j) is j -> i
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

assert sum(cells.values()) == 3**8
assert len(planes) == 36
assert all(len(keys) == 1 for keys in cell_planes.values())
distribution = Counter()
max_projector_ratio = F(0)
all_support = set()
for key, profiles in sorted(planes.items()):
    assert len(profiles) == 6
    u, v = {}, {}
    for profile, words in profiles.items():
        target, numerator = (u, 1) if sorted(profile) == [0, 0, 4] else (v, 2)
        for word in words:
            assert word not in target
            target[word] = F(numerator, len(words))
    assert not (u.keys() & v.keys())
    support = set(u) | set(v)
    assert not (all_support & support)
    all_support.update(support)
    S = sum((a * a for a in u.values()), F(0))
    V = sum((a * a for a in v.values()), F(0))
    expected = (F(11, 5), F(20, 3)) if key[0] == "backbone" else (F(3), F(12))
    assert (S, V) == expected
    assert (sum(u.values(), F(0)), sum(v.values(), F(0))) == (3, 6)
    projector_sum = sum((a * b / S for a in u.values() for b in u.values()), F(0))
    projector_sum += sum((a * b / V for a in v.values() for b in v.values()), F(0))
    assert projector_sum == 9 / S + 36 / V
    plane_cells = [cell for cell, keys in cell_planes.items() if key in keys]
    assert len(plane_cells) == 1
    cell = plane_cells[0]
    distribution[(cells[cell], len(support), str(S), str(V), str(projector_sum))] += 1
    max_projector_ratio = max(max_projector_ratio, projector_sum / cells[cell])
assert {(words, support): count for (words, support, *_), count in distribution.items()} == {
    (21, 14): 6, (23, 14): 12, (19, 6): 12, (15, 6): 6,
}
complement_ratio = max_projector_ratio * F(79, 72)**7
assert complement_ratio == F(556913360598611, 643631001108480) < 1

# Actual source constants and the h=1 line angles.
r, a, b, L = F(1, 75), F(24, 25), F(79, 75), F(77, 75)
m = a / 3
eps = 5 * r**2 / (8 * m)
assert eps == F(1, 2880)
cx = (a - 2 * eps) / (a - eps)
assert cx == F(13814, 13819)
p_inf = L**4 * (F(90, 133) * m**3 + F(2, 15) * m**2)
assert p_inf == F(224336663936, 5635986328125)
p = cx * p_inf
assert p == F(3098986675611904, 77883695068359375)
C0 = F(1, 3) + r**2 / (6 * L**2)
C1 = F(1, 3) + 4 * r**2 / (6 * L**2)
deficits = []
for S, V in [(F(11, 5), F(20, 3)), (F(3), F(12))]:
    assert C0 > S / (S + V) and C1 > S / (S + V)
    deficit = S * V * (C1 - C0)**2 / (
        ((1 - C0)**2 * S + C0**2 * V)
        * ((1 - C1)**2 * S + C1**2 * V))
    deficits.append(deficit)
assert deficits == [F(7891499, 223466851793111), F(35153041, 976590160348405)]
beta = min(deficits)

# First saved checkpoint, all exact.
t_first = F(19891, 500000)
eta_first = t_first * beta / 14
eta_old_published = F(1989, 50000) * beta / 14
entropy_margin = (p - t_first)**2 / (14 * p * (1 - p)) - eta_first
assert 0 < t_first < p < F(1, 2)
assert entropy_margin == F(
    199307859995847165518681572409494511330205783,
    11600952338264995782667244832527258180388461797376000000) > 0
assert eta_first == F(22424258087, 223466851793111000000)
assert eta_first - eta_old_published == F(1127357, 223466851793111000000) > 0

# The all-layer closed moment gives chi >= p beta/14.
eta_layer = p * beta / 14
assert eta_layer == F(1746832160828904628864, 17404424142940914546939697265625)
Emin, Emax = F(2, 49375), F(158, 3110321)
assert eta_layer > eta_first > eta_old_published > 0
assert eta_layer < Emin / 2
assert p / 7 > Emax / 2

# Rational upper bound for the ENTIRE optimized old basic formula.
v0 = F(39783, 1000000)
old_angle_ub = v0 * beta / (14 * (1 - beta))
old_entropy_ub = (p - v0)**2 / (14 * v0 * (1 - v0))
old_opt_ub = max(old_angle_ub, old_entropy_ub)
assert 0 < v0 < p < F(1, 2)
assert old_opt_ub == F(14949881177, 148977895934408000000)
assert eta_layer - old_opt_ub == F(
    2899646705208108241332135814845143,
    165943967280982381640645687715001408125000000000) > 0

# Rigorous rational enclosure of the logarithmic all-layer gain.
# (1-beta/2-beta^2)^2 <= 1-beta <= (1-beta/2)^2.
kappa_lo, kappa_hi = 1 - beta / 2 - beta**2, 1 - beta / 2
assert 0 < kappa_lo < kappa_hi < 1
assert kappa_lo**2 <= 1 - beta <= kappa_hi**2
chi_lo, _ = minus_log_one_minus_bounds(p * (1 - kappa_hi), 4)
_, chi_hi = minus_log_one_minus_bounds(p * (1 - kappa_lo), 4)
chi_lo, chi_hi = chi_lo / 7, chi_hi / 7
assert eta_layer <= chi_lo <= chi_hi

# Rational tilt and Bernoulli moment identity underlying the variational
# argument; these checks involve no floating logarithms or root search.
for xi in [F(1, 4), F(1, 2), F(3, 4), F(999, 1000)]:
    f = 1 - p + p * xi
    tilted = p * xi / f
    assert 0 < tilted < p
    assert tilted / p == xi / f
    assert (1 - tilted) / (1 - p) == 1 / f
    # These two ratios prove D(tilted||p)-tilted log(xi)=-log(f).
    for n in [0, 1, 2, 7, 13]:
        from math import comb
        moment = sum((F(comb(n, j)) * p**j * (1-p)**(n-j) * xi**j
                      for j in range(n+1)), F(0))
        assert moment == f**n

print(json.dumps({
    "passed": True,
    "theory_pin": PIN,
    "vertex_words": 3**8,
    "physical_planes": len(planes),
    "all_endpoints_and_local_parities_checked": True,
    "complement_cross_ratio": str(complement_ratio),
    "cell_distribution": [
        {"cell_words": k[0], "support_words": k[1], "S": k[2],
         "V": k[3], "projector_entry_sum": k[4], "cells": n}
        for k, n in sorted(distribution.items())],
    "p_cross": str(p),
    "beta_plane": str(beta),
    "first_checkpoint_gain": str(eta_first),
    "all_layer_rational_gain": str(eta_layer),
    "all_layer_rational_gain_decimal": decimal_string(eta_layer),
    "optimized_old_basic_gain_upper_bound": str(old_opt_ub),
    "strict_gap_over_old_optimized_upper_bound": str(eta_layer - old_opt_ub),
    "strict_gap_decimal": decimal_string(eta_layer - old_opt_ub),
    "rigorous_chi_enclosure_decimal": [decimal_string(chi_lo), decimal_string(chi_hi)],
    "all_length_and_capacity_proof": "Theory §101",
    "lean_or_official_acceptance_claimed": False,
}, indent=2))
