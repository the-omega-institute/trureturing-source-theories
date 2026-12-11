#!/usr/bin/env python3
"""Bounded exact replay for proof.txt; no floating-point acceptance.

Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
     python3 -B replay.py > replay-output.json

The analytic continuum proof is in proof.txt. Fifteen spectral fixtures
and three frames each support identities, signs, and literal physical
normalization. This program performs no search or enumeration of frames.
"""
import os
for _name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
              "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_name] = "1"

import hashlib
import json
import math
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sympy as S

Q, I = S.Rational, S.eye(4)
checks, fixtures = [], []


def equal(label, lhs, rhs=0):
    value = lhs-rhs
    entries = list(value) if isinstance(value, S.MatrixBase) else [value]
    assert all(S.cancel(a) == 0 for a in entries), label
    checks.append(label)


def positive(label, value):
    assert value.is_Rational and value > 0, (label, value)
    checks.append(label)


def nonnegative(label, value):
    assert value.is_Rational and value >= 0, (label, value)
    checks.append(label)


def mul(a, b):
    vals = [a[i]*b[j] for i in (0, 1) for j in (0, 1)]
    return min(vals), max(vals)


def div(a, b):
    assert b[0] > 0
    return mul(a, (1/b[1], 1/b[0]))


@lru_cache(None)
def log_iv(value):
    """Rational enclosure; explicit complete atanh tail after range reduction."""
    value = F(value)
    assert value > 0
    if value < 1:
        lo, hi = log_iv(1/value)
        return -hi, -lo
    shift = 0
    while value >= 2:
        value /= 2
        shift += 1

    def small(t):
        z, n = (t-1)/(t+1), 128
        lower = 2*sum((z**(2*j+1)/F(2*j+1) for j in range(n)), F(0))
        tail = 2*z**(2*n+1)/(F(2*n+1)*(1-z*z))
        return lower, lower+tail
    lo, hi = small(value)
    a, b = small(F(2))
    return lo+shift*a, hi+shift*b


