#!/usr/bin/env python3
"""Independent directed replay, Python 3 + python-flint, one thread.

Run: python3 -B complex_replay.py > complex-output.txt
All fixtures start from rational complex entries. Arb/Acb arithmetic,
certified Rump eigensystems and certified integration enclose the results.
No numpy, approximate eigensystems, external worker code or local data imports.
This is finite validation; the general proof is in final.txt.
"""
import os
for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS',
            'VECLIB_MAXIMUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '1'
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
from flint import arb, acb, acb_mat, fmpq, ctx

ctx.prec = 256
ctx.threads = 1
PIN = '013b719c03379627d4afb6152c666f40ed6ed67f'
AUDIT = Path(__file__).resolve().parent
SOURCE = AUDIT / 'author' / 'schur-rank-uniform.txt'
INITIAL_HASH = hashlib.sha256(SOURCE.read_bytes()).hexdigest()


def r(x):
    if isinstance(x, arb):
        return x
    x = Q(x)
    return arb(fmpq(x.numerator, x.denominator))


def c(x=0, y=0):
    return acb(r(x), r(y))


def eye(n):
    return acb_mat([[int(i == j) for j in range(n)] for i in range(n)])


def adj(a):
    return a.conjugate().transpose()


def sub(a, i, j, n):
    return acb_mat([[a[i+k, j+l] for l in range(n)] for k in range(n)])


def blocks(a, b, d, e):
    n = a.nrows()
    return acb_mat([[a[i,j] if i<n and j<n else
                     b[i,j-n] if i<n else
                     d[i-n,j] if j<n else e[i-n,j-n]
                     for j in range(2*n)] for i in range(2*n)])


def diag(values):
    n = len(values)
    return acb_mat([[values[i] if i == j else 0 for j in range(n)]
                    for i in range(n)])


def trace(a):
    return a.trace().real


def hs2(a):
    return sum((a[i,j].real*a[i,j].real+a[i,j].imag*a[i,j].imag
                for i in range(a.nrows()) for j in range(a.ncols())), r(0))


def hs(a):
    value = hs2(a)
    # A zero-containing error ball can acquire a tiny negative lower end.
    # In that case return a certified upper bound, never sqrt of that ball.
    return value.sqrt() if value > 0 else value.upper().sqrt()


def eig(a, multiple=False):
    values = a.eig(algorithm='rump', multiple=multiple)
    assert all(z.imag.contains(0) for z in values)
    return [z.real for z in values]


def fun(a, f):
    values, v = a.eig(right=True, algorithm='rump')
    assert all(z.imag.contains(0) and z.real > 0 for z in values)
    return v * diag([f(z.real) for z in values]) * v.inv()


def root(a):
    return fun(a, lambda x: x.sqrt())


def log(a):
    return fun(a, lambda x: x.log())


def positive(a):
    values = eig(a)
    assert all(x > 0 for x in values), values
    return min(x.lower() for x in values)


def op(a):
    return max(abs(x).upper() for x in eig(a))


def tn(a):
    frobenius = hs(a)
    if frobenius < r(Q(1,10**45)):
        return arb(0, (r(a.nrows()).sqrt()*frobenius).upper())
    return sum((abs(x) for x in eig(a, multiple=True)), r(0))


def tiny(a, eps=Q(1, 10**45)):
    assert hs(a) < r(eps), hs(a)


def xlog(x):
    return r(0) if x == 0 else r(x)*r(x).log()


def report(label, **values):
    def encode(x):
        if isinstance(x, arb):
            return x.str(24)
        if isinstance(x, acb):
            return x.str(24)
        if isinstance(x, Q):
            return str(x)
        if isinstance(x, dict):
            return {k: encode(v) for k, v in x.items()}
        if isinstance(x, (tuple, list)):
            return [encode(v) for v in x]
        return x
    print(json.dumps({'test': label, **encode(values)}, sort_keys=True), flush=True)


