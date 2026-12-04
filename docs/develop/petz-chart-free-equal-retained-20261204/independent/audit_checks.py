"""Independent replay of the chart-free equal-retained audit. No external I/O."""
from pathlib import Path
import hashlib
import json
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
RESULT = {}


def demand(test, message):
    if not test:
        raise AssertionError(message)


def hb(x):
    if x == 0 or x == 1:
        return mp.mpf(0)
    return -x * mp.log(x) - (1-x) * mp.log1p(-x)


def local_entropy_checks():
    rows = []
    total = 0
    sectors = set()
    with mp.workdps(140):
        for L in map(mp.mpf, [4, 16, 25, 100, 400, 1600]):
            q = mp.exp(-L)
            R = mp.exp(-mp.sqrt(L))
            tiny = mp.mpf('1e-20')
            rs = [mp.mpf(0), q/10, q*(1-tiny), q, q*(1+tiny),
                  q*mp.exp(mp.mpf('.5')), q*mp.e,
                  q*mp.exp(mp.mpf('1.01')), q*mp.exp(2), mp.sqrt(q),
                  R/2, R*(1-tiny), R, R*(1+tiny), 2*R,
                  mp.mpf('.25'), mp.mpf('.5'), mp.mpf('.9'), mp.mpf(1)]
            max_ratio = mp.mpf(0)
            if L >= 100:
                beta = L-1+mp.log1p(-R)-2*R*L**2
                bound = max(4*(1+q*q/R)*L/(L-mp.sqrt(L)-1), 4*L/beta)
                demand(2*R*L < 1 and beta > 0 and bound < 5, 'local allocation constants')
            else:
                bound = None
            for r in rs:
                if not 0 <= r <= 1:
                    continue
                for fraction in map(mp.mpf, ['0', '1e-40', '.01', '.5', '1']):
                    coherence2 = fraction*r*(1-r)
                    det_u = r*(1-r)-coherence2
                    eigsmall = 2*det_u/(1+mp.sqrt(max(mp.mpf(0), 1-4*det_u)))
                    eigsmall = min(mp.mpf('.5'), max(mp.mpf(0), eigsmall))
                    if r == 0:
                        classical = -mp.log1p(-q)
                    elif r == 1:
                        classical = L
                    else:
                        classical = r*mp.log(r/q)+(1-r)*(mp.log1p(-r)-mp.log1p(-q))
                    entropy = classical + hb(r)-hb(eigsmall)
                    norm2 = 4*((r-q)**2+coherence2)
                    if r == q and coherence2 == 0:
                        demand(norm2 == 0, 'equality case')
                        total += 1
                        continue
                    demand(entropy > 0, 'positive relative entropy')
                    ratio = L*norm2/entropy
                    max_ratio = max(max_ratio, ratio)
                    demand(norm2 <= 2*entropy*(1+mp.mpf('1e-70')), 'quantum Pinsker')
                    if bound is not None:
                        demand(ratio <= bound*(1+mp.mpf('1e-70')), 'uniform local bound')
                    if r >= R:
                        sectors.add('r>=R')
                        demand(entropy >= r*(L-mp.sqrt(L)-1)-mp.mpf('1e-100')*entropy,
                               'high population entropy lower bound')
                        demand(norm2 <= 4*(r+q*q)*(1+mp.mpf('1e-100')), 'high population norm bound')
                    elif r == 0:
                        sectors.add('r=0')
                        demand(coherence2 == 0, 'zero population coherence')
                    else:
                        sector = 'r<=q' if r <= q else ('q<r<R,A<=1' if L+mp.log(r) <= 1 else 'q<r<R,A>1')
                        sectors.add(sector)
                        logodds = mp.log1p(-r)-mp.log(r)
                        coh_entropy = hb(r)-hb(eigsmall)
                        demand(coh_entropy >= coherence2*logodds-mp.mpf('1e-70')*entropy,
                               'coherence lower bound')
                        demand(classical >= (r-q)**2/(2*R)-mp.mpf('1e-70')*entropy,
                               'classical curvature bound')
                        if r > q:
                            A = L+mp.log(r)
                            demand(classical >= r*(A-1)-mp.mpf('1e-70')*entropy,
                                   'classical scalar lower bound')
                    total += 1
            rows.append({'L': int(L), 'max_L_norm_squared_over_D': float(max_ratio),
                         'explicit_upper_bound': None if bound is None else float(bound),
                         'opposite_pure_ratio': mp.nstr(4*(1-q)**2, 24)})
    return {'cases': total, 'sectors': sorted(sectors), 'rows': rows,
            'precision_decimal_digits': 140, 'q0_endpoint': 'proved by finite support, not numerical regularization'}


