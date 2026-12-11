#!/usr/bin/env python3
"""Exact replay for proof.txt. No floating point, builds, or repository writes."""
import sympy as S

checks = 0


def eq(left, right, label):
    global checks
    assert S.cancel(left - right) == 0, label
    checks += 1


def positive(value, label):
    global checks
    assert S.simplify(value).is_positive is True, (label, value)
    checks += 1


def leaf(c, lam, d):
    return c + d, (c + d) * d / c, (c + d) ** 2 / (c * lam)


def attachment(eta, gamma, leaves):
    """Physical stiffness/mass matrices; leaves are (conductance,ground,mass)."""
    n = len(leaves) + 1
    K = S.zeros(n)
    K[0, 0] = gamma + sum(g for g, h, m in leaves)
    masses = [eta]
    for i, (g, h, m) in enumerate(leaves, 1):
        K[0, i] = K[i, 0] = -g
        K[i, i] = g + h
        masses.append(m)
    return K, S.diag(*masses)


x = S.symbols("x", positive=True)
c, lam, d = S.symbols("c lam d", positive=True)
g, h, m = leaf(c, lam, d)
eq(g - g*g/(x*m + g + h), d + c*x/(x + lam),
   "physical leaf Schur identity")
eq((g + h)/m, lam, "clamped relaxation rate")
eq(g*g/m, c*lam, "mass normalized visible coupling")
eq(m - c/lam, (2*d + d*d/c)/lam, "actual excess capacity")

t, r, c0, dl = S.symbols("t r c0 dl", positive=True)
base_split = ((1+t)*r + dl)**2/(r*lam) + (1+t)**2*(c0-r)/lam
eq(base_split, (1+t)**2*c0/lam + (2*(1+t)*dl + dl*dl/r)/lam,
   "split capacity formula")
Delta = S.symbols("Delta", positive=True)
r_target = dl*dl/(lam*Delta - 2*(1+t)*dl)
eq((2*(1+t)*dl + dl*dl/r_target)/lam, Delta,
   "exact prescribed capacity, no asymptotic equality")

# The rational equal-capacity example, computed from actual physical matrices.
eta0 = S.Integer(1)
ca, la, ga = S.Integer(1), S.Integer(2), S.Integer(2)
tt, dd = S.Rational(1, 10), S.Rational(1, 10)
base = eta0 + (1+tt)**2 * ca/la
rr = S.cancel(dd*dd/(la*(3-base) - 2*(1+tt)*dd))
eq(rr, S.Rational(1, 257), "rational split")
parts = [rr, ca-rr]
alloc = [tt*rr + dd, tt*(ca-rr)]
leaves_b = [leaf(ci, la, di) for ci, di in zip(parts, alloc)]
ground_b = ga-sum(alloc)
eq(ground_b, S.Rational(9, 5), "hub ground")
for entry in [ground_b, *sum((list(q) for q in leaves_b), [])]:
    positive(entry, "strict positive physical parameter")
eq(sum(q[2] for q in leaves_b) + eta0, 3, "exact common capacity")
eq(leaves_b[0][2], S.Rational(8978, 6425), "leaf 1 mass")
eq(leaves_b[1][2], S.Rational(3872, 6425), "leaf 2 mass")

leaves_a = [(S.Integer(2), S.Integer(2), S.Integer(2))]
KA, MA = attachment(eta0, S.Integer(1), leaves_a)
KB, MB = attachment(eta0, ground_b, leaves_b)
target_load = x + 2 + x/(x+2)
target_T = (x+2)/((x+1)*(x+4))
for K, M, spec in [
    (KA, MA, (x+1)*(x+4)),
    (KB, MB, (x+1)*(x+2)*(x+4)),
]:
    mat = K + x*M
    eq(mat.det()/M.det(), spec, "complete generalized characteristic polynomial")
    eq(mat.inv()[0, 0], target_T, "actual hub impulse heat Laplace transform")
    eq(1/mat.inv()[0, 0], target_load, "same exact effective hub load")

