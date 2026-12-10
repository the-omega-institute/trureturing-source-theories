#!/usr/bin/env python3
"""Exact finite checks for audit.txt / append.txt; no floating point or Lean.

Run: python3 -B replay.py
Only reads the pinned Theory object. All mathematical assertions use SymPy.
Finite checks illustrate the analytic proofs; they do not certify quantifiers.
"""
import hashlib
import subprocess
import sys

import sympy as s

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
PIN = "994c65af48c97001e1ddb5de5370c11f97109328"
REPO = "/Users/macstudio/omega/trureturing-source-theories"
PATH = "docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION_CONTINUATION_I.md"
source = subprocess.check_output(
    ["git", "--no-optional-locks", "-C", REPO, "show", f"{PIN}:{PATH}"],
    env={**__import__("os").environ, "GIT_NO_LAZY_FETCH": "1"},
)
sec83 = source[source.index(b"## 83. ") :]
print("Theory pin:", PIN)
print("Pinned section 83 SHA256:", hashlib.sha256(sec83).hexdigest())
print("SymPy:", s.__version__)


def zero(expr):
    result = s.cancel(expr)
    if result != 0:
        result = s.simplify(result)
    assert result == 0, result


z, x, q, r, L, a = s.symbols("z x q r L a", nonzero=True)
F = z * (1 + q) / (1 - q)
G2 = 4 * z**2 * q / (1 - q)**2
psi = F - 2 * G2 / (L + 2 * F)
Psi = z * ((L + 2*z) + (L - 2*z)*q) / ((L + 2*z) - (L - 2*z)*q)
zero(psi - Psi)
print("PASS: physical Schur complement and cancelled conormal formula")

# Endpoint conormals of the actual cable solution, not a lumped replacement.
t, b, U, W = s.symbols("t b U W", positive=True)
u = (U*s.sinh(z*(b-t)) + W*s.sinh(z*t))/s.sinh(z*b)
zero(s.diff(u, t, 2) - z*z*u)
zero(-a*s.diff(u, t).subs(t, 0) - a*z*(s.coth(z*b)*U-W/s.sinh(z*b)))
zero(a*s.diff(u, t).subs(t, b) - a*z*(s.coth(z*b)*W-U/s.sinh(z*b)))
print("PASS: cable ODE and both physical endpoint-current signs")

# Known-lead scalar change and its nonzero derivative.
P, ell, c, S = s.symbols("P ell c S", positive=True)
V = P + ell
D = P + ell + S
T = 1/(V-c*c/D)
zero(c*c/(V-1/T)-P-ell-S)
zero(s.diff(T, S) + c*c*T*T/(D*D))
print("PASS: symmetric current (1,1) deembedding and derivative sign")

# Exact complete six-vertex physical matrix, at b_j=n_j log(2), z=2.
def cable(n, zz):
    ee = s.Integer(2)**(n*zz)
    return zz*(ee*ee+1)/(ee*ee-1), 2*zz*ee/(ee*ee-1)


zz = s.Integer(2)
pp = 1+zz*zz
ff, gg = cable(1, zz)
K = s.diag(pp, pp, pp, pp, 2*(zz*zz+1), 3*(2*zz*zz+3))
for u0, v0, n, aa in [(0,2,1,1), (1,3,1,1), (2,4,1,2),
                         (4,3,1,2), (2,5,2,3), (5,3,2,3)]:
    f0, g0 = cable(n, zz)
    K[u0,u0] += aa*f0
    K[v0,v0] += aa*f0
    K[u0,v0] -= aa*g0
    K[v0,u0] -= aa*g0
assert all(K[:j, :j].det() > 0 for j in range(1, 7))
S0 = 0
for n, aa, eta, gamma in [(1,2,1,1), (2,3,2,3)]:
    f0, g0 = cable(n, zz)
    S0 += aa*(f0-2*g0*g0/(eta*zz*zz+gamma+2*f0))
T0 = 1/(pp+ff-gg*gg/(pp+ff+S0))
answer = K.inv()*s.Matrix([1,1,0,0,0,0])
zero(answer[0]-T0)
zero(answer[1]-T0)
print("PASS: exact positive full physical matrix and simultaneous-tip response", T0)

# Canonical load realization by positive capacities and conductances.
cc, lam, delta = s.symbols("cc lam delta", positive=True)
kap = cc+delta
mass = kap**2/(cc*lam)
ground = kap*delta/cc
effective = kap-kap**2/(mass*x+ground+kap)
zero(effective-delta-cc*x/(x+lam))
zero(cc-cc**2/((cc/lam)*x+cc)-cc*x/(x+lam))
print("PASS: zero-ground and strictly positive-ground lump realizations")

# Same canonical load, different fully positive physical total capacities.
load = x+2+x/(x+2)
for kappa, leaf_mass, leaf_ground, hub_ground in [
    (s.Rational(3,2),s.Rational(9,8),s.Rational(3,4),s.Rational(3,2)),
    (s.Integer(2),s.Integer(2),s.Integer(2),s.Integer(1)),
]:
    zero(x+hub_ground+kappa-kappa*kappa/(leaf_mass*x+leaf_ground+kappa)-load)
print("PASS: same load with normalized lumped capacity 17/8 or 3")