def exact_symbolic_checks():
    I = sp.eye(2)
    X = sp.Matrix([[0, 1], [1, 0]])
    Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    pure0 = sp.diag(1, 0)
    pure1 = sp.diag(0, 1)
    T = [pure0, pure1, (5*I+4*X)/10, (5*I-4*X)/10]
    roots = [pure0, pure1, (2*I+X)/sp.sqrt(10), (2*I-X)/sp.sqrt(10)]
    S = [sp.zeros(2), sp.zeros(2), I+Y, I-Y]
    w = sp.Rational(1, 4)
    simp = lambda A: A.applyfunc(sp.simplify)
    zero = lambda A: simp(A) == sp.zeros(2)
    demand(zero(sum((w*t for t in T), sp.zeros(2))-I/2), 'exact reference marginal')
    demand(zero(sum((w*s for s in S), sp.zeros(2))-I/2), 'exact source marginal')
    F = [S[j]-T[j] for j in range(4)]
    nonhermitian = False
    nonzero_mean = False
    for cell in [[0, 2, 3], [1]]:
        lam = sp.Rational(1, len(cell))
        B = sum((lam*T[j] for j in cell), sp.zeros(2))
        Sin = sum((lam*S[j] for j in cell), sp.zeros(2))
        Fbar = sum((lam*F[j] for j in cell), sp.zeros(2))
        if not zero(Fbar):
            nonzero_mean = True
        # These actual means are diagonal; singleton cell [1] is rank one.
        invroot = sp.diag(*[1/sp.sqrt(B[i, i]) if B[i, i] else 0 for i in range(2)])
        proj = sp.diag(*[int(bool(B[i, i])) for i in range(2)])
        complete = sp.zeros(2)
        for j in cell:
            K = roots[j]*invroot
            complete += lam*K.conjugate().T*K
            demand(zero(K*B*K.conjugate().T-T[j]), 'exact reference branch transport')
            lhs = S[j]-K*Sin*K.conjugate().T
            rhs = (F[j]-Fbar)+(Fbar-K*Fbar*K.conjugate().T)
            demand(zero(lhs-rhs), 'exact actual source decomposition')
            if not zero(K-K.conjugate().T):
                nonhermitian = True
        demand(zero(complete-proj), 'exact supported completeness')
    demand(nonhermitian and nonzero_mean, 'test must exercise actual non-Hermitian factor and nonzero cell mean')
    return {'identities': 'all exact zero', 'singular_cell_reference': True,
            'noncommuting_references': True, 'nonhermitian_petz_factors': nonhermitian,
            'nonzero_cell_residual_mean': nonzero_mean,
            'source_ranks': [0, 0, 1, 1], 'reference_ranks': [1, 1, 2, 2]}


def mp_root(A):
    det = mp.re(A[0, 0]*A[1, 1]-A[0, 1]*A[1, 0])
    ds = mp.sqrt(max(mp.mpf(0), det))
    return (A+ds*mp.eye(2))/mp.sqrt(mp.re(A[0, 0]+A[1, 1])+2*ds)


def mp_opnorm(A):
    return max(abs(v) for v in mp.eighe(A.conjugate().T*A, eigvals_only=True))**mp.mpf('.5')