eq(target_T, S.Rational(1,3)/(x+1) + S.Rational(2,3)/(x+4),
   "exact all-time hub heat coefficients")
v_dark = S.Matrix([0, leaves_b[1][0], -leaves_b[0][0]])
assert (KB*v_dark - 2*MB*v_dark) == S.zeros(3, 1)
checks += 1
eq(v_dark[0], 0, "dark mode has zero exterior coupling")

# A genuine hyperbolic cable assembly. At z=1 and length log(2),
# z*coth(length*z)=5/3 and z*csch(length*z)=4/3 exactly.
def cable_block(z, n):
    e = S.Integer(2)**n
    return z*(e*e+1)/(e*e-1), z*2*e/(e*e-1)


F1, G1 = cable_block(S.Integer(1), 1)
eq(F1, S.Rational(5,3), "genuine cable coth")
eq(G1, S.Rational(4,3), "genuine cable csch")
eq(F1*F1-G1*G1, 1, "cable ODE conormal determinant")

def exterior_matrix(Kload, Mload):
    # Nodes tips 0,1, junctions 2,3, hub 4, then internal leaves.
    n = 4 + Kload.rows
    Q = S.zeros(n)
    for i in range(4):
        Q[i, i] = 2  # unit atomic mass*x + unit ground at x=1
    for i in range(Kload.rows):
        for j in range(Kload.cols):
            Q[4+i, 4+j] += Kload[i, j] + Mload[i, j]
    for i, j in [(0,2), (1,3), (2,4), (3,4)]:
        Q[i, i] += F1
        Q[j, j] += F1
        Q[i, j] -= G1
        Q[j, i] -= G1
    return Q


QA, QB = exterior_matrix(KA, MA), exterior_matrix(KB, MB)
for i in [0, 1]:
    for j in [0, 1]:
        eq(QA.inv()[i,j], QB.inv()[i,j], "full physical cable tip matrix")
P = S.Integer(2)
V = P+F1
psi = F1 - 2*G1*G1/(target_load.subs(x, 1) + 2*F1)
raw = 1/(V - G1*G1/(V+psi))
eq(QA.inv()[0,0] + QA.inv()[0,1], raw,
   "actual simultaneous-unit-current temperature, not a surrogate")

# Continuous Robin mass deficit and the changed pole-free coefficient.
y = S.symbols("y", real=True)
v = S.symbols("v", nonnegative=True)
mu_mass = S.integrate(((1+v*y)/(1+v))**2, (y,0,1))
eq(mu_mass, (1+v+v*v/3)/(1+v)**2, "continuous Robin spectral measure mass")
eq(1-mu_mass, v*(1+2*v/3)/(1+v)**2, "strict mass deficit formula")

s, gamma, z = S.symbols("s gamma z", positive=True)
vv = gamma*s/2
deficit = 2*s*(1-mu_mass.subs(v, vv))
eq(S.limit(deficit/s**2, s, 0), gamma, "leading missing physical capacity")
rho = (gamma-2*z)/(gamma+2*z)
Hs = 2*z*(1+rho*S.exp(-2*s*z))/(1-rho*S.exp(-2*s*z))
hs1 = S.simplify(S.diff(Hs,s).subs(s,0))
hs2 = S.simplify(S.diff(Hs,s,2).subs(s,0)/2)
eq(hs1, 2*z*z-gamma*gamma/2, "first transported coefficient")
eq(hs2, -gamma*(2*z*z-gamma*gamma/2)/2,
   "second transported coefficient")
z0, z1 = S.symbols("z0 z1", positive=True)
eq((hs2.subs(z,z1)-hs2.subs(z,z0))/(z1*z1-z0*z0), -gamma,
   "mass calibration leaves the nonzero quadratic slope obstruction")

