"""Finite checks for the audit; the uniform-in-N proof is in review.txt.

Standard library only. No builds, optimization, or external services.
"""

import cmath
import json
import math


def inner(x, y):
    return sum(a.conjugate() * b for a, b in zip(x, y))


def outer(v):
    return [[a * b.conjugate() for b in v] for a in v]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def commutator_frobenius(a, b):
    ab, ba = mul(a, b), mul(b, a)
    return math.sqrt(sum(abs(ab[i][j] - ba[i][j]) ** 2
                         for i in range(3) for j in range(3)))


def entropy(r):
    return -r * math.log(r) - (1 - r) * math.log1p(-r)


def divergence(r, p):
    return r * math.log(r / p) + (1 - r) * math.log((1 - r) / (1 - p))


a, b, p = 2 / 3, 1 / 6, 16 / 21
vp = [1 / math.sqrt(3)] * 3
w = [1 / math.sqrt(2), -1 / math.sqrt(2), 0j]
W = outer(w)
rows = []
for delta in (-0.01, -0.001, -1e-6, 0.0, 1e-6, 0.001, 0.01):
    phi = math.pi + delta
    z = cmath.exp(1j * phi)
    physical = [[2 / 6, z / 6, 1 / 6],
                [z.conjugate() / 6, 2 / 6, 1 / 6],
                [1 / 6, 1 / 6, 2 / 6]]
    common = []
    rotated = []
    eigenvalues = []
    residuals = []
    for j in (0, 2, 1):
        theta = (phi + 2 * math.pi * j) / 3
        vec = [cmath.exp(1j * theta) / math.sqrt(3),
               cmath.exp(-1j * theta) / math.sqrt(3), 1 / math.sqrt(3)]
        lam = (1 + math.cos(theta)) / 3
        applied = [sum(physical[i][k] * vec[k] for k in range(3))
                   for i in range(3)]
        residuals.append(max(abs(x - lam * y) for x, y in zip(applied, vec)))
        s = abs(inner(vp, vec)) ** 2
        mass = b + (a - b) * s
        tilt = a * s / mass
        rot = [cmath.exp(-1j * delta / 3) * vec[0],
               cmath.exp(1j * delta / 3) * vec[1], vec[2]]
        rotated.append(rot)
        eigenvalues.append(lam)
        if j != 1:
            common.append({"species": j, "high_overlap": s,
                           "A_mass": mass, "tilted_high": tilt,
                           "mean_log_mu_over_lambda": math.log(lam / b) - tilt * math.log(4)})
    u = [cmath.exp(-1j * delta / 3) / math.sqrt(3),
         cmath.exp(1j * delta / 3) / math.sqrt(3), 1 / math.sqrt(3)]
    Pi_u = [-u[0], -u[1], u[2]]
    B_w = sum(lam * abs(inner(w, vec)) ** 2
              for lam, vec in zip(eigenvalues, rotated))
    d_stable = 2 * math.sin(delta / 6) ** 2 / 3
    coarse = [[sum(outer(v)[i][j] for v in rotated[:2])
               for j in range(3)] for i in range(3)]
    fine_comm = commutator_frobenius(W, outer(rotated[0]))
    coarse_comm = commutator_frobenius(W, coarse)
    assert max(residuals) < 1e-14
    assert abs(abs(inner(u, Pi_u)) - 1 / 3) < 1e-14
    assert abs(B_w - (1 - d_stable) / 2) < 1e-14
    assert coarse_comm < 1e-14
    assert abs(fine_comm - 1 / math.sqrt(2)) < 1e-14
    assert all(c["tilted_high"] > 0.73 and c["mean_log_mu_over_lambda"] > 0
               for c in common)
    rows.append({"delta": delta, "common_species": common,
                 "max_eigen_residual": max(residuals), "B_w_mass": B_w,
                 "coarse_commutator_F": coarse_comm, "fine_commutator_F": fine_comm})

q0, qs, r0, rho, t = 0.70, 0.73, 0.01, 1e-6, 0.5
lognorm = t / 2 + math.acosh(1 + (math.cosh(t) - 1) / 9) / 2
margins = {
    "count_angle_F_Fprime": t * qs - lognorm,
    "count_angle_F0_Fprime": t * (q0 + qs) / 2 - lognorm,
    "lambda_gap": (qs - q0) * math.log(4),
    "entropy_rho": entropy(rho),
    "coarse_angle_gap": r0 * math.log(3) - entropy(rho) - 2 * rho * math.log(3),
    "W_A_rate_at_zero": divergence(r0, 5 / 6),
    "W_B_rate_at_zero": divergence(r0, 1 / 2),
    "baseline_C": math.log(9 / 7),
    "Hoeffding_rate_if_common_tilts_ge_p_minus_0p001": 2 * (p - 0.001 - rho - qs) ** 2,
    "B_tail_rate_lower_bound_if_log_abs_delta_le_minus_1e6":
        rho * (math.log(rho) + 2e6 + math.log(54)) + (1 - rho) * math.log1p(-rho),
    "unmodified_gram_lower_bound": 3 / 4 - 1 / 128,
    "filtered_min_singular_lower_bound": math.sqrt(3 / 4 - 1 / 128) - 1 / 4,
}
assert margins["coarse_angle_gap"] > 0
assert margins["W_A_rate_at_zero"] > margins["baseline_C"]
assert margins["W_B_rate_at_zero"] > margins["baseline_C"]
assert margins["filtered_min_singular_lower_bound"] > 0.6
assert margins["entropy_rho"] < 0.001
print(json.dumps({"status": "pass", "scope": "finite scalar and one-copy checks; not an asymptotic numerical proof",
                  "species_checks": rows, "illustrative_margins": margins}, indent=2))