def root_conjugation_checks():
    rows = []
    with mp.workdps(180):
        for exp in [1, 4, 20, 80, 140]:
            b = mp.power(10, -exp)
            B = mp.diag([1-b, b])
            Bs = mp.diag([mp.sqrt(1-b), mp.sqrt(b)])
            for d in map(mp.mpf, ['.5', '.01', '1e-8']):
                H = mp.matrix([[-b*d*mp.mpf('.4'), d*(mp.mpf('.3')+mp.j*mp.mpf('.2'))],
                               [d*(mp.mpf('.3')-mp.j*mp.mpf('.2')), (1-b)*d*mp.mpf('.4')]])
                demand(mp_opnorm(H) <= d, 'relative perturbation order')
                worst = mp.mpf(0)
                middle_ratio = mp.mpf(0)
                F = mp.matrix([[mp.mpf('.2'), mp.mpf('.3')+mp.j/10],
                               [mp.mpf('.3')-mp.j/10, mp.mpf('-.4')]])
                trace_norm = lambda A: sum(abs(x) for x in mp.eighe(A, eigvals_only=True))
                for sign in [-1, 1]:
                    A = B+sign*Bs*H*Bs
                    As = mp_root(A)
                    K = As*Bs**-1
                    val = mp_opnorm(K-mp.eye(2))
                    demand(val <= 2*d*(1+mp.mpf('1e-30')), 'actual factor root bound')
                    err = trace_norm(F-K*F*K.conjugate().T)
                    budget = (2+2*d)*(2*d)*trace_norm(F)
                    demand(err <= budget*(1+mp.mpf('1e-30')), 'actual factor conjugation bound')
                    # Sylvester identity, scaled to avoid reporting tiny absolute residuals alone.
                    D = As-Bs
                    syl = As*D+D*Bs-(A-B)
                    demand(mp_opnorm(syl) <= mp.mpf('1e-150'), 'Sylvester identity')
                    worst = max(worst, val/(2*d))
                    middle_ratio = max(middle_ratio, err/budget)
                rows.append({'rare_reference_eigenvalue_exponent': -exp, 'd': float(d),
                             'root_bound_ratio': float(worst), 'conjugation_bound_ratio': float(middle_ratio)})
    return {'cases': 2*len(rows), 'precision_decimal_digits': 180, 'rows': rows}


I2 = np.eye(2, dtype=complex)
PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def density(v):
    return (I2+np.einsum('a,aij->ij', np.array(v), PAULI))/2


def tn(A):
    return float(np.abs(np.linalg.eigvalsh((A+A.conj().T)/2)).sum())


def psdroot(A, inverse=False):
    es, vs = np.linalg.eigh(A)
    demand(float(es.min()) >= -2e-14, 'positive input')
    if inverse:
        vals = np.array([1/np.sqrt(x) if x > 1e-14 else 0 for x in es])
    else:
        vals = np.sqrt(np.maximum(es, 0))
    return (vs*vals)@vs.conj().T


def rel_entropy(A, B):
    es, vs = np.linalg.eigh(A)
    eb, vb = np.linalg.eigh(B)
    ea = float(sum(x*np.log(x) for x in es if x > 1e-14))
    val = 0.0
    for k, x in enumerate(eb):
        wt = float(np.real(vb[:, k].conj()@A@vb[:, k]))
        if x <= 1e-14:
            demand(wt < 1e-12, 'finite entropy support')
        else:
            val += wt*np.log(x)
    return ea-val


def partitions(n):
    def go(k, cells):
        if k == n:
            yield [c[:] for c in cells]
            return
        for cell in cells:
            cell.append(k)
            yield from go(k+1, cells)
            cell.pop()
        cells.append([k])
        yield from go(k+1, cells)
        cells.pop()
    yield from go(0, [])


def physical_case(q, source_pair_masses):
    reference_pair_masses = np.array([.01, .09, .9])
    w = np.repeat(reference_pair_masses/2, 2)
    p = np.repeat(np.array(source_pair_masses)/2, 2)
    ref_dirs = [np.array([0., 0., 1.]), np.array([.6, .8, 0.]), np.array([0., .6, .8])]
    src_dirs = [ref_dirs[0], np.array([0., 0., 1.]), np.array([.8, 0., .6])]
    radii = [1, 1-2*q, .6]
    T = [density(sign*radii[k]*ref_dirs[k]) for k in range(3) for sign in [1, -1]]
    U = [density(sign*src_dirs[k]) for k in range(3) for sign in [1, -1]]
    S = [p[j]/w[j]*U[j] for j in range(6)]
    return w, p, T, U, S


