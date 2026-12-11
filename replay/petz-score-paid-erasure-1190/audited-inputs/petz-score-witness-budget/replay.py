#!/usr/bin/env python3
"""Supplementary consistency checks only. No strict seed or expander-gap claim."""
import json
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(1250491)

def hs(a):
    return (a + a.conj().T) / 2

def spectral(a, function):
    w, u = np.linalg.eigh(hs(a))
    return (u * function(w)) @ u.conj().T

def root(a):
    return spectral(a, lambda w: np.sqrt(np.maximum(w, 0)))

def invroot(a):
    def fun(w):
        z = np.zeros_like(w)
        p = w > 1e-11
        z[p] = 1 / np.sqrt(w[p])
        return z
    return spectral(a, fun)

def log_supported(a):
    def fun(w):
        z = np.zeros_like(w)
        p = w > 1e-11
        z[p] = np.log(w[p])
        return z
    return spectral(a, fun)

def norm1(a):
    return float(np.sum(np.abs(np.linalg.eigvalsh(hs(a)))))

def relative(a, b):
    wb, ub = np.linalg.eigh(hs(b))
    kernel = ub[:, wb <= 1e-11]
    assert np.linalg.norm(a @ kernel) < 1e-9
    return float(np.trace(a @ (log_supported(a) - log_supported(b))).real)

def marginal(a, n):
    return np.trace(a.reshape(2, n, 2, n), axis1=1, axis2=3)

def envsum(a, b, r, n):
    out = np.zeros((2 * (r + n), 2 * (r + n)), dtype=complex)
    for i in range(2):
        for j in range(2):
            out[i*(r+n):i*(r+n)+r,j*(r+n):j*(r+n)+r] = a[i*r:(i+1)*r,j*r:(j+1)*r]
            out[i*(r+n)+r:(i+1)*(r+n),j*(r+n)+r:(j+1)*(r+n)] = b[i*n:(i+1)*n,j*n:(j+1)*n]
    return out

def unitary(d):
    q, rr = np.linalg.qr(rng.normal(size=(d,d)) + 1j*rng.normal(size=(d,d)))
    return q @ np.diag(np.diag(rr) / np.abs(np.diag(rr)))

def involution(d):
    n = 4*d
    dd = np.kron(np.diag([-.75,-.25,.25,.75]), np.eye(d))
    c4 = np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]]) / np.sqrt(3)
    vl = np.zeros((n,n), complex)
    for j,v in enumerate([np.eye(d),unitary(d),unitary(d),np.eye(d)]):
        vl[j*d:(j+1)*d,j*d:(j+1)*d] = v
    uu = np.kron(c4,np.eye(d)) @ vl
    cc = root(np.eye(n)-dd@dd) @ uu
    ss = np.block([[dd,cc],[cc.conj().T,-uu.conj().T@dd@uu]])
    assert np.linalg.norm(ss@ss-np.eye(2*n)) < 1e-10
    assert np.linalg.norm(marginal(ss,n)) < 1e-10
    return ss

def kraus(r,n):
    vs=[]
    keep=np.zeros((r+1,r+n));keep[:r,:r]=np.eye(r);vs.append(keep)
    for a in range(n):
        v=np.zeros((r+1,r+n));v[-1,r+a]=1;vs.append(v)
    assert np.linalg.norm(sum(v.T@v for v in vs)-np.eye(r+n)) < 1e-12
    return [np.kron(np.eye(2),v) for v in vs]

