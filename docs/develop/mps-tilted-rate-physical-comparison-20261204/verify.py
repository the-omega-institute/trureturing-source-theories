#!/usr/bin/env python3
"""Exact finite replay supporting proof.txt; no floating-point angle estimates."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import os
import re
import subprocess


ROOT = Path(__file__).resolve().parent
PIN = "34b900aec76f4bb7ce3b52ea43657c10575ca253"
REPO = Path("/Users/macstudio/omega/trureturing-source-theories")
SOURCE_FILE = "docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md"
COUNT_FILE = ROOT.parent / "next-mps-intermediate-strict-tilt-20261204/count-resolved-envelope.txt"
checks = {}


def check(name, value):
    checks[name] = bool(value)
    if not value:
        raise AssertionError(name)


def rat(x):
    return str(x.numerator) + "/" + str(x.denominator)


source = subprocess.check_output(
    ["git", "-C", str(REPO), "show", PIN + ":" + SOURCE_FILE],
    env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0"),
)
source_text = source.decode()
sections = {
    int(m[1]) for m in re.finditer(r"(?m)^## (\d+)\.", source_text)
}
check("requested_source_sections_present", {15, 17, 19, 35, 36, 37, 38, 39, 40} <= sections)
check("canonical_probability_pin", "2099675017496" in source_text and "48944091796875" in source_text)
count_bytes = COUNT_FILE.read_bytes()

r = F(1, 75)
L = 1 + 2 * r
p = F(2099675017496, 48944091796875)
a, b = F(24, 25), F(79, 75)
H = [[F(1, 3) + r * (int(i == j) - F(1, 3)) for j in range(3)] for i in range(3)]
# S(t)=Sc cos(t)+(Ss_hat/sqrt(3)) sin(t), J=J_hat/sqrt(3).
Sc = [[F(1, 3), -F(2, 3), F(1, 3)],
      [-F(2, 3), F(1, 3), F(1, 3)],
      [F(1, 3), F(1, 3), -F(2, 3)]]
Ss_hat = [[1, 0, -1], [0, -1, 1], [-1, 1, 0]]
J_hat = [[0, -1, 1], [1, 0, -1], [-1, 1, 0]]
edges = list(product(range(3), repeat=2))
cycle = {(1, 0), (2, 1), (0, 2)}


def phase(e):
    i, j = e
    return i if i == j else 3 - i - j


def covariance(e, f):
    i, j = e
    k, l = f
    return (Sc[i][j] * Sc[k][l] + F(Ss_hat[i][j] * Ss_hat[k][l], 3)) / 2


for e, f in product(edges, repeat=2):
    check("covariance_" + str((e, f)), covariance(e, f) == (F(2, 9) if phase(e) == phase(f) else -F(1, 9)))

# These bounds prove every entry constant in (4) exceeds its cosine
# amplitude, and the diagonal constant exceeds either off-diagonal one.
check("uniform_constant_above_amplitude", (1-r)/3-r/2 > 2*r/3)
check("uniform_diagonal_offdiagonal_gap", r-r/2 > 0)

records = []
hist = Counter()
for middle in product(range(3), repeat=6):
    path = (0,) + middle + (0,)
    n = Counter(zip(path[1:], path))
    if {e for e, v in n.items() if v % 2} != cycle:
        continue
    extra = []
    for e in sorted(n):
        extra.extend([e] * ((n[e] - int(e in cycle)) // 2))
    check("two_extra_edges_" + str(path), len(extra) == 2)
    e, f = extra
    hist[e, f] += 1
    i, j = e
    k, l = f
    T = covariance(e, f)
    JJ = F(J_hat[i][j] * J_hat[k][l], 3)
    # Coefficients of x_delta(word), in powers 1,delta,delta^2.
    xpoly = (H[i][j]*H[k][l] + r*r*(T+JJ)/4,
             r*r*(T-JJ)/2,
             r*r*(T+JJ)/4)
    records.append({"path": path, "counts": n, "extra": (e, f),
                    "T": T, "JJ": JJ, "xpoly": xpoly})

expected_hist = {
    ((0, 0), (0, 0)): 5,
    ((1, 1), (1, 1)): 1,
    ((2, 2), (2, 2)): 1,
    ((0, 0), (1, 1)): 3,
    ((0, 0), (2, 2)): 3,
    ((1, 1), (2, 2)): 1,
    ((0, 1), (1, 0)): 3,
    ((0, 2), (2, 0)): 3,
    ((1, 2), (2, 1)): 1,
}
check("complete_21_word_table", hist == expected_hist and len(records) == 21)
categories = Counter((z["T"], z["JJ"]) for z in records)
check("three_categories_seven_each", categories == {
    (F(2, 9), F(0)): 7,
    (-F(1, 9), F(0)): 7,
    (F(2, 9), -F(1, 3)): 7,
})

# Rebuild u and v from the word averages, rather than assuming their norms.
u, v = {}, {}
for z in records:
    e, f = z["extra"]
    if e[0] != e[1] or f[0] != f[1]:
        continue
    multiplicity = hist[e, f]
    if e == f:
        u[z["path"]] = F(1, multiplicity)
    else:
        v[z["path"]] = F(2, multiplicity)
check("u_norm_squared", sum(c*c for c in u.values()) == F(11, 5))
check("v_norm_squared", sum(c*c for c in v.values()) == F(20, 3))
check("u_v_orthogonal", not (u.keys() & v.keys()))


def inner_poly(coeffs):
    return tuple(sum((coeffs.get(z["path"], F(0)) * z["xpoly"][k]
                      for z in records), F(0)) for k in range(3))


uplusv = dict(u)
uplusv.update(v)
check("witness_u_polynomial_identity", inner_poly(u) == (L*L/3+r*r/6, r*r/3, r*r/6))
check("witness_sum_polynomial_identity", inner_poly(uplusv) == (L*L, F(0), F(0)))
norm_coeffs = (
    sum(z["xpoly"][1]**2 for z in records) / r**4,
    sum(2*z["xpoly"][1]*z["xpoly"][2] for z in records) / r**4,
    sum(z["xpoly"][2]**2 for z in records) / r**4,
)
check("exact_norm_difference_polynomial", norm_coeffs == (F(35,54), F(0), F(7,216)))
check("uniform_norm_difference_constant", norm_coeffs[0]+norm_coeffs[2] == F(49,72))

C0 = F(1,3)+r*r/(6*L*L)
S, V = F(11,5), F(20,3)
A0 = C0*C0/S+(1-C0)**2/V
check("C0_exact", C0 == F(3953,11858))
check("A_increasing_for_all_closures", C0 > S/(S+V))
check("A0_exact", A0 == F(103564535,883847888))
m2 = L**4*A0
check("residual_norm_squared_lower", m2 == F(144990349,1113750000))
D = F(49,72)*r**4/m2
Dplane = F(25,16)*r**4/L**4
check("physical_k_bound_constant", D == F(154,932080815))
check("plane_bound_constant", Dplane == F(25,562448656))
check("plane_bound_dominated", 0 < Dplane < D)
check("log_upper_bound_domain", 0 < p*D < 1)
Elo = a*r*r/(4*b)
check("physical_pair_lower_constant", Elo == F(2,49375))
U = p*D/(7*(1-p*D))
check("count_rate_upper_constant", U == F(4199350034992,4147258968010555614431))
ratio = U/Elo
check("exact_ratio", ratio == F(103671453988865000,4147258968010555614431))
check("strict_rate_ratio_below_one_over_40000", 40000*ratio < 1)

result = {
    "status": "pass",
    "method": "stdlib exact rational arithmetic; exhaustive 729 legal endpoint words; no floating point",
    "checked_h_set": "0<h<1 (uniform symbolic inequalities; no angular sampling)",
    "analytic_arguments_not_replaced_by_fixtures": [
        "distinct-zero monodromy isolates directed parity",
        "parity projection preserves actual full class spans",
        "orientation-averaged vectors belong to the full spans",
        "intersection removal and line distance bound the actual projector norm",
        "canonical transfer deficit gives the full pair-rate lower bound",
    ],
    "input_pins": {
        "theory_commit": PIN,
        "theory_file": str(REPO / SOURCE_FILE),
        "theory_sha256": sha256(source).hexdigest(),
        "read_sections": [1,15,17,19,35,36,37,38,39,40],
        "count_file": str(COUNT_FILE),
        "count_sha256": sha256(count_bytes).hexdigest(),
    },
    "constants": {"p": rat(p), "m_squared": rat(m2), "D": rat(D),
                  "Dplane": rat(Dplane), "C2_upper_coefficient": rat(U),
                  "E_pair_lower_coefficient": rat(Elo), "upper_rate_ratio": rat(ratio)},
    "parity_word_count": len(records),
    "norm_difference_coefficients_after_r4_h2": [rat(x) for x in norm_coeffs],
    "word_table": [{"extra_matrix_entry_pair": [list(e),list(f)], "multiplicity": n}
                   for (e,f),n in sorted(hist.items())],
    "checks": checks,
    "proof_sha256": sha256((ROOT / "proof.txt").read_bytes()).hexdigest(),
    "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    "independent_review": False,
}
(ROOT / "verification.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": "pass", "checks": len(checks), "parity_words": len(records),
                  "D": rat(D), "C2_upper_coefficient": rat(U),
                  "E_pair_lower_coefficient": rat(Elo), "upper_rate_ratio": rat(ratio)}, indent=2))
