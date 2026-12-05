"""Independent exact algebra for the audit; no repository mutation."""
import hashlib
import json
import subprocess
from pathlib import Path

import sympy as S

ROOT = Path(__file__).resolve().parent
z, v, lam, k, n, eps = S.symbols("z v lambda k n epsilon")

# Derive the normalized radial expansion from its LINEAR differential
# equation, rather than the submitted logarithmic derivative recurrence.
# q_xx - D q_x + v exp(-2x) q = 0; q(0)=1; z=exp(-2x).
# If q=sum eps^m Q_m(z), eps=1/D, then
# Q_(m+1)'(z)=-2 (Q_m'(z)+z Q_m''(z))-(v/2) Q_m(z).
Q = [S.Integer(1)]
for m in range(4):
    primitive = S.integrate(-2 * (S.diff(Q[m], z) + z*S.diff(Q[m], z, 2))
                            - v*Q[m]/2, z)
    Q.append(S.expand(primitive - primitive.subs(z, 1)))
assert all(q.subs(z, 1) == 0 for q in Q[1:])
product = [S.expand(sum(Q[j].subs(v, -k)*Q[m-j].subs(v, lam)
                        for j in range(m+1))) for m in range(5)]

def dx_at_zero(p, count):
    for _ in range(count):
        p = S.expand(-2*z*S.diff(p, z))
    return p.subs(z, 1)

# w=e^(-2x)phi(R e^(-x))/(R c_R). The radial ground equation gives
# w''=(n-6)w'+(2n-8-lambda e^(-2x))w, w(0)=0, w'(0)=1.
w = [S.Integer(0), S.Integer(1)]
for m in range(5):
    rhs = (n-6)*w[m+1] + (2*n-8)*w[m]
    rhs -= lam*sum(S.binomial(m,j)*(-2)**j*w[m-j] for j in range(m+1))
    w.append(S.expand(rhs))

coefficients = {}
for power in range(2, 8):
    total = S.Integer(0)
    for endpoint_order in range(1, min(6, power-1)+1):
        radial_order = power-endpoint_order-1
        if radial_order >= len(product):
            continue  # q(0)=1 exactly; no unknown q0 coefficient contributes.
        total += sum(S.binomial(endpoint_order,j)*w[endpoint_order-j]
                     *dx_at_zero(product[radial_order], j)
                     for j in range(endpoint_order+1))
    coefficients[str(power)] = S.factor(total.subs(n, 6))

expected = {
    "2": S.Integer(1), "3": S.Integer(0),
    "4": 4+lam-2*k,
    "5": 10*k-6*lam,
    "6": 2*lam**2-2*lam*k+5*k**2+32*lam-52*k+16,
    "7": -4*(7*lam**2-6*lam*k+16*k**2+36*lam-56*k),
}
assert all(S.expand(coefficients[j]-expected[j]) == 0 for j in expected)
exceptional = S.factor(coefficients["7"].subs(k, 3*lam/5))
assert S.expand(exceptional + 4*lam*(229*lam+60)/25) == 0

theory_repo = "/Users/macstudio/omega/trureturing-source-theories"
theory_pin = "79d29999d346bd10620123527cfc1f872f3936d2"
theory_path = "docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md"
import os
env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0")
data = subprocess.check_output(["git", "-C", theory_repo, "show",
                               theory_pin+":"+theory_path], env=env)
inputs = {
    "proof.txt": ROOT.parent/"calderon-ground-detuning-next-20261205/proof.txt",
    "predecessor-proof.txt": ROOT.parent/"next-calderon-quantitative-detuning-20261205/proof.txt",
    "saved-dkn-source.tex": ROOT.parent/"next-calderon-two-frequency-20261204/sources/dkn-source.tex",
}
hashes = {name: hashlib.sha256(path.read_bytes()).hexdigest()
          for name,path in inputs.items()}
hashes["pinned-theory-manuscript"] = hashlib.sha256(data).hexdigest()
result = {
    "method": "linear normalized-radial ODE polynomial recursion; endpoint Leibniz rule",
    "general_w_second_derivative": str(w[2]),
    "six_dimensional_w_derivatives": [str(S.factor(t.subs(n,6))) for t in w],
    "six_dimensional_D_minus_power_coefficients": {j: str(t) for j,t in coefficients.items()},
    "exceptional_seventh_coefficient": str(exceptional),
    "exact_checks": "all pass",
    "input_sha256": hashes,
}
output = json.dumps(result, indent=2)+"\n"
(ROOT/"independent_coefficients.json").write_text(output)
print(output, end="")
