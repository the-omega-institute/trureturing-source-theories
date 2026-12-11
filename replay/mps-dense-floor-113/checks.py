"""Compact independent checks for §113; Python standard library only.

Finite exact identities and numerical diagnostics support the written
uniform proof; they do not certify its asymptotic quantifiers by sampling.
"""
from fractions import Fraction as Q
from itertools import product
from math import cosh, exp, factorial, isclose, log, log1p, sinh, sqrt
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
P = Q(1, 100)
count = 0


def check(ok):
    global count
    assert ok
    count += 1


def coefficients(t, zero, step):
    values = {0: Q(1)}
    for _ in range(t):
        new = {}
        for m, value in values.items():
            for d, w in [(-1, step), (0, zero), (1, step)]:
                new[m+d] = new.get(m+d, Q(0)) + value*w
        values = new
    return values


def multinomial(t, m, zero, step):
    result = Q(0)
    for nm in range(t+1):
        np = nm+m
        nz = t-np-nm
        if np >= 0 and nz >= 0:
            result += (factorial(t)//(factorial(np)*factorial(nm)*factorial(nz))
                       * zero**nz * step**(np+nm))
    return result


def compositions(t):
    # Every positive-length true segmentation, including all singletons.
    for cuts in product([False, True], repeat=t-1):
        out, length = [], 1
        for cut in cuts:
            if cut:
                out.append(length)
                length = 1
            else:
                length += 1
        yield out+[length]


def logadd(*values):
    top = max(values)
    return top + log(sum(exp(v-top) for v in values))


def log_coefficients(t, zero, step):
    values = [0.0]
    lz, ls = log(zero), log(step)
    for _ in range(t):
        padded = [float('-inf')]*2+values+[float('-inf')]*2
        values = [logadd(padded[i]+ls, padded[i+1]+lz, padded[i+2]+ls)
                  for i in range(len(values)+2)]
    return values


def rate(q, x):
    x = abs(x)
    if x == 0:
        return 0.0
    if x == 1:
        return log(2/q)
    tilt = log(x*(1-q)+sqrt(x*x*(1-q)**2+q*q*(1-x*x)))-log(q*(1-x))
    return x*tilt-logadd(log(1-q), log(q/2)+tilt, log(q/2)-tilt)


def inverse_rate(q, u):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo+hi)/2
        if rate(q, mid) < u:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def j_formula(p, c, u):
    lp = log(2/p)
    if u <= 0:
        return 0.0
    if u < lp:
        return 2*rate(c, inverse_rate(p, u))
    return 2*log(2/c)+2*(u-lp)


def softplus(h):
    return max(h, 0)+log1p(exp(-abs(h)))


# Read native retained source directly; no second manuscript/CAS copy is needed.
# Installed in replay/mps-dense-floor-113, the default is the repository root.
# During audit: python3 -B checks.py /path/to/source-theories
audit = json.loads((HERE/'source-pin-audit.json').read_text())
source_repo = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[1]
source_bytes = (source_repo/audit['manuscript']).read_bytes()[:audit['manuscript_bytes']]
check(audit['pin'] == 'b348fc5a886751be32e7018f08864d5f4179fc18')
check(hashlib.sha256(source_bytes).hexdigest() == audit['manuscript_sha256'])
check(hashlib.sha256(source_bytes[audit['section112_start_byte']:]).hexdigest()
      == audit['section112_sha256'])
for label, row in audit['claims'].items():
    raw = (source_repo/'Meta/Digestion/atoms/sha256'/row['atom']).read_bytes()
    check(hashlib.sha256(raw).hexdigest() == row['atom'])
    check(source_bytes[row['start_byte']:row['end_byte']] == raw)
check('\\tag{112.22}' in
      (source_repo/'Meta/Digestion/atoms/sha256'/audit['claims']['112.7']['atom']).read_text())

