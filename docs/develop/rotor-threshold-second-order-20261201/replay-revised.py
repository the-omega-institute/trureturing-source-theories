"""Check the rates and threshold shifts in proof-revised.txt using mpmath."""

import mpmath as mp

mp.mp.dps = 85
mp.iv.dps = 45


def constants(ctx):
    pell = 1 + ctx.sqrt(2)
    fourier_scale = 4 * ctx.pi**2
    attenuation = ctx.exp(-pell**2 * ctx.log(2))
    return pell, fourier_scale, attenuation


def cap_rates(ctx, zeta, cap_divisor=1):
    pell, fourier_scale, attenuation = constants(ctx)
    t = ctx.pi / cap_divisor
    first = ctx.exp(-2 * fourier_scale * zeta)
    second = ctx.exp(2 * fourier_scale * zeta)
    first_active = 2 * (1 + ctx.mpf(1) / 4 - ctx.cos(t))
    second_passive = 2 * (1 - attenuation)**2
    second_active = 2 * (1 + attenuation**2 - 2 * attenuation * ctx.cos(pell * t))
    passive = first / 2 + second * second_passive
    active = first * first_active + second * second_active
    return (
        passive, active, second * second_passive - first / 2,
        second * second_active - first * first_active,
    )


def threshold(ctx, passive, active):
    return 4 * ctx.log(active / passive) / (active - passive)


def threshold_partials(ctx, passive, active):
    difference = active - passive
    log_ratio = ctx.log(active / passive)
    return (
        4 * (log_ratio - difference / passive) / difference**2,
        4 * (difference / active - log_ratio) / difference**2,
    )


def parity_rate_derivatives(ctx, cap_divisor):
    pell, _, attenuation = constants(ctx)
    t = ctx.pi / cap_divisor
    scale = 2 * ctx.log(2) / pell
    passive = -scale + 4 * scale * attenuation * (1 - attenuation)
    active = (
        2 * scale * (ctx.mpf(1) / 2 - ctx.cos(t))
        + 2 * t * ctx.sin(t) / pell**2
        - 4 * scale * attenuation * (attenuation - ctx.cos(pell * t))
        - 4 * attenuation * ctx.sin(pell * t) * t / pell**3
    )
    return passive, active


def enclosing(value, lower, upper):
    assert mp.iv.mpf(lower) < value < mp.iv.mpf(upper), (value, lower, upper)


def certify_example_signs():
    ctx = mp.iv
    pell, g, attenuation = constants(ctx)
    enclosing(attenuation, ".01759", ".01761")
    enclosing(ctx.cos(pell * ctx.pi), ".265", ".268")
    assert 2 * (1 + ctx.cos(2 * ctx.pi / pell)) > ctx.mpf(".27")
    enclosing(ctx.exp(2 * g * ctx.mpf(".0001")), ".99", "1.01")
    enclosing(ctx.exp(-2 * g * ctx.mpf(".0001")), ".99", "1.01")
    assert g * (4 - 2 * ctx.sqrt(2)) / 2 > 23
    assert 4 * ctx.log(pell) < 4
    assert g * 2 * ctx.sqrt(2) > 4 * ctx.log(pell)

    passive, active, _, _ = cap_rates(ctx, 0)
    enclosing(passive, "2.430", "2.431")
    enclosing(active, "6.481", "6.483")
    enclosing(ctx.log(active / passive), ".980", ".982")
    slope_c, slope_d = threshold_partials(ctx, passive, active)
    enclosing(slope_c, "-.168", "-.166")
    enclosing(slope_d, "-.088", "-.086")
    derivative_c, derivative_d = parity_rate_derivatives(ctx, 1)
    enclosing(derivative_c, "-.575", "0")
    assert derivative_d > ctx.mpf("1.70")
    tau = slope_c * derivative_c + slope_d * derivative_d
    enclosing(tau, "-.059603", "-.059602")
    t = threshold(ctx, passive, active)
    enclosing(curvature(ctx, passive, active, t) * tau**2, ".0001058984", ".0001058985")

    passive, active, _, _ = cap_rates(ctx, 0, 10)
    slope_c, slope_d = threshold_partials(ctx, passive, active)
    derivative_c, derivative_d = parity_rate_derivatives(ctx, 10)
    assert derivative_c < 0 and derivative_d < ctx.mpf("-.43")
    tau = slope_c * derivative_c + slope_d * derivative_d
    enclosing(tau, ".32076", ".32077")
    t = threshold(ctx, passive, active)
    enclosing(curvature(ctx, passive, active, t) * tau**2, ".0000567053", ".0000567055")

    zeta = ctx.mpf(".0001")
    passive, active, derivative_c, derivative_d = cap_rates(ctx, zeta)
    enclosing(passive, "2.4415", "2.4417")
    enclosing(active, "6.4620", "6.4624")
    slope_c, slope_d = threshold_partials(ctx, passive, active)
    enclosing(slope_c, "-.168", "-.166")
    enclosing(slope_d, "-.088", "-.086")
    assert derivative_c > ctx.mpf("1.448")
    enclosing(derivative_d, "-2.469", "0")
    theta_prime = 2 * g * (slope_c * derivative_c + slope_d * derivative_d)
    enclosing(theta_prime, "-2.14470", "-2.14469")
    t = threshold(ctx, passive, active)
    shift = g * ctx.sqrt(2) * zeta**2 * t
    enclosing(curvature(ctx, passive, active, t) * shift**2, "8.65553e-15", "8.65555e-15")


