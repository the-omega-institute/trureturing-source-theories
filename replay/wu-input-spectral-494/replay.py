#!/usr/bin/env python3
"""Exact fixtures for proof.txt. Python 3 + SymPy, assertions enabled.

No floating-point value is used to accept an inequality. The continuum
proof is in proof.txt. This script imports no inherited proof code.
"""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
import sympy as S

Q, I = S.Rational, S.eye(4)
checks = []


def eq(label, a, b=0):
    d = a-b
    assert all(S.cancel(t) == 0 for t in
               (list(d) if isinstance(d, S.MatrixBase) else [d])), label
    checks.append(label)


def pos(label, x):
    assert x.is_Rational and x > 0, (label, x)
    checks.append(label)


Jw, Jc = S.zeros(4), S.zeros(4)
Jw[1, 0] = Jw[3, 2] = 1
Jc[2, 0], Jc[3, 1] = -1, 1
wick = S.diag(-1, 1, 1, 1)


def gen(X, odds):
    result = S.zeros(4)
    for J, H in zip((Jw, Jc), odds):
        def K(V):
            A = V.H*V
            return (A*X+X*A)/2-V.H*X*V
        result += (2*K(J)+2*H*K(J.H))/(1+H)
    return result


M, N = S.symbols('M N', positive=True)
words = [[I, Jw.H, Jw, Jw*Jw.H-I/(1+M)],
         [I, Jc.H, Jc, Jc*Jc.H-I/(1+N)]]
degree = [0, 1, 1, 2]
for a in range(4):
    for b in range(4):
        word = words[0][a]*words[1][b]
        eq('original signed-Wick degree %d,%d' % (a, b),
           wick*gen(wick*word*wick, (M, N))*wick,
           (degree[a]+degree[b])*word)
eq('unital original rate', gen(I, (M, N)), S.zeros(4))
for J in (Jw, Jc):
    eq('CAR', J.H*J+J*J.H, I)
    eq('nilpotency', J*J, S.zeros(4))
eq('signed cross CAR', Jw*Jc+Jc*Jw, S.zeros(4))
eq('signed adjoint cross CAR', Jw.H*Jc+Jc*Jw.H, S.zeros(4))

# Exact universal constants and the new input-spectral reserves.
eq('warm reserve', Q(1, 6)-Q(12, 256), Q(23, 192))
eq('warm minus cold', Q(23, 192)-Q(5, 64), Q(1, 24))
pos('first strict reserve', Q(1, 24)-Q(45, 65536)-Q(1, 32))
pos('second strict reserve', Q(1, 24)-Q(1, 32))
pos('scalar entropy reserve', Q(255, 256)**2-Q(1, 2))
pos('warm small-ratio sign', Q(1, 10)-Q(2, 256))

# Verify the real-power cold matching identity with independent symbols.
k, kp, ell, gamma = S.symbols('k kp ell gamma')
h0 = gamma*(k+kp-2)-ell*(k*kp-1)
nu0 = ell+(2*gamma-ell)*k*kp-gamma*(k+kp)
eq('exact input-ratio matching', nu0-k*h0,
   (k-1)*(gamma*(kp-k)+ell*(k*kp-1)))

# Standard-library rational log enclosures, including their full tails.
def log_iv(value):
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
        z = (t-1)/(t+1)
        n = 48
        lower = 2*sum((z**(2*j+1)/F(2*j+1) for j in range(n)), F(0))
        tail = 2*z**(2*n+1)/(F(2*n+1)*(1-z*z))
        return lower, lower+tail
    lo, hi = small(value)
    a, b = small(F(2))
    return lo+shift*a, hi+shift*b


def mul(a, b):
    v = [a[i]*b[j] for i in (0, 1) for j in (0, 1)]
    return min(v), max(v)


def div(a, b):
    assert b[0] > 0
    return mul(a, (1/b[1], 1/b[0]))


z, nlog = S.symbols('log_k_over_log_r log_norm_over_log_r')


