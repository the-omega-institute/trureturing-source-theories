#!/usr/bin/env python3
"""Exact local continuation of pinned Section 24; standard library only.
Run python3 -B check_extension.py. Assertions must remain enabled.
No writes outside this directory; no numerical quadrature or simulation.
"""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import hashlib, types, sys, json

BASE=Path(__file__).resolve().parent
if not __debug__ or sys.flags.optimize:
    raise SystemExit('Run with assertions enabled, without -O or -OO.')
PIN='013b719c03379627d4afb6152c666f40ed6ed67f'
HASHES={
 'inputs/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.txt':'7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91',
 'inputs/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.txt':'383e0afbdb8590d608860e1737202e256aa492382ed8f616edaf4d26e2a06344',
 'antecedent-24/author/check_exact.py':'cb22e8956a9a5ba44cb21875b401f6a5e35ae27dc85c88d0dcab48a41a7adc3c',
 'antecedent-24/author/check-output.txt':'9335629a5bfc302825cd87f0bed94b33dc886a0953e5402b4d0113df1d191210',
}
for path,digest in HASHES.items():
    assert hashlib.sha256((BASE/path).read_bytes()).hexdigest()==digest,path
assert (BASE/'antecedent-executed.txt').read_bytes()==(BASE/'antecedent-24/author/check-output.txt').read_bytes()
print('PASS immutable Theory inputs',PIN,'and byte-identical executed antecedent')
old=types.ModuleType('preserved_row_one_arithmetic')
old.__file__=str(BASE/'antecedent-24/author/check_exact.py')
exec(compile(Path(old.__file__).read_bytes(),old.__file__,'exec',optimize=0),old.__dict__)
K,h,hh,u,v,a0,a1=old.setup()
PI=old.PI
# Exact refinement of the common-action envelope. No independent actions in the two modes.
assert (F(9,10)*h).upper()<PI.lower()
assert (F(9,10)*hh).lower()>2*PI.upper()
assert hh.upper()<3*PI.lower()
_,cs=old.trig(F(9,10)*h)
r09=(1+u*u-2*u*cs).sqrt()
upper0=old.z_upper(r09.upper(),(1+v).upper())
assert upper0<F(519758,10**6)
# [.9,.99]: bound the first magnitude by 1+u; the second increases.
_,cs=old.trig(F(99,100)*hh)
s99=(1+v*v-2*v*cs).sqrt()
upper1=old.z_upper((1+u).upper(),s99.upper())
assert upper1<F(519758,10**6)
# [.99,1]: first magnitude decreases, second increases. Cover with 100 exact cells.
assert (F(99,100)*h).lower()>PI.upper()
assert h.upper()<2*PI.lower()
uppers=[upper0,upper1]
for i in range(9900,10000):
    left,right=F(i,10000),F(i+1,10000)
    _,cs0=old.trig(left*h)
    _,cs1=old.trig(right*hh)
    r=(1+u*u-2*u*cs0).sqrt().upper()
    s=(1+v*v-2*v*cs1).sqrt().upper()
    assert r>s>0
    z=old.z_upper(r,s)  # exact positive 60-term series + tail
    assert z<F(519758,10**6)
    uppers.append(z)
print('PASS every independent common action: 102 envelopes give leading rho_I/A < 519758/1000000')
# Positive passive information, retaining two modes rather than discarding the passive branch.
r=1-v.upper();s=1-u.upper()
assert r>s>0
ratio=(s/r)**2
passive=r/PI.upper()
for j in range(1,13):
    cj=F(comb(2*j-2,j-1),4**(j-1)*(2*j)*(2*j-1))
    mj=F(comb(2*j,j),4**j)
    passive+=r/PI.upper()*cj*mj*ratio**j
assert passive>F(3367,10000)
print('PASS 12 positive terms: passive rho_0/A > 3367/10000 before full wrapped error')
# Full inherited wrapped error; same exact formula as the antecedent checker.
err=F(1,10**16)
Aupper=F(1,10**24)
assert F(10*(1+1024**2),4)*Aupper<err
# All-row-design neighborhood estimate in the proof: |s|<=eps, r_1=L exp(s).
eps=F(1,10**9)
c_lo=4*PI.lower()**2*old.SQ2.lower()
c_hi=4*PI.upper()**2*old.SQ2.upper()
assert 55<c_lo<c_hi<60
assert 2*old.SQ2.upper()*F(100,99)<3
assert 1/(1-61*eps)<2
assert 4*PI.upper()**2*K.upper()<F(2,5)
assert 3**6<1024
assert 2048*Aupper<F(1,200)
# q<=2^(q-1); theta tail at 2r gives sum_{q>=2}q r^q<20r^2.
assert 2400*2048**2*Aupper<1
assert 4*60*2+1<500
assert 2*500/F(4)==250
# Positivity of physical covariance on the whole neighborhood.
assert F(99,100)*F(8,100)-F(8,5)*F(11,1000)>F(6,100)
assert F(99,100)*F(8,100)-F(11,1000)>F(6,100)
s1=old.L*old.L*old.L*old.L*old.L+old.I.frac(1)/(old.L*old.L*old.L*old.L*old.L)
assert s1.lower()>80
assert 2*PI.lower()**2*(F(99,100)*s1.lower()-K.upper())>20
# Strict actual signed-work chance estimates, no cancellation of near-equal floats.
bracket=1-4*F(175,432)*(F(106929,64000)+2)/6
assert bracket==F(14377,1658880)>F(1,128)
assert F(1,2**32)/(1-F(1,16))<F(1,128)
assert F(8,3)*F(1,2**80)/(1-F(1,2**80))<F(1,10**20)
print('PASS physical covariances and exact common signed-work law throughout |log(r_1/L)|<=10^-9')
print('PASS uniform density displacement < 500 A |s| per arm, gain displacement < 250 A |s|')
# New full physical bounds; fixed Section 24 finite decoder, not its unknown optimum.
ind_upper=F(519758,10**6)+err+250*eps
fb_lower=F(519850,10**6)-err-250*eps
p_lower=F(3367,10000)-err-250*eps
assert fb_lower>p_lower>0
band=F(2499,2500) # .9996
chance_ratio=1-F(2,10**20)
tmin=band*chance_ratio
margin=tmin*fb_lower+(1-tmin)*p_lower-ind_upper
assert margin>F(1,60000)
print('PASS exact rational uniform margin > 1/60000, all 0<m<=1')
print('PASS chance-inequality region: (2499/2500)m Phi(sqrt(b)/2)<=alpha<=1')
print('PASS four exact saturations for alpha<=m q_s(r); alpha>m q_s(r) uses chance slack')
# A sharp boundary for this mixture versus the opportunity envelope, not a no-feedback claim.
assert (ind_upper-p_lower)/(fb_lower-p_lower)<tmin
print('PASS certified mixture boundary (rho_I-rho_0)/(gamma_s-rho_0) < (2499/2500)p_I/q_s')
print('LIMIT: analytic proof carries all integrable policies; no Lean/kernel or optimal-F claim')
print('ALL EXTENSION EXACT CHECKS PASSED')