def sqrt_iv(value):
    value = F(value)
    assert value >= 0
    a, b = math.isqrt(value.numerator), math.isqrt(value.denominator)
    if a*a == value.numerator and b*b == value.denominator:
        return F(a, b), F(a, b)
    scale = 2**96
    lower = math.isqrt(value.numerator*scale*scale//value.denominator)
    return F(lower, scale), F(lower+1, scale)


la, lb, lc, ld = S.symbols('log_k log_S log_TD_over_T log_warm_norm')
variables = (la, lb, lc, ld)


def enclose(expression, intervals):
    lo, hi = F(0), F(0)
    for powers, coeff in S.Poly(S.expand(expression), *variables).terms():
        term = (F(coeff), F(coeff))
        for power, interval in zip(powers, intervals):
            for _ in range(power):
                term = mul(term, interval)
        lo += term[0]
        hi += term[1]
    return lo, hi


def rigor_positive(label, expression, intervals):
    lo, hi = enclose(expression, intervals)
    assert lo > 0, label
    checks.append(label)


Jw, Jc = S.zeros(4), S.zeros(4)
Jw[1, 0] = Jw[3, 2] = 1
Jc[2, 0], Jc[3, 1] = -1, 1
wick = S.diag(-1, 1, 1, 1)


def generator(X, M, N):
    result = S.zeros(4)
    for J, odds in ((Jw, M), (Jc, N)):
        def K(V):
            A = V.H*V
            return (A*X+X*A)/2-V.H*X*V
        result += (2*K(J)+2*odds*K(J.H))/(1+odds)
    return result


M0, N0 = S.symbols('M N', positive=True)
words = [[I, Jw.H, Jw, Jw*Jw.H-I/(1+M0)],
         [I, Jc.H, Jc, Jc*Jc.H-I/(1+N0)]]
degree = [0, 1, 1, 2]
for a in range(4):
    for b in range(4):
        word = words[0][a]*words[1][b]
        equal('symbolic original signed-Wick degree %d,%d' % (a, b),
              wick*generator(wick*word*wick, M0, N0)*wick,
              (degree[a]+degree[b])*word)
equal('original generator unitality', generator(I, M0, N0), S.zeros(4))
for J in (Jw, Jc):
    equal('CAR', J.H*J+J*J.H, I)
    equal('nilpotency', J*J, S.zeros(4))
equal('literal signed cross CAR', Jw*Jc+Jc*Jw, S.zeros(4))
equal('literal signed adjoint cross CAR', Jw.H*Jc+Jc*Jw.H, S.zeros(4))

# Exact arbitrary-real-power identity, treating k^(q-1) independently.
k0, kp0, A0, B0, gam, V0, lam, lamp = S.symbols(
    'k kp Ac Bc gamma V lambda lambda_qminus1', positive=True)
P0 = k0*kp0
t0 = A0/V0-gam*lamp-gam*lam+B0
fk0 = A0*P0/V0-gam*lamp*kp0-gam*lam*k0+B0
nu0 = A0/V0-gam*lamp*k0-gam*lam*kp0+B0*P0
equal('new shifted cold matching at arbitrary real powers',
      (nu0-P0*t0)-k0*(t0-fk0),
      (k0-1)*(A0/V0*(P0-1)+gam*lam*(kp0-k0)))

Cstar = 2**20
positive('two-sided warm reserve rational constant',
         Q(467, 3072)-Q(50, Cstar)-Q(540, Cstar**2)-Q(1, 8))
equal('exact cold error absorption margin',
      Q(1, 128)-Q(720000, Cstar**2)-Q(7200, Cstar),
      Q(8120839, 8589934592))
positive('strict cold error absorption margin',
         Q(1, 128)-Q(720000, Cstar**2)-Q(7200, Cstar))
positive('retained cold scalar payment', Q(1, 24)-Q(1, 128)-Q(1, 32))
positive('new geometry constant 8 sqrt(6) below 20, squared', S.Integer(400-384))

# New geometry's elementary matrix inequality: max eigenvalue is three.
mat = S.Matrix([[2, 1, 1], [1, 1, 0], [1, 0, 1]])
equal('two-amplitude perturbation eigenvalues',
      mat.charpoly().as_expr(),
      mat.charpoly().gen*(mat.charpoly().gen-1)*(mat.charpoly().gen-3))

# Independently check scalar entropy differentiation and conjugacy.
q0, u0, v0 = S.symbols('q u v', positive=True)
entropy = v0**q0/(1+v0**q0)*S.log(v0**q0/u0**q0)+S.log((1+u0**q0)/(1+v0**q0))
assert S.simplify(S.diff(entropy, v0)-q0**2*v0**(q0-1)*S.log(v0/u0)/(1+v0**q0)**2) == 0
checks.append('genuine binary entropy derivative on both sides')
mi, mj, Hphys, a0 = S.symbols('mi mj H a', positive=True)
cell = Hphys*mi+mj-Hphys**(1-a0)*mi**(1-a0)*mj**a0-Hphys**a0*mi**a0*mj**(1-a0)
equal('arbitrary input masses, fixed physical odds, conjugate identity', cell.subs(a0, 1-a0), cell)


def sum_cells(a, b):
    return sum(a[i, j]*b[i, j] for i in range(4) for j in range(4))


vector = S.Matrix([1, 2*S.I, 2-S.I, 1+S.I])
Ucomplex = I-2*vector*vector.H/(vector.H*vector)[0]
equal('dense complex Householder unitary', Ucomplex.H*Ucomplex, I)
assert all(a != 0 for a in Ucomplex)
assert any(S.im(a) != 0 for a in Ucomplex)

# Four independent corners plus reference for three real exponents.
# Perfect-square inputs keep noninteger powers exactly rational.
cases = [(Q(2), Q(2), 22, 15),
         (Q(3), Q(3, 2), 40, 32),
         (Q(5, 2), Q(36, 25), 48, 24)]
for q, r, power, cold_angle_power in cases:
    R, M = r**power, r**q
    N, delta = R**q, r-1
    assert M <= 4 and R >= Cstar*q/delta
    refroots = S.Matrix([r, 1, r/R, 1/R])
    refmass = refroots.applyfunc(lambda a: a**q)
    TD = sum(refmass)
    D = S.diag(*refmass)/TD
    fc = (R-1)*(R**(q-1)-1)/(N-1)
    fw, a_logr = fc/power, fc/(q*power)
    lr = log_iv(r)
    if q == Q(5, 2):
        ks = [(Q(6, 5)-Q(1, 2**20))**2,
              (Q(6, 5)+Q(1, 2**20))**2]
        Ss = [R*(1-Q(1, 2**18))**2, R*(1+Q(1, 2**18))**2]
    else:
        ks = [r-delta**2/(1024*q), r+delta**2/(1024*q)]
        Ss = [R*(1-Q(1, 1024*q)), R*(1+Q(1, 1024*q))]
    inputs = [(r, R)]+[(kk, ss) for kk in ks for ss in Ss]
    angle = Q(1, 2**cold_angle_power)
    cosine, sine = (1-angle**2)/(1+angle**2), 2*angle/(1+angle**2)
    Ucold = S.Matrix([[cosine, 0, S.I*sine, 0],
                     [0, cosine, 0, S.I*sine],
                     [S.I*sine, 0, cosine, 0],
                     [0, S.I*sine, 0, cosine]])
    equal('near-sharp complex cold rotation unitary', Ucold.H*Ucold, I)
    frames = [('identity', I), ('dense_complex', Ucomplex), ('near_sharp_cold', Ucold)]
    for kk, ss in inputs:
        assert abs(kk-r) <= delta**2/(1024*q)
        eps = ss/R-1
        assert abs(eps) <= 1/(1024*q)
        P, V = kk**q, ss**q
        roots = S.Matrix([kk, 1, kk/ss, 1/ss])
        mass = roots.applyfunc(lambda a: a**q)
        assert all(a.is_Rational for a in mass)
        T = sum(mass)
        rho0 = S.diag(*mass)/T
        H0 = q*P/(1+P)*(la-1)-q/(1+V)*(lb-power)+lc
        Hw = q*P/(1+P)*(la-1)+ld
        Hc = H0-Hw
        sub = {}
        if kk == r:
            sub.update({la: S.Integer(1), ld: S.Integer(0)})
        if ss == R:
            sub[lb] = S.Integer(power)
        if kk == r and ss == R:
            sub[lc] = S.Integer(0)
        H0, Hw, Hc = [a.subs(sub) for a in (H0, Hw, Hc)]
        intervals = [div(log_iv(kk), lr), div(log_iv(ss), lr),
                     div(log_iv(TD/T), lr),
                     div(log_iv((M+1)/(P+1)), lr)]
        for n, symbol in enumerate(variables):
            if symbol in sub:
                intervals[n] = (F(sub[symbol]), F(sub[symbol]))

        def energy(u, a, b):
            return S.cancel((u*a-b)*((u*a)**(q-1)-b**(q-1))/(1+u**q))

        ew, ec = energy(r, 1, kk)/(1+P), energy(R, 1, ss)/(1+V)
        phi0 = T*(ew+ec-a_logr*H0)
        if kk != r:
            assert mul(enclose(Hw, intervals), lr)[0] > 0
            # e>=H/(2q), with natural logarithm rather than normalized log.
            hhi = mul(enclose(Hw, intervals), lr)[1]
            assert F(ew)-hhi/F(2*q) > 0
            checks.append('two-sided warm binary entropy-energy estimate')
        if ss != R:
            assert mul(enclose(Hc, intervals), lr)[0] > 0
            hhi = mul(enclose(Hc, intervals), lr)[1]
            assert F(ec)-hhi/F(2*q) > 0
            rigor_positive('cold exact diagonal charge lower bound',
                           T*(ec-a_logr*Hc)-q*eps**2/(24*N), intervals)
            checks.append('two-sided cold binary entropy-energy estimate')

        costs = []
        for u, f in ((r, fw), (R, fc)):
            G = S.Matrix(4, 4, lambda i, j: energy(u, roots[i], roots[j])-f*mass[i])
            ys = [G[i, i]/2 for i in range(4)]
            Rc = S.Matrix(4, 4, lambda i, j: G[i, j]-ys[i]-ys[j])
            costs.append((G, Rc, ys))
        Gw, Rw, yw = costs[0]
        Gc, Rc, yc = costs[1]
        A, p, t = -Rw[1, 0], -Rc[1, 0], Rc[3, 1]
        hbar, nubar = -Rc[2, 1]+t, Rc[3, 0]-P*t
        mu, kap = nubar-kk*hbar, 9*kk/(kk-1)
        d4, d5 = A-p-kap*hbar, (A-p)/V
        positive('new shifted cold matching residual', mu)
        positive('new shifted cold negative multiplier', hbar)
        positive('new two-sided warm reserve', d4-delta**2/8)
        positive('new low-mass warm reserve', d5-delta**2/(8*V))
        equal('cold t anchor weights', Rc[2, 0], P*t)
        equal('warm lower block scaling', Rw[3, 2], -A/V)
        equal('cold lower block scaling', Rc[3, 2], -p/V)
        assert S.sign(t) == S.sign(eps)
        nonnegative('uniform t magnitude bound', 5*q*abs(eps)/N-abs(t))
        positive('cold forward 02 lower bound', Rc[0, 2]-P/(4*R))
        positive('cold forward 03 lower bound', Rc[0, 3]-P/(4*R))
        if eps != 0:
            tau = max(t, 0)*(P+1)
            err = (1600/delta**2+8*R)*tau**2
            positive('rigorous new cold error absorption', q*eps**2/(128*N)-err)
        SW, SC = Rw.copy(), Rc.copy()
        SW[1, 0] = SW[3, 2] = 0
        for i, j in [(1, 0), (2, 0), (2, 1), (3, 1), (3, 2)]:
            SC[i, j] = 0
        SC[3, 0] = mu
        assert all(a >= 0 for a in SW) and all(a >= 0 for a in SC)
        checks.append('all 32 new residual matrix entries nonnegative')
        K = fw*(1+1/V)+fc*(P+1)/V-T*a_logr*H0
        equal('full centered constant incl. two-input entropy',
              K+sum(yw)+sum(yc), phi0+A*(1+1/V)-t*(P+1))

        for frame, U in frames:
            rho = U*S.diag(*mass)*U.H/T
            W = (U.H*Jw*U).applyfunc(lambda a: S.expand(a*S.conjugate(a)))
            Cold = (U.H*Jc*U).applyfunc(lambda a: S.expand(a*S.conjugate(a)))
            assert all(0 <= W[i, j]+Cold[i, j] <= 1 for i in range(4) for j in range(4))
            for mat in (W, Cold):
                for i in range(4):
                    equal('physical CAR balance', sum(mat[i, j]+mat[j, i] for j in range(4)), 1)
            uu, vv = 1-W[1, 0], 1-W[3, 2]
            Z = Cold[0, 2]+Cold[0, 3]
            Qphys = P*(Cold[2, 0]+Cold[3, 0])+Cold[2, 1]+Cold[3, 1]
            nonnegative('physical cold column capacity', P+1-Qphys)
            nonnegative('physical adaptive complex polar row', kap*uu-Cold[2, 1]+kk*Cold[3, 0])
            zlo, ulo = sqrt_iv(Z)[0], sqrt_iv(uu)[0]
            assert F(P+1-Qphys) <= F(P+1)*(2*zlo+20*ulo)
            checks.append('new all-complex cold loss bound, rigorous square roots')

            lin = S.diag(q*la, 0, q*(la-lb), -q*lb)
            ref_lin = S.diag(q, 0, q*(1-power), -q*power)
            ent = (S.trace(rho*(U*lin*U.H-ref_lin))+lc).subs(sub)
            dw = S.trace((rho-rho0)*Jw*Jw.H)
            dc = S.trace((rho-rho0)*Jc*Jc.H)
            equal('literal full matrix-log entropy at variable cold odds',
                  ent, H0+q*(dw+power*dc))
            phi = S.expand(K+sum_cells(Gw, W)+sum_cells(Gc, Cold))
            dual = phi0+sum_cells(SW, W)+sum_cells(SC, Cold)
            dual += p*(1-W[1, 0]-Cold[1, 0])+p/V*(1-W[3, 2]-Cold[3, 2])
            dual += hbar*(kap*uu-Cold[2, 1]+kk*Cold[3, 0])+d4*uu+d5*vv
            dual += t*(Qphys-(P+1))
            equal('entire new two-factor physical identity', phi, dual)

            for exponent in sorted(set([q, q/(q-1)])):
                G0 = S.diag(*[a**(1/(2*exponent)) for a in refmass])
                Y0 = U*S.diag(*[a**(1/exponent) for a in mass])*U.H
                Ydual = U*S.diag(*[a**(1-1/exponent) for a in mass])*U.H
                X0 = G0.inv()*Y0*G0.inv()
                actual_energy = S.simplify(S.trace(Ydual*G0*generator(X0, M, N)*G0)/(2*T))
                equal('literal original signed trace at exponent '+str(exponent),
                      actual_energy-a_logr*ent, phi/T)

            lower = T*Hw/(3*q)+q*eps**2/(32*N)
            lower += delta**2*uu/16+delta**2*vv/(8*V)+Z/(8*R)+mu*Cold[3, 0]
            if kk == r and ss == R and frame == 'identity':
                equal('actual Gibbs equality', phi)
                equal('zero theorem lower bound', lower)
            else:
                rigor_positive('rigorous literal deficit exceeds new theorem bound', phi-lower, intervals)
            fixtures.append({'q':str(q),'actual_s':sorted(set([str(q),str(q/(q-1))])),
                             'r':str(r),'R_equals_r_power':power,
                             'warm_direction':int(S.sign(kk-r)),
                             'cold_direction':int(S.sign(eps)),
                             'frame':frame,'S_equals_R':ss==R})

root = Path(__file__).resolve().parent
print(json.dumps({'status':'PASS','exact_checks':len(checks),
                  'spectral_fixtures':15,'frame_fixtures':len(fixtures),
                  'symbolic_original_signed_Wick_words':16,
                  'floating_point_inequality_acceptance':False,
                  'numeric_thread_limit':1,
                  'proof_sha256':hashlib.sha256((root/'proof.txt').read_bytes()).hexdigest(),
                  'fixtures':fixtures},indent=2))
