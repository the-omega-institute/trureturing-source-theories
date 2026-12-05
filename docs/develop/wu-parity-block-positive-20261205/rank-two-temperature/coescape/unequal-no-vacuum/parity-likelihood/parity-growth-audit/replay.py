#!/usr/bin/env python3
"""Finite checks supporting review.txt; no asymptotic conclusion by sampling."""
import itertools
import math
from pathlib import Path

import mpmath as mp
import numpy as np


def projector(v):
    return np.outer(v, v.conj())


def tensor(xs):
    out = np.array([[1.0 + 0j]])
    for x in xs:
        out = np.kron(out, x)
    return out


def count_projection(p, n, counts):
    eye = np.eye(3)
    out = np.zeros((3**n, 3**n), dtype=complex)
    for mask in itertools.product((0, 1), repeat=n):
        if sum(mask) in counts:
            out += tensor([p if x else eye-p for x in mask])
    return out


def norm(x):
    return np.linalg.norm(x, 2)


def hs2(x):
    return float(np.vdot(x, x).real)


def trace(x):
    return float(np.trace(x).real)


def basis(p):
    vals, vecs = np.linalg.eigh((p+p.conj().T)/2)
    return vecs[:, vals > 0.5]


def root(x):
    vals, vecs = np.linalg.eigh((x+x.conj().T)/2)
    return (vecs*np.sqrt(np.maximum(vals, 0))) @ vecs.conj().T


def check_le(x, y, name, tol=2e-10):
    assert x <= y+tol*max(1.0, abs(x), abs(y)), (name, x, y)


vp = np.array([1, 1, 1], complex)/math.sqrt(3)
vm = np.array([1, 1, -1], complex)/math.sqrt(3)
w = np.array([1, -1, 0], complex)/math.sqrt(2)
rp = np.array([1, 1, 2], complex)/math.sqrt(6)
rm = np.array([1, 1, -2], complex)/math.sqrt(6)
pi = np.diag([-1, -1, 1])
eye3 = np.eye(3)
m = 7/9
p = 16/21
tau = math.log(3)-p*math.log(4)
print(f"m={m:.16g}, p={p:.16g}, tau={tau:.16g}")
assert tau > 0
assert np.allclose(pi @ vp, -vm)
assert np.allclose(pi @ vm, -vp)
assert np.allclose(pi @ w, -w)

