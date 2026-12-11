#!/usr/bin/env python3
"""Independent finite checks for the recentering audit. Run with python3 -B.

No author program is imported or executed. Numerical checks are diagnostics,
not a verification of an exponentially long experiment or a policy supremum.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import os
import subprocess

import mpmath as mp

ROOT = Path('/Users/macstudio/omega/trureturing-source-theories')
BASE = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/dec11-original-frontiers/continuation-dec12')
PIN = 'd5ef7edc52fdf894dd1efe387d4a63070d76acb4'
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')


def provenance():
    expected = {
        'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md': '7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91',
        'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md': 'df9e3fb7050fac41433a7abbc84d46b85479667bd889ff5868060f914b5f3d64',
        'replay/rotor-growing-depth-26/author/proof.txt': '18db6a562c685eb36974d65e34199a16fe6e262f4e86b31d65c918289f590293',
    }
    expected['replay/rotor-growing-depth-26/audit/review.txt'] = '5ac0a48c2b8f52b2de8a6c0791f9b9ca06d8f73224526d0c48d94730093d89f6'
    expected['replay/rotor-growing-depth-26/inputs/fixed-depth-proof.txt'] = '73519f15a6b727f9b4e4efadb094a1dc5adce39ebfd50cbac33f159471f1c52a'
    actual = {}
    for name, wanted in expected.items():
        data = subprocess.check_output(['git', 'cat-file', 'blob', PIN + ':' + name], cwd=ROOT, env=ENV)
        digest = hashlib.sha256(data).hexdigest()
        assert digest == wanted, name
        actual[name] = digest
    for name, wanted in {
        'rotor-finite-row-recenter/proof.txt': '472f0974672bbf05cb099e2f0e0f2c243057a178aadb1c8a84725edac6a08311',
        'rotor-centered-full-feedback-audit/audit.txt': '67dcf215543e569d55bbae7b76bec23dddc023e0a249e909069e2a242cddbfc5',
    }.items():
        digest = hashlib.sha256((BASE / name).read_bytes()).hexdigest()
        assert digest == wanted, name
        actual[name] = digest
    return actual


def mul_ring(z, q):
    a, b = z
    c, d = q
    return a*c + 2*b*d, a*d + b*c


def basis(j):
    # (-L)^(-j)=(1-sqrt(2))^j, and n-mL=(n-m)-m sqrt(2).
    z = (1, 0)
    for _ in range(j):
        z = mul_ring(z, (1, -1))
    z1 = mul_ring(z, (-1, 1))
    return [(-b, a-b) for a, b in (z, z1)]


def integer_and_detuning():
    mp.mp.dps = 100
    L = 1 + mp.sqrt(2)
    Delta = 2 * mp.sqrt(2)
    ln2 = mp.log(2)
    kap = Delta**2 * ln2 / (4*mp.pi**2 * L)
    eta = mp.exp(-L**2*ln2)
    star = mp.findroot(lambda t: 2*mp.sin(t)+4*eta*L*mp.sin(L*t), (mp.mpf('3.22'), mp.mpf('3.24')))
    curvature = 2*mp.cos(star)+4*eta*L**2*mp.cos(L*star)
    bp = 4*(ln2/L*mp.sin(star)+(mp.sin(star)+star*mp.cos(star))/(2*L**2)
            -2*ln2*eta*mp.sin(L*star)-eta/L**3*(mp.sin(L*star)+L*star*mp.cos(L*star)))
    cdet = -bp**2/(2*curvature)
    assert curvature < -mp.mpf('1.57') and bp < 0 and cdet > 0
    rows = []
    for j in range(1, 21):
        f0, f1 = basis(j)
        determinant = f0[0]*f1[1]-f1[0]*f0[1]
        assert abs(determinant) == 1
        eps = (-1)**j * L**(-2*j)
        pairs = []
        for k, (m, n) in zip((0, -1), (f0, f1)):
            atten = mp.exp(-4*mp.pi**2*kap*L**(-2*j)*m*n)
            phase = Delta/L * abs(n)*L**(-j)
            ac = (mp.mpf('0.5')*mp.exp(2*ln2/L*eps+ln2/L**2*eps**2) if k == 0
                  else eta*mp.exp(-2*ln2/L*eps+ln2/L**4*eps**2))
            pc = 1+eps/L**2 if k == 0 else L*(1-eps/L**4)
            assert abs(atten-ac) < mp.mpf('1e-90')
            assert abs(phase-pc) < mp.mpf('1e-90')
            pairs.append((atten, phase))
        if j in (4, 5, 8, 9, 12):
            def rate(t):
                return sum(2*(1+a*a-2*a*mp.cos(p*t)) for a, p in pairs)
            opt = mp.findroot(lambda t: sum(4*a*p*mp.sin(p*t) for a, p in pairs), (mp.mpf('3.20'), mp.mpf('3.26')))
            scaled = (rate(opt)-rate(star))/eps**2
            assert abs(scaled-cdet) < mp.mpf('0.01')
            rows.append({'j': j, 'rate_deficit_over_eps_squared': mp.nstr(scaled, 22)})
    return {'integer_bases_checked': 20, 'theta_star': mp.nstr(star, 25),
            'I_second': mp.nstr(curvature, 25), 'beta_prime': mp.nstr(bp, 25),
            'C_det': mp.nstr(cdet, 25), 'detuning': rows}


def laurent_mul(p, q):
    r = {}
    for (i, j), x in p.items():
        for (k, l), y in q.items():
            ix = (i+k, j+l)
            r[ix] = r.get(ix, F(0)) + x*y
    return {ix: x for ix, x in r.items() if x}


def series_mul(p, q, n):
    ans = [{} for _ in range(n+1)]
    for i, pi in enumerate(p):
        for j, qj in enumerate(q[:n+1-i]):
            for ix, x in laurent_mul(pi, qj).items():
                ans[i+j][ix] = ans[i+j].get(ix, F(0)) + x
    return ans


def binomial_series(nonconstant, power, n):
    ans = [{(0, 0): F(1)}] + [{} for _ in range(n)]
    term = [{(0, 0): F(1)}] + [{} for _ in range(n)]
    coeff = F(1)
    for k in range(1, n+1):
        term = series_mul(term, nonconstant, n)
        coeff *= (power-k+1)/k
        for i, pi in enumerate(term):
            for ix, x in pi.items():
                ans[i][ix] = ans[i].get(ix, F(0)) + coeff*x
    return ans


def rational_fourier_algebra():
    # Arbitrary rational coefficients on the actual square shell supports.
    # These test universal cancellation algebra, not physical parameter values.
    n = 6
    z0, z1 = [{} for _ in range(n+1)], [{} for _ in range(n+1)]
    for i in range(-2, 3):
        for j in range(-2, 3):
            r = i*i+j*j
            if r not in (1, 2, 4, 5):
                continue
            z0[r][i, j] = F(1)
            z1[r][i, j] = F(1, (2 if i else 3)**r) if r != 2 else (F(1, 7) if i*j > 0 else F(2, 5))
    unit_difference = {ix: z1[1][ix]-z0[1][ix] for ix in z0[1]}
    p = {(0, 0): F(1)}
    moments = {}
    for k in range(1, 7):
        p = laurent_mul(p, unit_difference)
        moments[k] = p.get((0, 0), F(0))
    assert moments[1] == moments[3] == moments[5] == 0
    I = moments[2]
    cases = []
    for s in (F(-2), F(-1), F(-1, 2), F(0), F(1, 3), F(1, 2), F(1), F(2)):
        p = binomial_series(z0, F(1, 2)-s, n)
        q = binomial_series(z1, F(1, 2)+s, n)
        h = series_mul(p, q, n)
        a = [hi.get((0, 0), F(0)) for hi in h]
        assert a[0] == 1 and a[1] == a[3] == a[5] == 0
        assert a[2] == I*(s*s-F(1, 4))/2
        if abs(s) == F(1, 2):
            assert all(x == 0 for x in a[1:])
        cases.append({'mgf_argument': str(s), 'A2': str(a[2]), 'A4': str(a[4])})
    return {'odd_Haar_moments_zero': [1, 3, 5], 'variance': str(I),
            'fractional_power_cases': cases,
            'scope': 'Exact rational shell algebra; no author code and no physical-channel replacement.'}


def physical_mass_diagnostics():
    # Actual j=2 coefficients, not a rescaled test amplitude. A 16x16
    # quadrature and squared-length <=4 truncation give diagnostic values.
    # The audit supplies the infinite-series estimates independently.
    mp.mp.dps = 350
    L = 1+mp.sqrt(2)
    Delta = 2*mp.sqrt(2)
    kap = Delta**2*mp.log(2)/(4*mp.pi**2*L)
    A = mp.exp(-8*mp.sqrt(2)*mp.pi**2)
    w = A*A
    (m0, n0), (m1, n1) = basis(2)
    f = []
    for a in range(-2, 3):
        for b in range(-2, 3):
            r = a*a+b*b
            if not 0 < r <= 4:
                continue
            m, n = a*m0+b*m1, a*n0+b*n1
            f.append((a, b, A**r, mp.exp(-4*mp.pi**2*kap*L**(-4)*m*n), Delta/L*n/L**2))
    N = 16
    roots = [mp.exp(2j*mp.pi*k/N) for k in range(N)]
    table = []
    for u in range(N):
        for v in range(N):
            chars = [roots[(a*u+b*v) % N] for a, b, *_ in f]
            reset = 1+sum(row[2]*ch for row, ch in zip(f, chars))
            table.append((mp.re(reset), chars))
    pairs = [(row[3], abs(row[4])) for row in f if (row[0], row[1]) in ((1, 0), (0, 1))]
    def rate(t, order=0):
        if order == 0:
            return sum(2*(1+e*e-2*e*mp.cos(p*t)) for e, p in pairs)
        if order == 1:
            return sum(4*e*p*mp.sin(p*t) for e, p in pairs)
        return sum(4*e*p*p*mp.cos(p*t) for e, p in pairs)
    def evaluate(t):
        coef = [a*e*mp.exp(-1j*p*t) for _, _, a, e, p in f]
        derivative = [-1j*row[4]*c for row, c in zip(f, coef)]
        second = [-row[4]**2*c for row, c in zip(f, coef)]
        defects, d1, d2 = [], [], []
        for reset, chars in table:
            continued = mp.re(1+sum(c*ch for c, ch in zip(coef, chars)))
            diff = continued-reset
            p1 = mp.re(sum(c*ch for c, ch in zip(derivative, chars)))
            p2 = mp.re(sum(c*ch for c, ch in zip(second, chars)))
            s0, s1 = mp.sqrt(reset), mp.sqrt(continued)
            defects.append(diff**2/(2*(s0+s1)**2))
            stable_ratio = -diff/(s1*(s0+s1))
            d1.append(stable_ratio*p1/2)
            d2.append(stable_ratio*p2/2-s0*p1*p1/(4*s1**3))
        return tuple(mp.fsum(x)/(N*N) for x in (defects, d1, d2))
    opt = mp.findroot(lambda t: rate(t, 1), (mp.mpf('3.0'), mp.mpf('3.25')))
    rows = []
    for t in (mp.mpf(0), opt, mp.mpf('3.27')):
        defect, d1, d2 = evaluate(t)
        residuals = ((-defect+w*rate(t)/8)/w**2,
                     (d1+w*rate(t, 1)/8)/w**2,
                     (d2+w*rate(t, 2)/8)/w**2)
        assert all(abs(r) < 10000 for r in residuals)
        rows.append({'theta': mp.nstr(t, 22), 'mass_C2_residuals_over_w2': [mp.nstr(x, 18) for x in residuals]})
    defect, d1, d2 = evaluate(opt)
    shift = -d1/d2
    assert abs(shift/w) < 100
    newdefect, newd1, _ = evaluate(opt+shift)
    improvement = (newdefect-defect)/w**3
    assert improvement > 0 and abs(newd1) < abs(d1)*mp.mpf('1e-40')
    return {'physical_j': 2, 'A': mp.nstr(A, 18), 'torus_grid': [N, N],
            'retained_squared_lengths': [1, 2, 4], 'cases': rows,
            'Newton_shift_over_w': mp.nstr(shift/w, 22),
            'mass_improvement_over_w3': mp.nstr(improvement, 22),
            'scope': 'High precision finite Fourier/quadrature diagnostics, not a certified exact argmin or full physical-horizon simulation.'}


def edgeworth_normalization():
    mp.mp.dps = 70
    U, I, c = mp.mpf('0.7'), mp.mpf('4.3'), mp.mpf('-0.2')
    V = U*I
    R = lambda v: mp.erfc(mp.sqrt(v/8))/2
    G = lambda v: 2*mp.exp(v/8)*R(v)
    coefficient = U*mp.exp(-V/8)/2*(-c*G(V)/8+c*mp.diff(G, V))
    assert abs(coefficient-U*c*mp.diff(R, V)) < mp.mpf('1e-65')
    rows = []
    for w in map(mp.mpf, ('0.01', '0.001', '0.0001')):
        residual = (R(V+U*c*w)-R(V)-w*coefficient)/w**2
        assert abs(residual) < 1
        rows.append({'w': str(w), 'risk_remainder_over_w2': mp.nstr(residual, 20)})
    for w in (F(1, 10), F(1, 1000)):
        for z in (F(0), w/2, F(1, 3)):
            assert z*z-w*z == (z-w/2)**2-w*w/4
    return {'Gaussian_exact_normalization': True, 'square_completion': True, 'diagnostics': rows}


if __name__ == '__main__':
    result = {'PASS': True, 'theory_pin': PIN, 'input_sha256': provenance(),
              'integer_detuning': integer_and_detuning(),
              'exact_shell_algebra': rational_fourier_algebra(),
              'physical_mass': physical_mass_diagnostics(),
              'risk_correction': edgeworth_normalization(),
              'limitations': ['Finite diagnostics do not prove the uniform Morse/Fourier estimates; audit.txt gives the analytic derivation.',
                              'No policy supremum, full-row experiment, feedback-tail vanishing, or local full-feedback density limit is computed.',
                              'No repository mutation, Lean, external post, Pro query, or delegation.']}
    print(json.dumps(result, indent=2, sort_keys=True))
