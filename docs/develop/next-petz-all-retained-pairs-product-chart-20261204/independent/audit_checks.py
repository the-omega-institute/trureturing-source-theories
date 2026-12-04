"""Independent exact identities and finite physical diagnostics; no formal proof claim."""
import json
from pathlib import Path

import numpy as np
import sympy as S
from numpy.polynomial.legendre import leggauss
from scipy.linalg import solve_sylvester


def symbolic_checks():
    b, p, u, cs = S.symbols("b p u cs", real=True)
    a, q = 1-b, 1-p
    detp = p*q-cs**2
    Q = S.diag(a, b)
    P = S.Matrix([[p, cs], [cs, q]])
    d0, d1 = a+u+detp*u*u/a, b+u+detp*u*u/b
    K = S.Matrix([[(p+detp*u/a)/d0, cs/d0],
                  [cs/d1, (q+detp*u/b)/d1]])
    h0, h1, hr, hi, t0, t1, tr, ti = S.symbols(
        "h0 h1 hr hi t0 t1 tr ti", real=True)
    H = S.Matrix([[h0, hr+S.I*hi], [hr-S.I*hi, h1]])
    T = S.Matrix([[t0, tr+S.I*ti], [tr-S.I*ti, t1]])
    I = S.eye(2)
    A = Q.inv()*T
    R = (I-u*K)*H-T*K
    # Clear repeated rational denominators before polynomial cancellation.
    zero = lambda e: S.cancel(S.together(e)) == 0
    assert all(zero(e) for e in Q*K+u*K*P-P)
    assert all(zero(e) for e in R-((I-u*K)*(H-P*A)+Q*(K*A-A*K)))
    R0 = R.subs(u, 0)
    K0 = Q.inv()*P
    K1 = -Q.inv()**2*P**2
    assert all(zero(e) for e in K.diff(u).subs(u, 0)-K1)
    assert all(zero(e) for e in H-P*A-R0.conjugate().T)
    assert all(zero(e) for e in R0-R0.conjugate().T-(P*A-T*Q.inv()*P))
    assert all(zero(e) for e in R.diff(u).subs(u, 0)
               -(-K0*(H-P*A)+Q*(K1*A-A*K1)))
    degrees = [S.Poly(S.cancel(S.together(d0*d1*e)), u).degree() for e in R]
    assert max(degrees) <= 4
    hilbert = S.Matrix(5, 5, lambda i, j: S.Rational(1, i+j+1))
    inv_hilbert = hilbert.inv()
    assert inv_hilbert[0, 0] == 25 and inv_hilbert[1, 1] == 4800

    qa, qd, qr, qi, l0, l1 = S.symbols("qa qd qr qi l0 l1", real=True)
    QQ = S.Matrix([[qa, qr+S.I*qi], [qr-S.I*qi, qd]])
    LL = S.diag(l0, l1)
    BB = QQ.inv()*LL*QQ*LL
    DD = QQ.inv()*(LL*QQ-QQ*LL)*LL
    assert all(zero(e) for e in BB-LL**2-DD)
    assert zero(BB[0, 1]-(l0-l1)*QQ.inv()[0, 0]*QQ[0, 1]*l1)
    assert zero(BB[1, 0]-(l1-l0)*QQ.inv()[1, 1]*QQ[1, 0]*l0)
    # Exact rational square root in a genuinely noncommuting example.
    rootQ = S.Matrix([[S.Rational(3, 5), S.I/10], [-S.I/10, S.Rational(7, 10)]])
    Qe = rootQ**2
    Le = S.diag(S.Rational(2, 7), S.Rational(9, 5))
    Pe = rootQ*Le*rootQ
    K1e = -Qe.inv()**2*Pe**2
    assert rootQ*K1e*rootQ.inv() == -Qe.inv()*Le*Qe*Le
    return {"status": "PASS", "numerator_degrees": degrees,
            "degree_four_endpoint_evaluation_norm_squared": 25,
            "degree_four_endpoint_derivative_norm_squared": 4800,
            "R0_minus_adjoint_factor": 1,
            "identities": ["Sylvester", "full residual commutator identity",
                           "K derivative at zero", "Hermitian-fit adjoint identity",
                           "residual derivative identity", "both B-prime entries",
                           "normalized derivative conjugation"]}


