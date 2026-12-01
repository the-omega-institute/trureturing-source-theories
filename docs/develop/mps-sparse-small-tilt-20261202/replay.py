"""Replay the physical curvature and earlier fixed-window scalar bounds exactly."""

from fractions import Fraction as F


def main():
    r = F(1, 75)
    a, b = F(24, 25), F(79, 75)
    lower_entry, upper_entry = a / 3, b / 3
    x_max = F(6, 5) * r
    w_max = r
    deficit_bound = F(2, 5) * x_max**2

    # Near-optimal pairs fall inside the distance band.
    assert b**2 / a**3 == F(156025, 124416) < F(36, 25)
    assert x_max == F(2, 125)
    assert 1 / (1 - 2 * deficit_bound - (2 * r + deficit_bound)) < 2

    # Bounds for D and its first two derivatives.
    assert 1 / (8 * lower_entry) <= F(2, 5)
    assert F(2, 3) / (4 * lower_entry) <= 1
    assert upper_entry / lower_entry < F(21, 20)**2
    assert F(21, 20) / (4 * lower_entry) < 2
    assert F(3, 4) + 2 * w_max + x_max <= 1

    # Schur-complement curvature correction, divided by w*x.
    schur_numerator = (
        F(8, 5) * x_max * (2 * w_max + x_max)
        + 4 * w_max * x_max
        + F(32, 5) * w_max * x_max**2
        + (16 * w_max + 4) * F(4, 25) * x_max**3
    )
    normalization_numerator = (
        F(4, 5) * x_max + F(16, 25) * x_max**3
    ) * (2 * w_max + x_max)
    denominator = (1 - 2 * deficit_bound) * (1 - 4 * deficit_bound**2)
    assert denominator > 0
    schur_ratio = (schur_numerator + normalization_numerator) / denominator
    assert schur_ratio < F(1, 100)

    pairing_error = max(
        abs(1 / (12 * entry) - F(1, 4))
        for entry in (lower_entry, upper_entry)
    )
    assert pairing_error < F(13, 1000)
    assert (
        F(1, 100) + F(3, 2) * F(13, 1000) + w_max / (24 * lower_entry**2)
        < F(1, 25)
    )
    assert max(1 / a - 1, 1 - 1 / b) / 2 < F(3, 100)
    assert 1 - F(11, 25) / 2 == F(39, 50)
    assert F(39, 100) - F(6, 100) - F(12, 5) / 25 > F(1, 5)
    assert F(1, 2) - F(12, 5) / 25 > F(2, 5)

    # The previous seven-edge estimate leaves an initial floor gap.
    intersection_mass = (
        F(81, 15) * lower_entry**7 / upper_entry
    )
    assert intersection_mass > F(1, 200)
    relative_bridge_distance = (3 / a) * (
        F(21, 2) * (2 * r)**5
        + 2 * (2 * upper_entry + 5 * upper_entry**2) * 3 / (8 * a)
    )
    assert relative_bridge_distance < 4
    window_coefficient = 2 * F(1, 2000) * 400 / (7 * (1 - 400 * r**2))
    assert window_coefficient < F(6, 79)
    assert F(2, 14399) < F(1, 7000)
    print("All rational curvature and fixed-window checks passed.")


if __name__ == "__main__":
    main()
