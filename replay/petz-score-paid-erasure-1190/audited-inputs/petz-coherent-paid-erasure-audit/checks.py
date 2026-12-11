#!/usr/bin/env python3
"""Independent finite corroboration; the quantified proof is in audit.txt.

Reads only the supplied sources and pinned checkout. Writes checks-output.json
only beside this file. No builds, network access or repository mutations.
"""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import os
import subprocess
import numpy as np
import mpmath as mp

OUT = Path(__file__).resolve().parent
BASE = OUT.parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '307658b0a57b45aeb397a3619837766bea533645'
RNG = np.random.default_rng(202612120329)


def tr(x):
    return float(np.trace(x).real)


def hs2(x):
    return float(np.vdot(x, x).real)


def op(x):
    return float(np.linalg.norm(x, 2))


def tn(x):
    return float(np.abs(np.linalg.eigvalsh((x + x.conj().T) / 2)).sum())


def fun(x, f, supported=False):
    w, v = np.linalg.eigh((x + x.conj().T) / 2)
    assert w.min() > -1e-12
    a = np.zeros_like(w)
    keep = w > 1e-13 if supported else np.ones(len(w), dtype=bool)
    a[keep] = f(w[keep])
    return (v * a) @ v.conj().T


def root(x):
    return fun(x, lambda w: np.sqrt(np.maximum(0, w)))


def log(x):
    return fun(x, np.log, supported=True)


def rel(x, y):
    wy, vy = np.linalg.eigh(y)
    ker = vy[:, wy < 1e-13]
    assert op(ker.conj().T @ x) < 1e-11 if ker.size else True
    return tr(x @ (log(x) - log(y)))


def ptr(x, n):
    return np.trace(x.reshape(2, n, 2, n), axis1=1, axis2=3)


def herm(m):
    z = RNG.normal(size=(m, m)) + 1j * RNG.normal(size=(m, m))
    return (z + z.conj().T) / 2


def centered(n):
    z = herm(2 * n)
    z -= np.kron(ptr(z, n) / n, np.eye(n))
    return z / max(op(z), 1e-14)


def join(h, t, r, n):
    ans = np.zeros((2 * (r + n), 2 * (r + n)), dtype=complex)
    ih = [i * (r + n) + j for i in range(2) for j in range(r)]
    it = [i * (r + n) + r + j for i in range(2) for j in range(n)]
    ans[np.ix_(ih, ih)] = h
    ans[np.ix_(it, it)] = t
    return ans


def erase(x, r, n):
    out = np.zeros((2 * (r + 1), 2 * (r + 1)), dtype=complex)
    kraus = []
    kept = np.zeros((r + 1, r + n))
    kept[:r, :r] = np.eye(r)
    kraus.append(kept)
    for j in range(n):
        k = np.zeros_like(kept)
        k[r, r + j] = 1
        kraus.append(k)
    assert op(sum(k.conj().T @ k for k in kraus) - np.eye(r + n)) < 1e-14
    for k in kraus:
        z = np.kron(np.eye(2), k)
        out += z @ x @ z.conj().T
    return out


def source_receipts():
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    stems = ['', '_CONTINUATION_IV', '_CONTINUATION_VI', '_CONTINUATION_XXII']
    paths = ['docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING' + s + '.md'
             for s in stems]
    rows = subprocess.check_output(['git', 'ls-tree', PIN, *paths], cwd=REPO, env=env).decode().splitlines()
    receipts = []
    old = json.loads((BASE / 'petz-score-witness-budget/source-evidence.json').read_text())
    for row in rows:
        meta, p = row.split('\t')
        blob = meta.split()[-1]
        b = (REPO / p).read_bytes()
        assert hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest() == blob
        digest = hashlib.sha256(b).hexdigest()
        prior = next(x for x in old['sources'] if x['path'] == p)
        assert digest == prior['sha256']
        receipts.append(dict(path=p, bytes=len(b), blob_sha1=blob, sha256=digest,
                             equals_earlier_reviewed_version=True))
    assert len(receipts) == 4
    inputs = []
    for p in [BASE / 'petz-coherent-paid-erasure/proof.txt',
              BASE / 'petz-score-witness-budget/proof.txt',
              BASE / 'petz-score-witness-budget-audit/audit.txt']:
        b = p.read_bytes()
        inputs.append(dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest()))
    return dict(immutable_pin=PIN, manuscripts=receipts, supplied_inputs=inputs)


