"""Check the exact two-mode endpoint polynomial and its sign bound."""
from fractions import Fraction as F
from sympy import Matrix, expand, symbols, trace

z, moment2, moment4 = F(1, 8), F(1, 224), F(1, 28672)
prob = F(4, 7)
assert prob * z * F(1, 4)**2 == moment2
assert prob * z**2 * F(1, 4)**4 == moment4
assert moment2 * 224 == 1
assert z**2 < F(1, 3)
c_exact = F(1, 223**2 - 2)
assert 4*c_exact + c_exact**2 < 1
assert F(1, 896) > 7*c_exact

u, v, h, eps, c, w, m2, m4, x = symbols("u v h eps c w m2 m4 x")
assert expand(trace(Matrix([[u, h], [h, v]])**4) -
              (u**4 + v**4 + 4*(u**2 + u*v + v**2)*h**2 + 2*h**4)) == 0
a, b = symbols("a b")
# Substitute b=1-a and c^2=ab after expanding the scalar coefficients.
y0, y1 = 1 + b*w*x, 1 - a*w*x
out = a*y0**4 + b*y1**4 + 4*c*m2*eps**2*(h*y0**2 + y0*y1 + y1**2/h) + 2*c*m4*eps**4
inp = (1 + c**2*x**2 + 2*c*eps**2)**2
diff = expand((out-inp).subs(x, eps**2))
normal = lambda poly: expand(expand(poly).subs(c**4, a**2*b**2).subs(c**2, a*b).subs(b, 1-a))
targets = {
    4: 2*c**2*(3*w**2-1) + 4*c*m2*w*(2*b*h+b-a-2*a/h) + 2*c*m4 - 4*c**2,
    6: 4*a*b*(b-a)*w**3 + 4*c*m2*w**2*(h*b**2-a*b+a**2/h) - 4*c**3,
    8: (a*b**4+b*a**4)*w**4 - c**4,
}
for power, coefficient in targets.items():
    assert normal(diff.coeff(eps, power) - coefficient) == 0
assert expand(diff.coeff(eps, 2) - 4*c*(m2*(1+h+1/h)-1)) == 0
assert set(diff.as_poly(eps).monoms()) <= {(0,), (2,), (4,), (6,), (8,)}
print("PASS exact two-mode moments, polynomial coefficients and strict sign bound.")
