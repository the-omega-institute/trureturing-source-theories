#!/usr/bin/env python3
"""Exact rational and outward-Arb replay. No builds, network, or repo writes.
Run: python3 -B replay.py
"""
import json
from pathlib import Path
import sympy as sp
from flint import arb, ctx

ctx.prec = 192
Q = sp.Rational
I = sp.I
OUT = Path(__file__).resolve().parent

def aq(x):
    x = Q(x)
    return arb(int(x.p)) / arb(int(x.q))

def interval(a, b):
    a, b = aq(a), aq(b)
    return a.union(b)

def rotation(i, j, phase):
    c, s = Q(399, 401), Q(40, 401)
    u = sp.eye(4)
    u[i, i] = u[j, j] = c
    u[i, j], u[j, i] = -sp.conjugate(phase)*s, phase*s
    assert u.H*u == sp.eye(4)
    return u

Jc, Jw = sp.zeros(4), sp.zeros(4)
Jc[0, 2] = Jc[1, 3] = 1
Jw[0, 1], Jw[2, 3] = 1, -1
assert Jc*Jw + Jw*Jc == sp.zeros(4)
assert Jc*Jw.H + Jw.H*Jc == sp.zeros(4)
for J in (Jc, Jw):
    assert J*J == sp.zeros(4)
    assert J*J.H + J.H*J == sp.eye(4)

U = rotation(0, 3, I)*rotation(0, 1, 1)*rotation(1, 3, 1)
x = list(map(sp.Integer, (1, 2, 4, 9)))
M = sp.simplify(U*sp.diag(*x)*U.H)
T = sum(v**3 for v in x)
rho = sp.simplify(M**3/T)
assert T == 802 and sp.trace(rho) == 1
invariants = []
for J in (Jc, Jw):
    invariants.append(tuple(sp.simplify(v) for v in (
        sp.trace(rho*J*J.H),
        sp.trace(M**2*J*M*J.H)/T,
        sp.trace(M*J*M**2*J.H)/T)))
# Independent exact readback through the original observable generator.
# The scalar Gibbs normalization cancels in G L(G^-1 M G^-1) G.
physical_energy_checks = []
for warm in (Q(1), Q(23,10), Q(4)):
    G0 = sp.diag(1, sp.sqrt(warm), 2, 2*sp.sqrt(warm))
    X0 = G0.inv()*M*G0.inv()
    LX = sp.zeros(4)
    expected = 0
    for J, odds, row in zip((Jc,Jw),(Q(4),warm),invariants):
        N, QQ = J.H*J, J*J.H
        LX += ((N*X0+X0*N-2*J.H*X0*J)
               +odds**3*(QQ*X0+X0*QQ-2*J*X0*J.H))/(1+odds**3)
        qq, aa, bb = row
        expected += Q(9,4)*(odds**3*qq+1-qq-odds**2*aa-odds*bb)/(1+odds**3)
    assert sp.simplify(Q(9,8)*sp.trace(M**2*G0*LX*G0)-T*expected) == 0
    physical_energy_checks.append(str(warm))

cycle = sp.simplify(sp.im(rho[0, 1]*rho[1, 3]*rho[3, 0]))
assert cycle != 0
parity = sp.diag(1, -1, -1, 1)
assert rho*parity != parity*rho

# Symbolic differentiation of the literal cubic energy and Gibbs field.
t, q, A, B, a = sp.symbols('t q A B a', positive=True)
E = Q(9, 4)*(t**3*q + 1-q-t**2*A-t*B)/(1+t**3)
f = E-a*(3*q*sp.log(t)+sp.log(1+t**-3))
P = (-4*a*q*t**6+3*A*t**5+6*B*t**4
     +(9-4*a)*(2*q-1)*t**3-6*A*t**2-3*B*t+4*a*(1-q))
assert sp.factor(sp.diff(f,t)-3*P/(4*t*(1+t**3)**2)) == 0

# All transcendental comparisons below are outward Arb comparisons.
alpha = aq(Q(15,28))/arb(4).log()
assert alpha > 0 and alpha < aq(Q(1,2))
S = -sum(aq(v**3/T)*aq(v**3/T).log() for v in x)