def physical_case(n, eps, alpha, beta, kind, mode):
    g = alpha + beta
    theta = 0.05
    r = 1 if kind == 'diagonal' else 2
    L = np.diag([1 - alpha, 1 + beta])
    Q = np.diag([beta / g, alpha / g]).astype(complex)
    if kind == 'correlated':
        Q[0, 1] = 0.04 + 0.03j
        Q[1, 0] = Q[0, 1].conjugate()
    P = root(Q) @ L @ root(Q)
    assert min(np.linalg.eigvalsh(P - theta * np.eye(2) / 2)) > 0
    tau = np.diag([1., 0.]) if kind == 'singular' else np.eye(r) / r
    Ah = np.kron(P - theta * np.eye(2) / 2, tau)
    Bh = np.kron(Q - theta * np.eye(2) / 2, tau)
    if kind == 'correlated':
        for h in (Ah, Bh):
            h += 0.1 * np.linalg.eigvalsh(h).min() * centered(r)
    B = centered(n) if n > 1 else np.zeros((2, 2))
    C = centered(n) if n > 1 else np.zeros((2, 2))
    A = C if mode == 'unequal' else B if mode == 'equal' else 0.99 * B + 0.01 * C
    D = A - B
    I = np.eye(2 * n)
    S, U = I + eps * B, I + eps * A
    G = root(S)
    rho = join(Ah, theta * U / (2 * n), r, n)
    sigma = join(Bh, theta * S / (2 * n), r, n)
    rhoT, sigmaT = erase(rho, r, n), erase(sigma, r, n)
    assert abs(tr(rho) - 1) < 2e-14 and abs(tr(sigma) - 1) < 2e-14
    assert op(ptr(rho, r + n) - P) < 2e-14
    assert op(ptr(sigma, r + n) - Q) < 2e-14
    assert op(ptr(rhoT, r + 1) - P) < 2e-14
    assert op(ptr(sigmaT, r + 1) - Q) < 2e-14
    probe = herm(2 * (r + n))
    assert op(ptr(erase(probe, r, n), r + 1) - ptr(probe, r + n)) < 2e-13
    iq = fun(Q, lambda w: 1 / np.sqrt(w))
    Lact = iq @ ptr(rho, r + n) @ iq
    assert op(Lact - L) < 2e-14
    Y = root(sigma) @ np.kron(Lact, np.eye(r + n)) @ root(sigma)
    YT = root(sigmaT) @ np.kron(Lact, np.eye(r + 1)) @ root(sigmaT)
    assert abs(tr(Y) - 1) < 2e-14 and abs(tr(YT) - 1) < 2e-14
    H = U - G @ np.kron(L, np.eye(n)) @ G
    Z = G[:n, n:]
    y2 = hs2(Z)
    signed_trace = tr(H[:n, :n]) - tr(H[n:, n:])
    signed_formula = n * g - 2 * g * y2
    assert abs(signed_trace - signed_formula) < 3e-12
    K = 2 + 2 * max(alpha, beta)
    g0 = g - 2 * K * eps
    b0 = abs(alpha - beta) + g * eps
    Cstar = g0 - b0**2 / g
    assert alpha > K * eps and beta > K * eps and Cstar > 0
    x = eps * np.sqrt(hs2(D[:n, n:]))
    off = np.sqrt(hs2(H[:n, n:]))
    assert off <= x + b0 * np.sqrt(y2) + 2e-12
    assert np.linalg.eigvalsh(H[:n, :n]).min() >= alpha - K * eps - 1e-12
    assert np.linalg.eigvalsh(-H[n:, n:]).min() >= beta - K * eps - 1e-12
    norm_excess = tn(H) - signed_trace
    assert norm_excess >= -2e-12
    assert norm_excess <= 2 * hs2(H[:n, n:]) / g0 + 2e-12
    vloss = tn(H) / (2 * n) - g / 2
    before_max = ((x + b0 * np.sqrt(y2))**2 / g0 - g * y2) / n
    assert vloss <= before_max + 1e-12
    assert before_max <= x*x / (n * Cstar) + 1e-12
    e, eT = tn(rho - Y), tn(rhoT - YT)
    ell = e - eT
    assert abs(ell - theta * vloss) < 3e-12
    delta = theta * rel(U / (2 * n), S / (2 * n))
    lower = theta * eps**2 * hs2(D) / (4 * n * (1 + eps))
    assert delta >= lower - 2e-13
    assert max(ell, 0) <= 2 * (1 + eps) * max(delta, 0) / Cstar + 2e-12
    Delta = rel(rho, sigma) - rel(P, Q)
    DeltaT = rel(rhoT, sigmaT) - rel(P, Q)
    assert DeltaT > 0 and abs((Delta - DeltaT) - delta) < 1e-12
    assert eT >= theta * g / 2 - 1e-12
    gain = eT**2 - e**2 + 6 * (Delta - DeltaT)
    lower_gain = (6 - 8 * (1 + eps) / Cstar) * delta
    assert gain >= lower_gain - 5e-12
    if n > 1 and kind != 'singular':
        # No unproved transport equality is used, even at A=B.
        assert tn(erase(Y, r, n) - YT) > 1e-10
    return dict(n=n, epsilon=eps, alpha=alpha, beta=beta, head=kind, mode=mode,
                signed_trace_error=abs(signed_trace - signed_formula),
                loss=ell, debit=delta, debit_lower_bound=lower,
                C_star=Cstar, output_gap=DeltaT, surplus_gain=gain,
                gain_lower_bound=lower_gain, benchmark_drift=tn(erase(Y, r, n) - YT))


