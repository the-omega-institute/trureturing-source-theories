"""Independent high-precision trace replay; no supplied replay code is imported."""
from pathlib import Path
import hashlib
import json
import random
import subprocess

import mpmath as mp
import sympy as sp

mp.mp.dps = 100
ROOT = Path(__file__).resolve().parent
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '45d1468f4aeb1ae131b21011f2fe0ca6d4030d6b'
assert subprocess.check_output(['git', '-C', str(THEORY), 'rev-parse', 'HEAD'], text=True).strip() == PIN
M = mp.mpf
L = mp.log(2)
E = mp.matrix([[0, 1], [0, 0]])
I = mp.eye(2)
Z = mp.diag([1, -1])
errors = {}
counts = {}


def check(name, a, b=0):
    err = abs(a-b)
    errors[name] = max(errors.get(name, M(0)), err)
    counts[name] = counts.get(name, 0) + 1
    assert err < M('1e-85'), (name, mp.nstr(a, 30), mp.nstr(b, 30))


def nonnegative(name, a):
    assert a >= -M('1e-85'), (name, mp.nstr(a, 30))
    counts[name] = counts.get(name, 0) + 1


def tr(a):
    return sum(a[j, j] for j in range(a.rows))


def kron(a, b):
    return mp.matrix([[a[i//b.rows, j//b.cols]*b[i%b.rows, j%b.cols]
                       for j in range(a.cols*b.cols)] for i in range(a.rows*b.rows)])


def entropy(values):
    return -sum(x*mp.log(x) for x in values if x)


def pars(p, beta):
    r, b = 1/p, 1-1/p
    P = 1/(r*b)
    q = mp.exp(-beta)
    gamma = P*q/(2*(1+q))
    field = P*(1-q)/(2*(1+q))
    ag = P*mp.exp(-r*beta)/(2*(1+q))
    tg = P*mp.exp(-b*beta)/(2*(1+q))
    alpha = M('0.5') if not beta else P/(beta*(mp.coth(r*beta/2)+mp.coth(b*beta/2)))
    return dict(r=r, b=b, P=P, gamma=gamma, field=field, ag=ag, tg=tg,
                U=ag+tg, alpha=alpha, logq=mp.log1p(q), beta=beta)


def unitary(v, theta):
    a, c = mp.sqrt(1-v), mp.sqrt(v)
    e = mp.exp(1j*theta)
    return mp.matrix([[a, -c*mp.conj(e)], [c*e, a]])


def power(values, u, exponent):
    return u*mp.diag([x**exponent for x in values])*u.H


def deficit1(values, u, par, alpha):
    rho = power(values, u, 1)
    rb = power(values, u, par['b'])
    rr = power(values, u, par['r'])
    return mp.re(par['gamma'] + (par['field']-alpha*par['beta'])*rho[0, 0]
                 - par['ag']*tr(rb*E*rr*E.H) - par['tg']*tr(rr*E*rb*E.H)
                 + alpha*(entropy(values)-par['logq']))


def four_gaps(p, bw, bc, lam, v, theta):
    pw, pc = pars(p, bw), pars(p, bc)
    alpha = min(pw['alpha'], pc['alpha'])
    o = unitary(v, theta)
    d0 = deficit1([M(1), M(0)], I, pw, alpha)
    d1 = deficit1([M(0), M(1)], I, pw, alpha)
    c0 = deficit1([lam, 1-lam], o, pc, alpha)
    c1 = deficit1([1-lam, lam], o, pc, alpha)
    w0 = deficit1([lam, 1-lam], I, pw, alpha)
    w1 = deficit1([1-lam, lam], I, pw, alpha)
    q0 = deficit1([M(1), M(0)], o, pc, alpha)
    q1 = deficit1([M(0), M(1)], o, pc, alpha)
    return [d0+c0, w0+q0, w1+q1, d1+c1]


# All one-mode formulas are compared with literal directed matrix traces.
for p in map(M, ['1.2', '1.5', '2', '3', '7.3']):
    for bw in map(M, ['0', '0.1', '2', '10', '40']):
        pw = pars(p, bw)
        sg = entropy([mp.exp(-bw)/(1+mp.exp(-bw)), 1/(1+mp.exp(-bw))])
        dd0 = deficit1([M(1), M(0)], I, pw, pw['alpha'])
        dd1 = deficit1([M(0), M(1)], I, pw, pw['alpha'])
        nonnegative('ordered_pure_entropy_bound', mp.sqrt(dd0*dd1)-pw['alpha']*sg)
        check('sharp_midpoint_identity', pw['P']/4-pw['U']/2,
              pw['alpha']*bw*mp.tanh(bw/2)/2)
        for fraction in map(M, ['0', '0.001', '0.5', '1']):
            bc = fraction*bw
            pc = pars(p, bc)
            alpha = pw['alpha']
            for lam in map(M, ['0', '0.13', '0.5', '0.82', '1']):
                h = 2*lam-1
                overlap = lam**pw['r']*(1-lam)**pw['b'] + lam**pw['b']*(1-lam)**pw['r']
                D = lam**pw['b']*(1-lam)**pw['r'] - lam**pw['r']*(1-lam)**pw['b']
                e = L-entropy([lam, 1-lam])
                nonnegative('overlap_bound', 1-overlap-2*h*h/pw['P'])
                nonnegative('entropy_bound', L*h*h-e)
                nonnegative('D_bound', abs(h)-abs(D))
                for v in map(M, ['0', '0.19', '0.5', '0.73', '1']):
                    w = 1-2*v
                    o = unitary(v, M('0.713'))
                    c0 = deficit1([lam, 1-lam], o, pc, alpha)
                    c1 = deficit1([1-lam, lam], o, pc, alpha)
                    phi = pc['P']/4-pc['U']/2-alpha*mp.log(mp.cosh(bc/2))
                    H = pc['field']-alpha*bc
                    mc = phi+pc['U']*(1-overlap)*(1+w*w)/4-alpha*e
                    dc = w*(H*h-(pc['ag']-pc['tg'])*D)/2
                    check('cold_mixed_mean', (c0+c1)/2, mc)
                    check('cold_mixed_half_difference', (c0-c1)/2, dc)
                    cp0 = deficit1([M(1), M(0)], o, pc, alpha)
                    cp1 = deficit1([M(0), M(1)], o, pc, alpha)
                    mP = phi+pc['U']/4-alpha*L+pc['U']*w*w/4
                    check('cold_pure_mean', (cp0+cp1)/2, mP)
                    check('cold_pure_half_difference', (cp0-cp1)/2, H*w/2)
                    shortfall_bound = max(M(0), alpha*mp.log(2*mp.cosh(bc/2))-pc['P']/4+pc['U']/2)
                    shortfall = pc['U']*v*(1-v)-mp.sqrt(cp0*cp1)
                    nonnegative('pure_shortfall_bound', shortfall_bound-shortfall)
                    if v == M('0.5') and shortfall_bound > 0:
                        check('pure_shortfall_midpoint_saturation', shortfall, shortfall_bound)
                    mw0 = deficit1([lam, 1-lam], I, pw, alpha)
                    mw1 = deficit1([1-lam, lam], I, pw, alpha)
                    sw = entropy([mp.exp(-bw)/(1+mp.exp(-bw)), 1/(1+mp.exp(-bw))])
                    mw = alpha*(L-sw)+pw['U']*(1-overlap)/2-alpha*e
                    check('warm_mean', (mw0+mw1)/2, mw)
                    nonnegative('warm_half_difference_bound', pw['U']*abs(h)/2-abs((mw0-mw1)/2))
                    required = pc['U']*overlap*(1-w*w)/4
                    remainder = (-alpha*sw+2*phi+(pc['U']+pw['U'])*(1-overlap)/2
                                 -2*alpha*e+pc['U']*w*w/2)
                    check('near_tracial_exact_cancellation', mc+mP+mw-required, remainder)


# Symbolic checks of the two nontrivial derivative/factorization identities.
y, h, r = sp.symbols('y h r', positive=True)
z = (y-1)/(y+1)
u = (1+y**-2)/4
f = (1-u)*(1-u+2*y*z)-(z+u)**2
factor = (y-1)*(3*y+1)*(y*y+1)/(2*y*(y+1)**2)
assert sp.factor(f-factor) == 0
log_derivative = r/(1+h)-(1-r)/(1-h)
assert sp.factor(sp.diff(log_derivative, h)+log_derivative**2+4*r*(1-r)/(1-h*h)**2) == 0


# Direct original 4x4 signed CAR calculation at general complex physical frames.
Jw, Jc = kron(E, I), kron(Z, E)
random.seed(20261205)
physical_witness = None
attained_error = M(0)
for k in range(90):
    p = M(['1.3', '1.7', '2', '3', '5.2'][k % 5])
    bw = M(['2', '10', '40'][k % 3])
    bc = M(['0', '0.001', '0.1', '1', '9', '20', '39.5', '40', '60'][k % 9])
    lam = M('0.37') if k == 0 else M(str(random.random()))
    v = M('0.41') if k == 0 else M(str(random.random()))
    x, yv = [2*M(str(random.random()))-1 for _ in range(2)]
    th_e, th_o, th_c = [2*mp.pi*M(str(random.random())) for _ in range(3)]
    if k % 2 == 0:
        th_e = th_o = th_c = M(0)  # This realizes the worst signed azimuth.
    ve = mp.matrix([mp.sqrt((1+x)/2), mp.exp(1j*th_e)*mp.sqrt((1-x)/2)])
    vo = mp.matrix([mp.sqrt((1+yv)/2), mp.exp(1j*th_o)*mp.sqrt((1-yv)/2)])
    pe, po = mp.zeros(4), mp.zeros(4)
    for i, ii in enumerate([0, 3]):
        for j, jj in enumerate([0, 3]):
            pe[ii, jj] = ve[i]*mp.conj(ve[j])
    for i, ii in enumerate([1, 2]):
        for j, jj in enumerate([1, 2]):
            po[ii, jj] = vo[i]*mp.conj(vo[j])
    o = unitary(v, th_c)
    u4 = kron(I, o)
    pw, pc = pars(p, bw), pars(p, bc)
    alpha = min(pw['alpha'], pc['alpha'])
    def rho_power(exponent):
        return u4*(lam**exponent*pe+(1-lam)**exponent*po)*u4.H
    rho, rr, rb = rho_power(1), rho_power(pw['r']), rho_power(pw['b'])
    delta = alpha*entropy([lam, 1-lam])
    for par, jump, occupation in [(pw, Jw, rho[0, 0]+rho[1, 1]),
                                  (pc, Jc, rho[0, 0]+rho[2, 2])]:
        delta += (par['gamma']+(par['field']-alpha*par['beta'])*occupation
                  -alpha*par['logq']-par['ag']*tr(rb*jump*rr*jump.H)
                  -par['tg']*tr(rr*jump*rb*jump.H))
    check('physical_deficit_real', mp.im(delta))
    delta = mp.re(delta)
    gaps = four_gaps(p, bw, bc, lam, v, th_c)
    overlap = lam**pw['r']*(1-lam)**pw['b']+lam**pw['b']*(1-lam)**pw['r']
    twoL = pc['U']*overlap*v*(1-v)
    fmin = sum(gaps[i*2+j]*(1+(-1)**i*x)*(1+(-1)**j*yv)/4
               for i in range(2) for j in range(2)) - twoL*mp.sqrt(1-x*x)*mp.sqrt(1-yv*yv)/2
    nonnegative('signed_phase_lower_bound', delta-fmin)
    if k % 2 == 0:
        check('attained_signed_phase', delta, fmin)
    gm_margin = mp.sqrt(gaps[0]*gaps[3])+mp.sqrt(gaps[1]*gaps[2])-twoL
    if bw == 40 or bc >= bw:
        nonnegative('diagnostic_four_gap_sign', gm_margin)
    if k == 0:
        physical_witness = {key: mp.nstr(value, 40) for key, value in
                            dict(p=p, beta_w=bw, beta_c=bc, lam=lam, v=v,
                                 x=x, y=yv, signed_deficit=delta, phase_minimum=fmin,
                                 four_gap_margin=gm_margin).items()}


# Concrete conservative threshold satisfying every sufficient scalar condition,
# including the compact-interval condition. Monotonicity of U supplies its minimum.
p, B, eps = M(3), M(4096), M('0.125')
parB, parE = pars(p, B), pars(p, eps)
P = parB['P']
kappa = min(parB['r'], parB['b'])
A = P/8+P*abs(parB['r']-parB['b'])/4
R = mp.log(8)/kappa
compact_minimum = P/4-parE['U']/2
threshold_margins = {
    'small_cold_U': parE['U']-P/4,
    'small_cold_difference_cost': P/8-(16+64/P)*A*A*eps*eps,
    'alpha_bound_1': 1/(16*L)-parB['alpha'],
    'alpha_bound_2': P/(32*L)-parB['alpha'],
    'warm_U_squared': P/128-parB['U']**2,
    'compact_interval': compact_minimum-parB['alpha']*mp.log(2*mp.cosh(R/2)),
    'middle_tail': 3*P/16-(P/8+P*L/(2*B)),
    'far_tail': P/(4*B)-P*mp.exp(-B/2)/(2*B)-P*mp.exp(-kappa*B/2)/2,
    'near_equality': mp.sqrt(M('0.5')*(M('0.5')+2*mp.exp(B/2)*mp.tanh(B/4)))-3*mp.e/2,
    'range_cover': B-2*R,
}
for key, val in threshold_margins.items():
    assert val > 0, (key, val)

source_paths = [ROOT.parent/'high-spectator-proof.txt', ROOT.parent/'ordered-proof.txt',
                ROOT.parent/'reverse-proof.txt', THEORY/'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md']
result = {
    'pin': PIN,
    'precision_decimal_digits': mp.mp.dps,
    'source_sha256': {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths},
    'check_counts': counts,
    'maximum_identity_errors': {key: mp.nstr(value, 8) for key, value in errors.items()},
    'symbolic_checks': ['ordered entropy factorization residual = 0', 'overlap differential equation residual = 0'],
    'physical_witness': physical_witness,
    'conservative_threshold_witness': {
        'p': '3', 'B': '4096', 'epsilon': '0.125', 'A': mp.nstr(A, 30), 'R': mp.nstr(R, 30),
        'positive_margins': {key: mp.nstr(value, 20) for key, value in threshold_margins.items()},
        'qualification': 'Finite diagnostic checks supplement the analytic audit; they do not certify the universal theorem.'
    },
}
(ROOT/'replay-results.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
