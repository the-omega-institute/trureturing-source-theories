"""Finite author checks for the appended exact identities; not a proof or review."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import sympy as sp


def angular_checks():
    s, x = sp.symbols("s x")
    X, Y = sp.symbols("X Y")
    rows = []
    for n in (3, 4, 5, 6, 7, 9):
        nu = sp.Rational(n - 2, 2)
        for L in range(6):
            poly = sp.Poly(sp.gegenbauer(L, nu, x) / sp.gegenbauer(L, nu, 1), x)
            coeff = {}
            for (power,), factor in poly.terms():
                current = {0: sp.S.One}
                for _ in range(power):
                    following = {}
                    for j, c in current.items():
                        following[j + 1] = following.get(j + 1, 0) + c * (s + j + nu) / (2 * (s + j))
                        following[j - 1] = following.get(j - 1, 0) + c * (s + j - nu) / (2 * (s + j))
                    current = following
                for j, c in current.items():
                    coeff[j] = coeff.get(j, 0) + factor * c
            coeff = {j: sp.factor(c) for j, c in coeff.items() if sp.cancel(c) != 0}
            assert set(coeff) == set(range(-L, L + 1, 2))
            assert sp.cancel(sum(coeff.values()) - 1) == 0
            for j, c in coeff.items():
                assert sp.cancel(c.subs(s, -s) - coeff[-j]) == 0
                assert sp.limit(c, s, sp.oo) > 0
            assert sp.limit(sum(j * c for j, c in coeff.items()), s, sp.oo) == 0
            if n == 6:
                retain = 0 if L % 2 == 0 else 1
                P = sp.sympify(sp.prod((Y - X - k * k) ** 2 - 4 * k * k * (X + 4)
                                      for k in range(-L, L + 1, 2) if k > retain))
                branches = {j: sp.factor(P.subs({X: s * s - 4, Y: (s + j) ** 2 - 4})) for j in coeff}
                surviving = sorted(j for j, v in branches.items() if v != 0)
                assert surviving == ([0] if retain == 0 else [-1, 1])
                for j in surviving:
                    assert sp.cancel(coeff[j] * branches[j] - (coeff[-j] * branches[-j]).subs(s, -s)) == 0
                if retain:
                    for j in surviving:
                        assert sp.expand(((s + j) ** 2 - s * s - 1) - 2 * s * j) == 0
            rows.append({"n": n, "L": L, "coefficient_sum": True,
                         "reflected_coefficients": True, "positive_symmetric_limits": True,
                         "exact_selectors": n == 6})
    return rows


def reflection_checks():
    mp.mp.dps = 50
    first = mp.besseljzero(2, 1)
    rows = []
    for L in range(4):
        a = L + 2
        j = L % 2
        p = a - j
        k0 = p + (j - L) // 2 - 1
        assert k0 == p // 2 and 0 <= k0 <= p - 1 < a
        for radial in (1, 2):
            q = mp.besseljzero(a, radial)
            lam = q * q
            D = lambda order: (2 / q) ** order * mp.besselj(order, q)
            defect = -mp.diff(D, -a) - (-lam / 4) ** a * mp.diff(D, a)
            expected = -mp.pi * (-1) ** a * (q / 2) ** a * mp.bessely(a, q)
            relative = abs((defect - expected) / expected)
            assert relative < mp.mpf("1e-42") and abs(expected) > 0
            for kappa in (mp.mpf("0.4") * first ** 2, -mp.mpf("0.4") * first ** 2):
                def incoming(rho):
                    if rho == 0:
                        return 1 / mp.gamma(p + 1)
                    if kappa > 0:
                        v = mp.sqrt(kappa)
                        return (2 / (v * rho)) ** p * mp.besseli(p, v * rho)
                    v = mp.sqrt(-kappa)
                    return (2 / (v * rho)) ** p * mp.besselj(p, v * rho)

                def outgoing(rho):
                    if rho == 0:
                        return 1 / mp.gamma(a + 1)
                    return (2 / (q * rho)) ** a * mp.besselj(a, q * rho)

                numerator = mp.quad(lambda rho: rho ** (2 * p + j + L + 1)
                                    * incoming(rho) * outgoing(rho) ** 2, [0, mp.mpf("0.5"), 1]) / incoming(1)
                assert numerator > 0
                reflected_power = -2 * p - j + L + 1 + 2 * p + 2 * a
                assert reflected_power == 2 * p + j + L + 1
                rows.append({"L": L, "j": j, "incoming_order": p, "outgoing_order": a,
                             "radial_index": radial, "kappa": mp.nstr(kappa, 18),
                             "positive_numerator": mp.nstr(numerator, 24),
                             "nonzero_bessel_defect": mp.nstr(defect, 24),
                             "relative_defect_identity_error": mp.nstr(relative, 8),
                             "removable_taylor_index": k0, "reflected_radial_power_equal": True})
    return rows


if __name__ == "__main__":
    report = {"role": "publication author; not an independent reviewer", "precision_digits": 50,
              "symbolic": angular_checks(), "reflection": reflection_checks(),
              "limitations": "Finite checks only. The manuscript supplies the general proofs, physical trace estimates, distribution bounds and statistical argument."}
    report["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"PASS: {len(report['symbolic'])} exact angular cases and {len(report['reflection'])} radial/reflection cases.")
