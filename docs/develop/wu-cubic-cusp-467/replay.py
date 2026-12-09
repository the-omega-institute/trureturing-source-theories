"""Exact interval checks of the cusp and the rational deficit margins."""
import hashlib
import json
import runpy
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace

helper = Path(__file__).resolve().parent.parent / "wu-cubic-orbit-463" / "replay.py"
src = helper.read_bytes()
h = SimpleNamespace(**runpy.run_path(str(helper)))
a,b,d = h.A0,h.B0,h.C0
z = h.z
x,y = Q(4,5),Q(2,5)
R = [[z(a),z(),z(0,d),z(x)],
     [z(),z(2*a),z(-y),z(0,-2*d)],
     [z(0,-d),z(-y),z(b),z()],
     [z(x),z(0,2*d),z(),z(2*b)]]
R2 = h.mm(R,R)
R3 = h.mm(R2,R)
T = h.tr(R3)
Q0 = h.bt(R3,0)
q = Q0/T
assert T == Q(5940758385,160801)
assert q == Q(537002683,49506319875)
rr = [h.I(lo,hi) for lo,hi in h.roots(R)]
assert rr[0].lo > Q(9,10)*h.S and rr[-1].hi < 33*h.S
pp = h.block_eigen(R3,0)+h.block_eigen(R3,2)
Hraw = 3*sum((r*r*r*r.log() for r in rr),h.I(0))-sum((h.xlog(v) for v in pp),h.I(0))
kraw = Q0*h.I(4097*q).log()+(T-Q0)*h.I(Q(4097,4096)*(1-q)).log()
av,aa,bv,bb = h.bloch(R,0),h.bloch(R2,0),h.bloch(R,2),h.bloch(R2,2)
ca = h.dot(av,av)*h.dot(aa,aa)-h.dot(av,aa)**2
cb = h.dot(bv,bv)*h.dot(bb,bb)-h.dot(bv,bb)**2
assert ca > 0 and cb == 0
N = 256**2*h.dot(aa,aa)*h.dot(bv,bv)+16**2*h.dot(av,av)*h.dot(bb,bb)+8192*h.dot(av,aa)*h.dot(bv,bb)
scalar = 128*h.bt(R2,0)*h.bt(R,2)+8*h.bt(R,0)*h.bt(R2,2)
joint = scalar+2*(h.I(N)+8192*h.I(ca*cb).sqrt()).sqrt()
f = h.GAMMA*(4096*Q0+T-Q0-joint)-h.ALPHA*(Hraw+kraw)
assert f.lo > Q(9,10)*h.S
assert f.lo >= Q("0.919300130122")*h.S
assert f.hi <= Q("0.919300130123")*h.S
assert (f/T).lo >= Q("0.000024883082")*h.S
assert (f/T).hi <= Q("0.000024883083")*h.S

eps,pwidth = Q(1,10**6),Q(1,10**12)
assert (Q0-6534*eps)/(T+13068*eps) > Q(1,125)
assert (Q0+6534*eps)/(T-13068*eps) < Q(13,1000)
assert (3*h.I(99).log()).hi < 14*h.S
assert h.I(Q(4097*13,1000)).log().hi < 4*h.S
assert h.ALPHA.hi < Q(253,1000)*h.S
lip = 13068*(h.GAMMA*(4096+256+16)+18*Q(253,1000))
assert lip < 92000
n = 33**4
energy_derivative = Q(4*n,8000)*(4096+512+16)+Q(n,1000)*(16*(4096+512+16)+4*(512+16))
entropy_derivative = Q(3,2)*40*n+Q(1,2)*60*16*n
assert energy_derivative == Q(11623211721,125)
assert entropy_derivative == 640397340
assert energy_derivative+entropy_derivative == Q(91672879221,125) < 10**9
remaining_raw = Q(9,10)-92000*eps-10**9*pwidth
assert remaining_raw == Q(807,1000)
assert T+13068*eps+16*n*pwidth < 40000
assert remaining_raw/40000 > Q(1,50000)
assert 143748 == 4*33**3 < 200000*d
assert 200000*pwidth == Q(2,10**7)
assert max(200000*pwidth,Q(2,5)*Q(1,10**6))+Q(5,10**7) < eps

assert a+b == 17 and a*b-d*d == 16
eps0 = Q(1,1000)
shift = Q(21,25)+eps0
assert 1-shift > Q(1,8)
assert 1+shift < 2 and 2+shift < 3
assert 16+shift < 17 and 32-shift > 31 and 32+shift < 33
qmax = 9*(a**3+(2*a+b)*d*d)+34*Q(21,25)**2+(4*a+b)*Q(2,5)**2
assert qmax == Q(40499357819,100500625) < 403
assert qmax+6534*eps0 < 410
assert Q(410*33,31**4) < Q(3,200)
tracial_warm = Q(9,16)*Q(14,33)*Q(31,33)**3*(1-Q(17,31)**2)/(1+Q(17,33)**3+Q(3,33)**3+Q(2,33)**3)
assert tracial_warm == Q(54684,449735) > Q(3,25)
emin = Q(1998,1999)*(Q(3,25)-Q(4,2997))
acmax = Q(200,621)
theta = 1-acmax/Q(999,2000)
assert theta == Q(220379,620379)
surplus = theta*emin-Q(1,25)-acmax/4096
assert surplus == Q(19563855761,9524256929280) > Q(1,500)
assert h.LN2.lo > Q(69,100)*h.S
assert h.LN2.hi < Q(3,4)*h.S
# exp(-1/2000) >= 1-1/2000 >999/1000.
assert Q(1,2)*(1-Q(1,2000)) > Q(999,2000)
# Explicit finite-series verifications for loose logarithm bounds in (9).
def exp_partial(qv,m):
    term=Q(1); out=term
    for k in range(1,m+1):
        term *= qv/k
        out += term
    return out
assert exp_partial(Q(4),12) > 33
assert exp_partial(Q(20),40) > 162*n
assert exp_partial(Q(5),15) > 99
assert exp_partial(Q(2),6) > 3

out = {
 "status":"PASS",
 "helper_sha256":hashlib.sha256(src).hexdigest(),
 "cusp_anchor":{"T":str(T),"q":str(q),"ca":str(ca),"cb":str(cb),
  "f_star_raw":f.coarse(),"F_star_normalized":(f/T).coarse(),
  "root_intervals":[v.coarse() for v in rr]},
 "theorem_A":{"root_radius":str(eps),"p_width":str(pwidth),
  "cubic_root_Lipschitz_majorant":"92000","p_derivative_majorant":"1000000000",
  "raw_surplus_lower":str(remaining_raw),"normalized_margin":"1/50000",
  "cusp_amplitude_displacement_upper":str(200000*pwidth),
  "bad_phase_half_width":"1/1000000"},
 "theorem_B":{"root_radius":str(eps0),"Q3_center_max":str(qmax),
  "tracial_warm_margin":str(tracial_warm),"actual_warm_margin":str(emin),
  "thermal_theta_min":str(theta),"final_surplus":str(surplus),
  "normalized_margin":"1/500"},
 "continuum":"Analytic proof in Theory 467."}
print(json.dumps(out,indent=2))