def actual_partition_checks():
    rows = []
    totals = 0
    max_comp = max_ref = max_decomp = max_marginal = 0.0
    for q in [.01, 1e-8, 1e-10]:
        for srcmass in [[.2, .3, .5], [0., .5, .5], [.4, .6, 0.]]:
            w, p, T, U, S = physical_case(q, srcmass)
            s = p/w
            F = [S[j]-T[j] for j in range(6)]
            Q = sum(w[j]*T[j] for j in range(6))
            P = sum(w[j]*S[j] for j in range(6))
            demand(tn(P-Q) < 2e-14, 'equal retained physical marginals')
            Delta = sum(w[j]*rel_entropy(S[j], T[j]) for j in range(6))
            dp = sum(p[j]*math.log(s[j]) for j in range(6) if p[j] > 0)
            conditional = sum(p[j]*rel_entropy(U[j], T[j]) for j in range(6) if p[j] > 0)
            demand(abs(Delta-dp-conditional) < 1e-11, 'exact entropy block additivity')
            quadratic = sum(w[j]*tn(F[j])**2/max(1, s[j]) for j in range(6))
            demand(quadratic <= 4*Delta+1e-11, 'residual quadratic budget')
            scalarquad = sum(w[j]*(s[j]-1)**2/max(1, s[j]) for j in range(6))
            demand(scalarquad <= 2*dp+1e-11, 'scalar quadratic budget')
            max_error = 0.0
            max_error_over_certificate = 0.0
            min_loss = float('inf')
            max_loss = 0.0
            count = 0
            for cells in partitions(6):
                enc_loss = 0.0
                error = 0.0
                certificate = 0.0
                for cell in cells:
                    wb = float(w[cell].sum())
                    lam = w[cell]/wb
                    B = sum(lam[k]*T[j] for k, j in enumerate(cell))
                    C = sum(lam[k]*S[j] for k, j in enumerate(cell))
                    Fbar = C-B
                    Bi = psdroot(B, inverse=True)
                    Pi = psdroot(B)@Bi
                    complete = np.zeros((2, 2), dtype=complex)
                    enc_loss += wb*rel_entropy(C, B)
                    for k, j in enumerate(cell):
                        K = psdroot(T[j])@Bi
                        complete += lam[k]*K.conj().T@K
                        max_ref = max(max_ref, tn(K@B@K.conj().T-T[j]))
                        actual = S[j]-K@C@K.conj().T
                        first = F[j]-Fbar
                        middle = Fbar-K@Fbar@K.conj().T
                        max_decomp = max(max_decomp, tn(actual-first-middle))
                        error += w[j]*tn(actual)
                        certificate += w[j]*(tn(first)+tn(middle))
                    max_comp = max(max_comp, tn(complete-Pi))
                demand(error <= certificate+1e-10, 'full actual decomposition certificate')
                demand(-1e-10 <= enc_loss <= Delta+1e-9, 'true compressed loss interval')
                min_loss = min(min_loss, enc_loss)
                max_loss = max(max_loss, enc_loss)
                max_error = max(max_error, error)
                if certificate > 1e-9:
                    max_error_over_certificate = max(max_error_over_certificate, error/certificate)
                count += 1
            demand(count == 203, 'exhaustive Bell(6) partitions')
            totals += count
            rows.append({'q': q, 'source_pair_masses': srcmass, 'partitions': count,
                         'Delta': Delta, 'D_p_w': dp, 'conditional_entropy': conditional,
                         'quadratic_over_4Delta': quadratic/(4*Delta),
                         'compressed_loss_range': [min_loss, max_loss],
                         'max_decoder_error': max_error,
                         'max_error_over_actual_certificate': max_error_over_certificate})
    demand(max_comp < 2e-9 and max_ref < 2e-9 and max_decomp < 2e-9,
           'finite supported branch identities within floating condition error')
    # Rank-one aggregate: all physical conditionals on the same line, no faithful approximation.
    w = np.array([.1, .2, .7])
    p = np.array([0., .6, .4])
    P0 = np.diag([1., 0.]).astype(complex)
    for cells in partitions(3):
        for cell in cells:
            wb = w[cell].sum()
            B = P0
            Sbar = (p[cell].sum()/wb)*P0
            Ks = [P0 for j in cell]
            demand(tn(sum((w[j]/wb)*Ks[k].conj().T@Ks[k] for k, j in enumerate(cell))-P0) == 0,
                   'rank-one aggregate completeness')
            demand(tn(Ks[0]@B@Ks[0].conj().T-B) == 0, 'rank-one exact return')
    return {'exhaustive_partitions': totals, 'rows': rows,
            'max_supported_completeness_error': max_comp,
            'max_normalized_branch_reference_error': max_ref,
            'max_actual_decomposition_error': max_decomp,
            'rank_one_aggregate_partitions': 5,
            'numpy_support_threshold': 1e-14,
            'note': 'Smallest positive numerical conditional floor is 1e-10. Extreme floors use mpmath separately.'}


