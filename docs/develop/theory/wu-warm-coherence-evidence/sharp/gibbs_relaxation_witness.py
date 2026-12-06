"""Exact relaxed Gibbs witness for the finite spectator Bloch cut list."""
from fractions import Fraction as F
import json

import bloch_cover as bloch
import sharp_cover as sharp

keys = [(mode, i, j, F(t), F(s)) for mode, i, j, t, s
        in json.loads(bloch.CUTS.read_text())]
bloch.install(keys)
weights = list(map(F, [
    0, 0, 0, 0,
    1, 0, 0, 0,
    0, 0, '1/56', '422273/3608832',
    0, 0, '21403705/25261824', '1/56',
    '120/889', 0, 0, 0,
    0, '135/1016', 0, 0,
    '649/889', '119/508', 0, 0,
    0, '1/2', '1/28', '13/56',
]))


def dot(a, b):
    return sum(x*y for x, y in zip(a,b))


assert len(keys) == 51 and len(sharp.ROWS) == 221
assert min(weights) >= 0
assert all(dot(row, weights) == 1 for row in sharp.h.A)
assert all(dot(row, weights) <= rhs for row, rhs in zip(sharp.ROWS, sharp.RHS))
point = (F(2), F(1,8), F(1,2))
masses = [sharp.h.evaluate(poly, point) for poly in sharp.h.M]
costs = [sharp.h.evaluate(poly, point) for poly in sharp.h.COST]
total = sum(masses)
entropy_upper = (total * sharp.h.logs(total)[1]
                 - sum(m * sharp.h.logs(m)[0] for m in masses)
                 - total * sharp.h.LK[0])
assert entropy_upper > 0
upper = (dot(weights, costs) + sharp.h.AU * entropy_upper) / total
assert upper < -F(1, 40000)
row, rhs = bloch.bloch_row(0, 0, 1, F(0), F(127,128))
violation = dot(row, weights) - rhs
assert violation == F(15, 1806448)
print(json.dumps(dict(verdict="PASS", rows=len(sharp.ROWS),
                      spectral_point=list(map(str,point)),
                      normalized_upper_bound="-1/40000",
                      separator_violation=str(violation)), indent=2))

# A second rational table obeys even all phase-blind pairwise Bloch bounds.
z = F(27, 200)
t = F(1, 8) + z/2
full_weights = [
    0, 0, 0, 0,
    1, 0, 0, 0,
    0, 0, z, 0,
    0, 0, 1-2*z, z,
    t, 0, 0, 0,
    0, t, 0, 0,
    1-2*t, F(1,2)-2*t, 0, 0,
    0, F(1,2), 2*z, F(1,4)-z,
]
assert min(full_weights) >= 0
assert all(dot(row, full_weights) == 1 for row in sharp.h.A)
assert all(dot(row, full_weights) <= rhs for row, rhs in zip(sharp.ROWS, sharp.RHS))
for mode in range(2):
    offset = 16*mode
    other = 16*(1-mode)
    for i in range(4):
        for j in range(i+1, 4):
            forward = full_weights[offset+4*i+j]
            reverse = full_weights[offset+4*j+i]
            assert forward*reverse == 0
            loop_i = full_weights[other+5*i]
            loop_j = full_weights[other+5*j]
            q_diff = sum(full_weights[other+4*i+k]-full_weights[other+4*j+k]
                         for k in range(4))
            slack = 1-forward-reverse-q_diff**2-loop_i-loop_j
            assert slack >= 0 or slack**2 <= 4*loop_i*loop_j
upper = (dot(full_weights, costs) + sharp.h.AU * entropy_upper) / total
assert upper < -F(14, 10**6)
assert full_weights[4] == 1
opposite_column_gap = full_weights[25] - full_weights[28]
assert opposite_column_gap == F(23,200)
print(json.dumps(dict(verdict="PASS", all_phase_blind_pairwise_bloch=True,
                      normalized_upper_bound="-14/1000000",
                      physical_saturation_identity_gap=str(opposite_column_gap)), indent=2))