def enclose(poly, zi, ni):
    poly = S.Poly(S.expand(poly), z, nlog)
    lo, hi = F(0), F(0)
    for (a, b), coeff in poly.terms():
        term = (F(coeff), F(coeff))
        for _ in range(a):
            term = mul(term, zi)
        for _ in range(b):
            term = mul(term, ni)
        lo += term[0]
        hi += term[1]
    return lo, hi


def sum_cells(A, B):
    return sum(A[i, j]*B[i, j] for i in range(4) for j in range(4))


v = S.Matrix([1, 2*S.I, 2-S.I, 1+S.I])
Ucomplex = I-2*v*v.H/(v.H*v)[0]
eq('dense complex Householder unitary', Ucomplex.H*Ucomplex, I)
assert all(a != 0 for a in Ucomplex)
assert any(S.im(a) != 0 for a in Ucomplex)
permutation = S.zeros(4)
for i, j in enumerate([2, 0, 3, 1]):
    permutation[j, i] = 1
frames = [('identity', I), ('complex', Ucomplex), ('permutation', permutation)]
cases = []

# q=3 includes the exact new spectral endpoint and an interior point.
# Noninteger q uses perfect-power rational roots, so all powers stay exact.
fixtures = [(Q(2), Q(2), 9, [Q(2), Q(2)-Q(1, 512)]),
            (Q(3), Q(3, 2), 20,
             [Q(3, 2), Q(3, 2)-Q(1, 3072), Q(3, 2)-Q(1, 6144)]),
            (Q(5, 2), Q(36, 25), 24,
             [Q(36, 25), (Q(6, 5)-Q(1, 65536))**2])]
