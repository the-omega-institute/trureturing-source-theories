"""Independent finite conormal/two-port checks; quantified proofs are in section86.txt."""
import sympy as s


def zero(expr):
    assert s.cancel(expr) == 0


def cable(n, z):
    # Actual length n log(2), so exponentials are exact at integer z.
    e = s.Integer(2) ** (n * z)
    return z * (e * e + 1) / (e * e - 1), 2 * z * e / (e * e - 1)


z = s.Integer(2)
x = z * z
P = 1 + x
E, C = cable(1, z)
V = P + E
base = x + 1
ls = base / 2 + 2 * x / base
la = base / 4 + 3 * x / base
branches = [(2, 1, s.Integer(2), la), (1, 2, s.Integer(3), la), (2, 2, s.Integer(5), ls)]
K = s.diag(P, P, P, P, 2 * la, 3 * la, 5 * ls)


def add_cable(u, v, n, a):
    f, g = cable(n, z)
    K[u, u] += a * f
    K[v, v] += a * f
    K[u, v] -= a * g
    K[v, u] -= a * g


add_cable(0, 2, 1, 1)
add_cable(1, 3, 1, 1)
S = s.zeros(2)
for j, (b, c, a, load) in enumerate(branches):
    add_cable(2, 4 + j, b, a)
    add_cable(4 + j, 3, c, a)
    fb, gb = cable(b, z)
    fc, gc = cable(c, z)
    v = s.Matrix([gb, gc])
    S += a * (s.diag(fb, fc) - v * v.T / (load + fb + fc))
assert all(K[:j, :j].det() > 0 for j in range(1, 8))
T = K.inv()[:2, :2]
assert T == (V * s.eye(2) - C**2 * (V * s.eye(2) + S).inv()).inv()
assert S == C**2 * (V * s.eye(2) - T.inv()).inv() - V * s.eye(2)
assert T[0, 0] != T[1, 1]
print("PASS: positive seven-vertex physical matrix, both unit-current columns, exact two-port inversion and orientation distinction")

# Common scaling acts on branch sums, not on raw transfer matrices.
h = s.Rational(2, 7)
scaled = (V * s.eye(2) - C**2 * (V * s.eye(2) + h * S).inv()).inv()
assert C**2 * (V * s.eye(2) - scaled.inv()).inv() - V * s.eye(2) == h * S
assert scaled != h * T
print("PASS: common weight normalization after deembedding; raw transfer is not homogeneous")

# The longest-half primitive specialization keeps distinct shorter monomials apart.
# q_L=Y^12 and a length D in (0,L) on this rational line has integer exponent 1,...,11.
Y = s.symbols("Y")
phi12 = s.cyclotomic_poly(12, Y)
for a in range(1, 12):
    assert s.rem(Y**a - 1, phi12, Y) != 0
    for b in range(1, a):
        assert s.rem(Y**a - Y**b, phi12, Y) != 0
print("PASS: finite primitive-root separation with arbitrary shorter integer exponents")

# Weighted junction scalar strengthening, audited independently.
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