# Both cross orientations, both count products, and the join formula.
n = 5
q, q0 = 0.74, 0.68
h, h0 = math.ceil(q*n), math.ceil(q0*n)
sn = tensor([pi]*n)
eye = np.eye(3**n)
for phase in (False, True):
    opening = math.exp(-0.4*n)
    if phase:
        dt = np.diag([np.exp(1j*opening/3), np.exp(-1j*opening/3), 1])
        u = dt.conj().T @ vp
        a, b = 2/3, 1/6
        rare = 2*math.sin(opening/6)**2/3
        common = (1-rare)/2
        vdelta = dt @ vm
        rphase = np.array([[2, -np.exp(1j*opening), 1],
                           [-np.exp(-1j*opening), 2, 1], [1, 1, 2]], complex)/6
        assert np.allclose(rphase @ vdelta, rare*vdelta)
        assert np.allclose(dt @ pi, pi @ dt)
        assert np.allclose(dt.conj().T @ vdelta, vm)
        assert np.isclose(abs(np.vdot(u, vm))**2, (2*math.cos(opening/3)-1)**2/9)
        assert np.isclose(abs(np.vdot(u, vp))**2, (2*math.cos(opening/3)+1)**2/9)
        pw = 1/6+math.sin(opening/3)**2/3
    else:
        u = vp
        a, b = (2-opening)/3, (1+opening)/6
        common, rare = (3-opening)/6, opening/3
        pw = b
    a1 = b*eye3+(a-b)*projector(u)
    an = tensor([a1]*n)
    ar = root(an)
    ap = sn @ an @ sn
    f = count_projection(projector(u), n, range(h, n+1))
    fp = sn @ f @ sn
    f0 = count_projection(projector(u), n, range(h0, n+1))
    x = eye-f
    lam = a**h*b**(n-h)
    lam0 = a**h0*b**(n-h0)
    bf = basis(f)
    bfp = basis(fp)
    combined = np.concatenate([bf, bfp], axis=1)
    ug, sv, _ = np.linalg.svd(combined, full_matrices=False)
    ug = ug[:, sv > 1e-9]
    g = ug @ ug.conj().T
    v = bfp.conj().T @ x @ bfp
    vinv = bfp @ np.linalg.inv(v) @ bfp.conj().T
    assert norm(eye-g-(x-x @ fp @ vinv @ fp @ x)) < 1e-10
    assert norm(sn @ g-g @ sn) < 1e-10
    check_le(norm(ar @ x @ fp)**2,
             lam0+lam*norm(f0 @ fp)**2, "opposite-orientation spectral split")
    for cut, fc in ((q, f), (q0, f0)):
        t = 0.2
        eu = eye3+(math.exp(t/2)-1)*projector(u)
        eup = eye3+(math.exp(t/2)-1)*projector(pi @ u)
        upper = math.exp(-t*(cut+q)*n/2)*norm(eu @ eup)**n
        check_le(norm(fc @ fp), upper, "count projection angle")
    mm = trace(a1 @ (eye3-projector(vm)))
    nn = trace(a1 @ projector(vm))
    mprime = trace(a1 @ (eye3-projector(vp)))
    nprime = trace(a1 @ projector(vp))
    for j in (0, 1):
        qj = count_projection(projector(vm), n, {j})
        qjp = sn @ qj @ sn
        tq = trace(an @ qj)
        tqp = trace(an @ qjp)
        assert np.isclose(tq, math.comb(n, j)*mm**(n-j)*nn**j)
        assert np.isclose(tqp, math.comb(n, j)*mprime**(n-j)*nprime**j)
        assert np.isclose(trace(ap @ qjp), tq)
        check_le(lam*trace(f @ qj), tq, "direct weighted trace")
        check_le(lam*trace(fp @ qjp), tq, "conjugate weighted trace")
        if not phase:
            assert norm(fp @ qj) < 1e-10
            assert norm(f @ qjp) < 1e-10
            assert np.isclose(tqp, math.comb(n, j)*(2*b)**(n-j)*a**j)
        # Explicit bounds from the two separate correction estimates.
        cvi = norm(vinv)
        direct_bound = 2*hs2(ar @ x @ qj)
        direct_bound += 4*lam*cvi**2*(hs2(fp @ qj)+norm(fp @ f)**2*hs2(f @ qj))
        check_le(hs2(ar @ (eye-g) @ qj), direct_bound, "direct filtered cost")
        opposite_bound = 2*tqp
        opposite_bound += 4*(lam0+lam*norm(f0 @ fp)**2)*cvi**2*(hs2(fp @ qjp)+hs2(f @ qjp))
        check_le(hs2(ar @ (eye-g) @ qjp), opposite_bound, "opposite filtered cost")
    # Small w sectors: trace identity needs no commutation with A.
    wproj = eye-count_projection(eye3-projector(w), n, {n})
    wtrace = sum(math.comb(n, l)*pw**(n-l)*(1-pw)**l for l in range(n))
    assert np.isclose(trace(an @ wproj), wtrace)
    if phase:
        assert norm(an @ wproj-wproj @ an) > 1e-5
        assert norm(g @ wproj-wproj @ g) > 1e-5
    # Full finite column construction for M=1, k=0, L0=4 (N=5).
    # Empty filtered subspaces are allowed by the analytic argument.
    delta = 1/64
    columns, raw_columns = [], []
    for j in (0, 1):
        qj = count_projection(projector(vm), n, {j})
        for qfamily in (qj, sn @ qj @ sn):
            qb = basis((eye-wproj) @ qfamily)
            if j:
                cg = qb.conj().T @ g @ qb
                vals, vecs = np.linalg.eigh((cg+cg.conj().T)/2)
                qb = qb @ vecs[:, vals <= delta]
            raw_columns.append(qb)
            columns.append((eye-wproj) @ (eye-g) @ qb if j else qb)
    unmodified = np.concatenate(raw_columns, axis=1)
    modified = np.concatenate(columns, axis=1)
    check_le(norm(modified-unmodified), 1/4, "addition map perturbation")
    usv = np.linalg.svd(unmodified, compute_uv=False)
    msv = np.linalg.svd(modified, compute_uv=False)
    assert min(usv) >= math.sqrt(3/4)-1e-10
    assert min(msv) >= math.sqrt(3/4)-1/4-1e-10
    ub, _, _ = np.linalg.svd(modified, full_matrices=False)
    test = wproj+ub @ ub.conj().T
    assert norm(test @ test-test) < 1e-9
    assert norm(sn @ test-test @ sn) < 1e-9
    bn = tensor([common*(eye3-projector(vm))+rare*projector(vm)]*n)
    risk = (trace(an @ test)+trace(bn @ (eye-test)))/2
    print(f"{'phase' if phase else 'mixing'}: N={n}, columns={modified.shape[1]}, "
          f"min singular={min(msv):.8g}, finite even-projection risk={risk:.10g}")

# Combined-support Gram bound in w-perpendicular sectors, M=1.
for ell in range(5, 21):
    labels = [()] + [(i,) for i in range(ell)]
    overlap = np.ones((len(labels), len(labels)), dtype=complex)
    for i, rare_left in enumerate(labels):
        for j, rare_right in enumerate(labels):
            overlap[i, j] = math.prod(np.vdot(vm if z in rare_left else rp,
                                             vp if z in rare_right else rm)
                                      for z in range(ell))
    upper = (ell+1)*3.0**(-(ell-2))
    check_le(norm(overlap), upper, "support angle by Hilbert-Schmidt bound")
    check_le(upper, 1/4, "fixed L0=4 for M=1")
print("M=1 support-angle bounds passed for ell=5,...,20; limit follows from polynomial/exponential decay.")

# Stable arbitrary-precision evaluation of the exp(-c N^2) analytic bound.
# Exact one-site mismatch rho=||P(I-E)||; the proof uses rho=O(delta).
mp.mp.dps = 100
sigma = mp.mpf('0.17')
qq = mp.mpf('0.73')
for nn in (40, 80, 160):
    dd = mp.exp(-sigma*nn)
    cc = mp.cos(dd/3)
    mismatch = mp.sqrt(1-(2*cc+1)**2/9)
    log_bound = nn*mp.log(4)+(mp.ceil(qq*nn)-2)*mp.log(mismatch)
    assert log_bound < 0
    print(f"phase suppression N={nn}: log(bound)/N^2={float(log_bound/nn**2):.9g}")
print(f"Limiting quadratic coefficient is -sigma*q={float(-sigma*qq):.9g}.")
print("PASS: finite identities and projection checks. Asymptotic proof is in review.txt.")
