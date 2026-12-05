"""Exact two-dimensional cover for the full-rank region d <= c/7."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path

rank_three = run_path(str(Path(__file__).with_name("rank-three-replay.py")))
warm_field = rank_three["warm_field"]
gamma = rank_three["gamma"]
theta = rank_three["theta"]
alpha_low = rank_three["alpha_low"]
lambda_field = rank_three["lambda_field"]
cold_constant = rank_three["cold_constant"]
low_coefficient = rank_three["small_low_mass_coefficient"]
high_charge = rank_three["large_low_mass_charge"]
lower_log = rank_three["lower_log"]
target = rank_three["target"]
warm_cell = rank_three["warm_cell"]
low_price = (3 - warm_field) / 2
ratio_bound = Q(1, 7)
assert warm_cell(ratio_bound, 1) > low_price + (warm_field + low_price) * ratio_bound**3
assert Q(217, 300)**3 * (1 + ratio_bound**3) / (1 + Q(7, 4)**3) < Q(1, 10)

def box_lower(r_lo, r_hi, c_lo, c_hi, small):
    d_hi = c_hi * ratio_bound
    total_lo = 1 + r_lo**3 + c_lo**3
    total_hi = 1 + r_hi**3 + c_hi**3 + d_hi**3
    low_mass_lo = c_lo**3 / (1 + r_hi**3 + c_lo**3)
    low_mass_hi = (c_hi**3 + d_hi**3) / (1 + r_lo**3 + c_hi**3 + d_hi**3)
    entropy_lo = (
        low_mass_lo * (1 - low_mass_lo + lower_log(1 / low_mass_lo))
        if low_mass_lo else Q(0)
    )
    cross_hi = (
        256 * c_hi**2 * r_hi + 16 * c_hi * r_hi**2 + 256 * d_hi**2 + 16 * d_hi
    ) / total_lo
    credit_lo = 272 - 256 * c_hi - 16 * c_hi**2
    distance_to_two = max(0, r_lo - 2, 2 - r_hi)
    warm_lo = theta * distance_to_two**2 * (2 + r_lo) / (4 * total_hi)
    low_mass_term = low_coefficient * low_mass_lo if small else -high_charge * low_mass_hi
    return (
        cold_constant + warm_lo + alpha_low * entropy_lo + low_mass_term
        - gamma * (cross_hi + lambda_field**2 / (4 * credit_lo))
    )

def verify(c_left, c_right, small):
    stack = [(Q(7, 4), Q(7, 3), c_left, c_right, 0)]
    count = 0
    depth_maximum = 0
    while stack:
        r_lo, r_hi, c_lo, c_hi, depth = stack.pop()
        if box_lower(r_lo, r_hi, c_lo, c_hi, small) > target:
            count += 1
            depth_maximum = max(depth_maximum, depth)
            continue
        assert depth < 35, (r_lo, r_hi, c_lo, c_hi)
        if r_hi - r_lo >= c_hi - c_lo:
            middle = (r_lo + r_hi) / 2
            stack.append((r_lo, middle, c_lo, c_hi, depth + 1))
            stack.append((middle, r_hi, c_lo, c_hi, depth + 1))
        else:
            middle = (c_lo + c_hi) / 2
            stack.append((r_lo, r_hi, c_lo, middle, depth + 1))
            stack.append((r_lo, r_hi, middle, c_hi, depth + 1))
    print(f"PASS d <= c/7, c in [{c_left},{c_right}]. {count} exact closed boxes, depth {depth_maximum}.")
    print("Strict lower bound 1/100000 verified.")

verify(Q(0), Q(7, 20), True)
verify(Q(7, 20), Q(217, 300), False)
