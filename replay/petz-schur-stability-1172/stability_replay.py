#!/usr/bin/env python3
"""New stability checks; Python 3 + python-flint, directed, one thread.

Run python3 -B stability_replay.py > stability-output.txt.
Uses the same publication owner's separately preserved complex arithmetic
helpers. Norm parameters below are certified HS upper bounds on the
operator norms; the analytic interpolation proof permits these bounds.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
from flint import ctx, arb, acb, acb_mat
import complex_replay as c

ctx.prec = 384
ctx.threads = 1
r, z, adj, root, log = c.r, c.c, c.adj, c.root, c.log
eye, hs, hs2, op, trace, tiny = c.eye, c.hs, c.hs2, c.op, c.trace, c.tiny


def matrix(blocks):
    d,n=len(blocks),blocks[0][0].nrows()
    return acb_mat([[blocks[i//n][j//n][i%n,j%n] for j in range(d*n)]
                    for i in range(d*n)])


def block_diag(blocks):
    zero=acb_mat(blocks[0].nrows(),blocks[0].nrows())
    return matrix([[blocks[i] if i==j else zero for j in range(len(blocks))]
                   for i in range(len(blocks))])


def params(eps,jj,d=2):
    ee=sum((eps**k for k in range(1,d)),r(0))
    j=sum((jj**k for k in range(1,d)),r(0))
    m=max(r(2),(j/ee).log().upper())
    ap=r(1).exp()*ee*(arb.pi()*m).sqrt()/2
    af=2*r(1).exp()*ee*((1+arb.pi()*m).log()/arb.pi()+r(Q(1,10)))
    bb=2*r(1).exp()*ee*m
    return ap,af,bb,m


def qubit():
    for n in (2,3):
        a,b,cc,s,rr,kappa=c.fixture(n)
        zero,ident=acb_mat(n,n),eye(n)
        ra,rs=root(a),root(s)
        h=c.blocks(ra,ra.inv()*b,zero,rs)
        tau=(a+cc)/2
        pp=acb_mat([[r(Q(2,5)),z(Q(1,20),Q(1,10))],
                    [z(Q(1,20),Q(-1,10)),r(Q(3,5))]])
        c.positive(pp)
        for tt in (Q(1,8),Q(1,128)):
            t=r(tt)
            mm=c.blocks(a,b*t,adj(b)*t,cc*t*t)
            ht=root(mm)*c.blocks(ident,zero,zero,ident/t)
            ll=log(mm)-c.blocks(log(a),zero,zero,log(s)+ident*(t*t).log())
            # HS gives rigorous upper parameters, independently of spectral gaps.
            kk,jj=hs(rr),hs(ra.inv()*b*rs.inv())
            eps=t*kk
            ap,af,bb,m=params(eps,jj)
            bd=2*eps*eps*(1+jj*jj/(eps*eps)).log()
            assert op(ll)<bb
            assert op(c.sub(ll,0,0,n))<bd and op(c.sub(ll,n,n,n))<bd
            assert hs(ht-h)<(2*t*t+4*eps).sqrt()
            for mode in ('block-diagonal','coherent-joint-diagonal-P','coherent-P'):
                if mode=='coherent-P':
                    p=pp
                    rho=c.tensor(p,tau)
                    entropy=trace(p*log(p))+trace(tau*log(tau))
                else:
                    p=c.diag([r(Q(2,5)),r(Q(3,5))])
                    rho=c.blocks(a*r(Q(2,5)),zero,zero,cc*r(Q(3,5)))
                    if mode=='coherent-joint-diagonal-P':
                        rho=c.blocks(a*r(Q(2,5)),b*z(0,Q(1,2)),
                                     -adj(b)*z(0,Q(1,2)),cc*r(Q(3,5)))
                    entropy=trace(rho*log(rho))
                ww=c.tensor(p,ident)
                amp=hs((ht-h)*c.tensor(root(p),ident))
                assert amp<ap and amp<af
                delta0=entropy-trace(p*log(p))-trace(rho*c.blocks(log(a),zero,zero,log(s)))
                delta=entropy-trace(p*log(p))+p[1,1].real*(t*t).log()-trace(rho*log(mm))
                deb=abs(delta-delta0)
                # The required off-diagonal TRACE norm (not its squared HS norm).
                cross=c.sub(rho,0,n,n)
                if mode=='block-diagonal':
                    crossnorm=r(0)
                    assert deb<bd
                else:
                    # Schatten 1 <= sqrt(n) Schatten 2 is a rigorous upper bound.
                    crossnorm=r(n).sqrt()*hs(cross)
                assert deb<bb and deb<bd+2*crossnorm*bb
                tiny(c.blocks(ident,zero,zero,ident/t)*mm*c.blocks(ident,zero,zero,ident/t)
                     -c.blocks(a,b,adj(b),cc))
                yd,y0=ht*ww*adj(ht),h*ww*adj(h)
                assert trace(yd).contains(1) and trace(y0).contains(1)
                fidelity=trace(root(root(y0)*yd*root(y0)))
                assert fidelity>1-min(ap,af)**2/2
                c.report('qubit-scale-invariant',dimension=n,t=tt,source=mode,
                         eps_upper=eps,J_upper=jj,amplitude=amp,
                         polar_bound=ap,Fourier_bound=af,
                         loss_difference=delta-delta0,first_order_bound=bb,
                         diagonal_bound=bd,root_fidelity=fidelity)


def multiscale():
    a,b,cc,s,rr,kappa=c.fixture(2)
    n,d=2,3
    zero,ident=acb_mat(n,n),eye(n)
    t1,t2,t3=a,cc,(3*a+2*cc)/5
    h=r(Q(1,20))
    f12=acb_mat([[0,z(1,1)],[z(1,-2),0]])/10
    f13=acb_mat([[z(1,1),z(0,1)],[z(2,-1),z(-1,-1)]])/10
    f23=acb_mat([[z(0,1),z(1,-1)],[z(-1,2),z(0,-1)]])/10
    l11=root(t1)
    l12,l13=l11.inv()*f12*h,l11.inv()*f13*h
    s2=t2*(1-hs2(l12))
    l22=root(s2)
    # Cancel the shared-row cross trace with the actual complex scalar.
    correction=(adj(l12)*l13).trace()
    l23=l22.inv()*(f23*h-ident*(correction/n))
    s3=t3*(1-hs2(l13)-hs2(l23))
    l33=root(s3)
    c.positive(s2); c.positive(s3)
    ll=matrix([[l11,l12,l13],[zero,l22,l23],[zero,zero,l33]])
    gram=adj(ll)*ll
    for i in range(d):
        assert c.sub(gram,i*n,i*n,n).trace().contains(1)
        for j in range(i+1,d):
            assert abs(c.sub(gram,i*n,j*n,n).trace())<r(Q(1,10**60))
    assert hs(l11*l12-l12*l11)>r(Q(1,10**8))
    gg=acb_mat([[3,0,0],[z(Q(1,10),Q(1,5)),2,0],
                [z(Q(1,20),Q(-1,10)),z(Q(1,10),Q(1,10)),1]])
    p=gg*adj(gg); p=p/trace(p)
    tau=(a+cc)/2
    rho=c.tensor(p,tau)
    ww=c.tensor(p,ident)
    for tt in (Q(1,4),Q(1,32),Q(1,256)):
        t=r(tt)
        dd=block_diag([ident,ident*t,ident*t**3])
        nn=block_diag([t1,s2*t*t,s3*t**6])
        nr=root(nn)
        theta=nr.inv()*ll*dd-eye(n*d)
        tilde=nr*theta*nr.inv()
        tiny(theta*theta*theta)
        eps,jj=hs(theta),hs(tilde)
        ap,af,bb,m=params(eps,jj,d)
        md=dd*gram*dd
        hd=root(md)*dd.inv()
        amp=hs((hd-ll)*c.tensor(root(p),ident))
        logdiff=log(md)-log(nn)
        assert amp<ap and amp<af and op(logdiff)<bb
        yd,y0=hd*ww*adj(hd),ll*ww*adj(ll)
        assert trace(yd).contains(1) and trace(y0).contains(1)
        delta0=trace(tau*log(tau))-trace(rho*block_diag([log(t1),log(s2),log(s3)]))
        delta=trace(tau*log(tau))+2*(p[1,1].real+3*p[2,2].real)*t.log()-trace(rho*log(md))
        assert abs(delta-delta0+trace(rho*logdiff))<r(Q(1,10**55))
        assert abs(delta-delta0)<bb
        for uu in (Q(0),Q(1,3),Q(1)):
            lp=eye(d*n)+theta*r(uu)
            kk=lp.inv()*theta
            tiny(kk-theta+theta*theta*r(uu))
            bu=root(adj(nr*lp)*(nr*lp))
            vu=nr*lp*bu.inv()
            tiny(adj(vu)*vu-eye(d*n))
            tiny(bu*kk*bu.inv()-adj(vu)*(nr*kk*nr.inv())*vu)
        c.report('multiscale-complex-coherent-P',retained_dimension=d,
                 environment_dimension=n,t=tt,exponents=[0,1,3],
                 eps_upper=eps,J_upper=jj,amplitude=amp,
                 polar_bound=ap,Fourier_bound=af,log_norm=op(logdiff),log_bound=bb,
                 loss_difference=delta-delta0,source_marginal=p.entries())


def sharp_orders():
    beta,zsource=r(Q(1,5)),r(Q(1,10))
    aa=r(Q(1,2)); ss=aa-beta*beta/aa
    k=beta/aa; jj=beta/(aa*ss).sqrt()
    for tt in (Q(1,10**3),Q(1,10**9),Q(1,10**18)):
        t=r(tt)
        mm=acb_mat([[aa,beta*t],[beta*t,aa*t*t]])
        lm=log(mm)
        l11=lm[0,0].real-aa.log()
        l22=lm[1,1].real-(t*t*ss).log()
        l12=lm[0,1].real
        global_ratio=(r(Q(1,4))*(l11+l22)+2*zsource*l12)/(t*(1/t).log())
        rare_ratio=l22/(t*t*(1/t).log())
        bd=2*(t*k)**2*(1+jj*jj/(t*k)**2).log()
        assert abs(l11)<bd and abs(l22)<bd
        if tt==Q(1,10**18):
            assert abs(global_ratio-4*zsource*beta/aa)<r(Q(1,100))
            assert abs(rare_ratio-2*(beta/aa)**2)<r(Q(1,100))
        c.report('different-sharp-source-orders',t=tt,
                 coherent_loss_ratio=global_ratio,coherent_ratio_limit=4*zsource*beta/aa,
                 diagonal_loss_ratio=rare_ratio,diagonal_ratio_limit=2*(beta/aa)**2)


def fourier():
    for vv in (Q(1,2),Q(1,8),Q(1,128)):
        v=r(vv)
        def integrand(w,analytic):
            return 1/((arb.pi()*v).sin()**2+(arb.pi()*w).sinh()**2).sqrt(analytic=analytic)
        main=acb.integral(integrand,0,1,abs_tol=r(Q(1,10**40)))
        assert main.imag.contains(0)
        tail=2*(-arb.pi()).exp()/(arb.pi()*(1-(-2*arb.pi()).exp()))
        bound=(1+arb.pi()/v).log()/arb.pi()+r(Q(1,10))
        assert main.real+tail<bound
        c.report('Fourier-multiplier-integrability',v=vv,
                 main_integral=main.real,tail_upper=tail,Cv_upper=bound)
    v=r(Q(1,2)); cutoff=r(100)
    for ww in (Q(0),Q(3,10),Q(2)):
        w=r(ww)
        def integrand(x,analytic):
            return ((1-v)*x).exp()/(1+x.exp())*(x*acb(0,-w)).exp()
        integral=acb.integral(integrand,-cutoff,cutoff,abs_tol=r(Q(1,10**35)))
        expected=arb.pi()/(arb.pi()*acb(v,w)).sin()
        tails=(-v*cutoff).exp()/v+(-(1-v)*cutoff).exp()/(1-v)
        assert abs(integral-expected)<tails+r(Q(1,10**25))
        c.report('Fourier-transform-normalization',frequency=ww,
                 finite_integral=integral,exact_transform=expected,tail_upper=tails)


def main():
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted((Path(__file__).parent/'author').glob('*.txt'))}
    c.report('new-proof-provenance',author_sha256=hashes,precision_bits=ctx.prec,
             threads=ctx.threads,replay_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    qubit(); multiscale(); sharp_orders(); fourier()
    c.report('PASS',new_analytic_estimates=True,Fourier_refinement='checked',
             coherent_source_order='first-order',block_diagonal_source_order='second-order')


if __name__=='__main__':
    main()
