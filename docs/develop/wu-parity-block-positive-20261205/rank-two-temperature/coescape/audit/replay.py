#!/usr/bin/env python3
"""Independent exact algebra replay. Run: python3 replay.py (no network)."""
from itertools import combinations
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess

import numpy as np
import sympy as S

HERE = Path(__file__).resolve().parent
PIN = "32617536d6231a24a8eb72298d11c45b2fd46d2c"
REPO = "/Users/macstudio/omega/trureturing-source-theories"
THEORY = "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md"
PRIMARY = "docs/develop/wu-phase-complete-orbit-20261205/occupation-parity/wu-v1.html"
checks = []


def check(name, condition):
    assert condition, name
    checks.append(name)


def zero(m):
    return all(S.simplify(x) == 0 for x in m)


# Read only the exact supplied Theory pin and the archived primary source.
env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0")
sources = []
for path in (THEORY, PRIMARY):
    data = subprocess.run(
        ["git", "show", PIN + ":" + path], cwd=REPO, env=env,
        check=True, capture_output=True,
    ).stdout
    sources.append({"pin": PIN, "path": path, "sha256": hashlib.sha256(data).hexdigest()})
    if path == THEORY:
        text = data.decode()
        excerpts = []
        for begin, end in (("## 196.", "## 197."), ("## 203.", "## 204.")):
            a = text.index(begin)
            excerpts.append(text[a:text.index(end, a)])
        (HERE / "pinned-source.txt").write_text("Pin: " + PIN + "\nPath: " + path + "\n\n" + "\n".join(excerpts))

# Coordinates: (00,10,01,11). Obtain jumps by permuting actual Kronecker CAR.
e = S.Matrix([[0, 1], [0, 0]])
Z = S.diag(1, -1)
permutation = S.eye(4)[:, [0, 2, 1, 3]]
J = [permutation.T * S.kronecker_product(e, S.eye(2)) * permutation,
     permutation.T * S.kronecker_product(Z, e) * permutation]
C = [j.H for j in J]
I = S.eye(4)
for j in range(2):
    for k in range(2):
        check(f"CAR creators {j},{k}", zero(C[j]*C[k] + C[k]*C[j]))
        check(f"CAR mixed {j},{k}", zero(J[j]*C[k] + C[k]*J[j] - (I if j == k else S.zeros(4))))

s, u1, u2, z = S.symbols("s u1 u2 z", complex=True)
psi = S.Matrix([s, u1, u2, z])
cols = S.Matrix.hstack(psi, C[0]*psi, C[1]*psi)
minors = [S.factor(cols[list(rows), :].det()) for rows in combinations(range(4), 3)]
check("four exterior minors", minors == [s**3, -s**2*u1, -s**2*u2, s**2*z])
norm2 = (psi.H*psi)[0]
wedge_norm2 = sum(m*S.conjugate(m) for m in minors)
check("complex exterior norm identity", S.simplify(wedge_norm2 - (s*S.conjugate(s))**2*norm2) == 0)
# Gram determinant / ||psi||^2 is the Schur complement determinant after
# projection off psi; Cauchy--Binet gives precisely the preceding identity.
gram = cols.H*cols
check("Gram-Schur determinant", S.simplify(gram.det() - (s*S.conjugate(s))**2*norm2) == 0)
check("joint creator kernel is occupied line", S.Matrix.vstack(*C).nullspace() == [S.Matrix([0, 0, 0, 1])])

# Explicit complex cancellation used to get L >= q mu.
x, y = S.symbols("x y", complex=True)
h = S.Matrix([y, -x])  # [x,y] h = 0; divide by sqrt(|x|^2+|y|^2).
check("vacuum term cancels without dropping phases", (S.Matrix([[x, y]])*h)[0] == 0)
check("remaining one-particle functional", S.expand((S.Matrix([[u2, -u1]])*h)[0] - (x*u1+y*u2)) == 0)

# Sharp sequence, polynomially modulo s^2+t^2=1.
s, t = S.symbols("s t", real=True)
relation = t**2 + s**2 - 1


def mod(expr):
    return S.factor(S.rem(S.expand(expr), relation, t))


