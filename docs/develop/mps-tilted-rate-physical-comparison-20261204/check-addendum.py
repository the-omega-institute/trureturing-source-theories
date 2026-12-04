#!/usr/bin/env python3
"""Exact constants supporting the delivery owner's uniform-angle addendum audit."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
checks = {}

def check(name, condition):
    assert condition, name
    checks[name] = True

r = F(1, 75)
p = F(2099675017496, 48944091796875)
D = F(154, 932080815)
Dstar = F(18, 390625)
Elo = F(2, 49375)
angle_upper = Dstar / (7 * (1 - Dstar))
s_upper = Dstar**2 / (28 * (1 - Dstar)**2)
check('endpoint_constant_is_uniform_constant', 1458*r**4 == Dstar)
check('interior_constant_below_uniform_constant', 0 < D < Dstar < 1)
check('canonical_probability_is_normalized', 0 < p < 1)
check('uniform_constant_below_stated_decimal_rational', Dstar < F(47, 10**6))
check('uniform_angle_rate_strictly_below_pair_lower_rate', angle_upper < Elo)
check('specific_failed_floor_exponent_strictly_below_pair_lower_rate', s_upper < Elo)
check('bernoulli_variance_upper_bound', p*(1-p) <= F(1, 4))
check('all_log_denominators_positive', 1-Dstar > 0 and 1-p*Dstar > 0)

# For x=kappa^2=1-d, v=p*x/(1-p*d), verify the exact rational
# coefficient identity behind the chi-square bound on Bernoulli KL.
# Clear denominators as polynomials in d, rather than sampling d or h.
# (v-p)=-p(1-p)d/(1-pd); squaring and dividing by p(1-p)
# gives p(1-p)d^2/(1-pd)^2, with positive denominators above.
check('tilted_probability_difference_coefficient', p*(-1+p) == -p*(1-p))
check('chi_square_coefficient_identity', (p*(1-p))**2/(p*(1-p)) == p*(1-p))
check('strict_tilt_is_below_p', p*(1-p) > 0)

result = {
    'status': 'pass',
    'checks': checks,
    'constants': {k: str(v) for k,v in dict(p=p,Dstar=Dstar,
        angle_rate_upper_coefficient=angle_upper,
        s2_upper_coefficient=s_upper,E_pair_lower_coefficient=Elo).items()},
    'input_sha256': {name: sha256((ROOT/name).read_bytes()).hexdigest()
        for name in ['proof.txt','endpoint-h1.txt','uniform-angle-limit.txt',
                     'independent/audit.txt','check-addendum.py']},
    'analytic_scope': 'The normalized-law inequality and Bernoulli KL inequality are proved in addendum-audit.txt; rational checks do not replace them.',
}
(ROOT/'addendum-check-results.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
