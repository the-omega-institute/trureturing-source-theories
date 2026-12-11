"""Exact finite checks supplementing the analytic balanced Hessian proof.

Python 3 standard library only; run with assertions enabled.
"""
from fractions import Fraction as F


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


h = [[int(i != j) for j in range(3)] for i in range(3)]
h2 = mul(h, h)
h3 = mul(h2, h)
h4 = mul(h2, h2)
assert (trace(h2), trace(h3), trace(h4)) == (6, 6, 18)
# f(x)=x log x: f''(1/3)=3, f'''(1/3)=-9.
quadratic = F(3, 2)*trace(h2)*(F(1, 3)+F(2, 3)/4)
cubic = F(-9, 6)*trace(h3)*(F(1, 3)-F(2, 3)/8)
remainder = F(432, 24)*trace(h4)*(F(1, 3)+F(2, 3)/16)
assert (quadratic, cubic, remainder) == (F(9, 2), F(-9, 4), F(243, 2))
t = F(1, 100)
assert F(1, 6) <= F(1, 3)-2*t < F(1, 3)+2*t <= F(1, 2)
assert remainder*t < -cubic
print("Cubic coefficient -9/4; fourth-order bound 243/2; strict obstruction at t=1/100.")

for d in range(2, 12):
    # Environment-first C=[[0,S],[S^t,0]], S a fixed-point-free d-cycle.
    c = [[0]*(2*d) for _ in range(2*d)]
    for i in range(d):
        j = (i+1) % d
        c[i][d+j] = c[d+j][i] = 1
    assert c == list(map(list, zip(*c)))
    assert mul(c, c) == [[int(i == j) for j in range(2*d)] for i in range(2*d)]
    for i in range(d):
        assert all(c[a*d+i][b*d+i] == 0 for a in range(2) for b in range(2))
        for j in range(d):
            assert sum(c[a*d+i][a*d+j] for a in range(2)) == 0
    q = F(2*d, 2)*trace(mul(c, c))
    assert q == 2*d*d and F((2*d)**2, 1)/q == 2
print("Sharp cyclic witnesses: d=2,...,11, including odd dimensions; all exact checks passed.")
