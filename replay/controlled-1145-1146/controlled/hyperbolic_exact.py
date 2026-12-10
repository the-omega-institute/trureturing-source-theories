"""Exact algebra for the global controlled Petz scalar inequality."""
from fractions import Fraction
from math import comb, factorial, prod
import sympy as s


def check_decomposition():
    u, h, a, b, x = s.symbols("u h a b x", nonzero=True)
    c = a + u*b
    sh = u*a
    ch1, sh1 = (x+1/x)/2, (x-1/x)/2
    ch2, sh2 = (x*x+1/(x*x))/2, (x*x-1/(x*x))/2
    T = a*ch1 + b*sh1
    J = c*ch1 + s.Rational(2, 3)*sh*sh1
    D = (u+h)*T*J - (sh*ch1+c*sh1)*(T+J-2*a) - (u+h)*a*a
    K_s = (s.Rational(2, 3)*a*sh+b*c)/2
    K_c = (a*c+s.Rational(2, 3)*b*sh)/2
    E1 = h*sh2-ch2+1
    E2 = ch1-1-(ch2-1)/4
    O1 = h*ch2-s.Rational(3, 2)*sh2+2*h
    O2 = sh1-sh2/8-3*h/4
    assert s.cancel(D-K_s*E1-2*a*sh*E2-K_c*O1-2*a*c*O2) == 0
    assert s.cancel(E2+(ch1-1)**2/2) == 0


def check_derivative_lower_bound():
    for degree in (8, 10, 12):
        def falling(length):
            return prod(degree-i for i in range(length))

        coefficient = (2**(degree+3) - Fraction(32, 3)*falling(2)
                       - Fraction(8, 15)*falling(4) - Fraction(1, 50)*falling(6))
        expected = {8: Fraction(2272, 15), 10: Fraction(1520), 12: Fraction(58592, 5)}
        assert coefficient == expected[degree] > 0
    assert Fraction(14*13, 8*7) == Fraction(13, 4) < 4
    for degree in (0, 2, 4, 6):
        cosh = lambda rate, k: Fraction(rate**k, factorial(k)) if k >= 0 else Fraction()
        indicator = lambda k: int(k == 0)
        value = ((cosh(4, degree)-indicator(degree))/8
                 - Fraction(2, 3)*cosh(2, degree-2)-Fraction(1, 3)*indicator(degree-2)
                 - Fraction(2, 15)*(cosh(2, degree-4)-indicator(degree-4))
                 - Fraction(1, 50)*(cosh(2, degree-6)-indicator(degree-6)))
        assert value == 0


def check_bernstein():
    t = s.Symbol("t")
    u = s.Rational(5, 2)*t
    P = s.Rational(1, 3)+s.Rational(4, 15)*u*u+u**4/25
    polynomial = s.Poly(P*(1-4*u/15)-s.Rational(1, 12)-4*u/15, t)
    coefficients = [
        sum(polynomial.nth(i)*s.Rational(comb(j, i), comb(5, i)) for i in range(j+1))
        for j in range(6)
    ]
    assert coefficients == [s.Rational(*x) for x in
                            [(1, 4), (13, 180), (11, 180), (19, 180), (293, 720), (7, 16)]]
    assert all(value > 0 for value in coefficients)
    assert P.subs(t, 1) == s.Rational(57, 16) > s.Rational(9, 4)


check_decomposition()
check_derivative_lower_bound()
check_bernstein()
print("Exact even–odd identity, derivative coefficient induction, and Bernstein bound verified")
