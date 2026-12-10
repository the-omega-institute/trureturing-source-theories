#!/usr/bin/env python3
"""One exact finite replay for proof.txt; standard library, no floats.

This checks arithmetic and finite instances supporting the analytic proof.
It does not compute the physical TV optimizers or simulate stopped work.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import hashlib


def report(name, count=None):
    print('PASS ' + name + ('' if count is None else ': ' + str(count)))


PIN = '0fda9b61434d7c9fd95b88c2aa70e87eb6427fdf'
ROOT = Path(__file__).resolve().parent
BLOBS = {
    'rotor-main.txt':
        '7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91',
    'rotor-continuation.txt':
        'f2287f45b5e7f30b9e9d250f6585c06113d77cc95c08a1b3d3cbaa3b5a7fd7bc',
}


def pinned_inputs():
    # Exact published input bytes travel with this replay. No Git history,
    # local checkout, network, optional packages, or physical simulation.
    for name, expected in BLOBS.items():
        data = (ROOT / 'inputs' / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == expected
        print('SOURCE', PIN, name, expected, len(data))
    provenance = __import__('json').loads((ROOT / 'provenance.json').read_text())
    for name, expected in provenance['files_sha256'].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected
    report('two exact pinned physical source blobs', len(BLOBS))


def binary_gain(p, q0, q1):
    loss = min(p, 1 - p)
    after = sum(min((1 - p) * a, p * b) for a, b in zip(q0, q1))
    tv = sum(abs(a - b) for a, b in zip(q0, q1)) / 2
    return loss - after, tv


def all_prior_bound():
    count = 0
    for a, b, p in product(
        [F(i, 8) for i in range(9)],
        [F(i, 8) for i in range(9)],
        [F(i, 20) for i in range(21)],
    ):
        gain, tv = binary_gain(p, (a, 1 - a), (b, 1 - b))
        assert 0 <= gain <= min(p, 1 - p) * tv <= tv / 2
        if p == F(1, 2):
            assert gain == tv / 2
        count += 1
    report('all-prior Bayes decrement bound on exact rational grid', count)


EXPERIMENTS = (
    ((F(3, 4), F(1, 4)), (F(1, 4), F(3, 4))),
    ((F(9, 10), F(1, 10)), (F(3, 10), F(7, 10))),
    ((F(2, 5), F(3, 5)), (F(4, 5), F(1, 5))),
)


def adaptive_options(w0, w1, depth):
    """All finite binary policies through depth; tuples (risk, E_mix N).

    w_h includes the prior mass. Each node may stop or buy one of three
    fresh binary experiments. Thus acquisition and action may both adapt.
    """
    out = [(min(w0, w1), F(0))]
    if depth == 0:
        return out
    for q0, q1 in EXPERIMENTS:
        left = adaptive_options(w0 * q0[0], w1 * q1[0], depth - 1)
        right = adaptive_options(w0 * q0[1], w1 * q1[1], depth - 1)
        for (r0, n0), (r1, n1) in product(left, right):
            out.append((r0 + r1, w0 + w1 + n0 + n1))
    return out


def stopped_risk_check():
    rho = max(binary_gain(F(1, 2), q0, q1)[0]
              for q0, q1 in EXPERIMENTS)
    assert rho == F(3, 10)
    options = adaptive_options(F(1, 2), F(1, 2), 3)
    assert len(options) == 7204
    for risk, count in options:
        assert F(1, 2) - risk <= rho * count
    # Seed thinning preserves the exact bound and attains it with one run.
    for m in (F(1), F(1, 7), F(1, 10**40)):
        q0, q1 = EXPERIMENTS[1]
        gain = binary_gain(F(1, 2), q0, q1)[0]
        risk = F(1, 2) - m * gain
        assert F(1, 2) - risk == m * rho
    report('finite fully adaptive action/acquisition trees', len(options))
    report('one-run seed attainment, including arbitrarily tiny coin')


def max_and_integral_countercheck():
    # A generic experiment countercheck: max and integral cannot generally
    # be exchanged without the UNIFORM rotor-specific estimate in Section 5.
    q0 = (F(1, 2), F(1, 2))
    perfect_direction = (F(1), F(0))
    same = q0
    values = (
        (binary_gain(F(1, 2), q0, perfect_direction)[0],
         binary_gain(F(1, 2), q0, same)[0]),
        (binary_gain(F(1, 2), q0, same)[0],
         binary_gain(F(1, 2), q0, perfect_direction)[0]),
    )
    independent = max(sum(values[t][x] for t in range(2)) / 2
                      for x in range(2))
    feedback = sum(max(row) for row in values) / 2
    assert independent == F(1, 8) and feedback == F(1, 4)
    report('max/integral exchange is false without uniform control')


def work_and_feasibility():
    values = (F(-3), F(-1), F(0), F(1, 2), F(2))
    checked = 0
    for n in range(6):
        for path in product(values, repeat=n):
            assert int(sum(path) > 0) <= sum(int(x > 0) for x in path)
            checked += 1
    assert sum((F(2), F(-3))) < 0  # positive contribution != final positive
    report('strict total signed-work path implication, with cancellation', checked)
    m, p_i, p_f = F(1, 7), F(4, 5), F(81, 100)
    alpha = m * (p_i + p_f) / 2
    coin = alpha / p_f
    assert 0 < coin < m <= 1
    assert coin * p_f == alpha
    assert m * p_i < alpha < m * p_f
    report('exact affine attainment/obstruction bookkeeping (generic parameters)')


def common_arm_frontier():
    # Finite analogue with common first-window/momentum law in both arms.
    # Signs are latent z in {-2,0,2}; cap |x|=2 has a=1.
    joint = ((F(1, 4), F(1, 4), F(0)),
             (F(0), F(1, 4), F(1, 4)))
    z_values = (-2, 0, 2)
    p_i = F(3, 4)
    # Single constant action, or a t-dependent sign, common to both arms.
    independent = max(sum(row[k] for row in joint for k, z in enumerate(z_values)
                          if x*x + 2*x*z > 0) for x in (-2, 0, 2))
    choices = []
    for signs in product((-2, 2), repeat=2):
        chance = sum(joint[t][k] for t in range(2) for k, z in enumerate(z_values)
                     if signs[t]**2 + 2*signs[t]*z > 0)
        choices.append((chance, signs))
    p_f, signs = max(choices)
    assert independent == p_i and p_f == 1 and signs == (-2, 2)
    for m in (F(1), F(1, 7), F(1, 10**40)):
        alpha = m * (p_i + p_f) / 2
        coin = alpha / p_f
        for _arm in (0, 1):
            assert coin <= m and coin * p_f == alpha > m * p_i
    report('same finite sign policy attains both arm chances at the same mean cap')


def ring_mul(u, v):
    a, b = u
    c, d = v
    return a * c + 2 * b * d, a * d + b * c


def pell_and_nonresonance():
    # (-L)^(-1)=1-sqrt(2), L^(-1)=-1+sqrt(2).
    base, power = (1, -1), (1, 0)
    frequency_checks = 0
    previous_n = 1
    current_n = 2
    for j in range(1, 25):
        power = ring_mul(power, base)
        minus = ring_mul(power, (-1, 1))
        m0, n0 = -power[1], power[0] - power[1]
        m1, n1 = -minus[1], minus[0] - minus[1]
        determinant = m0 * n1 - m1 * n0
        assert abs(determinant) == 1
        assert gcd(n0, n1) == 1
        N = min(abs(n0), abs(n1))
        assert N == current_n
        assert max(abs(n0), abs(n1)) == 2 * current_n + previous_n
        assert not (abs(n1) < N and abs(n0) < N)
        if j <= 5:
            for q0, q1 in product(range(-N + 1, N), repeat=2):
                assert (q0 * n0 + q1 * n1 == 0) == (q0 == q1 == 0)
                frequency_checks += 1
        previous_n, current_n = current_n, 2 * current_n + previous_n
    report('exact adjacent Pell basis and primitive resonance exclusion', 24)
    report('explicit low-row Fejer monomial integrals have no nonzero resonance',
           frequency_checks)


def polynomial_division(numerator, denominator):
    n = list(numerator)
    d = list(denominator)
    while n and n[-1] == 0:
        n.pop()
    quotient = [F(0)] * max(0, len(n) - len(d) + 1)
    while len(n) >= len(d):
        shift = len(n) - len(d)
        coeff = n[-1] / d[-1]
        quotient[shift] = coeff
        for i, x in enumerate(d):
            n[shift + i] -= coeff * x
        while n and n[-1] == 0:
            n.pop()
    return quotient, n


def strict_certificates():
    # log(2)=2*atanh(1/3), positive series and a geometric upper tail.
    log_lower = F(2, 3)
    log_upper = 2 * (F(1, 3) + F(1, 3)**3 / 3)
    log_upper += 2 * F(1, 3)**5 / (5 * (1 - F(1, 9)))
    assert log_lower < log_upper < F(7, 10)
    assert F(7, 5)**2 < 2  # L=1+sqrt(2)>12/5
    k_sq_upper = 8 * F(7, 10) * F(5, 12)**3
    a_sq_upper = F(327, 100)**2 / (4 * F(12, 5) * F(2, 3))
    assert k_sq_upper == F(175, 432)
    assert a_sq_upper == F(106929, 64000)
    bracket_lower = 1 - k_sq_upper * (a_sq_upper + 2) / 6
    assert bracket_lower > F(3, 4)
    # Gaussian tail antiderivatives: (P' - zP)phi.
    def gaussian_derivative(poly):
        out = [F(0)] * (len(poly) + 1)
        for i, x in enumerate(poly):
            if i:
                out[i - 1] += i * x
            out[i + 1] -= x
        return out
    assert gaussian_derivative([F(1)]) == [0, -1]
    assert gaussian_derivative([F(2), 0, F(1)]) == [0, 0, 0, -1]
    # A classical exact polynomial certificate pi<22/7:
    # integral_0^1 x^4(1-x)^4/(1+x^2) dx =22/7-pi>0.
    num = [F(0)] * 4 + [F(1), F(-4), F(6), F(-4), F(1)]
    quotient, remainder = polynomial_division(num, [F(1), 0, F(1)])
    assert remainder == [F(-4)]
    assert sum(x / (i + 1) for i, x in enumerate(quotient)) == F(22, 7)
    # c_j<5/2<(8/5)^2 eventually, eta_j0>49/100 eventually.
    assert F(5, 2) < F(8, 5)**2
    gain_lower = F(149, 100) * F(7, 22) - F(2, 5)
    assert gain_lower == F(163, 2200) > F(1, 16)
    assert gain_lower - F(1, 16) == F(51, 4400)
    report('strict physical first-window sine certificate; bracket >3/4')
    print('EXACT bracket_lower =', bracket_lower)
    report('two-harmonic physical gain witness >1/16 with fixed slack')
    print('EXACT gain_lower =', gain_lower, '; slack =', gain_lower - F(1, 16))


def coalescing_opportunity_coefficients():
    # ell=t, d/c=R. C=q(t)-q(t_d)+lambda(s-v) has coefficient
    # (R-1)t/8. This is ONLY a check of the explicit smooth coefficient;
    # exact optimal values have already been bounded through stopped paths.
    for ratio in (F(11, 10), F(2), F(7, 3), F(10)):
        q_diff_linear = (ratio - 1) / 4
        priced_mean_linear = (1 - ratio) / 8
        assert q_diff_linear + priced_mean_linear == (ratio - 1) / 8
        td_cubic = (ratio - ratio**3) / 12
        assert 2 * td_cubic + ratio**3 / 6 == ratio / 6
    report('coalescing-opportunity coefficient and implicit threshold algebra')
    # m=1/n^2: exact risk lower m A/16 divided by alpha*C <=K A m^(3/2)
    # grows at least n/(16K). Set K=1 just to check cancellation of powers.
    for n in (2, 10, 10**20):
        m = F(1, n*n)
        ratio = (m / 16) / (m / n)
        assert ratio == F(n, 16)
    report('nonuniformity ratio has the exact 1/sqrt(m) scale')


if __name__ == '__main__':
    print('ONE EXACT REPLAY; rational/integer arithmetic only')
    pinned_inputs()
    all_prior_bound()
    stopped_risk_check()
    max_and_integral_countercheck()
    work_and_feasibility()
    common_arm_frontier()
    pell_and_nonresonance()
    strict_certificates()
    coalescing_opportunity_coefficients()
    print('ALL EXACT CHECKS PASSED')
    print('LIMIT: no physical TV optimization, work simulation, Lean, or official acceptance')
