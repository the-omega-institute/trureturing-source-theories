#!/usr/bin/env python3
"""Finite actual-state corroboration and exact algebra checks for proof.txt.

No builds, fitted marginals, fitted losses, or repository writes.
mpmath values are numerical checks, not interval certificates.
"""
import json
import mpmath as m

m.mp.dps = 140
I = m.eye(2)
HAD = m.matrix([[1, 1], [1, -1]]) / m.sqrt(2)


def tr(a):
    return sum(a[j, j] for j in range(a.rows))


def tensor(a, b):
    return m.matrix([[a[i // b.rows, j // b.cols] * b[i % b.rows, j % b.cols]
                      for j in range(a.cols * b.cols)]
                     for i in range(a.rows * b.rows)])


def spec(a):
    return m.eigh((a + a.H) / 2)


def fun(a, f):
    ev, u = spec(a)
    return u * m.diag([f(max(m.mpf(0), z)) for z in ev]) * u.H


def root(a):
    return fun(a, m.sqrt)


def invroot(a):
    return fun(a, lambda z: 1 / m.sqrt(z))


def relative(a, b):
    ea, _ = spec(a)
    return m.re(sum(x * m.log(x) for x in ea if x > 0)
                - tr(a * fun(b, m.log)))


def norm(a):
    return sum(abs(x) for x in spec(a)[0])


def marginal(a, k):
    return m.matrix([[sum(a[k*i+r, k*j+r] for r in range(k))
                      for j in range(2)] for i in range(2)])


def chernoff(a, b):
    ea, ua = spec(a)
    eb, ub = spec(b)
    terms = [(x, y, abs((ua.H * ub)[i, j])**2)
             for i, x in enumerate(ea) for j, y in enumerate(eb)
             if x > m.mpf('1e-125') and y > m.mpf('1e-125')]

    def value(s, derivative=False):
        return sum(w * m.exp(s*m.log(x)+(1-s)*m.log(y))
                   * (m.log(x/y) if derivative else 1)
                   for x, y, w in terms)

    if value(0, True) >= 0:
        s = m.mpf(0)
    elif value(1, True) <= 0:
        s = m.mpf(1)
    else:
        lo, hi = m.mpf(0), m.mpf(1)
        for _ in range(110):
            mid = (lo + hi) / 2
            if value(mid, True) < 0:
                lo = mid
            else:
                hi = mid
        s = (lo + hi) / 2
    return -m.log(value(s)), s


def fmt(x):
    return m.nstr(m.re(x), 24)


def clock_case(k, collapse):
    # Nonsymmetric, finite-angle support; B can have arbitrarily small gap.
    angles = [m.mpf('-.8'), m.mpf('.23'), m.mpf('2.1')]
    weights = [m.mpf('.2'), m.mpf('.35'), m.mpf('.45')]
    zs = [m.exp(1j*x) for x in angles]
    A = m.matrix([[m.mpf('.63'), m.mpf('.21')+m.mpf('.12')*1j],
                  [m.mpf('.21')-m.mpf('.12')*1j, m.mpf('.37')]])
    rotation = m.matrix([[m.cos(m.mpf('.4')), -m.sin(m.mpf('.4'))],
                         [m.sin(m.mpf('.4')), m.cos(m.mpf('.4'))]])
    B = rotation * m.diag([1-collapse, collapse]) * rotation.H
    P, Q = m.zeros(2), m.zeros(2)
    rc, sc = m.zeros(2*k), m.zeros(2*k)
    for w, z in zip(weights, zs):
        V = m.diag([1, z])
        aj, bj = V*A*V.H, V*B*V.H
        v = m.matrix([z**r/m.sqrt(k) for r in range(k)])
        P += w*aj
        Q += w*bj
        rc += w*tensor(aj, v*v.H)
        sc += w*tensor(bj, v*v.H)
    # Small fixed k <=3 keeps the reference faithful for these three phases.
    assert norm(marginal(rc, k)-P) < m.mpf('1e-120')
    assert norm(marginal(sc, k)-Q) < m.mpf('1e-120')
    blocks_r, blocks_s = [], []
    for q in range(k):
        coords = [q, k+(q-1) % k]
        blocks_r.append(m.matrix([[rc[i,j] for j in coords] for i in coords]))
        blocks_s.append(m.matrix([[sc[i,j] for j in coords] for i in coords]))
    mu_k = sum(w*z**k for w,z in zip(weights,zs))
    Ak = m.matrix([[A[0,0], m.conj(mu_k)*A[0,1]],
                   [mu_k*A[1,0], A[1,1]]])
    Bk = m.matrix([[B[0,0], m.conj(mu_k)*B[0,1]],
                   [mu_k*B[1,0], B[1,1]]])
    assert norm(blocks_r[0]-Ak/k) < m.mpf('1e-120')
    assert norm(blocks_s[0]-Bk/k) < m.mpf('1e-120')
    for j in range(1,k):
        assert norm(blocks_r[j]-A/k) < m.mpf('1e-120')
        assert norm(blocks_s[j]-B/k) < m.mpf('1e-120')
    loss = relative(A,B)-relative(P,Q)
    compressed = relative(rc,sc)-relative(P,Q)
    removed = loss-compressed
    upper = (relative(A,B)-relative(Ak,Bk))/k
    assert removed >= -m.mpf('1e-90')
    assert removed <= upper+m.mpf('1e-90')
    return {'clock_dimension': k, 'reference_small_eigenvalue': fmt(collapse),
            'actual_loss': fmt(loss), 'actual_compressed_loss': fmt(compressed),
            'removed_loss': fmt(removed), 'exact_theorem_upper_bound': fmt(upper)}


def coherent_case(delta, eps, theta, xs=None, weights=None):
    if xs is None:
        xs, weights = [m.mpf(1),m.mpf(-1)], [m.mpf('.5')]*2
    n = len(xs)
    b, t = delta**2, 1-delta
    c = t*t/(4*(1-t*t))
    psi = m.matrix([m.sqrt(1-b),m.sqrt(b)])
    Ahl = (1-theta**2)*(psi*psi.H)+theta**2*I/2
    A = HAD*Ahl*HAD
    B = HAD*m.diag([1-c*theta**2,c*theta**2])*HAD
    chi = m.matrix([m.sqrt(w) for w in weights])
    tau = chi*chi.H
    W = m.diag([1]*n+[m.exp(1j*theta*x) for x in xs])
    rho = W*tensor(A,tau)*W.H
    sigma = W*tensor(B,tau)*W.H
    sr = W*tensor(root(B),tau)*W.H
    P, Q = marginal(rho,n), marginal(sigma,n)
    L = invroot(Q)*P*invroot(Q)
    Y = sr*tensor(L,m.eye(n))*sr
    rc, sc = m.zeros(4),m.zeros(4)
    Omega, Z, T = m.zeros(2),m.zeros(2),m.zeros(2)
    for x,w in zip(xs,weights):
        V=m.diag([1,m.exp(1j*theta*x)])
        v=m.matrix([m.sqrt(1-eps**2*x*x),eps*x])
        rc+=w*tensor(V*A*V.H,v*v.H)
        sc+=w*tensor(V*B*V.H,v*v.H)
        Omega+=w*v*v.H
        Z+=w*x*v*v.H
        T+=w*x*x*v*v.H
    Yc=root(sc)*tensor(L,I)*root(sc)
    assert norm(marginal(rc,2)-P)<m.mpf('1e-110')
    assert norm(marginal(sc,2)-Q)<m.mpf('1e-110')
    loss=relative(A,B)-relative(P,Q)
    compressed=relative(rc,sc)-relative(P,Q)
    # Undo the isometry for a stable two-dimensional original QCB.
    Viso=m.zeros(2*n,2)
    for a in range(2):
        for e in range(n):
            Viso[n*a+e,a]=W[n*a+e,n*a+e]*m.sqrt(weights[e])
    Yo=Viso.H*Y*Viso
    xio,so=chernoff(A,Yo)
    xic,ss=chernoff(rc,Yc)
    q=1-b+b*t
    v2=b*(1-b)*(1-t*t)
    limit_o=-m.log(q*q+v2)
    limit_c=-m.log(q*q+2*eps*m.sqrt(1-eps**2)*v2)
    variance = T-Z*Omega**-1*Z
    S = c*Omega+variance/4
    ell=b*(m.re(tr(Omega*(fun(S,m.log)-fun(Omega,m.log))))-m.log(c))
    ell_bound=b*m.log(1+(eps**2*sum(w*x**4 for x,w in zip(xs,weights))
                            +eps**4*sum(w*x**6 for x,w in zip(xs,weights)))/(4*c))
    assert -m.mpf('1e-90') <= ell <= ell_bound+m.mpf('1e-90')
    assert abs(loss-compressed-ell)<m.mpf('1e-28')
    assert loss>0 and 0<compressed<=loss+m.mpf('1e-90')
    return {key:fmt(value) for key,value in {
        'delta':delta,'epsilon':eps,'theta':theta,'original_phase_count':n,
        'centered_phase_third_moment':sum(w*x**3 for x,w in zip(xs,weights)),
        'actual_loss':loss,'actual_compressed_loss':compressed,
        'actual_removed_loss':loss-compressed,
        'removed_loss_theta_limit':ell,'removed_loss_exact_limit_bound':ell_bound,
        'loss_retention':compressed/loss,
        'original_exponent':xio,'encoded_exponent':xic,
        'original_exponent_theta_limit':limit_o,
        'encoded_exponent_theta_limit_binary_formula':limit_c if n==2 else m.nan,
        'exponent_amplification':xic/xio,
        'encoded_entropy_efficiency':xic/compressed,
        'original_score':norm(rho-Y)**2/loss,
        'encoded_actual_recomputed_score':norm(rc-Yc)**2/compressed,
        'original_chernoff_parameter':so,'encoded_chernoff_parameter':ss,
    }.items()}


def exact_algebra():
    # Rational arithmetic verifies the delta-dependent leading polynomials.
    from fractions import Fraction as F
    for de in [F(1,3),F(1,10),F(1,37)]:
        b,t=de*de,1-de
        q=1-b+b*t
        v2=b*(1-b)*(1-t*t)
        assert q==1-de**3
        assert q*q+v2==1-de**4-2*de**5+2*de**6
        assert 4*(1-q*q)==8*de**3-4*de**6
    for low,co in [(F(1,7),F(3,5)),(F(1,101),F(-5,13))]:
        qh=(1-low)*(1+co)/2+low*(1-co)/2
        ql=1-qh
        assert qh*ql-(1-2*low)**2*(1-co**2)/4==low*(1-low)
    return 'rational identities passed exactly'


def main():
    weights=[m.mpf('.4'),m.mpf('.3'),m.mpf('.3')]
    raw=[m.mpf(-1),m.mpf(0),m.mpf(2)]
    mean=sum(w*x for w,x in zip(weights,raw))
    scale=m.sqrt(sum(w*(x-mean)**2 for w,x in zip(weights,raw)))
    xs=[(x-mean)/scale for x in raw]
    output={'precision_digits':m.mp.dps,'exact_algebra':exact_algebra(),
            'scope':'Actual finite matrices; numerical corroboration, not certification.',
            'clock_cases':[clock_case(k,m.mpf(gap))
                           for k,gap in [(2,'.03'),(3,'1e-25')]],
            'coherent_cases':[coherent_case(m.mpf(d),m.mpf(e),m.mpf(th))
                              for d,e,th in [('.2','.001','1e-20'),
                                             ('.1','.0001','1e-24'),
                                             ('.05','.00001','1e-28')]]
                              +[coherent_case(m.mpf('.1'),m.mpf('.0001'),
                                              m.mpf('1e-24'),xs,weights)]}
    print(json.dumps(output,indent=2))


if __name__=='__main__':
    main()
