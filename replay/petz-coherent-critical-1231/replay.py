#!/usr/bin/env python3
"""Finite exact checks for proof.txt. Uses SymPy; writes no files.

Universal statements are proved in proof.txt. No floating-point checks or
sampling are used here. All identities and comparisons below are exact.
"""

import hashlib
import json
from pathlib import Path

import sympy as s

checks = []
I2 = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
R = s.Rational
kron = s.kronecker_product


def simp(x):
    if isinstance(x, s.MatrixBase):
        return x.applyfunc(s.simplify)
    return s.simplify(x)


def equal(label, lhs, rhs):
    d = simp(lhs - rhs)
    assert d == s.zeros(*d.shape) if isinstance(d, s.MatrixBase) else d == 0, label
    checks.append(label)


def nonzero(label, value):
    v = simp(value)
    assert v != s.zeros(*v.shape) if isinstance(v, s.MatrixBase) else v != 0, label
    checks.append(label)


def nonnegative(label, value):
    v = simp(value)
    assert v.is_nonnegative is True, (label, v)
    checks.append(label)


def hs2(a):
    return simp(s.trace(a.H * a))


def retained(a):
    return s.Matrix(2, 2, lambda i, j: sum(a[2*i+l, 2*j+l] for l in range(2)))


def apply_env(a, kraus):
    return simp(sum((kron(I2, k) * a * kron(I2, k.H) for k in kraus), s.zeros(4)))


def env_entry(a, l, m):
    return s.Matrix(2, 2, lambda i, j: a[2*i+l, 2*j+m])


def root2(a):
    """Positive square root of a faithful positive 2 by 2 matrix."""
    delta = s.sqrt(s.det(a))
    return simp((a + delta * I2) / s.sqrt(s.trace(a) + 2*delta))


# Both square roots are rational, so the original reference and return,
# the comparison channel, and the forward drift are all rational matrices.
S = s.Matrix([[R(7, 10), R(1, 10)], [R(1, 10), R(7, 10)]])
G = S.copy()
tau = S*S
B = G*G
A = I2/2
z = (3+4*s.I)/5
V = s.diag(z, s.conjugate(z))
W = s.diag(I2, V)
labels = [s.diag(1, z), s.diag(1, s.conjugate(z))]
effects = [s.diag(1, 0), s.diag(0, 1)]
weights = [R(1, 2), R(1, 2)]
tau0 = I2/2
b = R(7, 25)
mu = R(3, 5)
epsilon = R(7, 25)
eta = s.ones(2)/2

equal("tau normalization", s.trace(tau), 1)
equal("B normalization", s.trace(B), 1)
equal("faithful tau determinant", tau.det(), R(144, 625))
equal("B shape", B, (I2+b*X)/2)
equal("coherent mixture", tau, (1-epsilon)*tau0+epsilon*eta)
equal("unitary V", V.H*V, I2)
nonzero("genuine environmental coherence", tau*V-V*tau)

rho = simp(W*kron(A, tau)*W.H)
sigma = simp(W*kron(B, tau)*W.H)
sigmaroot = simp(W*kron(G, S)*W.H)
equal("actual physical reference root", sigmaroot*sigmaroot, sigma)
equal("rho trace", s.trace(rho), 1)
equal("sigma trace", s.trace(sigma), 1)
P, Q = retained(rho), retained(sigma)
equal("actual P", P, I2/2)
equal("actual Q", Q, (I2+b*mu*X)/2)
L = simp(Q.inv()/2)
equal("actual likelihood relation", Q*L, P)
ell = 1/(1-b*mu)
equal("actual likelihood largest eigenvalue", ell, R(125, 104))
equal("likelihood characteristic equation", (L-ell*I2).det(), 0)
nonzero("control does not commute with actual likelihood", W*kron(L,I2)-kron(L,I2)*W)

Y = simp(sigmaroot*kron(L,I2)*sigmaroot)
equal("actual return trace", s.trace(Y), 1)
rho0 = apply_env(rho, effects)
sigma0 = apply_env(sigma, effects)
rho0_direct = sum((weights[l]*kron(labels[l]*A*labels[l].H, effects[l]) for l in range(2)), s.zeros(4))
sigma0_direct = sum((weights[l]*kron(labels[l]*B*labels[l].H, effects[l]) for l in range(2)), s.zeros(4))
equal("actual phase-measured source", rho0, rho0_direct)
equal("actual phase-measured reference", sigma0, sigma0_direct)
sigma0root = simp(W*kron(G, I2/s.sqrt(2))*W.H)
equal("diagonal reference root", sigma0root*sigma0root, sigma0)
Y0 = simp(sigma0root*kron(L,I2)*sigma0root)
equal("diagonal recomputed return trace", s.trace(Y0), 1)
forwardY = apply_env(Y, effects)
nonzero("true nonzero forward benchmark drift", forwardY-Y0)
equal("forward return trace", s.trace(forwardY), 1)