def set_partitions_of_subset(indices):
    for parts in partitions(len(indices)):
        yield [[indices[k] for k in cell] for cell in parts]


def signed_refinement_checks():
    # Exhaust all restrictions, then all refinements of a signed parent partition.
    w = np.array([.01, .02, .07, .1, .3, .5])
    stats = [np.array([[1., .2j], [-.2j, -2.]]), np.diag([-.4, .1]),
             np.array([[.1, .3+.4j], [.3-.4j, .2]]), np.diag([0., 3.]),
             np.diag([1., -1.]), np.diag([-2., -.3])]
    parent = [0, 0, 1, 1, 2, 2]
    reps = [np.zeros((2, 2)), np.array([[.1, .2+.1j], [.2-.1j, .3]]), np.diag([-.1, -.2])]
    cases = 0
    max_ratio = 0.0
    for mask in range(1, 1 << 6):
        indices = [j for j in range(6) if mask & (1 << j)]
        for parts in set_partitions_of_subset(indices):
            if any(len({parent[j] for j in cell}) != 1 for cell in parts):
                continue
            lhs = 0.0
            rhs = 0.0
            for cell in parts:
                wb = w[cell].sum()
                mean = sum(w[j]*stats[j] for j in cell)/wb
                rep = reps[parent[cell[0]]]
                lhs += sum(w[j]*tn(stats[j]-mean) for j in cell)
                rhs += 2*sum(w[j]*tn(stats[j]-rep) for j in cell)
            demand(lhs <= rhs+1e-13, 'every-restriction/refinement bound')
            if rhs:
                max_ratio = max(max_ratio, lhs/rhs)
            cases += 1
    # Scalar and signed-matrix tail budgets, including huge likelihood and zero source.
    tail_rows = []
    for K in [10., 1e3, 1e8, 1e100]:
        mass = .2
        wbig = mass/K
        sbig = K
        ssmall = (1-mass)/(1-wbig)
        ww = [wbig, 1-wbig]
        ss = [sbig, ssmall]
        ent = sum(ww[j]*(ss[j]*math.log(ss[j])-ss[j]+1) for j in range(2))
        weighted_tail = wbig*(K+1)  # Maximal matrix norm bound; valid for T,U densities.
        quadratic_cost = wbig*(K-1)**2/K
        demand(weighted_tail <= 6*4*ent+1e-12, 'small-loss inherited trace tail')
        demand(weighted_tail <= 3*ent/(math.log(K)-1)+1e-12, 'Gibbs inherited trace tail')
        tail_rows.append({'s_tail': K, 'D_p_w': ent, 'weighted_maximum_norm_tail': weighted_tail})
    return {'restriction_refinement_cases': cases, 'max_ratio_to_twice_representative_error': max_ratio,
            'tail_rows': tail_rows}


