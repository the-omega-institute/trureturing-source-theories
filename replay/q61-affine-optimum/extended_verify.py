#!/usr/bin/env python3
"""Exact extension of the independent certificate to the closed zero-rate face.
Run python3 -B extended_verify.py [affine_certificate.json], without -O.
Imports the independently implemented literal matrices and finite checks;
changes only the exact affine domain minimum and the nonpositive rate check.
No file writes. Standard library only.
"""
from fractions import Fraction as F
from contextlib import redirect_stdout
from io import StringIO
import json
import independent_verify as audit
assert __debug__, 'Assertions must be enabled'
LOW_B = F(18,23)

def margin_extended(self):
    # b chooses its own extremum; the other THREE coordinates vary independently.
    cb = self.c[3]
    extremum = audit.Q(LOW_B) if cb >= 0 else audit.CENTER[3]+audit.RADIUS
    return (self.at_center()+cb*(extremum-audit.CENTER[3])
            -audit.RADIUS*sum(abs(self.c[i]) for i in (1,2,4)))

audit.A.margin = margin_extended
original_check = audit.require_box_nonnegative

def require_extended(form, group, strict=False):
    if group == 'negative_pair_rate':
        group, strict = 'nonpositive_pair_rate', False
    original_check(form, group, strict)

audit.require_box_nonnegative = require_extended
assert (audit.CENTER[3]-audit.RADIUS-audit.Q(LOW_B)).sign() > 0
assert (-audit.RATE).margin() == 0
# Check irrational rotation at the actual zero-face fixture, not at sampled floats.
# c=8/23 and W=c+1-t+r-b+v = 1277/2300-(2/15)sqrt(2).
c = audit.Q(F(8,23))
W = c+1-audit.CENTER[1]+audit.CENTER[2]-LOW_B+audit.CENTER[4]
assert c.sign()>0 and W.sign()>0 and W.b != 0
assert W == audit.Q(F(1277,2300),F(-2,15))
assert audit.RATE.c[0]+audit.RATE.c[3]*LOW_B == 0
with redirect_stdout(StringIO()) as capture:
    audit.main()
result=json.loads(capture.getvalue())
result['domain']={'t_r_v_closed_center_radius':str(audit.RADIUS),
                  'b_lower':str(LOW_B),'b_upper':'1/2+sqrt(2)/5+1/10000000'}
result['zero_face_value']='0'
result['zero_face_rotation']={'c':'8/23','W':['1277/2300','-2/15'],
                              'c_over_W_irrational':True}
result['finite_horizon_scope']='n*V+O(1); no numerical constants transferred from the larger box'
print(json.dumps(result,indent=2))