def certify_cap_endpoint(cap_divisor):
    ctx = mp.iv
    pell, g, _ = constants(ctx)
    v = ctx.mpf(["-1e-8", "1e-8"])
    z = ctx.mpf(["-.00011", ".00011"])
    p0, p1 = 1 + v / pell**2, pell - v / pell**3
    assert p0 > 0 and p1 > 0
    if cap_divisor == 10:
        assert p0 * ctx.pi / 10 < ctx.pi and p1 * ctx.pi / 10 < ctx.pi
        return

    log_scale = ctx.log(2) / pell
    eta0 = ctx.exp(-log_scale * (pell - 2 * v - v**2 / pell))
    eta1 = ctx.exp(-log_scale * (pell**3 + 2 * v - v**2 / pell**3))
    weighted_eta0 = ctx.exp(-2 * g * z) * eta0
    weighted_eta1 = ctx.exp(2 * g * z) * eta1
    margin = ctx.mpf("1e-6")
    t0 = 2 * ctx.pi / pell + margin
    assert t0 < ctx.pi - margin
    assert p0 * (ctx.pi - margin) < ctx.pi
    assert p1 * t0 > 2 * ctx.pi and p1 * ctx.pi < 3 * ctx.pi
    deficit = 4 * weighted_eta0 * (ctx.cos(p0 * t0) - ctx.cos(p0 * ctx.pi))
    assert deficit - 8 * weighted_eta1 > ctx.mpf(".12")

    t = ctx.pi + ctx.mpf(["-1e-6", "0"])
    derivative = 4 * (
        weighted_eta0 * p0 * ctx.sin(p0 * t)
        + weighted_eta1 * p1 * ctx.sin(p1 * t)
    )
    assert derivative > ctx.mpf(".15")


def frequency(j, k):
    # z=L^k and n-mL=(-L)^(-j) z. The inverse multiplier is 1-sqrt(2).
    a, b = (1, 0) if k == 0 else (-1, 1)
    for _ in range(j):
        a, b = a - 2 * b, b - a
    return -b, a - b


def check_integer_frequencies(j, k, m, n):
    # Multiply n-mL by 2-L in the (m,n) coordinates.
    direct_m, direct_n = (0, 1) if k == 0 else (-1, -2)
    for _ in range(j):
        direct_m, direct_n = direct_n, 2 * direct_n + direct_m
    assert (m, n) == (direct_m, direct_n)
    assert n * n - 2 * m * n - m * m == (-1 if (j + k) % 2 else 1)


def cap_endpoint_threshold(j, zeta, correction, cap_divisor=1):
    """Return B(F_j(0), F_j(b / cap_divisor**2)) within the certified domain."""
    if j < 1 or cap_divisor not in (1, 10):
        raise ValueError("Expected a positive row and cap divisor 1 or 10")
    iv = mp.iv
    interval_pell = 1 + iv.sqrt(2)
    interval_offset = iv.mpf(zeta) / j + iv.mpf(correction) / j**2
    interval_z = j * (iv.exp(interval_offset) - iv.exp(-interval_offset)) / 2
    if not (interval_pell**(-2 * j) < iv.mpf("1e-8") and abs(interval_z) < iv.mpf(".00011")):
        raise ValueError("Row outside the certified cap endpoint rectangle")
    certify_cap_endpoint(cap_divisor)

    pell, g, _ = constants(mp)
    pell_conjugate = -1 / pell
    embedding_gap = pell - pell_conjugate
    kappa = embedding_gap**2 * mp.log(2) / (g * pell)
    covariance = kappa * pell**(-2 * j)
    kick = mp.pi / (cap_divisor * mp.sqrt(pell * mp.log(2)))
    offset = mp.mpf(zeta) / j + mp.mpf(correction) / j**2
    parity_term = (-1)**j * pell**(-2 * j)
    passive, active = mp.mpf(0), mp.mpf(0)
    for k in (0, -1):
        m, n = frequency(j, k)
        check_integer_frequencies(j, k, m, n)
        u, v = pell**k, pell_conjugate**k
        product = kappa / embedding_gap**2 * (
            pell * v**2 - 2 * u * v * parity_term + pell_conjugate * u**2 * parity_term**2
        )
        phase = mp.sqrt(kappa) / embedding_gap * (pell * v - pell_conjugate * u * parity_term)
        assert mp.almosteq(covariance * m * n, product, rel_eps=mp.mpf("1e-75"))
        assert mp.almosteq(mp.sqrt(covariance) * n, phase, rel_eps=mp.mpf("1e-75"))
        weight = mp.exp(
            -g * j * (2 * mp.sqrt(2) * (mp.cosh(offset) - 1)
                      + (2 if k == 0 else -2) * mp.sinh(offset))
        )
        eta = mp.exp(-g * covariance * m * n)
        passive += 2 * weight * (1 - eta)**2
        active += 2 * weight * (1 + eta**2 - 2 * eta * mp.cos(2 * mp.pi * phase * kick))
    return threshold(mp, passive, active)