def fixture(n):
    # Different dense shapes for each dimension, not just spectator padding.
    g = acb_mat([[c(i+2) if i==j else
                  c(Q(1, 4*(i-j)), Q((-1)**(i+j), 5*(i-j))) if i>j
                  else c() for j in range(n)] for i in range(n)])
    k = acb_mat([[c(n+1-i) if i==j else
                  c(Q((-1)**i, 6*(i-j)), Q(1, 7*(i-j))) if i>j
                  else c() for j in range(n)] for i in range(n)])
    a, cc = g*adj(g), k*adj(k)
    a, cc = a/trace(a), cc/trace(cc)
    b = acb_mat([[c(Q((i+2*j)%5-2, 300*n),
                        Q((2*i+j)%5-2, 400*n)) if i!=j else c()
                  for j in range(n)] for i in range(n)])
    s = cc-adj(b)*a.inv()*b
    rr = a.inv()*b
    # A single numerical kappa is rigorously verified for every fixture.
    kappa = r(1)
    lower = positive(s-adj(rr)*rr)
    assert abs(b.trace()) == 0
    assert hs(a*cc-cc*a) > r(Q(1, 10**8))
    assert hs(s*adj(b)*b-adj(b)*b*s) > r(Q(1, 10**12))
    assert sum((abs(b[i,j].imag) for i in range(n) for j in range(n)), r(0)) > 0
    report('rational-complex-fixture', dimension=n, kappa=kappa,
           A_min=positive(a), S_min=positive(s),
           relative_order_slack_min=lower,
           A_C_commutator_hs=hs(a*cc-cc*a),
           S_BstarB_commutator_hs=hs(s*adj(b)*b-adj(b)*b*s))
    return a, b, cc, s, rr, kappa


def integral_check(a, b, cc, s, u, x, t):
    """Both (2) integrals, independently integrated after r=(z/(1-z))^2.

    The two transformed integrands are rational and regular at z=0,1:
      2 z^2 Abar^-1 B Jbar^-1 / pi,
      2 t^2(1-z)^2 Abar^-1 B S_r Jbar^-1 / pi.
    Abar=(1-z)^2 A+z^2 I, Jbar=z^2 I+t^2(1-z)^2 S_r.
    Matrix inversion is meromorphic; poles yield nonfinite balls.
    """
    n, ident = a.nrows(), eye(a.nrows())
    results = []
    for which in (0, 1):
        out = acb_mat(n, n)
        for i in range(n):
            for j in range(n):
                def integrand(z, analytic):
                    try:
                        om = (1-z)**2
                        abar = a*om+ident*z*z
                        ab = abar.inv()*b
                        sr = cc-adj(b)*ab*om
                        jj = (ident*z*z+sr*(t*t*om)).inv()
                        value = ab*jj*(2*z*z) if which == 0 else \
                                ab*sr*jj*(2*t*t*om)
                        return value[i,j]/arb.pi()
                    except (ValueError, ZeroDivisionError):
                        return acb('nan')
                out[i,j] = acb.integral(integrand, 0, 1,
                                        rel_tol=r(Q(1, 10**32)),
                                        abs_tol=r(Q(1, 10**34)),
                                        eval_limit=20000, depth_limit=30)
        target = x if which == 0 else u-x
        error = hs(out-target)
        assert error < r(Q(1, 10**25)), error
        results.append(error)
    report('both-certified-resolvent-integrals', dimension=n, t=t,
           first_hs_error_upper=results[0].upper(),
           second_hs_error_upper=results[1].upper())


