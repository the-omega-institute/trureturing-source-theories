#!/usr/bin/env python3
"""Offline standard-library corroboration of XXII 1190--1193.

Run: python3 -I -B replay-stdlib.py
Exact rational identities and independent real symmetric matrix fixtures.
The original NumPy/SymPy replay and its complex fixtures remain in replay.py.
Neither numerical replay proves all-size claims or the inherited expander gap.
"""
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parent


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def eye(n):
    return [[float(i == j) for j in range(n)] for i in range(n)]


def diag(xs):
    return [[x if i == j else 0.0 for j in range(len(xs))] for i, x in enumerate(xs)]


def transpose(a):
    return [list(x) for x in zip(*a)]


def mul(a, b):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]


def scale(c, a):
    return [[c*x for x in row] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def sub(a, b):
    return add(a, scale(-1, b))


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def hs2(a):
    return sum(x*x for row in a for x in row)


def kron(a, b):
    return [[x*y for x in ar for y in br] for ar in a for br in b]


def eig(a):
    """Symmetric Jacobi rotations; verify every decomposition by residual."""
    n = len(a)
    d, v = [row[:] for row in a], eye(n)
    for _ in range(100*n*n):
        p, q = max(((i, j) for i in range(n) for j in range(i+1, n)),
                   key=lambda ij: abs(d[ij[0]][ij[1]]))
        if abs(d[p][q]) < 2e-15:
            break
        tau = (d[q][q]-d[p][p])/(2*d[p][q])
        t = math.copysign(1.0, tau)/(abs(tau)+math.hypot(1.0, tau))
        c, s = 1/math.sqrt(1+t*t), t/math.sqrt(1+t*t)
        z = d[p][q]
        d[p][p] -= t*z
        d[q][q] += t*z
        d[p][q] = d[q][p] = 0.0
        for k in range(n):
            if k not in (p, q):
                x, y = d[k][p], d[k][q]
                d[k][p] = d[p][k] = c*x-s*y
                d[k][q] = d[q][k] = s*x+c*y
            x, y = v[k][p], v[k][q]
            v[k][p], v[k][q] = c*x-s*y, s*x+c*y
    else:
        raise AssertionError('Jacobi convergence')
    values = [d[i][i] for i in range(n)]
    require(hs2(sub(mul(a, v), mul(v, diag(values)))) < 1e-24, 'spectral residual')
    require(hs2(sub(mul(transpose(v), v), eye(n))) < 1e-24, 'spectral orthogonality')
    return values, v


def fun(a, f):
    w, v = eig(a)
    require(min(w) > -1e-11, 'positive matrix for supported functional calculus')
    return mul(mul(v, diag([f(x) if x > 1e-12 else 0.0 for x in w])), transpose(v))


def tn(a):
    return sum(abs(x) for x in eig(a)[0])


def rel(a, b):
    return trace(mul(a, sub(fun(a, math.log), fun(b, math.log))))


def ptr(a, n):
    return [[sum(a[i*n+k][j*n+k] for k in range(n)) for j in range(2)] for i in range(2)]


def embed(h, t, r, n):
    out = scale(0, eye(2*(r+n)))
    for a, ids in [(h, [i*(r+n)+j for i in range(2) for j in range(r)]),
                   (t, [i*(r+n)+r+j for i in range(2) for j in range(n)])]:
        for i, ii in enumerate(ids):
            for j, jj in enumerate(ids):
                out[ii][jj] = a[i][j]
    return out


def close(a, b, label, tolerance=2e-10):
    err = math.sqrt(hs2(sub(a, b))) if isinstance(a, list) else abs(a-b)
    require(err < tolerance, label)


def conjugate(v, a):
    return mul(mul(v, a), transpose(v))


def rotation(t):
    return [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]


def exact_checks():
    # Rational coefficient comparisons: spectral-square and optimized quadratic.
    for al, be in [(F(1,2),F(1,2)), (F(3,4),F(3,2)), (F(1,7),F(11,5))]:
        g, c, d = al+be, al-be, F(1,5)
        b = d*c/(2*al*be)
        require(d*d+c*d*b-al*be*b*b == g*g*d*d/(4*al*be), 'optimizer value')
        require(c*d-2*al*be*b == 0, 'optimizer derivative')
        require(-g*g*b*b+4*(d+c*b/2)**2 == 4*(d*d+c*d*b-al*be*b*b), 'spectral square')
        require((g*d*d/(4*al*be))/(d*d/2) == g/(2*al*be), 'local ratio')
        require(be/g+al/g == 1 and (1-al)*be/g+(1+be)*al/g == 1, 'full marginal normalization')
    ep = F(1,32)
    require(F(11,16)/(1-F(3,2)*ep) == F(44,61), 'tracial coefficient')
    require(3-4*F(44,61) == F(7,61), 'tracial surplus reserve')
    require(2-F(23,2)*ep-F(9,4)*ep*ep == F(6711,4096), 'coherent reserve')
    require(F(6711,4096) > F(4,3)*(1+ep), 'strict coherent criterion')
    # Exact centered involution at n=2, without floating diagonalization.
    z = [[1,0],[0,-1]]
    f = kron([[0,1],[1,0]], z)
    require(mul(f,f) == eye(4) and ptr(f,2) == [[0,0],[0,0]], 'centered involution')
    return {'status':'passed', 'method':'Fraction coefficient identities at three rational likelihoods; general symbolic proof is in append.txt and original replay.py',
            'sharp_ratio':'(alpha+beta)/(2 alpha beta)', 'surplus_comparator_sharpness':False}


def fixtures():
    rng = random.Random(20261212)
    x, z = [[0.,1.],[1.,0.]], diag([1.,-1.])

    def centered(n):
        a = [[rng.uniform(-1,1) for _ in range(2*n)] for _ in range(2*n)]
        a = scale(.5, add(a, transpose(a)))
        a = sub(a, kron(ptr(a,n), scale(1/n,eye(n))))
        return scale(1/max(1, max(abs(v) for v in eig(a)[0])), a)

    rows = []
    cases = [('tracial',4,'plain'), ('tracial',4,'singular'), ('coherent',2,'plain'),
             ('coherent',3,'correlated'), ('coherent',2,'singular'),
             ('equal',2,'plain'), ('near_equal',2,'correlated')]
    for kind, n, style in cases:
        theta, ep = .1, .01
        if kind == 'tracial' and style == 'plain':
            p0, q0, ep = diag([.25,.75]), scale(.5,eye(2)), 1/32
        else:
            p0, q0 = diag([1/6,5/6]), diag([2/3,1/3])
        r = 1 if style == 'plain' else 2
        tau = [[1.]] if r == 1 else diag([1.,0.] if style == 'singular' else [.6,.4])
        ah, bh = kron(sub(p0,scale(theta/2,eye(2))),tau), kron(sub(q0,scale(theta/2,eye(2))),tau)
        if r == 2:
            # A common orthogonal entangler preserves shared singular support;
            # independent retained rotations create genuinely noncommuting P,Q.
            ent = eye(4)
            t = .025
            ent[0][0] = ent[3][3] = math.cos(t)
            ent[0][3], ent[3][0] = -math.sin(t), math.sin(t)
            ah = conjugate(ent, conjugate(kron(rotation(.035),eye(r)),ah))
            bh = conjugate(ent, conjugate(kron(rotation(-.02),eye(r)),bh))
        p, q = add(ptr(ah,r),scale(theta/2,eye(2))), add(ptr(bh,r),scale(theta/2,eye(2)))
        invq = fun(q, lambda v:1/math.sqrt(v))
        likelihood = mul(mul(invq,p),invq)
        lv, orient = eig(likelihood)
        if lv[0] > lv[1]:
            lv.reverse()
            orient = [row[::-1] for row in orient]
        al, be = 1-lv[0], lv[1]-1
        g = al+be
        if kind == 'tracial':
            d0 = diag([-.75,-.25,.25,.75])
            root = fun(sub(eye(4),mul(d0,d0)),math.sqrt)
            c4 = scale(1/math.sqrt(3), [[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
            off, bot = mul(root,c4), scale(-1,mul(mul(transpose(c4),d0),c4))
            a = [d0[i]+off[i] for i in range(4)]+[transpose(off)[i]+bot[i] for i in range(4)]
            b = scale(0,a)
            close(mul(a,a),eye(8),'hard involution')
            require(min(al,be)>=.25 and g>=1-1e-12,'actual tracial likelihood')
        elif kind == 'coherent' and style == 'plain':
            a,b = kron(z,z),kron(x,z)
        else:
            b = centered(n)
            a = [row[:] for row in b] if kind == 'equal' else centered(n)
            if kind == 'near_equal':
                a = add(scale(1-1e-4,b),scale(1e-4,a))
        close(ptr(a,n),scale(0,eye(2)),'centered A')
        close(ptr(b,n),scale(0,eye(2)),'centered B')
        u, s = add(eye(2*n),scale(ep,a)),add(eye(2*n),scale(ep,b))
        o = kron(orient,eye(n))
        rho = embed(ah,scale(theta/(2*n),conjugate(o,u)),r,n)
        sigma = embed(bh,scale(theta/(2*n),conjugate(o,s)),r,n)
        ks = []
        k = [[float(i==j) for j in range(r+n)] for i in range(r+1)]
        k[r] = [0.]*(r+n)
        ks.append(kron(eye(2),k))
        for j in range(n):
            k = [[0.]*(r+n) for _ in range(r+1)]
            k[r][r+j] = 1.
            ks.append(kron(eye(2),k))
        total = scale(0,eye(2*(r+n)))
        for k in ks:
            total = add(total,mul(transpose(k),k))
        close(total,eye(2*(r+n)),'CPTP Kraus completeness')

        def channel(v):
            out = scale(0,eye(2*(r+1)))
            for k in ks:
                out = add(out,conjugate(k,v))
            return out

        rt,st = channel(rho),channel(sigma)
        for v,nv,w,label in [(rho,r+n,p,'P'),(sigma,r+n,q,'Q'),(rt,r+1,p,'output P'),(st,r+1,q,'output Q')]:
            close(ptr(v,nv),w,label)
        sy,syt = fun(sigma,math.sqrt),fun(st,math.sqrt)
        y,yt = mul(mul(sy,kron(likelihood,eye(r+n))),sy),mul(mul(syt,kron(likelihood,eye(r+1))),syt)
        close(trace(y),1.,'full input return normalization')
        close(trace(yt),1.,'full output return normalization')
        e,et = tn(sub(rho,y)),tn(sub(rt,yt))
        gap,gapt = rel(rho,sigma)-rel(p,q),rel(rt,st)-rel(p,q)
        debit,loss = gap-gapt,e-et
        close(debit,theta*rel(scale(1/(2*n),u),scale(1/(2*n),s)),'actual entropy debit')
        require(gapt>0 and gap>0,'positive actual gaps')
        root = fun(s,math.sqrt)
        h = sub(u,mul(mul(root,kron(diag(lv),eye(n))),root))
        zz = [row[n:] for row in root[:n]]
        close(sum(h[i][i] for i in range(n)),al*n-g*hs2(zz),'signed minus trace')
        close(sum(h[i][i] for i in range(n,2*n)),-be*n+g*hs2(zz),'signed plus trace')
        close(loss,theta*(tn(h)/(2*n)-g/2),'signed residual loss')
        rh = fun(bh,math.sqrt)
        yh = mul(mul(rh,kron(likelihood,eye(r))),rh)
        close(et,tn(sub(ah,yh))+theta*g/2,'actual head contribution')
        close(trace(y)-trace(yh),theta*trace(likelihood)/2,'return tail mass')
        drift = tn(sub(channel(y),yt))
        gain = et*et-e*e+6*debit
        if kind == 'tracial':
            require(0<loss<=theta*(44/61)*ep*ep+1e-12,'tracial quadratic loss')
            require(gain>=(7/61)*theta*ep*ep-1e-12,'tracial gain')
            close(channel(y),yt,'tracial benchmark transport')
            inv = fun(st,lambda w:1/math.sqrt(w))
            supported = mul(mul(inv,rt),inv)
            pull = scale(0,eye(len(sigma)))
            for k in ks:
                pull = add(pull,conjugate(transpose(k),supported))
            decoded = mul(mul(sy,pull),sy)
            close(tn(sub(rho,decoded)),theta*ep,'linear tracial source error')
        else:
            k = 2+2*max(al,be)
            cc = g-2*k*ep-(abs(al-be)+g*ep)**2/g
            require(min(al,be)>k*ep and cc>4*(1+ep)/3,'actual coherent criterion')
            require(max(loss,0)<=2*(1+ep)*debit/cc+2e-12,'coherent loss/debit')
            require(gain>=(6-8*(1+ep)/cc)*debit-2e-12,'coherent surplus')
            hh = hs2(sub(a,b))
            require(theta*ep*ep*hh/(4*n*(1+ep))-2e-12<=debit<=theta*ep*ep*hh/(4*n*(1-ep))+2e-12,'Hessian bounds')
            if kind == 'coherent' and style == 'plain':
                require(hs2(sub(mul(a,b),mul(b,a)))>1 and drift>1e-7,'noncommutation and benchmark drift')
            if kind == 'equal':
                require(abs(debit)<2e-12 and loss<=2e-12,'zero debit endpoint')
        rows.append(dict(kind=kind,head=style,r=r,n=n,cap=r+1,alpha=al,beta=be,
                         noncommuting_PQ=hs2(sub(mul(p,q),mul(q,p)))>1e-18,
                         loss=loss,debit=debit,output_gap=gapt,benchmark_drift=drift,
                         surplus_gain=gain,input_score=e*e/gap,output_score=et*et/gapt,
                         debit_exactly_zero=(kind=='equal')))
    return rows


def packet_checks():
    manifest = json.loads((ROOT/'packet-manifest.json').read_text())
    for row in manifest['files']:
        b = (ROOT/row['path']).read_bytes()
        require(len(b)==row['bytes'] and hashlib.sha256(b).hexdigest()==row['sha256'],'packet bytes '+row['path'])
    return dict(status='passed',files=len(manifest['files']),manifest_self_authenticated=False)


def main():
    result = dict(status='passed',packet=packet_checks(),exact_rational_checks=exact_checks(),
                  physical_fixtures=fixtures(),dependencies='Python standard library only',
                  qualification='Floating-point corroboration on real symmetric fixtures, not directed intervals, a kernel proof, all-size verification or an expander certificate. A=B raw debit includes roundoff. General complex noncommuting claims rest on the preserved analytic proof; the original replay separately exercises complex fixtures.',
                  rank_scope='Retained rank two; supplied unbounded head dimension r; cap r+1. No uniform k(eta), above-six seed or sharp surplus comparator.')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
