"""Independent checks for the bounded-variable-Z Petz audit.

Exact algebra first; arbitrary-precision full physical matrices second.
The numerical checks are corroboration, not interval certificates.
Run in this directory with /opt/homebrew/bin/python3.12 check_audit.py.
Only check-results.json is written, alongside this script.
"""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys

import mpmath as mp
import sympy as S

HERE = Path(__file__).resolve().parent
EXACT = []


def eq(name, left, right=0):
    delta = S.simplify(left - right)
    assert delta == (S.zeros(*delta.shape) if isinstance(delta, S.MatrixBase) else 0), (name, delta)
    EXACT.append(name)


def symbolic_checks():
    p, e, h, r = S.symbols('p e h r', real=True)
    q = 1-r
    a = S.Rational(1, 2)
    b = a+h
    # Derive low roots from the characteristic polynomial, through p^3.
    c1 = q*b
    c2 = -q*r*b
    c3 = -q**2*r*b*(2*a+h)/a
    low = c1*p+c2*p**2+c3*p**3
    poly = S.expand(low**2-(a+q*p*h)*low+q*p*(1-p)*a*b)
    for degree in (1, 2, 3):
        eq(f'source characteristic polynomial p^{degree}', poly.coeff(p, degree))
    retained_low = q*p-q*r*p**2-2*q**2*r*p**3
    difference = S.expand(low-b*retained_low)
    eq('low-root discrepancy begins at p^3', difference, -q**2*r*b*h*p**3/a)
    eq('flag-summed low-root discrepancy has e^2',
       difference.subs(h, e)+difference.subs(h, -e), -2*q**2*r*p**3*e**2/a)

    # The p-factored log difference contains log p only as a free symbol.
    logp = S.Symbol('logp', real=True)
    high = a+q*p*h-low
    small_factor = c1+c2*p+c3*p**2
    divided_log = (S.log(high)-S.log(small_factor)-logp)/(high-p*small_factor)
    eq('factored divided-log coefficient at p=0', divided_log.subs(p, 0),
       (S.log(a)-S.log(q*b)-logp)/a)
    eq('h derivative of leading divided log', S.diff(divided_log, h).subs(p, 0), -1/(a*b))
    leading_slope = -2*S.Symbol('k', real=True)*S.log((a+e)/(a-e))/e
    eq('scaled loss slope leading constant', S.limit(leading_slope, e, 0), -8*S.Symbol('k', real=True))

    # Obtain the entropy coefficients by expanding the scalar physical terms.
    H = sum((a+sgn*e)*S.log((a+sgn*e)/a) for sgn in (-1, 1))
    H4 = S.series(H, e, 0, 6).removeO()
    eq('source environmental entropy series', H4, 2*e**2+S.Rational(4, 3)*e**4)
    source = (q*p-q*r*p**2)*H4
    upper = -p*sum((a+q*sgn*e)*S.log((a+sgn*e)/a) for sgn in (-1, 1))
    lower = -a*(1-p)*sum(S.log(1-r*p*e**2/(a*(a+sgn*e))) for sgn in (-1, 1))
    loss_poly = S.expand(S.series(source+upper+lower, e, 0, 6).removeO())
    eq('loss coefficient p e^2', loss_poly.coeff(e, 2).coeff(p, 1), 6*r)
    eq('loss coefficient p e^4', loss_poly.coeff(e, 4).coeff(p, 1), 20*r)
    eq('loss coefficient p^2 e^2', loss_poly.coeff(e, 2).coeff(p, 2), -r*(4+2*q))

    # Derive the norm axes from entries of X-KPK*, rather than assuming axes.
    k = S.symbols('k', positive=True)
    s = S.sqrt(1-p)
    traces = []
    off_at_p0 = []
    for d in (-1, 1):
        bj = a+d*e
        cj = d*k*S.sqrt(p)*e
        fj = a-k*k*p*e*e/bj
        retained_h = k*S.sqrt(p)*s
        X = S.Matrix([[p*(a+(1-k*k)*d*e), a*retained_h], [a*retained_h, a*(1-p)]])
        eq(f'flag {d} source determinant', X.det(), (1-k*k)*p*(1-p)*a*bj)
        E00 = X[0, 0]-p*bj-2*retained_h*cj-(1-p)*cj*cj/bj
        E11 = X[1, 1]-(1-p)*fj
        E01 = X[0, 1]-S.sqrt(fj)*(S.sqrt(bj)*retained_h+cj*(1-p)/S.sqrt(bj))
        diag_diff_prime = S.diff(E00-E11, e).subs(e, 0)
        off_prime = S.diff(E01, e).subs(e, 0)
        eq(f'flag {d} diagonal derivative', diag_diff_prime, -d*k*k*p*(1+2*s))
        eq(f'flag {d} off-diagonal derivative', off_prime, -d*k*S.sqrt(p)*(1-p+s/2))
        traces.append(S.simplify((diag_diff_prime**2+4*off_prime**2)/(k*k*p)))
        off_at_p0.append((a-S.sqrt(a/bj)*(a+2*d*e))/e)
    norm_e0 = S.simplify(4*traces[0])
    eq('physical e=0 norm axis', norm_e0, 4*(1+2*s)**2*(1-(1-k*k)*p))
    eq('norm coefficient p', S.diff(norm_e0, p).subs(p, 0), -(24+36*(1-k*k)))
    # Near e=0 the two off-diagonals have opposite signs.
    norm_p0 = 4*(off_at_p0[0]-off_at_p0[1])**2
    eq('norm coefficient e^2', S.series(norm_p0, e, 0, 4).removeO(), 36+84*e**2)
    Fcoeff = r*(6+20*e**2-(4+2*q)*p)-r*(36+84*e**2-(24+36*q)*p)/6
    eq('positive baseline comparison margin', Fcoeff, r*(6*e**2+4*q*p))

    # Full six-real-dimensional traceless complex source coherence.
    t, ss, qq = S.symbols('t s q', positive=True)
    zre, zim, ure, uim, vre, vim = S.symbols('zre zim ure uim vre vim', real=True)
    Z = S.Matrix([[-zre-S.I*zim, ure+S.I*uim], [vre+S.I*vim, zre+S.I*zim]])
    D = S.diag(-1, 1)
    A = S.eye(2)/2
    L = S.Matrix([[t*S.sqrt(qq), k*t], [0, ss]])
    L4inv = S.kronecker_product(L.inv(), S.eye(2))
    J = S.BlockMatrix([[S.zeros(2), Z], [Z.conjugate().T, S.zeros(2)]]).as_explicit()
    Hphys = S.BlockMatrix([[qq*t*t*D, t*Z], [t*Z.conjugate().T, S.zeros(2)]]).as_explicit()
    expected = S.BlockMatrix([[D-k*(Z+Z.conjugate().T)/(qq*ss), Z/(ss*S.sqrt(qq))],
                             [Z.conjugate().T/(ss*S.sqrt(qq)), S.zeros(2)]]).as_explicit()
    eq('uniform source congruence for arbitrary complex Z', L4inv*Hphys*L4inv.T, expected)
    B00 = t*t*(A+qq*e*D)
    B01 = k*t*ss*A+t*e*Z
    B11 = ss*ss*A
    schur = (B00-B01*B11.inv()*B01.conjugate().T)/t**2
    eq('physical source Schur complement', schur.subs(qq, 1-k*k),
       ((1-k*k)*(A+e*D)-k*e*(Z+Z.conjugate().T)/ss-e*e*Z*A.inv()*Z.conjugate().T/ss**2))
    eq('source coherence preserves retained marginal', S.trace(Z))
    signR = S.BlockMatrix([[S.zeros(2), -D], [-D, S.zeros(2)]]).as_explicit()
    eq('limiting trace norm derivative', S.trace(signR*J), -4*zre)
    eq('limiting squared norm / 6 derivative', (6*k)/3*S.trace(signR*J), -8*k*zre)

    ca, sa = S.symbols('ca sa', real=True)
    rotation = S.Matrix([[ca, sa], [-sa, ca]])
    rotated = S.kronecker_product(rotation.T, S.eye(2))*J*S.kronecker_product(rotation, S.eye(2))
    eq('complex low-high rotated block', rotated[:2, 2:], ca**2*Z-sa**2*Z.conjugate().T)
    print('EXACT ALGEBRA PASS:', len(EXACT), 'identities', flush=True)