def fixture(kind, d, eps):
    n=4*d
    if kind in ('diagonal','singular'):
        theta=.1
        ah=np.diag([.2,.7]);bh=np.diag([.45,.45]);r=1
        if kind=='singular':
            r=2
            ah=np.kron(ah,np.diag([1.,0.]));bh=np.kron(bh,np.diag([1.,0.]))
    else:
        theta=.02;r=2
        q=np.array([[.5,.2],[.2,.5]],complex)
        ll=np.diag([.4,1.6]);p=root(q)@ll@root(q)
        xx=np.array([[0,1],[1,0]],complex);zz=np.diag([1,-1])
        ah=np.kron(p-theta*np.eye(2)/2,np.eye(2)/2)+.001*np.kron(zz,xx)
        bh=np.kron(q-theta*np.eye(2)/2,np.eye(2)/2)+.001*np.kron(xx,zz)
    sn=involution(d)
    hn=(np.eye(2*n)+eps*sn)/(2*n);kn=np.eye(2*n)/(2*n)
    rho=envsum(ah,theta*hn,r,n);sig=envsum(bh,theta*kn,r,n)
    assert np.linalg.eigvalsh(hs(rho)).min()>-1e-11
    assert np.linalg.eigvalsh(hs(sig)).min()>-1e-11
    p=marginal(rho,r+n);q=marginal(sig,r+n)
    ll=invroot(q)@p@invroot(q)
    assert np.linalg.norm(ll-np.diag(np.diag(ll)))<1e-10
    lm,lp=np.linalg.eigvalsh(ll);g=lp-lm
    assert 1-lm>=.25-1e-10 and lp-1>=.25-1e-10 and g>=1-1e-10
    klist=kraus(r,n)
    channel=lambda a:sum(k@a@k.conj().T for k in klist)
    rt=channel(rho);st=channel(sig)
    assert np.linalg.norm(marginal(rt,r+1)-p)<1e-10
    assert np.linalg.norm(marginal(st,r+1)-q)<1e-10
    y=root(sig)@np.kron(ll,np.eye(r+n))@root(sig)
    yt=root(st)@np.kron(ll,np.eye(r+1))@root(st)
    assert np.linalg.norm(channel(y)-yt)<1e-10
    sti=invroot(st)
    reverse=lambda z:root(sig)@sum(k.conj().T@sti@z@sti@k for k in klist)@root(sig)
    assert np.linalg.norm(reverse(st)-sig)<1e-10
    assert np.linalg.norm(reverse(yt)-y)<1e-10
    de=relative(rho,sig)-relative(p,q)
    dt=relative(rt,st)-relative(p,q)
    e=norm1(rho-y);et=norm1(rt-yt);ell=e-et
    debit=theta*((1+eps)*np.log1p(eps)+(1-eps)*np.log1p(-eps))/2
    qdec=norm1(rho-reverse(rt))
    actual_v=norm1(np.eye(2*n)+eps*sn-np.kron(ll,np.eye(n)))/(2*n)
    exact_v=sum(np.sqrt(g*g+4*g*eps*s+4*eps*eps) for s in [-.75,-.25,.25,.75])/8
    assert abs(actual_v-exact_v)<1e-10
    assert abs(ell-theta*(exact_v-g/2))<1e-10
    assert abs((de-dt)-debit)<1e-10
    assert abs(qdec-theta*eps)<1e-10
    assert ell>0 and ell<=theta*44/61*eps*eps+1e-10
    gain=(et*et-6*dt)-(e*e-6*de)
    assert gain>=theta*eps*eps*7/61-1e-10
    assert dt>0 and de>dt
    # These examples are below six; they are not strict-score seeds.
    assert e*e/de<6
    return dict(kind=kind,d=d,epsilon=eps,g=float(g),input_score=e*e/de,
                output_score=et*et/dt,Delta=de,Delta_T=dt,debit=de-dt,
                witness_loss=ell,decoder_error=qdec,surplus_gain=gain,
                guaranteed_gain=theta*eps*eps*7/61,
                retained_noncommutator=float(np.linalg.norm(p@q-q@p)))

def lemma_checks():
    count=0
    max_ratio=0
    for n in [1,2,4]:
        for _ in range(8):
            aa=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            dd=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            a=.3;b=.7
            aa=aa@aa.conj().T+a*np.eye(n);dd=dd@dd.conj().T+b*np.eye(n)
            bb=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            hh=np.block([[aa,bb],[bb.conj().T,-dd]])
            excess=norm1(hh)-np.trace(aa+dd).real
            bound=2*np.linalg.norm(bb,'fro')**2/(a+b)
            assert 0<excess<=bound+1e-9
            max_ratio=max(max_ratio,float(excess/bound));count+=1
    return {'checked':count,'max_excess_to_bound':max_ratio}

assert F(11,16)/(1-F(3,2)*F(1,32))==F(44,61)
assert 3-4*F(44,61)==F(7,61)
records=[fixture(kind,d,eps) for kind in ['diagonal','coherent','singular']
         for d in [1,2,3] for eps in [1/1024,1/128,1/32]]
print(json.dumps({'status':'passed','scope':'supplementary numerical checks only; no strict seed or expander gap tested',
 'numpy':np.__version__,'exact_constants':{'kappa':'44/61','surplus':'7/61'},
 'lemma':lemma_checks(),'fixtures':records},indent=2,allow_nan=False))