# Exact moments of the CONTINUOUS Neumann-Dirichlet inverse, not a finite
# spectral stand-in. Solve -u''=f, u'(0)=0, u(1)=0 by polynomial integration.
yy, rr0 = S.symbols("yy rr0")
f = S.Integer(1)
moments = []
for j in range(4):
    moments.append(S.integrate(f, (y,0,1)))
    integ = S.integrate(f.subs(y,yy), (yy,0,rr0))
    f = S.integrate(integ, (rr0,y,1))
for got, want in zip(moments, [1,S.Rational(1,3),S.Rational(2,15),S.Rational(17,315)]):
    eq(got, want, "continuous Robin limiting moment")
eq(S.Rational(5,6)*S.Rational(2,5), moments[1], "k=1 Radau first moment")
eq(S.Rational(5,6)*S.Rational(2,5)**2, moments[2], "k=1 Radau second moment")
eq(S.Rational(1,6)+S.Rational(5,6), moments[0], "k=1 Radau constant")


# An explicit exact THREE-SHIFT alias at the SAME physical total capacity.
# Reference b0=2*log(2), gamma0=1. Candidate b=log(2), eta=0, one visible
# pole, two physical leaves. This supplements the all-small-s analytic
# interpolation theorem with an entirely explicit heat-network replay.
cg = S.Rational(35596,43573)
cc = S.Rational(595690744,47625289)
cl = S.Rational(43573,3279)
ell_alias = cg+cc*x/(x+cl)
eq(ell_alias, 44*(993*x+809)/(3279*x+43573), "explicit interpolating load")
tt = S.Rational(1,100)
dd = S.Rational(1,10)
mass_target = 2*S.log(2)
mass_base = (1+tt)**2*cc/cl
denom = cl*(mass_target-mass_base)-2*(1+tt)*dd
rs = dd*dd/denom
hub_ground = cg-tt*cc-dd
positive(hub_ground, "explicit alias positive hub ground")
# log(2)>2/3 follows from 2*atanh(1/3)'s positive power series.
# Bound the denominator below by that rational bound, proving 0<rs<cc.
denom_lower = S.cancel(denom.subs(S.log(2),S.Rational(2,3)))
positive(denom_lower, "log lower bound proves split denominator positive")
positive(cc-dd*dd/denom_lower, "log lower bound proves residue split positive")
alias_cs = [rs,cc-rs]
alias_ds = [tt*rs+dd,tt*(cc-rs)]
alias_leaves = [leaf(ci,cl,di) for ci,di in zip(alias_cs,alias_ds)]
eq(sum(q[2] for q in alias_leaves), mass_target,
   "exact total physical attachment capacity 2log(2)")
alias_schur = hub_ground
for gi,hi,mi in alias_leaves:
    alias_schur += gi-gi*gi/(x*mi+gi+hi)
eq(alias_schur, ell_alias, "physical two-leaf alias, exact symbolic Schur")
eq(2*S.log(2) + sum(q[2] for q in alias_leaves), 4*S.log(2),
   "candidate cable-plus-atom mass equals reference cable mass")

alias_raws = []
for zi in [1,2,3]:
    zi = S.Integer(zi)
    xx = zi*zi
    F,G = cable_block(zi, zi)     # candidate b=log(2)
    Fref,Gref = cable_block(zi, 2*zi)  # reference b0=2log(2)
    E,C = cable_block(zi, zi)     # common lead beta=log(2)
    H = 2*zi*(1+(1-2*zi)/(1+2*zi)*4**(-zi)) / (
        1-(1-2*zi)/(1+2*zi)*4**(-zi))
    eq(ell_alias.subs(x,xx), H, "exact transported load at positive shift")
    ps = F-2*G*G/(ell_alias.subs(x,xx)+2*F)
    pr = Fref-2*Gref*Gref/(1+2*Fref)
    eq(ps,pr,"exact physical symmetric junction response")
    V=xx+1+E
    Ts=1/(V-C*C/(V+ps))
    Tr=1/(V-C*C/(V+pr))
    eq(Ts,Tr,"exact three-shift raw temperature alias")
    alias_raws.append(S.cancel(Ts))
    # Antisymmetric channel sets the hub to zero and exposes length.
    Ta=1/(V-C*C/(V+F))
    Tar=1/(V-C*C/(V+Fref))
    assert S.cancel(Ta-Tar) != 0
    checks += 1