def certify_endpoint_counterexample():
    ctx = mp.iv
    j, zeta = 12, ctx.mpf(".1")
    pell, g, _ = constants(ctx)
    conjugate = -1 / pell
    mu = 2 * ctx.sqrt(2)
    kappa = (pell - conjugate)**2 * ctx.log(2) / (g * pell)
    covariance = kappa * pell**(-2 * j)
    r = pell * ctx.exp(zeta / j)
    cap_kick = ctx.pi / ctx.sqrt(pell * ctx.log(2))
    cap_rate, interior_rate = ctx.mpf(0), ctx.mpf(0)
    for k in (0, -1):
        m, n = frequency(j, k)
        energy = r * pell**(2 * j) * (n - m * pell)**2
        energy += (n - m * conjugate)**2 / (r * pell**(2 * j))
        weight = ctx.exp(-g * j * (energy - mu))
        eta = ctx.exp(-g * covariance * m * n)
        phase = 2 * ctx.pi * ctx.sqrt(covariance) * abs(n) * cap_kick
        cap_rate += 2 * weight * (1 + eta**2 - 2 * eta * ctx.cos(phase))
        interior_rate += 2 * weight * (1 + eta**2 - 2 * eta * ctx.cos(phase / pell))

    enclosing(cap_rate, "5081", "5082")
    enclosing(interior_rate, "5309", "5310")
    try:
        cap_endpoint_threshold(j, zeta=".1", correction=0)
    except ValueError:
        return
    raise AssertionError("Endpoint counterexample passed the guard")


def curvature(ctx, passive, active, t):
    return (active - passive) * ctx.sqrt(passive) * ctx.exp(-passive * t / 8) / (
        64 * ctx.sqrt(2 * ctx.pi * t)
    )


def main():
    certify_example_signs()
    certify_endpoint_counterexample()
    print("Interval signs, leading coefficients and finite-row endpoint counterexample passed")
    assert frequency(3, 0) == (5, 12) and frequency(3, -1) == (-12, -29)
    pell, g, _ = constants(mp)
    for cap_divisor in (1, 10):
        passive, active, _, _ = cap_rates(mp, 0, cap_divisor)
        t = threshold(mp, passive, active)
        slope_c, slope_d = threshold_partials(mp, passive, active)
        derivative_c, derivative_d = parity_rate_derivatives(mp, cap_divisor)
        tau = slope_c * derivative_c + slope_d * derivative_d
        coefficient = curvature(mp, passive, active, t) * tau**2
        print("exact tie T, parity derivative, gap coefficient for cap b /", cap_divisor**2)
        print(*(mp.nstr(value, 14) for value in (t, tau, coefficient)))
        for j in (12, 13, 24, 25):
            shift = cap_endpoint_threshold(j, 0, 0, cap_divisor) - t
            normalized = shift / ((-1)**j * pell**(-2 * j))
            assert abs(normalized / tau - 1) < mp.mpf("1e-7")
            w = mp.exp(-2 * g * mp.sqrt(2) * j)
            # The rounded horizon is inside [T-w, T], so its sign is fixed.
            assert abs(shift) > w
            print("  j", j, "normalized threshold shift", mp.nstr(normalized, 14))

    zeta = mp.mpf(".0001")
    passive, active, derivative_c, derivative_d = cap_rates(mp, zeta)
    t = threshold(mp, passive, active)
    slope_c, slope_d = threshold_partials(mp, passive, active)
    theta_prime = 2 * g * (slope_c * derivative_c + slope_d * derivative_d)
    shift = g * mp.sqrt(2) * zeta**2 * t
    correction = -2 * shift / theta_prime
    print("moving tie T, theta prime, correction lambda, gap coefficient")
    print(*(mp.nstr(value, 14) for value in (
        t, theta_prime, correction, curvature(mp, passive, active, t) * shift**2
    )))
    for j in (32, 128, 1024):
        canonical = j * (cap_endpoint_threshold(j, zeta, 0) - t) / shift
        adjusted = j * (cap_endpoint_threshold(j, zeta, correction) - t) / shift
        assert abs(canonical - 1) < mp.mpf(".001")
        assert abs(adjusted + 1) < mp.mpf(".001")
        print("  j", j, "canonical and adjusted normalized shifts",
              mp.nstr(canonical, 12), mp.nstr(adjusted, 12))
    print("Exact integer identities and finite-row endpoint certificates passed")


if __name__ == "__main__":
    main()