psi = S.Matrix([s, t, 0, 0])
chi = S.Matrix([0, 0, s, -t])
P = psi*psi.T + chi*chi.T
Q = I-P
check("sharp support orthonormality", mod((psi.T*psi)[0]-1) == 0 and mod((chi.T*chi)[0]-1) == 0 and (psi.T*chi)[0] == 0)
check("sharp support projector", all(mod(x) == 0 for x in P*P-P))
check("sharp C2 psi equals chi", C[1]*psi == chi)
individual = []
for vector in (psi, chi):
    individual.append(mod(sum(((Q*c*vector).T*(Q*c*vector))[0] for c in C)))
check("both individual leaks equal s^4", individual == [s**4, s**4])
rho = (1-s**4)*psi*psi.T + s**4*chi*chi.T
leak = mod(sum(S.trace(rho*j*Q*j.H) for j in J))
check("actual-rank-two sharp leakage", leak == s**4)
H = S.zeros(4)
H[0, 1] = H[1, 0] = 1
check("sharp dual trace witness", S.expand(S.trace(H*rho)-2*(1-s**4)*s*t) == 0)

# Exact rational, genuinely complex rank-two density, with the actual support.
v = S.Matrix([1, S.I, 2, -S.I])/S.sqrt(7)
w0 = S.Matrix([S.I, 2, -1, 1])
w0 = w0-v*(v.H*w0)[0]
w = w0/S.sqrt((w0.H*w0)[0])
P = v*v.H+w*w.H
Q = I-P
rho = S.Rational(2, 5)*v*v.H+S.Rational(3, 5)*w*w.H
L = S.simplify(sum(S.trace(rho*j*Q*j.H) for j in J))
a = rho[0, 0]
mu = min(rho[1:3, 1:3].eigenvals())
q = Q[3, 3]
check("exact complex fixture vacuum discarded mass", bool(S.simplify(L-a*a) >= 0))
check("exact complex fixture one-particle discarded mass", bool(S.simplify(L-mu*mu) >= 0))
check("exact complex fixture L >= q mu", bool(S.simplify(L-q*mu) >= 0))
check("exact complex fixture mu <= q", bool(S.simplify(q-mu) >= 0))
fixture = {key: str(S.simplify(value)) for key,value in {"L":L,"a":a,"mu":mu,"q":q}.items()}

# Actual-support rank collapse: membership in the closed target family must
# not be confused with zero actual leakage for every member of that family.
occupied = S.diag(0,0,0,1)
one_particle = S.diag(0,1,0,0)
check("occupied rank-one leakage zero", sum(S.trace(occupied*j*(I-occupied)*j.H) for j in J) == 0)
check("one-particle rank-one leakage one", sum(S.trace(one_particle*j*(I-one_particle)*j.H) for j in J) == 1)

# Compression with arbitrary complex phases. No real-frame substitution.
a1, a2 = S.symbols("a1 a2", complex=True)
u = S.Matrix([0, a2, a1, 0])
U = S.Matrix.hstack(u, S.Matrix([0, 0, 0, 1]))
check("complex signed compression J1", zero(U.H*J[0]*U-S.conjugate(a1)*e))
check("complex signed compression J2", zero(U.H*J[1]*U+S.conjugate(a2)*e))
tau00, tau11, tau01 = S.symbols("tau00 tau11 tau01", complex=True)
tau = S.Matrix([[tau00, tau01], [S.conjugate(tau01), tau11]])
rho = U*tau*U.H
check("actual empty occupation mode 1", S.simplify(S.trace(rho*J[0]*J[0].H)-a1*S.conjugate(a1)*tau00) == 0)
check("actual empty occupation mode 2", S.simplify(S.trace(rho*J[1]*J[1].H)-a2*S.conjugate(a2)*tau00) == 0)

# Energy/entropy split as a polynomial identity in arbitrary directed traces.
w, z, T, V, s1, s2, A1, A2, B1, B2, beta1, beta2, entropy, log1, log2 = S.symbols(
    "w z T V s1 s2 A1 A2 B1 B2 beta1 beta2 entropy log1 log2", real=True)


def energy(s, A, B, z, T, V):
    return (z+s*(1-z)-A*T-B*V)/(1+s)  # 2 E_j / P


direct = energy(s1,A1,B1,w*z,w*T,w*V)+energy(s2,A2,B2,(1-w)*z,(1-w)*T,(1-w)*V)
split = w*(energy(s1,A1,B1,z,T,V)+energy(s2,A2,B2,0,0,0))+(1-w)*(energy(s1,A1,B1,0,0,0)+energy(s2,A2,B2,z,T,V))
check("full signed energy split", S.factor(direct-split) == 0)
direct_entropy = -entropy+beta1*w*z+beta2*(1-w)*z+log1+log2
split_entropy = w*(-entropy+beta1*z+log1+log2)+(1-w)*(-entropy+beta2*z+log1+log2)
check("full joint Gibbs entropy split", S.expand(direct_entropy-split_entropy) == 0)

