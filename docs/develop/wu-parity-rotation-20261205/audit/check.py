"""Independent algebra/replay of the literal signed cold orbit; no Lean or Git writes."""
from pathlib import Path
import hashlib
import json
import os
import subprocess

import sympy as sp
import mpmath as mp

HERE = Path(__file__).resolve().parent
MAIN = Path('/Users/macstudio/omega/trureturing')
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
MAIN_PIN = '9421942dbd5dc6c552c260985ac3447ff267ed5b'
THEORY_PIN = '79d29999d346bd10620123527cfc1f872f3936d2'
TD = 'docs/develop/theory/ContextualSpacetimeQuantum/'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def bind_sources():
    groups = [(MAIN, MAIN_PIN, [
        'D5/S3/Quantum/Semigroups/WuParityOrbit.lean',
        'D5/S3/Quantum/Semigroups/WuParityCoherence.lean',
        'D5/S3/Quantum/Semigroups/WuAlignedRealPowerOrbit.lean',
        'D5/S3/Quantum/Semigroups/WuCubicConditionalTensorization.lean',
        'D5/S3/Quantum/Matrix/SpectralPower.lean',
    ]), (THEORY, THEORY_PIN, [
        TD + 'WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md',
        TD + 'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md',
        TD + 'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md',
    ])]
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    records = []
    for repo, pin, paths in groups:
        head = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD'], env=env).decode().strip()
        assert head == pin, (repo, head)
        for rel in paths:
            obj = subprocess.check_output(['git', '-C', str(repo), 'show', pin + ':' + rel], env=env)
            disk = (repo / rel).read_bytes()
            assert obj == disk, rel
            records.append(dict(path=str(repo / rel), pin=pin, sha256=sha(disk)))
    for rel in [
        '../wu-phase-complete-orbit-20261205/wu-discord-frontier-20261205/one-corner-real-signed-orbit.txt',
        '../next-wu-conditional-power-ancilla-obstruction-20261203/audit/wu-v1-Arakiv2_copy.tex',
        '../wu-phase-complete-orbit-20261205/all-rank-two-audit/wu-v1-equations.txt',
    ]:
        path = (HERE / rel).resolve()
        records.append(dict(path=str(path), pin=None, sha256=sha(path.read_bytes())))
    return records


def xmat(diag, k, ell):
    a, b, c, d = diag
    return sp.Matrix([[a, 0, 0, k], [0, b, ell, 0],
                      [0, sp.conjugate(ell), c, 0], [sp.conjugate(k), 0, 0, d]])


e = sp.Matrix([[0, 1], [0, 0]])
Z = sp.diag(1, -1)
I2 = sp.eye(2)
J = sp.kronecker_product(Z, e)
JW = sp.kronecker_product(e, I2)
P = sp.kronecker_product(Z, Z)


def zero_matrix(M):
    return all(sp.expand(x) == 0 for x in M)


def symbolic_identity():
    ar, br, cr, dr, as_, bs, cs, ds = sp.symbols('ar br cr dr as bs cs ds', real=True)
    kr, ki, lr, li, ks, ksi, ls, lsi = sp.symbols('kr ki lr li ks ksi ls lsi', real=True)
    R = xmat([ar, br, cr, dr], kr + sp.I*ki, lr + sp.I*li)
    S = xmat([as_, bs, cs, ds], ks + sp.I*ksi, ls + sp.I*lsi)
    xr, xi, yr, yi, zr, zi = sp.symbols('xr xi yr yi zr zi', real=True)
    x, y, z = xr + sp.I*xi, yr + sp.I*yi, zr + sp.I*zi
    K = x*P + y*J + z*J.H
    B = sp.trace(R*J*S*J.H)
    C = sp.trace(R*J.H*S*J)
    H = sp.trace(R*J*S*J)
    rhs = x*sp.conjugate(x)*sp.trace(R*S) + y*sp.conjugate(y)*B + z*sp.conjugate(z)*C
    rhs += y*sp.conjugate(z)*H + z*sp.conjugate(y)*sp.conjugate(H)
    assert sp.expand(sp.trace(R*K*S*K.H) - rhs) == 0
    hcorner = -(sp.conjugate(kr + sp.I*ki)*(ls + sp.I*lsi)
                + (lr + sp.I*li)*sp.conjugate(ks + sp.I*ksi))
    assert sp.expand(H - hcorner) == 0
    assert sp.expand(H - sp.trace(S*J*R*J)) == 0
    assert zero_matrix(P*R - R*P)
    return {'mixed_trace_identity': True, 'corner_cross_trace': True, 'cross_trace_symmetry': True}


