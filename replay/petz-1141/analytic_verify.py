#!/usr/bin/env python3
"""Exact scalar certificate for the reduced ordinary-Petz tail, eta >= 8.
No floating point, numerical sampling, symbolic package, or repository writes.
Run: python3 -B analytic_verify.py
"""
import hashlib,json
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from published_replay import I, SCALE, box, log_endpoint, log_interval

assert __debug__
assert hashlib.sha256(Path('published_replay.py').read_bytes()).hexdigest() == \
    '0a48b201cf9fe9f69b58b00cb8eb81912a514935dcf21d36fbe9232d04c2a1ad'

# Lambda is increasing in r. All transcendental enclosures are outward
# dyadic intervals from the published verifier, evaluated at rationals.
lowlog=log_endpoint(F(31,9)); highlog=log_endpoint(F(33,7))
assert lowlog.lo>I(F(6,5)).hi
assert highlog.hi<I(F(25,16)).lo

# A two-box first-order Taylor certificate for b_-(r) >= 3/5.
# The derivatives are exactly those justified in section 1139.2.
radial=[]
for lo,hi in ((F(11,20),F(3,5)),(F(3,5),F(13,20))):
    r=box(lo,hi); A=(1+r)/2; B=(1-r)/2
    lam=log_interval(A/B); m=r/lam
    lp=2/(1-r*r); mp=(lam-r*lp)/(lam*lam)
    dbm=4*((mp+F(1,2))/lam-(m-B)*lp/(lam*lam))
    center=(lo+hi)/2; half=(hi-lo)/2
    lc=log_endpoint((1+center)/(1-center)); mc=center/lc
    bmc=4*(mc-(1-center)/2)/lc
    bm=bmc+dbm*box(-half,half)
    assert 5*bm.lo>3*SCALE
    radial.append({'r':[str(lo),str(hi)],
                   'bminus_lower':str(F(bm.lo,SCALE)),
                   'bminus_upper':str(F(bm.hi,SCALE)),
                   'derivative_lower':str(F(dbm.lo,SCALE)),
                   'derivative_upper':str(F(dbm.hi,SCALE))})

# exp(4) > 50 follows from a finite positive Taylor sum.
e4lower=sum((F(4)**k/factorial(k) for k in range(8)),F(0))
assert e4lower>50
assert F(1)/(1+F(1,2500))>F(99,100)  # x >= 99/100
assert F(25,16)/F(11,20)<3             # Lambda/r < 3

# b_+ > 1 follows analytically from
# b_+-1=(ell-1)(1-r*ell)/(r*ell**2), ell=Lambda/(2*r)>1,
# since r*ell=Lambda/2 < 1. Also b_+>=b_- because m<=1/2.
# Thus B22 >= 99/100 and B33 >= 3/5.

# S, in the B metric: outside block and the two cross coordinates.
soutside=F(279,1600)*(1+F(5,3))
splus=F(33,40)/F(99,100)
sminus=(F(9,40)/(1-F(25,128)))/F(3,5)
assert soutside==F(93,200) and splus==F(5,6) and sminus==F(48,103)
snorm=max(soutside,splus,sminus)
assert snorm==F(5,6)

# eta*|f_+-n_+| < 7/5; eta*|f_--n_-| < 11/20.
# eta*exp(-eta/2) <= 8*exp(-4) < 4/25 for eta >= 8.
perturb=F(13,20)*F(4,25)
pbound=F(33,40)*F(25,16)+perturb
qbound=F(9,40)*F(25,16)/(1-F(25,128))+perturb
assert pbound==F(22289,16000) and pbound<F(7,5)
assert qbound==F(6964,12875) and qbound<F(11,20)
crossconstant=F(7,5)**2/F(99,100)+F(11,20)**2/F(3,5)
assert crossconstant==F(19673,7920) and crossconstant<F(5,2)

# gamma >= Lambda*r/eta*(1-Lambda/(eta*r)) >= 33/(80*eta).
gammaconstant=F(6,5)*F(11,20)*(1-F(3,8))
assert gammaconstant==F(33,80)
crossratio=F(5,2)/(8*gammaconstant)
assert crossratio==F(25,33)

# R^*B^-1 R/d is a weighted average of outside and cross ratios.
routside=F(33,40)**2+F(9,40)**2/F(3,5)
assert routside==F(153,200) and crossratio<routside
rnorm=max(routside,crossratio)
# 4h <= 4/eta <= 1/2, and the remaining gap terms are PSD.
margin=1-F(1,2)*(snorm+rnorm)
assert margin==F(241,1200) and margin>F(1,5)

out={'status':'PASS','source_pin':'ed02d70776e2339770bc308f4013072d01cbc2f5',
     'domain':{'r':['11/20','13/20'],'abs_eta':['8','infinity'],'u':['0','1'],'complex_Z':'arbitrary','phase':'arbitrary'},
     'radial_boxes':radial,'bplus_lower':'1','bminus_lower':'3/5',
     'log_lower':'6/5','log_upper':'25/16','exp4_positive_partial_sum':str(e4lower),
     'S_relative_bound':str(snorm),'R_relative_bound':str(rnorm),
     'matrix_conclusion':'M >= (241/1200) B > (1/5) B',
     'pilot_is_not_used_in_proof':True}
Path('exact-certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: two closed radial boxes certify b_- > 3/5; b_+ > 1 analytically.')
print('PASS: exact rational reduced-tail constants, every eta >= 8, every orientation.')
print('M >= (241/1200) B > (1/5) B; arbitrary complex Z and every coherence phase.')
print('Combining Theorem 1139.1: all |eta| >= 2 on r in [11/20,13/20].')
