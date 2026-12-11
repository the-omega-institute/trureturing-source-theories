#!/usr/bin/env python3
"""Standalone exact replay, Python 3 standard library only.

Run: python3 independent_exact_replay.py
All assertions use Fraction arithmetic. Matrix logarithms are enclosed by
an atanh series with a certified spectral floor and a rational tail bound.
Analytic limits and general quantifiers are proved in independent-appendix.txt.
No source-tree access, network, generated files, or numeric eigensolver.
"""
from fractions import Fraction as F


def mat(rows):
    return [[F(x) for x in row] for row in rows]


def zero(n, m=None):
    return [[F(0) for _ in range(n if m is None else m)] for _ in range(n)]


def eye(n):
    a = zero(n)
    for i in range(n):
        a[i][i] = F(1)
    return a


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def trans(a):
    return [list(x) for x in zip(*a)]


def scale(c, a):
    return [[c*x for x in row] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def inv(a):
    n = len(a)
    b = [ar[:] + er for ar, er in zip(a, eye(n))]
    for j in range(n):
        k = next(k for k in range(j, n) if b[k][j])
        b[j], b[k] = b[k], b[j]
        b[j] = [x/b[j][j] for x in b[j]]
        for k in range(n):
            if k != j:
                c = b[k][j]
                b[k] = [x-c*y for x, y in zip(b[k], b[j])]
    return [row[n:] for row in b]


def det(a):
    if not a:
        return F(1)
    return sum((-1)**j*a[0][j]*det([r[:j]+r[j+1:] for r in a[1:]])
               for j in range(len(a)))


def positive(a):
    assert a == trans(a)
    assert all(det([row[:k] for row in a[:k]]) > 0 for k in range(1, len(a)+1))


def outer(v):
    return [[x*y for y in v] for x in v]


def kron(a, b):
    return [[a[i][j]*b[k][l] for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def partial(a, nenv):
    return [[sum(a[i*nenv+k][j*nenv+k] for k in range(nenv))
             for j in range(2)] for i in range(2)]


def log_entry(a, i, lower, upper, n=160, metric=None):
    """Enclose <i|log a|i>, allowing rational coordinates with diagonal metric."""
    ident = eye(len(a))
    metric = ident if metric is None else metric
    positive(mul(metric, sub(a, scale(lower, ident))))
    positive(mul(metric, sub(scale(upper, ident), a)))
    # The coordinate vector e_i must be unit for this metric.
    assert metric[i][i] == 1
    c = mul(sub(a, ident), inv(add(a, ident)))
    c2, power, total = mul(c, c), c, F(0)
    for j in range(n):
        total += 2*power[i][i]/(2*j+1)
        power = mul(power, c2)
    q = max(abs((lower-1)/(lower+1)), abs((upper-1)/(upper+1)))
    tail = 2*q**(2*n+1)/((2*n+1)*(1-q*q))
    return total-tail, total+tail


def scalar_log(x, n=160):
    z, total = (x-1)/(x+1), F(0)
    for j in range(n):
        total += 2*z**(2*j+1)/(2*j+1)
    tail = 2*abs(z)**(2*n+1)/((2*n+1)*(1-z*z))
    return total-tail, total+tail


def bracket(interval, digits=15):
    denom = 10**digits
    lo = interval[0]*denom
    hi = interval[1]*denom
    low = lo.numerator//lo.denominator
    high = -((-hi.numerator)//hi.denominator)
    def decimal(k):
        sign = '-' if k < 0 else ''
        k = abs(k)
        return f'{sign}{k//denom}.{k%denom:0{digits}d}'
    return '['+decimal(low)+', '+decimal(high)+']'


def quotient(c, interval):
    assert interval[0] > 0
    return c/interval[1], c/interval[0]


def main():
    t, m = F(1, 2), F(3)
    h = zero(6)
    for i, d in enumerate([1, 1, 2, t, 0, 0]):
        h[i][i] = F(d)
    for i in [1, 2]:
        h[i][3] = h[3][i] = t
    support = [[h[i][j] for j in range(4)] for i in range(4)]
    positive(support)
    assert t*(1+F(1, 2)) < 1  # Schur condition; remaining rare rows exactly null.
    z = tr(mul(h, h))
    sigma = scale(1/z, mul(h, h))
    assert z == F(29, 4)
    assert sigma == scale(F(1, 29), mat([
        [4, 0, 0, 0, 0, 0], [0, 5, 1, 3, 0, 0], [0, 1, 17, 5, 0, 0],
        [0, 3, 5, 3, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]))
    rho = zero(6)
    rho[3][3] = F(1)
    assert partial(rho, 3) == mat([[0, 0], [0, 1]])
    assert partial(sigma, 3) == mat([[F(26, 29), 0], [0, F(3, 29)]])

    # S = snum/sqrt(3), so no irrational arithmetic is needed for either Gram.
    snum = zero(6)
    snum[3] = [F(x) for x in [0, 1, 1, 1, 0, 0]]
    assert scale(F(1, 3), mul(snum, trans(snum))) == rho
    y = scale(F(1, 3), mul(trans(snum), snum))
    assert tr(y) == 1 and mul(y, y) == y
    pi = mat([[1, 0, 0], [0, F(1, 2), F(1, 2)], [0, F(1, 2), F(1, 2)]])
    j = kron(eye(2), pi)
    assert mul(pi, pi) == pi and tr(pi) == 2
    assert mul(mul(j, snum), j) == snum  # Both nonzero singular directions.
    contrast = sub(rho, y)
    assert mul(mul(j, contrast), j) == contrast  # Actual signed-cut coefficients.
    plane = add(rho, scale(F(1, 2), outer([0, 1, 1, 0, 0, 0])))
    a2 = F(2, 3)
    assert mul(contrast, contrast) == scale(a2, plane)

    # Represent K plus flag in E'=C^4, with the unused anti-direction exactly null.
    # Its true carrier dimension is rank(pi)+1=3. Weighted Kraus form avoids sqrt(2).
    keep = pi + [[F(0), F(0), F(0)]]
    flag = zero(4, 3)
    flag[3] = [F(0), F(1), F(-1)]
    complete = add(mul(trans(keep), keep), scale(F(1, 2), mul(trans(flag), flag)))
    assert complete == eye(3)
    k0, k1 = kron(eye(2), keep), kron(eye(2), flag)
    def channel(x):
        return add(mul(mul(k0, x), trans(k0)),
                   scale(F(1, 2), mul(mul(k1, x), trans(k1))))
    # Check the full partial-trace identity on every matrix unit, not only densities.
    for i in range(6):
        for k in range(6):
            x = zero(6)
            x[i][k] = F(1)
            assert partial(channel(x), 4) == partial(x, 3)
    rt, st = channel(rho), channel(sigma)
    assert rt[4][4] == 1 and st[3][3] == F(10, 29) and st[7][7] == 0
    assert all(st[7][i] == st[i][7] == 0 for i in range(8))

    # The coupled unnormalized kept reference is rational in (b1,b2,r0).
    active = [1, 2, 4]
    n_emb = [[z*st[i][k] for k in active] for i in active]
    l = mat([[F(7, 2), F(7, 2), 2], [F(7, 2), F(7, 2), 2], [2, 2, F(5, 2)]])
    assert mul(l, l) == scale(F(19), n_emb)
    assert mul(l, [[F(1)], [F(-1)], [F(0)]]) == zero(3, 1)
    # l is zero on the anti-direction; on (b1+b2,r0), its metric is diag(2,1).
    positive(mat([[14, 4], [4, F(5, 2)]]))  # Congruence, so l/sqrt(19) is the positive root.
    wnum = [F(0), F(4), F(4), F(0), F(5), F(0), F(0), F(0)]
    yt = scale(F(1, 57), outer(wnum))
    assert tr(yt) == 1 and mul(yt, yt) == yt
    # Verify the return directly from the known rare column of the actual positive root.
    rare_column = [F(0), l[0][2], l[1][2], F(0), l[2][2], F(0), F(0), F(0)]
    assert scale(1/(19*t*t*m), outer(rare_column)) == yt
    assert channel(y) != yt and channel(y)[7][7] == yt[7][7] == 0
    gt = zero(8)
    gt[4][4] = sum(x*x for x in wnum)/57
    assert gt == rt  # Recomputed weighted left Gram is exactly the same again.

    e2, et2 = 4*(1-rho[3][3]*y[3][3]), 4*(1-yt[4][4])
    assert e2 == F(8, 3) and et2 == F(128, 57) and e2-et2 == F(8, 19)
    kt = sub(rt, yt)
    signed_ratio = tr(mul(channel(contrast), kt))/(2*a2)
    assert signed_ratio == F(52, 57)
    assert et2/e2 == F(16, 19)

    # Certified finite entropies on exact positive supports. The environmental b0
    # eigenvalue does not enter the source expectation; all null directions are omitted.
    hactive = mat([[1, 0, t], [0, 2, t], [t, t, t]])
    lh = log_entry(hactive, 2, F(1, 16), F(3))
    # Rational nonorthonormal coordinates (b1+b2,r0); no spurious inverse on its kernel.
    ncoord = mat([[3, 1], [2, F(3, 4)]])
    ln = log_entry(ncoord, 1, F(1, 16), F(4), metric=mat([[2, 0], [0, 1]]))
    lm = scalar_log(F(3, 4))
    delta = lm[0]-2*lh[1], lm[1]-2*lh[0]
    dt = lm[0]-ln[1], lm[1]-ln[0]
    assert 0 < dt[0] < dt[1] < delta[0]
    score, scoret = quotient(e2, delta), quotient(et2, dt)
    assert scoret[0] > score[1] and scoret[1] < 4

    # Repair projector including an actual operator null direction.
    aa = mat([[1, 0, 0], [0, 2, 0], [0, 0, 0]])
    ap = mat([[1, 0, 0], [0, F(1, 2), 0], [0, 0, 0]])
    u = [[F(1)], [F(1)], [F(0)]]
    assert mul(mul(aa, ap), u) == u
    au = mul(aa, u)
    p_small = scale(1/mul(trans(au), au)[0][0], mul(au, trans(au)))
    gamma2 = mul(mul(trans(u), p_small), u)[0][0]
    assert gamma2 == F(9, 5)
    # Columns u,A^+u,ker(A). The last column of A V and its T is exactly zero.
    v = mat([[1, 1, 0], [1, F(1, 2), 0], [0, 0, 1]])
    av = mul(aa, v)
    gram = mul(trans(av), av)
    assert gram[2] == [0, 0, 0]
    gramplus = zero(3)
    topinv = inv([row[:2] for row in gram[:2]])
    for i in range(2):
        for k in range(2):
            gramplus[i][k] = topinv[i][k]
    assert mul(mul(gram, gramplus), gram) == gram
    projector = mul(mul(av, gramplus), trans(av))
    assert mul(projector, projector) == projector and mul(projector, u) == u
    assert mul(mul(trans(u), projector), u)[0][0] == 2

    l3, l25 = scalar_log(F(3)), scalar_log(F(5, 2))
    assert 2**10*3**9 > 5**10  # Strict increase of actual limiting score.
    print('PASS: exact physical support, all-operator marginal preservation, Kraus completeness')
    print('PASS: full nonzero singular span and original signed cut retained; left Gram identical')
    print('PASS: actual positive compressed root; rare flag exactly null; C(Y) differs from Y_T')
    print('Exact finite t=1/2: e^2=8/3; e_T^2=128/57; difference=8/19')
    print('Exact finite signed-cut retention=52/57; squared residual retention=16/19')
    print('Certified Delta   =', bracket(delta))
    print('Certified Delta_T =', bracket(dt))
    print('Certified score   =', bracket(score))
    print('Certified score_T =', bracket(scoret))
    print('Analytic input entropy limit log(3) enclosed by', bracket(l3))
    print('Analytic output entropy limit log(5/2) enclosed by', bracket(l25))
    print('Analytic limiting input/output scores:', bracket(quotient(F(8, 3), l3)),
          bracket(quotient(F(12, 5), l25)))
    print('PASS: inverse-direction range projector, Moore--Penrose support, exact null directions')
    print('Scope: specified channel; no all-CPTP obstruction, no above-six seed, no formal acceptance')


if __name__ == '__main__':
    main()
