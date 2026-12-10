#!/usr/bin/env python3
"""Exact rational identities + outward Arb replay for proof.txt.
No approximate eigensolver, grid inference, repository writes, or Lean.
"""
import json
from fractions import Fraction
import sympy as sp
from flint import arb, acb, acb_mat, ctx

ctx.prec = 768
I = sp.I
R = sp.Rational

def block(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))

def tr_e(a, d=2):
    return sp.Matrix(2, 2, lambda i, j: sum(a[i*d+k, j*d+k] for k in range(d)))

def tr_b(a, d=2):
    return a[:d, :d] + a[d:, d:]

def exact_positive(a):
    assert a == a.H
    for k in range(1, a.rows+1):
        assert a[:k, :k].det() > 0

def exact_nonzero(a):
    return any(x != 0 for x in a)

def to_ball_scalar(x):
    re, im = sp.expand_complex(x).as_real_imag()
    assert re.is_Rational and im.is_Rational
    return acb(arb(str(re)), arb(str(im)))

def to_ball(a):
    return acb_mat([[to_ball_scalar(a[i, j]) for j in range(a.cols)] for i in range(a.rows)])

def eye(n):
    return to_ball(sp.eye(n))

def adj(a):
    return a.conjugate().transpose()

def real_trace(a):
    z = a.trace()
    assert z.imag.contains(0)
    return z.real

def strict_lt(a, b):
    assert b-a > 0, (a, b)

def real_spectrum(a):
    vals = a.eig(algorithm='rump')
    for z in vals:
        assert z.imag.contains(0)
    # The mathematical matrix is Hermitian; imaginary uncertainty is redundant.
    vals = [z.real for z in vals]
    for i in range(len(vals)):
        for j in range(i):
            assert not (vals[i]-vals[j]).contains(0)
    return vals

def functional(a, vals, fn):
    """Lagrange spectral projectors; all operations are outward balls."""
    n = a.nrows()
    unit = eye(n)
    total = acb_mat(n, n)
    projectors = []
    for i, val in enumerate(vals):
        p = unit
        for j, other in enumerate(vals):
            if j != i:
                p = (p*(a-unit*other))/(val-other)
        projectors.append(p)
        total += p*fn(val)
    zero = acb_mat(n, n)
    assert (sum(projectors, zero)-unit).contains(zero)
    for p in projectors:
        assert (p*p-p).contains(zero)
    return total

def norm_trace_hermitian(a):
    assert (a-adj(a)).contains(acb_mat(a.nrows(), a.ncols()))
    return sum((abs(x) for x in real_spectrum(a)), arb(0))

def brief(x):
    return x.str(24)

p = sp.Matrix([[R(1, 2), (9+12*I)/50], [(9-12*I)/50, R(1, 2)]])
pd = sp.diag(R(1, 2), R(1, 2))
assert p.det() == R(4, 25)
assert (p-sp.eye(2)/2).det() == -R(9, 100)
assert sp.expand((2*p[0, 0]-1)**2 + 4*abs(p[0, 1])**2) == R(9, 25)
exact_positive(p)

# Exact symbolic local identities used in the all-parameter proof.
c, delta = sp.symbols('c delta', real=True)
assert sp.expand(delta*(2-delta)).subs(delta, 1-c).expand() == 1-c*c
assert 4*(1+R(1, 5))/(1-R(1, 5)) == 6
# The integrated, generally NOT pointwise, linear cancellation is checked below.

