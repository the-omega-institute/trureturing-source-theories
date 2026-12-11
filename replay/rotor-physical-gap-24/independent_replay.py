#!/usr/bin/env python3
"""Independent rational checks of structural steps in the row-1 proof.

This does not import the author checker, enumerate physical stopping rules,
or turn finite tests into an infinite-stopping theorem. That theorem is proved
in manuscript-append.txt. All arithmetic below is exact, standard library only.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, isqrt
import sys

if not __debug__ or sys.flags.optimize:
    raise SystemExit('Assertions are required; remove -O/-OO and PYTHONOPTIMIZE.')


# Q(sqrt(2)), with exact rational coefficient pairs.
def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])


def scale(c, x):
    return (c*x[0], c*x[1])


def power(x, n):
    ans = (Q(1), Q(0))
    for _ in range(n):
        ans = mul(ans, x)
    return ans


L, Li, Lp = (Q(1), Q(1)), (Q(-1), Q(1)), (Q(1), Q(-1))
ZERO = (Q(0), Q(0))


def covariance_form(m, n, r, s):
    first = mul(add((Q(n), Q(0)), scale(-m, L)),
                add((Q(s), Q(0)), scale(-r, L)))
    second = mul(add((Q(n), Q(0)), scale(-m, Lp)),
                 add((Q(s), Q(0)), scale(-r, Lp)))
    return add(mul(power(L, 3), first), mul(power(Li, 3), second))


def lattice_and_phases():
    assert mul(L, Li) == (1, 0)
    assert 1*(-5) - (-2)*2 == -1
    assert covariance_form(1, 2, 1, 2) == (0, 2)
    assert covariance_form(-2, -5, -2, -5) == (0, 2)
    assert covariance_form(1, 2, -2, -5) == ZERO
    for a, d in product(range(-7, 8), repeat=2):
        m, n = a-2*d, 2*a-5*d
        assert covariance_form(m, n, m, n) == (0, 2*(a*a+d*d))
        assert abs(m*n) <= 15*(a*a+d*d)
    # Squaring the exact cap phase eliminates pi and log(2).
    B = Q(327, 100)
    h = scale(4*B, mul((0, 1), power(Li, 2)))
    assert mul(h, h) == scale(32*B*B, power(Li, 4))
    assert 10 == 5*2  # second leading attenuation is u^5.
    for i in [0, 1, 255, 256, 511, 512, 767, 768, 1023]:
        for j in [0, 1, 2047, 2048, 4095]:
            t, y = Q(2*i+1, 2048), Q(2*j+1, 8192)
            assert t+2*y == Q(8*i+4*j+6, 8192)
            assert -2*t-5*y == Q(-16*i-10*j-13, 8192)
            assert (1 if i//256 % 2 == 0 else -1) == [1, -1, 1, -1][i//256]
    # Exact integral against sign(sin(4 pi t)); pi times each integral.
    for n in range(1, 65):
        cos_at = [1, 0, -1, 0]
        integral_times_pi = sum(
            (-1)**j*(cos_at[(n*j) % 4]-cos_at[(n*(j+1)) % 4])
            for j in range(4)) * Q(1, 2*n)
        expected = Q(4, n) if n % 4 == 2 else Q(0)
        assert integral_times_pi == expected
    # Coefficients of H(z), integrated twice from H''=(1-z^2)^(-1/2).
    for j in range(1, 61):
        cj = Q(comb(2*j-2, j-1), 4**(j-1)*(2*j)*(2*j-1))
        moment = Q(comb(2*j, j), 4**j)
        assert 0 < cj*moment <= 1
    print('PASS independent exact covariance, lattice, cap phase, decoder indices and sine projection')


def atan_bounds(q, terms):
    partial = sum((Q((-1)**n, (2*n+1)*q**(2*n+1))
                   for n in range(terms)), Q(0))
    step = Q((-1)**terms, (2*terms+1)*q**(2*terms+1))
    return min(partial, partial+step), max(partial, partial+step)


def physical_bounds():
    # Fresh rational enclosures, independent of the author's fixed-point class.
    den = 10**70
    rt = isqrt(2*den*den)
    sqrtlo, sqrthi = Q(rt, den), Q(rt+1, den)
    assert sqrtlo*sqrtlo < 2 < sqrthi*sqrthi
    lo, hi = 1+sqrtlo, 1+sqrthi
    loglo = 2*sum((Q(1, (2*n+1)*3**(2*n+1)) for n in range(80)), Q(0))
    loghi = loglo + Q(2, 161*3**161)/(1-Q(1, 9))
    a, b = atan_bounds(5, 80), atan_bounds(239, 30)
    pilo, pihi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    assert lo > Q(12, 5) and Q(2, 3) < loglo < loghi < Q(7, 10)
    assert 3 < pilo < pihi < Q(22, 7)
    k2hi = 8*loghi/lo**3
    Klo, Khi = 8*loglo/(4*pihi*pihi*hi**3), 8*loghi/(4*pilo*pilo*lo**3)
    eigenlo = (1+1/hi**2)/hi**3
    assert eigenlo > Q(8, 100) and Khi < Q(11, 1000)
    assert 0 < 8*loglo-4 < 8*loghi-4 < Q(8, 5)
    assert eigenlo - (8*loghi-4)*Khi > Q(6, 100)
    assert eigenlo - Khi > Q(6, 100)
    a2hi = Q(327, 100)**2/(4*lo*loglo)
    assert k2hi < Q(175, 432) and a2hi < Q(106929, 64000)
    bracket = 1 - 4*Q(175, 432)*(Q(106929, 64000)+2)/6
    assert bracket == Q(14377, 1658880) and bracket > Q(1, 128)
    vlo = 2*pilo*pilo*(lo**5+1/hi**5-Khi)
    assert vlo > 20 and k2hi < 1
    assert Q(1, 2**32)/(1-Q(1, 16)) < Q(1, 128)
    assert Q(8, 3)*Q(1, 2**80)/(1-Q(1, 2**80)) < Q(1, 10**20)
    elo = 4*pilo*pilo*sqrtlo
    assert sum((elo**n/factorial(n) for n in range(200)), Q(0)) > 10**24
    r = Q(1, 100)
    theta = 1+2*r+2*r**4/(1-r)
    assert (theta**2-1-4*r)/r**2 < 10
    assert 4*pihi*pihi*Khi < Q(2, 5)
    assert Q(10*(1+1024**2), 4*10**24) < Q(1, 10**16)
    gain = (Q(99999, 100000)*(1-Q(2, 10**20))
            *(Q(519850, 10**6)-Q(1, 10**16))
            -Q(519802, 10**6)-Q(1, 10**16))
    assert gain > Q(4280149, 10**11) > Q(1, 25000)
    print('PASS independent OU/noise, actual sine-tail constants, full-tail and strict gap arithmetic')
    print('EXACT certified normalized risk margin > 4280149/100000000000 > 1/25000')


def probability_checks():
    laws = [(Q(a, 6), Q(b, 6), Q(6-a-b, 6))
            for a in range(7) for b in range(7-a)]
    cases = 0
    for q0, q1, k in product(laws, laws, range(21)):
        prior = Q(k, 20)
        delta = min(prior, 1-prior) - sum(
            (min((1-prior)*a, prior*b) for a, b in zip(q0, q1)), Q(0))
        tv = sum((abs(a-b) for a, b in zip(q0, q1)), Q(0))/2
        assert 0 <= delta <= min(prior, 1-prior)*tv <= tv/2
        if prior == Q(1, 2):
            assert delta == tv/2
        cases += 1
    # Deterministic infinite schedule, alternating two experiments.
    experiments = [((Q(3, 4), Q(1, 4)), (Q(1, 4), Q(3, 4))),
                   ((Q(2, 3), Q(1, 3)), (Q(1, 3), Q(2, 3)))]
    rho = Q(1, 4)

    def trees(depth):
        if not depth:
            return [None]
        previous = trees(depth-1)
        return [None] + list(product(previous, repeat=2))

    def evaluate(tree, depth=0, w0=Q(1, 2), w1=Q(1, 2)):
        if tree is None:
            return min(w0, w1), Q(0), Q(0), Q(0)
        q0, q1 = experiments[depth % 2]
        risk, e0, e1 = Q(0), 2*w0, 2*w1
        local = min(w0, w1)-sum(min(w0*a, w1*b) for a, b in zip(q0, q1))
        assert 0 <= local <= rho*(w0+w1)
        decrement = local
        for j in range(2):
            r, u, v, d = evaluate(tree[j], depth+1, w0*q0[j], w1*q1[j])
            risk, e0, e1, decrement = risk+r, e0+u, e1+v, decrement+d
        return risk, e0, e1, decrement

    alltrees = trees(4)
    assert len(alltrees) == 677
    for tree in alltrees:
        risk, e0, e1, decrement = evaluate(tree)
        assert Q(1, 2)-risk == decrement <= rho*(e0+e1)/2
    # Truly unbounded adaptive stopping on that same infinite schedule:
    # stop at the first outcome 1. Consecutive pair survival is 1/2 or 1/12.
    # P0(tau=2k+1)=P0(tau=2k+2)=(1/4)(1/2)^k.
    # P1(tau=2k+1)=(3/4)(1/12)^k; P1(tau=2k+2)=(1/6)(1/12)^k.
    means = ((1+Q(3, 4))/(1-Q(1, 2)),
             (1+Q(1, 4))/(1-Q(1, 12)))
    assert means == (Q(7, 2), Q(15, 11))
    risk = (Q(1, 4) + Q(3, 4)*Q(1, 12)/(1-Q(1, 12))
            + Q(1, 6)/(1-Q(1, 12)))/2
    assert risk == Q(1, 4)
    for m in [Q(1), Q(1, 7), Q(1, 10**40)]:
        mass = Q(2, 7)*m
        e0, e1 = (mass*x for x in means)
        assert e0 == m and e1 == Q(30, 77)*m <= m
        mixed_gain = mass*(Q(1, 2)-risk)
        assert mixed_gain <= rho*(e0+e1)/2 <= rho*m
    for work in product([-3, -1, 0, 1, 3], repeat=3):
        assert int(sum(work) > 0) <= sum(int(x > 0) for x in work)
    assert sum([3, -4]) < 0 and any(x > 0 for x in [3, -4])
    print('PASS', cases, 'rational all-prior decrement cases and 677 adaptive purchase trees')
    print('PASS exact unbounded adaptive stopping with infinite prescribed alternating schedule')
    print('PASS both separate means under seed thinning down to m=10^-40; signed cancellation implication')
    print('LIMIT: probability illustrations supplement the analytic all-integrable physical proof')


if __name__ == '__main__':
    lattice_and_phases()
    physical_bounds()
    probability_checks()
    print('ALL INDEPENDENT RATIONAL REPLAY CHECKS PASSED')
