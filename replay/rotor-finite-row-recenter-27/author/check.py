#!/usr/bin/env python3
"""Finite algebra and finite-row recentering checks; standard library only.

This is not a verification of the infinite policy supremum or a simulation
of the exponentially long physical experiment. Adapted explicitly from the preserved sibling independent audit replay; it does not import or execute that file.
Run with python3 -B to avoid bytecode artifacts.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path
import subprocess

ROOT = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '432baf5b31db3e2966de0128c4427d8cc401b53a'
HERE = Path(__file__).resolve().parent
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')


def source_checks():
    expected = {
        'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md':
        '7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91',
        'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md':
        'df9e3fb7050fac41433a7abbc84d46b85479667bd889ff5868060f914b5f3d64',
        'replay/rotor-growing-depth-26/author/proof.txt':
        '18db6a562c685eb36974d65e34199a16fe6e262f4e86b31d65c918289f590293',
        'replay/rotor-growing-depth-26/audit/review.txt':
        '5ac0a48c2b8f52b2de8a6c0791f9b9ca06d8f73224526d0c48d94730093d89f6',
    }
    result = {}
    for path, wanted in expected.items():
        data = subprocess.check_output(
            ['git', 'cat-file', 'blob', PIN + ':' + path], cwd=ROOT, env=ENV)
        actual = hashlib.sha256(data).hexdigest()
        assert actual == wanted, path
        result[path] = actual
    return result


# An asymmetric three-outcome experiment and its arm reversal. Every
# likelihood square root is rational, so all Bellman assertions are exact.
# These are algebra test channels, not replacements for the rotor kernels.
C = ((F(1, 14), F(9, 14), F(3, 14), F(3)),
     (F(4, 14), F(1, 14), F(2, 14), F(1, 2)),
     (F(9, 14), F(4, 14), F(6, 14), F(2, 3)))
R = tuple((p1, p0, weight, 1 / ratio) for p0, p1, weight, ratio in C)
WINDOWS = ((F(1, 3), (C, R)), (F(2, 3), (R, C)))


def H(channel, f, q):
    return sum(weight * f(q * ratio) for _, _, weight, ratio in channel)


def P(f, q):
    return sum(mt * H(menu[0], f, q) for mt, menu in WINDOWS)


def T(f, q):
    return sum(mt * min(H(c, f, q) for c in menu) for mt, menu in WINDOWS)


@lru_cache(None)
def rho(n, q):
    return min(q, 1 / q) if n == 0 else T(lambda s: rho(n - 1, s), q)


@lru_cache(None)
def ref(n, q):
    return min(q, 1 / q) if n == 0 else P(lambda s: ref(n - 1, s), q)


@lru_cache(None)
def risk(n, q):
    if n == 0:
        return min(F(1), q * q) / (1 + q * q)
    return sum(mt * min(sum((p0 + q*q*p1) / (1 + q*q)
                               * risk(n - 1, q * ratio)
                               for p0, p1, _, ratio in c)
                        for c in menu) for mt, menu in WINDOWS)


@lru_cache(None)
def source(n, q):
    return P(lambda s: rho(n - 1, s), q) - rho(n, q)


@lru_cache(None)
def propagated_source(power, n, q):
    if power == 0:
        return source(n, q)
    return P(lambda s: propagated_source(power - 1, n, s), q)


def exact_kernel_checks():
    qs = (F(1, 5), F(1, 2), F(1), F(3, 2), F(3), F(7))
    for c in (C, R):
        assert sum(p0 for p0, _, _, _ in c) == 1
        assert sum(p1 for _, p1, _, _ in c) == 1
        for p0, p1, weight, ratio in c:
            assert weight**2 == p0 * p1 and ratio**2 == p1 / p0
        for q in qs:
            assert H(c, lambda s: s, q) == q
            assert H(c, lambda s: 1 / s, q) == 1 / q
    mass = P(lambda s: F(1), F(1))
    assert mass == F(11, 14) and mass != 1
    strict_after_window = 0
    tests = 0
    for q in qs:
        f = lambda s: rho(0, s)
        before = min(sum(mt * H(menu[a], f, q) for mt, menu in WINDOWS)
                     for a in range(2))
        after = T(f, q)
        assert after <= before
        strict_after_window += after < before
        for n in range(1, 5):
            assert risk(n, q) == rho(n, q) / (q + 1 / q)
            delta = ref(n, q) - rho(n, q)
            assert delta >= 0 and source(n, q) >= 0
            assert delta == sum(propagated_source(n-k, k, q)
                                for k in range(1, n+1))
            tests += 1
    assert strict_after_window > 0
    # Integral of rho_0 is 4; convolution multiplies this by mass^n.
    # This exact coefficient is also used in the analytic detuning lower bound.
    return {'exact_posterior_horizon_instances': tests,
            'strict_after_first_window_instances': strict_after_window,
            'hellinger_mass': str(mass),
            'reference_integral_at_depth_4': str(4 * mass**4)}


def rare_mass_checks():
    # Both laws agree off E and give E precisely the same mass.
    # Exact arithmetic includes probabilities far below floating-point range.
    for exponent in (1, 80, 5000):
        p = F(1, 10**exponent)
        law = (1-p, p/3, 2*p/3)
        erased = (1-p, p/2, p/2)
        tv = sum(abs(a-b) for a, b in zip(law, erased)) / 2
        assert tv == p / 6
        # Algebra for qtilde <= h-c*p_small + 2*h*(r+eta).
        q, small, c, r, eta = p/2, p/4, F(1, 20), F(1, 16), F(1, 100)
        h = (1-r)*q + c*small
        qtilde = q + eta*h
        assert qtilde <= h-c*small + 2*h*(r+eta)
    return {'exact_rare_exponents': [1, 80, 5000],
            'conditional_tv_scaling': 'TV=p/6, not an additive sqrt(p) error'}


def trig(x):
    # All uses have |x|<8; Taylor series with Decimal guard digits suffice.
    sin_term, cos_term = x, D(1)
    sn, cs = sin_term, cos_term
    k = 1
    while True:
        sin_term *= -x*x / D((2*k)*(2*k+1))
        cos_term *= -x*x / D((2*k-1)*(2*k))
        old = sn, cs
        sn, cs = sn + sin_term, cs + cos_term
        if old == (sn, cs):
            return sn, cs
        k += 1


def bisection(derivative, lo, hi):
    assert derivative(lo) > 0 and derivative(hi) < 0
    for _ in range(240):
        mid = (lo+hi)/2
        if derivative(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def pair_mul(x, y):
    return x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def original_frequency(j, k):
    pair = (1, 0)
    for _ in range(j-k):
        pair = pair_mul(pair, (-1, 1))  # L^{-1} = -1+sqrt(2)
    a, bb = ((-1)**j * u for u in pair)
    m = -bb
    return m, a+m


def detuning_checks():
    with localcontext() as ctx:
        ctx.prec = 90
        L = 1 + D(2).sqrt()
        Delta = 2 * D(2).sqrt()
        ln2 = D(2).ln()
        eta = (-L*L*ln2).exp()
        def deriv(theta):
            return 2*trig(theta)[0] + 4*eta*L*trig(L*theta)[0]
        star = bisection(deriv, D('3.22648'), D('3.22650'))
        sn, cs = trig(star)
        sl, cl = trig(L*star)
        curvature = 2*cs + 4*eta*L*L*cl
        beta_prime = 4 * (ln2/L*sn + (sn+star*cs)/(2*L**2)
                          -2*ln2*eta*sl-eta/L**3*(sl+L*star*cl))
        coefficient = -beta_prime**2 / (2*curvature)
        assert sn < 0 and cs < 0 and sl > 0 and cl > 0
        assert beta_prime < 0 and curvature < D('-1.57') and coefficient > 0
        rates = []
        for j in (4, 5, 8, 9, 12):
            eps = D(-1)**j * L**(-2*j)
            def components():
                for k in (0, -1):
                    m, n = original_frequency(j, k)
                    attenuation = (-Delta**2 * ln2/L * L**(-2*j) * m*n).exp()
                    phase_rate = Delta/L * abs(n) * L**(-j)
                    if k == 0:
                        eta_closed = D('0.5') * (2*ln2/L*eps+ln2/L**2*eps**2).exp()
                        phase_closed = 1+eps/L**2
                    else:
                        eta_closed = eta * (-2*ln2/L*eps+ln2/L**4*eps**2).exp()
                        phase_closed = L*(1-eps/L**4)
                    assert abs(attenuation-eta_closed) < D('1e-75')
                    assert abs(phase_rate-phase_closed) < D('1e-75')
                    yield attenuation, phase_rate
            terms = tuple(components())
            def fj(theta):
                return sum(2*(1+at*at-2*at*trig(pr*theta)[1]) for at, pr in terms)
            def fjprime(theta):
                return sum(4*at*pr*trig(pr*theta)[0] for at, pr in terms)
            optimum = bisection(fjprime, D('3.1416'), D('3.27'))
            deficit = fj(optimum)-fj(star)
            ratio = deficit / eps**2
            assert deficit > 0
            assert abs(ratio-coefficient) < D('0.01')
            rates.append({'j': j, 'rate_deficit': format(deficit, '.12E'),
                          'deficit_over_L_to_minus_4j': format(ratio, '.12f')})
        return {'theta_star': format(star, '.18f'),
                'I_second_derivative': format(curvature, '.18f'),
                'beta_prime': format(beta_prime, '.18f'),
                'positive_detuning_coefficient': format(coefficient, '.18f'),
                'original_integer_frequency_checks': rates,
                'status': 'Decimal diagnostics; the nonzero sign and asymptotic lower bound are proved analytically in audit.txt'}



def evidence_checks():
    expected = {
        'rotor-centered-full-feedback/proof.txt':
        '9b6006df0d3ae99fec38d808a26fbe4730820d135abe23121d90a47b3ebe9d79',
        'rotor-centered-full-feedback-audit/audit.txt':
        '67dcf215543e569d55bbae7b76bec23dddc023e0a249e909069e2a242cddbfc5',
        'rotor-centered-full-feedback-audit/independent_check.py':
        '537856fd6c5acf314ac64b607fd4070facd222f1bbbee1d423e990974ead7a48',
        'rotor-centered-full-feedback-audit/independent_check.json':
        '8abf7067761ddece5b8492797e68eb36d516023c96a34f5e81f0f6fd855d3895',
    }
    for name, wanted in expected.items():
        assert hashlib.sha256((HERE.parent / name).read_bytes()).hexdigest() == wanted
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, env=ENV).decode().strip()
    # Other sessions may advance the common checkout; only explicit pinned blobs
    # are authoritative mathematical inputs. Do not require or mutate HEAD.
    status = subprocess.check_output(['git', 'status', '--porcelain'], cwd=ROOT, env=ENV).decode()
    return {'preserved_sha256': expected, 'observed_common_checkout_head': head,
            'pinned_blob_authority': PIN, 'checkout_clean_at_check': not bool(status),
            'git_mutations_by_this_attempt': False}


def integer_basis_checks():
    rows = []
    for j in range(2, 16):
        m0, n0 = original_frequency(j, 0)
        m1, n1 = original_frequency(j, -1)
        determinant = m0 * n1 - m1 * n0
        assert abs(determinant) == 1
        rows.append({'j': j, 'frequencies': [[m0, n0], [m1, n1]], 'determinant': determinant})
    return rows


def multiply_laurent(p, q):
    ans = {}
    for (i, j), a in p.items():
        for (k, l), b in q.items():
            ans[i+k, j+l] = ans.get((i+k, j+l), F(0)) + a*b
    return ans


def parity_checks():
    # D=2a cos(u)+2b cos(v); Haar integration is constant coefficient.
    a, b = F(3, 2), F(1)
    polynomial = {(1, 0): a, (-1, 0): a, (0, 1): b, (0, -1): b}
    power = {(0, 0): F(1)}
    moments = {}
    for k in range(1, 7):
        power = multiply_laurent(power, polynomial)
        moments[k] = power.get((0, 0), F(0))
    assert all(moments[k] == 0 for k in (1, 3, 5))
    assert moments[2] == 2*(a*a+b*b)
    assert moments[4] == 6*(a**4+b**4)+24*a*a*b*b
    assert moments[6] == 20*(a**6+b**6)+180*(a**4*b*b+a*a*b**4)
    variance = moments[2]
    assert moments[4]-3*variance**2 == -6*(a**4+b**4)
    return {'exact_haar_moments': {k: str(v) for k, v in moments.items()},
            'signed_fifth_moment_cancellation': True}


def optimizer_counterexample():
    channels = {
        'A': ((F(81,100), F(9,100), F(27,100), F(1,3)),
              (F(9,100), F(81,100), F(27,100), F(3)),
              (F(10,100), F(10,100), F(10,100), F(1))),
        'B': ((F(64,100), F(1,100), F(8,100), F(1,8)),
              (F(1,100), F(64,100), F(8,100), F(8)),
              (F(35,100), F(35,100), F(35,100), F(1)))
    }
    result = {}
    for name, ch in channels.items():
        assert sum(p0 for p0, _, _, _ in ch) == 1
        assert sum(p1 for _, p1, _, _ in ch) == 1
        for p0, p1, weight, ratio in ch:
            assert p0 > 0 and p1 > 0
            assert weight*weight == p0*p1
            assert ratio*ratio == p1/p0
        mass = sum(weight for _, _, weight, _ in ch)
        bayes_risk = sum(min(p0,p1) for p0, p1, _, _ in ch)/2
        assert H(ch, lambda q: min(q,1/q), F(1))/2 == bayes_risk
        result[name] = {'mass': mass, 'risk': bayes_risk, 'gain': F(1,2)-bayes_risk}
    assert result['B']['mass'] < result['A']['mass']
    assert result['A']['risk'] < result['B']['risk']
    assert result['A']['gain']-result['B']['gain'] == F(9,200)
    # Integrated rho at a fixed action is exactly four times its mass.
    assert 4*result['B']['mass'] < 4*result['A']['mass']
    return {'channels': {n: {k:str(v) for k,v in r.items()} for n,r in result.items()},
            'same_actual_work_chance': 'Phi(1/2)',
            'strict_gain_cost_ratio_gap': '9/(200 Phi(1/2))',
            'scope': 'Auxiliary finite positive channel with independent latent Gaussian work, not a rotor counterexample.'}


def gaussian_correction_checks():
    import math
    def R(v):
        return math.erfc(math.sqrt(v)/(2*math.sqrt(2)))/2
    def Rp(v):
        return -math.exp(-v/8)/(4*math.sqrt(2*math.pi*v))
    diagnostics = []
    # Exact Hellinger Gaussian steps of variance w I + w^2 c.
    # log mass = -(w I+w^2 c)/8, so a=-c/8, e=0.
    for U, I, c in ((0.5, 6.5, 0.3), (0.75, 2.0, -0.4)):
        v = U*I
        G = 2*math.exp(v/8)*R(v)
        Gprime = 2*math.exp(v/8)*(Rp(v)+R(v)/8)
        coefficient = U*math.exp(-v/8)/2*(-c*G/8+c*Gprime)
        assert abs(coefficient-U*c*Rp(v)) < 1e-14
        for w in (1e-2, 1e-3, 1e-4):
            error = R(v+U*c*w)-R(v)-w*coefficient
            assert abs(error) < w*w
            diagnostics.append({'U':U, 'w':w, 'error_over_w_squared':error/(w*w)})
    # Exact completion of the square in the rate-loss optimization.
    for w in (F(1,10),F(1,1000),F(1,1000000)):
        for z in (F(0),F(1,3),F(1),w/F(2)):
            assert z*z-w*z == (z-w/2)**2-w*w/4
    return {'exact_square_completion': True, 'gaussian_normalization_diagnostics': diagnostics}


if __name__ == '__main__':
    result = {'PASS': True, 'theory_pin': PIN,
              'input_sha256': source_checks(), 'evidence': evidence_checks(),
              'exact_kernel_checks': exact_kernel_checks(),
              'rare_mass_checks': rare_mass_checks(),
              'original_integer_basis': integer_basis_checks(),
              'finite_row_detuning': detuning_checks(),
              'signed_odd_moment_parity': parity_checks(),
              'optimizer_counterexample': optimizer_counterexample(),
              'risk_correction_checks': gaussian_correction_checks(),
              'proof_sha256': hashlib.sha256((HERE/'proof.txt').read_bytes()).hexdigest(),
              'replay_provenance': 'Adapted from preserved rotor-centered-full-feedback-audit/independent_check.py, with new checks; no sibling program imported or executed.',
              'limitations': ['No astronomical physical row is simulated and no physical exact mass argmin is numerically certified.',
                             'Analytic uniform Fourier, source-limit and optimization estimates are proved in proof.txt, not by these finite checks.',
                             'No feedback-tail-vanishing or pointwise full-horizon upper is certified.',
                             'This is an author consistency replay, not independent mathematical acceptance.']}
    print(json.dumps(result, indent=2, sort_keys=True))