def rotation(c, s, phase):
    return sp.Matrix([[c, phase*s], [-sp.conjugate(phase)*s, c]])


def parity_frame(phase_even, phase_odd):
    U = sp.eye(4)
    for inds, c, s, phase in [([0, 3], sp.Rational(3, 5), sp.Rational(4, 5), phase_even),
                              ([1, 2], sp.Rational(5, 13), sp.Rational(12, 13), phase_odd)]:
        V = rotation(c, s, phase)
        for i in range(2):
            for j in range(2):
                U[inds[i], inds[j]] = V[i, j]
    assert zero_matrix(U.H*U - sp.eye(4))
    return U


def exact_p2():
    roots = [[1, 2, 3, 4], [0, 1, 2, 3], [0, 0, 2, 3], [0, 0, 0, 2],
             [1, 1, 2, 2], [1, 1, 1, 1]]
    phases = [(sp.I, sp.I), ((3 + 4*sp.I)/5, (5 + 12*sp.I)/13)]
    Os = [rotation(sp.Rational(3, 5), sp.Rational(4, 5), z)
          for z in [1, sp.I, (3 + 4*sp.I)/5]]
    count = 0
    max_h = sp.Rational(0)
    for root in roots:
        for pe, po in phases:
            U = parity_frame(pe, po)
            M = U*sp.diag(*root)*U.H
            T = sum(x*x for x in root)
            rho = M*M/T
            B = sp.expand(sp.trace(M*J*M*J.H)/T)
            C = sp.expand(sp.trace(M*J.H*M*J)/T)
            H = sp.expand(sp.trace(M*J*M*J)/T)
            habs = sp.sqrt(sp.expand(H*sp.conjugate(H)))
            assert sp.simplify(1-B-C-2*habs) >= 0
            max_h = max(max_h, habs)
            s0 = rho[0, 0] + rho[2, 2]
            for O in Os:
                W = sp.kronecker_product(I2, O)
                rhoO, MO = W*rho*W.H, W*M*W.H
                X = O.H*e*O
                assert zero_matrix(W.H*J*W - (X[0, 0]*P + X[0, 1]*J + X[1, 0]*J.H))
                v = sp.expand(O[0, 1]*sp.conjugate(O[0, 1]))
                eta = sp.simplify(-X[0, 1]*sp.conjugate(X[1, 0])/(v*(1-v)))
                kappa = sp.expand(1 - 2*sp.re(eta*H))
                predicted = v*(1-v)*kappa + B*(1-v)**2 + C*v*v
                actual = sp.trace(MO*J*MO*J.H)/T
                assert sp.expand(actual - predicted) == 0
                assert sp.expand(rhoO[0, 0] + rhoO[2, 2] - s0 - (1-2*s0)*v) == 0
                for t in [sp.Rational(1), sp.Rational(2), sp.Rational(7)]:
                    gamma = 2/(1+t*t)
                    # At p=2, alpha*beta_c=2(t-1)/(t+1), including t=1.
                    field = 2*(t-1)/(t+1)
                    def energy(R, N, jump, temp):
                        g = 2/(1+temp*temp)
                        return g*(sp.trace(R*(temp*temp*jump*jump.H + jump.H*jump))
                                  - 2*temp*sp.trace(N*jump*N*jump.H)/T)
                    tw = min(t, sp.Rational(3, 2))
                    dw = energy(rhoO, MO, JW, tw) - energy(rho, M, JW, tw)
                    assert sp.expand(dw) == 0
                    diff = energy(rhoO, MO, J, t) - energy(rho, M, J, t) - field*(1-2*s0)*v
                    L = (gamma*(t*t-1)-field)*(1-2*s0)
                    d1 = L - 2*gamma*t*(kappa-2*B)
                    d2 = 2*gamma*t*(kappa-B-C)
                    assert sp.expand(diff - d1*v - d2*v*v) == 0
                    count += 1
    # A rank-two state saturating the stronger curvature inequality, with both corners.
    rho = xmat([sp.Rational(1, 4)]*4, sp.Rational(1, 4), sp.Rational(1, 4))
    assert rho*rho == rho/2
    assert sp.trace(rho*J*rho*J.H)*2 == sp.Rational(1, 4)
    assert sp.trace(rho*J*rho*J)*2 == -sp.Rational(1, 4)
    assert zero_matrix(rho*(J-J.H) - (J-J.H)*rho)
    # B=C=1/4, H=-1/4, so at beta=0 the optimal phase has d1=-d2,
    # while the opposite phase has zero curvature. Every p>1 uses these same traces.
    return {'literal_signed_deficit_difference_cases': count, 'ranks': [1, 2, 3, 4],
            'exact_cross_trace_nonzero_seen': bool(max_h > 0),
            'rank_two_curvature_equality_fixture': True}