def tensor(a, b):
    n, m = a.nrows(), b.nrows()
    return acb_mat([[a[i//m,j//m]*b[i%m,j%m] for j in range(n*m)]
                    for i in range(n*m)])


def run_fixture(n):
    a, b, cc, s, rr, kappa = fixture(n)
    ident, zero = eye(n), acb_mat(n,n)
    ra, rs = root(a), root(s)
    u = ra.inv()*b
    hh = blocks(ra,u,zero,rs)
    fullgram = blocks(a,b,adj(b),cc)
    tiny(adj(hh)*hh-fullgram)
    for tt in (Q(1,4), Q(1,16), Q(1,64)):
        t = r(tt)
        mm = blocks(a,b*t,adj(b)*t,cc*t*t)
        zz = root(mm)
        ht = zz*blocks(ident,zero,zero,ident/t)
        d, x, f = sub(ht,0,0,n), sub(ht,0,n,n), sub(ht,n,n,n)
        tiny(adj(ht)*ht-fullgram)
        tiny(sub(ht,n,0,n)-adj(x)*t)
        tiny(d*d-a+x*adj(x)*t*t)
        tiny(f*f-cc+adj(x)*x)
        assert all(z.lower() > -r(Q(1,10**40)) for z in eig(f-rs))
        assert all(z.lower() > -r(Q(1,10**40)) for z in eig(ra-d))
        # Loewner upper bound in the improved rare-root estimate.
        positive(s*(4*kappa*t/arb.pi())-(f-rs))
        amplitude = hs(ht-hh)
        aa = t*(2+kappa+(4*kappa/arb.pi())**2).sqrt()
        bb = t*kappa.sqrt()*(2+(1/(t*t)).log()) \
             +kappa*t*t*(1+(1+1/(t*t)).log())
        assert amplitude < aa
        ln = blocks(log(a),zero,zero,log(s)+ident*(t*t).log())
        lm = log(mm)
        ll = lm-ln
        l11, l12, l22 = sub(ll,0,0,n), sub(ll,0,n,n), sub(ll,n,n,n)
        positive(-l11)
        positive(l22)
        assert op(ll) < bb
        assert op(l11) < kappa*t*t*((1+1/(t*t)).log()+r(Q(1,2)))
        assert op(l22) < kappa*t*t*(1+(1+1/(t*t)).log())
        assert hs(l12) < t*kappa.sqrt()*(2+(1/(t*t)).log())
        # Part A: a nontrivial spectral row split between eigenvalues.
        av, vv = a.eig(right=True, algorithm='rump')
        order = sorted(range(n), key=lambda j: float(av[j].real.mid()))
        take = set(order[n//2:])
        ee = vv*diag([int(j in take) for j in range(n)])*vv.inv()
        eq1 = 2*t*t*hs2(u)+2*t*hs(ra.inv()*ee*u)*hs(u) \
              +4*hs((ident-ee)*u)*hs(u)
        assert amplitude*amplitude < eq1
        for rval in (Q(1,1000), Q(1,7), Q(3), Q(100)):
            rball = r(rval)
            ar = a+ident*rball
            sr = cc-adj(b)*ar.inv()*b
            jj = (ident*rball+sr*t*t).inv()
            inv_expected = blocks(ar.inv()+ar.inv()*b*jj*adj(b)*ar.inv()*t*t,
                                  -ar.inv()*b*jj*t,
                                  -jj*adj(b)*ar.inv()*t, jj)
            tiny((mm+eye(2*n)*rball).inv()-inv_expected)
        report('root-log-and-tail-bounds', dimension=n, t=tt,
               amplitude=amplitude, amplitude_bound=aa,
               log_norm=op(ll), log_bound=bb,
               L11_norm=op(l11), L22_norm=op(l22),
               moving_tail_squared_bound=eq1)
        if n == 3 and tt == Q(1,4):
            integral_check(a,b,cc,s,u,x,t)
        for mode,p in (('faithful',Q(2,5)), ('pure',Q(1,3)),
                       ('zero-bright',Q(0)), ('zero-rare',Q(1))):
            q = 1-p
            ww = blocks(ident*r(p),zero,zero,ident*r(q))
            yt, y0 = ht*ww*adj(ht), hh*ww*adj(hh)
            sigma = mm/(1+t*t)
            normalization = blocks(ident*(r(p)*(1+t*t)),zero,zero,
                                   ident*(r(q)*(1+t*t)/(t*t)))
            yphysical = (zz/(1+t*t).sqrt())*normalization*(zz/(1+t*t).sqrt())
            tiny(yphysical-yt)
            assert trace(yt).contains(1) and trace(y0).contains(1)
            if mode == 'faithful':
                rho = blocks(a*r(p),b*c(0,Q(1,2)),
                             -adj(b)*c(0,Q(1,2)),cc*r(q))
                positive(rho)
                entropy = trace(rho*log(rho))
            elif mode == 'pure':
                vec = [c() for _ in range(2*n)]
                vec[0] = c(r(p).sqrt())
                vec[n+1] = c(0,r(q).sqrt())
                rho = acb_mat([[vec[i]*vec[j].conjugate()
                               for j in range(2*n)] for i in range(2*n)])
                entropy = r(0)
            else:
                rho = blocks(a*r(p),zero,zero,cc*r(q))
                entropy = trace(a*log(a)) if p else trace(cc*log(cc))
            # Actual source retained marginal: both off-diagonal traces vanish.
            assert sub(rho,0,0,n).trace().contains(r(p))
            assert sub(rho,n,n,n).trace().contains(r(q))
            assert sub(rho,0,n,n).trace().contains(0)
            dpq = xlog(p)+xlog(q)-r(q)*(t*t).log()+(1+t*t).log()
            delta = entropy-trace(rho*(lm-eye(2*n)*(1+t*t).log()))-dpq
            delta0 = entropy-xlog(p)-xlog(q) \
                      -trace(rho*blocks(log(a),zero,zero,log(s)))
            assert abs(delta-delta0+trace(rho*ll)) < r(Q(1,10**40))
            assert abs(delta-delta0) < bb
            assert delta > 0
            assert delta0 > 0 or (mode == 'zero-rare' and delta0.contains(0))
            ret_error = tn(yt-y0)
            assert ret_error < 2*aa
            eactual, eschur = tn(rho-yt), tn(rho-y0)
            if p == q:
                ell = r(p)
            elif not p or not q:
                ell = r(0)
            else:
                ell = (r(p)-r(q))/(r(p).log()-r(q).log())
            coefficient = 4*(r(q)+ell) if p <= q else r(2+4*q)
            score_bound = (coefficient*(delta+bb)).sqrt()+4*(delta+bb)+2*aa
            assert eactual < score_bound
            c0 = r(6)-r(Q(1,3072))
            if mode == 'zero-rare':
                assert eschur < r(Q(1,10**40))
            else:
                assert eschur*eschur < c0*delta0
            assert eactual < (c0*(delta+bb)).sqrt()+2*aa
            amp = ht*blocks(ident*r(p).sqrt(),zero,zero,ident*r(q).sqrt())
            amp0 = hh*blocks(ident*r(p).sqrt(),zero,zero,ident*r(q).sqrt())
            assert abs(hs2(amp)-1) < r(Q(1,10**40))
            assert abs(hs2(amp0)-1) < r(Q(1,10**40))
            overlap = trace(adj(amp0)*amp)
            assert overlap > 1-aa*aa/2
            fidelity = None
            if p and q:
                sq0 = root(y0)
                fidelity = trace(root(sq0*yt*sq0))
                assert fidelity > 1-aa*aa/2
                assert ret_error < 2*(1-fidelity*fidelity).sqrt()
            report('actual-pair', dimension=n, t=tt, source=mode,
                   p=p, Delta_actual=delta, Delta_Schur=delta0,
                   loss_difference=delta-delta0, return_difference=ret_error,
                   actual_residual=eactual, Schur_residual=eschur,
                   root_fidelity=fidelity, purification_real_overlap=overlap)
            if n == 2 and tt == Q(1,16) and mode == 'faithful':
                nerror = tn(tensor(yt,yt)-tensor(y0,y0))
                assert nerror < 2*r(2).sqrt()*aa
                assert nerror < 2*(1-fidelity**4).sqrt()
                report('two-copy-trace-check', error=nerror,
                       fidelity_tensor_bound=2*(1-fidelity**4).sqrt(),
                       amplitude_tensor_bound=2*r(2).sqrt()*aa)


def obstruction():
    # Exact 2x2 root/log spectral formula, with faithful spectator padding.
    # Dimension 2 has core weight 1, dimensions 3,5 have weight 2/3,1/2.
    for n,w in ((2,Q(1)), (3,Q(2,3)), (5,Q(1,2))):
        for tt in (Q(1,10), Q(1,1000), Q(1,10**6)):
            t,p,q = r(tt),r(Q(1,2)),r(Q(1,2))
            a,b,d = t**4,t**3/2,t*t/2
            sep = ((a-d)**2+4*b*b).sqrt()
            hi = (a+d+sep)/2
            lo = (a*d-b*b)/hi
            slope = (hi.log()-lo.log())/(hi-lo)
            l11 = lo.log()+slope*(a-lo)
            l22 = lo.log()+slope*(d-lo)
            loss = r(w)*(p*t**4*((t**4).log()-l11)
                           +q/2*((t*t/2).log()-l22))
            loss0 = r(w)*q*r(2).log()/2
            g = (t**4+t*t/2+t**3).sqrt()
            dd,xx,ff = (t**4+t**3/2)/g,(t*t/2)/g,(t/2+t*t/2)/g
            ya, yb, yd = p*dd*dd+q*xx*xx, p*dd*t*xx+q*xx*ff, \
                         p*t*t*xx*xx+q*ff*ff
            y0a,y0b,y0d = p*t**4+q/4,q/4,q/4
            actual_error = r(w)*((ya-y0a-yd+y0d)**2+4*(yb-y0b)**2).sqrt()
            projection_bound = 2*r(w)*abs(y0a-ya)
            hs_error2 = r(w)*((dd-t*t)**2+(xx-r(Q(1,2)))**2
                              +(t*xx)**2+(ff-r(Q(1,2)))**2)
            assert actual_error > projection_bound
            assert loss > 0 and loss < loss0
            if tt == Q(1,10**6):
                assert abs(actual_error-r(w)*q/r(2).sqrt()) < r(Q(1,10**5))
                assert abs(hs_error2-r(w)*(1-1/r(2).sqrt())) < r(Q(1,10**5))
                assert loss < r(Q(1,10**9))
            report('obstruction-with-dimensional-change', dimension=n,
                   core_weight=w,t=tt, X_entry=r(w).sqrt()*xx,
                   H_difference_squared=hs_error2,
                   actual_return_difference=actual_error,
                   projection_lower_bound=projection_bound,
                   Delta_actual=loss, Delta_Schur=loss0,
                   required_kappa=1/(r(w)*t**4),
                   low_spectral_tail_hs=r(w).sqrt()/2)


def closing_pivots():
    # A genuinely complex 3x3 core shrinks inside a faithful 4x4 shape.
    # B=eps^(3/2) B0 ensures R*R<=S with the SAME kappa=1.
    a0,b0,c0,s0,rr0,kappa = fixture(3)
    n = 4
    for tt in (Q(1,8),Q(1,64),Q(1,1024)):
        t,eps = r(tt),r(tt**4)
        def pad(core,weight,last):
            return acb_mat([[core[i,j]*weight if i<3 and j<3 else
                             last if i==j==3 else 0
                             for j in range(n)] for i in range(n)])
        a = pad(a0,eps,1-eps)
        cc = pad(c0,eps,1-eps)
        b = pad(b0,eps*eps.sqrt(),0)
        s = cc-adj(b)*a.inv()*b
        rr = a.inv()*b
        # The spectator has zero bridge; restrict the nontrivial order
        # certificate to the shrinking core, leaving a positive spectator.
        positive(s-adj(rr)*rr)
        zero,ident=acb_mat(n,n),eye(n)
        h = blocks(root(a),root(a).inv()*b,zero,root(s))
        mm=blocks(a,b*t,adj(b)*t,cc*t*t)
        ht=root(mm)*blocks(ident,zero,zero,ident/t)
        aa=t*(3+(4/arb.pi())**2).sqrt()
        bb=t*(2+(1/(t*t)).log())+t*t*(1+(1+1/(t*t)).log())
        ll=log(mm)-blocks(log(a),zero,zero,log(s)+ident*(t*t).log())
        # Two spectator eigenvalues of L are exactly zero. Use the stronger
        # Frobenius upper bound instead of isolating that repeated zero.
        assert hs(ht-h)<aa and hs(ll)<bb
        report('closing-both-pivots-with-fixed-kappa',dimension=n,t=tt,
               core_weight=eps,kappa=1,A_min=positive(a),S_min=positive(s),
               amplitude=hs(ht-h),amplitude_bound=aa,
               log_norm_upper=hs(ll),log_bound=bb)


def main():
    pins = {'docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VIII.md': 'cba87d0a9f0c3f3f14889d2a5ab737d9bec783ecdcd1ab62ed71403f4a30a356', 'docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XI.md': '38b271b71dc72aef8a256483a30b1c1d59f0f0aa57d37034960ef90a49941ecb', 'docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md': '282890b934416962353142f9b9f95d6c84ca991f23bbcf394e1fed21c6c8ed1d', 'docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVII.md': 'bc46d2e4542b4312872bfe0f1ef95344396b41bef2cf65b0acae3ed9ee57c89f', 'docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XX.md': '8f46946bd0079af337ba758dd2a133d2e2a02e348c7486490e6e61f40d584d22', 'docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXII.md': '58a0c152baec7dd913020b437c8aa01e016fdcf04de8ce78003e6fa8bcf49eb7'}
    report('provenance', theory_commit=PIN, proof_sha256=INITIAL_HASH,
           pinned_manuscript_sha256=pins, precision_bits=ctx.prec,
           threads=ctx.threads, replay_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    for n in (2,3,5):
        run_fixture(n)
    closing_pivots()
    obstruction()
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == INITIAL_HASH
    report('PASS', dimensions=[2,3,4,5], all_source_modes=4,
           physical_scales=['1/4','1/16','1/64'],
           certified_full_matrix_integrals=2,
           frozen_input_unchanged=True)


if __name__ == '__main__':
    main()