def tr(X):
    return sum(X[i, i] for i in range(X.rows))


def fn(X, f):
    vals, U = mp.eighe(X)
    return U*mp.diag([f(v) for v in vals])*U.H


def block(B, C, E):
    return mp.matrix([[B[i, j] if i < 2 and j < 2 else C[i, j-2] if i < 2 else
                       mp.conj(C[j, i-2]) if j < 2 else E[i-2, j-2]
                       for j in range(4)] for i in range(4)])


def lift(P):
    return mp.matrix([[P[i//2, j//2] if i % 2 == j % 2 else 0 for j in range(4)] for i in range(4)])


def partial(X):
    return mp.matrix([[sum(X[2*i+l, 2*j+l] for l in range(2)) for j in range(2)] for i in range(2)])


def hs(X):
    return mp.sqrt(sum(abs(x)**2 for x in X))


def norm1(X):
    return sum(abs(x) for x in mp.eighe(X, eigvals_only=True))


def dlog(x, y):
    return 1/x if x == y else mp.log1p((x-y)/y)/(x-y)


def hessian(rho, Js):
    vals, U = mp.eighe(rho)
    xs = [U.H*J*U for J in Js]
    return mp.matrix([[mp.re(sum(mp.conj(X[m, n])*Y[m, n]*dlog(vals[m], vals[n])
                                for m in range(4) for n in range(4))) for Y in xs] for X in xs])


def scaled_loss(rho, logrho, logsigma, P, logP, Q):
    return mp.re(tr(rho*(logrho-logsigma))-tr(P*(logP-fn(Q, mp.log))))


def number(x, digits=24):
    return mp.nstr(x, digits)


def physical_case(ts, es, ks, label, mode):
    # More digits than the smallest actual reference eigenvalue needs.
    dps = max(130, int(-12*(mp.log10(mp.mpf(ts))+mp.log10(mp.mpf(es))))+100)
    with mp.workdps(dps):
        t, e, k = map(mp.mpf, (ts, es, ks))
        q, s, tau = 1-k*k, mp.sqrt(1-t*t), (t*e)**12
        aI, D, zero = mp.eye(2)/2, mp.diag([-1, 1]), mp.zeros(2)
        P = mp.matrix([[t*t, k*t*s], [k*t*s, s*s]])
        Q = mp.diag([1-tau, tau])
        rho0 = block(t*t*(aI+q*e*D), k*t*s*aI, s*s*aI)
        M = block(aI+e*D, k*t*e*D, aI)
        sigma = lift(fn(Q, mp.sqrt))*M*lift(fn(Q, mp.sqrt))
        root = fn(sigma, mp.sqrt)
        Y = root*lift(fn(Q, lambda x: 1/mp.sqrt(x))*P*fn(Q, lambda x: 1/mp.sqrt(x)))*root
        logsigma, logP = fn(sigma, mp.log), fn(P, mp.log)
        basis = [D/mp.sqrt(2), mp.j*D/mp.sqrt(2), mp.matrix([[0, 1], [0, 0]]),
                 mp.matrix([[0, mp.j], [0, 0]]), mp.matrix([[0, 0], [1, 0]]),
                 mp.matrix([[0, 0], [mp.j, 0]])]
        Js = [block(zero, H, zero) for H in basis]
        R0 = (rho0-Y)/(t*e)
        logs0 = fn(rho0, mp.log)
        loss0 = scaled_loss(rho0, logs0, logsigma, P, logP, Q)/(t*t*e*e)
        signR0 = fn(R0, lambda x: mp.sign(x))
        gL = mp.matrix([mp.re(tr(J*(logs0-logsigma)))/(t*e) for J in Js])
        gN = mp.matrix([norm1(R0)/3*mp.re(tr(signR0*J)) for J in Js])
        gF = gL-gN
        Hess0 = hessian(rho0, Js)
        ell = mp.log(t**-2)
        if mode == 'baseline':
            Z = zero
        elif mode == 'newton':
            coordinates = mp.lu_solve(Hess0, -gF)
            Z = sum((coordinates[i]*basis[i] for i in range(6)), mp.zeros(2))
        elif mode == 'inverse_log':
            Z = (D*(mp.mpf('0.1')+mp.j/12)+mp.matrix([[0, mp.mpf('0.2')+mp.j/7],
                                                              [mp.mpf('-0.1')+mp.j/9, 0]]))/ell
        elif mode == 'bounded_complex':
            Z = D*(mp.mpf('0.08')+mp.j/15)+mp.matrix([[0, mp.mpf('0.13')+mp.j/11],
                                                                   [mp.mpf('-0.09')+mp.j/13, 0]])
        else:
            raise ValueError(mode)
        rho = rho0+t*e*block(zero, Z, zero)
        logrho = fn(rho, mp.log)
        loss = scaled_loss(rho, logrho, logsigma, P, logP, Q)
        R = (rho-Y)/(t*e)
        F = loss/(t*t*e*e)-norm1(R)**2/6
        baseline_F = loss0-norm1(R0)**2/6
        expected_F0 = 6*k*k*e*e+4*k*k*q*t*t
        spectra_rho = mp.eighe(rho, eigvals_only=True)
        spectra_sigma = mp.eighe(sigma, eigvals_only=True)
        assert min(spectra_rho) > 0 and min(spectra_sigma) > 0
        assert hs(partial(rho)-P) < mp.mpf('1e-70')
        assert hs(partial(sigma)-Q) < mp.mpf('1e-70')
        assert abs(tr(Y)-1) < mp.mpf('1e-60')
        assert loss > 0 and F > 0
        assert loss/(t*t*e*e) > norm1(R)**2/6
        # Entire real Hessian on all six complex traceless coordinates.
        Hess = hessian(rho, Js)
        hmin = min(mp.eigh(Hess, eigvals_only=True))
        assert hmin/ell > 2
        # Check the resolvent comparison at the actual Z, with exact
        # relative spectral upper bound b obtained by the source congruence.
        L = mp.matrix([[t*mp.sqrt(q), k*t], [0, s]])
        Linv4 = lift(L**-1)
        relative = 2*Linv4*rho*Linv4.H
        b = max(mp.mpf(1), max(mp.eighe(relative, eigvals_only=True)))
        Hess_star = hessian(lift(P)/2, Js)
        comparison_floor = min(mp.eigh(Hess-Hess_star/(b*b), eigvals_only=True))
        assert comparison_floor > -mp.mpf('1e-50')
        # Differentiate the complete true loss and complete trace norm,
        # using finite differences only as an independent numerical replay.
        step = mp.mpf('1e-10')
        J = Js[0]
        rp, rm = rho0+step*t*e*J, rho0-step*t*e*J
        plus = scaled_loss(rp, fn(rp, mp.log), logsigma, P, logP, Q)/(t*t*e*e)
        minus = scaled_loss(rm, fn(rm, mp.log), logsigma, P, logP, Q)/(t*t*e*e)
        fd_loss = (plus-minus)/(2*step)
        fd_norm = (norm1(R0+step*J)**2-norm1(R0-step*J)**2)/(12*step)
        assert abs(fd_loss-gL[0]) < mp.mpf('1e-15')
        assert abs(fd_norm-gN[0]) < mp.mpf('1e-15')
        # Exact scalar divided-log formula for the only nonzero slope.
        scalar_sum = mp.mpf(0)
        for d in (-1, 1):
            X = mp.matrix([[t*t*(mp.mpf('.5')+q*e*d), k*t*s/2], [k*t*s/2, s*s/2]])
            lam = mp.eighe(X, eigvals_only=True)
            scalar_sum += d*k*t*s/2*dlog(lam[0], lam[1])
        source_slope_D = 2*scalar_sum/(t*e)
        source_slope_D_full = mp.re(tr(block(zero, D, zero)*logs0))/(t*e)
        assert abs(source_slope_D-source_slope_D_full) < mp.mpf('1e-60')
        assert max(abs(gL[i]) for i in range(1, 6)) < mp.mpf('1e-60')
        score = norm1(rho-Y)**2/loss
        row = {'label': label, 'mode': mode, 't': ts, 'e': es, 'k': ks, 'precision_digits': dps,
               'score': number(score), 'true_scaled_loss': number(loss/(t*t*e*e)),
               'F': number(F), 'F0_over_predicted_margin': number(baseline_F/expected_F0),
               'source_slope_D': number(source_slope_D), 'target_slope_D': number(-8*k),
               'trace_norm_squared_slope_D': number(gN[0]*mp.sqrt(2)),
               'cancellation_norm_over_t_plus_e': number(hs(gF)/(t+e)),
               'hessian_min_over_log': number(hmin/ell),
               'resolvent_comparison_min': number(comparison_floor),
               'Z_HS': number(hs(Z)), 'min_source_eigenvalue': number(min(spectra_rho)),
               'min_reference_eigenvalue': number(min(spectra_sigma)),
               'finite_difference_loss_error': number(abs(fd_loss-gL[0])),
               'finite_difference_norm_error': number(abs(fd_norm-gN[0]))}
        print('PHYSICAL PASS', label, mode, 'score', number(score, 16),
              'F0/margin', number(baseline_F/expected_F0, 10),
              'Hmin/log', number(hmin/ell, 10), flush=True)
        return row


def provenance():
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    sources = []
    for repo, pin, filename in [
        ('/Users/macstudio/omega/trureturing', '9421942dbd5dc6c552c260985ac3447ff267ed5b',
         'D5/S3/Quantum/Recovery/ReferencePetzChannel.lean'),
        ('/Users/macstudio/omega/trureturing-source-theories', '79d29999d346bd10620123527cfc1f872f3936d2',
         'docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IV.md')]:
        data = subprocess.check_output(['git', '-C', repo, 'show', pin+':'+filename], env=env)
        sources.append({'repository': repo, 'pin': pin, 'file': filename,
                        'sha256': hashlib.sha256(data).hexdigest(), 'read_method': 'pinned git show; lazy fetch disabled'})
    for file in [HERE.parent/'petz-variable-coherence-no-excess-20261205/proof.txt',
                 HERE.parent/'petz-strict-physical-direction-20261205/proof.txt']:
        sources.append({'file': str(file), 'sha256': hashlib.sha256(file.read_bytes()).hexdigest()})
    return sources


def main():
    symbolic_checks()
    mp.mp.dps = 60
    rows = []
    for label, t, e in [
        ('comparable', '.02', '.02'),
        ('t_smaller', '.0001', '.01'),
        ('e_smaller', '.01', '.0001'),
        ('t_extremely_smaller', '1e-12', '.003'),
        ('e_extremely_smaller', '.003', '1e-12'),
    ]:
        for mode in ('baseline', 'newton', 'inverse_log', 'bounded_complex'):
            rows.append(physical_case(t, e, '.6', label, mode))
    for k in ('.2', '.9'):
        for mode in ('baseline', 'newton', 'bounded_complex'):
            rows.append(physical_case('.002', '.003', k, 'other_fixed_k', mode))
    result = {'status': 'PASS', 'exact_identity_count': len(EXACT), 'exact_identities': EXACT,
              'physical_case_count': len(rows), 'physical_cases': rows,
              'numerical_scope': 'Exploratory arbitrary-precision corroboration; not outward-rounded certificates.',
              'python': sys.version, 'sympy': S.__version__, 'mpmath': mp.__version__, 'sources': provenance()}
    (HERE/'check-results.json').write_text(json.dumps(result, indent=2)+'\n')
    print('ALL CHECKS PASS;', len(EXACT), 'exact identities;', len(rows), 'full finite-state cases', flush=True)


if __name__ == '__main__':
    main()
