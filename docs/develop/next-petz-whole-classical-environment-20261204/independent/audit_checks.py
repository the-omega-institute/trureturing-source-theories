"""Independent exact identities and finite diagnostics for the classical theorem."""
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as s
from numpy.polynomial.legendre import leggauss

OUT = Path(__file__).resolve().parent
BASE = OUT.parents[3]


def exact_checks():
    b, p, cs, u, aa, dd, jr, ji = s.symbols('b p cs u aa dd jr ji', real=True)
    h0, h1, hr, hi = s.symbols('h0 h1 hr hi', real=True)
    a, q = 1-b, 1-p
    detp = p*q-cs**2
    d0, d1 = a+u+detp*u**2/a, b+u+detp*u**2/b
    P = s.Matrix([[p, cs], [cs, q]])
    Q = s.diag(a, b)
    K = s.Matrix([[(p+detp*u/a)/d0, cs/d0],
                  [cs/d1, (q+detp*u/b)/d1]])
    j = jr+s.I*ji
    T = s.Matrix([[a*aa, j], [s.conjugate(j), b*(aa+dd)]])
    Hp = s.Matrix([[h0, hr+s.I*hi], [hr-s.I*hi, h1]])
    H = Hp+aa*P+s.Matrix([[0, j], [s.conjugate(j), q*dd]])
    R = (s.eye(2)-u*K)*H-T*K
    bt = a+u*q-(q+detp*u/b)*d0/d1
    zero = lambda e: s.cancel(s.together(e)) == 0
    expected = [
        (a+u*q)*Hp[0, 0]-cs*u*Hp[1, 0]-cs*u*s.conjugate(j)-j*cs*d0/d1,
        (a+u*q)*Hp[0, 1]-cs*u*Hp[1, 1]+j*bt-cs*u*q*dd,
        (b+u*p)*Hp[1, 1]-cs*u*Hp[0, 1]+cs**2*u*dd-cs*u*j-s.conjugate(j)*cs*d1/d0,
    ]
    for got, want in zip([d0*R[0, 0], d0*R[0, 1], d1*R[1, 1]], expected):
        assert zero(got-want)
    v = s.symbols('v', real=True)
    f = 28-18*v
    moments = [s.integrate(f*v**k, (v, 1, 2)) for k in range(2)]
    assert moments == [1, 0]
    assert s.integrate(f**2, (v, 1, 2)) == 28

    # An exact, physical, noncommuting, unnormalized two-label example.
    phase = (3+4*s.I)/5
    roots = [s.Matrix([[s.Rational(63, 4), sign*4*phase],
                       [sign*4*s.conjugate(phase), 3]]) for sign in [1, -1]]
    b0 = s.diag(s.Rational(65, 4), 5)
    normalizer = s.trace(b0**2)
    weights = [s.Rational(1, 4), s.Rational(3, 4)]
    alphas = [s.Integer(2), s.Rational(2, 3)]
    refs = [alpha*A**2/normalizer for alpha, A in zip(alphas, roots)]
    Qe = b0**2/normalizer
    sources = [s.Rational(3, 2)*s.Matrix([[1, -s.I], [s.I, 1]]),
               s.diag(s.Rational(1, 3), 0)]
    Pe = sum((w*S for w, S in zip(weights, sources)), s.zeros(2))
    assert sum((w*T for w, T in zip(weights, refs)), s.zeros(2)) == Qe
    assert s.trace(Qe) == s.trace(Pe) == 1 and Pe.det() > 0
    assert refs[0]*refs[1] != refs[1]*refs[0]
    # V_j=sqrt(T_j)sqrt(Q)^(-1); products cancel the scalar roots.
    V = [s.sqrt(alpha)*A*b0.inv() for alpha, A in zip(alphas, roots)]
    Ys = [alpha*A*b0.inv()*Pe*b0.inv()*A for alpha, A in zip(alphas, roots)]
    assert s.simplify(sum((w*vv.conjugate().T*vv for w, vv in zip(weights, V)), s.zeros(2))-s.eye(2)) == s.zeros(2)
    for vv, Yj in zip(V, Ys):
        assert s.simplify(vv*Pe*vv.conjugate().T-Yj) == s.zeros(2)
    Fs = [S-Yj for S, Yj in zip(sources, Ys)]
    Fbar = sum((w*F for w, F in zip(weights, Fs)), s.zeros(2))
    W = sum((w*Yj for w, Yj in zip(weights, Ys)), s.zeros(2))-Pe
    for S, vv, F in zip(sources, V, Fs):
        lhs = S-vv*Pe*vv.conjugate().T
        rhs = F-Fbar+Fbar-vv*Fbar*vv.conjugate().T-vv*W*vv.conjugate().T
        assert s.simplify(lhs-rhs) == s.zeros(2)
    assert any(vv != vv.conjugate().T for vv in V)

    def vec(A):
        return s.Matrix([A[i, j] for j in range(2) for i in range(2)])

    def unvec(x):
        return s.Matrix(2, 2, lambda i, j: x[i+2*j])

    ue = s.Rational(3, 7)
    op = lambda T, S: s.kronecker_product(s.eye(2), T)+ue*s.kronecker_product(S.T, s.eye(2))
    aggregate = op(Qe, Pe)
    kk = aggregate.inv()*vec(Pe)
    Ke = unvec(kk)
    Aj = [op(T, S) for T, S in zip(refs, sources)]
    assert sum((w*A for w, A in zip(weights, Aj)), s.zeros(4)) == aggregate
    U = [vec(S)-A*kk for S, A in zip(sources, Aj)]
    energy = sum(w*(r.conjugate().T*A.inv()*r)[0] for w, r, A in zip(weights, U, Aj))
    gap = sum(w*(vec(S).conjugate().T*A.inv()*vec(S))[0] for w, S, A in zip(weights, sources, Aj))
    gap -= (vec(Pe).conjugate().T*aggregate.inv()*vec(Pe))[0]
    assert s.simplify(energy-gap) == 0
    C = s.Rational(50, 13)
    Ms = [3, 1]
    lower = 0
    for w, rr, M in zip(weights, U, Ms):
        RU = unvec(rr)
        lower += w*s.trace(RU.conjugate().T*(Qe+ue*s.eye(2)).inv()*RU)/(C*M)
    assert s.simplify(energy-lower) > 0
    # Exact reference chart: relative eigenvalues are alpha*(1+-12/13).
    assert min(alpha*s.Rational(1, 13) for alpha in alphas) == s.Rational(2, 39)
    assert max(alpha*s.Rational(25, 13) for alpha in alphas) == C
    return {
        'status': 'PASS',
        'symbolic_Hprime_rows': 3,
        'intercept_moments': [str(k) for k in moments],
        'intercept_moment_squared_norm': 28,
        'exact_physical_Q': str(Qe), 'exact_physical_P': str(Pe),
        'reference_block_traces': [str(s.trace(T)) for T in refs],
        'source_block_traces': [str(s.trace(S)) for S in sources],
        'noncommuting_reference_blocks': True,
        'nonHermitian_actual_decoder_factors': True,
        'reference_chart_c': '2/39', 'reference_chart_C': str(C),
        'exact_integrand_at_3_over_7': str(s.factor(energy)),
        'exact_row_lower_bound_at_3_over_7': str(s.factor(lower)),
        'identities': ['actual weighted residual square identity',
                       'actual Petz completeness', 'reverse benchmark transport',
                       'actual source decoded-state three-term identity'],
    }


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1., -1.]).astype(complex)


