"""One-process verification; outputs only in this assigned directory.

Finite checks support the analytic proof. Small-T physical fixtures use
DIAGNOSTIC ridges, not nonempty original low-band/asymptotic certificates.
No author checker is imported. No network, builds, or external writes.
"""
import hashlib
import json
import os
import subprocess
import time
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('PYTHONDONTWRITEBYTECODE', '1')
ROOT = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '1105aa3e4ac98693e9ed570ce4c927d17914d563'


def source_checks():
    out = []
    for suffix in ('', '_CONTINUATION_I', '_CONTINUATION_II'):
        name = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS'+suffix+'.md'
        data = subprocess.check_output(
            ['git', 'show', PIN+':'+name], cwd=REPO,
            env={**os.environ, 'GIT_NO_LAZY_FETCH': '1', 'GIT_OPTIONAL_LOCKS': '0'})
        assert (REPO/name).read_bytes() == data
        if suffix == '_CONTINUATION_II':
            for anchor in (b'## 115.', b'## 116.', b'## 117.', b'117.6', b'111.23'):
                assert anchor in data
        out.append(dict(path=name, bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
                        working_bytes_match_pin=True))
    return dict(commit=PIN, volumes=out)


def rate_checks():
    emax = F(158,3110321)
    gamma, eta, alpha_lower = F(917,17910000), F(571,5970000), F(3,512)
    px = F(13814,13819)*F(224336663936,5635986328125)
    assert px == F(3098986675611904,77883695068359375)
    bern_lower_twice_per_seven = (px-F(1,100))**2/(7*px*(1-px))
    assert gamma>emax and eta>emax and alpha_lower>2*emax
    assert bern_lower_twice_per_seven>F(331819,100000000)>emax
    # Auxiliary complex physical norm bounds, from the literal chart.
    entry_lower=F(8,25)-F(1,225)*F(9,16)*F(4,5)**2
    assert entry_lower == F(199,625)
    imag_bound=F(1,225)*F(9,8)*F(4,5)
    assert imag_bound == F(1,250)
    growth=3*imag_bound**2/(4*entry_lower)
    assert growth==F(3,79600)
    assert F(1,7500)-growth==eta
    # Exact scalar Wiener scaling and high-sector weight.
    scalar=0
    for a in (F(1,17), F(1,3), F(2,3)):
        for c in (F(1,19), F(1,4)):
            d=a*c/7
            for t in (F(1), F(1,16), F(3,1000)):
                w=t*d*d/((a+t)*(c+t))
                scaled=t*(d/64)**2/((a/64+t)*(c/64+t))
                reference=F(1,64)*(64*t)*d*d/((a+64*t)*(c+64*t))
                assert scaled==reference
                assert t/((a+t)*(c+t))<=1/max(a,c)
                scalar+=2
    return dict(gamma_minus_Emax=str(gamma-emax), eta_minus_Emax=str(eta-emax),
                alpha_lower_minus_2Emax=str(alpha_lower-2*emax),
                twice_bad_entropy_rate_lower=str(bern_lower_twice_per_seven),
                entry_lower=str(entry_lower), growth_upper=str(growth),
                exact_scalar_assertions=scalar)


def deletion_checks():
    import sympy as s
    I=s.eye(3)
    def adj(x): return x.conjugate().T
    def outer(v): return v*adj(v)
    def frob(x): return s.simplify(s.trace(adj(x)*x))
    # Genuine noncommuting rational positive operators and positive increments.
    v=s.Matrix([1,s.I,2])/7
    w=s.Matrix([2,1,-s.I])/9
    r=s.Matrix([s.I,1,1])/11
    q0=outer(v)+outer(w)
    q1=outer(w)+outer(r)
    inc0=outer(s.Matrix([1,2,s.I])/13)
    inc1=outer(s.Matrix([2,s.I,1])/17)
    assert q0*q1!=q1*q0
    # Two contractions, including a physical orthogonal projection.
    pg=I-outer(s.Matrix([1,1,1]))/3
    assert pg*pg==pg and pg==adj(pg)
    k=s.Matrix([[0, s.Rational(1,2),0],[s.Rational(1,3),0,0],[0,0,s.Rational(1,4)]])
    cases=[]
    for kk in (I,pg,k):
        for t in (s.Rational(1),s.Rational(1,7),s.Rational(1,10000)):
            def f(q): return q*(q+t*I).inv()
            def score(a,c): return s.simplify(t*s.trace(f(a)*kk*f(c)*adj(kk)))
            lower=score(q0,q1)
            upper=score(q0+inc0,q1+inc1)
            gap=s.simplify(upper-lower)
            budget=s.trace(inc0+inc1)
            assert gap.is_Rational and 0<=gap<=budget
            # Synthesis push-through exact, with K not commuting with Q.
            z=s.Matrix.hstack(v,w)
            y=s.Matrix.hstack(w,r)
            a,c,d=adj(z)*z,adj(y)*y,adj(z)*kk*y
            synth=s.simplify(t*s.trace((a+t*s.eye(2)).inv()*d*(c+t*s.eye(2)).inv()*adj(d)))
            assert synth==lower
            cases.append(dict(t=str(t),gap=str(gap),budget=str(budget)))
    return dict(noncommuting=True, contraction_cases=3, exact_controls=cases)


