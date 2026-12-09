#!/usr/bin/env python3
"""Direct finite-state replay; no Lean, repository writes, or fitted losses.

All norms are unhalved; all logarithms are natural.  The analytic proof is
proof.txt.  High precision checks corroborate, and do not certify, limits.
"""
import json
import mpmath as m

m.mp.dps = 100
I = m.eye(2)
X = m.matrix([[0, 1], [1, 0]])


def tensor(a, b):
    return m.matrix([[a[i//b.rows, j//b.cols]*b[i%b.rows, j%b.cols]
                      for j in range(a.cols*b.cols)]
                     for i in range(a.rows*b.rows)])


def tr(a):
    return sum(a[i, i] for i in range(a.rows))


def fun(a, f):
    ev, u = m.eigh((a+a.H)/2)
    return u*m.diag([f(z) for z in ev])*u.H


def root(a):
    return fun(a, lambda z: m.sqrt(max(z, 0)))


def invroot(a):
    return fun(a, lambda z: 1/m.sqrt(z))


def entropy_term(a):
    ev = m.eigh((a+a.H)/2, eigvals_only=True)
    return sum(z*m.log(z) for z in ev if z > m.mpf('1e-90'))


def relative(a, b):
    return m.re(entropy_term(a)-tr(a*fun(b, m.log)))


def norm1(a):
    return sum(abs(z) for z in m.eigh((a+a.H)/2, eigvals_only=True))


def law(n):
    raw = [m.mpf(2*j-n+1) for j in range(n)]
    scale = m.sqrt(sum(z*z for z in raw)/n)
    return [z/scale for z in raw], [m.mpf(1)/n]*n


def fmt(x):
    return m.nstr(x, 27)


def finite(n, c, b, theta, eps, z=0):
    xs, ws = law(n)
    mu = sum(w*m.cos(theta*x) for w, x in zip(ws, xs))
    r = 1-2*c*theta**2
    AX = m.matrix([[1-b, z], [m.conj(z), b]])
    H = m.matrix([[1, 1], [1, -1]])/m.sqrt(2)
    A = H*AX*H
    B = (I+r*X)/2
    P = m.matrix([[A[0,0], mu*A[0,1]], [mu*A[1,0], A[1,1]]])
    Q = (I+r*mu*X)/2
    L = invroot(Q)*P*invroot(Q)
    ac, bc = m.zeros(4), m.zeros(4)
    e = m.mpf(0)
    d_joint = m.mpf(0)
    margin_source = m.inf
    margin_reference = m.inf
    for x, w in zip(xs, ws):
        V = m.diag([1, m.exp(1j*theta*x)])
        aj, bj = V*A*V.H, V*B*V.H
        yj = root(bj)*L*root(bj)
        e += w*norm1(aj-yj)
        d_joint += w*relative(aj, bj)
        v = m.matrix([m.sqrt(1-eps**2*x*x), eps*x])
        omega = v*v.H
        ac += w*tensor(aj, omega)
        bc += w*tensor(bj, omega)
        margin_source = min(margin_source, min(m.eigh(aj, eigvals_only=True)))
        margin_reference = min(margin_reference, min(m.eigh(bj, eigvals_only=True)))
    yc = root(bc)*tensor(L, I)*root(bc)
    loss = d_joint-relative(P, Q)
    lossc = relative(ac, bc)-relative(P, Q)
    ec = norm1(ac-yc)
    d = c+m.mpf(1)/4
    d0 = b*m.log(d/c)
    e0 = m.mpf(0)
    for x,w in zip(xs,ws):
        Kx = m.matrix([[1, 1j*x/(2*m.sqrt(d))], [0,m.sqrt(c/d)]])
        e0 += w*norm1(AX-Kx*AX*Kx.H)
    aeps = sum(w*x*x*m.sqrt(1-eps**2*x*x) for x, w in zip(xs, ws))
    m4 = sum(w*x**4 for x, w in zip(xs, ws))
    o0, o1 = 1-eps**2, eps**2
    s0 = c*o0+(1-eps**2*m4-aeps**2)/4
    s1 = c*o1+eps**2*(m4-aeps**2/o0)/4
    removed0 = b*(o0*m.log(s0/o0)+o1*m.log(s1/o1)-m.log(c))
    M = 1j*m.matrix([[0, eps*aeps/m.sqrt(o0)], [aeps, 0]])/2
    S = m.diag([s0, s1])
    O = m.diag([o0, o1])
    E = m.zeros(4)
    cross = z*O-z*root(O)*root(S)/m.sqrt(d)-b*M*root(S)/d
    blocks = [[-(z*root(O)*M.H+m.conj(z)*M*root(O))/m.sqrt(d)-b*M*M.H/d, cross],
              [cross.H, b*(O-S/d)]]
    for u in range(2):
        for v in range(2):
            for i in range(2):
                for j in range(2):
                    E[2*u+i, 2*v+j] = blocks[u][v][i,j]
    eceps = norm1(E)
    J = m.matrix([[1,0], [0,0], [0,1], [0,0]])
    K = m.matrix([[1,0], [0,1j/(2*m.sqrt(d))], [0,m.sqrt(c/d)], [0,0]])
    ec0 = norm1(J*AX*J.H-K*AX*K.H)
    assert ec0+m.mpf('1e-80') >= e0
    assert ec0**2/d0 < 4
    assert loss > 0 and lossc > 0 and lossc <= loss+m.mpf('1e-70')
    assert margin_source > 0 and margin_reference > 0
    assert abs(tr(ac)-1) < m.mpf('1e-80') and abs(tr(bc)-1) < m.mpf('1e-80')
    # These are replay tolerances, not proof of asymptotic inequalities.
    if theta <= m.mpf('1e-8'):
        assert abs((loss-lossc)-removed0) < m.mpf('1e-9')
        assert abs(ec-eceps) < m.mpf('1e-5')
    return {k: fmt(v) for k, v in {
        'n': n, 'c': c, 'b': b, 'theta': theta, 'epsilon': eps,
        'source_coherence_real_in_X_basis': m.re(z),
        'source_coherence_imag_in_X_basis': m.im(z),
        'minimum_source_eigenvalue': margin_source,
        'minimum_reference_eigenvalue': margin_reference,
        'actual_loss': loss, 'compressed_actual_loss': lossc,
        'removed_loss': loss-lossc, 'removed_loss_theta_limit': removed0,
        'original_residual': e, 'compressed_recomputed_residual': ec,
        'original_score': e*e/loss, 'compressed_score': ec*ec/lossc,
        'original_loss_limit': d0, 'original_residual_limit': e0,
        'compressed_residual_theta_limit': eceps,
        'compressed_residual_double_limit': ec0,
        'compressed_score_double_limit': ec0*ec0/d0,
        'retained_reference_low_eigenvalue': (1-r*mu)/2,
        'retained_source_low_eigenvalue': min(m.eigh(P, eigvals_only=True)),
    }.items()}


def main():
    cases = []
    for eps in ['0.2', '0.05', '0.01', '0.002']:
        cases.append(finite(5, m.mpf('0.25'), m.mpf('0.5'), m.mpf('1e-10'), m.mpf(eps)))
    for n in [2, 9]:
        cases.append(finite(n, m.mpf('0.25'), m.mpf('0.9'), m.mpf('1e-8'), m.mpf('0.01')))
    for th in ['1e-4', '1e-7', '1e-10']:
        theta = m.mpf(th)
        cases.append(finite(5, m.mpf('0.25'), 1-theta**2, theta, m.mpf('0.01')))
    b = m.mpf('.3')
    for phase in [m.mpf(0), m.mpf('.7')]:
        z = m.mpf('.95')*m.sqrt(b*(1-b))*m.exp(1j*phase)
        cases.append(finite(5, m.mpf('.25'), b, m.mpf('1e-10'), m.mpf('.002'), z))
    theta=m.mpf('1e-8')
    b=m.mpf('.3')+m.mpf('.2')*theta**2
    z=(1-theta**2)*m.sqrt(m.mpf('.21'))
    cases.append(finite(5,m.mpf('.25'),b,theta,m.mpf('.002'),z))
    print(json.dumps({'precision_digits': m.mp.dps,
                      'status': 'direct finite physical replay passed',
                      'scope': 'Numerical corroboration, not interval or formal certification.',
                      'cases': cases}, indent=2))


if __name__ == '__main__':
    main()
