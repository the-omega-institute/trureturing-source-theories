"""Exact whole-box comparison at the saved baseline frontier; no slab claim."""
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import resource
import sharp_replay as R

resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
sa, sb = Q(130659, 10**8), Q(130661, 10**8)
va, vb = Q(65549, 10**5), Q(65551, 10**5)
ka, kb = Q(20449, 10000), Q(20450, 10000)
s, v = R.I(sa, sb), R.I(va, vb)
u = s*(1-s)*v
eta = s*(1-(1-s)*v)
oldw, oldt, _ = R.coupled_thermal_residual(s, v, kb)
_, w, t, _ = R.joint_thermal_bounds(s, v, kb)
oldbeta = oldt/3-oldw.sqrt()
beta = (t-R.I(8).sqrt()*w.sqrt())/3
oldangle = (u.sqrt()/(oldbeta-eta.sqrt())).cap(s.sqrt()/oldbeta)
gap = beta-eta.sqrt()
dg = (gap**2+4*u).sqrt()
angle = (2*u/(dg*(dg+gap))).sqrt().cap(s.sqrt()/beta)
tau0 = (1+R.I(8).sqrt())/3
oldtau = tau0+(2-tau0**2).sqrt()*oldw.sqrt()
tau = tau0*(1-s-u).sqrt()+(2-tau0**2).sqrt()*w.sqrt()
old = R.INHERITED_COLD_FORMULA(sa,sb,va,vb,R.Q0,R.Q0,ka,kb)
new = R.sharp_cold_formula(sa,sb,va,vb,R.Q0,R.Q0,ka,kb)
deriv = R.sharp_cold_formula(sa,sb,va,vb,R.Q0,R.Q1,ka,kb,True)
_, recovery = R.entropy_warm_lower(sa,sb,va,vb)
assert beta.lo > oldbeta.hi
assert angle.hi < oldangle.lo
assert tau.hi < oldtau.lo
assert new.lo > old.hi
assert deriv.lo > 0
result = dict(status='PASS',scope='entire closed s,v rectangle and conditional closed energy-ratio bin',
              s=[str(sa),str(sb)],v=[str(va),str(vb)],
              comparison_q=str(R.Q0),
              q_derivative_slab=[str(R.Q0),str(R.Q1)],energy_ratio=[str(ka),str(kb)],
              old_thermal_residual=oldw.show(),new_thermal_residual=w.show(),
              old_beta=oldbeta.show(),new_beta=beta.show(),
              old_angle_upper_function=oldangle.show(),new_angle_upper_function=angle.show(),
              old_trace_upper_function=oldtau.show(),new_trace_upper_function=tau.show(),
              old_sufficient_floor=old.show(),new_sufficient_floor=new.show(),
              strict_floor_improvement_lower=str(Q(new.lo-old.hi,R.COLD.SCALE)),
              whole_q_derivative=deriv.show(),recovery_lower=str(recovery),
              all_complex_ranks_and_phases=True,
              no_physical_attainment_or_occupation_cover_claim=True,
              source_sha256=hashlib.sha256(Path(R.__file__).read_bytes()).hexdigest(),
              witness_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              proof_sha256=hashlib.sha256(Path('sharpening.txt').read_bytes()).hexdigest())
print(json.dumps(result,indent=2))