def near_cell_checks():
    # A near cell whose rank-one references point in different, noncommuting directions.
    T = [density([0, 0, 1]), density([1, 0, 0]), density([0, -1, 0])]
    w = np.array([.1, .3, .6])
    s = np.array([0., 2., 2/3])
    S = [s[j]*T[j] for j in range(3)]
    B = sum(w[j]*T[j] for j in range(3))
    C = sum(w[j]*S[j] for j in range(3))
    sb = float(w@s)
    H = C-sb*B
    Bi = psdroot(B, True)
    error = 0.0
    contraction = 0.0
    complete = np.zeros((2, 2), dtype=complex)
    for j in range(3):
        K = psdroot(T[j])@Bi
        Ej = (s[j]-sb)*T[j]
        actual = S[j]-K@C@K.conj().T
        demand(tn(actual-(Ej-K@H@K.conj().T)) < 1e-14, 'near exact decomposition')
        complete += w[j]*K.conj().T@K
        contraction += w[j]*tn(K@H@K.conj().T)
        error += w[j]*tn(actual)
    budget = 2*sum(w[j]*abs(s[j]-sb) for j in range(3))
    demand(contraction <= tn(H)+1e-14 and error <= budget+1e-14, 'near full branch contraction')
    demand(tn(complete-I2) < 1e-13, 'near full reference support from rank-one members')
    return {'rank_one_noncommuting_cell_error': error, 'near_certificate': budget,
            'full_branch_contraction_ratio': contraction/tn(H),
            'cell_reference_rank': 2, 'individual_reference_ranks': [1, 1, 1]}


def high_precision_near_grouping():
    rows = []
    for L in [100, 400, 1600]:
        # Resolve the positive conditional floor, rather than rounding it to rank one.
        with mp.workdps(int(L/math.log(10))+100):
            q = mp.exp(-L)
            I = mp.eye(2)
            X = mp.matrix([[0, 1], [1, 0]])
            Y = mp.matrix([[0, -mp.j], [mp.j, 0]])
            Z = mp.diag([1, -1])
            weights = list(map(mp.mpf, ['.2', '.2', '.3', '.3']))
            probs = list(map(mp.mpf, ['.35', '.35', '.15', '.15']))
            T = [(I+sign*(1-2*q)*axis)/2 for axis in [Z, X] for sign in [1, -1]]
            U = [(I+sign*axis)/2 for axis in [X, Y] for sign in [1, -1]]
            s = [probs[j]/weights[j] for j in range(4)]
            S = [s[j]*U[j] for j in range(4)]
            G = [S[j]-s[j]*T[j] for j in range(4)]
            trnorm = lambda A: sum(abs(x) for x in mp.eighe(A, eigvals_only=True))
            demand(trnorm(sum((weights[j]*(S[j]-T[j]) for j in range(4)), mp.zeros(2))) < mp.mpf('1e-80'),
                   'near example equal marginals')
            Dp = sum(probs[j]*mp.log(s[j]) for j in range(4))
            conditional_D = (L-mp.log1p(-q))/2
            Delta = Dp+conditional_D
            Gsum = sum(weights[j]*trnorm(G[j]) for j in range(4))
            eps = mp.sqrt(mp.mpf(5)/L)
            demand(Gsum <= eps*mp.sqrt(Delta), 'global near-pure conditional budget')
            error = mp.mpf(0)
            scalar_deviation = mp.mpf(0)
            for cell in [[0, 2], [1, 3]]:
                wb = sum(weights[j] for j in cell)
                B = sum((weights[j]/wb*T[j] for j in cell), mp.zeros(2))
                C = sum((weights[j]/wb*S[j] for j in cell), mp.zeros(2))
                sb = sum(weights[j]/wb*s[j] for j in cell)
                H = C-sb*B
                Bi = mp_root(B)**-1
                contraction = mp.mpf(0)
                for j in cell:
                    K = mp_root(T[j])*Bi
                    E = (s[j]-sb)*T[j]+G[j]
                    actual = S[j]-K*C*K.conjugate().T
                    demand(trnorm(actual-(E-K*H*K.conjugate().T)) < mp.mpf('1e-80'),
                           'high precision near actual decomposition')
                    contraction += weights[j]/wb*trnorm(K*H*K.conjugate().T)
                    scalar_deviation += weights[j]*abs(s[j]-sb)
                    error += weights[j]*trnorm(actual)
                demand(contraction <= trnorm(H)+mp.mpf('1e-80'), 'high precision full branch contraction')
            certificate = 2*(scalar_deviation+Gsum)
            demand(error <= certificate+mp.mpf('1e-80'), 'high precision near source certificate')
            rows.append({'L': L, 'precision_decimal_digits': mp.mp.dps,
                         'actual_decoder_error': float(error), 'near_error_certificate': float(certificate),
                         'G_sum_over_modulus_budget': float(Gsum/(eps*mp.sqrt(Delta))),
                         'smallest_conditional_eigenvalue': mp.nstr(q, 16)})
    return {'cases': len(rows), 'rows': rows, 'source_ranks': [1, 1, 1, 1],
            'noncommuting_reference_directions': True, 'scalar_and_conditional_errors_both_nonzero': True}