def energy(tval, row):
    qq, aa, bb = map(aq, row)
    return aq(Q(9,4))*(tval**3*qq+1-qq-tval**2*aa-tval*bb)/(1+tval**3)

def field(tval, row):
    return 3*aq(row[0])*tval.log()+(1+tval**-3).log()

def delta(tval):
    return (energy(arb(4),invariants[0])+energy(tval,invariants[1])
            -alpha*(-S+field(arb(4),invariants[0])+field(tval,invariants[1])))

def poly(tval):
    qq, aa, bb = map(aq,invariants[1])
    return (-4*alpha*qq*tval**6+3*aa*tval**5+6*bb*tval**4
            +(9-4*alpha)*(2*qq-1)*tval**3-6*aa*tval**2
            -3*bb*tval+4*alpha*(1-qq))

lo, hi, upper = Q(228578,100000),Q(228579,100000),Q(40001,10000)
signs = {str(z):str(poly(aq(z))) for z in (0,1,lo,hi,upper,16)}
assert poly(arb(0)) > 0
assert poly(arb(1)) < 0
assert poly(aq(lo)) < 0 and poly(aq(hi)) > 0
assert poly(aq(upper)) > 0 and poly(arb(16)) < 0
# Three disjoint sign crossings + Descartes' <=3 roots exhaust all positive roots.
minimum_box = delta(interval(lo,hi))
assert minimum_box > aq(Q(3,200))
assert delta(arb(1)) > aq(Q(3,10))
assert delta(aq(upper)) > aq(Q(3,200))
assert delta(arb(4)) > aq(Q(9,250))
assert delta(aq(Q(23,10))) < aq(Q(2,125))
assert Q(9,250)-Q(2,125) == Q(1,50)

# Explicit two-field and full-matrix tube constants, proved analytically in proof.txt.
# d/dR of the normalized center deficit is <12 on 3<=R<=5, 1<=t<=5.
# A rational upper bound for the energy derivative is <1 there.
assert Q(9,4)*(Q(3,3**4)+Q(1,3**2)+Q(2,3**5)
                 +Q(2,3**3)+Q(1,3**6)) < 1
# alpha'(R): f'(R)<=3/R^2, log R>1, f(R)<1 imply |alpha'|<=1/2.
assert Q(3,4)*(Q(1,3)+Q(1,3)) == Q(1,2)
assert arb(3).log() > 1 and arb(4000).log() < 9
assert 3*arb(10).log() < 7 and 2*arb(126).log() < 10
# Operator-norm root derivative: 276*10^2 < 30000.
assert (108+Q(1,2)*12*(8+10+10))*100 == 27600 < 30000
radius, field_radius = Q(1,100000),Q(1,10000)
homogeneous_lower = T*(Q(3,200)-12*field_radius)-30000*radius
mass_upper = T+1200*radius
assert homogeneous_lower > 10
assert mass_upper < 803
assert Q(10,803) > Q(1,100)

result = {
 'arithmetic':'rational SymPy identities; outward Arb at 192 bits',
 'T':str(T), 'root_spectrum':[str(v) for v in x],
 'invariants_cold_warm':[[str(v) for v in row] for row in invariants],
 'intrinsic_complex_cycle':str(cycle), 'parity_commutator_nonzero':True,
 'polynomial_identity':True, 'original_generator_exact_warm_checks':physical_energy_checks,
 'polynomial_sign_enclosures':signs,
 'unique_warm_minimizer_bracket':[str(lo),str(hi)],
 'minimum_deficit_enclosure':str(minimum_box),
 'delta_1':str(delta(arb(1))), 'delta_4':str(delta(arb(4))),
 'delta_23_over_10':str(delta(aq(Q(23,10)))),
 'delta_upper':str(delta(aq(upper))),
 'endpoint_comparison_failure_strict_gap':'1/50',
 'baseline_full_warm_interval':['1',str(upper)],
 'baseline_uniform_deficit_lower':'3/200',
 'two_parameter_tube':{
   'cold_R':['39999/10000','40001/10000'], 'warm_t':'1 <= t <= R',
   'root_operator_radius':str(radius), 'homogeneous_deficit_lower':str(homogeneous_lower),
   'mass_upper':str(mass_upper),'normalized_deficit_lower':'1/100'},
 'no_builds_or_external_writes':True}
(OUT/'replay-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
