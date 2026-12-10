#!/usr/bin/env python3
"""Independent finite-state audit, including actual root fidelity.

Run with assertions enabled, Python 3, SymPy and python-flint.
Uses verified Rump diagonalization (left/right eigenvectors), rather than
the author's polynomial interpolation. All numerical assertions use balls.
The universal proof is analytic; these twelve instances are not its substitute.
"""
import json
import sympy as s
from flint import arb, acb, acb_mat, ctx

ctx.prec = 1024
R = s.Rational


def ball(x):
    a, b = s.expand_complex(x).as_real_imag()
    assert a.is_Rational and b.is_Rational
    return acb(arb(str(a)), arb(str(b)))


def mat(x):
    return acb_mat([[ball(x[i, j]) for j in range(x.cols)] for i in range(x.rows)])


def identity(n):
    return mat(s.eye(n))


def adj(x):
    return x.conjugate().transpose()


def trace(x):
    z = x.trace()
    assert z.imag.contains(0)
    return z.real


def diagonalize(x):
    vals, left, right = x.eig(algorithm='rump', left=True, right=True)
    assert all(v.imag.contains(0) for v in vals)
    vals = [v.real for v in vals]
    for i, v in enumerate(vals):
        assert all(not (v-w).contains(0) for w in vals[:i])
    assert (left*right-identity(len(vals))).contains(acb_mat(len(vals), len(vals)))
    return vals, left, right


def functional(x, f):
    vals, left, right = diagonalize(x)
    assert all(v > 0 for v in vals)
    d = acb_mat(len(vals), len(vals))
    for i, v in enumerate(vals):
        d[i, i] = f(v)
    return right*d*left


def positive(x):
    assert (x-adj(x)).contains(acb_mat(x.nrows(), x.ncols()))
    assert all(z.real > 0 and z.imag.contains(0) for z in x.eig(algorithm='rump'))


def trace_norm(x):
    assert (x-adj(x)).contains(acb_mat(x.nrows(), x.ncols()))
    ev = x.eig(algorithm='rump')
    assert all(z.imag.contains(0) for z in ev)
    return sum((abs(z.real) for z in ev), arb(0))


def sub(x, i, j):
    return acb_mat([[x[2*i+a, 2*j+b] for b in range(2)] for a in range(2)])


def exact_pd(x):
    x = x.applyfunc(s.simplify)
    assert x == x.H
    assert all(x[:k, :k].det() > 0 for k in range(1, x.rows+1))


p = s.Matrix([[R(1, 2), R(9, 50)+s.I*R(6, 25)],
              [R(9, 50)-s.I*R(6, 25), R(1, 2)]])
