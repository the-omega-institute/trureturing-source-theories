#!/usr/bin/env python3
"""Independent symbolic audit of the spectral payment and sharp coefficient.

Imports no supplied proof/replay code. Symbolic identities and exact rational
comparisons support, but do not replace, the continuum proof in proof.txt.
"""
import json
import sympy as S

checks = []


def equal(name, lhs, rhs):
    assert S.simplify(lhs - rhs) == 0, name
    checks.append(name)


def positive(name, expression):
    assert expression > 0, name
    checks.append(name)


q, t, r, k = S.symbols('q t r k', positive=True)
P, M, eta = k**q, r**q, r-k
H = t**q/(1+t**q)*S.log(t**q/r**q)+S.log((1+r**q)/(1+t**q))
equal('derivative of the genuine fixed-reference entropy', S.diff(H, t),
      q**2*t**(q-1)*S.log(t/r)/(1+t**q)**2)
equal('reference entropy zero', H.subs(t, r), 0)
Elower = (q-1)*k**(q-2)*eta**2/((1+M)*(1+P))
Hupper = q**2*r**(q-1)*eta**2/(2*k*(1+P)**2)
equal('scalar energy-to-entropy bound before Bernoulli', Elower/Hupper,
      2*(q-1)/q**2*(k/r)**(q-1)*(1+P)/(1+M))
positive('strict scalar factor exceeds one half', S.Rational(255,256)**2-S.Rational(1,2))

# Treat Q=u^(q-1) as an independent positive symbol to check identities
# without relying on symbolic simplification of real powers.
u, Q, z = S.symbols('u Q z', positive=True)
N = u*Q
gamma = 1/(1+N)
f = (u-1)*(Q-1)/(N-1)
A = (gamma*(N-1+Q+u)-f)/2
B = (gamma*(1-N+Q+u)+f)/2
equal('thermal leading coefficient', A, gamma*N*(u+Q-2)/(N-1))
equal('thermal constant coefficient', B, gamma*(2*N-u-Q)/(N-1))
equal('thermal root at one', A-gamma*Q-gamma*u+B, 0)
equal('thermal root at reciprocal field', A/N-2*gamma+B, 0)
equal('literal hyperbolic coefficient divided by g',
      2*((u-1)/(2*S.sqrt(u)))*((Q-1)/(2*S.sqrt(Q)))/((N-1)/(2*S.sqrt(N))), f)

# Full product cold rotation: diagonal cells have weight z(1-z), the
# reversed cell z^2, and the forward cell (1-z)^2 with zero energy.
E11 = (u-1)*(Q-1)/(1+N)
Euu = N*E11
Eu1 = (u*u-1)*(Q*Q-1)/(1+N)
energy_over_g = ((Euu+E11)*z*(1-z)+Eu1*z*z)/(1+N)
entropy_over_field = (N-1)*z/(N+1)
equal('original cold quartic sharpness identity',
      energy_over_g-f*entropy_over_field,
      (u-1)*(Q-1)*(u+Q)*z*z/(N+1)**2)

kp, ell, gam = S.symbols('kp ell gam', positive=True)
h = gam*(k+kp-2)-ell*(k*kp-1)
nu = ell+(2*gam-ell)*k*kp-gam*(k+kp)
equal('cold matching uses input odds k', nu-k*h,
      (k-1)*(gam*(kp-k)+ell*(k*kp-1)))

# The coefficient comparison in the all-complex polar step uses
# w^(j/4)>=w>8/9 for j=1,2,3; hence the denominator exceeds 11/3.
positive('strict complex polar coefficient below nine', 9-32*S.Rational(3,11))
positive('log 512 exceeds six by two positive atanh terms', 9*2*(S.Rational(1,3)+S.Rational(1,81))-6)
equal('warm derivative reserve', S.Rational(1,6)-S.Rational(12,256), S.Rational(23,192))
equal('warm minus cold reserve', S.Rational(23,192)-S.Rational(5,64), S.Rational(1,24))
positive('first retained transition margin', S.Rational(1,24)-S.Rational(45,65536)-S.Rational(1,32))
positive('second retained transition margin', S.Rational(1,24)-S.Rational(1,32))
positive('warm small-ratio sign', S.Rational(1,10)-S.Rational(2,256))

# Arbitrary masses and physical odds: conjugacy swaps the mixed terms.
mi, mj, physical, a = S.symbols('mi mj physical a', positive=True)
cell = physical*mi+mj-physical**(1-a)*mi**(1-a)*mj**a-physical**a*mi**a*mj**(1-a)
equal('dual-exponent transfer at fixed masses and physical odds', cell.subs(a,1-a), cell)
equal('actual conjugate normalization g', (1/a)*(1/(1-a))/2, 1/(2*a*(1-a)))

print(json.dumps({'status':'PASS','exact_checks':len(checks),'checks':checks}, indent=2))