for a in [Q(1, 20), Q(12, 25), Q(49, 100), Q(3, 4)]:
    f, c = a+P, P/(a+P)
    for t in range(1, 9):
        pp = coefficients(t, 1-P, P/2)
        rr = coefficients(t, a, P/2)
        cc = coefficients(t, 1-c, c/2)
        check(sum(pp.values()) == 1 and sum(rr.values()) == f**t)
        for m in range(-t, t+1):
            check(pp[m] == multinomial(t, m, 1-P, P/2))
            check(rr[m] == multinomial(t, m, a, P/2) == f**t*cc[m])
        check(pp[t] == rr[t] == (P/2)**t)
        # A literal q>0, with physical endpoint sources, before sector sum.
        q = Q(2, 3)**t
        floors = {}
        for b in range(1, t+1):
            rb = Q(1, 9**b)
            one_sector = sum((rb*rr[m])**2*(q/(2*rb*pp[m]+q))**2
                             for m in pp)
            direct = 9**b*one_sector
            reduced = rb*sum(rr[m]**2*(q/(2*rb*pp[m]+q))**2 for m in pp)
            check(direct == reduced > 0)
            floors[b] = reduced
        for lengths in compositions(t):
            b = len(lengths)
            # Actual legal paths, stationary mass and complete endpoint count.
            npaths = 3**sum(length-1 for length in lengths)
            one_mass = Q(npaths, 3**(t+b))
            check(one_mass == Q(1, 9**b) and 9**b*one_mass == 1)
            check(floors[b] > 0)

# Exact filter max/sum inequality, including extreme positive ratios.
for v in [Q(1, 10**20), Q(1, 10), Q(1), Q(10), Q(10**20)]:
    weight = 1/(1+v)**2
    leading = min(Q(1), 1/v**2)
    check(leading/4 <= weight <= leading)

branch_diagnostics = []
for a in [.05, .48, .49, .75]:
    p, f = float(P), a+float(P)
    c, ep, lp = p/f, -2*log(f), log(2/p)
    for u in [-1., 0., .0001, .25, 2., lp, lp+1]:
        value = j_formula(p, c, u)
        x = inverse_rate(p, u) if 0 < u < lp else (0. if u <= 0 else 1.)
        objective = lambda y: 2*rate(c, y)+2*max(0., u-rate(p, y))
        check(isclose(value, objective(x), abs_tol=2e-12))
        check(all(objective(k/1000) >= value-2e-11 for k in range(1001)))
        if u >= lp:
            check(isclose(ep+value, 2*u, abs_tol=2e-12))
        if f >= .5:
            check(value >= u-2e-12)
    for tilt in [.001, .1, 1., 5.]:
        mu = lambda q: q*sinh(tilt)/(1-q+q*cosh(tilt))
        check(mu(c) > mu(p))
    if f < .5:
        check(rate(p, .0001) > 2*rate(c, .0001))
    branch_diagnostics.append({'F':f, 'J_at_Lp':j_formula(p, c, lp),
                               'endpoint_exponent':2*(lp+1)})

finite_diagnostics = []
t = 512
for a in [.05, .48, .49, .75]:
    p, f = float(P), a+float(P)
    c, ep, lp = p/f, -2*log(f), log(2/p)
    pp = log_coefficients(t, 1-p, p/2)
    rr = log_coefficients(t, a, p/2)
    # Independent logarithmic recurrence agrees with exact rational values.
    small = log_coefficients(7, a, p/2)
    exact = coefficients(7, Q(str(a)), P/2)
    check(all(isclose(small[m+7], log(float(exact[m])), abs_tol=1e-12)
              for m in exact))
    for b in [1, t//4, t]:
        zeta = b*log(9)/t
        for u in [-.5, 0., .05, 1., lp, lp+1]:
            s = max(0., zeta+u)
            logs = [2*r-2*softplus(log(2)-b*log(9)+pm+s*t)
                    for pm, r in zip(pp, rr)]
            observed = (b*log(9)-logadd(*logs))/t
            target = zeta+ep+j_formula(p, c, s-zeta)
            check(abs(observed-target) < .04)
            finite_diagnostics.append({'F':f, 'T':t, 'B':b, 's':s,
                                       'observed':observed, 'limit_at_B_over_T':target})

out = {'status':'PASS', 'assertions':count,
       'exact_scope':'all positive-length compositions through T=8, four rational parameters; coefficient, stationary endpoint-mass and full-floor identities',
       'numerical_scope':'branch diagnostics and 72 full harmonic log-sum comparisons at T=512; written proof establishes asymptotics',
       'branch_diagnostics':branch_diagnostics,
       'finite_diagnostic_cases':len(finite_diagnostics),
       'maximum_finite_exponent_difference':max(
           abs(row['observed']-row['limit_at_B_over_T']) for row in finite_diagnostics)}
print(json.dumps(out, indent=2))
