"""Exact whole-rectangle witness for the new actual-diagonal-norm theorem.

The theorem is in the last part of proof.txt. This file is not a cover.
Run sequentially after replay.py: python3.12 -B diagonal-supplement.py.
"""
import replay as R
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import resource
import time


def witness():
    sa,sb = Q(14999,10**7),Q(15001,10**7)
    va,vb = Q(8999,10**4),Q(9001,10**4)
    s,v = R.I(sa,sb),R.I(va,vb)
    u = s*(1-s)*v
    eta = s*(1-(1-s)*v)
    k = Q(21,10)
    assert (R.I(k)*u).hi*3 <= R.COLD.SCALE
    residual,w,t,trace2 = R.joint_thermal_bounds(s,v,k)
    beta = t/3-w.sqrt()
    assert beta.lo > eta.sqrt().hi
    eps = (u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert 0 < eps.lo <= eps.hi < R.COLD.SCALE//2
    offsq = 9*(1-trace2)
    assert offsq.lo > 0
    z = R.I(2).sqrt()*(eta.sqrt()/beta).cbrt()
    assert 0 < z.lo <= z.hi < R.COLD.SCALE
    zu = R.I(Q(z.hi,R.COLD.SCALE))
    f = (1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
    kap = f/4
    d = 1-4*u/(1-s-u)
    assert d.lo > 0 and kap.lo > 0
    ac2 = (1-4*eps**2)*offsq
    old = kap*ac2*d/(d+36*kap*eps**2)
    new = kap*ac2*d/(d+18*kap*eps**2)
    # Exact pointwise improvement formula, evaluated on the WHOLE box.
    improvement = 18*kap**2*ac2*d*eps**2/((d+18*kap*eps**2)*(d+36*kap*eps**2))
    assert improvement.lo > 0
    gain = min(k-2,Q(new.lo*10**6//R.COLD.SCALE,10**6))
    oldgain = min(k-2,Q(old.lo*10**6//R.COLD.SCALE,10**6))
    assert gain > oldgain >= Q(69,1000)
    return dict(status='PASS',s=[str(sa),str(sb)],v=[str(va),str(vb)],
                cap=str(k),all_complex_psd_ranks=True,all_warm_energies=True,
                actual_diagonal_norm='V=||(I-O_Q)D_w||^2 >= (9/2)r',
                same_energy_coercivity='E >= 2u+(2/9)d*V+kappa||O_P D_w||^2',
                crossing='||O_P D_w||/sqrt(u) >= (A_cross-2epsilon*sqrt(V/u))_+',
                new_completion='kappa*A_cross^2*d/(d+18*kappa*epsilon^2)',
                old_completion='kappa*A_cross^2*d/(d+36*kappa*epsilon^2)',
                old_completion_enclosure=old.show(),new_completion_enclosure=new.show(),
                strict_pointwise_improvement_enclosure=improvement.show(),
                old_rounded_gain=str(oldgain),new_rounded_gain=str(gain),
                proved_energy_coefficient=str(2+gain),
                no_direct_crossing_positivity_required=True,
                physical_statement='E >= proved_energy_coefficient*u at every warm energy on this whole closed rectangle',
                no_occupation_cover_claim=True)


def main():
    resource.setrlimit(resource.RLIMIT_CPU,(30,30))
    start = time.monotonic()
    result = witness()
    result.update(provenance_audit=R.provenance_audit(),
                  recovered_completion_audit=R.joint_coupling_audit(),
                  fast_log_audit=R.FAST_LOG_AUDIT,
                  replay_sha256=hashlib.sha256(Path(R.__file__).read_bytes()).hexdigest(),
                  supplement_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  elapsed_seconds_display_only=time.monotonic()-start,
                  cpu_seconds_hard_limit=30,single_process=True,
                  verification='analytic physical proof and integer/rational whole-rectangle witness; no independent review or Lean claim')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