def root(A):
    e, v = np.linalg.eigh(A)
    return (v*np.sqrt(np.maximum(e, 0)))@v.conj().T


def tn(A):
    return float(np.linalg.svd(A, compute_uv=False).sum())


I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.]).astype(complex)
pauli = [Z, X, Y]
fit_basis = [I2, Z, X, Y]


def raw_vec(v):
    return sum((v[k]*pauli[k] for k in range(3)), np.zeros((2, 2), complex))


def phi(T, L):
    rt = root(T)
    return rt@L@rt


def psi(Q, v):
    rq = root(Q)
    M = rq@(I2+raw_vec(v))@rq
    rM = root(M)
    pi = np.diag([0., 1.])
    return rM@pi@rM-M[1, 1]*pi


def compact_fit(Q, P, T, nodes=100):
    x, w = leggauss(nodes)
    us, ws = (x+1)/2, w/2
    design, target = [], []
    for u, w in zip(us, ws):
        K = solve_sylvester(Q, u*P, P)
        wt = root(np.linalg.inv(Q+u*I2))*np.sqrt(w)
        A = np.stack([(wt@(I2-u*K)@h).reshape(-1) for h in fit_basis], axis=1)
        y = (wt@T@K).reshape(-1)
        design.extend([A.real, A.imag])
        target.extend([y.real, y.imag])
    design, target = np.concatenate(design), np.concatenate(target)
    fitted = np.linalg.lstsq(design, target, rcond=None)[0]
    return float(np.linalg.norm(design@fitted-target))


def near_scalar_checks():
    records = []
    worst = 0.
    max_identity = 0.
    for angle in [0., .7]:
      for q00 in [.45, .5-1e-7, .5]:
        for off in [0., 1e-7, .05, .19]:
            Q = np.array([[q00, off*np.exp(1j*angle)],
                          [off*np.exp(-1j*angle), 1-q00]], complex)
            assert np.linalg.eigvalsh(Q).min() >= .25
            for small in [0., 1e-8, .4, 1.]:
                L = np.diag([small, (1-q00*small)/(1-q00)])
                P = root(Q)@L@root(Q)
                delta = abs(L[1, 1]-L[0, 0])
                for v in [np.array([.2, 0., 0.]), np.array([0., .2, -.1]),
                          np.array([.12, -.15, .09])]:
                    T = root(Q)@(I2+raw_vec(v))@root(Q)
                    e = compact_fit(Q, P, T)
                    scale = delta*(np.linalg.norm(v[1:])+off*abs(v[0]))
                    if scale > 1e-12:
                        worst = max(worst, scale/e)
                    exact = phi(T, L)-(L[0, 0]*T+(L[1, 1]-L[0, 0])*
                                                  (T[1, 1]*np.diag([0., 1.])+psi(Q, v)))
                    max_identity = max(max_identity, tn(exact))
                # A centered second difference in the axis direction.
                step = .001
                f0 = psi(Q, np.array([.13, 0., 0.]))
                fp = psi(Q, np.array([.13+step, 0., 0.]))
                fm = psi(Q, np.array([.13-step, 0., 0.]))
                deriv = tn((fp-fm)/(2*step))
                second = tn((fp-2*f0+fm)/step**2)
                if small == .4:
                    records.append({"Q00": q00, "off_diagonal_Q": off, "phase": angle,
                                    "axis_derivative": deriv, "axis_second_derivative": second})
    assert max_identity < 2e-13
    return {"status": "PASS", "max_factorization_error": max_identity,
            "max_scale_over_compact_fit_in_diagnostics": worst,
            "axis_vanishing_coefficient_diagnostics": records}


