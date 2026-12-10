"""Exact finite checks for junction scalar and fixed-ground calibration arguments."""
from fractions import Fraction as Q
import sympy as s


def zero(expr):
    assert s.cancel(expr) == 0


r, u, v = s.symbols("r u v")
polynomials = [(u + v * r)**2, (v + u * r)**2, (u + v)**2 * (1 + r*r/2) / 2]
coefficients = s.Matrix([[s.expand(p).coeff(r, degree) for degree in range(3)] for p in polynomials])
det = s.factor(coefficients.det())
zero(det - s.Rational(3, 2) * u * v * (u - v) * (u + v)**3)
assert det.subs({u: 1, v: 2}) != 0
print("PASS: exact three projected residue polynomials, determinant", det)

t, z, Y, h = s.symbols("t z Y h", nonzero=True)
fd = z * (1 + t) / (1 - t)
fl = z * (1 + t*t) / (1 - t*t)
gd2 = 4*z*z*t/(1-t)**2
gl2 = 4*z*z*t*t/(1-t*t)**2
zero(s.diff(fd, t) / s.diff(fl, t) - (1+t)**2/(2*t))
zero(gd2/gl2 - (1+t)**2/t)
print("PASS: mixed half-length derivative and squared-current ratios")

# Recheck the actual three-way formal pole after scalar projection.
y = s.symbols("y")
base = z*z + 1
ls = base/2 + 2*z*z/base
la = base/4 + 3*z*z/base
root = s.I*(z+1)/(z-1)


def F(n):
    return z*(1+y**(2*n))/(1-y**(2*n))


def G(n):
    return 2*z*y**n/(1-y**(2*n))


projected = []
for b,c,load in [(2,1,la), (1,2,la), (2,2,ls)]:
    denominator = load+F(b)+F(c)
    numerator = -(G(b)+2*G(c))**2
    projected.append(s.cancel(numerator.subs(y,root)/s.diff(denominator,y).subs(y,root)))
orders = s.Matrix([[s.diff(s.cancel(p/z), z, j).subs(z,0)/s.factorial(j)
                    for j in range(3)] for p in projected])
assert s.cancel(orders.det()) != 0
print("PASS: three actual pole-sharing types separated by scalar series, orders 0,1,2")

# Junction Dirichlet ports with original leads retained: zero unused tip currents.
P,E,C,U,V = s.symbols("P E C U V", nonzero=True)
tip = C/(P+E)*U
known_junction_current = (P+E)*U-C*tip
zero(known_junction_current-(P+E-C*C/(P+E))*U)
print("PASS: retained-lead junction subtraction is P+E-C^2/(P+E), not P alone")

x,gamma,s0 = s.symbols("x gamma s0", positive=True)
rho = (gamma-2*z)/(gamma+2*z)
H = 2*z*(1+rho*s.exp(-2*s0*z))/(1-rho*s.exp(-2*s0*z))
zero(H.subs(s0,0)-gamma)
derivative = s.cancel(s.diff(H,s0).subs(s0,0))
zero(derivative-(2*z*z-gamma*gamma/2))
ratio_slope = s.cancel(derivative/(z*z))
x0,x1 = s.symbols("x0 x1", positive=True)
zero(ratio_slope.subs(z*z,x1)-ratio_slope.subs(z*z,x0)-gamma*gamma*(1/x0-1/x1)/2)
zero(s.cancel(H.subs(gamma,2*z))-2*z)
print("PASS: fixed-ground transported slope, positive two-shift ratio obstruction, exact reflection-neutral shift")

# Actual Neumann/zero-ground Robin transport at s=log(2), not a finite spectral stand-in.
# z=1,2 gives tanh(sz)=3/5,15/17 exactly.
target1=s.Rational(6,5)
target4=s.Rational(60,17)
eta=s.cancel((target4-target1)/3)
ground=s.cancel(target1-eta)
assert eta==s.Rational(66,85) and ground==s.Rational(36,85)
zero(ground+eta-target1)
zero(ground+4*eta-target4)
print("PASS: actual zero-ground Robin k=0 two-shift alias with strictly positive fitted ground and mass")

# Zero-reference exact interpolation: use a finite positive spectral stand-in
# to verify the quadrature algebra and the positive free ground for both types.
step = s.Rational(1,10)
nodes = [s.Rational(1,8),s.Rational(1,4),s.Rational(3,8)]
mass = [s.Rational(1,2),s.Rational(1,3),s.Rational(1,6)]
for kind,count in [("radau",4),("gauss",3),("radau",2),("gauss",1)]:
    shifts = [s.Rational(i+1) for i in range(count)]
    nu = [w/s.prod(1+step*step*xx*node for xx in shifts) for w,node in zip(mass,nodes)]
    if count==1:
        qnodes, qweights = [], []
    elif count==2:
        qnodes, qweights = [s.Integer(0)], [sum(nu)]
    elif kind=="gauss":
        qnodes, qweights = [sum(w*t for w,t in zip(nu,nodes))/sum(nu)], [sum(nu)]
    else:
        moments = [sum(w*t**j for w,t in zip(nu,nodes)) for j in range(3)]
        qnode = moments[2]/moments[1]
        qweight = moments[1]/qnode
        qnodes,qweights = [s.Integer(0),qnode],[moments[0]-qweight,qweight]
    W=[w*s.prod(1+step*step*xx*node for xx in shifts) for w,node in zip(qweights,qnodes)]
    target=lambda xx: 2*step*xx*sum(w/(1+step*step*xx*t) for w,t in zip(mass,nodes))
    fitted=lambda xx: 2*step*xx*sum(w/(1+step*step*xx*t) for w,t in zip(W,qnodes))
    ground=s.cancel(target(shifts[0])-fitted(shifts[0]))
    assert ground>0
    for xx in shifts:
        zero(ground+fitted(xx)-target(xx))
    # Positive error of the monic next-degree node-vanishing polynomial.
    p=s.sympify(s.prod((x-t)**2 for t in qnodes if t!=0))
    if kind=="radau":
        p*=x
    assert all(p.subs(x,node)>=0 for node in nodes)
    assert sum(w*p.subs(x,node) for w,node in zip(nu,nodes))>0
    print(f"PASS: zero-ground {kind}, {count} exact shifts, strictly positive fitted ground")
