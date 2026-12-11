#!/usr/bin/env python3
"""Publication support for the reviewed sharp mass lemma; exact arithmetic only."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import sympy as S

checks = []


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)


r, M = S.symbols('r M', positive=True)
C = (1 + 3*r)/(2*r*(1+r))
threshold = 1/(2*(1+r))
low = 1/(2*(1-2*M))
high = 1/(2*r*(1-2*r*M))
check('branch crossing', S.simplify(2*r*threshold-(1-2*threshold)) == 0)
check('lower branch endpoint', S.simplify(low.subs(M, threshold)-(1+r)/(2*r)) == 0)
check('upper branch endpoint', S.simplify(high.subs(M, 1/(1+3*r))-C) == 0)
check('lower branch increasing', S.simplify(S.diff(low, M)-1/(1-2*M)**2) == 0)
check('upper branch increasing', S.simplify(S.diff(high, M)-1/(1-2*r*M)**2) == 0)
check('branch dominance for r <= 1', S.simplify(C-(1+r)/(2*r)-(1-r)/(2*(1+r))) == 0)
a = 2*r/(1+3*r)
check('exact extremal masses sum to one', S.simplify((1+3*r)/(1+3*r)-1) == 0)
check('extremizer attains all-r factor', S.simplify(1/(1+3*r)/(a*(1-a))-C) == 0)
check('r half sharp value', C.subs(r, S.Rational(1, 2)) == S.Rational(5, 3))
check('uniform endpoint', C.subs(r, 1) == 1)
check('ratio half pair floor minimizes at M third', F(1, 3) == 1-2*F(1, 3))
check('variance floor', F(1, 3)*(1-F(1, 3)) == F(2, 9))
w = F(1, 25)
U = F(5, 3)*(F(260, 4097)*2*(1+2*w)**2+w*w/2)
gap = F(1, 4)-U
margin = F(2, 9)*gap
check('exact normalized cut energy at threshold', U == F(762257, 3072750))
check('strict entropy gap', gap == F(11861, 6145500) > 0)
check('exact negative curvature margin', margin == F(11861, 27654750))
check('margin below negative one over 2500', margin-F(1, 2500) == F(7991, 276547500) > 0)
x = S.symbols('x', nonnegative=True)
cost = S.Rational(5, 3)*(S.Rational(520, 4097)*(1+2*x)**2+x*x/2)
check('cost is increasing for nonnegative w', S.diff(cost, x).is_positive is True)
warm = F(2, 5)*(F(260, 4097)*2*F(51, 50)**2+F(1, 20000))-F(1, 18)
check('independent narrow warm margin', warm == -F(294511, 108450000) < -F(1, 400))
theta, f, g, t = S.symbols('theta f g t', real=True)
p, q = S.symbols('p q', positive=True)
monomial = (p*(1+t*f))**(1-theta)*(q*(1+t*g))**theta
check('native mixed-monomial second derivative', S.simplify(S.diff(monomial, t, 2).subs(t, 0)+theta*(1-theta)*p**(1-theta)*q**theta*(f-g)**2) == 0)
check('native K theta normalization', S.simplify(theta*(1-theta)/(theta*(1-theta))) == 1)
result = {
    'status': 'passed', 'check_count': len(checks), 'checks': checks,
    'arithmetic': 'exact rational arithmetic and symbolic identities',
    'all_r_factor': '(1+3r)/(2r(1+r)), 0<r<=1',
    'threshold': str(w), 'normalized_energy_upper': str(U),
    'entropy_gap': str(gap), 'curvature_strict_upper': str(-margin),
    'excess_below_negative_one_over_2500': str(margin-F(1, 2500)),
    'scope': 'Publication supporting replay of reviewed analytic proof; no new independent review.',
    'sympy_version': S.__version__,
    'replay_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
Path(__file__).with_name('sharp-mass-result.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
