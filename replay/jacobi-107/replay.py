#!/usr/bin/env python3
"""Bounded finite algebra/numerical supplements to proof.txt; no builds/network."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, log, exp, fsum, sin, cos, sqrt
from pathlib import Path
import hashlib
import json
import os
import subprocess
import mpmath as mp

OUT = Path(__file__).resolve().parent
REPO = Path(os.environ.get("JACOBI_THEORY_REPO", str(OUT.parents[1])))
COUNTS = {"exact_rational": 0, "numerical": 0, "source_integrity": 0}
mp.mp.dps = 60


def check(condition, kind, label):
    assert condition, label
    COUNTS[kind] += 1


def middle(B, A, c, s):
    assert c*c+s*s == 1
    return B*c*c+A*s*s, B*s*s+A*c*c, (B-A)*c*s


def spin(d, k, M):
    b, a, x = M
    return sum(F(comb(d-k, i)*comb(k, i))*b**(d-k-i)*a**(k-i)*x**(2*i)
               for i in range(min(k, d-k)+1))


def direct_spin(d, k, M):
    """Independent tensor-word matrix element in the normalized k-vector."""
    b, a, x = M
    words = [frozenset(c) for c in combinations(range(d), k)]
    total = F(0)
    for u in words:
        for v in words:
            prod = F(1)
            for j in range(d):
                prod *= a if j in u and j in v else b if j not in u and j not in v else x
            total += prod
    return total / comb(d, k)


def outcomes(m, u, B, A, w, M):
    for n0 in range(m+1):
        for n2 in range(m-n0+1):
            l = m-n0-n2
            patterns = factorial(m)//(factorial(n0)*factorial(n2)*factorial(l))
            for r in range(l//2+1):
                d = l-2*r
                v = comb(l, r)-(comb(l, r-1) if r else 0)
                prefactor = patterns*v*u**n0*w**n2*(B*A)**r
                for k in range(d+1):
                    yield (n0, n2, l, r, d, k), prefactor*spin(d, k, M)


def phi(A, z):
    A, z = mp.mpf(A), mp.mpf(z)
    if A == 0 or z == 0:
        return mp.mpf(0)
    root = mp.sqrt(z*z+4*A*z)
    x = 2*A*z/(z+root)
    remaining = 2*A*A/(2*A+z+root)
    return x+A*mp.log(A/remaining)


def loss(g, q, s):
    K = -mp.expm1(-g)
    Z = mp.expm1(g)+mp.expm1(-g)
    return g*(s*s-q*q)-K*(s-q)**2+phi(q*q, Z*(s-q)**2)


def bisect(fun, lo, hi):
    lo, hi = mp.mpf(lo), mp.mpf(hi)
    assert fun(lo) <= 0 <= fun(hi)
    for _ in range(220):
        mid = (lo+hi)/2
        if fun(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


# Every repository byte is read at the immutable pin, even if shared HEAD moves.
for receipt in json.loads((OUT / "source-receipts.json").read_text()):
    if "commit" in receipt:
        data = subprocess.check_output(
            ["git", "--no-optional-locks", "show", receipt["commit"]+":"+receipt["path"]],
            cwd=REPO,
            env=os.environ | {"GIT_NO_LAZY_FETCH": "1", "GIT_OPTIONAL_LOCKS": "0"})
    else:
        data = Path(receipt["path"]).read_bytes()
    check(len(data) == receipt["bytes"] and hashlib.sha256(data).hexdigest() == receipt["sha256"],
          "source_integrity", "immutable source bytes")

# Full normalized four-sector rational densities, deliberately not spin-conditioned.
p = F(2, 5)
V, beta, alpha = p*(1-p), (1-p)**2, p*p
ea, eb = F(6, 5), F(11, 10)
z1 = 1-p+p*ea
z2 = V/eb+beta+alpha+V*eb
densities = [(V, beta, alpha, V),
             (V/z1, beta/z1, alpha*ea/z1, V*ea/z1),
             (V/eb/z2, beta/z2, alpha/z2, V*eb/z2)]
rotations = [(F(1), F(0)), (F(4, 5), F(3, 5)), (F(5, 13), F(-12, 13))]
for u, B, A, w in densities:
    check(u+B+A+w == 1 and u*w == B*A, "exact_rational", "full density normalization/determinant")
    for c, s in rotations:
        M = middle(B, A, c, s)
        for d in range(6):
            for k in range(d+1):
                check(spin(d, k, M) == direct_spin(d, k, M), "exact_rational", "tensor-word diagonal")
        for m in range(1, 8):
            marginal = {}
            for (_, prob) in outcomes(m, u, B, A, w, M):
                n0, n2, l, r, d, k = _
                N = (n0, r+d-k, r+k, n2)
                marginal[N] = marginal.get(N, F(0))+prob
            check(sum(marginal.values()) == 1, "exact_rational", "unconditional PVM normalization")
            diagonal = (u, M[0], M[1], w)
            for N, prob in marginal.items():
                expected = F(factorial(m))
                for n, mass in zip(N, diagonal):
                    expected *= mass**n/factorial(n)
                check(prob == expected, "exact_rational", "rotated multinomial marginal")

# Exact likelihood decomposition with scalar factors, determinants, multiplicities.
P = densities[0]
Q = densities[1]
MP = middle(P[1], P[2], *rotations[1])
MQ = middle(Q[1], Q[2], *rotations[2])
ps = dict(outcomes(6, *P, MP))
qs = dict(outcomes(6, *Q, MQ))
for key, py in ps.items():
    n0, n2, l, r, d, k = key
    N = (n0, r+d-k, r+k, n2)
    baseline = F(1)
    for n, pv, qv in zip(N, P, Q):
        baseline *= (pv/qv)**n
    correction = (spin(d, k, MP)/(P[1]**(d-k)*P[2]**k)) / (
                  spin(d, k, MQ)/(Q[1]**(d-k)*Q[2]**k))
    check(py/qs[key] == baseline*correction, "exact_rational", "full baseline likelihood identity")

# Null saddle cancellation, independently including the ordered-product - B^d difference.
for g in map(mp.mpf, ["0.1", "0.8", "1.5"]):
    K, Z = 1-mp.exp(-g), mp.exp(g)+mp.exp(-g)-2
    for q in map(mp.mpf, ["-2", "-0.3", "0", "0.7", "3"]):
        A = q*q
        check(abs(-K*A+phi(A, Z*A)-g*A) < mp.mpf("1e-54"), "numerical", "null +xi q^2")
        check(abs(-g*A-K*A+phi(A, Z*A)) < mp.mpf("1e-54"), "numerical", "null zero relative B^d")

p = mp.mpf("0.4")
V, beta, alpha = p*(1-p), (1-p)**2, p*p
delta, xi = beta-alpha, mp.log(beta/alpha)
a = mp.mpf("0.02")
I1 = lambda t: mp.log(1-p+p*mp.exp(t))-p*t
I2 = lambda t: mp.log(1+2*V*(mp.cosh(t)-1))
I = I1(a)
b = bisect(lambda t: I2(t)-I, 0, a*2)
gaps = (xi-a, xi)
C, D = mp.mpf(5), mp.mpf("0.75")
q = mp.mpf("-0.05")
lam = mp.mpf("0.003")

# Uniform small-q estimates sampled over both compact intervals; proof supplies uniformity.
small_q_examples = []
for g, shift in zip(gaps, [0, 1]):
    K, Z = 1-mp.exp(-g), mp.exp(g)+mp.exp(-g)-2
    M = Z*(C+D+1)**2
    for s in [C-shift+D*i/12 for i in range(13)]:
        for q0 in map(mp.mpf, ["-0.05", "-0.005", "-0.00001", "-0.00000001"]):
            A = q0*q0
            ph = phi(A, Z*(s-q0)**2)
            bound = A*(1+mp.log(max(1, M))+mp.log(1/A)+mp.log(2))
            check(0 <= ph <= bound, "numerical", "small-q Phi bound")
            difference = loss(g, q0, s)-loss(g, 0, s)
            check(difference < 0, "numerical", "both-branch continuum strict improvement samples")
            identity = 2*K*s*q0-(g+K)*q0*q0+ph
            check(abs(difference-identity) < mp.mpf("1e-54"), "numerical", "loss sign identity")
            if q0 == mp.mpf("-0.00000001"):
                check(abs(difference/q0-2*K*s) < mp.mpf("0.000002"), "numerical", "slope 2K s")
    small_q_examples.append({"gap": str(g), "endpoint_loss_0": str(loss(g, 0, C+D-shift)),
                             "endpoint_loss_q": str(loss(g, q, C+D-shift))})

# Exact entropy roots and rotated-baseline means at finite critical rows.
root_examples = []
for m in map(mp.mpf, ["1e8", "1e10", "1e12"]):
    h = mp.sqrt(lam/mp.sqrt(m))
    for j in range(2):
        s = C+D-j
        ij = [I1, I2][j]
        target = [a, b][j]
        gapfun = (lambda t: xi-t) if j == 0 else (lambda t: xi)
        t = bisect(lambda t: ij(t)+delta*gapfun(t)*mp.sin(s*h)**2-I, target/2, 3*target/2)
        Z = 1-p+p*mp.exp(t) if j == 0 else 1+2*V*(mp.cosh(t)-1)
        eig = ((V, beta, alpha*mp.exp(t), V*mp.exp(t)) if j == 0 else
               (V*mp.exp(-t), beta, alpha, V*mp.exp(t)))
        eig = tuple(x/Z for x in eig)
        null = (V, beta, alpha, V)
        c2, s2 = mp.cos(s*h)**2, mp.sin(s*h)**2
        Dtrue = sum(Pv*mp.log(Pv) for Pv in null)-V*mp.log(eig[0])-V*mp.log(eig[3])
        Dtrue -= beta*(c2*mp.log(eig[1])+s2*mp.log(eig[2]))
        Dtrue -= alpha*(s2*mp.log(eig[1])+c2*mp.log(eig[2]))
        check(abs(Dtrue-I) < mp.mpf("1e-55"), "numerical", "full density exact entropy")
        Pq = (V, beta-delta*mp.sin(q*h)**2, alpha+delta*mp.sin(q*h)**2, V)
        mean = sum(Pqv*mp.log(Pv/Qv) for Pqv, Pv, Qv in zip(Pq, null, eig))
        mean_expected = ij(t)-delta*(xi-gapfun(t))*mp.sin(q*h)**2
        check(abs(mean-mean_expected) < mp.mpf("1e-55"), "numerical", "rotated baseline mean sign")
        root_examples.append({"m": str(m), "branch": j+1, "root": str(t),
                              "entropy_error": str(Dtrue-I)})


def finite_correction(d, g, q0, s):
    """Compute exact positive finite spin sum using stable log recurrence."""
    h2 = sqrt(0.2/d)  # lambda=1 and d~m delta with delta=.2
    h, T = sqrt(h2), d*h2
    k = round(q0*q0*T)
    B, A = 1.0, exp(-g)
    c, sn = cos((s-q0)*h), sin((s-q0)*h)
    bp, ap, off = B*c*c+A*sn*sn, B*sn*sn+A*c*c, (B-A)*c*sn
    zeta = off*off/(bp*ap)
    if zeta == 0:
        logsum = 0.0
    else:
        terms, term = [0.0], 0.0
        for i in range(1, min(k, d-k)+1):
            term += log(d-k-i+1)+log(k-i+1)-2*log(i)+log(zeta)
            terms.append(term)
        maximum = max(terms)
        logsum = maximum+log(fsum(exp(t-maximum) for t in terms))
    return ((d-k)*log(bp/B)+k*log(ap/A)+logsum)/T


saddle_examples = []
for q0, s in [(-0.3, 5.0), (0.7, 5.0), (5.0, 5.0), (0.0, 5.0), (0.7, 0.0)]:
    g = float(xi if s == 0 else gaps[0])
    expected = float(-(1-mp.exp(-g))*(mp.mpf(s)-q0)**2 +
                     phi(mp.mpf(q0)**2, (mp.exp(g)+mp.exp(-g)-2)*(mp.mpf(s)-q0)**2))
    errors = []
    for d in [20000, 2000000, 200000000]:
        actual = finite_correction(d, g, q0, s)
        errors.append(abs(actual-expected))
    if max(errors) > 1e-10:
        check(errors[-1] < errors[0], "numerical", "critical finite-sum convergence")
    check(errors[-1] < 0.01, "numerical", "critical finite-sum final error")
    saddle_examples.append({"q": q0, "s": s, "limit": expected, "absolute_errors": errors})

# Direct four-point covariance calculation, retaining both scalar sectors.
P = (V, beta, alpha, V)
f1 = (mp.log(1-p+p*mp.exp(a)),)*2 + (mp.log(1-p+p*mp.exp(a))-a,)*2
logZ2 = mp.log(1+2*V*(mp.cosh(b)-1))
f2 = (logZ2+b, logZ2, logZ2, logZ2-b)
mean1, mean2 = sum(v*f for v, f in zip(P, f1)), sum(v*f for v, f in zip(P, f2))
cov = [[sum(Pv*(x-mx)*(y-my) for Pv, x, y in zip(P, fx, fy))
        for fy, my in [(f1, mean1), (f2, mean2)]]
       for fx, mx in [(f1, mean1), (f2, mean2)]]
expected_cov = [[V*a*a, V*a*b], [V*a*b, 2*V*b*b]]
for i in range(2):
    for j in range(2):
        check(abs(cov[i][j]-expected_cov[i][j]) < mp.mpf("1e-55"), "numerical", "covariance")
check(cov[0][0]*cov[1][1]-cov[0][1]**2 > 0, "numerical", "positive covariance determinant")

sigma1, sigma2 = a*mp.sqrt(V), b*mp.sqrt(2*V)
normal_cdf = lambda x: mp.erfc(-x/mp.sqrt(2))/2
normal_pdf = lambda x: mp.exp(-x*x/2)/mp.sqrt(2*mp.pi)
rho = 1/mp.sqrt(2)


def gamma(t1, t2):
    u, v = t1/sigma1, t2/sigma2
    return normal_cdf(u)+mp.quad(lambda t: normal_pdf(t)*normal_cdf((v-rho*t)/mp.sqrt(1-rho*rho)),
                                 [u, max(u, mp.mpf(8)), mp.inf])


H0 = [loss(g, 0, C+D-j) for j, g in enumerate(gaps)]
Hq = [loss(g, q, C+D-j) for j, g in enumerate(gaps)]
for j, g in enumerate(gaps):
    K = 1-mp.exp(-g)
    # This analytic bound certifies endpoint maximization for the fixture.
    check(abs(q) < (g-K)*(C-1)/K, "numerical", "fixture endpoint derivative lower bound")
x = [-mp.mpf("0.2")*sigma1, -mp.mpf("0.1")*sigma2]
risk0 = gamma(*[xx+lam*delta*H for xx, H in zip(x, H0)])
riskq = gamma(*[xx+lam*delta*H for xx, H in zip(x, Hq)])
check(0 < riskq < risk0 < 1, "numerical", "nondegenerate Gaussian strict gap")

result = {"status": "passed", "checks": COUNTS, "total_checks": sum(COUNTS.values()),
          "notes": ["Exact finite rational identities and decimal supplements are distinguished.",
                    "No numerical inverse-chart radius or official acceptance is asserted."],
          "parameters": {"p": str(p), "a": str(a), "b": str(b), "C": str(C), "D": str(D),
                         "q": str(q), "lambda": str(lam)},
          "small_q_examples": small_q_examples, "root_examples": root_examples,
          "finite_saddle_examples": saddle_examples,
          "Gaussian_example": {"x": list(map(str, x)), "H0": list(map(str, H0)), "Hq": list(map(str, Hq)),
                               "risk_null_axis": str(risk0), "risk_rotated": str(riskq),
                               "strict_gap": str(risk0-riskq)}}
(OUT / "verification.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"status": "passed", "checks": COUNTS, "total_checks": sum(COUNTS.values()),
                  "Gaussian_example": result["Gaussian_example"]}, indent=2))
