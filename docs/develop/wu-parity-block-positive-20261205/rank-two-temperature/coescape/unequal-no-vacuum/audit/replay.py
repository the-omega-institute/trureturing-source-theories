"""Independent exact replay. No supplied replay or oracle output is used."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

import sympy as s

BASE = Path(__file__).resolve().parent
PROOF = Path("/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/wu-parity-block-positive-20261205/rank-two-temperature/coescape/unequal-no-vacuum/proof.txt")
PIN = "9eec8dcdb5a15d714772ed846a6810514860648c"
REPO = "/Users/macstudio/omega/trureturing-source-theories"
SOURCE = "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md"
read_env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0")


def pinned_bytes(path):
    return subprocess.check_output(["git", "-C", REPO, "show", PIN + ":" + path], env=read_env)


source = pinned_bytes(SOURCE)
coefficient_path = "docs/develop/theory/ContextualSpacetimeQuantum/WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md"
primary_path = "docs/develop/wu-real-exponents-20261203/nontracial-ou-primary-source-check-20261117/source-evidence.json"
coefficient_source = pinned_bytes(coefficient_path)
primary_source = pinned_bytes(primary_path)
primary = json.loads(primary_source)["primary_source_passages"]
R = s.Rational
p, P, N = 6, R(36, 5), 793
t = [R(33, 32), R(33, 32)**2]
X = [v**p for v in t]
gamma = [P / (2 * (1 + v)) for v in X]
ab2 = P * (1 + X[1] - t[1]**5 - t[1]) / (2 * (X[1] - 1))
ab = [ab2 / 2, ab2]
A = [gamma[j] * t[j]**5 for j in range(2)]
B = [gamma[j] * t[j] for j in range(2)]
H = [gamma[j] * (X[j] - 1) - ab[j] for j in range(2)]
root = [0, 2, 3]
fifth = [v**5 for v in root]
lam = [R(v**6, N) for v in root]


def formula(x):
    a = sum(root[i] * x[i] for i in range(3))
    c = sum(fifth[i] * x[i] for i in range(3))
    q = sum(lam[i] * x[i] for i in range(3))
    F = H[1] * (1-q) - (A[1]*a*(sum(fifth)-c) + B[1]*c*(sum(root)-a))/N
    D = [(H[0]-H[1])*lam[i] - ((A[0]-A[1])*a*fifth[i] + (B[0]-B[1])*c*root[i])/N for i in range(3)]
    return s.expand(F), list(map(s.expand, D))


O = s.Matrix([[23, -36, 24], [36, 31, 12], [-24, 12, 41]])/49
assert O * O.T == s.eye(3)
assert O.det() == 1
x = [O[2, i]**2 for i in range(3)]
y = [O[0, i]**2 for i in range(3)]
F, D = formula(x)
interior = s.factor(F + sum(D[i]*y[i] for i in range(3)))
assert all(v > 0 for v in x)

# Literal physical four-by-four signed CAR replay.
e = s.Matrix([[0, 1], [0, 0]])
Z = s.diag(1, -1)
J = [s.kronecker_product(e, s.eye(2)), s.kronecker_product(Z, e)]
assert J[0]*J[1] + J[1]*J[0] == s.zeros(4)
assert J[0]*J[1].T + J[1].T*J[0] == s.zeros(4)
for j in range(2):
    assert J[j]*J[j].T + J[j].T*J[j] == s.eye(4)
embed = s.zeros(4, 3)
embed[1:4, 0:3] = O
rho = embed*s.diag(*lam)*embed.T
rr = embed*s.diag(*root)*embed.T
bb = embed*s.diag(*fifth)*embed.T
z = [rho[0, 0] + rho[1, 1], rho[0, 0] + rho[2, 2]]
mixed = []
direct = 0
for j in range(2):
    Tbr = s.trace(bb*J[j]*rr*J[j].T)/N
    Trb = s.trace(rr*J[j]*bb*J[j].T)/N
    mixed.append([Tbr, Trb])
    direct += H[j]*z[j] - A[j]*Tbr - B[j]*Trb
assert s.factor(direct-interior) == 0
assert interior < -R(14429, 10000)
assert interior > -R(29, 20)
assert sum(gamma) > 3
assert sum(R(7,10)**k/s.factorial(k) for k in range(5)) > 2

# Every physical orientation above a boundary x lies above the lesser
# of these two compression eigenvalue branches. Minimize all six exactly.
v = s.symbols("v", real=True)
edges = []
bound = -R(2879, 2000)
for k in range(3):
    i, j = [h for h in range(3) if h != k]
    xe = [s.Integer(0)]*3
    xe[i], xe[j] = v, 1-v
    Fe, De = formula(xe)
    for name, value in (("coordinate", Fe+De[k]), ("in_plane", Fe+(1-v)*De[i]+v*De[j])):
        poly = s.Poly(value, v)
        assert poly.degree() <= 2
        candidates = [(s.Integer(0), poly.eval(0)), (s.Integer(1), poly.eval(1))]
        qa, qb = poly.nth(2), poly.nth(1)
        if qa > 0:
            vertex = -qb/(2*qa)
            if 0 < vertex < 1:
                candidates.append((vertex, poly.eval(vertex)))
        argmin, minimum = min(candidates, key=lambda pair: pair[1])
        assert minimum >= bound
        lo = R(s.floor(10**6*minimum), 10**6)
        hi = lo + R(1, 10**6)
        assert lo < minimum < hi
        edges.append(dict(zero_index=k+1, variable_index=i+1, branch=name,
                          coefficients_ascending=[str(poly.nth(h)) for h in range(3)],
                          argmin=str(argmin), minimum=str(minimum),
                          minimum_decimal=str(s.N(minimum, 22)),
                          exact_rational_enclosure=[str(lo), str(hi)],
                          margin_above_claimed_bound=str(minimum-bound)))
boundary = min(s.Rational(edge["minimum"]) for edge in edges)
assert bound-interior > R(17, 5000)

# Independent symbolic compression identities for all x, including faces.
x1, x2 = s.symbols("x1 x2", real=True)
xx = [x1, x2, 1-x1-x2]
d1, d2, d3 = ds = s.symbols("d1 d2 d3", real=True)
Pperp = s.eye(3) - s.ones(3, 1)*s.Matrix([xx])
# This nonsymmetric projection is diagonally similar to I-sqrt(x)sqrt(x)^T
# in the open simplex; polynomial continuation includes the boundary.
K = Pperp*s.diag(*ds)*Pperp
ss = sum((1-xx[i])*ds[i] for i in range(3))
dd = sum(xx[i]*ds[(i+1)%3]*ds[(i+2)%3] for i in range(3))
assert s.expand(s.trace(K)-ss) == 0
assert s.expand((s.trace(K)**2-s.trace(K*K))/2-dd) == 0
assert s.factor(K.det()) == 0
Fsym, Dsym = formula(xx)
ssym = sum((1-xx[i])*Dsym[i] for i in range(3))
ddsym = sum(xx[i]*Dsym[(i+1)%3]*Dsym[(i+2)%3] for i in range(3))
degrees = [s.Poly(s.expand(2*Fsym+ssym), x1, x2).total_degree(),
           s.Poly(s.expand(Fsym**2+Fsym*ssym+ddsym), x1, x2).total_degree()]
assert degrees[0] <= 2 and degrees[1] <= 4

# Fermionic swap transports both literal physical jumps, with their signs.
U = s.Matrix([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,-1]])
assert U*J[0]*U.T == J[1]
assert U*J[1]*U.T == J[0]
for j in range(2):
    assert U*(J[j]*J[j].T)*U.T == J[1-j]*J[1-j].T

result = dict(pin=PIN, source_path=SOURCE,
              source_sha256=hashlib.sha256(source).hexdigest(),
              additional_pinned_sources=[dict(path=path, sha256=hashlib.sha256(data).hexdigest())
                                         for path, data in ((coefficient_path, coefficient_source), (primary_path, primary_source))],
              one_mode_source_excerpt=primary["Wu Theorem 3.1 (PDF p6)"],
              original_scope_excerpt=primary["Wu Remark 3.15 (PDF p20)"],
              reviewed_proof_sha256=hashlib.sha256(PROOF.read_bytes()).hexdigest(),
              p=p, t=list(map(str,t)), alpha_beta=list(map(str,ab)),
              gamma=list(map(str,gamma)), H=list(map(str,H)),
              x=list(map(str,x)), y=list(map(str,y)),
              physical_mixed_traces=[[str(a) for a in row] for row in mixed],
              interior=str(interior), interior_decimal=str(s.N(interior,30)),
              all_six_edges=edges, boundary_minimum=str(boundary),
              boundary_minimum_decimal=str(s.N(boundary,30)),
              exact_separation=str(boundary-interior),
              separation_decimal=str(s.N(boundary-interior,30)),
              claimed_separation_lower_bound="17/5000",
              fixture_polynomial_degrees=degrees,
              checks="All assertions passed; rational arithmetic only for certification.")
(BASE/"replay-output.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({k:result[k] for k in ("pin","interior_decimal","boundary_minimum_decimal","separation_decimal","fixture_polynomial_degrees","checks")}, indent=2))
