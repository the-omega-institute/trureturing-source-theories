"""Exact finite seven-edge parity and projector-sum check; no dependencies."""
from collections import defaultdict, Counter
from fractions import Fraction as F
from itertools import product
import json

cells = defaultdict(lambda: [0, 0])
for path in product(range(3), repeat=8):
    end, start = path[-1], path[0]
    counts = [0] * 9
    backbone = [start]
    loops = [0] * 3
    for source, target in zip(path, path[1:]):
        counts[3 * target + source] += 1
        if source == target:
            loops[source] += 1
        else:
            backbone.append(target)
    parity = tuple(n % 2 for n in counts)
    cell = cells[end, start, parity]
    cell[0] += 1
    selected = False
    if end == start:
        other = [v for v in range(3) if v != end]
        backbones = [(start, *other, end),
                     (start, *reversed(other), end)]
    else:
        middle = 3 - end - start
        backbones = [(start, middle, start, end),
                     (start, end, middle, end)]
        if tuple(backbone) == (start, middle, end):
            selected = sum(n % 2 for n in loops) == 1 and sum(loops) == 5
    if tuple(backbone) in backbones:
        selected = sorted(loops) in ([0, 0, 4], [0, 2, 2])
    if selected:
        cell[1] += 1

distribution = Counter(tuple(value) for value in cells.values() if value[1])
assert distribution == {(21, 14): 6, (23, 14): 12,
                        (19, 6): 12, (15, 6): 6}
R = F(79, 72)
entry_backbone = F(9, 1) / F(11, 5) + F(36, 1) / F(20, 3)
entry_padded = F(9, 3) + F(36, 12)
assert entry_backbone == F(522, 55)
assert entry_padded == 6
eta = max(entry_backbone / 21, entry_padded / 15) * R**7
assert eta < 1
a, eps = F(24, 25), F(1, 2880)
assert 5 * F(1, 75)**2 / (8 * a / 3) == eps
c = (a - 2 * eps) / (a - eps)
p = F(224336663936, 5635986328125)
pc = c * p
beta = F(7891499, 223466851793111)
t = F(1989, 50000)
gain = t * beta / 14
entropy_lower = (pc - t)**2 / (14 * pc * (1 - pc))
assert entropy_lower > gain
assert gain > F(10146213, 111733425896555500)
assert F(2, 49375) / 2 > gain
delta = (p - pc) / (7 * (1 - p))
assert delta < F(2, 49375) / 2
print(json.dumps({
    'vertex_words': 3**8,
    'plane_parity_cells': {str(k): v for k, v in sorted(distribution.items())},
    'max_parity_transfer_ratio': str(eta),
    'max_parity_transfer_ratio_decimal': float(eta),
    'perron_min_normalized': str(c),
    'cross_informative_probability': str(c * p),
    'cross_informative_probability_decimal': float(c * p),
    'explicit_t': str(t),
    'explicit_gain': str(gain),
    'explicit_gain_decimal': float(gain),
    'entropy_rational_lower': str(entropy_lower),
    'same_filter_entropy_loss_upper': str(delta),
}, indent=2))
