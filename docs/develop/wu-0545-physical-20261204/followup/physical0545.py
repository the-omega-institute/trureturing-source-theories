"""Reusable actual-residual confinement from the independently approved proof.

Whole-box rational lower envelopes retain x=sqrt(r/u), including the
positive-part zero region and all closed endpoints. Each finite update is
conditional on the SAME actual warm energy E<=cap*u. No limiting fixed
point or density-matrix attainment of relaxed scalar extrema is assumed.
"""
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as Q
import certificate as C
import relaxed0545 as F
import warm0545 as W

ROOT=Path(__file__).resolve().parent
APPROVED=ROOT.parent.parent/'next-wu-0545-physical-realizability-20261204'
spec=importlib.util.spec_from_file_location('approved_physical_exclusion',APPROVED/'certify_physical_exclusion.py')
P=importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
I=C.I


def approval():
    author=json.loads((APPROVED/'physical-exclusion.json').read_text())
    audit=json.loads((APPROVED/'independent/result.json').read_text())['conclusion']
    assert author['status']=='PASS_PHYSICAL_BOX_INFEASIBLE'
    assert audit['verdict']=='approve' and audit['status']=='PASS_INDEPENDENT_AUDIT_AND_EXACT_REPLAY'
    assert audit['replay']['exit_code']==0 and audit['replay']['recursive_mathematical_match']
    assert audit['separate_arithmetic']['exit_code']==0
    for name,expected in author['own_sources'].items():
        assert C.P.identity(APPROVED/name)==expected
    for path,expected in audit['original_evidence']['files'].items():
        assert C.P.identity(Path(path))=={k:expected[k] for k in ('bytes','sha256')}
    assert C.P.identity(ROOT/'relaxed0545.py')==author['immutable_inputs'][str(ROOT/'relaxed0545.py')]
    return dict(approved_sources={name:C.P.identity(APPROVED/name) for name in
                    ['certify_physical_exclusion.py','proof.txt','physical-exclusion.json',
                     'independent/audit.txt','independent/result.json','independent/replay-check.json',
                     'independent/independent-exact.json']},
                author_status=author['status'],audit_verdict=audit['verdict'],
                accepted_cells_replayed=False)


def positive_root(a,b,d,kap,excess):
    """Necessary x upper bound from d0*x²+K*(A-B*x)_+²<=excess.

    Return None only for a strict whole-box contradiction. A returned
    rational is rounded UP, and includes equality/minimizer/junction cases.
    """
    A,B,d0,K=Q(a.lo,C.SCALE),Q(b.hi,C.SCALE),Q(d.lo,C.SCALE),Q(kap.lo,C.SCALE)
    assert A>0 and B>=0 and d0>0 and K>0 and excess>=0
    H=d0+K*B*B
    minimum=K*A*A*d0/H
    record=dict(A=str(A),B=str(B),d0=str(d0),K=str(K),excess=str(excess),
                minimum=str(minimum),H=str(H))
    if excess<minimum:
        record.update(case='strict_minimum_exclusion',gap=str(minimum-excess))
        return None,record
    if B==0:
        rad=(excess-K*A*A)/d0
        assert rad>=0
        upper=Q(I(rad).sqrt().hi,C.SCALE)
        record['case']='zero_B'
    elif excess<d0*A*A/(B*B):
        rad=H*excess-K*d0*A*A
        assert rad>=0
        upper=(K*A*B+Q(I(rad).sqrt().hi,C.SCALE))/H
        record['case']='positive_part_root'
    else:
        upper=Q(I(excess/d0).sqrt().hi,C.SCALE)
        record['case']='zero_positive_part_root'
    scaled=upper*10**12
    upper=Q(-(-scaled.numerator//scaled.denominator),10**12)
    record['x_upper']=str(upper)
    return upper,record


def confine(sa,sb,vl,vr,cap,rounds=3):
    """Return a physical exclusion or necessary r/u bound under E<=cap*u."""
    assert cap>=2 and rounds>=1
    s,v=I(sa,sb),I(vl,vr)
    u=s*(1-s)*v
    assert u.lo>0 and (I(cap)*u).hi*3<=C.SCALE
    old=F.gain_functions(sa,sb,vl,vr,cap,cap,details=True)
    a,b,d,kap=old['a'],6*old['epsilon'],old['d'],old['gap']/4
    rho=None
    records=[]
    gain=Q(max(old['direct'].lo,old['completion'].lo),C.SCALE)
    for step in range(rounds):
        upper,root=positive_root(a,b,d,kap,cap-2)
        record=dict(step=step,root=root)
        if upper is None:
            records.append(record)
            return dict(excluded=True,cap=str(cap),rho=str(rho) if rho is not None else None,
                        gain=str(gain),records=records,exclusion='necessary_warm_quadratic')
        rho=upper*upper if rho is None else min(rho,upper*upper)
        # This is the SAME proven r bound in both ||F||² and |c|²/u.
        new=P.refined_parameters(s,v,I(rho)*u)
        gain=max(gain,Q(new['completed_gain'].lo,C.SCALE))
        record.update(rho=str(rho),completed_gain=new['completed_gain'].show(),
                      beta=new['beta'].show(),epsilon=new['epsilon'].show())
        records.append(record)
        if gain>cap-2:
            return dict(excluded=True,cap=str(cap),rho=str(rho),gain=str(gain),records=records,
                        exclusion='confined_same_state_energy',gap=str(gain-(cap-2)))
        a,b,d,kap=new['a_squared'].sqrt(),6*new['epsilon'],new['d'],new['kappa']
    return dict(excluded=False,cap=str(cap),rho=str(rho),gain=str(gain),records=records)


def gain(sa,sb,vl,vr,inherited,details=False):
    best=W.gain(sa,sb,vl,vr,inherited)
    records=[]
    for increment in (Q(1,1000),Q(1,10000),Q(1,100000)):
        cap=2+best+increment
        try:
            answer=confine(sa,sb,vl,vr,cap)
            conditional=Q(answer['gain'])
            accepted=cap-2 if answer['excluded'] else min(cap-2,conditional)
            rounded=Q(accepted.numerator*10**9//accepted.denominator,10**9)
            prior=best
            best=max(best,rounded)
            records.append(dict(cap=str(cap),prior_gain=str(prior),accepted=str(rounded),excluded=answer['excluded'],
                                rho=answer['rho'],certificate_sha256=C.P.sha(json.dumps(answer,sort_keys=True).encode())))
        except (AssertionError,ZeroDivisionError):
            records.append(dict(cap=str(cap),domain_certified=False))
    return (best,records) if details else best


def confined_signed(sa,sb,vl,vr,qa,qb,ka,kb,rho,derivative=False):
    """Same signed formula using the SAME actual combined residual r/u<=rho."""
    namespace=dict(C.NS)
    original=namespace['joint_thermal_bounds']
    def bounds(s,v,cap):
        residual,w,t,trace2=original(s,v,cap)
        u=s*(1-s)*v
        residual=residual.cap(rho*u)
        w=w.cap(residual)
        b0=1-s-u
        t=(b0-w).sqrt()
        assert t.lo>0
        trace2=trace2.cap(2*residual/(b0+residual))
        return residual,w,t,trace2
    namespace['joint_thermal_bounds']=bounds
    exec(compile(C.formula_source,'<same signed floor, actual confined residual>','exec'),namespace)
    result=namespace['sharp_cold_formula'](sa,sb,vl,vr,qa,qb,ka,kb,derivative)
    if not derivative:
        result=result+C.R.COLD.ALPHA*C.P.recovery_interval(I(sa,sb),I(vl,vr))
    return result
