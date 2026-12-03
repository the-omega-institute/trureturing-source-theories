#!/usr/bin/env python3
"""Finite corroboration of proof.txt; not a continuum or Lean certificate."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import factorial
import json
import sys
import numpy as np
import mpmath as mp

assert sys.version_info >= (3, 12)
r, a, b = F(1, 75), F(24, 25), F(79, 75)
L = 1 + 2*r
C0 = F(1, 3) + r*r/(6*L*L)
Z = (1-C0)**2*F(11, 5) + C0*C0*F(20, 3)
lam_star = r**4*a**3/(81*b*Z)
rho_star = a**9/(9*b)
assert b/a < F(9, 8) and F(9, 8)**4 < 2
assert 0 < lam_star < 1 and 0 < rho_star < 1

def profile_words(profile):
    l0, l1, l2 = profile
    out = []
    for first in range(l0+1):
        last = l0-first
        out.append(tuple([0] + [0]*first + [1] + [1]*l1
                         + [2] + [2]*l2 + [0] + [0]*last))
    assert all(len(x) == 8 for x in out)
    return out

fu = [profile_words(tuple(4 if j == i else 0 for j in range(3)))
      for i in range(3)]
fv = [profile_words(tuple(2 if j in ij else 0 for j in range(3)))
      for ij in [(0, 1), (0, 2), (1, 2)]]
assert list(map(len, fu)) == [5, 1, 1]
assert list(map(len, fv)) == [3, 3, 1]
uco = {x: F(1, len(c)) for c in fu for x in c}
vco = {x: F(2, len(c)) for c in fv for x in c}
assert set(uco).isdisjoint(vco)
assert sum(x*x for x in uco.values()) == F(11, 5)
assert sum(x*x for x in vco.values()) == F(20, 3)
zco = {x: (1-C0)*y for x, y in uco.items()}
zco.update({x: -C0*y for x, y in vco.items()})
assert len(zco) == 14 and sum(x*x for x in zco.values()) == Z

e = np.array([2., -1., -1.])/np.sqrt(6.)
f = np.array([0., -1., 1.])/np.sqrt(2.)
P = np.ones((3, 3))/3
Q = np.eye(3)-P

def matrix(phi, sigma, delta):
    u = e*np.cos(phi) + sigma*f*np.sin(phi)
    v = -e*np.sin(phi) + sigma*f*np.cos(phi)
    return P + float(r)*Q + float(r)*(np.outer(u, v)+delta*np.outer(v, u))

def paths(ell, dest, src):
    return [(src, *mid, dest) for mid in product(range(3), repeat=ell-1)]

def vector(M, words, stationary=True):
    out = np.array([np.sqrt(np.prod([M[x[j+1], x[j]]
                                    for j in range(len(x)-1)])) for x in words])
    return out/np.sqrt(3) if stationary else out

bridge_words = paths(7, 0, 0)
bridge_index = {x: j for j, x in enumerate(bridge_words)}
zeta = np.zeros(len(bridge_words))
for x, c in zco.items():
    zeta[bridge_index[x]] = float(c)
assert abs(zeta@zeta-float(Z)) < 1e-14
finite_dark = 0
mark_checks = 0
for sigma, phi, delta in product([-1, 1], [0., .23, .89, 1.51], [0., .2, .7, 1.]):
    M = matrix(phi, sigma, delta)
    assert np.max(abs(M.sum(axis=0)-1)) < 1e-14
    assert np.max(abs(M.sum(axis=1)-1)) < 1e-14
    assert M.min() >= float(a)/3-1e-14 and M.max() <= float(b)/3+1e-14
    mass = np.linalg.matrix_power(M, 7)[0, 0]
    w = vector(M, bridge_words, False)/np.sqrt(mass)
    back = M[1, 0]*M[2, 1]*M[0, 2]
    formula = float(r*r)*((1+delta)**2-1)/6*np.sqrt(back/mass)
    assert abs(zeta@w-formula) < 7e-16
    proj = zeta*(zeta@w)/float(Z)
    good_amp = w-(1-np.sqrt(1-1/64))*proj
    click = (zeta@w)**2/(64*float(Z))
    assert abs(good_amp@good_amp+click-1) < 2e-14
    assert np.min(good_amp/w) >= 7/8
    if delta == 0:
        assert abs(zeta@w) < 7e-16
        lam = float(r**4)*back/(9*mass*float(Z))
        assert lam >= float(lam_star)*(1-1e-12)
    finite_dark += 1
    A = matrix(phi+.16, -sigma, 0.)
    H = A**.25*M**.75
    H7, H9 = np.linalg.matrix_power(H, 7), np.linalg.matrix_power(H, 9)
    for dest, src in product(range(3), repeat=2):
        pm = H[0, src]*H7[0, 0]*H[dest, 0]/H9[dest, src]
        assert pm >= float(rho_star)*(1-1e-12)
        mark_checks += 1

# High precision tests of the real-tilt expansion; ordinary double precision
# cannot resolve the small polynomial witness's O(h^2) affinity increment.
mp.mp.dps = 75
def mpf(x):
    return mp.mpf(x.numerator)/x.denominator
me = [mp.mpf(2)/mp.sqrt(6), -1/mp.sqrt(6), -1/mp.sqrt(6)]
mf = [mp.mpf(0), -1/mp.sqrt(2), 1/mp.sqrt(2)]
mz = [mpf(zco.get(x, F(0))) for x in bridge_words]

def mmatrix(phi, sigma, delta):
    u = [me[i]*mp.cos(phi)+sigma*mf[i]*mp.sin(phi) for i in range(3)]
    v = [-me[i]*mp.sin(phi)+sigma*mf[i]*mp.cos(phi) for i in range(3)]
    return mp.matrix([[mp.mpf(1)/3+mpf(r)*((1 if i == j else 0)-mp.mpf(1)/3)
                       +mpf(r)*(u[i]*v[j]+delta*v[i]*u[j])
                       for j in range(3)] for i in range(3)])

def mbridge(M):
    mass = (M**7)[0, 0]
    return [mp.sqrt(mp.fprod(M[x[j+1], x[j]] for j in range(7))/mass)
            for x in bridge_words]

tilt_tests = []
for sigma, phi, kappa in [(-1, '.21', '.4'), (1, '.79', '-.7'), (1, '1.34', '0')]:
    phi, kap = mp.mpf(phi), mp.mpf(kappa)
    A = mmatrix(phi, sigma, 0)
    w = mbridge(A)
    lam = mpf(r)**4*A[1, 0]*A[2, 1]*A[0, 2]/(9*(A**7)[0, 0]*mpf(Z))
    s = mp.mpf(1)/4
    target = lam*(1-s)*(1-2*s)/64
    errors = []
    for h in [mp.mpf('0.0001'), mp.mpf('0.00005')]:
        N = mmatrix(phi+kap*h, sigma, h)
        wn = mbridge(N)
        ov = mp.fsum(mz[i]*wn[i] for i in range(len(wn)))/mpf(Z)
        good = [wn[i]-(1-mp.sqrt(mp.mpf(63)/64))*mz[i]*ov for i in range(len(wn))]
        fe = mp.fsum(w[i]**(2*s)*wn[i]**(2*(1-s)) for i in range(len(w)))
        fj = mp.fsum(w[i]**(2*s)*good[i]**(2*(1-s)) for i in range(len(w)))
        coeff = (1-fj/fe)/(h*h)
        err = abs(coeff/target-1)
        assert err < mp.mpf('.002'), (sigma, phi, kappa, h, err)
        errors.append(float(err))
    assert errors[1] < errors[0]
    tilt_tests.append({'orientation': sigma, 'phi': float(phi),
                       's': .25, 'coefficient': str(target),
                       'relative_errors': errors})

# Actual finite singleton/endpoint mixture matrices, without normalizing a
# favorable sector. Test the exact K, real PGM, and comparison with an effect.
frames0 = [(0.1, 1, .3), (.8, -1, .7)]
frames1 = [(.3, 1, .4), (1.2, -1, .6)]
spectral_cases = []
for n, ell in [(1, 2), (2, 2), (1, 3), (2, 3), (1, 4)]:
    M0 = [(matrix(phi, sig, 0), wt) for phi, sig, wt in frames0]
    M1 = [(matrix(phi, sig, .7), wt) for phi, sig, wt in frames1]
    types = []
    for record in combinations_with_replacement(range(9), n):
        k = np.array([record.count(i) for i in range(9)])
        coef = factorial(n)
        for c in k:
            coef //= factorial(int(c))
        types.append((k, coef))
    totalA = totalB = kt = ea = eb = bayes = edge_sum = 0.
    qvalues = (1e-6, 1e-3, .1, 1.)
    floors = np.zeros(len(qvalues))
    tails = np.zeros(len(qvalues))
    sectors = 0
    for dest, src in product(range(3), repeat=2):
        words = paths(ell, dest, src)
        vs0 = [vector(M, words) for M, wt in M0]
        vs1 = [vector(M, words) for M, wt in M1]
        for k, coef in types:
            def mix(Ms, vs):
                return sum(wt*coef*np.prod((M.reshape(9)/3)**k)*np.outer(v, v)
                           for (M, wt), v in zip(Ms, vs))
            A, B = mix(M0, vs0), mix(M1, vs1)
            la, ua = np.linalg.eigh(A)
            lb, ub = np.linalg.eigh(B)
            la = np.maximum(la, 0)
            lb = np.maximum(lb, 0)
            ov = (ua.T@ub)**2
            den = la[:, None]+lb[None, :]
            weight = np.divide(la[:, None]*lb[None, :], den,
                               out=np.zeros_like(den), where=den>0)
            kval = np.sum(weight*ov)
            numerator = la[:, None]*lb[None, :]*ov
            for qi, q in enumerate(qvalues):
                floors[qi] += np.sum(numerator*q*q/(den+q)**2)
                tails[qi] += np.sum(numerator[den<=q])
            lc, uc = np.linalg.eigh(A+B)
            invroot = (uc*np.where(lc>1e-16, 1/np.sqrt(np.maximum(lc, 1e-300)), 0))@uc.T
            D = invroot@A@invroot
            errA = np.trace(A@(np.eye(A.shape[0])-D))
            errB = np.trace(B@D)
            ebayes = (np.trace(A+B)-np.sum(abs(np.linalg.eigvalsh(A-B))))/4
            classical_sum = np.minimum(np.diag(A), np.diag(B)).sum()
            tol = 1e-10
            assert kval <= classical_sum+tol
            assert kval/2 <= ebayes+tol
            assert errA <= 4*kval+tol and errB <= 4*kval+tol
            assert errA >= -tol and errB >= -tol
            totalA += np.trace(A); totalB += np.trace(B)
            kt += kval; ea += errA; eb += errB
            bayes += ebayes; edge_sum += classical_sum
            sectors += 1
    assert abs(totalA-1)<1e-12 and abs(totalB-1)<1e-12
    assert all(floors[i] <= q*kt/4+1e-12 for i, q in enumerate(qvalues))
    assert all(tails[i] <= q*kt+1e-12 for i, q in enumerate(qvalues))
    spectral_cases.append({'n': n, 'ell': ell, 'actual_sectors': sectors,
                           'TrA': totalA, 'TrB': totalB, 'K': kt,
                           'PGM_errors': [ea, eb], 'Bayes_error': bayes,
                           'edge_error_sum': edge_sum,
                           'common_actual_floors_checked': list(qvalues)})


be_upper = r*r/(8*a)
safe_d = F(1, 36)*rho_star*F(1, 64)*lam_star/2
safe_u = min(F(1, 4), safe_d/(8*be_upper))
safe_eps = safe_d*safe_u/4
out = {'status': 'PASS', 'python': sys.version.split()[0],
       'exact': {'C0': str(C0), 'Z': str(Z), 'lambda_star': str(lam_star),
                 'rho_star': str(rho_star),
                 'theta_half_safe_epsilon': str(safe_eps),
                 'theta_half_safe_epsilon_decimal': float(safe_eps)},
       'physical_witness_cases': finite_dark, 'actual_tilt_mark_checks': mark_checks,
       'high_precision_tilt': tilt_tests, 'actual_mixture_spectral_cases': spectral_cases,
       'limitations': 'Finite corroboration only; continuum and asymptotic claims use proof.txt.'}
print(json.dumps(out, indent=2))