def zero_and_small_loss_checks():
    w, _, T, _, _ = physical_case(.01, [.2, .3, .5])
    zero_count = 0
    max_error = 0.0
    for cells in partitions(6):
        error = 0.0
        for cell in cells:
            wb = w[cell].sum()
            B = sum(w[j]/wb*T[j] for j in cell)
            Bi = psdroot(B, True)
            for j in cell:
                K = psdroot(T[j])@Bi
                error += w[j]*tn(T[j]-K@B@K.conj().T)
        max_error = max(max_error, error)
        zero_count += 1
    demand(max_error < 1e-12, 'zero loss exact recovery on every grouping')
    rows = []
    with mp.workdps(200):
        for exponent in [2, 8, 30, 60]:
            eps = mp.power(10, -exponent)
            # Rank-one common retained state; classical source masses (1+-eps)/2.
            Delta = ((1+eps)*mp.log1p(eps)+(1-eps)*mp.log1p(-eps))/2
            series = mp.fsum(eps**(2*k)/(2*k*(2*k-1)) for k in range(1, 80))
            demand(abs(Delta/series-1) < mp.mpf('1e-70'), 'small-loss entropy replay')
            error = eps  # One grouped cell; returning reference is the actual Petz decoder.
            demand(error**2 <= 2*Delta, 'small-loss classical Pinsker')
            rows.append({'epsilon_exponent': -exponent, 'D': mp.nstr(Delta, 20),
                         'one_cell_error_over_sqrt_D': float(error/mp.sqrt(Delta)),
                         'two_scalar_cells_error': 0})
    return {'zero_loss_partitions': zero_count, 'max_zero_loss_decoder_error': max_error,
            'small_loss_rows': rows, 'D_star_zero_case': 'rho=sigma, one cell, exact'}


def source_hashes():
    paths = ['chart-free-equal-retained.txt', 'classical-environment-compression.txt',
             'classical-environment-proof-details.txt',
             'classical-review/consensus-rnd/sshx/9c6081cab100e1ad5c0927cf/attempt-1/audit.txt',
             'oracle-chart-free-audit.txt', 'chart-free-shape-obstruction.txt']
    srcroot = HERE.parent.parent.parent.parent.parent
    return {p: hashlib.sha256((srcroot/p).read_bytes()).hexdigest() for p in paths}


if __name__ == '__main__':
    checks = [('local_entropy', local_entropy_checks), ('exact_algebra', exact_symbolic_checks),
              ('regular_root_conjugation', root_conjugation_checks),
              ('physical_partitions', actual_partition_checks),
              ('signed_partition', signed_refinement_checks), ('near_cells', near_cell_checks),
              ('high_precision_near_grouping', high_precision_near_grouping),
              ('zero_and_small_loss', zero_and_small_loss_checks)]
    for name, check in checks:
        RESULT[name] = check()
        print(name, 'PASS', flush=True)
    RESULT['source_sha256'] = source_hashes()
    RESULT['status'] = 'PASS'
    RESULT['versions'] = {'python': sys.version.split()[0], 'numpy': np.__version__,
                          'sympy': sp.__version__, 'mpmath': mp.__version__}
    (HERE/'checks.json').write_text(json.dumps(RESULT, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'status': 'PASS', 'artifact': str(HERE/'checks.json')}), flush=True)