def exact_fixture():
    mp.mp.dps = 100
    a, b, theta = mp.mpf(3)/4, mp.mpf(3)/2, mp.mpf(1)/10
    g, j, m = a+b, (a-b)/2, 1+(b-a)/2
    P = [mp.mpf(1)/6, mp.mpf(5)/6]
    Q = [mp.mpf(2)/3, mp.mpf(1)/3]
    Ah = [p-theta/2 for p in P]
    Bh = [q-theta/2 for q in Q]
    gapT = sum(x*mp.log(x/y) for x,y in zip(Ah,Bh)) - sum(p*mp.log(p/q) for p,q in zip(P,Q))
    eT = theta*g
    rows = []
    for ee in [mp.mpf(1)/100, mp.mpf(1)/32]:
        r = mp.sqrt(1-ee**2)
        v = (mp.sqrt((g*r/2+ee)**2+(m*ee)**2)+mp.sqrt((g*r/2-ee)**2+(m*ee)**2))/2
        ell = theta*(v-g/2)
        delta = theta*ee*mp.atanh(ee)
        Cstar = 2-mp.mpf(23)*ee/2-mp.mpf(9)*ee**2/4
        e = eT+ell
        Delta = gapT+delta
        gain = 6*delta-(e+eT)*ell
        assert 0 < ell < 2*(1+ee)*delta/Cstar
        assert Cstar > 4*(1+ee)/3
        assert e**2 < 6*Delta and eT**2 < 2*gapT
        rows.append({k:mp.nstr(vv,65) for k,vv in dict(epsilon=ee,v=v,ell=ell,delta=delta,
                    output_gap=gapT,e=e,eT=eT,input_score=e**2/Delta,output_score=eT**2/gapT,
                    C_star=Cstar,surplus_gain=gain,lower_gain=(6-8*(1+ee)/Cstar)*delta,
                    tail_benchmark_drift=theta*g*(1-r)/2).items()})
    coalescence=[]
    ee=mp.mpf(1)/100
    for family in ['fixed_coherent_reference', 'both_perturbations_vanish']:
        for ss in ['1','0.01','0.0001','1e-8','1e-16','0']:
            t=mp.mpf(ss)
            if family == 'fixed_coherent_reference':
                # B=X tensor Z, A_t=(1-t)B+t Z tensor Z.
                rr=mp.sqrt((1-t)**2+t**2)
                d=lambda z: ((1+z)*mp.log(1+z)+(1-z)*mp.log(1-z))/2
                delta=theta*(d(ee*rr)-mp.log(1-ee**2)/2-ee*(1-t)*mp.atanh(ee))
                if t == 0:
                    assert abs(delta) < mp.mpf('1e-95')
                    delta=mp.mpf(0)  # U=S exactly; discard roundoff in the identity.
                q=g*mp.sqrt(1-ee**2)/2
                v=(mp.sqrt((q+ee*t)**2+(ee*(j-t))**2)+mp.sqrt((q-ee*t)**2+(ee*(j-t))**2))/2
            else:
                # A_t=t Z tensor Z, B_t=t X tensor Z.
                z=ee*t
                delta=theta*z*mp.atanh(z)
                q=g*mp.sqrt(1-z**2)/2
                v=(mp.sqrt((q+z)**2+(m*z)**2)+mp.sqrt((q-z)**2+(m*z)**2))/2
            ell=theta*(v-g/2)
            lower=theta*ee**2*t**2/(1+ee)
            Cstar=2-mp.mpf(23)*ee/2-mp.mpf(9)*ee**2/4
            assert delta >= lower-mp.mpf('1e-95')
            assert max(ell,0) <= 2*(1+ee)*max(delta,0)/Cstar+mp.mpf('1e-95')
            coalescence.append(dict(family=family,t=ss,ell=mp.nstr(ell,65),debit=mp.nstr(delta,65),
                                    debit_lower=mp.nstr(lower,65)))
    C32 = F(2) - F(23,2)*F(1,32) - F(9,4)*F(1,32)**2
    assert C32 == F(6711,4096) and C32 > F(11,8)
    return dict(exact_C_star_at_1_over_32=str(C32), example=rows,
                high_precision_coalescence=coalescence)


