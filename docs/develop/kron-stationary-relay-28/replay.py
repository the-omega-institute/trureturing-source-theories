"""Exact symbolic algebra for VANISHING_CENTER_MASS_STAR_TRANSPORT §28.

Requires Python 3.12+ and SymPy. No floating point or numerical LP inputs.
The continuum inequalities are proved in the manuscript, not by sampling.
"""
import json
import sympy as s

k = s.symbols('k', nonnegative=True)
x, y = s.symbols('x y', real=True)
z = 1 / (k + 4)
a = 3 * z
f = [1 - (k + 1) * x, 4 * z - x, (1 - x) / (k + 1)]
h0 = -z + k * z**2 / 2
h = [h0 + x - (k + 1) * x**2 / 2,
     4 * z * x - x**2 / 2 - 4 * z**2,
     -h0 - (1 - x)**2 / (2 * (k + 1))]
u = [2 * p + x**2 for p in h]
L = 1 - 2 * h0
checks = 0


def eq(left, right=0):
    global checks
    assert s.cancel(left - right) == 0, (left, right)
    checks += 1


for i in range(3):
    eq(s.diff(h[i], x), f[i])
    eq(f[2-i].subs(x, f[i]), x)
    eq(h[i] + h[2-i].subs(x, f[i]), x * f[i])
for i, seam in enumerate([z, a]):
    eq(f[i].subs(x, seam), f[i+1].subs(x, seam))
    eq(h[i].subs(x, seam), h[i+1].subs(x, seam))
eq(f[0].subs(x, 0), 1)
eq(f[2].subs(x, 1), 0)
eq(h[1].subs(x, 2*z), 2*z**2)
eq(u[0].subs(x, z), 0)
eq(u[2].subs(x, 1), L)
eq((L-x**2).subs(x, 1)/2, h[2].subs(x, 1))
eq(L-1, (k+8)/(k+4)**2)  # nonnegative for the entire k >= 0 domain

# Exact mass/capacity accounting for high/low, middle and stationary parts.
eq((1-a)/(1+k), z)
eq((1-a)*k/(1+k), k*z)
eq(2*z + z + (k+1)*z, 1)
eq((1-a) + (a-z) + z, 1)
radial = 2*(k+1)*s.integrate((1-k*y)**2, (y, 0, z)) + 2*z*(4*z)**2
primal = radial-1
value = -k*(k+6)/(3*(k+4)**2)
eq(primal, value)
bounds = [(0, z), (z, a), (a, 1)]
dual = 2*sum(s.integrate(p-L, (x, *b)) for p, b in zip(u, bounds))
dual += 2*k*s.integrate(u[0], (x, 0, z)) + 2*(L-s.Rational(1, 2))
eq(dual, value)
eq(value.subs(k, 0), 0)
eq(value.subs(k, 2), -s.Rational(4, 27))

# Every ordered group type, including distinct physical same-group labels.
Uy, wy, lam = s.symbols('Uy wy lam')
Ux, wx = s.symbols('Ux wx')
alpha = {'-': Ux-L, '+': 0, '0': wx}
beta = {'-': 0, '+': Uy-L, '0': wy}
price = {'-': -lam, '+': lam, '0': 0}
expected = {('-', '+'): Ux+Uy-1, ('-', '0'): Ux+wy-s.Rational(1,2),
            ('0', '+'): wx+Uy-s.Rational(1,2), ('+', '-'): -2*L+1,
            ('+', '0'): wy-L+s.Rational(1,2), ('0', '-'): wx-L+s.Rational(1,2),
            ('-', '-'): Ux-L, ('+', '+'): Uy-L, ('0', '0'): wx+wy}
for i in alpha:
    for j in beta:
        eq((alpha[i]+beta[j]+price[j]-price[i]).subs(lam, L-s.Rational(1,2)),
           expected[i,j])

# The physical graph constants are from the original §§25 and 27.11.
P, q, ell, capacity = -s.Rational(15875,15504), s.Rational(25,76), s.Rational(1,2), s.Rational(11,2)
m = ell/capacity
physical_derivatives = [-P/2+ell**2*q/6, P/2-ell**2*q/6, 0, 0]
speeds = [p/ell for p in physical_derivatives]
V = s.Rational(4075,3876)
eq(m, s.Rational(1,11))
for actual, wanted in zip(speeds, [V, -V, 0, 0]):
    eq(actual, wanted)
eq(sum(m*p for p in speeds), 0)
hub = m*V**3*value.subs(k, 2)
eq(hub, -s.Rational(67667921875,4323622449168))

# Unequal-speed proof: radial excess and exact remainder minimizers.
r, v, c, K, M, t = s.symbols('r v c K M t', positive=True)
eq((r**3+(r+v)**3)/3-(2*r+v)*v**2/2,
   -v**3/6+2*r**3/3+v*r**2)
eq(c*r**2-K*r/M, c*(r-K/(2*c*M))**2-K**2/(4*c*M**2))
t0 = s.sqrt(K/(3*c*M))
eq((3*c*t**2-K/M).subs(t, t0), 0)
eq((c*t**3-K*t/M).subs(t, t0), -2*K**s.Rational(3,2)/(3*s.sqrt(3*c)*M**s.Rational(3,2)))

# Nonuniform radial measure: density 2 on [0,1], then 1 on [1,3].
# T=4, quantile u/2 on [0,2], u-1 on [2,4].
u0 = s.symbols('u0')
quantile_value = s.integrate((4-u0)*u0/2, (u0,0,2)) + s.integrate((4-u0)*(u0-1), (u0,2,4))
tail_value = (s.integrate((4-2*x)**2, (x,0,1)) + s.integrate((3-x)**2, (x,1,3)))/2
eq(quantile_value, tail_value)
# All-relay correction agrees with the closed formula in the balanced limit.
mm, vv, AA = s.symbols('mm vv AA', positive=True)
I = s.integrate((AA-u0)*2*u0/mm, (u0,0,AA)).subs(AA,mm*vv)
eq(I, mm**2*vv**3/3)
eq(s.limit(k*(value+s.Rational(1,3)), k, s.oo), s.Rational(2,3))
print(json.dumps({'exact_symbolic_identities': checks, 'ordered_arc_types': 9,
                  'hub_coefficient': str(hub), 'tail_fixture': str(tail_value),
                  'scope': 'algebra replay; ordinary continuum proof in section 28',
                  'sympy': s.__version__}, indent=2))
