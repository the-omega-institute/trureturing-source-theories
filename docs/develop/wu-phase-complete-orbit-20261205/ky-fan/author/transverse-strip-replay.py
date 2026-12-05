"""Exact cold-qubit lower bound and a positive physical strip at (2,16)."""

from fractions import Fraction as Q
from functools import lru_cache


def unit_log_bounds(x):
    z = (x - 1) / (x + 1)
    power = z
    total = Q(0)
    for k in range(24):
        total += power / (2 * k + 1)
        power *= z * z
    lower = 2 * total
    return lower, lower + 2 * power / (49 * (1 - z * z))


log2_low, log2_high = unit_log_bounds(Q(2))


@lru_cache(maxsize=None)
def log_bounds(x):
    if x < 1:
        lower, upper = log_bounds(1 / x)
        return -upper, -lower
    shift = 0
    while x > 2:
        x /= 2
        shift += 1
    lower, upper = unit_log_bounds(x)
    return lower + shift * log2_low, upper + shift * log2_high


@lru_cache(maxsize=None)
def entropy_lower(x):
    return sum(-mass * log_bounds(mass)[1] for mass in (x, 1-x) if mass)


gamma = Q(9, 4 * 4097)
alpha_lo = Q(255, 1456) / log2_high
alpha_hi = Q(255, 1456) / log2_low
occupation_field = Q(765, 364)
gibbs_mass = Q(1, 4097)
field_constant = alpha_hi * log_bounds(Q(4097, 4096))[1]


def cold_coefficient_bounds(x_lo, x_hi):
    norm_lo, norm_hi = 1 + x_lo**3, 1 + x_hi**3
    s_lo, s_hi = x_lo**3/norm_lo, x_hi**3/norm_hi
    dist_lo = max(0, 1-16*x_hi, 16*x_lo-1)
    dist_hi = max(abs(1-16*x_lo), abs(16*x_hi-1))
    diag_energy_lo = gamma * dist_lo**2 * (1+16*x_lo) / norm_hi
    diag_energy_hi = gamma * dist_hi**2 * (1+16*x_hi) / norm_lo
    constant_lo = diag_energy_lo - field_constant - occupation_field*s_hi + alpha_lo*entropy_lower(s_lo)
    quadratic_lo = gamma * 272 * (1-x_hi)**2 * (1+x_lo) / norm_hi
    return s_lo, s_hi, diag_energy_lo, diag_energy_hi, constant_lo, quadratic_lo


def cold_lower(x_lo, x_hi, q_lo, q_hi):
    s_lo, s_hi, _, diag_energy_hi, constant_lo, quadratic_lo = cold_coefficient_bounds(x_lo, x_hi)
    a_lo = (q_lo - s_hi) / (1 - 2*s_hi)
    a_hi = (q_hi - s_lo) / (1 - 2*s_lo)
    assert a_lo > 0
    linear_lo = 2 * (occupation_field*(s_lo-gibbs_mass) - diag_energy_hi)
    return constant_lo + min(linear_lo*a_lo, linear_lo*a_hi) + quadratic_lo*a_lo**2


def verify_occupation_coercivity():
    kappa = Q(1, 20)
    center = Q(1, 16)
    near_lo, near_hi = Q(1, 20), Q(3, 40)
    x_max = Q(11, 50)
    assert Q(9, 1000) < x_max**3/(1+x_max**3)

    # Divide the constant and linear bounds by (x-center)^2 and
    # |x-center| on the central chart, including their continuous limits.
    s_slope = near_hi**2 + near_hi*center + center**2
    energy_scaled_low = gamma * 256 * (1+16*near_lo) / (1+near_hi**3)
    energy_scaled_high = gamma * 256 * (1+16*near_hi)
    const_scaled_low = energy_scaled_low - (
        alpha_hi/(gibbs_mass*(1-gibbs_mass))+kappa
    ) * s_slope**2
    lin_scaled_high = (occupation_field+kappa)*s_slope + energy_scaled_high * max(
        center-near_lo, near_hi-center
    )
    quad_low = gamma * 272 * (1-near_hi)**2 * (1+near_lo)/(1+near_hi**3) - kappa
    assert quad_low > 0 and const_scaled_low > 0
    assert const_scaled_low*quad_low > lin_scaled_high**2

    pending = [(Q(0), near_lo, 0), (near_hi, x_max, 0)]
    count = depth_max = 0
    while pending:
        x_lo, x_hi, depth = pending.pop()
        s_lo, s_hi, energy_lo, energy_hi, const_lo, quad_lo = cold_coefficient_bounds(x_lo, x_hi)
        d_min, d_max = s_lo-gibbs_mass, s_hi-gibbs_mass
        factor_min = occupation_field-kappa*(1-2*s_lo)
        factor_max = occupation_field-kappa*(1-2*s_hi)
        d_products = tuple(d*factor for d in (d_min,d_max) for factor in (factor_min,factor_max))
        lin_abs_hi = max(abs(min(d_products)-energy_hi), abs(max(d_products)-energy_lo))
        const_lo -= kappa*max(abs(d_min),abs(d_max))**2
        quad_lo -= kappa
        if quad_lo > 0 and const_lo*quad_lo > lin_abs_hi**2:
            count += 1
            depth_max = max(depth_max, depth)
            continue
        assert depth < 25, (x_lo, x_hi, depth)
        mid = (x_lo+x_hi)/2
        pending.extend(((x_lo, mid, depth+1), (mid, x_hi, depth+1)))
    print(f"PASS cold deficit at least (q-1/4097)^2/20, central analytic chart and {count} leaves, depth {depth_max}")


def verify():
    spectral_ratio_hi = (Q(51, 25) / Q(7, 625))**3
    assert alpha_hi * log_bounds(spectral_ratio_hi)[1] < 4
    s_hi = Q(3, 2000) + Q(1, 25000)
    x_hi = Q(3, 25)
    assert s_hi < x_hi**3/(1+x_hi**3)

    pending = [(Q(0), x_hi, Q(1, 25), Q(11, 200), 0)]
    accepted = 0
    depth_max = 0
    while pending:
        x0, x1, q0, q1, depth = pending.pop()
        if cold_lower(x0, x1, q0, q1) > Q(1, 5000):
            accepted += 1
            depth_max = max(depth, depth_max)
            continue
        assert depth < 30, (x0, x1, q0, q1, depth)
        if (x1-x0) / x_hi >= (q1-q0) / Q(3, 200):
            mid = (x0+x1)/2
            pending.extend(((x0,mid,q0,q1,depth+1),(mid,x1,q0,q1,depth+1)))
        else:
            mid = (q0+q1)/2
            pending.extend(((x0,x1,q0,mid,depth+1),(x0,x1,mid,q1,depth+1)))
    assert Q(1, 5000) - Q(4, 25000) == Q(1, 25000)
    wider_z = Q(1, 15000)
    assert Q(3, 2000) + wider_z < x_hi**3/(1+x_hi**3)
    assert alpha_hi * wider_z * (1 + log_bounds(2*Q(179,200)/wider_z)[1]) < Q(19, 100000)
    print(f"PASS strict cold deficit floor 1/5000, {accepted} leaves, depth {depth_max}")
    print("PASS entropy slope below 4 after multiplying by alpha")
    print("PASS full physical strip Delta > 1/25000 for z <= 1/25000")
    print("PASS wider physical strip Delta > 1/100000 for z <= 1/15000")
    verify_occupation_coercivity()


if __name__ == "__main__":
    verify()
