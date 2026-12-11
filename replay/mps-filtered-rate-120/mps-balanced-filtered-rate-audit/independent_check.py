"""Independent audit. Writes only beside this file. Python Fraction + native Arb.

The author's checker is neither imported nor executed. No floating eigensolver.
Finite algebraic checks are distinguished from the all-length analytic proof.
"""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter, defaultdict
import hashlib
import itertools
import json
import math
import os
import subprocess
import sys
import time

OUT = Path(__file__).resolve().parent
AUTHOR = OUT.parent / 'mps-balanced-filtered-rate'
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = 'aca843a789e4e279346b38c349f39ba24a06f3fd'
FLOW = ((11629676,10787706,10915964),
        (10915964,11296476,11120887),
        (10787706,11249145,11296476))


def sources():
    env = {**os.environ, 'GIT_NO_LAZY_FETCH':'1','GIT_OPTIONAL_LOCKS':'0'}
    data = []
    for suffix in ('','_CONTINUATION_I','_CONTINUATION_II'):
        p = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS'+suffix+'.md'
        b = subprocess.check_output(['git','-c','core.fsmonitor=false','show',PIN+':'+p],cwd=REPO,env=env)
        assert b == (REPO/p).read_bytes()
        data.append(dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
    artifacts = {p:hashlib.sha256((AUTHOR/p).read_bytes()).hexdigest()
                 for p in ('proof.txt','checks.py','verification.json')}
    return dict(pin=PIN,working_source_matches=True,volumes=data,reviewed_sha256=artifacts)


def exp_bounds(x, n=16):
    """Positive Taylor series, with exact geometric bound for its tail."""
    assert 0 <= x < 1
    t = F(1)
    total = t
    for k in range(1,n+1):
        t *= x/k
        total += t
    first = t*x/(n+1)
    return total, total+first/(1-x/F(n+2))


def constants():
    a,bo,bd = F(72,225),F(76,225),F(79,225)
    alpha,z = F(1,250),F(1,500)
    elo,ehi = exp_bounds(alpha)
    zlo,zhi = exp_bounds(z)
    # cosh x=(e^x+e^-x)/2, sinh x=(e^x-e^-x)/2.
    ca_hi = (ehi+1/elo)/2
    cz_hi = (zhi+1/zlo)/2
    sz_hi = (zhi-1/zhi)/2
    fm,hm = F(600001,10**11),F(200001,10**8)
    assert ca_hi*cz_hi**2 < (1+fm)**2
    assert ca_hi*sz_hi**2 < hm**2
    assert ca_hi*ehi < F(1003,1000)**2
    # sqrt(cosh alpha)*sinh(z)>z follows from positive series terms.
    assert elo > 1+alpha and zlo > 1+z
    assert F(433,250)**2 < 3
    assert F(973,1000)**2 < F(18,19)
    L = (F(3,2)/bd+F(15,2)/bo)/(24*225**2)
    B = L+z*F(433,112500)*F(973,1000)-2*bo*fm
    d = F(45,50625)/(8*a)+2*bo*fm+hm*(bo-a)
    rate = B-F(8,7)*F(1,2500)**2
    assert d < F(1,2500)
    assert a*(1-z)>F(19,60)>F(5,16)
    assert bo*F(1003,1000)<F(17,48) and bd<F(17,48)
    assert F(19,20)-F(1,16)>F(7,8)
    assert rate-F(1,40000)>F(447,10**10)
    amin = a*a/(4*bd*bd)
    assert amin == F(1296,6241)>F(1,5)
    assert a*a/bd==F(576,1975)>F(2,7)
    assert 27*16**2>79**2
    gap = F(1,5)*F(1,980)**2/(2*(1+F(1,5)*F(13,6)**2))
    assert gap==F(9,167589800)>F(1,20000000)
    x = bd*bd*F(9,50625)/(24*a**3)
    assert x==F(6241,223948800)
    assert x/(1-x)+F(1,20000000)<F(2,49375)
    assert F(1,40000)<F(2,49375)
    assert F(158,3110321)<F(1,18000)
    assert 2*F(158,3110321)<F(1,90)**2
    assert a*(a-F(1,90))-F(1,90)>F(2,25)
    assert F(2,25)-F(1,100)>=F(7,100)
    assert F(7,100)**2>F(1,1000)
    # e^5>100/7 guarantees the stated entropy derivative slack (<4).
    assert sum(F(5)**k/math.factorial(k) for k in range(7))>F(100,7)
    return dict(arithmetic='exact Fraction; positive exp series with rigorous tail',
                L=str(L),B_lower=str(B),row_column_error_upper=str(d),
                schur_rate_lower=str(rate),margin_above_beta=str(rate-F(1,40000)),
                analytic_gap=str(gap),optimizer_lower=str(amin),
                hyperbolic_bounds_proved_without_Arb=True)


# Q(sqrt(3),i), basis (1,sqrt(3),i,i*sqrt(3)); completely exact.
ZERO = (F(0),)*4
ONE = (F(1),F(0),F(0),F(0))
def val(x): return (F(x),F(0),F(0),F(0))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def neg(x): return tuple(-a for a in x)
def sub(x,y): return add(x,neg(y))
def mul(x,y):
    out=[F(0)]*4
    for u in range(4):
        for v in range(4):
            out[u^v]+=x[u]*y[v]*(3 if u&v&1 else 1)*(-1 if u&v&2 else 1)
    return tuple(out)
def scale(x,s): return tuple(a*s for a in x)
def conj(x): return (x[0],x[1],-x[2],-x[3])
def rconj(x): return (x[0],-x[1],x[2],-x[3])
def inv(x):
    assert x!=ZERO
    others=mul(mul(conj(x),rconj(x)),rconj(conj(x)))
    norm=mul(x,others)
    assert norm[0]!=0 and norm[1:]==(0,0,0)
    return scale(others,1/norm[0])
def real_nonnegative(x):
    a,b,c,d=x
    assert c==0 and d==0
    if b==0:return a>=0
    if a>=0 and b>0:return True
    if a<=0 and b<0:return False
    if a<0:return 3*b*b>=a*a
    return a*a>=3*b*b
def le(x,y):return real_nonnegative(sub(y,x))
def sump(xs):
    out=ZERO
    for x in xs:out=add(out,x)
    return out
def dot(x,y):return sump(mul(a,b) for a,b in zip(x,y))
def mm(a,b):return [[sump(mul(a[i][k],b[k][j]) for k in range(len(b)))
                    for j in range(len(b[0]))] for i in range(len(a))]
def matrix_inverse(a):
    n=len(a)
    rows=[list(a[i])+[ONE if j==i else ZERO for j in range(n)] for i in range(n)]
    for k in range(n):
        p=next(i for i in range(k,n) if rows[i][k]!=ZERO)
        rows[k],rows[p]=rows[p],rows[k]
        u=inv(rows[k][k]); rows[k]=[mul(x,u) for x in rows[k]]
        for i in range(n):
            if i!=k:
                u=rows[i][k]
                rows[i]=[sub(x,mul(u,y)) for x,y in zip(rows[i],rows[k])]
    return [row[n:] for row in rows]
def quad(v,a):return dot([conj(x) for x in v],[dot(row,v) for row in a])


def polymul(a,b):
    out=defaultdict(lambda:ZERO)
    for k,x in a.items():
        for l,y in b.items():out[k+l]=add(out[k+l],mul(x,y))
    return {k:v for k,v in out.items() if v!=ZERO}


def chart_identities():
    """Exact Laurent identities in independent theta/phi variables."""
    omega=(F(-1,2),F(0),F(0),F(1,2))
    powers=[ONE,omega,mul(omega,omega)]
    def psum(items):
        out=defaultdict(lambda:ZERO)
        for p in items:
            for k,v in p.items():out[k]=add(out[k],v)
        return {k:v for k,v in out.items() if v!=ZERO}
    def pmul(p,q):
        out=defaultdict(lambda:ZERO)
        for (j,k),v in p.items():
            for (l,m),w in q.items():out[j+l,k+m]=add(out[j+l,k+m],mul(v,w))
        return {k:v for k,v in out.items() if v!=ZERO}
    def pscale(p,s):return {k:scale(v,s) for k,v in p.items()}
    for sigma in (-1,1):
        diag=[];off=[];Q=[];N=[]
        for i in range(3):
            qr=[];nr=[]
            for j in range(3):
                sign=0 if i==j else (1 if (i-j)%3==1 else -1)
                sine=(F(0),F(sigma*sign,450),F(0),F(0))
                plus,minus=powers[(i+j)%3],powers[-(i+j)%3]
                diff={(0,0):sine,(1,0):scale(plus,F(1,450)),
                      (-1,0):scale(minus,F(1,450)),(0,1):scale(plus,F(-1,225)),
                      (0,-1):scale(minus,F(-1,225))}
                (diag if i==j else off).append(pmul(diff,diff))
                qr.append({(0,0):add(val(F(74+3*(i==j),225)),sine),
                           (1,0):scale(plus,F(1,450)),(-1,0):scale(minus,F(1,450))})
                nr.append({(0,0):val(F(74+3*(i==j),225)),
                           (0,1):scale(plus,F(1,225)),(0,-1):scale(minus,F(1,225))})
            Q.append(qr);N.append(nr)
        r2={(0,0):val(5),(1,-1):val(-2),(-1,1):val(-2)}
        assert psum(diag)==pscale(r2,F(3,2*225**2))
        assert psum(off)==psum([pscale(r2,F(3,225**2)),{(0,0):val(F(9,2*225**2))}])
        for chart in (Q,N):
            for j in range(3):
                assert psum(chart[j])=={(0,0):ONE}
                assert psum(chart[i][j] for i in range(3))=={(0,0):ONE}
        for i,j in ((1,0),(2,1),(0,2)):
            assert N[i][j]==N[j][i]
            diff=psum([Q[i][j],pscale(Q[j][i],F(-1))])
            assert diff=={(0,0):(F(0),F(sigma,225),F(0),F(0))}
    return dict(both_null_branches=True,independent_angle_variables=True,
                identities=['double stochasticity','alternative pointwise symmetry',
                            'signed forward-minus-reverse = sigma sqrt(3)/225',
                            'diagonal square difference = 3R2/(2*225^2)',
                            'off-diagonal square difference = (3R2+9/2)/225^2'])


def exact_fixture():
    omega=(F(-1,2),F(0),F(0),F(1,2))
    powers=[ONE,omega,mul(omega,omega)]
    assert mul(powers[2],omega)==ONE
    charts={}
    for delta,sigma in ((0,1),(0,-1),(1,1)):
        charts[delta,sigma]=[]
        for i in range(3):
            for j in range(3):
                sign=0 if i==j else (1 if (i-j)%3==1 else -1)
                const=(F(74+3*(i==j),225),F(sigma*(1-delta)*sign,450),F(0),F(0))
                charts[delta,sigma].append({0:const,
                  1:scale(powers[(i+j)%3],F(1+delta,450)),
                  -1:scale(powers[-(i+j)%3],F(1+delta,450))})
    length=8
    roots=[]
    for root in range(3):
        counts=Counter()
        for middle in itertools.product(range(3),repeat=length-1):
            vv=(root,)+middle+(root,)
            n=[0]*9
            for j,i in zip(vv,vv[1:]):n[3*i+j]+=1
            if all(x%2==0 for x in n):counts[tuple(n)]+=1
        rows={}; groups=defaultdict(list)
        for n in counts:
            polys={}
            for key,chart in charts.items():
                p={0:ONE}
                for e in range(9):
                    for _ in range(n[e]//2):p=polymul(p,chart[e])
                polys[key]=p
            even={k:scale(add(polys[0,1].get(k,ZERO),polys[0,-1].get(k,ZERO)),F(1,2))
                  for k in range(-4,5)}
            # Original negative-first/positive-second Gram convention.
            rows[n]=([conj(even[k]) for k in (-1,0,1)],
                     [conj(polys[1,1].get(k,ZERO)) for k in (-1,0,1)],polys)
            key=(n[0],n[4],n[8],n[1]+n[3],n[2]+n[6],n[5]+n[7])
            groups[key].append(n)
        identities=0
        for ns in groups.values():
            first=rows[ns[0]][2][1,1]
            for n in ns:
                assert rows[n][2][1,1]==first
                nt=tuple(n[3*j+i] for i in range(3) for j in range(3))
                assert counts[nt]==counts[n]
                assert rows[n][2][0,1]==rows[nt][2][0,-1]
                identities+=9
        A=[[ZERO]*3 for _ in range(3)]; C=[[ZERO]*3 for _ in range(3)]
        D=[[ZERO]*3 for _ in range(3)]
        nonreal=0
        for n,multiplicity in counts.items():
            z,y,_=rows[n]
            for i in range(3):
                for j in range(3):
                    A[i][j]=add(A[i][j],scale(mul(z[i],conj(z[j])),F(multiplicity,3)))
                    C[i][j]=add(C[i][j],scale(mul(y[i],conj(y[j])),F(multiplicity,3)))
                    source=mul(z[i],conj(y[j]))
                    D[i][j]=add(D[i][j],scale(source,F(multiplicity,3)))
                    nonreal+=source[2]!=0 or source[3]!=0
        assert nonreal>0
        resolvent_checks=0
        for t in (F(1),F(1,100),F(1,10**8)):
            At=[[add(A[i][j],val(t)) if i==j else A[i][j] for j in range(3)] for i in range(3)]
            Ct=[[add(C[i][j],val(t)) if i==j else C[i][j] for j in range(3)] for i in range(3)]
            RA,RC=matrix_inverse(At),matrix_inverse(Ct)
            ident=[[ONE if i==j else ZERO for j in range(3)] for i in range(3)]
            assert mm(At,RA)==ident and mm(Ct,RC)==ident
            for ns in groups.values():
                total=sum(counts[n] for n in ns)
                for n in ns:
                    z,y,_=rows[n]; w=F(counts[n],3)
                    a,b=scale(dot([conj(x) for x in z],z),w),scale(dot([conj(x) for x in y],y),w)
                    la,lc=scale(quad(z,RA),w),scale(quad(y,RC),w)
                    cap=F(counts[n],total)
                    assert le(la,ONE) and le(la,scale(a,1/t))
                    assert le(lc,val(cap)) and le(lc,scale(b,1/t))
                    energy=scale(mul(la,lc),t)
                    assert le(energy,b) and le(energy,scale(a,cap))
                    resolvent_checks+=1
        roots.append(dict(root=root,length=length,counts=len(counts),fibres=len(groups),
                     exact_full_phase_coefficient_equalities=identities,
                     exact_resolvent_and_rank_one_checks=resolvent_checks,
                     nonreal_individual_source_entries=nonreal))
    return dict(arithmetic='exact Q(sqrt(3),i), including both full 3x3 inverses',
                roots=roots,scope='finite identity checks; all-ridge/all-length statement is analytic')


def rounding():
    tested=0; odd_naive=0
    for loop in ((2,4,6),(10,12,14)):
        for back in itertools.product((2,4,6,8),repeat=3):
            for d in range(-2,12,2):
                if min(x+d for x in back)<0:continue
                s=[2*x+d for x in back]
                dp=d%4
                rounded=[((x+dp)//2,(x-dp)//2) for x in s]
                assert all(x%2==0 for p in rounded for x in p)
                assert all(a+b==x for (a,b),x in zip(rounded,s))
                assert all(abs(2*a-x)<=2 and abs(2*b-x)<=2 for (a,b),x in zip(rounded,s))
                # Edges forward: (1,0),(2,1),(0,2).
                n=[[0]*3 for _ in range(3)]
                for i in range(3):n[i][i]=loop[i]
                for ((i,j),(a,b)) in zip(((1,0),(2,1),(0,2)),rounded):n[i][j],n[j][i]=a,b
                assert list(map(sum,n))==[sum(n[i][j] for i in range(3)) for j in range(3)]
                odd_naive+=any((x//2)%2 for x in s)
                tested+=1
    assert odd_naive>0
    return dict(exact_cases=tested,naive_symmetrization_odd_cases=odd_naive,
                all_length_proof='balance fixes a common even circulation d; totals equal d modulo 4')


def certified_angular_and_classical():
    import flint
    from flint import arb,ctx
    ctx.prec=160
    def ar(x):
        x=F(x);return arb(x.numerator)/x.denominator
    tau=[[F(x,10**8) for x in row] for row in FLOW]
    margins=list(map(sum,tau))
    assert margins==[sum(tau[i][j] for i in range(3)) for j in range(3)]
    assert sum(margins)==1 and min(min(row) for row in tau)>F(2,25)
    # All cost calculations below use native Arb balls.
    base=sum(ar(tau[i][j])*(ar(tau[i][j]/margins[j])).log() for i in range(3) for j in range(3))
    kval=sum(ar(tau[i][j])*ar(2*tau[i][j]/(tau[i][j]+tau[j][i])).log() for i in range(3) for j in range(3))
    assert ar('0.00001125629')<kval<ar('0.00001125631')
    pi=arb.pi(); rt3=arb(3).sqrt()
    # Six trig arguments shared by i+j, using the literal chart.
    phase=[2*pi*k/3 for k in range(3)]
    def q(delta,sigma,theta):
        cos=[(theta+p).cos() for p in phase]
        return [[(arb(74+3*(i==j))+
                 (0 if i==j else (1 if (i-j)%3==1 else -1))*sigma*(1-delta)*rt3/2+
                 (1+delta)*cos[(i+j)%3])/225 for j in range(3)] for i in range(3)]
    angular=[]; size=8192
    for delta,lo,hi in ((0,F('0.000022265'),F('0.000022271')),
                        (1,F('0.000022260'),F('0.000022272'))):
        curvature=F(1+delta,72)+F(1+delta,72)**2
        rem=ar(curvature)*pi*pi/(2*size**2)
        found=False; samples=0
        min_lower=None
        for sigma in ((-1,1) if delta==0 else (1,)):
            for k in range(size):
                chart=q(delta,sigma,2*pi*k/size)
                cost=base-sum(ar(tau[i][j])*chart[i][j].log() for i in range(3) for j in range(3))
                assert cost>ar(lo)+rem
                found=found or cost<ar(hi)
                if min_lower is None or cost.lower()<min_lower:
                    min_lower=cost.lower()
                samples+=1
        assert found
        angular.append(dict(delta=delta,grid=size,samples=samples,
                            lower=str(lo),upper=str(hi),
                            absolute_second_derivative_upper=str(curvature),
                            remainder=str(rem),min_grid_lower=str(min_lower)))
    assert ar('0.000022265')+kval>ar('0.00003352')
    assert ar('0.000022271')+kval<ar('0.00003352731')
    assert F('0.000022272')<F(2,49375)
    Q,N=q(0,1,arb(0)),q(1,1,arb(0))
    receipts=[]
    for snum in (49,50,51):
        s=ar(F(snum,100))
        H=[[(s*Q[i][j].log()+(1-s)*N[i][j].log()).exp() for j in range(3)] for i in range(3)]
        v=[ar(F(1,3))]*3
        for _ in range(12):
            w=[sum(H[i][j]*v[j] for j in range(3)) for i in range(3)]
            mass=sum(w);v=[x/mass for x in w]
        ratios=[sum(H[i][j]*v[j] for j in range(3))/v[i] for i in range(3)]
        assert all(r>(-ar('0.000022270')).exp() for r in ratios)
        assert all(r<(-ar('0.000022259')).exp() for r in ratios)
        receipts.append(dict(s=str(F(snum,100)),ratios=list(map(str,ratios))))
    cm=F('0.000022270')+F(1,2)*(F('0.000022270')-F('0.000022259'))/F(1,100)
    assert cm==F(1141,50000000)
    assert F(1,40000)-cm>F(1,500000)
    return dict(arithmetic='python-flint '+flint.__version__+' native Arb',precision_bits=160,
                angular_costs=angular,K=str(kval),F_lower='0.00003352',F_upper='0.00003352731',
                classical_collatz_receipts=receipts,Cmin_upper=str(cm),
                claimed_integer_ray='n=2m A0, T=200000000m, m any positive integer',
                float_eigensolver_or_polynomial_ridge_used=False)


def main():
    start=time.monotonic()
    result={}
    for name,fn in [('sources',sources),('constants',constants),('rounding',rounding),
                    ('chart_identities',chart_identities),
                    ('exact_fixture',exact_fixture),('angular_and_classical',certified_angular_and_classical)]:
        result[name]=fn()
        print(name+': pass',flush=True)
    result['status']='pass'
    result['elapsed_seconds']=time.monotonic()-start
    target=OUT/'independent-verification.json'
    tmp=target.with_suffix('.json.tmp')
    tmp.write_text(json.dumps(result,indent=2)+'\n');tmp.replace(target)
    print('PASS '+str(target),flush=True)


if __name__=='__main__':main()
