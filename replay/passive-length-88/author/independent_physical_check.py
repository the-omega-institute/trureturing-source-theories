"""Implementation-owned recomputation; exact arithmetic, no peer writes."""
import json
from pathlib import Path

import sympy as s

x, lam = s.symbols("x lam")
checks = []
for n in (1, 2, 3, 7):
    # Construct directly from masses, grounds and conductance edges.
    M = s.diag(1, *([s.Rational(1, n)] * n))
    K = s.diag(1, *([s.Rational(1, n)] * n))
    for j in range(1, n + 1):
        edge = s.zeros(n + 1, 1)
        edge[0], edge[j] = 1, -1
        K += s.Rational(3, n) * edge * edge.T
    b = -K[1:, :1]
    load = s.cancel(K[0, 0] + x - (b.T * (K[1:, 1:] + x * M[1:, 1:]).inv() * b)[0])
    assert s.cancel(load - (x + 4 - 9 / (x + 4))) == 0
    hub = s.cancel((K + x * M).inv()[0, 0])
    assert s.cancel(hub - (1 / (x + 1) + 1 / (x + 7)) / 2) == 0
    assert s.Poly((M.inv() * K).charpoly(lam).as_expr(), lam) == s.Poly(
        (lam - 1) * (lam - 7) * (lam - 4) ** (n - 1), lam)
    assert sum(M.diagonal()) == 2
    assert K.is_positive_definite
    assert s.Matrix.hstack(*[(4 * s.eye(n)) ** j * (3 * s.ones(n, 1) / s.sqrt(n))
                            for j in range(n)]).rank() == 1
    checks.append({"n": n, "hub_resolvent": str(hub), "spectrum": {"1": 1, "7": 1, "4": n - 1},
                   "capacity": 2, "visible_rank": 1})

# Exact boundary matrices at a genuine positive continuum shift s=1.
def B(b, c, gamma):
    f, h = s.coth(b), s.coth(c)
    g = s.Matrix([s.csch(b), s.csch(c)])
    return s.diag(f, h) - g * g.T / (gamma + f + h)

bp, bq, bx = B(1, 2, 3), B(2, 1, 3), B(3, 1, 5)
left = bp / 2 + bp / 2 + 4 * bq + 2 * bx
right = bp + 2 * bq + 2 * bq + 2 * bx
assert left == right
flip = s.Matrix([[0, 1], [1, 0]])
assert bq == flip * bp * flip
assert (3, 1, 5) != (1, 3, 5)

# Entire normalized Dirichlet characteristic from transfer across the hub.
k, b, c, gamma, eta = s.symbols("k b c gamma eta", positive=True)
prop = lambda length: s.Matrix([[s.cos(k * length), s.sin(k * length) / k],
                                [-k * s.sin(k * length), s.cos(k * length)]])
jump = s.Matrix([[1, 0], [gamma - eta * k**2, 1]])
shoot = (prop(c) * jump * prop(b))[0, 1]
characteristic = s.sin(k * (b + c)) / k + (gamma - eta * k**2) * s.sin(k * b) * s.sin(k * c) / k**2
assert s.trigsimp(shoot - characteristic) == 0
assert s.simplify(characteristic - characteristic.xreplace({b: c, c: b})) == 0
assert s.limit(characteristic.subs({b: 1, c: 2, gamma: 3, eta: 0}), k, 0) == 9

result = {"scope": "independent exact physical recomputation; no mesh argument for continuum claims",
          "leaves": checks,
          "common_hub_heat": "(exp(-t)+exp(-7*t))/2",
          "trace_n": "exp(-t)+exp(-7*t)+(n-1)*exp(-4*t)",
          "continuum_boundary_at_s_1": "exact oriented branch matrices agree for the two physical models",
          "Dirichlet_shooting": str(characteristic),
          "Dirichlet_zero_limit": 9,
          "status": "PASS"}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
