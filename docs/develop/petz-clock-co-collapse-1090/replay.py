#!/usr/bin/env python3
"""High-precision replay of the binary phase-clock loss formulas."""
import json

from mpmath import mp

mp.dps = 190


def clock_program_weight(k, theta):
    overlap = abs(mp.sin(k * theta) / (k * mp.sin(theta)))
    return (1 - overlap) / 2


def actual_loss(b, theta):
    return mp.log1p(b**2 * mp.sin(theta)**2 / (1 - b**2)) / 2


def eigenvalues(x, y, coupling_squared, determinant):
    gap = mp.sqrt((x - y)**2 + 4 * coupling_squared)
    high = (x + y + gap) / 2
    return high, determinant / high


def first_diagonal_log(x, y, coupling_squared, determinant):
    high, low = eigenvalues(x, y, coupling_squared, determinant)
    if high == low:
        return mp.log(high)
    if x >= y:
        low_projection = coupling_squared / ((high - y) * (high - low))
        return mp.log(high) - low_projection * mp.log(high / low)
    high_projection = coupling_squared / ((high - x) * (high - low))
    return mp.log(low) + high_projection * mp.log(high / low)


def encoded_loss(b, theta, u):
    coupling = u * (1 - u) * b**2 * mp.sin(theta)**2 / 4
    determinant = u * (1 - u) * (1 - b**2) / 4
    total = mp.mpf(0)
    for sign in (-1, 1):
        a = (1 + sign * b * mp.cos(theta)) / 2
        x, y = (1 - u) * a, u * (1 - a)
        total += (1 - u) * (mp.log(x) - first_diagonal_log(x, y, coupling, determinant))
        total += u * (mp.log(y) - first_diagonal_log(y, x, coupling, determinant))
    return total / 2


def planned_limit(c, K):
    d = (1 + c) / 4
    first = first_diagonal_log(d, K, K / 4, c * K / 4)
    return (mp.log(d) - first) / mp.log1p(1 / c)


def main():
    k = 4
    K = mp.mpf(k**2 - 1) / 12
    theta = mp.mpf("1e-12")
    u = clock_program_weight(k, theta)
    b = mp.mpf(3) / 5
    faithful = encoded_loss(b, theta, u) / actual_loss(b, theta)
    expected = 2 * (1 + b**2) * u * mp.log(1 / u) / (1 - b**2)
    assert abs(faithful / expected - 1) < mp.mpf("0.1")

    c = mp.mpf(2)
    b = mp.sqrt(1 - c * theta**2)
    crossover = encoded_loss(b, theta, u) / actual_loss(b, theta)
    limit = planned_limit(c, K)
    assert abs(crossover - limit) < mp.mpf("1e-20")

    c = mp.mpf("1e-140")
    b = mp.sqrt(1 - c * theta**2)
    fast = encoded_loss(b, theta, u) / actual_loss(b, theta)
    fast_limit = 4 * K / (1 + 4 * K)
    assert abs(fast - fast_limit) < mp.mpf("0.003")

    b = mp.mpf(3) / 5
    u = clock_program_weight(k, mp.pi / k)
    orthogonal = encoded_loss(b, mp.pi / k, u) / actual_loss(b, mp.pi / k)
    assert abs(orthogonal - 1) < mp.mpf("1e-175")

    print(json.dumps({
        "precision_digits": mp.dps,
        "faithful_ratio": mp.nstr(faithful, 22),
        "faithful_leading_equivalent": mp.nstr(expected, 22),
        "co_collapse_ratio": mp.nstr(crossover, 22),
        "co_collapse_limit": mp.nstr(limit, 22),
        "fast_collapse_ratio": mp.nstr(fast, 22),
        "fast_collapse_limit": mp.nstr(fast_limit, 22),
        "orthogonal_clock_ratio": mp.nstr(orthogonal, 22),
    }, indent=2))


if __name__ == "__main__":
    main()
