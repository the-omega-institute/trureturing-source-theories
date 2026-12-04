"""Directed integer logarithms, with a positive arctanh-series remainder.

This replaces large Fraction powers, not the mathematical logarithm bound.
No binary floating point is used.  See proof.txt for the error argument.
"""
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
from pathlib import Path

T = 10**30
N = 32


def up(n, d):
    return -((-n)//d)


def reduced_log(x):
    assert 1 <= x <= 2
    if x == 1:
        return Q(0), Q(0)
    z = (x-1)/(x+1)
    zl, zh = z.numerator*T//z.denominator, up(z.numerator*T,z.denominator)
    ql, qh = zl*zl//T, up(zh*zh,T)
    pl, ph = zl, zh
    lo = hi = 0
    for j in range(N):
        lo += 2*pl//(2*j+1)
        hi += up(2*ph,2*j+1)
        pl, ph = pl*ql//T, up(ph*qh,T)
    # z <= 1/3, so sum_{j=N}^infty 2*z^(2j+1)/(2j+1)
    # <= 2*3^(-65)/(65*(1-1/9)) = 9/(260*3^65).
    hi += up(9*T,260*3**65)
    return Q(lo,T), Q(hi,T)


LOG2 = reduced_log(Q(2))


@lru_cache(maxsize=8192)
def fixed_logs(x):
    x = Q(x)
    assert x > 0
    n, d = x.numerator, x.denominator
    k = n.bit_length()-d.bit_length()
    if k >= 0:
        x /= 2**k
    else:
        x *= 2**(-k)
    if x < 1:
        x *= 2
        k -= 1
    assert 1 <= x <= 2
    lo, hi = reduced_log(x)
    a, b = LOG2 if k >= 0 else LOG2[::-1]
    return lo+k*a, hi+k*b


def reference_log(x):
    """Independent exact 48-term Fraction reference, used in the audit only."""
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x > 2:
        x /= 2
        k += 1
    def series(y):
        z = (y-1)/(y+1)
        p = z
        s = Q(0)
        for j in range(48):
            s += 2*p/(2*j+1)
            p *= z*z
        return s,s+2*p/(97*(1-z*z))
    lo,hi = series(x)
    a,b = series(Q(2))
    if k < 0:
        a,b = b,a
    return lo+k*a,hi+k*b


def arithmetic_audit():
    values = [Q(1),Q(2),Q(4097,4096),Q(1,10**24),Q(1,2),Q(1,1000),
              Q(10**24-1,10**24),Q(3,2)]
    values += [Q(i,19) for i in range(1,39)]
    maximum = Q(0)
    for x in values:
        lo,hi = fixed_logs(x)
        a,b = reference_log(x)
        # Containment of a much tighter independent rational enclosure.
        assert lo <= a <= b <= hi
        maximum = max(maximum,hi-lo)
    assert maximum < Q(1,10**25)
    return dict(status='PASS',method='32-term integer directed arctanh, scale 10^30',
                universal_reduced_tail='9/(260*3^65)',
                independent_fraction_reference_terms=48,
                reference_containment_cases=len(values),
                maximum_tested_width=str(maximum),
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                decisions='integer/rational only; tests supplement the analytic remainder proof')


def install_fast_logs(namespace):
    # The preserved formulas resolve these global names at runtime.
    namespace['logs'] = fixed_logs
    cold = namespace['COLD']
    cold.log_point = fixed_logs
    cold.hpoint.__wrapped__.__globals__['log_point'] = fixed_logs
    cold.I.log.__globals__['log_point'] = fixed_logs

