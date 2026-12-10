#!/usr/bin/env python3
"""Exact algebra replay accompanying matrix-audit-proof.txt; no proof-assistant claim."""
import json
from pathlib import Path
import sympy as s

checks = {}

def check(name, expression):
    value = s.simplify(expression)
    is_zero = value.is_zero_matrix if isinstance(value, s.MatrixBase) else value == 0
    if not is_zero:
        raise AssertionError((name, value))
    checks[name] = True

n = s.symbols('n', integer=True, positive=True)
a, d, t = s.symbols('a d t', positive=True)
f = (a+t)**(-n)*(d+t)**(-n)
det_hessian = s.diff(f,a,2)*s.diff(f,d,2)-s.diff(f,a,d)**2
check('all_degree_integrand_hessian_determinant',
      det_hessian-n*n*(2*n+1)*(a+t)**(-2*n-2)*(d+t)**(-2*n-2))
k = s.symbols('k', positive=True)
check('perspective_homogeneity',
      k*(a/k+t/k)**(-n)*(d/k+t/k)**(-n)/k-k**(2*n)*f)

ell, sig, vel, ar, ai, zr, zi = s.symbols('ell sig vel ar ai zr zi', real=True)
alpha = ar+s.I*ai
z = zr+s.I*zi
abs2 = lambda w: s.expand(w*s.conjugate(w))
direct = vel-2*s.re(alpha*z)+abs2(alpha)*sig+abs2(z-s.conjugate(alpha)*sig)/(ell-sig)
square_completed = vel-ell*abs2(alpha)+abs2(z-ell*s.conjugate(alpha))/(ell-sig)
check('finite_Sherman_Morrison_complex_dual', direct-square_completed)
check('endpoint_quadratic_form',
      (vel-2*s.re(alpha*z)+abs2(alpha)*ell).subs({zr:ell*ar,zi:-ell*ai})
      -(vel-ell*abs2(alpha)))

I=s.I
X0=s.Matrix([[3,1+I],[1-I,4]])
Z0=s.Matrix([[3,I/2],[-I/2,4]])
R=s.diag(2,3)
X=R.inv()*X0*R.inv()
Z=R*Z0*R
assert X.det()>0 and Z.det()>0 and X0*Z0!=Z0*X0
check('diagonal_balancing_similarity',
      (R*X*R)*(R.inv()*Z*R.inv())-R*(X*Z)*R.inv())
assert all(s.simplify(R[i,i]**4-Z[i,i]/X[i,i])==0 for i in range(2))
checks['exact_noncommuting_inverse_power_examples']={}
for degree in range(1,7):
    lhs=s.trace((X.inv()*Z.inv())**degree)
    rhs=sum((X[i,i]*Z[i,i])**(-degree) for i in range(2))
    gap=s.factor(lhs-rhs)
    assert gap>0
    checks['exact_noncommuting_inverse_power_examples'][str(degree)]=str(gap)

V=s.Matrix([[s.Rational(3,5),4*I/5],[4*I/5,s.Rational(3,5)]])
K0=s.Matrix([[2,s.Rational(1,3)],[s.Rational(1,3),1]])
A=s.Matrix([[3,I],[-I,2]])
D=s.Matrix([[2,s.Rational(1,2)],[s.Rational(1,2),4]])
check('polar_rotation_unitary',V.H*V-s.eye(2))
C=V*K0
shift=s.Rational(3,2)
orig=(A+shift*s.eye(2)).inv()*C*(D+shift*s.eye(2)).inv()*C.H
rot=(V.H*A*V+shift*s.eye(2)).inv()*K0*(D+shift*s.eye(2)).inv()*K0
for degree in range(1,5):
    check(f'complex_polar_rotation_power_{degree}',s.trace(orig**degree)-s.trace(rot**degree))

p,r=s.symbols('p r',positive=True)
jp=s.Rational(1,3)+1/(12*p)
jr=s.Rational(1,3)+1/(12*r)
check('actual_J_trace_half',(jp*p+jr*r).subs(r,1-p)-s.Rational(1,2))

out={'status':'PASS','method':'exact SymPy algebra and rational matrix examples',
     'limitations':'The analytic minmax, entropy integration, operator Cauchy and supported limits are proved in matrix-audit-proof.txt; finite examples do not replace them.',
     'checks':checks}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':out['status'],'checks':len(checks)},indent=2))
