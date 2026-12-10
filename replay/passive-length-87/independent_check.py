"""Independent exact rational/interpolation/physical checks for the pairwise slice."""
from fractions import Fraction as Q
from math import comb, factorial
import sympy as s


def cable(n, z):
    e = s.Integer(2) ** (n * z)
    return z * (e * e + 1) / (e * e - 1), 2 * z * e / (e * e - 1)


r = s.symbols("r")
# Reconstruct moments from bounded-degree numerators, including a zero CDF gap.
for weights in [[Q(1), Q(-1)], [Q(1), Q(-1), Q(-1), Q(1)],
                [Q(1), Q(-3), Q(2), Q(-2), Q(3), Q(-1)]]:
    n = len(weights)
    support = [Q(2 * i + 3, 2 * i + 2) for i in range(n)]
    order = sorted(range(n), key=lambda i: support[i])
    support, weights = [support[i] for i in order], [weights[i] for i in order]
    assert sum(weights) == 0
    P = s.prod(r + s.Rational(t) for t in support)
    f = sum(s.Rational(w) / (r + s.Rational(t)) for t, w in zip(support, weights))
    N = s.Poly(s.cancel(P * f), r)
    assert N.degree() <= n - 2
    readings = [(s.Integer(i + 1), f.subs(r, i + 1) * P.subs(r, i + 1)) for i in range(n - 1)]
    assert s.expand(s.interpolate(readings, r) - N.as_expr()) == 0
    pp = s.Poly(P, r)
    recovered = []
    for ell in range(2 * n):
        power = n - 1 - ell
        rhs = N.nth(power) if power >= 0 else 0
        old = sum(pp.nth(n - j) * (-1)**(ell - j) * recovered[ell - j]
                  for j in range(1, min(n, ell) + 1))
        recovered.append(s.cancel((-1)**ell * (rhs - old)))
        assert recovered[-1] == sum(s.Rational(w * t**ell) for w, t in zip(weights, support))
    H = [sum(weights[:i + 1]) for i in range(n - 1)]
    roots = []
    last = None
    for i, value in enumerate(H):
        if value == 0:
            continue
        if last is not None and H[last] * value < 0:
            roots.append((support[last + 1] + support[i]) / 2)
        last = i
    t = s.symbols("t")
    p = s.sympify(s.prod(t - s.Rational(root) for root in roots))
    nonzero = next(i for i, h in enumerate(H) if h)
    midpoint = s.Rational((support[nonzero] + support[nonzero + 1]) / 2)
    sign = s.sign(p.subs(t, midpoint) * s.Rational(H[nonzero]))
    p *= sign
    for i, h in enumerate(H):
        assert p.subs(t, s.Rational((support[i] + support[i + 1]) / 2)) * s.Rational(h) >= 0
    direct = sum(s.Rational(h) * s.integrate(p, (t, s.Rational(support[i]), s.Rational(support[i + 1])))
                 for i, h in enumerate(H))
    by_moments = -sum(coef * recovered[degree + 1] / (degree + 1)
                      for (degree,), coef in s.Poly(p, t).terms())
    assert s.cancel(direct - by_moments) == 0
    assert direct > 0
print("PASS: exact numerator interpolation, all triangular moment recursions, CDF sign polynomial including zero gaps")

for m in range(1, 5):
    p = 2 * m - 1
    # Centered hard pairs have a total capacity independent of step when m>=2.
    step = Q(1, 20)
    support = [Q(2) + (Q(j) - Q(p, 2)) * step for j in range(p + 1)]
    w = [Q((-1)**j * comb(p, j), 2**(p - 1)) for j in range(p + 1)]
    assert sum(v for v in w if v > 0) == -sum(v for v in w if v < 0) == 1
    assert sum(abs(sum(w[:i + 1])) * step for i in range(p)) == step
    if m >= 2:
        assert sum(v * eta for v, eta in zip(w, support) if v > 0) == 2
        assert -sum(v * eta for v, eta in zip(w, support) if v < 0) == 2
    for z_int in [1, 2, 3]:
        z = s.Integer(z_int)
        x = z**2
        F, G = cable(1, z)
        E, C = cable(1, z)
        V = 1 + x + E
        rr = (s.Integer(1) + 2 * F) / x
        gap = sum(s.Rational(v) / (rr + s.Rational(eta)) for v, eta in zip(w, support))
        expected = s.Rational(factorial(p)) * s.Rational(step)**p / (
            2**(p - 1) * s.prod(rr + s.Rational(eta) for eta in support))
        assert s.cancel(gap - expected) == 0
        Spos = sum(s.Rational(v) * (F - 2 * G**2 / (s.Rational(eta) * x + 1 + 2 * F))
                   for v, eta in zip(w, support) if v > 0)
        Sneg = -sum(s.Rational(v) * (F - 2 * G**2 / (s.Rational(eta) * x + 1 + 2 * F))
                    for v, eta in zip(w, support) if v < 0)
        assert s.cancel(Spos - Sneg + 2 * G**2 * gap / x) == 0
        Tpos = 1 / (V - C**2 / (V + Spos))
        Tneg = 1 / (V - C**2 / (V + Sneg))
        assert Tpos != Tneg
    # Full separated-chart dimension, at actual heat shifts, for the count proof.
    eta = [s.Rational(i + 1) for i in range(m)]
    a = [s.Rational(1, m)] * m
    jac = []
    for z_int in range(1, 2 * m):
        z = s.Integer(z_int)
        F, _ = cable(1, z)
        rr = (1 + 2 * F) / z**2
        jac.append([1 / (rr + eta[j]) - 1 / (rr + eta[-1]) for j in range(m - 1)] +
                   [-a[j] / (rr + eta[j])**2 for j in range(m)])
    det = s.Matrix(jac).det(method="domain-ge")
    assert det != 0
    print(f"PASS: m={m}, centered W1=step, fixed first moment for m>=2, exact physical Stieltjes formula, count Jacobian rank {p}")
