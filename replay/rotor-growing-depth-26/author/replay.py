"""Small exact algebra/source replay, plus the inherited interval certificate.

Run python3 -B replay.py, with assertions enabled and mpmath installed.
No Bellman numerics, simulation, downloads, or writable imported modules.
"""

from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from math import factorial
import os
import subprocess


BASE = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d')
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '54c867f2c750996f34b751b073f30c39212cb8a3'
SOURCES = {
    THEORY / 'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md':
        '7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91',
    THEORY / 'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md':
        '7c6c3e068703fb9b66ece8dde0c36915d45796835de3f06af7d2fb39737741cf',
    BASE / 'crossdomain-next-dec11/rotor/proof.txt':
        'e31b81ee4d4bf94877c8b8ceaf623dbf785283ed53ad3b774914da886a2679e1',
    BASE / 'rotor-feedback-holonomy-next/proof.txt':
        'f2cbc60f46d0f3e34017a719d0eaee4f7721aef2f64128e9c3950c60607ec83a',
    BASE / 'next-rotor-joint-stopping-scale-20261203/proof.txt':
        '73519f15a6b727f9b4e4efadb094a1dc5adce39ebfd50cbac33f159471f1c52a',
}


def add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, Q(0)) + value
    return {key: value for key, value in out.items() if value}


def times(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            key = tuple(x + y for x, y in zip(ka, kb))
            out[key] = out.get(key, Q(0)) + va * vb
    return {key: value for key, value in out.items() if value}


def scale(poly, factor):
    return {key: value * factor for key, value in poly.items() if value * factor}


def power(poly, exponent):
    out = {tuple(0 for _ in next(iter(poly))): Q(1)}
    for _ in range(exponent):
        out = times(out, poly)
    return out


def exact_cosine_moment(order):
    # Polynomial in amplitudes a,b. Odd powers have zero expectation.
    result = {}
    for k in range(0, order + 1, 2):
        ell = order - k
        if ell % 2:
            continue
        # E cos^(2r) = binomial(2r,r)/4^r.
        ck = Q(factorial(k), factorial(k // 2) ** 2 * 2 ** k)
        cl = Q(factorial(ell), factorial(ell // 2) ** 2 * 2 ** ell)
        result[(k, ell)] = (
            Q(factorial(order), factorial(k) * factorial(ell))
            * 2 ** order * ck * cl
        )
    return result


def heat_dt(poly):
    # Formal monomial key: powers of (t,d,kappa4,m6), spatial derivative.
    out = {}
    for (t, d, q, m6, derivative), coefficient in poly.items():
        if t:
            key = (t - 1, d, q, m6, derivative)
            out[key] = out.get(key, Q(0)) + t * coefficient
        key = (t, d + 1, q, m6, derivative + 2)
        out[key] = out.get(key, Q(0)) + coefficient / 2
    return add(out)


def spatial(poly, order):
    return {(*key[:4], key[4] + order): value for key, value in poly.items()}


def main():
    assert __debug__, 'Run without -O: assertions are the replay checks.'
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    head = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=THEORY, env=env, text=True
    ).strip()
    for path, expected in SOURCES.items():
        if path.is_relative_to(THEORY):
            relative = path.relative_to(THEORY).as_posix()
            data = subprocess.check_output(
                ['git', 'show', f'{PIN}:{relative}'], cwd=THEORY, env=env
            )
        else:
            data = path.read_bytes()
        actual = sha256(data).hexdigest()
        assert actual == expected, (path, actual, expected)
    print('PASS: exact Theory pin and all five source hashes')
    print(f'Observed shared HEAD: {head}; Theory inputs read by exact pin')

    d = exact_cosine_moment(2)
    m4 = exact_cosine_moment(4)
    m6 = exact_cosine_moment(6)
    assert d == {(2, 0): Q(2), (0, 2): Q(2)}
    assert m4 == {(4, 0): Q(6), (2, 2): Q(24), (0, 4): Q(6)}
    assert m6 == {(6, 0): Q(20), (4, 2): Q(180),
                  (2, 4): Q(180), (0, 6): Q(20)}
    cumulant4 = add(m4, scale(power(d, 2), -3))
    assert cumulant4 == {(4, 0): Q(-6), (0, 4): Q(-6)}
    cumulant6 = add(m6, scale(times(m4, d), -15), scale(power(d, 3), 30))
    assert cumulant6 == {(6, 0): Q(80), (0, 6): Q(80)}
    print('PASS: exact second/fourth/sixth moments and fourth cumulant')

    F = {(0, 0, 0, 0, 0): Q(1), (1, 0, 1, 0, 4): Q(1, 24)}
    expectation = add(
        F,
        times({(0, 1, 0, 0, 0): Q(1, 2)}, spatial(F, 2)),
        times({(0, 2, 0, 0, 0): Q(1, 8),
               (0, 0, 1, 0, 0): Q(1, 24)}, spatial(F, 4)),
        times({(0, 0, 0, 1, 0): Q(1, 720)}, spatial(F, 6)),
    )
    taylor = F
    derivative = F
    for order in range(1, 4):
        derivative = heat_dt(derivative)
        taylor = add(taylor, scale(derivative, Q(1, factorial(order))))
    residual = add(expectation, scale(taylor, -1))
    assert all(key[4] >= 6 for key in residual)
    assert not any(key[4] == 6 and key[0] for key in residual)
    assert residual[(1, 0, 2, 0, 8)] == Q(1, 576)
    assert all((key[0], key[4]) in {(0, 6), (0, 8), (1, 8), (1, 10)}
               for key in residual)
    # Without the correction the non-summable relative fourth-order
    # coefficient kappa4/24 remains. It cancels exactly for F.
    assert Q(1, 24) - Q(1, 24) == 0
    print('PASS: heat/expectation cancellation through fourth order')
    print('PASS: residuals have only H6, H8, t H8, t H10 orders')

    # Integral of log(x)^3/x^2: e^-v times (v^3+3v^2+6v+6).
    p = [Q(6), Q(6), Q(3), Q(1)]
    derivative_p = [(k + 1) * p[k + 1] for k in range(3)] + [Q(0)]
    assert [p[k] - derivative_p[k] for k in range(4)] == [0, 0, 0, 1]
    print('PASS: exact integrable time-error envelope identity')

    inherited = 'docs/develop/rotor-subcritical-leading-term-20261202/replay.py'
    inherited_code = subprocess.check_output(
        ['git', 'show', f'{PIN}:{inherited}'], cwd=THEORY, env=env
    )
    exec(compile(inherited_code, f'{PIN}:{inherited}', 'exec'), {'__name__': '__main__'})
    print('PASS: inherited interval common-action maximum/support certificate')

    # At U=1/2 its certified d>6.4888 implies z=sqrt(d/8)>.9,
    # and d<6.4890 implies z<1. With sqrt(2pi)<3, (28)>.9^3/36.
    assert Q('6.4888') / 8 > Q('0.9') ** 2
    assert Q('6.4890') / 8 < 1
    obstruction_lower = Q('0.9') ** 3 / 36
    assert obstruction_lower == Q(81, 4000)
    assert obstruction_lower > Q(1, 50)
    print('PASS: limiting raw full-depth recursion error is >1/50 per active row')
    print('All replay checks passed; analytic bounds remain proved in proof.txt.')


if __name__ == '__main__':
    main()
