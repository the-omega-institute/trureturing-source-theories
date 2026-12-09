from fractions import Fraction as Q
from functools import cache
from math import isqrt


def log_unit(t):
    """Bounds for log(t), for 1 <= t <= 2."""
    assert 1 <= t <= 2
    z = (t - 1) / (t + 1)
    square = z * z
    term = z
    lower = Q(0)
    for i in range(16):
        lower += 2 * term / (2 * i + 1)
        term *= square
    upper = lower + 2 * term / (33 * (1 - square))
    return lower, upper


LOG2 = log_unit(Q(2))


@cache
def log_mean_inverse(t):
    """Bounds for -log(t)/(1-t), for positive t <= 1."""
    assert 0 < t <= 1
    if t == 1:
        return Q(1), Q(1)
    normalized = t
    exponent = 0
    while normalized < 1:
        normalized *= 2
        exponent += 1
    lower, upper = log_unit(normalized)
    return (
        (exponent * LOG2[0] - upper) / (1 - t),
        (exponent * LOG2[1] - lower) / (1 - t),
    )


@cache
def sqrt_lower(t):
    scale = 2**60
    return Q(isqrt(t.numerator * scale**2 // t.denominator), scale)


@cache
def diagonal_margin(c):
    """A lower bound for 2 - (1-sqrt(c))^2/(1+c-2/L(c))."""
    if c == 1:
        return Q(1, 2)
    lower_w = 1 + c - 2 / log_mean_inverse(c)[0]
    # w/(1-sqrt(c))^2 >= 2/3 by the logarithmic-mean bound.
    upper_e = (1 - sqrt_lower(c)) ** 2
    return max(Q(1, 2), 2 - upper_e / lower_w) if lower_w > 0 else Q(1, 2)


def lower_product(m_low, m_high, s_low, s_high, largest_is_c):
    if largest_is_c:
        c_low, c_high = m_low, m_high
        k_low, k_high = m_low * s_low, m_high * s_high
        scaled_h = s_low * (1 + sqrt_lower(c_low)) ** 2
        scaled_h += (1 - k_high) * diagonal_margin(c_high)
    else:
        c_low, c_high = m_low * s_low, m_high * s_high
        k_low, k_high = m_low, m_high
        scaled_h = (1 + sqrt_lower(c_low)) ** 2
        scaled_h += (1 - k_high) * s_low * diagonal_margin(c_high)
    q_lower = Q(1, 2) + 1 / log_mean_inverse(k_low)[1]
    # T*m = L(s), and m*L(m) is increasing.
    scaled_m = (log_mean_inverse(s_high)[0] -
                m_high * log_mean_inverse(m_high)[1]) / (1 - m_low * s_low)
    # A second bound remains positive near m=s=1.
    i_lower = Q(1, 2)
    if c_high < 1:
        i_lower = max(i_lower, (log_mean_inverse(c_high)[0] - 1) / (1 - c_high))
    covariance = (1 + log_mean_inverse(k_high)[0] / 2) * i_lower * m_low
    return scaled_h * max(q_lower * scaled_m, covariance)


def certify(largest_is_c):
    boxes = [
        (Q(1, 2**(m+1)), Q(1, 2**m), Q(1, 2**(s+1)), Q(1, 2**s), 0)
        for m in range(96) for s in range(9)
    ]
    certified = 0
    while boxes:
        m_low, m_high, s_low, s_high, depth = boxes.pop()
        if lower_product(m_low, m_high, s_low, s_high, largest_is_c) > 1:
            certified += 1
            continue
        assert depth < 20, (m_low, m_high, s_low, s_high, largest_is_c)
        if depth % 2:
            mid = (m_low + m_high) / 2
            boxes.extend(((m_low, mid, s_low, s_high, depth + 1),
                          (mid, m_high, s_low, s_high, depth + 1)))
        else:
            mid = (s_low + s_high) / 2
            boxes.extend(((m_low, m_high, s_low, mid, depth + 1),
                          (m_low, m_high, mid, s_high, depth + 1)))
    return certified


if __name__ == "__main__":
    print("c >= k:", certify(True))
    print("k >= c:", certify(False))