def physical_checks():
    import sympy as s
    import numpy as np
    from flint import acb, arb, acb_mat, ctx
    ctx.prec,ctx.threads=256,1
    field=s.QQ.algebraic_field(s.sqrt(3),s.I)
    zero,one=field.zero,field.one
    def cv(x): return field.from_sympy(s.expand(x))
    def cj(x): return cv(s.conjugate(field.to_sympy(x)))
    omega=(-1+s.I*s.sqrt(3))/2
    charts={}
    for delta,sigma in ((0,1),(0,-1),(1,1)):
        for i in range(3):
            for j in range(3):
                base=s.Rational(74+3*(i==j),225)
                skew=sigma*(1-delta)*s.sin(2*s.pi*(i-j)/3)/225
                pos=(1+delta)*omega**(i+j)/450
                charts[delta,sigma,3*i+j]={-1:cv(s.conjugate(pos)),0:cv(base+skew),1:cv(pos)}
    def block_counts(length,v):
        states={(v,(0,)*9):1}
        for _ in range(length):
            nxt=Counter()
            for (old,n),count in states.items():
                for new in range(3):
                    m=list(n);m[3*new+old]+=1
                    nxt[new,tuple(m)]+=count
            states=nxt
        return {n:count for (end,n),count in states.items() if end==v}
    def counts(lengths,vertices):
        out={(0,)*9:1}
        for ell,v in zip(lengths,vertices):
            nxt=Counter()
            for n,a in out.items():
                for m,b in block_counts(ell,v).items():
                    nxt[tuple(x+y for x,y in zip(n,m))]+=a*b
            out=nxt
        return out
    def poly(n,delta,sigma,inds):
        p={0:one}
        for e,nn in enumerate(n):
            for _ in range(nn//2):
                nxt={}
                for k,a in p.items():
                    for l,b in charts[delta,sigma,e].items():
                        nxt[k+l]=nxt.get(k+l,zero)+a*b
                p=nxt
        return [p.get(k,zero) for k in inds]
    def zmat(n,m): return [[zero for _ in range(m)] for _ in range(n)]
    def components(x):
        re,im=s.expand(field.to_sympy(x)).as_real_imag()
        return [str(re.coeff(s.sqrt(3),0)),str(re.coeff(s.sqrt(3))),
                str(im.coeff(s.sqrt(3),0)),str(im.coeff(s.sqrt(3)))]
    def ball(x):
        a,b,c,d=[arb(q) for q in components(x)]
        return acb(a+b*arb(3).sqrt(),c+d*arb(3).sqrt())
    def bm(x): return acb_mat([[ball(y) for y in row] for row in x])
    def adj(x): return acb_mat([[x[j,i].conjugate() for j in range(x.nrows())] for i in range(x.ncols())])
    def eye(n): return acb_mat([[int(i==j) for j in range(n)] for i in range(n)])
    def score(a,c,d,t):
        return (t*((a+t*eye(a.nrows())).inv()*d*(c+t*eye(c.nrows())).inv()*adj(d)).trace()).real
    def torus_value(delta,sigma,theta):
        return np.array([[(74+3*(i==j)+sigma*(1-delta)*np.sin(2*np.pi*(i-j)/3)
                            +(1+delta)*np.cos(theta+2*np.pi*(i+j)/3))/225
                          for j in range(3)] for i in range(3)])
    fixtures=[]
    # Same total T, distinct true-block patterns and different closed endpoints.
    for lengths,vertices in (([8],[0]),([4,4],[0,1]),([2,2,2,2],[0,1,2,0])):
        tt,bb=sum(lengths),len(lengths)
        allcounts=counts(lengths,vertices)
        even={n:m for n,m in allcounts.items() if not any(x%2 for x in n)}
        fullinds=list(range(-tt//2,tt//2+1))
        inds=[k for k in fullinds if abs(k)<=1 and k not in {tt//2,tt//2-1,-tt//2,-tt//2+1}]
        nf=len(fullinds)
        h,br,c,d,dminus=[zmat(nf,nf) for _ in range(5)]
        for n,multiplicity in even.items():
            plus=poly(n,0,1,fullinds);minus=poly(n,0,-1,fullinds);alt=poly(n,1,1,fullinds)
            factor=field.convert(s.QQ(multiplicity,3**bb))
            for mat,left,right in ((h,plus,plus),(br,plus,minus),(c,alt,alt),(d,plus,alt),(dminus,minus,alt)):
                for i,x in enumerate(left):
                    for j,y in enumerate(right):
                        mat[i][j]+=factor*cj(x)*y
        assert d==dminus
        half=field.convert(s.QQ(1,2))
        a=[[half*(x+y) for x,y in zip(ar,br)] for ar,br in zip(h,br)]
        assert all(a[i][j]==cj(a[j][i]) and c[i][j]==cj(c[j][i]) for i in range(nf) for j in range(nf))
        choose=[fullinds.index(k) for k in inds]
        sub=lambda m:[[m[i][j] for j in choose] for i in choose]
        af,cf,df=map(bm,(a,c,d));ac,cc,dc=map(bm,(sub(a),sub(c),sub(d)))
        # The trace deletion is a sum of discarded physical column squared norms.
        trace_budget=sum((a[i][i]+c[i][i] for i in range(nf) if i not in choose),zero)
        budget=ball(trace_budget).real
        controls=[]
        for tq in ('1','1/16','1/1000'):
            t=arb(tq)
            sf,sc=score(af,cf,df,t),score(ac,cc,dc,t)
            gap=sf-sc
            assert gap>0 and gap<budget
            controls.append(dict(diagnostic_t=tq,full=str(sf),central=str(sc),gap=str(gap),budget=str(budget)))
        # Direct legal-count sum equals the ONE global 512-character filter.
        # Every sign is reused unchanged across all true blocks.
        theta,phi=0.31,1.17
        q0,q1=torus_value(0,1,theta),torus_value(1,1,phi)
        transfer=np.sqrt(q0*q1)
        direct=0.0
        for n,mult in even.items():
            direct+=mult*np.prod(transfer.reshape(-1)**np.array(n))/3**bb
        filt=0.0
        for mask in range(512):
            signs=np.array([1 if mask>>e&1 else -1 for e in range(9)]).reshape(3,3)
            val=1.0
            for ell,v in zip(lengths,vertices):
                val*=np.linalg.matrix_power(signs*transfer,ell)[v,v]
            filt+=val/(512*3**bb)
        assert abs(direct-filt)<1e-15
        unsigned=np.prod([np.linalg.matrix_power(transfer,ell)[v,v] for ell,v in zip(lengths,vertices)])/3**bb
        # At short T the theoretical gap bound is loose; the identity is exact
        # up to the explicitly diagnostic machine arithmetic here.
        expected_hash_input=[[q for row in m for x in row for q in components(x)] for m in (sub(a),sub(c),sub(d))]
        gramhash=hashlib.sha256(json.dumps(expected_hash_input).encode()).hexdigest()
        fixtures.append(dict(supply=lengths,closed_vertices=vertices,total_even_cells=len(even),
                             full_labels=fullinds,original_central_labels=inds,
                             central_gram_sha256=gramhash,
                             nonreal_central_source_entries=sum(not dc[i,j].imag.contains(0) for i in range(dc.nrows()) for j in range(dc.ncols())),
                             direct_global_parity_value=direct,character_filter_value=filt,
                             unsigned_transfer_value=unsigned,deletion_controls=controls))
    return dict(precision_bits=256,threads=1,fixtures=fixtures,
                scope='diagnostic finite physical identities; no original low-band existence or asymptotic numerical certificate')


def main():
    started=time.monotonic()
    result=dict(source=source_checks(),rates=rate_checks(),deletion=deletion_checks(),physical=physical_checks())
    result['elapsed_seconds']=time.monotonic()-started
    result['proof_sha256']=hashlib.sha256((ROOT/'proof.txt').read_bytes()).hexdigest()
    result['checker_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['status']='passed'
    target=ROOT/'verification.json'
    temp=ROOT/'verification.json.tmp'
    temp.write_text(json.dumps(result,indent=2)+'\n')
    temp.replace(target)
    print(json.dumps(dict(status='passed',elapsed_seconds=result['elapsed_seconds'],
                         physical_fixtures=len(result['physical']['fixtures']),
                         exact_deletion_controls=len(result['deletion']['exact_controls']),
                         verification=str(target)),indent=2),flush=True)

if __name__=='__main__': main()
