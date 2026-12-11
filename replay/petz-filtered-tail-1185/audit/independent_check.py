#!/usr/bin/env python3
"""Independent singular-head/support and directed-rational audit; no network."""
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as s

HERE = Path(__file__).resolve().parent
count = 0


def zero(a):
    global count
    for x in list(a) if isinstance(a, s.MatrixBase) else [a]:
        assert s.simplify(s.expand_complex(x)) == 0, x
        count += 1


def hs(a):
    return s.simplify(s.trace(a.H*a))


def physical_check():
    # A rank-three, coherent reference head; a different supported source.
    r, n, k = 2, 4, 6
    theta, q, t = s.Rational(1, 3), s.Rational(1, 100), s.Rational(2, 9)
    v = s.Matrix([[1/s.sqrt(2), 1/s.sqrt(2), 0],
                  [0, 0, 1], [0, 0, 0],
                  [1/s.sqrt(2), -1/s.sqrt(2), 0]])
    bh = s.diag(s.Rational(1, 2), s.Rational(1, 3), s.Rational(1, 6))
    ah = bh+s.Matrix([[0, s.Rational(1, 12), s.I/20],
                      [s.Rational(1, 12), 0, 0], [-s.I/20, 0, 0]])
    # Strict diagonal dominance proves ah>0; bh>0 on the common support.
    for i in range(3):
        assert ah[i, i] > sum(abs(ah[i, j]) for j in range(3) if j != i)
    B = (1-theta)*v*bh*v.H
    A = (1-theta)*v*ah*v.H
    rootB = s.sqrt(1-theta)*v*s.diag(*[s.sqrt(bh[i, i]) for i in range(3)])*v.H
    invB = v*s.diag(*[1/s.sqrt((1-theta)*bh[i, i]) for i in range(3)])*v.H
    U = s.Matrix([[0, 1, 1, 1], [-1, 0, 1, -1],
                  [-1, -1, 0, 1], [-1, 1, -1, 0]])/s.sqrt(3)
    U = U*s.diag(1, s.I, s.Rational(5, 13)+12*s.I/13, 1)
    D = s.diag(-s.Rational(3, 4), -s.Rational(1, 4),
               s.Rational(1, 4), s.Rational(3, 4))
    C = s.diag(s.sqrt(7)/4, s.sqrt(15)/4, s.sqrt(15)/4, s.sqrt(7)/4)*U
    S = D.row_join(C).col_join(C.H.row_join(-U.H*D*U))
    zero(S*S-s.eye(8))
    Qh = s.diag(q, 1-q)
    filter_ = s.kronecker_product(s.diag(s.sqrt(q), s.sqrt(1-q)), s.eye(n))
    sh = s.kronecker_product(Qh, s.eye(n))/n
    rh = filter_*(s.eye(8)+t*S)*filter_/n

    def embed(head, tail):
        x = s.zeros(2*(r+n))
        for a in range(2):
            for b in range(2):
                for i in range(r):
                    for j in range(r):
                        x[a*(r+n)+i, b*(r+n)+j] = head[a*r+i, b*r+j]
                for i in range(n):
                    for j in range(n):
                        x[a*(r+n)+r+i, b*(r+n)+r+j] = tail[a*n+i, b*n+j]
        return x

    rho, sigma = embed(A, theta*rh), embed(B, theta*sh)
    rootsigma = embed(rootB, s.sqrt(theta)*s.kronecker_product(
        s.diag(s.sqrt(q/n), s.sqrt((1-q)/n)), s.eye(n)))
    zero(rootsigma*rootsigma-sigma)

    # Explicit Kraus maps, including their action outside the selected states.
    keep = s.zeros(k, r+n)
    for i in range(r):
        keep[i, i] = 1
    enc = [keep]
    dec = [keep.H]
    for j in range(4):
        uj = U.H[:, j]
        a = s.zeros(k, r+n)
        a[r+j, r:r+n] = uj.H
        enc.append(a)
        dec.append(a.H)
    zero(sum((a.H*a for a in enc), s.zeros(r+n))-s.eye(r+n))
    zero(sum((a.H*a for a in dec), s.zeros(k))-s.eye(k))
    eK = [s.kronecker_product(s.eye(2), a) for a in enc]
    dK = [s.kronecker_product(s.eye(2), a) for a in dec]
    M = lambda x: sum((a*x*a.H for a in eK), s.zeros(2*k))
    J = lambda x: sum((a*x*a.H for a in dK), s.zeros(2*(r+n)))
    rt, st = M(rho), M(sigma)
    rootst = embed(rootB, s.sqrt(theta)*s.kronecker_product(
        s.diag(s.sqrt(q/4), s.sqrt((1-q)/4)), s.eye(4)))
    invst = embed(invB, s.kronecker_product(
        s.diag(s.sqrt(4/(theta*q)), s.sqrt(4/(theta*(1-q)))), s.eye(4)))
    zero(rootst*rootst-st)
    pt = rootst*invst
    zero(pt*pt-pt)
    zero(s.trace(pt)-11)  # The ambient output is twelve dimensional.

    def marginal(x, env):
        return s.Matrix(2, 2, lambda a, b: sum(x[a*env+i, b*env+i] for i in range(env)))

    P, Q = marginal(rho, r+n), marginal(sigma, r+n)
    zero(marginal(rt, k)-P)
    zero(marginal(st, k)-Q)
    assert P != Q and Q[0, 1] == Q[1, 0] == 0 and P[0, 1] != 0
    invQ = s.diag(1/s.sqrt(Q[0, 0]), 1/s.sqrt(Q[1, 1]))
    L = invQ*P*invQ
    Y = rootsigma*s.kronecker_product(L, s.eye(r+n))*rootsigma
    Yt = rootst*s.kronecker_product(L, s.eye(k))*rootst
    # Actual supported Petz Kraus matrices; completion is needed on I-pt.
    pK = [rootsigma*a.H*invst for a in eK]
    zero(sum((a.H*a for a in pK), s.zeros(2*k))-pt)

    def petz(z):
        return sum((a*z*a.H for a in pK), s.zeros(2*(r+n)))+s.trace((s.eye(2*k)-pt)*z)*sigma

    zero(petz(st)-sigma)
    zero(petz(Yt)-Y)
    zero(petz(rt)-J(rt))
    zero(M(Y)-Yt)
    zero(petz(s.eye(2*k)-pt)-sigma)
    for x in [rho, sigma, Y, rt, st, Yt]:
        zero(s.trace(x)-1)

    ps = [U.H[:, j]*U.H[:, j].H for j in range(4)]
    E = lambda x: sum((s.trace(p*x)*p for p in ps), s.zeros(n))
    zero(E(U.H*D*U)-U.H*D*U)
    dres, cres = D-E(D), C-E(C)
    err = (theta*t/n)*(q*dres).row_join(s.sqrt(q*(1-q))*cres).col_join(
        (s.sqrt(q*(1-q))*cres.H).row_join(s.zeros(n)))
    zero(rho-petz(rt)-embed(s.zeros(2*r), err))
    a, b = hs(dres)/n, hs(cres)/n
    assert 0 <= a <= s.Rational(5, 16) and 0 <= b <= s.Rational(11, 16)
    # The exact metric coefficients of the tail residual: two off-diagonal blocks.
    ell = s.log((1-q)/q)/(1-2*q)
    expected_metric = q*a+2*q*(1-q)*ell*b
    X = (q*dres).row_join(s.sqrt(q*(1-q))*cres).col_join(
        (s.sqrt(q*(1-q))*cres.H).row_join(s.zeros(n)))/n
    metric = 0
    for i in range(2*n):
        for j in range(2*n):
            u, w = sh[i, i], sh[j, j]
            coeff = 1/u if u == w else (s.log(u)-s.log(w))/(u-w)
            metric += s.conjugate(X[i, j])*X[i, j]*coeff
    zero(metric-expected_metric)
    return {'head_dimension': r, 'head_reference_rank': 3,
            'tail_dimension': n, 'output_environment_dimension': k,
            'output_reference_rank': int(s.simplify(s.trace(pt))),
            'actual_P_not_Q': True, 'noncommuting_source_and_reference': A*B != B*A,
            'global_likelihood_has_off_diagonal_entry': L[0, 1] != 0,
            'diagonal_HS_per_n': str(a), 'coherent_HS_per_n': str(b),
            'completion_on_support_complement_verified': True}