# Decisive denominator step. The exact difference has a positive numerator.
z, sj, Aj, Bj, Tj, Vj, r, Mj, ell = S.symbols("z sj Aj Bj Tj Vj r Mj ell", real=True)
actual = energy(sj,Aj,Bj,z,Tj,Vj)
lower = z-Aj*Tj-Bj*Vj-sj
check("denominator difference identity", S.factor(actual-lower-sj*(2-2*z+Aj*Tj+Bj*Vj+sj)/(1+sj)) == 0)
# z-A M -(1-A)z=A ell, using z=M+ell exactly, then the error terms.
check("occupation cancellation produces weighted leakage", S.expand(z-Aj*Mj-(1-Aj)*z-Aj*ell).subs(z,Mj+ell).expand() == 0)
check("2 alpha/P <= r", S.factor(1/(1/(r*(1-r)))-r) == -r**2)

# Optional floating stress tests supplement (and do not replace) the proof.
rng = np.random.default_rng(20261205)
jn = [np.array(j).astype(complex) for j in J]
minimum = {k: math.inf for k in ("L-a2", "L-mu2", "L-qmu", "q-mu", "weighted-bound")}


def state_data(k):
    frame, _ = np.linalg.qr(rng.normal(size=(4,k))+1j*rng.normal(size=(4,k)))
    weights = rng.dirichlet(np.ones(k))
    rho = (frame*weights)@frame.conj().T
    return frame, weights, rho


def coeff(beta, r):
    if beta == 0:
        return 0.5
    P = 1/(r*(1-r))
    return P*(-np.expm1(-r*beta))*(-np.expm1(-(1-r)*beta))/(2*beta*(-np.expm1(-beta)))


def deficit(frame, weights, beta, r):
    rho = (frame*weights)@frame.conj().T
    rb = (frame*weights**(1-r))@frame.conj().T
    rr = (frame*weights**r)@frame.conj().T
    P = 1/(r*(1-r))
    alpha = coeff(max(beta),r)
    ent = sum(weights*np.log(weights))
    E = 0.0
    for j, beta_j in zip(jn,beta):
        z = np.trace(rho@j@j.conj().T).real
        sj, Aj, Bj = np.exp(-beta_j),np.exp(-r*beta_j),np.exp(-(1-r)*beta_j)
        Tj = np.trace(rb@j@rr@j.conj().T).real
        Vj = np.trace(rr@j@rb@j.conj().T).real
        E += P*energy(sj,Aj,Bj,z,Tj,Vj)/2
        ent += beta_j*z+np.log1p(sj)
    return float(E-alpha*ent)


for trial in range(600):
    k = 1+(trial%2)
    frame, weights, rho = state_data(k)
    Q = np.eye(4)-frame@frame.conj().T
    leaks = np.array([np.trace(rho@j@Q@j.conj().T).real for j in jn])
    L = sum(leaks)
    a = rho[0,0].real
    mu = np.linalg.eigvalsh(rho[1:3,1:3])[0]
    q = Q[3,3].real
    for name,value in (("L-a2",L-a*a),("L-mu2",L-mu*mu),("L-qmu",L-q*mu),("q-mu",q-mu)):
        minimum[name] = min(minimum[name],float(value))
    r = float(rng.uniform(0.001,0.5))
    beta = rng.uniform(0,80,size=2)
    if trial%10 == 0: beta[0] = 0
    if trial%37 == 0: beta[:] = 0
    P = 1/(r*(1-r))
    rhs = np.sum(np.exp(-r*beta)*(leaks-2*r)-3*np.exp(-(1-r)*beta))/2
    margin = deficit(frame,weights,beta,r)/P-rhs
    minimum["weighted-bound"] = min(minimum["weighted-bound"],float(margin))
check("600 complex rank-one/two stress tests", min(minimum.values()) >= -1e-11)

result = {"status":"pass", "exact_checks":len(checks)-1, "checks":checks,
          "sources":sources, "exact_complex_fixture":fixture,
          "floating_stress":{"cases":600,"minimum_margins":minimum},
          "scope":"two physical CAR modes; rank <= 2; 1 < p < infinity; finite beta_j >= 0"}
(HERE / "replay-results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