def mp_matrix(S):
    return mp.matrix([[mp.mpc(str(sp.re(S[i, j]).evalf(90)), str(sp.im(S[i, j]).evalf(90)))
                       for j in range(S.cols)] for i in range(S.rows)])


def numerical_real_p():
    mp.mp.dps = 80
    Jm, Jwm = mp_matrix(J), mp_matrix(JW)
    def tr(M):
        return sum(M[i, i] for i in range(M.rows))
    def coefficient(p, beta):
        if beta == 0:
            return mp.mpf('0.5')
        pp = p/(p-1)
        return p*pp*mp.sinh(beta/(2*p))*mp.sinh(beta/(2*pp))/(beta*mp.sinh(beta/2))
    def coldO(v, phi):
        c, s = mp.sqrt(1-v), mp.sqrt(v)
        z = mp.exp(1j*phi)
        return mp.matrix([[c, z*s], [-mp.conj(z)*s, c]])
    def tensorO(O):
        W = mp.zeros(4)
        for warm in range(2):
            for i in range(2):
                for j in range(2):
                    W[2*warm+i, 2*warm+j] = O[i, j]
        return W
    spectra = [[1, 2, 5, 11], [0, 1, 3, 7], [0, 0, 2, 5], [0, 0, 0, 1], [1, 1, 1, 1]]
    exponents = [mp.mpf(9)/8, mp.sqrt(2), mp.mpf(2), mp.pi, mp.mpf(7)]
    caps = [(0, 0), (0, 2), (1, 3), (10, 30)]
    U = mp_matrix(parity_frame((3+4*sp.I)/5, (5+12*sp.I)/13))
    maxerr = mp.mpf(0)
    cases, optima = 0, 0
    nontrivial_minima = 0
    for spec in spectra:
        vals = [mp.mpf(x)/sum(spec) for x in spec]
        rho = U*mp.diag(vals)*U.H
        ent = sum(x*mp.log(x) for x in vals if x)
        s0 = mp.re(rho[0, 0] + rho[2, 2])
        for p in exponents:
            r = 1/p
            R = U*mp.diag([x**r for x in vals])*U.H
            S = U*mp.diag([x**(1-r) for x in vals])*U.H
            B, C = mp.re(tr(R*Jm*S*Jm.H)), mp.re(tr(R*Jm.H*S*Jm))
            H = tr(R*Jm*S*Jm)
            h = abs(H)
            assert 1-B-C-2*h >= -mp.mpf('1e-75')
            for bw, bc in caps:
                bw, bc = mp.mpf(bw), mp.mpf(bc)
                alpha = coefficient(p, bc)
                t = mp.exp(bc/p)
                gamma = p*p/(p-1)/(2*(1+t**p))
                G = gamma*(t**(p-1)+t)
                def deficit(W):
                    Q, A, V = W*rho*W.H, W*R*W.H, W*S*W.H
                    E = 0
                    for jump, beta in [(Jwm, bw), (Jm, bc)]:
                        tj = mp.exp(beta/p)
                        gj = p*p/(p-1)/(2*(1+tj**p))
                        E += gj*(tr(Q*(tj**p*jump*jump.H+jump.H*jump))
                                 - tj**(p-1)*tr(V*jump*A*jump.H)
                                 - tj*tr(A*jump*V*jump.H))
                    logD = mp.diag([-(mp.log(1+mp.exp(bw))+mp.log(1+mp.exp(bc)))
                                    + bw*(i//2)+bc*(i%2) for i in range(4)])
                    return mp.re(E-alpha*(ent-tr(Q*logD)))
                D0 = deficit(mp.eye(4))
                L = (gamma*(t**p-1)-alpha*bc)*(1-2*s0)
                kp = 1+2*h
                d1 = L - gamma*(t**(p-1)*(kp-2*C)+t*(kp-2*B))
                d2 = G*(kp-B-C)
                if d2 > mp.mpf('1e-70'):
                    vstar = max(mp.mpf(0), min(mp.mpf(1), -d1/(2*d2)))
                    nontrivial_minima += int(0 < vstar < 1)
                else:
                    assert abs(d1) < mp.mpf('1e-70')
                    vstar = mp.mpf(0)
                minimum = D0+d1*vstar+d2*vstar*vstar
                phi = (mp.pi-mp.arg(H))/2 if h > mp.mpf('1e-70') else mp.mpf(0)
                got = deficit(tensorO(coldO(vstar, phi)))
                maxerr = max(maxerr, abs(got-minimum))
                assert abs(got-minimum) < mp.mpf('1e-70')
                optima += 1
                for v, ph in [(mp.mpf(0), 0), (mp.mpf(1), 1), (mp.mpf(1)/5, mp.mpf(2)/7),
                              (mp.mpf(1)/2, mp.mpf(5)/9), (mp.mpf(4)/5, 2)]:
                    O = coldO(v, ph)
                    eta = mp.exp(2j*ph)
                    kappa = 1-2*mp.re(eta*H)
                    l1 = L-gamma*(t**(p-1)*(kappa-2*C)+t*(kappa-2*B))
                    l2 = G*(kappa-B-C)
                    actual = deficit(tensorO(O))
                    expected = D0+l1*v+l2*v*v
                    maxerr = max(maxerr, abs(actual-expected))
                    assert abs(actual-expected) < mp.mpf('1e-70')
                    assert actual >= minimum-mp.mpf('1e-70')
                    cases += 1
    return dict(diagnostic_only=True, decimal_precision=80, orbit_identity_cases=cases,
                attained_minima=optima, strict_interior_minima=nontrivial_minima,
                maximum_absolute_error=mp.nstr(maxerr, 8), exponents=['9/8', 'sqrt(2)', '2', 'pi', '7'],
                temperature_pairs=[[0, 0], [0, 2], [1, 3], [10, 30]], ranks=[1, 2, 3, 4])


if __name__ == '__main__':
    result = dict(status='PASS', sources=bind_sources(), symbolic=symbolic_identity(),
                  exact_p2=exact_p2(), real_p_diagnostics=numerical_real_p())
    print(json.dumps(result, indent=2))
