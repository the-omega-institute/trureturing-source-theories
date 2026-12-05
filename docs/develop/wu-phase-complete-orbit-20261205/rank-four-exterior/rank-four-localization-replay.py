"""Exact closed-cell localization for the remaining full-rank Wu spectra."""
from fractions import Fraction as Q
from itertools import chain
from pathlib import Path
from runpy import run_path

rank_three = run_path(str(Path(__file__).with_name("rank-three-replay.py")))
gamma = rank_three["gamma"]
theta = rank_three["theta"]
alpha_low = rank_three["alpha_low"]
lambda_field = rank_three["lambda_field"]
cold_constant = rank_three["cold_constant"]
low_coefficient = rank_three["small_low_mass_coefficient"]
high_charge = rank_three["large_low_mass_charge"]
lower_log = rank_three["lower_log"]
target = Q(1, 200000)

r_full = (Q(7, 4), Q(7, 3))
c_full_max = Q(217, 300)
c_center = (Q(7, 100), Q(1, 5))
r_center = (Q(49, 25), Q(51, 25))
u_full = (Q(0), Q(1))
assert 2 * c_full_max**3 / (1 + r_full[0]**3 + 2 * c_full_max**3) < Q(1, 8)

def box_lower(r, c, u, small):
    r_lo, r_hi = r
    c_lo, c_hi = c
    u_lo, u_hi = u
    d_lo, d_hi = c_lo * u_lo, c_hi * u_hi
    total_lo = 1 + r_lo**3 + c_lo**3 + d_lo**3
    total_hi = 1 + r_hi**3 + c_hi**3 + d_hi**3
    low_mass_lo = (c_lo**3 + d_lo**3) / (1 + r_hi**3 + c_lo**3 + d_lo**3)
    low_mass_hi = (c_hi**3 + d_hi**3) / (1 + r_lo**3 + c_hi**3 + d_hi**3)
    mix_lo = low_mass_lo * (1 - low_mass_lo)
    if small:
        if low_mass_lo:
            mix_lo += low_mass_lo * lower_log(1 / low_mass_lo)
        distance_to_half = max(0, 2 * u_lo - 1, 1 - 2 * u_hi)
        low_warm = theta * c_lo**3 * distance_to_half**2 * (1 + 2 * u_lo) / (4 * total_hi)
        low_type_term = min(low_warm, low_coefficient * low_mass_lo)
    else:
        for root_lo in (c_lo, d_lo):
            mass_lo = root_lo**3 / total_hi
            if mass_lo:
                mix_lo += mass_lo * lower_log(1 / mass_lo)
        low_type_term = -high_charge * low_mass_hi
    cross_hi = (
        256 * c_hi**2 * r_hi + 16 * c_hi * r_hi**2
        + 256 * d_hi**2 + 16 * d_hi
    ) / total_lo
    credit_lo = 272 - 256 * c_hi - 16 * c_hi**2
    distance_to_two = max(0, r_lo - 2, 2 - r_hi)
    warm_lo = theta * distance_to_two**2 * (2 + r_lo) / (4 * total_hi)
    return (
        cold_constant + warm_lo + alpha_low * mix_lo + low_type_term
        - gamma * (cross_hi + lambda_field**2 / (4 * credit_lo))
    )

def verify(r, c, u, small):
    stack = [(r, c, u, 0)]
    count = 0
    depth_maximum = 0
    while stack:
        rs, cs, us, depth = stack.pop()
        if box_lower(rs, cs, us, small) > target:
            count += 1
            depth_maximum = max(depth_maximum, depth)
            continue
        assert depth < 42, (rs, cs, us, box_lower(rs, cs, us, small))
        scales = (Q(1), Q(2), cs[1])
        bounds = [rs, cs, us]
        index = max(range(3), key=lambda i: scales[i] * (bounds[i][1] - bounds[i][0]))
        left, right = bounds[index]
        middle = (left + right) / 2
        for replacement in ((left, middle), (middle, right)):
            child = bounds.copy()
            child[index] = replacement
            stack.append((*child, depth + 1))
    print(f"PASS r={r}, c={c}, u={u}: {count} exact closed boxes, depth {depth_maximum}.", flush=True)

verify(r_full, (Q(0), c_center[0]), u_full, True)
verify(r_full, (c_center[1], Q(7, 20)), u_full, True)
verify(r_full, (Q(7, 20), c_full_max), u_full, False)
verify((r_full[0], r_center[0]), c_center, u_full, True)
verify((r_center[1], r_full[1]), c_center, u_full, True)
verify(r_center, c_center, (Q(0), Q(4, 25)), True)
verify(r_center, c_center, (Q(41, 50), Q(1)), True)
print("PASS original scalar lower bound 1/200000 on every exterior box.")