# Zero-reference signs: the k=1 exact-interpolation mass deficit is positive
# by Hermite remainders. These are algebraic instances of the all-order proof.
u, rn = S.symbols("u rn", positive=True)
a2, a3, a4 = S.symbols("a2 a3 a4", positive=True)
b0, b1, b2 = S.symbols("b0 b1 b2", positive=True)
fg = b0+b1*u+a2*u*u+a3*u**3
hg = fg.subs(u,rn)+S.diff(fg,u).subs(u,rn)*(u-rn)
eq(fg-hg, (u-rn)**2*(a2+a3*(u+2*rn)),
   "Gaussian D polynomial has strictly positive error")
pg = b0+b1*u+a2*u*u
hpg = pg.subs(u,rn)+S.diff(pg,u).subs(u,rn)*(u-rn)
eq(pg-hpg, a2*(u-rn)**2, "Gaussian ground interpolation error positive")

def radau_hermite(f):
    fzero = f.subs(u,0)
    fr = f.subs(u,rn)
    dr = S.diff(f,u).subs(u,rn)
    return fzero + (2*(fr-fzero)-rn*dr)*u/rn + (
        rn*dr-fr+fzero)*u*u/(rn*rn)

fr = b0+b1*u+b2*u*u+a3*u**3+a4*u**4
eq(fr-radau_hermite(fr), u*(u-rn)**2*(a3+a4*(u+2*rn)),
   "Radau D polynomial has strictly positive error")
pr = b0+b1*u+b2*u*u+a3*u**3
eq(pr-radau_hermite(pr), a3*u*(u-rn)**2,
   "Radau ground interpolation error positive")
Hzero = 2*z*S.tanh(s*z)
eq(S.diff(2*s*z*z-Hzero,s,3).subs(s,0)/S.factorial(3),
   S.Rational(2,3)*z**4, "one-query zero-reference cubic obstruction")
pp = S.symbols("pp", integer=True, positive=True)
eq(2*s - 2*s*(1-s**(pp-1)), 2*s**pp,
   "zero-reference modified quadrature leaves exact positive mass margin")

# Companion positive-density cable transfer: exact conormal extension and
# actual finite-shift load Jacobians used by the implicit function theorem.
tau = S.symbols("tau", positive=True)
eq(S.series(tau*S.coth(tau),tau,0,6).removeO(),
   1+tau*tau/3-tau**4/45, "positive-density cable diagonal extension")
eq(S.series(tau/S.sinh(tau),tau,0,6).removeO(),
   1-tau*tau/6+7*tau**4/360, "positive-density cable offdiagonal extension")
identity = tau*(S.coth(tau/2)-S.tanh(tau/2))-2*tau/S.sinh(tau)
eq(S.cancel(identity.rewrite(S.exp)), 0,
   "exact cable eigenvalue identity supporting the uniform capacity bound")
for nodes, opening in [([1,2,3],False),([1,2,3,4],True)]:
    rows=[]
    for xx in map(S.Integer,nodes):
        row=[S.Integer(1)]
        if opening:
            row.append(xx)
        row.extend([xx/(xx+2),-3*xx/(xx+2)**2])
        rows.append(row)
    assert S.Matrix(rows).det() != 0
    checks += 1

print("PASS:", checks, "exact assertions; no floating point.")
print("Rational witness: same capacity 3, spectra {1,4} and {1,2,4}.")
print("Three-shift alias: b0=2log(2), b=log(2), attachment capacity=2log(2).")
print("Common positive-shift symmetric raw temperatures:", alias_raws)
print("Continuous mass deficit coefficient: gamma0*s^2; pole-free sharp p=2.")
print("Zero-ground reference: positive Hermite errors; pole-free p=3, count=1.")
print("Companion cable transfer: exact conormal extension and invertible load Jacobians.")

