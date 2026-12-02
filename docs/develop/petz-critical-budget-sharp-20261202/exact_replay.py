"""Rational certificates for the faithful profile in proof.txt, Section 5."""

from fractions import Fraction as F
from math import isqrt


class Interval:
    def __init__(self, low, high=None):
        self.low = F(low)
        self.high = self.low if high is None else F(high)
        assert self.low <= self.high

    def __add__(self, other):
        other = as_interval(other)
        return Interval(self.low + other.low, self.high + other.high)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.high, -self.low)

    def __sub__(self, other):
        return self + (-as_interval(other))

    def __rsub__(self, other):
        return as_interval(other) + (-self)

    def __mul__(self, other):
        other = as_interval(other)
        products = [a * b for a in (self.low, self.high)
                    for b in (other.low, other.high)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_interval(other)
        assert other.low * other.high > 0
        return self * Interval(1 / other.high, 1 / other.low)

    def square(self):
        if self.low <= 0 <= self.high:
            return Interval(0, max(self.low**2, self.high**2))
        return Interval(min(self.low**2, self.high**2),
                        max(self.low**2, self.high**2))

    def sqrt(self):
        assert self.low >= 0
        scale = 10**16

        def lower(x):
            return isqrt(x.numerator * scale**2 // x.denominator)

        return Interval(F(lower(self.low), scale),
                        F(lower(self.high) + 1, scale))


def as_interval(value):
    return value if isinstance(value, Interval) else Interval(value)


def log_above_one(x):
    """Enclose log x using the atanh series and a geometric tail."""
    assert x >= 1
    z = (x - 1) / (x + 1)
    count = 48
    lower = 2 * sum(z**(2 * j + 1) / (2 * j + 1)
                    for j in range(count))
    tail = 2 * z**(2 * count + 1) / ((2 * count + 1) * (1 - z*z))
    return Interval(lower, lower + tail)


x, y, h = F(4, 5), F(3, 5), F(2, 5)
lam, kap = F(1, 64), F(1, 4)
f = y*y
m = kap - lam*f
assert m == F(391, 1600) and x*x + f == 1
assert 0 < x*x < 1 and m > 0
t_max = F(1, 16)
bright_floor = F(9, 20)
assert (1-(1+kap)*t_max**2)*(F(1, 2)-t_max*h) >= bright_floor
assert (1-lam*t_max**2)/2 >= bright_floor
assert F(1, 2) + 2*F(3, 80)**2 <= F(51, 100)
assert 1+kap-2*kap*t_max**2 >= F(6, 5)
assert F(6, 5)-F(51, 100)/bright_floor == F(1, 15)
assert t_max*F(43, 80)/bright_floor <= 1
assert t_max*F(3, 80)/bright_floor <= 1
assert lam*x*x/2 == F(1, 200)
log_gap = 4 * log_above_one(F(2))
a = 2 * log_above_one(1/x)
r = m * log_above_one(m / (kap*x*x)) - lam*f*log_gap
loss = 2*h*h + a + r
kernel = F(4, 15) * log_gap
b = (Interval(m).sqrt() - F(1, 2)*x).square()
cell_00 = h*h + 2*lam*f
cell_01 = 2*(1-x)
cell_11 = (lam+kap)*f + b
signed = -(lam+F(1, 16))*f
logistic = cell_00 + cell_01 + cell_11 + 2*kernel*signed
centered = cell_01 + (1-kernel).square()*cell_11
reciprocal_beta = (1+kernel)*F(1, 2)
actual_squared = 4*((h+y)**2+(1-x)**2)
assert actual_squared == F(104, 25)
endpoint_squared = actual_squared + 4*((F(1, 8)-F(1, 2))**2*f+b)
assert loss.low > 0 and logistic.low > 0 and (loss-logistic).low > 0

checks = [
    ("ordinary score", Interval(actual_squared)/loss, "4.870", "4.871"),
    ("ordinary score with logistic denominator", Interval(actual_squared)/logistic,
     "6.559", "6.560"),
    ("direct endpoint ceiling", endpoint_squared/loss, "5.148", "5.150"),
    ("centered Gram ceiling",
     4*((logistic-centered*reciprocal_beta).sqrt()+centered.sqrt()).square()/loss,
     "6.380", "6.382"),
    ("angle and cell ceiling",
     (Interval(2).sqrt()+2*(Interval(cell_01)/loss).sqrt()).square(),
     "7.740", "7.745"),
    ("normalized angle", (Interval(1)/loss).sqrt(), "1.081", "1.083"),
    ("normalized rare population", Interval(1+kap)/loss, "1.462", "1.464"),
]
for label, value, low, high in checks:
    assert F(low) < value.low <= value.high < F(high), label
    print(f"{label} in ({low}, {high})")
