"""Exact example arithmetic extracted from the supplied preparation verifier.
Analytic cutoff proof: source §§1208–1210. Python standard library only.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
import math
checks=[]
def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

# Polynomial coefficients in increasing degree: the two radicands agree.
# (1+u)^2 - 4q = ((3+q^2)/2)^2 - 4q.
radicand = [Q(9, 4), Q(-4), Q(3, 2), Q(0), Q(1, 4)]
# v^2 + 2(1-q)^2, v=(1-q^2)/2.
alternate = [Q(1, 4)+2, Q(-4), Q(-1, 2)+2, Q(0), Q(1, 4)]
check('constant-trial radicand polynomial identity', radicand == alternate)
check('uniform source-bound strictness 2sqrt(2)<3', 8 < 9)
q, u, v, h = Q(1, 2), Q(5, 8), Q(3, 8), Q(4, 5)
check('example target parameters', u == (1+q*q)/2 and v == 1-u and h == q/u)
check('example pair floor squared', 4*u*v == Q(15, 16))
check('example constant F radicand', v*v+2*(1-q)**2 == Q(41, 64))
x = Q(7, 8)
check('floor-sheet radicand', (1+x)**2-4*h*x == Q(229, 320))
check('floor strictness sqrt(15)>19/5', 15 > Q(19, 5)**2)
check('affinity-gap rational comparison', Q(7, 10)**2 < Q(1, 2))
z = Q(7, 10)
exp_lower = sum((z**j / math.factorial(j) for j in range(4)), Q(0))
check('log(2)<7/10 via exponential partial sum', exp_lower > 2)
check('sqrt(6)>61/25', Q(61, 25)**2 < 6)
check('sqrt(15)<31/8', Q(31, 8)**2 > 15)
check('sqrt(2)<17/12', Q(17, 12)**2 > 2)
eta_lower = Q(61, 100)-Q(31, 96)-Q(17, 72)
check('eta rational lower bound', eta_lower == Q(367, 7200))
check('eta lower bound exceeds 1/20', eta_lower > Q(1, 20))
factorial_bound = Q(27, 10)**9 / math.factorial(9)
check('m=9 factorial bound below 1/20', factorial_bound < Q(1, 20))
check('example tail bound below v', Q(1, 20) < v)


result={'status':'passed','checks':checks,'checks_count':len(checks),
        'exact_arithmetic':{'exp_partial_sum_at_7_over_10':str(exp_lower),
                            'eta_lower':str(eta_lower),
                            'm9_factorial_upper':str(factorial_bound)},
        'scope':'Exact example arithmetic; the general theorem is the analytic proof in source sections 1208–1210.'}
Path(__file__).with_name('cutoff-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