for q, r, power, ks in fixtures:
    R, M = r**power, r**q
    N = R**q
    delta = r-1
    assert M <= 4 and R >= 256*q/delta
    ref = S.Matrix([r, 1, r/R, 1/R])
    refmass = ref.applyfunc(lambda t: t**q)
    TD = sum(refmass)
    D = S.diag(*refmass)/TD
    fc = (R-1)*(R**(q-1)-1)/(N-1)
    fw = fc/power
    for kk in ks:
        assert r-delta**2/(256*q) <= kk <= r
        roots = S.Matrix([kk, 1, kk/R, 1/R])
        mass = roots.applyfunc(lambda t: t**q)
        assert all(t.is_Rational for t in mass)
        P, T = kk**q, sum(mass)
        rho0 = S.diag(*mass)/T
        H0 = q*P/(1+P)*(z-1)+nlog  # TRUE entropy / log r.
        sub = {z: 1, nlog: 0} if kk == r else {}
        H0 = H0.subs(sub)

        def energy_cell(u, a, b):
            return S.simplify((u*a-b)*((u*a)**(q-1)-b**(q-1))/(1+u**q))

        costs = []
        for u, f in ((r, fw), (R, fc)):
            G = S.Matrix(4, 4, lambda i, j:
                         energy_cell(u, roots[i], roots[j])-f*mass[i])
            ys = [G[i, i]/2 for i in range(4)]
            centered = S.Matrix(4, 4, lambda i, j: G[i, j]-ys[i]-ys[j])
            costs.append((G, centered, ys))
        Gw, Rw, yw = costs[0]
        Gc, Rc, yc = costs[1]
        A, p, h, nu = -Rw[1, 0], -Rc[1, 0], -Rc[2, 1], Rc[3, 0]
        kap = 9*kk/(kk-1)
        d4, d5 = A-p-kap*h, (A-p)/N
        pos('new uniform warm reserve', A-Q(23, 192)*delta**2)
        pos('new uniform first reserve', d4-delta**2/32)
        pos('new uniform second reserve', d5-delta**2/(32*N))
        pos('new matching margin', nu-kk*h)
        for i in range(4):
            for j in range(4):
                sw = 0 if i == j else -1 if (i, j) in [(1, 0), (3, 2)] else 1
                sc = 0 if i == j or (i, j) in [(2, 0), (3, 1)] else -1 if (i, j) in [(1, 0), (2, 1), (3, 2)] else 1
                assert S.sign(Rw[i, j]) == sw and S.sign(Rc[i, j]) == sc
        checks.append('all 32 centered signs')
        K = fw*(1+1/N)+fc*(P+1)/N-T*fc/(q*power)*H0
        phi0 = (1+1/N)*energy_cell(r, 1, kk)-T*fc/(q*power)*H0
        eq('new exact scalar constant', K+sum(yw)+sum(yc), phi0+A*(1+1/N))
        lr = log_iv(r)
        zi = div(log_iv(kk), lr)
        ni = div(log_iv((M+1)/(P+1)), lr)
        if kk < r:
            # Enclose in actual logarithms: H=H0*log r, alpha/g=fc/(q power log r).
            hv = mul(enclose(H0, zi, ni), lr)
            pv = enclose(phi0, zi, ni)
            assert hv[0] > 0 and pv[0]-F(T/(3*q))*hv[1] > 0
            checks.append('rigorous nonzero spectral entropy payment')
        else:
            eq('reference scalar zero', phi0)

        SW, SC = Rw.copy(), Rc.copy()
        SW[1, 0] = SW[3, 2] = SC[1, 0] = SC[2, 1] = SC[3, 2] = 0
        SC[3, 0] = nu-kk*h
        for label, U in frames:
            rho = U*S.diag(*mass)*U.H/T
            W = (U.H*Jw*U).applyfunc(lambda a: S.expand(a*S.conjugate(a)))
            C = (U.H*Jc*U).applyfunc(lambda a: S.expand(a*S.conjugate(a)))
            lin = S.diag(q*z, 0, q*z-q*power, -q*power)
            lref = S.diag(q, 0, q-q*power, -q*power)
            ent = (S.trace(rho*(U*lin*U.H-lref))+nlog).subs(sub)
            dw = S.trace((rho-rho0)*Jw*Jw.H)
            dc = S.trace((rho-rho0)*Jc*Jc.H)
            eq('literal matrix-log entropy incl. mass', ent, H0+q*(dw+power*dc))
            phi = S.expand(K+sum_cells(Gw, W)+sum_cells(Gc, C))
            dual = phi0+sum_cells(SW, W)+sum_cells(SC, C)
            dual += p*(1-W[1, 0]-C[1, 0])+p/N*(1-W[3, 2]-C[3, 2])
            dual += h*(kap*(1-W[1, 0])-C[2, 1]+kk*C[3, 0])
            dual += d4*(1-W[1, 0])+d5*(1-W[3, 2])
            eq('entire off-reference physical dual', phi, dual)
            for exponent in sorted(set([q, q/(q-1)])):
                # Reference powers use refmass; INPUT powers use mass.
                G0 = S.diag(*[t**(1/(2*exponent)) for t in refmass])
                Y = U*S.diag(*[t**(1/exponent) for t in mass])*U.H
                Ydual = U*S.diag(*[t**(1-1/exponent) for t in mass])*U.H
                X0 = G0.inv()*Y*G0.inv()
                energy = S.simplify(S.trace(Ydual*G0*gen(X0, (M, N))*G0)/(2*T))
                eq('literal original trace energy and full entropy at s='+str(exponent),
                   energy-fc/(q*power)*ent, phi/T)
            if kk == r and label == 'identity':
                eq('actual Gibbs equality', phi)
            else:
                assert enclose(phi, zi, ni)[0] > 0
                checks.append('strict original deficit')
            cases.append(dict(q=str(q), actual_s=[str(q), str(q/(q-1))],
                              r=str(r), R_power=power, k=str(kk), frame=label,
                              off_reference=kk != r))

root = Path(__file__).resolve().parent
print(json.dumps(dict(status='PASS', exact_checks=len(checks),
                     symbolic_signed_Wick_words=16, fixtures=len(cases),
                     off_reference_fixtures=sum(c['off_reference'] for c in cases),
                     literal_matrix_exponent_cases=sum(len(set(c['actual_s'])) for c in cases),
                     proof_sha256=hashlib.sha256((root/'proof.txt').read_bytes()).hexdigest(),
                     cases=cases), indent=2))