def root(A):
    ev, vv = np.linalg.eigh(A)
    return (vv*np.sqrt(np.maximum(ev, 0)))@vv.conj().T


def trnorm(A):
    return float(np.linalg.svd(A, compute_uv=False).sum())


def logpos(A):
    ev, vv = np.linalg.eigh(A)
    assert ev.min() > 0
    return (vv*np.log(ev))@vv.conj().T


def rel(A, B):
    ev = np.maximum(np.linalg.eigvalsh(A), 0)
    ent = sum(x*np.log(x) for x in ev if x > 1e-15)
    return float(ent-np.trace(A@logpos(B)).real)


def numerical_checks():
    rng = np.random.default_rng(91204)
    weights = np.array([.08, .17, .25, .5])
    coords = rng.normal(size=(4, 4))*.025
    coords -= weights@coords
    Gs = [I+v[0]*I+v[1]*Z+v[2]*X+v[3]*Y for v in coords]
    C = max(np.linalg.eigvalsh(G).max() for G in Gs)
    c = min(np.linalg.eigvalsh(G).min() for G in Gs)
    source_masses = np.array([.62, 0., .13, .25])
    blocks = []
    for mass, w in zip(source_masses, weights):
        vv = rng.normal(size=2)+1j*rng.normal(size=2)
        vv /= np.linalg.norm(vv)
        blocks.append(mass/w*np.outer(vv, vv.conj()))
    P = sum(w*S for w, S in zip(weights, blocks))
    records = []
    for b in [.43, .003]:
        Q = np.diag([1-b, b]).astype(complex)
        rq = root(Q)
        refs = [rq@G@rq for G in Gs]
        assert trnorm(sum(w*T for w, T in zip(weights, refs))-Q) < 1e-14
        L = np.linalg.inv(rq)@P@np.linalg.inv(rq)
        Ys = [root(T)@L@root(T) for T in refs]
        F = [S-YY for S, YY in zip(blocks, Ys)]
        Ms = np.maximum(1, [np.trace(S).real for S in blocks])
        Delta = sum(w*rel(S, T) for w, S, T in zip(weights, blocks, refs))-rel(P, Q)
        pe, pv = np.linalg.eigh(P)
        qe, qv = np.linalg.eigh(Q)
        mixed_P = qv.conj().T@P@pv
        tevs = [np.linalg.eigh(T) for T in refs]
        sevs = [np.linalg.eigh(S) for S in blocks]
        integrals = []
        for nodes in [160, 320]:
            xx, ww = leggauss(nodes)
            total, row_budget = 0., 0.
            for t, wt in zip((xx+1)/2, ww/2):
                u = t/(1-t)
                jac = wt/(1-t)**2
                K = qv@(mixed_P/(qe[:, None]+u*pe[None, :]))@pv.conj().T
                for w, S, T, M, (te, tv), (se, sv) in zip(weights, blocks, refs, Ms, tevs, sevs):
                    R = (I-u*K)@S-T@K
                    mixed = tv.conj().T@R@sv
                    total += w*jac*np.sum(abs(mixed)**2/(te[:, None]+u*np.maximum(se, 0)[None, :])).real
                    row_budget += w*jac*np.trace(R.conj().T@np.linalg.inv(Q+u*I)@R).real/(C*M)
            integrals.append({'nodes': nodes, 'true_residual_integral': float(total),
                              'integral_error': float(abs(total-Delta)),
                              'actual_weighted_row_budget': float(row_budget)})
        assert integrals[-1]['integral_error'] < 2e-8, (b, Delta, integrals)
        assert integrals[-1]['actual_weighted_row_budget'] <= Delta+1e-10
        assert integrals[-1]['integral_error'] < integrals[0]['integral_error']+1e-12
        # Every actual cell uses its original w_j conditional weights.
        cells = [[0, 1], [2, 3]]
        decoder_error = signed_term = conjugation_term = drift_term = 0.
        reverse_error = completeness_error = three_term_error = 0.
        compressed_loss = -rel(P, Q)
        max_root_ratio = 0.
        for cell in cells:
            wb = weights[cell].sum()
            lam = weights[cell]/wb
            Tb = sum(l*T for l, T in zip(lam, [refs[j] for j in cell]))
            Sb = sum(l*S for l, S in zip(lam, [blocks[j] for j in cell]))
            Fb = sum(l*Fj for l, Fj in zip(lam, [F[j] for j in cell]))
            Yb = root(Tb)@L@root(Tb)
            W = sum(l*YY for l, YY in zip(lam, [Ys[j] for j in cell]))-Yb
            compressed_loss += wb*rel(Sb, Tb)
            complete = np.zeros((2, 2), complex)
            for j, l in zip(cell, lam):
                K = root(refs[j])@np.linalg.inv(root(Tb))
                complete += l*K.conj().T@K
                reverse_error = max(reverse_error, trnorm(K@Yb@K.conj().T-Ys[j]))
                actual = blocks[j]-K@Sb@K.conj().T
                decomp = F[j]-Fb+Fb-K@Fb@K.conj().T-K@W@K.conj().T
                three_term_error = max(three_term_error, trnorm(actual-decomp))
                decoder_error += weights[j]*trnorm(actual)
                signed_term += weights[j]*trnorm(F[j]-Fb)
                conjugation_term += weights[j]*trnorm(Fb-K@Fb@K.conj().T)
                Drel = np.linalg.inv(root(Tb))@(refs[j]-Tb)@np.linalg.inv(root(Tb))
                d = np.linalg.norm(Drel, 2)
                assert d < .5
                bound = np.sqrt(2)*d/np.sqrt(1-d)
                max_root_ratio = max(max_root_ratio, np.linalg.norm(K-I, 2)/bound)
                assert np.linalg.norm(K-I, 2) <= bound+2e-12
            completeness_error = max(completeness_error, trnorm(complete-I))
            drift_term += wb*trnorm(W)
        assert three_term_error < 2e-12 and reverse_error < 2e-12 and completeness_error < 2e-12
        assert decoder_error <= signed_term+conjugation_term+drift_term+1e-12
        assert 0 <= compressed_loss <= Delta
        # A rank-one aggregate, the same reference, and one fixed decoder.
        pure_v = np.array([1., 2j])/np.sqrt(5)
        pure = np.outer(pure_v, pure_v.conj())
        singular_blocks = [mass/w*pure for mass, w in zip(source_masses, weights)]

        def fixed_error(Ss):
            result = 0.
            for cell in cells:
                wb = weights[cell].sum()
                lam = weights[cell]/wb
                Tb = sum(l*refs[j] for l, j in zip(lam, cell))
                Sb = sum(l*Ss[j] for l, j in zip(lam, cell))
                for j in cell:
                    Vj = root(refs[j])@np.linalg.inv(root(Tb))
                    result += weights[j]*trnorm(Ss[j]-Vj@Sb@Vj.conj().T)
            return result

        singular_loss = sum(w*rel(S, T) for w, S, T in zip(weights, singular_blocks, refs))-rel(pure, Q)
        singular_error = fixed_error(singular_blocks)
        limit_records = []
        for eps in [1e-3, 1e-6, 1e-9]:
            pert = [(1-eps)*S+eps*T for S, T in zip(singular_blocks, refs)]
            P_eps = (1-eps)*pure+eps*Q
            assert np.linalg.eigvalsh(P_eps).min() > 0
            error_eps = fixed_error(pert)
            assert abs(error_eps-(1-eps)*singular_error) < 3e-12
            loss_eps = sum(w*rel(S, T) for w, S, T in zip(weights, pert, refs))-rel(P_eps, Q)
            limit_records.append({'epsilon': eps, 'loss_difference': abs(loss_eps-singular_loss),
                                  'fixed_decoder_scaling_error': abs(error_eps-(1-eps)*singular_error)})
        assert limit_records[-1]['loss_difference'] < 1e-7
        records.append({'b': b, 'c': c, 'C': C, 'actual_loss': Delta,
                        'quadrature': integrals, 'decoder_error': decoder_error,
                        'three_term_certificate': signed_term+conjugation_term+drift_term,
                        'source_decomposition_error': three_term_error,
                        'completeness_error': completeness_error,
                        'reverse_transport_error': reverse_error,
                        'max_actual_root_bound_ratio': float(max_root_ratio),
                        'compressed_loss': compressed_loss,
                        'singular_aggregate_loss': singular_loss,
                        'singular_aggregate_fixed_decoder_limit': limit_records,
                        'source_masses': source_masses.tolist(),
                        'reference_weights': weights.tolist()})
    return {'status': 'PASS', 'cases': records}


if __name__ == '__main__':
    print('Checking exact H-prime identities and rational physical example', flush=True)
    exact = exact_checks()
    print('PASS exact checks; checking actual loss and decoded states', flush=True)
    numeric = numerical_checks()
    sources = [BASE.parent/'classical-environment-compression.txt',
               BASE.parent/'classical-environment-proof-details.txt',
               BASE.parent/'independent-all'/'audit.txt']
    hashes = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
    result = {'exact': exact, 'numeric': numeric, 'source_sha256': hashes,
              'qualification': 'Exact identities corroborate the analytic audit; numerical cases do not prove uniform estimates.'}
    (OUT/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