def generic_signed_block_checks():
    count = 0
    for n in [1,2,3,5,8]:
        for _ in range(5):
            u,v = herm(n),herm(n)
            aa,bb = 0.3,0.7
            A = u@u + aa*np.eye(n)
            D = v@v + bb*np.eye(n)
            B = RNG.normal(size=(n,n))+1j*RNG.normal(size=(n,n))
            H = np.block([[A,B],[B.conj().T,-D]])
            excess = tn(H)-tr(A)-tr(D)
            assert excess >= -1e-11 and excess <= 2*hs2(B)/(aa+bb)+1e-11
            assert (np.linalg.eigvalsh(H)>0).sum() == n
            count += 1
    return count


def author_matrix_cases(exact_rows):
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    A,B=np.kron(Z,Z),np.kron(X,Z)
    theta=0.1
    P,Q=np.diag([1/6,5/6]),np.diag([2/3,1/3])
    L=np.diag([.25,2.5])
    Ah,Bh=P-theta*np.eye(2)/2,Q-theta*np.eye(2)/2
    assert op(A@B-B@A) > 1.99
    assert op(ptr(A,2))+op(ptr(B,2)) == 0
    rows=[]
    for target in exact_rows:
        eps=float(target['epsilon'])
        U,S=np.eye(4)+eps*A,np.eye(4)+eps*B
        rho,sigma=join(Ah,theta*U/4,1,2),join(Bh,theta*S/4,1,2)
        rhoT,sigmaT=erase(rho,1,2),erase(sigma,1,2)
        Y=root(sigma)@np.kron(L,np.eye(3))@root(sigma)
        YT=root(sigmaT)@np.kron(L,np.eye(2))@root(sigmaT)
        e,eT=tn(rho-Y),tn(rhoT-YT)
        gap=rel(rho,sigma)-rel(P,Q)
        gapT=rel(rhoT,sigmaT)-rel(P,Q)
        drift=tn(erase(Y,1,2)-YT)
        gain=eT**2-e**2+6*(gap-gapT)
        measured=dict(e=e,eT=eT,ell=e-eT,delta=gap-gapT,output_gap=gapT,
                      input_score=e**2/gap,output_score=eT**2/gapT,
                      surplus_gain=gain,tail_benchmark_drift=drift)
        for k,v in measured.items():
            assert abs(v-float(target[k])) < 2e-12
        assert op(ptr(rho,3)-P)+op(ptr(rhoT,2)-P) < 1e-14
        assert op(ptr(sigma,3)-Q)+op(ptr(sigmaT,2)-Q) < 1e-14
        # Full source and return are normalized; hence e/2 is the
        # largest binary-effect probability difference, not e itself.
        w,v=np.linalg.eigh(rhoT-YT)
        effect=v[:,w>0]@v[:,w>0].conj().T
        probability_gap=tr(effect@(rhoT-YT))
        assert abs(probability_gap-eT/2) < 1e-14
        measured.update(epsilon=eps, output_max_effect_probability_gap=probability_gap,
                        source_tail_mass=theta,return_tail_mass=theta*tr(L)/2)
        rows.append(measured)
    return rows


def main():
    receipts = source_receipts()
    rows = []
    for n in [1,2,3,5,8]:
        for eps in [0.001,0.01,1/32]:
            for kind in ['diagonal','correlated','singular']:
                for mode in ['unequal','equal','near_equal']:
                    rows.append(physical_case(n,eps,0.75,1.5,kind,mode))
    for alpha,beta,eps in [(0.2,0.3,0.001),(0.5,0.5,0.01),(0.8,2.,0.01),(.75,1.5,.1)]:
        rows.append(physical_case(3,eps,alpha,beta,'correlated','unequal'))
    exact=exact_fixture()
    result = dict(status='passed', qualification='Finite floating-point corroboration, not the all-size proof or a strict seed.',
                  sources=receipts, exact_and_high_precision=exact,
                  author_full_matrix_cases=author_matrix_cases(exact['example']),
                  generic_signed_block_checks=generic_signed_block_checks(), physical_case_count=len(rows),
                  physical_cases=rows)
    (OUT/'checks-output.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status=result['status'],physical_case_count=len(rows),
                         generic_signed_block_checks=result['generic_signed_block_checks'],
                         output=str(OUT/'checks-output.json'))))


if __name__ == '__main__':
    main()
