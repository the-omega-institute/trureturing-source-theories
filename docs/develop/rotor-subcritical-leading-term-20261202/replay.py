"""Interval replay of the strict rate and support comparisons in proof.txt.

Run with Python 3 and mpmath. All assertions use interval arithmetic.
"""

from mpmath import iv


iv.dps = 50


def enclosed(value, lower, upper):
    assert iv.mpf(lower) < value < iv.mpf(upper), (value, lower, upper)


def certify():
    pell = 1 + iv.sqrt(2)
    eta = iv.exp(-pell**2 * iv.log(2))
    cap = iv.mpf("3.27")
    rate_maximizer = iv.mpf(["3.22648", "3.22650"])
    first_monotonicity_point = 2 * iv.pi / pell

    def squared_radii(phase):
        return (
            iv.mpf("1.25") - iv.cos(phase),
            1 + eta**2 - 2 * eta * iv.cos(pell * phase),
        )

    def rate(phase):
        return 2 * sum(squared_radii(phase))

    def rate_derivative(phase):
        return 2 * iv.sin(phase) + 4 * eta * pell * iv.sin(pell * phase)

    def radii_sum(phase):
        return sum(iv.sqrt(value) for value in squared_radii(phase))

    assert iv.pi / 2 < first_monotonicity_point < iv.pi
    assert 2 * iv.pi < pell * iv.pi < pell * cap < 3 * iv.pi
    assert cap < 3 * iv.pi / 2
    assert iv.pi < iv.mpf("3.22648") < iv.mpf("3.22650") < cap
    early_rate_deficit = 2 * (1 + iv.cos(first_monotonicity_point)) - 8 * eta
    enclosed(early_rate_deficit, ".1427", ".1429")
    # On [pi, cap], cos is increasing and the other cosine is at most one.
    assert 2 * iv.cos(cap) + 4 * eta * pell**2 < iv.mpf("-1.57")
    assert rate_derivative(iv.mpf("3.22648")) > 0
    assert rate_derivative(iv.mpf("3.22650")) < 0

    passive = rate(0)
    maximum = rate(rate_maximizer)
    enclosed(passive, "2.4302", "2.4303")
    enclosed(maximum, "6.4888", "6.4890")
    threshold = 4 * iv.log(maximum / passive) / (maximum - passive)
    enclosed(threshold, ".9679", ".9680")
    assert threshold - iv.mpf(".5") > iv.mpf(".4679")

    support_gain = 2 * (radii_sum(cap) - radii_sum(rate_maximizer))
    enclosed(support_gain, ".00060", ".00061")
    assert radii_sum(rate_maximizer) > radii_sum(0)

    circle_radius = iv.mpf(".0005")
    loss_inside_box = radii_sum(cap) * (2 * iv.pi * circle_radius) ** 2
    assert loss_inside_box < iv.mpf(".000025")
    signal_time = maximum / 2
    density_at_zero = iv.exp(-signal_time / 8) / iv.sqrt(2 * iv.pi * signal_time)
    assert density_at_zero > iv.mpf(".14")
    payoff = iv.mpf(".00060") - iv.mpf(".0002") - iv.mpf(".000025")
    haar_mass = (2 * circle_radius) ** 2
    odds_band_length = 2 * (iv.mpf(".0002") - iv.mpf(".0001"))
    coefficient_bound = density_at_zero / 2 * payoff * haar_mass * odds_band_length
    assert coefficient_bound > iv.mpf("5e-15")

    print("Maximum phase in (3.22648, 3.22650)")
    print("Threshold in (0.9679, 0.9680), chosen row time 0.5")
    print("Cap support exceeds maximum-rate support by (0.00060, 0.00061)")
    print("Two-action leading coefficient exceeds 5e-15")


if __name__ == "__main__":
    certify()