rows = []
for t in (R(2, 5), R(1, 8), R(1, 32), R(1, 128)):
    for power in (2, 4, 8):
        v, eps = t**power, t**4
        tau = s.diag(1, v*v)/(1+v*v)
        q = s.diag(eps*eps, 1)/(1+eps*eps)
        w = s.Matrix([[v*v, v], [s.I*v, -v*v]])/(4*(1+v*v))
        base = s.kronecker_product(q, tau)
        j = s.BlockMatrix([[s.zeros(2), eps*t*w.H],
                           [eps*t*w, s.zeros(2)]]).as_explicit()/(1+eps*eps)
        sigma, rho = base+j, s.kronecker_product(p, tau)
        for x in (rho, sigma):
            exact_pd(x)
        assert s.Matrix(2, 2, lambda a,b: sum(sigma[2*a+k,2*b+k] for k in range(2))) == q
        assert s.Matrix(2, 2, lambda a,b: sum(rho[2*a+k,2*b+k] for k in range(2))) == p
        assert sigma[:2,:2]+sigma[2:,2:] == rho[:2,:2]+rho[2:,2:] == tau
        eta = arb(str(t/2))
        # Explicit actual ordinary Petz multiplier and product amplitudes.
        kin = s.Matrix([[p[0,0]/(eps*eps), p[0,1]/eps],
                        [p[1,0]/eps, p[1,1]]])*(1+eps*eps)
        k = mat(s.kronecker_product(kin, s.eye(2)))
        kd = mat(s.diag(*[R(1,2)/q[a,a] for a in (0,0,1,1)]))
        sig, rr, aa = map(mat, (sigma, rho, base))
        root = functional(sig, lambda x: x.sqrt())
        logs = functional(sig, lambda x: x.log())
        assert (root*root-sig).contains(acb_mat(4,4))
        positive(root)
        root_a, log_a = acb_mat(4,4), acb_mat(4,4)
        for a in range(4):
            x = arb(str(base[a,a]))
            root_a[a,a], log_a[a,a] = x.sqrt(), x.log()
        y = root*k*root
        assert (y.trace()-1).contains(0)
        positive(y)
        delta = trace(rr*(log_a-logs))
        direct = trace(rr*(functional(rr, lambda x:x.log())-logs))
        direct -= trace(mat(p)*(functional(mat(p), lambda x:x.log())-functional(mat(q), lambda x:x.log())))
        assert delta > 0 and direct.overlaps(delta)
        error = trace_norm(rr-y)
        sqrt_rho = functional(rr, lambda x:x.sqrt())
        # Uhlmann root fidelity of the ACTUAL two normalized states.
        fidelity_matrix = sqrt_rho*y*sqrt_rho
        fvals = fidelity_matrix.eig(algorithm='rump')
        assert all(z.imag.contains(0) and z.real > 0 for z in fvals)
        fidelity = sum((z.real.sqrt() for z in fvals), arb(0))
        gamma = (1+eta)*(-delta/(2*(1-eta))).exp()-eta
        assert fidelity > gamma > 0
        assert fidelity < 1
        assert error*error < 4*(1-fidelity*fidelity)
        assert error*error < 4*(1-gamma*gamma) < 4*(1+eta)/(1-eta)*delta
        assert error*error < 6*delta
        defect = (root-root_a)*(root-root_a)
        h, hd = trace(k*defect), trace(kd*defect)
        loss_d = trace(mat(s.kronecker_product(s.eye(2)/2,tau))*(log_a-logs))
        assert abs(h-hd) < eta*hd
        assert (1-eta)*loss_d < delta < (1+eta)*loss_d
        assert hd < 2*(1-(-loss_d/2).exp()) < loss_d
        # Noncommuting two-block root comparison, without assuming EiAi=AiEi.
        c = (1-eta*eta).sqrt()
        for a in range(2):
            ai, bi = sub(root_a,a,a), sub(root,a,a)
            ei = ai-bi
            positive(ei)
            positive(bi-ai*c)
            di = trace(sub(defect,a,a))
            assert trace(ei*ei) < (1-c)*di/2
        off = sub(defect,0,1)
        off_gram = adj(off)*off
        norm_off = sum((z.real.sqrt() for z in off_gram.eig(algorithm='rump')),arb(0))
        assert norm_off < eta*(trace(sub(defect,0,0))*trace(sub(defect,1,1))).sqrt()
        # Exact resolvent/parity identities and positivity at three finite s.
        for sv in (0,1,2):
            g = (base+sv*s.eye(4)).inv()
            g1 = (sigma+sv*s.eye(4)).inv()
            conj = s.diag(1,1,-1,-1)
            cp = g*j*g1*j*g
            cm = g*j*(base-j+sv*s.eye(4)).inv()*j*g
            even, odd = (cp+cm)/2, (cp-cm)/2
            assert (g1-g+g*j*g-cp).applyfunc(s.simplify) == s.zeros(4)
            assert (conj*even*conj-even).applyfunc(s.simplify) == s.zeros(4)
            assert (conj*odd*conj+odd).applyfunc(s.simplify) == s.zeros(4)
            exact_pd(t/2*even-odd)
            exact_pd(t/2*even+odd)
        rows.append(dict(t=str(t),v_power=power,Delta=delta.str(24),
                         trace_residual=error.str(24),actual_score=(error*error/delta).str(24),
                         root_fidelity=fidelity.str(24),gamma=gamma.str(24),status='PASS'))

print(json.dumps(dict(method='independent 1024-bit verified Rump diagonalization; exact rational parity/marginals; actual fidelity',
                     cases=rows,status='PASS'),indent=2))
