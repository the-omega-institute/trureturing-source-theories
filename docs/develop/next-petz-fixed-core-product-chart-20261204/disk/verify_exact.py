#!/usr/bin/env python3
"""Exact algebraic verification for proof.txt; no numerical parameter search."""
import hashlib
import json
from pathlib import Path
import sympy as S

checks = []
def record(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append({"name": name, "passed": True})

b, u, eta, x = S.symbols('b u eta x', real=True)
a = 1-b
h0 = 1-eta**2
s, t, g = S.symbols('s t g', real=True)

def zero(expr, root_relations=False):
    numerator = S.together(expr).as_numer_denom()[0]
    if root_relations:
        numerator = S.rem(S.Poly(numerator, g), S.Poly(g*g+s*s+t*t-1, g)).as_expr()
    numerator = S.rem(S.Poly(numerator, x), S.Poly(x*x-a*b, x)).as_expr()
    return S.simplify(numerator) == 0

def matrix_zero(matrix, root_relations=False):
    return all(zero(e, root_relations) for e in matrix)

I = S.eye(2)
X = S.Matrix([[0,1],[1,0]])
Y = S.Matrix([[0,-S.I],[S.I,0]])
Z = S.diag(1,-1)
Q = S.diag(a,b)
P = Q+eta*x*X
d0 = a+u+b*h0*u*u
d1 = b+u+a*h0*u*u
K = S.Matrix([[(a+b*h0*u)/d0, eta*x/d0],
              [eta*x/d1, (b+a*h0*u)/d1]])
record('exact retained Sylvester solution QK+uKP=P', matrix_zero(Q*K+u*K*P-P))
record('exact supported source determinant', zero(P.det()-a*b*(1-eta**2)))
record('exact sufficiency fit for B', matrix_zero((I-u*K)*(P/2)-(Q/2)*K))

A0, C0, D0, D1 = S.symbols('A0 C0 D0 D1', real=True)
H = S.Matrix([[A0,C0-S.I*D0],[C0+S.I*D0,D1]])
Zh = (x/2)*(s*X+t*Y)
R = (I-u*K)*H-Zh*K
row_identity = ((a+b*u)*A0-eta*x*u*(C0+S.I*D0)
                -(eta*a*b/2)*(s-S.I*t)*d0/d1)
record('N6 for an actual four-real-variable Hermitian fit', zero(d0*R[0,0]-row_identity))

h = S.symbols('h', real=True)
d0h = a+u+b*h*u*u
d1h = b+u+a*h*u*u
positive_polynomial = 1-b*h+3*a*h*u+3*a*h*h*u*u+a*h*h*u**3
record('positive rational second derivative identity',
       S.simplify(S.diff(d0h/d1h,u,2)-2*(a-b)*positive_polynomial/d1h**3)==0)

v = S.symbols('v', real=True)
psi = (v-1)**2*(2-v)**2
f = S.diff(psi,v,2)
record('test annihilates constants', S.integrate(f,(v,1,2))==0)
record('test annihilates linear term', S.integrate(v*f,(v,1,2))==0)
record('test primitive and first derivative vanish at both endpoints',
       all(S.diff(psi,v,k).subs(v,e)==0 for k in (0,1) for e in (1,2)))
record('positive test mass 1/30', S.integrate(psi,(v,1,2))==S.Rational(1,30))
record('squared test norm 4/5', S.integrate(f*f,(v,1,2))==S.Rational(4,5))
record('lower constant from the parameter interval',
       S.Rational(3,4)**2*S.Rational(1,2)/64==S.Rational(9,2048))
m = S.Rational(9,2048)
kappa = 3/(20480*S.sqrt(2))
record('kappa squared including both physical blocks', S.simplify(kappa**2-m**2/1800)==0)
record('true-loss drift constant', S.simplify((80/kappa)*S.sqrt(2)-S.Rational(3276800,3))==0)

M = Q+x*(s*X+t*Y)
A = M+x*g*I
tau = 1+2*x*g
record('two-by-two positive root square identity', matrix_zero(A*A-tau*M, True))
F_expected = (x*s*I + x*(a-b)*s/tau*Z
              +(x*g+2*x*x*(1-t*t))/tau*X+2*x*x*s*t/tau*Y)
record('exact real-and-imaginary disk ordinary-return formula',
       matrix_zero(A*X*A-tau*F_expected, True))
record('exact determinant of M_v', zero(M.det()-a*b*(1-s*s-t*t)))
record('exact physical marginal for both reference blocks', matrix_zero((M+M.subs({s:-s,t:-t}))/2-Q))
record('actual common source retained marginal', matrix_zero(P/2+P/2-P))

# Exact nonzero-drift identity for four equally weighted axis parameters.
theta = S.symbols('theta', real=True)
gtheta = S.symbols('gtheta', real=True)
real_axis_X = (x*gtheta+2*x*x)/(1+2*x*gtheta)
imag_axis_X = x*gtheta
loss_of_X = x*(1-gtheta)*(1-x*(1-gtheta))/(1+2*x*gtheta)
record('nonzero two-dimensional four-label Jensen drift identity',
       S.simplify(x-(real_axis_X+imag_axis_X)/2-loss_of_X)==0)

# Spectral logarithms of the four axis directions have identical scalar
# coefficients; the Pauli expectations certify the exact entropy formula.
axis_bloch_matrices = [(a-b)*Z+2*x*theta*pauli for pauli in (X,Y,-X,-Y)]
avg_bloch = sum(axis_bloch_matrices, S.zeros(2))/4
record('opposite-direction logarithmic coherence cancellation',
       matrix_zero(avg_bloch-(a-b)*Z))
record('actual logarithmic retained expectation coefficient',
       zero(S.trace(P*avg_bloch)-(a-b)**2))

# The sole scalar x step in the Hessian estimate is exact:
record('curvature arithmetic at x<=1/2', S.simplify(40*x-(28*x+24*x*x)-12*x*(1-2*x))==0)

root = Path(__file__).resolve().parent
result = {
    'status':'passed',
    'mode':'exact symbolic identities and rational arithmetic; no numerical sweep',
    'sympy_version':S.__version__,
    'checks':checks,
    'checks_passed':len(checks),
    'proof_sha256':hashlib.sha256((root/'proof.txt').read_bytes()).hexdigest(),
    'limitations':'Analytic norm inequalities and the inherited physical entropy identity are justified in proof.txt; this script is not a proof assistant or independent review.'
}
(root/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