J = [simp(S*effects[l]/s.sqrt(weights[l])) for l in range(2)]
equal("J Kraus completeness", sum((k.H*k for k in J), s.zeros(2)), I2)
Jrho0 = apply_env(rho0, J)
Jsigma0 = apply_env(sigma0, J)
JY0 = apply_env(Y0, J)
Sc = kron(I2,S)
equal("J physical source identity", Jrho0, Sc*W*kron(A,I2)*W.H*Sc)
equal("J physical reference identity", Jsigma0, Sc*W*kron(B,I2)*W.H*Sc)
equal("J keeps actual P", retained(Jrho0), P)
equal("J keeps actual Q", retained(Jsigma0), Q)
equal("J transported return trace", s.trace(JY0), 1)

q = hs2(V*S-S*V)
equal("exact square-root commutator", q, R(32,625))
equal("entrywise commutator identity", q, sum(abs(S[l,m])**2*abs(V[l,l]-V[m,m])**2 for l in range(2) for m in range(2)))
nonnegative("phase-variance coherence bound", 2*epsilon*(1-mu**2)-q)

Ts = W*kron(I2/s.sqrt(2),S)
Ts_hat = Sc*W*kron(I2/s.sqrt(2),I2)
equal("source amplitude original", Ts*Ts.H, rho)
equal("source amplitude simulated", Ts_hat*Ts_hat.H, Jrho0)
equal("source amplitude squared difference", hs2(Ts-Ts_hat), A[1,1]*q)

Tr = W*kron(G,S)
Tr_hat = Sc*W*kron(G,I2)
equal("reference amplitude original", Tr*Tr.H, sigma)
equal("reference amplitude simulated", Tr_hat*Tr_hat.H, Jsigma0)
equal("reference amplitude squared difference", hs2(Tr-Tr_hat), B[1,1]*q)

# We avoid sqrt(L) by evaluating ||D sqrt(L)||_2^2 as Tr L D*D.
Hr = sigmaroot
Hr_hat = simp(Sc*W*kron(G,I2)*W.H)
equal("transported-return amplitude Gram", Hr_hat*kron(L,I2)*Hr_hat.H, JY0)
D = simp(Hr-Hr_hat)
backward_amplitude_squared = simp(s.trace(kron(L,I2)*D.H*D))
nonnegative("backward actual-return amplitude bound", ell*B[1,1]*q-backward_amplitude_squared)

forward_amplitude_squared = 0
for l in range(2):
    old_gram = s.zeros(2)
    new_gram = s.zeros(2)
    for m in range(2):
        Hlm = simp(S[l,m]*labels[l]*G*labels[m].H)
        Glm = simp(S[l,m]*labels[l]*G*labels[l].H)
        old_gram += Hlm*L*Hlm.H
        new_gram += Glm*L*Glm.H
        diff = simp(Hlm-Glm)
        forward_amplitude_squared += s.trace(L*diff.H*diff)
    equal(f"forward original row Gram {l}", old_gram, env_entry(forwardY,l,l))
    equal(f"forward target row Gram {l}", new_gram, env_entry(Y0,l,l))
forward_amplitude_squared = simp(forward_amplitude_squared)
nonnegative("forward actual-return amplitude bound", ell*B[1,1]*q-forward_amplitude_squared)

# A different, actual environment-only compression: measure in the X basis.
# Its output is a classical 2-register; its genuine reference roots are
# computed row by row, and are not inferred from a transported benchmark.
plus = s.Matrix([1,1])/s.sqrt(2)
minus = s.Matrix([1,-1])/s.sqrt(2)
e0, e1 = s.eye(2)[:,0], s.eye(2)[:,1]
C = [e0*plus.H, e1*minus.H]
equal("C Kraus completeness", sum((k.H*k for k in C), s.zeros(2)), I2)
rhoC, sigmaC = apply_env(rho,C), apply_env(sigma,C)
equal("C keeps actual P", retained(rhoC), P)
equal("C keeps actual Q", retained(sigmaC), Q)
rootC = sum((kron(root2(env_entry(sigmaC,l,l)),effects[l]) for l in range(2)),s.zeros(4))
rootC = simp(rootC)
equal("actual compressed reference root", rootC*rootC, sigmaC)
YC = simp(rootC*kron(L,I2)*rootC)
equal("genuine recomputed compressed return trace", s.trace(YC), 1)
nonzero("C also has nonzero benchmark drift", YC-apply_env(Y,C))

proof = Path(__file__).with_name("proof.txt")
output = {
    "status": "PASS",
    "arithmetic": "exact SymPy rational/algebraic; no numerical sampling",
    "assertions": len(checks),
    "checks": checks,
    "theory_pin": "c5a957637755ccb5119337671879ac03efc33e2c",
    "proof_sha256": hashlib.sha256(proof.read_bytes()).hexdigest(),
    "fixture": {
        "b": str(b), "mu": str(mu), "epsilon": str(epsilon),
        "q": str(q), "ell": str(ell),
        "backward_return_amplitude_squared": str(backward_amplitude_squared),
        "forward_return_amplitude_squared": str(forward_amplitude_squared),
        "return_amplitude_upper_bound": str(ell*B[1,1]*q),
        "forward_benchmark_drift_hs_squared": str(hs2(forwardY-Y0)),
        "P": str(P), "Q": str(Q), "L": str(L),
    },
    "scope": "Finite checks support identities only. Universal encoder and asymptotic statements use the analytic proof and cited accepted XIX theorems."
}
print(json.dumps(output, indent=2, sort_keys=True))
