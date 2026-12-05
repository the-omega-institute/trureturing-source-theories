"""Exact symbolic endpoint coefficients; evidence, not a proof substitute."""
import json
from pathlib import Path

import sympy as S

e, t, v, lam, kap, x = S.symbols("epsilon t v Lambda kappa x")
order = 5

def trunc(p, n=order):
    return S.series(p, e, 0, n).removeO().expand()

# s=D/2, epsilon=1/D, t=exp(-2x).
u = S.S(1)
for j in range(1, order):
    denominator = S.prod(1 + 2*k*e for k in range(1, j+1))
    u += trunc((-v*t/2)**j * e**j / S.factorial(j) / denominator)
qv = trunc(u * trunc(1 / u.subs(t, 1)))
q = trunc(qv.subs(v, -kap) * qv.subs(v, lam))
q_derivatives = [q.subs(t, 1)]
q_work = q
for j in range(1, 7):
    q_work = -2*t*S.diff(q_work, t)
    q_derivatives.append(q_work.subs(t, 1).expand())

# w''=(4-Lambda exp(-2x))w; w(0)=0, w'(0)=1.
potential = 4 - lam*S.exp(-2*x)
w = [S.S(0), S.S(1)]
for k in range(5):
    w.append(S.expand(sum(S.binomial(k,j) *
                         S.diff(potential, x, j).subs(x, 0) * w[k-j]
                         for j in range(k+1))))

series = S.S(0)
for k in range(1, 7):
    fk = sum(S.binomial(k,j)*w[k-j]*q_derivatives[j]
             for j in range(k+1))
    series += e**(k+1)*fk
series = trunc(series, 8)
coefficients = {str(k): str(S.factor(series.coeff(e, k)))
                for k in range(2, 8)}
exceptional = S.factor(series.coeff(e,7).subs(kap, 3*lam/5))
result = {"convention": "A(s)/(R^2*c_R), D=2s, kappa=R^2*kappa_physical, Lambda=R^2*Lambda_physical",
          "coefficients_D_minus_k": coefficients,
          "D_minus_7_at_kappa_3Lambda_over5": str(exceptional),
          "w_derivatives_at_zero_normalized": [str(S.factor(a)) for a in w],
          "q_x_derivative_1": str(S.factor(q_derivatives[1]))}
Path("endpoint_coefficients.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
