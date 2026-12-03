#!/usr/bin/env python3
"""Deterministic formula checks; no searches and no claim of strict excess."""
from fractions import Fraction as F
import mpmath as mp

mp.mp.dps = 85
TOL = mp.mpf('1e-66')


def kron(a, b):
    return mp.matrix([[a[i // b.rows, j // b.cols] * b[i % b.rows, j % b.cols]
                       for j in range(a.cols * b.cols)]
                      for i in range(a.rows * b.rows)])


def tr(a):
    return sum(a[i, i] for i in range(a.rows))


def hs(a):
    return mp.sqrt(sum(abs(z) ** 2 for z in a))


def close(a, b, label, tol=TOL):
    err = hs(a - b) if isinstance(a, mp.matrix) else abs(a - b)
    scale = 1 + (hs(b) if isinstance(b, mp.matrix) else abs(b))
    assert err <= tol * scale, (label, mp.nstr(err, 15))
    return err


def ptr(a, env=2):
    return mp.matrix([[sum(a[i * env + k, j * env + k] for k in range(env))
                       for j in range(2)] for i in range(2)])


def eig(a):
    d, u = mp.eighe(a)
    d = [mp.mpf(0) if abs(x) < mp.mpf('1e-78') else x for x in d]
    assert min(d) >= 0
    return d, u


def fun(a, f):
    d, u = eig(a)
    return u * mp.diag([f(x) for x in d]) * u.H


def sqrt(a):
    return fun(a, mp.sqrt)


def invsqrt(a):
    return fun(a, lambda x: 1 / mp.sqrt(x) if x else 0)


def entropy(a):
    return -sum(x * mp.log(x) for x in eig(a)[0] if x)


def rel(a, b):
    return -entropy(a) - tr(a * fun(b, lambda x: mp.log(x) if x else 0)).real


def tnorm(a):
    return sum(abs(x) for x in mp.eighe(a)[0])


def proj(u, i):
    return u[:, i] * u[:, i].H


def lag(x, l, nodes):
    return mp.fprod((x - z) / (nodes[l] - z)
                    for h, z in enumerate(nodes) if h != l)


def exact_fixture_checks():
    # Rational Hermitian matrices and exact partial traces.
    z = [[F(1), F(0)], [F(0), F(-1)]]
    x = [[F(0), F(1)], [F(1), F(0)]]
    ident = [[F(i == j) for j in range(2)] for i in range(2)]
    def k(a, b):
        return [[a[i // 2][j // 2] * b[i % 2][j % 2] for j in range(4)]
                for i in range(4)]
    terms_s = [(F(1), k(ident, ident)), (F(1, 5), k(z, ident)),
               (F(1, 5), k(z, z)), (F(1, 10), k(x, x))]
    terms_r = [(F(1), k(ident, ident)), (F(1, 5), k(x, ident)),
               (F(1, 10), k(z, ident)), (F(1, 10), k(x, z)),
               (F(1, 10), k(z, x))]
    def add(terms):
        return [[sum(c * a[i][j] for c, a in terms) / 4 for j in range(4)]
                for i in range(4)]
    sig, rho = add(terms_s), add(terms_r)
    pure = [[F(v * w, 6) for w in [2, 1, 1, 0]] for v in [2, 1, 1, 0]]
    def pt(a):
        return [[sum(a[2 * i + h][2 * j + h] for h in range(2))
                 for j in range(2)] for i in range(2)]
    assert pt(sig) == [[F(3, 5), F(0)], [F(0), F(2, 5)]]
    assert pt(rho) == [[F(11, 20), F(1, 10)], [F(1, 10), F(9, 20)]]
    assert pt(pure) == [[F(5, 6), F(1, 3)], [F(1, 3), F(1, 6)]]
    for a in [sig, rho, pure]:
        assert sum(a[i][i] for i in range(4)) == 1
        assert all(a[i][j] == a[j][i] for i in range(4) for j in range(4))
    # Faithful fixtures: sum of nonidentity Pauli coefficients <1.
    assert F(1, 5) + F(1, 5) + F(1, 10) < 1
    assert F(1, 5) + 3 * F(1, 10) < 1
    def mat(a):
        return mp.matrix([[mp.mpf(v.numerator) / v.denominator for v in row] for row in a])
    print('Exact rational traces, both retained marginals, Hermiticity and positivity certificates: PASS')
    return mat(sig), mat(rho), mat(pure)


def check_physical(sig, rho, label, env=2):
    dim = rho.rows
    P, Q = ptr(rho, env), ptr(sig, env)
    pd, pu = eig(P)
    qd, qu = eig(Q)
    sd, su = eig(sig)
    rd, ru = eig(rho)
    cells = [(qd[l] / pd[k], proj(qu, l) * proj(pu, k))
             for l in range(2) for k in range(2)
             if pd[k] and hs(proj(qu, l) * proj(pu, k)) > TOL]
    cells.sort(key=lambda t: t[0])
    bs = [c[0] for c in cells]
    assert len(bs) == 4 and all(abs(bs[i] - bs[j]) > TOL for i in range(4) for j in range(i))
    m, base = len(bs), min(bs)
    nodes = [2**l * b for l, b in enumerate(bs)]
    poly = lambda u: mp.fprod(u + b for b in bs)
    def H(u):
        return kron(sum((c / (u + b) for b, c in cells), mp.zeros(2)), mp.eye(env))
    def E(u):
        h = H(u)
        return rho - sig * h - u * h * rho
    def G(u):
        em = su.H * E(u) * ru
        return sum(abs(em[j, i]) ** 2 / (sd[j] + u * rd[i])
                   for j in range(dim) for i in range(dim) if sd[j] + u * rd[i])
    def Iu(a, b, u):
        ad, au = eig(a)
        bd, bu = eig(b)
        overlap = bu.H * au
        return sum(ad[i] ** 2 * abs(overlap[j, i]) ** 2 / (bd[j] + u * ad[i])
                   for j in range(a.rows) for i in range(a.rows) if ad[i])
    Es = [E(s) for s in nodes]
    for u in [base / 7, base, base * 9, base * 1000]:
        close(E(u), sum((poly(s) * lag(u, l, nodes) / poly(u) * Es[l]
                         for l, s in enumerate(nodes)), mp.zeros(dim)), 'E polynomial interpolation')
        close(G(u), Iu(rho, sig, u) - Iu(P, Q, u), 'true pointwise G')
    Z = invsqrt(Q) * sqrt(P)
    T = sqrt(sig) * kron(Z, mp.eye(env))
    Y = T * T.H
    Factual = sqrt(rho) - T
    close(tr(Y), 1, 'actual return trace')
    close(ptr(sig, env), Q, 'reference marginal')
    close(ptr(rho, env), P, 'source marginal')
    # Residue representation of R_l(u), for exact evaluation of its integral.
    residues = []
    for l, s in enumerate(nodes):
        residues.append([poly(s) * lag(-b, l, nodes) /
                         mp.fprod(bh - b for h, bh in enumerate(bs) if h != k)
                         for k, b in enumerate(bs)])
    for u in [base / 3, base * 3, base * 50]:
        for l, s in enumerate(nodes):
            close(poly(s) * lag(u, l, nodes) / poly(u),
                  sum(residues[l][k] / (u + b) for k, b in enumerate(bs)), 'scalar residue')
    ems = [su.H * e * ru for e in Es]
    fcoords = mp.zeros(dim)
    for j, x in enumerate(sd):
        if not x:
            continue
        for i, r in enumerate(rd):
            for l in range(m):
                if r:
                    a = x / r
                    J = sum(residues[l][k] /
                            (mp.sqrt(a * b) * (mp.sqrt(a) + mp.sqrt(b)))
                            for k, b in enumerate(bs))
                    fcoords[j, i] += mp.sqrt(x) / r * J * ems[l][j, i]
                else:
                    D = sum(residues[l][k] / mp.sqrt(b) for k, b in enumerate(bs))
                    fcoords[j, i] += D * ems[l][j, i] / mp.sqrt(x)
    err = close(su * fcoords * ru.H, Factual, 'exact square-root recovery reconstruction')
    A = 2**(1+m*(m-1)//2) * 3**(m-1)
    C = m * A**2
    assert C == 47775744
    cert = sum(s * G(s) for s in nodes)
    assert hs(Factual) ** 2 <= C * cert
    e = tnorm(rho - Y)
    assert e <= 2 * hs(Factual) + TOL
    loss = rel(rho, sig) - rel(P, Q)
    assert loss > 0
    # Check the physical upper-boundary energy by its exact Fourier formula.
    cell_coords = [(qd[l]/pd[k], su.H * sqrt(sig) *
                    kron(mp.sqrt(pd[k]/qd[l])*proj(qu, l)*proj(pu, k), mp.eye(env)) * ru)
                   for l in range(2) for k in range(2)]
    xi = su.H * sqrt(rho) * ru
    tc = su.H * T * ru
    def logistic(x):
        return (x/2)/mp.sinh(x/2) if x else mp.mpf(1)
    cross = sum((xi[j, i].conjugate()*c[j, i]*logistic(mp.log(sd[j]/rd[i]/b))).real
                for b, c in cell_coords for j in range(dim) for i in range(dim)
                if sd[j] and rd[i])
    upper = 2-2*cross
    assert -TOL <= upper <= loss+TOL
    for L in [mp.mpf('0.1'), mp.mpf(2), mp.mpf(10)]:
        tail = sum(abs(tc[j, i])**2 for j in range(dim) for i in range(dim)
                   if sd[j] and (not rd[i] or all(abs(mp.log(sd[j]/rd[i]/b)) > L for b in bs)))
        assert tail <= m*loss+m*m*logistic(L)**2+TOL
    # Actual native input channel is partial trace here; G matches its true integrand.
    close(sum(hs(sqrt(sig) * kron(mp.sqrt(pd[k] / qd[l]) *
                                   proj(qu, l) * proj(pu, k), mp.eye(env))) ** 2
              for l in range(2) for k in range(2)), 1, 'rank-one cell weights')
    print(label, 'm=', m, 'source_rank=', sum(bool(r) for r in rd),
          'reconstruction_error=', mp.nstr(err, 7),
          'Delta=', mp.nstr(loss, 14), 'score=', mp.nstr(e ** 2 / loss, 14),
          'sum_sG/Delta=', mp.nstr(cert / loss, 14),
          'upper_energy/Delta=', mp.nstr(upper/loss, 14))
    return rho, sig, P, Q, Y, T, rd, sd, bs, ru, su


def scalar_checks():
    # The ratios include both endpoints and a collision; these are fixed diagnostics.
    for a, b in [(F(1, 100), F(3)), (F(2), F(2)), (F(10**6), F(1, 7))]:
        a, b = mp.mpf(a.numerator) / a.denominator, mp.mpf(b.numerator) / b.denominator
        val = mp.quad(lambda z: 2 / ((z*z+a)*(z*z+b)), [0, 1, mp.inf]) / mp.pi
        close(val, 1/(mp.sqrt(a*b)*(mp.sqrt(a)+mp.sqrt(b))), 'scalar integral', mp.mpf('1e-65'))
    print('Scalar root integrals, including coincident poles: PASS')
    # Exact arithmetic checks of the universal rational interpolation envelope.
    pole_families = [[F(1)+F(i, 10**12) for i in range(4)],
                     [F(1, 10**20), F(1, 10**10), F(1), F(10**20)]]
    for bs in pole_families:
        m = len(bs)
        nodes = [2**l * b for l, b in enumerate(bs)]
        A = 2**(1+m*(m-1)//2) * 3**(m-1)
        def product(xs):
            ans = F(1)
            for x in xs:
                ans *= x
            return ans
        def poly(x):
            return product(x+b for b in bs)
        for u in [F(0), F(1, 10**30), F(1), F(10**30), *nodes]:
            for l, s in enumerate(nodes):
                cardinal = product((u-t)/(s-t) for h, t in enumerate(nodes) if h != l)
                actual = abs(poly(s)*cardinal/poly(u))
                assert actual <= A*s/(u+s)
    assert [m*(2**(1+m*(m-1)//2)*3**(m-1))**2 for m in range(1, 5)] == [4, 288, 62208, 47775744]
    print('Exact rational interpolation envelope for colliding and escaping retained poles: PASS')


def spectator_checks(data):
    rho, sig, P, Q, Y, T, rd, sd, bs, ru, su = data
    h, eps = mp.mpf('0.01'), mp.mpf('1e-40')
    alpha, beta = mp.diag([1-eps, eps]), mp.diag([1-h, h])
    rr, ss = kron(rho, alpha), kron(sig, beta)
    close(ptr(rr, 4), P, 'spectator source marginal')
    close(ptr(ss, 4), Q, 'spectator reference marginal')
    yy = sqrt(ss) * kron(invsqrt(Q)*P*invsqrt(Q), mp.eye(4)) * sqrt(ss)
    close(yy, kron(Y, beta), 'actual spectator benchmark')
    binary = (1-eps)*mp.log((1-eps)/(1-h))+eps*mp.log(eps/h)
    close(rel(rr, ss)-rel(P, Q), rel(rho, sig)-rel(P, Q)+binary, 'true spectator loss')
    assert 0 <= binary <= -mp.log(1-h) <= 2*h
    assert tnorm(rr-yy) >= tnorm(rho-Y)-2*h-TOL
    # Every rare-block mixed eigenpair is outside the fixed L=20 windows.
    L = mp.mpf(20)
    assert min(x/r for x in sd for r in rd if r)*h/eps > mp.exp(L)*max(bs)
    close(h * hs(T) ** 2, h, 'escaped recovered weight')
    print('Physical appended spectator: both marginals, actual return, exact loss, rare modular tail=h: PASS')
    print('Spectator test seed is low score; the strict-class assertions in proof.txt are conditional, not numerical claims.')


def tail_and_loss_checks():
    for n in [10, 30, 80]:
        h = mp.mpf(2) ** (-n)
        L = 4 * n * mp.log(2)
        eps = h * mp.exp(-2 * L)
        loss = (1-eps)*mp.log((1-eps)/(1-h)) + eps*mp.log(eps/h)
        k = (L/2)/mp.sinh(L/2)
        assert mp.log(h/eps) > L
        assert abs(mp.log((1-h)/(1-eps))) < L
        recovered_tail = h
        assert recovered_tail <= loss + k*k
        print('Commuting m=1 tail diagnostic n=', n,
              'R_tail/Delta=', mp.nstr(recovered_tail/loss, 14))
    # A fixed positive shift misses most of a small true loss, while (R1) holds.
    eps = mp.mpf('1e-12')
    h = mp.sqrt(eps)
    tiny = eps * mp.exp(-h/eps)
    loss = h + (1-eps)*mp.log((1-eps)/(1-tiny))
    gs = ((eps-tiny)**2/(tiny+eps) + (eps-tiny)**2/(2-eps-tiny))/4
    ferr = (mp.sqrt(eps)-mp.sqrt(tiny))**2 + (mp.sqrt(1-eps)-mp.sqrt(1-tiny))**2
    assert ferr <= 4*gs
    assert 4*(eps-tiny)**2 <= 16*gs
    print('Fixed-shift loss failure diagnostic Delta/G(1)=', mp.nstr(loss/gs, 14),
          'actual score=', mp.nstr(4*(eps-tiny)**2/loss, 14))


if __name__ == '__main__':
    scalar_checks()
    sig, rho, pure = exact_fixture_checks()
    data = check_physical(sig, rho, 'Faithful 2x2 physical fixture')
    check_physical(sig, pure, 'Rank-one joint source, rank-two retained output')
    v = mp.zeros(6, 4)
    for i, j in enumerate([0, 1, 3, 5]):
        v[j, i] = 1
    close(v.H * v, mp.eye(4), 'rectangular Stinespring isometry')
    check_physical(v * sig * v.H, v * rho * v.H,
                   'Singular joint reference under a rectangular Stinespring isometry', env=3)
    spectator_checks(data)
    tail_and_loss_checks()
    print('ALL CHECKS PASSED')
