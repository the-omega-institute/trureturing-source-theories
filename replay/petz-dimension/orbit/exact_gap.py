"""Rational certificate for failure of D(rho || Y) <= Delta in a 3x2 orbit."""
from fractions import Fraction as F
from math import lcm


def transpose(a):
    return tuple(zip(*a))


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in transpose(b))
                 for row in a)


def trace_product(a, b):
    return sum(x*y for row, col in zip(a, transpose(b)) for x, y in zip(row, col))


def determinant_positive(a):
    work = [list(row) for row in a]
    for i in range(len(work)):
        p = work[i][i]
        assert p > 0
        for j in range(i+1, len(work)):
            for k in range(i+1, len(work)):
                work[j][k] -= work[j][i]*work[i][k]/p


def logtrace_bounds(weight, x, terms=320):
    """Bound Tr(weight log x) for a PSD trace-one weight and x>=I/32."""
    d = len(x)
    determinant_positive(tuple(tuple(x[i][j]-F(i==j, 32) for j in range(d))
                               for i in range(d)))
    complement = tuple(tuple(F(i==j)-x[i][j] for j in range(d)) for i in range(d))
    denom = lcm(*(v.denominator for row in complement for v in row))
    numerator = tuple(tuple(int(v*denom) for v in row) for row in complement)
    power = numerator
    denom_power = denom
    partial = F(0)
    for k in range(1, terms+1):
        partial -= trace_product(weight, power) / (k*denom_power)
        if k < terms:
            power = mul(power, numerator)
            denom_power *= denom
    tail = F(31, 32)**(terms+1)*32/(terms+1)
    return partial-tail, partial


u = ((-2, -1, 3), (-3, -4, 1), (-3, -3, 2))
z_raw = mul(u, transpose(u))
z = tuple(tuple(F(z_raw[i][j]+2*(i==j), 68) for j in range(3)) for i in range(3))
omega_root = (F(8,17), F(15,17))
omega = tuple(tuple(omega_root[i]**2 if i==j else F(0) for j in range(2))
              for i in range(2))
unitaries = (
    ((F(1), F(0)), (F(0), F(1))),
    ((F(20,29), F(21,29)), (F(-21,29), F(20,29))),
    ((F(5,13), F(12,13)), (F(12,13), F(-5,13))),
)
p = tuple(tuple(z[i][j]*trace_product(omega, mul(transpose(unitaries[j]), unitaries[i]))
                for j in range(3)) for i in range(3))
rho = tuple(tuple(z[i//2][j//2]*omega[i%2][j%2] for j in range(6)) for i in range(6))
cross = tuple(tuple(mul(transpose(a), b) for b in unitaries) for a in unitaries)
y = tuple(tuple(p[i//2][j//2]*omega_root[i%2]*omega_root[j%2]*
                cross[i//2][j//2][i%2][j%2] for j in range(6)) for i in range(6))
for x in (z, p, rho, y, omega):
    assert x == transpose(x)
    assert sum(x[i][i] for i in range(len(x))) == 1
    determinant_positive(x)
pl, pu = logtrace_bounds(p, p)
ol, ou = logtrace_bounds(omega, omega)
yl, yu = logtrace_bounds(rho, y)
assert F(349,100000) < pl+ol-yu <= pu+ou-yl < F(351,100000)
print("All exact rational checks passed.")
print("349/100000 < D(rho || Y) - Delta < 351/100000.")