def log_interval(x):
    # Independent reduction by powers of four, with a rational geometric remainder.
    power = 0
    while x >= 4:
        x /= 4
        power += 1
    assert 1 <= x <= 4
    def series(y):
        z = (y-1)/(y+1)
        partial = sum((2*z**(2*j+1)/F(2*j+1) for j in range(160)), F(0))
        remainder = 2*z**321/(F(321)*(1-z*z))
        return partial, partial+remainder
    a, b = series(x)
    c, d = series(F(4))
    return a+power*c, b+power*d


def scalar_check():
    rows = json.loads((HERE/'author-replay-stdout.json').read_text())['rational_directed_scalars']
    checked = []
    for row in rows:
        q = F(row['q'])
        a, b = log_interval((1-q)/q)
        factor = F(11, 8)*q*(1-q)/(1-2*q)
        blo, bhi = F(5, 16)*q+factor*a, F(5, 16)*q+factor*b
        lo, hi = map(F, row['B_directed'])
        assert lo <= blo <= bhi <= hi
        lo, hi = map(F, row['sqrtDelta_error_coefficient_upper'])
        assert lo*lo <= 160*q <= hi*hi
        lo, hi = map(F, row['reverse_half_error_upper_NDelta_le_3_t_le_half'])
        assert lo*lo <= F(48, 5)*blo <= F(48, 5)*bhi <= hi*hi
        checked.append(str(q))
    return {'independent_rational_log_series_terms': 160,
            'all_printed_decimal_enclosures_verified': True, 'q_values': checked}


if __name__ == '__main__':
    result = {'physical': physical_check(), 'directed_scalars': scalar_check(),
              'exact_entry_equalities': count, 'status': 'passed',
              'scope': 'Independent finite support/completion, physical benchmark, source residual and BKM constants. Quantified entropy inequalities are checked analytically in audit.txt.'}
    print(json.dumps(result, indent=2))