def blockdiag(blocks):
    out = np.zeros((2*len(blocks), 2*len(blocks)), complex)
    for i, B in enumerate(blocks):
        out[2*i:2*i+2, 2*i:2*i+2] = B
    return out


def marginal(A):
    return sum((A[i:i+2, i:i+2] for i in range(0, len(A), 2)), np.zeros((2, 2), complex))


def entpart(A):
    e = np.linalg.eigvalsh(A)
    return float(sum(t*np.log(t) for t in e if t > 1e-15))


def logpos(A):
    e, v = np.linalg.eigh(A)
    assert e.min() > 0
    return (v*np.log(e))@v.conj().T


def rel(A, B):
    return entpart(A)-float(np.trace(A@logpos(B)).real)


def labelled_loss(sources, refs, Q):
    P = sum((marginal(A) for A in sources), np.zeros((2, 2), complex))
    return sum(rel(A, B) for A, B in zip(sources, refs))-rel(P, Q)


def physical_checks():
    rng = np.random.default_rng(681204)
    Q = np.array([[.41, .07+.035j], [.07-.035j, .59]])
    rq = root(Q)
    w = np.array([.001, .29, .709])
    beta = np.array([.2, .35, .45])
    alpha = np.array([.7, 0., .3])
    refs, rawGs = [], []
    for _ in beta:
        coords = rng.uniform(-.08, .08, (2, 4))
        coords = np.vstack([coords, -(w[:2, None]*coords).sum(axis=0)/w[2]])
        Gs = [I2+c[0]*I2+raw_vec(c[1:]) for c in coords]
        T = blockdiag([w[i]*rq@Gs[i]@rq for i in range(3)])
        assert tn(marginal(T)-Q) < 2e-14
        assert all(np.linalg.eigvalsh(G).min() > .5 and np.linalg.eigvalsh(G).max() < 1.5 for G in Gs)
        refs.append(T)
        rawGs.append(Gs)
    sources = []
    for aj in alpha:
        A = rng.normal(size=(6, 5))+1j*rng.normal(size=(6, 5))
        A = A@A.conj().T
        sources.append(aj*A/np.trace(A))
    P = sum((marginal(A) for A in sources), np.zeros((2, 2), complex))
    qinvroot = np.linalg.inv(rq)
    L = qinvroot@P@qinvroot
    Lfull = np.kron(np.eye(3), L)
    Sig = [bj*T for bj, T in zip(beta, refs)]
    loss = labelled_loss(sources, Sig, Q)

    # Full true residual identity, including unequal weights, zero-source label,
    # singular conditionals and nonzero coherence between physical K blocks.
    xx, ww = leggauss(480)
    tt, tw = (xx+1)/2, ww/2
    energy = 0.
    eig_refs = [np.linalg.eigh(T) for T in refs]
    Sj = [A/bj for A, bj in zip(sources, beta)]
    eig_S = [np.linalg.eigh(A) for A in Sj]
    physical_fit_design = [[] for _ in w]
    physical_fit_targets = [[[] for _ in w] for _ in refs]
    for t, wt in zip(tt, tw):
        u = t/(1-t)
        K2 = solve_sylvester(Q, u*P, P)
        K = np.kron(np.eye(3), K2)
        for j, (T, SS) in enumerate(zip(refs, Sj)):
            E = SS-T@K-u*K@SS
            te, tv = eig_refs[j]
            se, sv = eig_S[j]
            se = np.maximum(se, 0)
            mixed = tv.conj().T@E@sv
            energy += beta[j]*wt/(1-t)**2*float(np.sum(abs(mixed)**2/(te[:, None]+u*se[None, :])))
        for i, wi in enumerate(w):
            row = root(np.linalg.inv(1.5*wi*Q+u*I2))*np.sqrt(wt)/(1-t)
            Afit = np.stack([(row@(I2-u*K2)@h).reshape(-1) for h in fit_basis], axis=1)
            physical_fit_design[i].extend([Afit.real, Afit.imag])
            for j, T in enumerate(refs):
                yfit = (row@T[2*i:2*i+2, 2*i:2*i+2]@K2).reshape(-1)
                physical_fit_targets[j][i].extend([yfit.real, yfit.imag])
    assert abs(loss-energy) < 3e-9, (loss, energy, loss-energy)
    physical_e_squared = np.zeros((len(refs), len(w)))
    for i in range(len(w)):
        Afit = np.concatenate(physical_fit_design[i])
        for j in range(len(refs)):
            yfit = np.concatenate(physical_fit_targets[j][i])
            fitted = np.linalg.lstsq(Afit, yfit, rcond=None)[0]
            physical_e_squared[j, i] = np.linalg.norm(Afit@fitted-yfit)**2
    m_label = np.maximum(1, alpha/beta)
    squared_budget = float(np.sum(beta/m_label*physical_e_squared.sum(axis=1)))
    linear_budget = float(beta@np.sqrt(physical_e_squared.sum(axis=1)))
    total_variation = float(abs(alpha-beta).sum()/2)
    assert squared_budget <= loss+1e-10
    assert linear_budget <= np.sqrt((1+total_variation)*loss)+1e-10

    # One actual cell suffices to check all decoder and error-certificate identities.
    Sbar = sum((bj*T for bj, T in zip(beta, refs)), np.zeros((6, 6), complex))
    invrootS = np.linalg.inv(root(Sbar))
    Vs = [root(T)@invrootS for T in refs]
    Ys = [phi(T, Lfull) for T in refs]
    Ybar = phi(Sbar, Lfull)
    complete = sum((bj*V.conj().T@V for bj, V in zip(beta, Vs)), np.zeros((6, 6), complex))
    reverse = max(tn(V@Ybar@V.conj().T-Yj) for V, Yj in zip(Vs, Ys))
    F = [A/bj-Yj for A, bj, Yj in zip(sources, beta, Ys)]
    Fbar = sum((bj*Fj for bj, Fj in zip(beta, F)), np.zeros((6, 6), complex))
    W = sum((bj*Yj for bj, Yj in zip(beta, Ys)), np.zeros((6, 6), complex))-Ybar
    Xbar = sum(sources)
    error = sum(tn(A-bj*V@Xbar@V.conj().T) for A, bj, V in zip(sources, beta, Vs))
    certificate = sum(bj*tn(Fj-Fbar) for bj, Fj in zip(beta, F))
    certificate += sum(bj*tn(Fbar-V@Fbar@V.conj().T) for bj, V in zip(beta, Vs))+tn(W)
    assert tn(complete-np.eye(6)) < 2e-12 and reverse < 2e-12
    assert tn(Xbar-Ybar-Fbar-W) < 2e-12 and error <= certificate+2e-12
    compressed_loss = rel(Xbar, Sbar)-rel(P, Q)
    assert -.00000000001 <= compressed_loss <= loss+1e-11

    # Perspective normalization for this actual relative chart, in L's eigenbasis.
    le, lv = np.linalg.eigh(L)
    Ql = lv.conj().T@Q@lv
    radius = max(np.linalg.norm(G-GB, 2) for Gs in rawGs for G, GB in
                 zip(Gs, [sum(beta[j]*rawGs[j][i] for j in range(3)) for i in range(3)]))
    perspective_drift = 0.
    drift_denominator = 0.
    mean_error = 0.
    for i in range(3):
        aa, vv = [], []
        for j in range(3):
            G = lv.conj().T@rawGs[j][i]@lv
            aa.append(float(np.trace(G).real/2))
            vv.append(np.array([np.trace(G@h).real/2 for h in pauli]))
        aa, vv = np.array(aa), np.array(vv)
        abar = beta@aa
        mu = beta*aa/abar
        xi = vv/aa[:, None]
        xbar = mu@xi
        mean_error = max(mean_error, np.linalg.norm(xbar-(beta@vv)/abar))
        if radius:
            assert max(np.linalg.norm(x-xbar) for x in xi) <= radius/.5+1e-12
        delta = le[1]-le[0]
        physical = sum(beta[j]*aa[j]*psi(Ql, xi[j]) for j in range(3))-abar*psi(Ql, xbar)
        perspective_drift += w[i]*delta*tn(physical)
        drift_denominator += w[i]*sum(beta[j]*delta*(np.linalg.norm(vv[j, 1:])+abs(Ql[0, 1])*abs(vv[j, 0])) for j in range(3))
    assert abs(perspective_drift-tn(W)) < 2e-12

    # Supported singular-P perturbation, with fixed reference and fixed decoder.
    retained = np.array([1., 2j])/np.sqrt(5)
    pureP = np.outer(retained, retained.conj())
    Kstates = []
    for _ in beta:
        kk = rng.normal(size=3)+1j*rng.normal(size=3)
        kk /= np.linalg.norm(kk)
        Kstates.append(np.outer(kk, kk.conj()))
    singular_sources = [aj*np.kron(kk, pureP) for aj, kk in zip(alpha, Kstates)]
    singular_loss = labelled_loss(singular_sources, Sig, Q)
    singular_decoded_error = sum(tn(A-bj*V@sum(singular_sources)@V.conj().T)
                               for A, bj, V in zip(singular_sources, beta, Vs))
    convergence = []
    for eps in [1e-2, 1e-4, 1e-6, 1e-8]:
        perturbed = [(1-eps)*A+eps*B for A, B in zip(singular_sources, Sig)]
        P_eps = (1-eps)*pureP+eps*Q
        assert np.linalg.eigvalsh(P_eps).min() > 0
        err_eps = sum(tn(A-bj*V@sum(perturbed)@V.conj().T)
                      for A, bj, V in zip(perturbed, beta, Vs))
        convergence.append({"epsilon": eps,
                            "loss_difference": abs(labelled_loss(perturbed, Sig, Q)-singular_loss),
                            "decoder_error_difference": abs(err_eps-singular_decoded_error)})
    return {"status": "PASS", "physical_dimension": 6, "labels": 3,
            "weights": w.tolist(), "source_weights": alpha.tolist(), "reference_weights": beta.tolist(),
            "true_entropy_loss": loss, "full_residual_integral": energy,
            "entropy_identity_error": abs(loss-energy),
            "physical_e_squared_by_label_and_block": physical_e_squared.tolist(),
            "physical_squared_budget": squared_budget,
            "physical_linear_budget": linear_budget,
            "physical_linear_budget_upper_bound": np.sqrt((1+total_variation)*loss),
            "decoder_completeness_error": tn(complete-np.eye(6)),
            "reverse_benchmark_error": reverse, "decoder_error": error,
            "three_term_certificate": certificate, "compressed_loss": compressed_loss,
            "actual_Jensen_drift": tn(W), "perspective_drift": perspective_drift,
            "perspective_mean_error": mean_error,
            "relative_radius": radius, "physical_coercivity_scale_sum": drift_denominator,
            "singular_source_limit": convergence}


if __name__ == "__main__":
    print("Starting exact symbolic identities", flush=True)
    exact = symbolic_checks()
    print("PASS: exact symbolic identities; starting near-scalar diagnostics", flush=True)
    near = near_scalar_checks()
    print("PASS: near-scalar diagnostics; starting actual physical diagnostics", flush=True)
    physical = physical_checks()
    result = {"exact_symbolic": exact,
              "near_scalar_diagnostics": near,
              "actual_physical_diagnostics": physical,
              "qualification": "Exact identities and finite diagnostics supplement the analytic audit; numerical sampling does not establish uniform estimates."}
    Path("checks.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))
