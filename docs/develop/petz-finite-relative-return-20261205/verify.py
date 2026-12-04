"""Supplementary finite-dimensional checks; proof.txt is the analytic proof."""
import numpy as np
from numpy.linalg import eigh, norm

rng = np.random.default_rng(20261205)

def sqrt_psd(x):
    w, v = eigh((x + x.conj().T) / 2)
    assert w[0] > -1e-10
    return (v * np.sqrt(np.maximum(w, 0))) @ v.conj().T

def inv_pd(x):
    w, v = eigh((x + x.conj().T) / 2)
    assert w[0] > 0
    return (v / w) @ v.conj().T

def min_eig(x):
    return eigh((x + x.conj().T) / 2)[0][0]

def ptr(x, n):
    return np.array([[np.trace(x[i*n:(i+1)*n, j*n:(j+1)*n])
                      for j in range(2)] for i in range(2)])

least_overlap_gap = 1
max_return_ratio = 0
for case in range(180):
    n = int(rng.integers(2, 7))
    r1, r2 = (n, n) if case % 2 == 0 else (int(rng.integers(1, n+1)), int(rng.integers(1, n+1)))
    # The rank-one/rank-one trace-zero case has W=0 generically, so use rank >=2 on one side.
    if r1 == r2 == 1:
        r2 = 2
    U1, _ = np.linalg.qr(rng.normal(size=(n, r1)) + 1j*rng.normal(size=(n, r1)))
    U2, _ = np.linalg.qr(rng.normal(size=(n, r2)) + 1j*rng.normal(size=(n, r2)))
    q = 10**rng.uniform(-3, np.log10(.49))
    w1 = np.exp(rng.uniform(-6, 0, r1)); w1 *= q / w1.sum()
    w2 = np.exp(rng.uniform(-6, 0, r2)); w2 *= (1-q) / w2.sum()
    a, d = np.diag(np.sqrt(w1)), np.diag(np.sqrt(w2))
    Z = rng.normal(size=(r1, r2)) + 1j*rng.normal(size=(r1, r2))
    M = d @ U2.conj().T @ U1 @ a
    Z -= M.conj().T * np.trace(M @ Z) / norm(M, 'fro')**2
    e = float(rng.choice([.05, .3, .7, .95, .99]))
    Z *= e / norm(Z, 2)
    W = a @ Z @ d
    sig = np.block([[a@a, W], [W.conj().T, d@d]])
    X = sqrt_psd(sig)
    X0 = np.block([[a, np.zeros((r1, r2))], [np.zeros((r2, r1)), d]])
    u, B, v = X[:r1, :r1], X[:r1, r1:], X[r1:, r1:]
    s, b = np.sqrt(1-e*e), 1-np.sqrt(1-e*e)
    slack1 = u - s*a - B @ inv_pd(v) @ B.conj().T
    slack2 = v - s*d - B.conj().T @ inv_pd(u) @ B
    assert min_eig(slack1) > -2e-9
    assert min_eig(slack2) > -2e-9
    T1 = u - B @ inv_pd(v) @ B.conj().T
    C1 = a@a - W @ inv_pd(d@d) @ W.conj().T
    direct = T1 @ inv_pd(np.eye(r1) + B @ inv_pd(v) @ inv_pd(v) @ B.conj().T) @ T1
    assert norm(C1-direct, 'fro') < 1e-9
    alpha = np.trace(a @ (u-s*a)).real
    beta = np.trace(d @ (v-s*d)).real
    z = norm(B, 'fro')**2
    assert alpha*beta >= z*z - 1e-11
    D2 = (X-X0) @ (X-X0)
    assert norm(D2[:r1, r1:], 'nuc') <= 2*z + 1e-10
    assert norm(D2[:r1, r1:], 'nuc') <= 2*np.sqrt(max(0, alpha*beta)) + 1e-10
    J = np.block([[U1, np.zeros((n, r2))], [np.zeros((n, r1)), U2]])
    Xe, X0e = J@X@J.conj().T, J@X0@J.conj().T
    Q = np.diag([q, 1-q]); Qi = np.diag(1/np.sqrt([q, 1-q]))
    assert norm(ptr(J@sig@J.conj().T, n)-Q, 'fro') < 1e-10
    assert min_eig(2*b*Q-ptr(J@D2@J.conj().T, n)) > -1e-9
    C = Qi @ ptr((X0e@Xe+Xe@X0e)/2, n) @ Qi
    gap = min_eig(C)-s
    least_overlap_gap = min(least_overlap_gap, gap)
    assert gap > -1e-7
    for trial in range(4):
        p = rng.normal(size=2)+1j*rng.normal(size=2);p /= norm(p)
        P = np.outer(p, p.conj())
        K = Qi@P@Qi
        F, F0 = Xe@np.kron(sqrt_psd(K), np.eye(n)), X0e@np.kron(sqrt_psd(K), np.eye(n))
        assert abs(norm(F, 'fro')**2-1) < 1e-7
        assert abs(norm(F0, 'fro')**2-1) < 1e-7
        assert np.trace(F0.conj().T@F).real >= s-1e-7
        distance = norm(F@F.conj().T-F0@F0.conj().T, 'nuc')
        assert distance <= 2*e+1e-7
        max_return_ratio = max(max_return_ratio, distance/(2*e))

print('PASS: 180 physical references, including unequal singular block supports.')
print('PASS: 720 arbitrary complex pure marginals and ordinary Petz comparisons.')
print('PASS: both Schur slacks, their independent block-inverse identity, product inequality,')
print('      off-diagonal nuclear bound, partial-trace order, overlap and return bound.')
print('Smallest random normalized overlap gap:', least_overlap_gap)
print('Largest random return norm divided by 2e:', max_return_ratio)

for e in [.2, .7, .99]:
    values=[]
    for q in [1e-2, 1e-4, 1e-6]:
        w=e*np.sqrt(q*(1-q)); S=np.array([[q,w],[w,1-q]])
        X=sqrt_psd(S);p0=np.diag([1.,0.])
        Y=X@p0@X/q
        actual=norm(Y-p0,'nuc')
        exact=2*e*np.sqrt(1-q)/np.sqrt(1+2*np.sqrt(q*(1-q)*(1-e*e)))
        assert abs(actual-exact)<2e-9
        values.append(actual/(2*e))
    print('PASS: exact physical attainment formula, e=',e,'ratios=',values)
print('All numerical checks are supplementary; no sampling claim substitutes for the analytic proof.')
