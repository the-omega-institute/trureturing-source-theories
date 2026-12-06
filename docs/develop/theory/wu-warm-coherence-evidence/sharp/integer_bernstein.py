"""Exact tensor Bernstein bounds using integer dot products."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial, gcd


def lcm(a, b):
    return a // gcd(a, b) * b


@lru_cache(maxsize=256)
def integer_axis(interval, degree):
    lower, upper = interval
    denom = lcm(lower.denominator, upper.denominator)
    low = lower.numerator * (denom // lower.denominator)
    width = upper.numerator * (denom // upper.denominator) - low
    scale = factorial(degree)
    transform = tuple(
        tuple(
            denom**(degree-n) * sum(
                comb(n,j) * comb(k,j) * (scale // comb(degree,j))
                * low**(n-j) * width**j
                for j in range(min(n,k)+1)
            )
            for n in range(degree+1)
        )
        for k in range(degree+1)
    )
    return scale * denom**degree, transform


def bounds(poly, box):
    if not poly:
        return Fraction(0), Fraction(0)
    degrees = tuple(max(exponent[i] for exponent in poly) for i in range(3))
    (s1, rows1), (s2, rows2), (s3, rows3) = (
        integer_axis(interval, degree) for interval, degree in zip(box, degrees)
    )
    polynomial_scale = 1
    for value in poly.values():
        polynomial_scale = lcm(polynomial_scale, value.denominator)
    integer_terms = [
        (a,b,c, value.numerator * (polynomial_scale // value.denominator))
        for (a,b,c), value in poly.items()
    ]
    values = [
        sum(value * x[a] * y[b] * z[c] for a,b,c,value in integer_terms)
        for x,y,z in product(rows1,rows2,rows3)
    ]
    scale = s1 * s2 * s3 * polynomial_scale
    return Fraction(min(values), scale), Fraction(max(values), scale)