rows = []
for t in (R(2, 5), R(1, 8), R(1, 32), R(1, 128)):
    for exponent in (2, 4, 8):
        eps = t**4
        v = t**exponent
        tau = sp.diag(1, v*v)/(1+v*v)
        w = sp.Matrix([[v*v, v], [I*v, -v*v]])/(4*(1+v*v))
        q = sp.diag(eps*eps, 1)/(1+eps*eps)
        sigma = block(eps*eps*tau, eps*t*w.H, eps*t*w, tau)/(1+eps*eps)
        rho = sp.kronecker_product(p, tau)
        rho_d = sp.kronecker_product(pd, tau)
        baseline = sp.kronecker_product(q, tau)
        increment = sigma-baseline
        eta = t/2  # certified upper bound on the exact relative radius
        assert sp.trace(w) == 0
        assert exact_nonzero(w*w.H-w.H*w)
        assert exact_nonzero(w*tau-tau*w)
        assert w[0, 0] != 0 and w[1, 1] != 0
        assert exact_nonzero(p*q-q*p)
        assert tr_e(rho) == p and tr_e(sigma) == q
        assert tr_b(rho) == tau and tr_b(sigma) == tau
        assert sp.trace(sigma) == sp.trace(rho) == 1
        assert tr_e(increment) == sp.zeros(2)
        assert increment[:2, :2] == increment[2:, 2:] == sp.zeros(2)
        exact_positive(sigma)
        exact_positive(rho)
        exact_positive(eta*baseline-increment)
        exact_positive(eta*baseline+increment)
        z = t*sp.Matrix([[v*v, 1], [I, -1]])/4
        # tau^{-1/2} tW tau^{-1/2} = z, without irrational arithmetic.
        dinv = sp.diag(1, 1/v)
        assert (1+v*v)*dinv*(t*w)*dinv == z
        exact_positive(eta**2*sp.eye(2)-z.H*z)
        assert (tau[1, 1]/(eps*eps*tau[0, 0])) == t**(2*exponent-8)

        # K is the actual ordinary-Petz multiplier; all entries rational.
        small_k = (1+eps*eps)*sp.Matrix([
            [p[0, 0]/(eps*eps), p[0, 1]/eps],
            [p[1, 0]/eps, p[1, 1]]])
        k = sp.kronecker_product(small_k, sp.eye(2))
        kd = sp.diag(*(rho_d[j, j]/baseline[j, j] for j in range(4)))
        assert sp.trace(k*sigma) == sp.trace(k*baseline) == 1
        assert sp.trace(kd*sigma) == 1

        sb, rb, rdb, ab, kb, kdb = map(to_ball, (sigma, rho, rho_d, baseline, k, kd))
        vals = real_spectrum(sb)
        assert all(x > 0 for x in vals)
        root = functional(sb, vals, lambda x: x.sqrt())
        log_s = functional(sb, vals, lambda x: x.log())
        assert (root*root).contains(sb)
        assert (root-adj(root)).contains(acb_mat(4, 4))
        log_a = acb_mat(4, 4)
        root_a = acb_mat(4, 4)
        for j in range(4):
            x = arb(str(baseline[j, j]))
            log_a[j, j] = x.log()
            root_a[j, j] = x.sqrt()
        y = root*kb*root
        assert (y.trace()-1).contains(0)
        loss = real_trace(rb*(log_a-log_s))
        loss_d = real_trace(rdb*(log_a-log_s))
        assert loss > 0 and loss_d > 0

        # Independent direct entropy cancellation at the actual product source.
        p_ball = to_ball(p)
        pvals = [arb('1/5'), arb('4/5')]
        log_p = functional(p_ball, pvals, lambda x: x.log())
        log_rho = acb_mat(4, 4)
        for a in range(2):
            for b in range(2):
                for j in range(2):
                    log_rho[2*a+j, 2*b+j] = log_p[a, b]
                    if a == b:
                        log_rho[2*a+j, 2*b+j] += arb(str(tau[j, j])).log()
        log_q = acb_mat(2, 2)
        for a in range(2):
            log_q[a, a] = arb(str(q[a, a])).log()
        direct_loss = real_trace(rb*(log_rho-log_s))-real_trace(p_ball*(log_p-log_q))
        assert direct_loss.overlaps(loss)

        # Verify integrated first derivative; compare its nonzero s=1 integrand.
        b_log_j = acb_mat(4, 4)
        jball = to_ball(increment)
        for a in range(4):
            for b in range(4):
                x, z0 = arb(str(baseline[a, a])), arb(str(baseline[b, b]))
                if baseline[a, a] == baseline[b, b]:
                    mult = 1/x
                else:
                    mult = (x.log()-z0.log())/(x-z0)
                b_log_j[a, b] = jball[a, b]*mult
        assert real_trace(rb*b_log_j).contains(0)
        resolvent = (baseline+sp.eye(4)).inv()
        pointwise_linear = sp.expand_complex(sp.trace(rho*resolvent*increment*resolvent))
        assert pointwise_linear != 0

        diff = root-root_a
        root_defect = diff*diff
        h = real_trace(kb*root_defect)
        hd = real_trace(kdb*root_defect)
        eb = arb(str(eta))
        strict_lt(abs(h-hd), eb*hd)
        strict_lt((1-eb)*loss_d, loss)
        strict_lt(loss, (1+eb)*loss_d)
        strict_lt(hd, loss_d)
        strict_lt(hd, 2*(1-(-loss_d/2).exp()))
        e = norm_trace_hermitian(rb-y)
        e2 = e*e
        gamma = (1+eb)*(-loss/(2*(1-eb))).exp()-eb
        assert gamma > 0
        nonlinear = 4*(1-gamma*gamma)
        coeff = 4*(1+eb)/(1-eb)
        strict_lt(e2, nonlinear)
        strict_lt(e2, coeff*loss)
        strict_lt(e2, 6*loss)

        # Actual Kraus trace preservation, using the computed positive root.
        kraus_tp = acb_mat(2, 2)
        inv_q = [1/arb(str(q[a, a])).sqrt() for a in range(2)]
        for j in range(2):
            embedding = acb_mat(4, 2)
            for a in range(2):
                embedding[2*a+j, a] = inv_q[a]
            l = root*embedding
            kraus_tp += adj(l)*l
        assert (kraus_tp-eye(2)).contains(acb_mat(2, 2))

        rows.append({
            't': str(t), 'v_power': exponent,
            'epsilon': str(eps), 'moving_ratio': str(t**(2*exponent-8)),
            'certified_radius_upper': str(eta),
            'Delta': brief(loss), 'trace_residual': brief(e),
            'actual_score': brief(e2/loss),
            'nonlinear_bound_over_Delta': brief(nonlinear/loss),
            'linear_coefficient': str(4*(1+eta)/(1-eta)),
            'pointwise_linear_resolvent_is_nonzero': True,
            'all_checks': 'PASS'})

print(json.dumps({
    'method': 'exact SymPy rational identities + 768-bit outward Arb/Acb; verified Rump eigenvalues and polynomial spectral projectors',
    'theorem': 'e^2 <= 4(1+chi)/(1-chi) Delta for every finite tuple; chi<=1/5 gives strict six at positive loss',
    'source_radius': '3/5', 'cases': rows, 'status': 'PASS'
}, indent=2))
