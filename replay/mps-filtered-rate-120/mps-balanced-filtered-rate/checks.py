"""Read-only source checks and verification of the accompanying proof.

No build, network, subprocess write, external service or delegation.
The Arb cost bounds are rigorous. Floating finite transfer/resolvent
checks are labelled diagnostics; exact polynomial identities are separate.
"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('PYTHONDONTWRITEBYTECODE', '1')
import hashlib
import itertools
import json
import subprocess
from collections import Counter, defaultdict
from fractions import Fraction as R
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = 'aca843a789e4e279346b38c349f39ba24a06f3fd'
A0 = [[11629676,10787706,10915964],
      [10915964,11296476,11120887],
      [10787706,11249145,11296476]]


def sources():
    records = []
    for suffix in ('', '_CONTINUATION_I', '_CONTINUATION_II'):
        path = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS'+suffix+'.md'
        data = subprocess.check_output(['git','show',PIN+':'+path], cwd=REPO,
              env={**os.environ,'GIT_NO_LAZY_FETCH':'1','GIT_OPTIONAL_LOCKS':'0'})
        assert data == (REPO/path).read_bytes()
        if suffix == '_CONTINUATION_II':
            assert b'## 118.' in data and b'## 119.' in data
        records.append(dict(path=path, bytes=len(data), sha256=hashlib.sha256(data).hexdigest()))
    return dict(pin=PIN,working_bytes_match=True,volumes=records)


def constants():
    emax=R(158,3110321)
    assert emax<R(1,18000)
    assert 2*emax<R(1,90)**2
    assert R(8,25)*(R(8,25)-R(1,90))-R(1,90)>R(2,25)
    assert R(2,25)-R(1,100)>=R(7,100)
    assert R(7,100)**2>R(1,1000)
    a,b=R(72,225),R(79,225)
    assert a*a/b==R(576,1975)>R(2,7)
    optimizer_lower=a*a/(4*b*b)
    assert optimizer_lower==R(1296,6241)>R(1,5)
    # 3sqrt(3)/79 >1/16, checked without rounding.
    assert 27*16**2>79**2
    current=R(1,5)/588
    assert current==R(1,2940)
    delta=R(1,5)*(3*current)**2/(2*(1+R(1,5)*R(13,6)**2))
    assert delta==R(9,167589800)>R(1,20000000)
    xmin=b*b*R(9,50625)/(24*a**3)
    cmin_upper=xmin/(1-xmin)
    assert xmin==R(6241,223948800)
    assert cmin_upper==R(6241,223942559)
    assert cmin_upper+R(1,20000000)<R(2,49375)
    den=100000000
    assert sum(map(sum,A0))==den
    assert [sum(A0[i][j] for i in range(3)) for j in range(3)]==list(map(sum,A0))
    assert min(map(min,A0))*25>2*den
    return dict(explicit_gap=str(delta),used_gap='1/20000000',
                physical_pair_optimizer_lower=str(optimizer_lower),
                Cmin_upper=str(cmin_upper),
                concrete_denominator=den,concrete_integer_flow=A0,
                lower_margin_entries='2/25')


def costs():
    from flint import arb,ctx
    ctx.prec=120
    den=arb(100000000)
    tau=[[arb(n)/den for n in row] for row in A0]
    margins=[sum(tau[i][j] for i in range(3)) for j in range(3)]
    entropy=sum(tau[i][j]*(tau[i][j]/margins[j]).log()
                for i in range(3) for j in range(3))
    kval=sum(tau[i][j]*(2*tau[i][j]/(tau[i][j]+tau[j][i])).log()
              for i in range(3) for j in range(3))
    assert kval>arb('0.00001125629') and kval<arb('0.00001125631')
    pi=arb.pi()
    phases=[[2*pi*(i+j)/3 for j in range(3)] for i in range(3)]
    sine=[[arb(0) if i==j else (1 if (i-j)%3==1 else -1)*arb(3).sqrt()/2
           for j in range(3)] for i in range(3)]
    size=4096
    rows=[]
    for delta in (0,1):
        lower=arb('0.000022265' if delta==0 else '0.000022260')
        upper=arb('0.000022271' if delta==0 else '0.000022272')
        # At a global periodic minimum f'=0. Its closest grid point is
        # at distance <=pi/size, so f(grid)<=min f+M*pi^2/(2size^2).
        ratio=arb(1+delta)/72
        second=ratio+ratio*ratio
        remainder=second*pi*pi/(2*size*size)
        found_upper=False
        sample_min=None
        tested=0
        for sigma in ((1,-1) if delta==0 else (1,)):
            for k in range(size):
                theta=2*pi*k/size
                val=entropy
                for i in range(3):
                    for j in range(3):
                        q=(74+3*(i==j)+sigma*(1-delta)*sine[i][j]
                           +(1+delta)*(theta+phases[i][j]).cos())/225
                        assert q>0
                        val-=tau[i][j]*q.log()
                assert val>lower+remainder
                if val<upper:
                    found_upper=True
                v=float(val)
                if sample_min is None or v<sample_min[0]:
                    sample_min=(v,str(val),sigma,k)
                tested+=1
        assert found_upper
        assert upper<arb(2)/49375
        rows.append(dict(delta=delta,lower=str(lower),upper=str(upper),
                         second_derivative_upper=str(second),
                         grid_remainder=str(remainder),samples=tested,
                         diagnostic_smallest_grid_sample=sample_min))
    assert arb('0.000022265')+kval>arb('0.00003352')
    assert arb('0.000022271')+kval<arb('0.00003352731')
    return dict(rigorous=True,method='Arb periodic grid plus second derivative at minimum',
                precision_bits=120,grid=4096,costs=rows,K=str(kval),
                F_lower='0.00003352',F_upper='0.00003352731')


def tilted_transfer_constants():
    from flint import arb,ctx
    ctx.prec=120
    a,bd,bo=R(72,225),R(79,225),R(76,225)
    alpha=arb(1)/250
    c=alpha.cosh().sqrt()
    z=alpha/2
    fmax=R(600001,10**11)
    sinhmax=R(200001,10**8)
    assert c*z.cosh()-1<arb(fmax.numerator)/fmax.denominator
    assert c*z.sinh()<arb(sinhmax.numerator)/sinhmax.denominator
    assert c*z.exp()<arb(1003)/1000
    assert c*z.sinh()>arb(1)/500
    assert R(433,250)**2<3
    assert R(973,1000)**2<R(18,19)
    L=(R(3,2)/bd+R(15,2)/bo)/(24*225**2)
    B0=L+R(1,500)*R(433,112500)*R(973,1000)-2*bo*fmax
    dmax=R(45,50625)/(8*a)+2*bo*fmax+sinhmax*(bo-a)
    assert dmax<R(1,2500)
    assert a*(1-R(1,500))>R(19,60)>R(5,16)
    assert bo*R(1003,1000)<R(17,48)
    assert bd<R(17,48)
    assert R(19,20)-R(1,16)>R(7,8)
    rate=B0-R(8,7)*R(1,2500)**2
    assert rate>R(1,40000)
    assert rate-R(1,40000)>R(447,10**10)
    # Diagnostic sample of the literal tilted 3x3 transfer. The proof's
    # uniform certificate above is rational plus Arb, not this sampling.
    import numpy as np
    ii,jj=np.indices((3,3))
    sine=np.sin(2*np.pi*(ii-jj)/3)
    phase=2*np.pi*(ii+jj)/3
    base=(74+3*(ii==jj))/225
    orientation=np.where(ii==jj,0,np.where((ii-jj)%3==1,1,-1))
    alpha_f=1/250
    samples=[]
    for sigma in (1,-1):
        ka=np.where(ii==jj,0,sigma*orientation*alpha_f-np.log(np.cosh(alpha_f)))
        for theta in (0.,.419,1.837):
            for phi in (.071,.93,2.153):
                Q=base+sigma*sine/225+np.cos(theta+phase)/225
                N=base+2*np.cos(phi+phase)/225
                M=np.sqrt(Q*N)*np.exp(-ka/2)
                rho=float(max(np.linalg.eigvals(M).real))
                assert rho<1-1/40000
                samples.append(-np.log(rho))
    return dict(rigorous_uniform_rate_lower='1/40000',
                rational_mean_deficit_lower=str(B0),
                rational_schur_rate_lower=str(rate),
                margin_above_claim=str(rate-R(1,40000)),
                row_column_error_upper=str(dmax),
                hyperbolic_factor_bounds_verified_with_Arb=True,
                diagnostic_actual_transfer_samples=len(samples),
                diagnostic_sample_min_rate=min(samples))


def classical_comparison():
    from flint import arb,ctx
    ctx.prec=120
    pi=arb.pi()
    Q=[];N=[]
    for i in range(3):
        qr=[];nr=[]
        for j in range(3):
            sine=0 if i==j else (1 if (i-j)%3==1 else -1)*arb(3).sqrt()/2
            cosine=(2*pi*(i+j)/3).cos()
            qr.append((74+3*(i==j)+sine+cosine)/225)
            nr.append((74+3*(i==j)+2*cosine)/225)
        Q.append(qr);N.append(nr)
    receipts=[]
    for num in (49,50,51):
        s=arb(num)/100
        h=[[(s*Q[i][j].log()+(1-s)*N[i][j].log()).exp()
                 for j in range(3)] for i in range(3)]
        v=[arb(1)]*3
        for _ in range(8):
            v=[sum(h[i][j]*v[j] for j in range(3)) for i in range(3)]
            total=sum(v)
            v=[x/total for x in v]
        ratios=[sum(h[i][j]*v[j] for j in range(3))/v[i] for i in range(3)]
        assert all(x>(-arb('0.000022270')).exp() for x in ratios)
        assert all(x<(-arb('0.000022259')).exp() for x in ratios)
        receipts.append(dict(s=str(R(num,100)),
                             positive_trial=[str(x) for x in v],
                             collatz_ratios=[str(x) for x in ratios]))
    upper=R(22270,10**9)+R(1,2)*(R(22270,10**9)-R(22259,10**9))/R(1,100)
    assert upper==R(1141,50000000)
    assert R(1,40000)-upper>R(1,500000)
    return dict(rigorous=True,whole_interval_upper=str(upper),
                strict_gap_beyond_antecedent='>1/500000',
                reason='Collatz enclosures and concavity supporting slopes',
                three_actual_transfer_receipts=receipts)


def finite_fixture():
    import numpy as np
    import sympy as sy
    from sympy import QQ
    field=QQ.algebraic_field(sy.sqrt(3),sy.I)
    zero=field.zero
    def conv(x): return field.from_sympy(sy.expand(x))
    def numeric(x):return complex(field.to_sympy(x).evalf(18))
    def multiply(p,q):
        out=defaultdict(lambda:zero)
        for k,a in p.items():
            for l,b in q.items():out[k+l]+=a*b
        return dict(out)
    omega=-sy.Rational(1,2)+sy.I*sy.sqrt(3)/2
    chart={}
    for delta,sigma in ((0,1),(0,-1),(1,1)):
        polys=[]
        for i in range(3):
            for j in range(3):
                sine=0 if i==j else (1 if (i-j)%3==1 else -1)*sy.sqrt(3)/2
                polys.append({0:conv(sy.Rational(74+3*(i==j),225)+sigma*(1-delta)*sine/225),
                       1:conv(sy.Rational(1+delta,450)*omega**((i+j)%3)),
                      -1:conv(sy.Rational(1+delta,450)*omega**(-(i+j)%3))})
        chart[delta,sigma]=polys
    length=8
    counts=Counter()
    all_counts=Counter()
    for middle in itertools.product(range(3),repeat=length-1):
        vertices=(0,)+middle+(0,)
        n=[0]*9
        for j,i in zip(vertices,vertices[1:]):n[3*i+j]+=1
        all_counts[tuple(n)]+=1
        if all(x%2==0 for x in n):counts[tuple(n)]+=1
    def fibre(n):
        return (n[0],n[4],n[8],n[1]+n[3],n[2]+n[6],n[5]+n[7])
    grouped=defaultdict(list)
    exact_rows={}
    for n in counts:
        rows={}
        for key,polys in chart.items():
            p={0:field.one}
            for e,ne in enumerate(n):
                for _ in range(ne//2):p=multiply(p,polys[e])
            rows[key]=p
        even={k:(rows[0,1].get(k,zero)+rows[0,-1].get(k,zero))/2
                   for k in range(-4,5)}
        exact_rows[n]=(even,rows[1,1])
        grouped[fibre(n)].append(n)
    phase_checks=0
    for ns in grouped.values():
        for n in ns:
            for k in range(-4,5):
                assert exact_rows[n][1].get(k,zero)==exact_rows[ns[0]][1].get(k,zero)
                phase_checks+=1
    # Exact original degree4 central set: +/-4,+/-3 deleted, |k|<=1.
    labels=(-1,0,1)
    rows={n:tuple(np.array([numeric(p.get(k,zero)) for k in labels]).conjugate()
                  for p in exact_rows[n]) for n in counts}
    A=np.zeros((3,3),complex); C=A.copy(); D=A.copy()
    for n,mul in counts.items():
        z,y=rows[n]
        A+=(mul/3)*np.outer(z,z.conjugate())
        C+=(mul/3)*np.outer(y,y.conjugate())
        D+=(mul/3)*np.outer(z,y.conjugate())
    cap_checks=0
    max_cap_error=0.
    source_nonreal=float(np.max(np.abs(D.imag)))
    count_source_nonreal=max(float(np.max(np.abs(np.outer(z,y.conjugate()).imag)))
                                for z,y in rows.values())
    assert count_source_nonreal>1e-12
    # These are full-matrix resolvents, not inverses of diagonal entries.
    for t in (1.,.01,1e-6,1e-10):
        RA=np.linalg.inv(A+t*np.eye(3)); RC=np.linalg.inv(C+t*np.eye(3))
        for ns in grouped.values():
            mass=sum(counts[n] for n in ns)
            for n in ns:
                mul=counts[n]
                z,y=rows[n]
                a=(mul/3)*np.vdot(z,z).real
                b=(mul/3)*np.vdot(y,y).real
                la=(mul/3)*np.vdot(z,RA@z).real
                lc=(mul/3)*np.vdot(y,RC@y).real
                cap=mul/mass
                err=lc-cap
                max_cap_error=max(max_cap_error,err)
                assert lc<=cap+2e-9
                score=t*la*lc
                assert score<=min(b,a*cap)*(1+2e-7)+1e-14
                cap_checks+=1
    # The same finite word family reconstructs the LITERAL 3x3 transfer.
    def q(delta,sigma,theta):
        i,j=np.indices((3,3))
        return ((74+3*(i==j))+sigma*(1-delta)*np.sin(2*np.pi*(i-j)/3)
                   +(1+delta)*np.cos(theta+2*np.pi*(i+j)/3))/225
    transfer_cases=[]
    for aa,bb in (((0,1,.173),(1,1,.919)),((0,1,.247),(0,-1,1.081))):
        qa,qb=q(*aa),q(*bb)
        h=np.sqrt(qa*qb)
        literal=np.linalg.matrix_power(h,length)[0,0]/3
        word=sum(m*np.prod(h.reshape(9)**np.array(n))/3 for n,m in all_counts.items())
        even=sum(m*np.prod(h.reshape(9)**np.array(n))/3 for n,m in counts.items())
        character=0.
        for signs in itertools.product((-1,1),repeat=9):
            character+=np.linalg.matrix_power(h*np.array(signs).reshape(3,3),length)[0,0]/(3*512)
        assert abs(literal-word)<2e-15
        assert abs(character-even)<2e-15
        transfer_cases.append(dict(unmasked_error=abs(literal-word),
                                   global_even_character_error=abs(character-even)))
    return dict(length=8,root=0,admissible_counts=len(counts),fibres=len(grouped),
                exact_algebraic_phase_identities=phase_checks,
                floating_full_resolvent_checks=cap_checks,
                maximum_cap_violation=max_cap_error,source_nonreal_max=source_nonreal,
                individual_count_source_nonreal_max=count_source_nonreal,
                transfer_checks=transfer_cases,
                finite_ridges_are_identity_diagnostics=True,
                original_low_band_at_fixture_not_claimed_nonempty=True)


def parity_rounding():
    # Repeated exact tests of the parity-aware symmetrization, including
    # the case in which naive symmetrization would have odd counts.
    tests=0
    odd_naive=0
    for loops in ((8,10,12),(16,16,16)):
        for backwards in itertools.product((4,6,8),repeat=3):
            for d in (-2,0,2,4):
                pairs=[(x+d,x) for x in backwards]
                if min(x for p in pairs for x in p)<0:continue
                totals=[sum(p) for p in pairs]
                dp=d%4
                new=[((s+dp)//2,(s-dp)//2) for s in totals]
                assert all(x%2==0 for p in new for x in p)
                assert all(sum(p)==s for p,s in zip(new,totals))
                assert all(abs(x-s/2)<=1 for p,s in zip(new,totals) for x in p)
                tests+=1
                odd_naive+=any((s//2)%2 for s in totals)
    assert odd_naive>0
    return dict(cases=tests,naive_symmetrization_has_odd_counts=odd_naive)


def main():
    output=dict(source=sources(),constants=constants(),cost_certificate=costs(),
                tilted_transfer=tilted_transfer_constants(),
                classical_comparison=classical_comparison(),
                parity=parity_rounding(),finite_fixture=finite_fixture())
    target=ROOT/'verification.json'
    target.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='pass',verification=str(target),
                         exact_phase_identities=output['finite_fixture']['exact_algebraic_phase_identities'],
                         rigorous_balanced_ray_upper_rate='0.00003352',
                         rigorous_uniform_upper_rate='1/40000',
                         uniform_strict_rate_gain='1/20000000')))


if __name__=='__main__':main()