# Persistent shared smaller divisor; BOTH loads have positive decorations.
load2 = x/2+1+s.Rational(2,3)*x/(x+1)+x/(2*(x+2))+s.Rational(4,3)*x/(x+4)
zero(load2 - (load/2+2*x/load))
l1, l2 = load.subs(x,z*z), load2.subs(x,z*z)
r1, r2 = s.cancel((l1+2*z)/(l1-2*z)), s.cancel((l2+2*z)/(l2-2*z))
zero(r2-r1*r1)
Y = s.symbols("Y")
gcd = s.polys.polytools.gcd(s.Poly(Y-r1,Y,domain=s.QQ.frac_field(z)),
                           s.Poly(Y**2-r2,Y,domain=s.QQ.frac_field(z))).monic()
zero(gcd.as_expr()-(Y-r1))
assert s.limit(-r1,z,s.oo) == -1
zero((Y**2-r2).subs(Y,-r1))
assert s.cancel((-r1)-r1) != 0
def phi(qq, rr):
    return z*(rr+qq)/(rr-qq)
zero(phi(q*q,r2)-(phi(q,r1)+phi(-q,r1))/2)
print("PASS: r_long=r_short^2; shared Y=r_short; exclusive primitive Y=-r_short")
print("short canonical load:", load)
print("long canonical load:", load2)

# Top first- and second-order pole coefficients, including the length derivative.
dr, dq, ddr, ddq, db, dl, H = s.symbols("dr dq ddr ddq db dl H")
base = z+2*z*q/(r-q)
first = s.diff(base,r)*dr+s.diff(base,q)*dq
second = (s.diff(first,r)*dr+s.diff(first,q)*dq+
          s.diff(first,dr)*ddr+s.diff(first,dq)*ddq)
zero(s.cancel(first*(r-q)**2).subs(q,r)-2*z*r*(dq-dr))
zero(s.cancel(second*(r-q)**3).subs(q,r)-4*z*r*(dr-dq)**2)
top = -4*z*dl/(L-2*z)**2+2*z*((L+2*z)/(L-2*z))*db
zero(top*(L-2*z)**2/(2*z)-(db*(L*L-4*z*z)-2*dl))
print("PASS: top double/triple poles and 2 dl = db (l^2-4z^2)")

# Exact Jacobian certificates at actual positive shifts and commensurate lengths.
# b=exponent*log(2); derivatives are with respect to b, NOT to the exponent.
def jacobian_row(zz, branches):
    row = []
    xx = zz*zz
    for aa, n, eta, gamma, terms in branches:
        qq = s.Rational(1,4)**(n*zz)
        ll = eta*xx+gamma+sum(ci*xx/(xx+li) for ci,li in terms)
        ap, cm = ll+2*zz, ll-2*zz
        denom = ap-cm*qq
        val = zz*(ap+cm*qq)/denom
        d_b = -4*zz*zz*ap*cm*qq/denom**2
        d_l = 8*zz*zz*qq/denom**2
        row += [val, aa*d_b, aa*d_l*xx, aa*d_l]
        for ci, li in terms:
            row += [aa*d_l*xx/(xx+li), -aa*d_l*ci*xx/(xx+li)**2]
    return row


def determinant_certificate(name, branches):
    dim = sum(4+2*len(bb[4]) for bb in branches)
    matrix = s.Matrix([jacobian_row(s.Integer(j), branches) for j in range(1,dim+1)])
    det = matrix.det(method="domain-ge")
    assert det != 0
    num, den = s.fraction(det)
    print("PASS:", name, "exact Jacobian rank", dim,
          "determinant sign", s.sign(det),
          "numerator/denominator digits", len(str(abs(num))), len(str(den)),
          "rational SHA256", hashlib.sha256(str(det).encode()).hexdigest())


determinant_certificate("two affine branches, lengths log(2),2 log(2)", [
    (s.Integer(2),1,s.Integer(1),s.Integer(1),[]),
    (s.Integer(3),2,s.Integer(2),s.Integer(3),[]),
])
determinant_certificate("decorated shared-divisor example", [
    (s.Integer(2),1,s.Integer(1),s.Integer(2),[(s.Integer(1),s.Integer(2))]),
    (s.Integer(3),2,s.Rational(1,2),s.Integer(1),[
        (s.Rational(2,3),s.Integer(1)),(s.Rational(1,2),s.Integer(2)),
        (s.Rational(4,3),s.Integer(4))]),
])

# Capacity-preserving collision contrast and exact quadratic reciprocal identity.
tt, DD = s.symbols("tt DD")
weights, contrasts = [s.Integer(2),s.Integer(3)], [s.Integer(3),s.Integer(-2)]
assert sum(ai*xi for ai,xi in zip(weights,contrasts)) == 0
change = sum(ai/(DD+tt*xi*x) for ai,xi in zip(weights,contrasts))-sum(weights)/DD
quadratic = sum(ai*tt**2*xi**2*x*x/(DD*DD*(DD+tt*xi*x))
                for ai,xi in zip(weights,contrasts))
zero(change-quadratic)
zero(s.limit(change/tt**2,tt,0)-30*x*x/DD**3)
print("PASS: exactly capacity-preserving collided eta contrast; quadratic coefficient 30 x^2/D^3")
print("ALL EXACT CHECKS PASSED")
