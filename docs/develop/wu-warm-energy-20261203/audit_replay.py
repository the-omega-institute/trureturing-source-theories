"""Independent exact fixture and separated Section 39.1 ray certificate.

Run: python3 -I -B audit_replay.py
Only the standard library is used; the candidate replay is not imported.
Complex entries are pairs of Fractions, with no floating-point decisions.
"""
from fractions import Fraction as F


def z(a=0, b=0):
    return F(a), F(b)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def neg(a):
    return -a[0], -a[1]


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def scale(a, t):
    return a[0]*t, a[1]*t


def conj(a):
    return a[0], -a[1]


def norm(a):
    return a[0]**2+a[1]**2


def adj(a):
    return [[conj(a[j][i]) for j in range(len(a))] for i in range(len(a[0]))]


def mm(a, b):
    return [[tuple(sum(mul(a[i][k], b[k][j])[v] for k in range(len(b)))
                   for v in range(2)) for j in range(len(b[0]))]
            for i in range(len(a))]


def trace(a):
    return tuple(sum(a[i][i][v] for i in range(len(a))) for v in range(2))


def eye(n):
    return [[z(i == j) for j in range(n)] for i in range(n)]


def rotation(i, j, phase):
    t = F(1, 2000)
    c, h = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    a = eye(4)
    a[i][i] = a[j][j] = z(c)
    a[i][j], a[j][i] = scale(conj(phase), -h), scale(phase, h)
    return a


def spectral(u, weights):
    return mm([[scale(u[i][j], weights[j]) for j in range(4)]
               for i in range(4)], adj(u))


def det(a):
    value = sub(mul(a[0][0], a[1][1]), mul(a[0][1], a[1][0]))
    assert value[1] == 0
    return value[0]


def positive(a):
    assert a == adj(a)
    assert a[0][0][0] > 0 and a[1][1][0] > 0 and det(a) > 0


def normalized_spectral_cell(a, lo=F(1, 600), hi=F(1, 500)):
    m = trace(a)[0]
    assert m > 0 and F(1, 10)*m < a[0][0][0] < F(11, 100)*m
    def shift(t):
        return [[sub(a[i][j], z(t*m if i == j else 0))
                 for j in range(2)] for i in range(2)]
    positive(shift(lo))
    # The larger normalized eigenvalue is at least 1/2 > hi.
    assert det(shift(hi)) < 0


# Interval operations have exact rational endpoints and no rounding.
def ia(a, b):
    return a[0]+b[0], a[1]+b[1]


def it(a, t):
    return (a[0]*t, a[1]*t) if t >= 0 else (a[1]*t, a[0]*t)


def im(a, b):
    p = [x*y for x in a for y in b]
    return min(p), max(p)


def logarithm(x):
    assert x > 0
    def unit(y):
        assert 1 <= y <= 2
        v = (y-1)/(y+1)
        low = 2*sum((v**(2*j+1)/F(2*j+1) for j in range(32)), F(0))
        return low, low+2*v**65/(65*(1-v*v))
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x > 2:
        x /= 2
        k += 1
    return ia(unit(x), it(unit(F(2)), k))


def noncommuting_pinch(a):
    aa, cc = [r[:2] for r in a[:2]], [r[2:] for r in a[:2]]
    nn = mm(cc, adj(cc))
    left, right = mm(aa, nn), mm(nn, aa)
    assert any(left[i][j] != right[i][j] for i in range(2) for j in range(2))


def main():
    o = [[z(F(35, 37)), z(F(-12, 37))],
         [z(F(12, 37)), z(F(35, 37))]]
    base = [[o[i % 2][j % 2] if i//2 == j//2 else z()
             for j in range(4)] for i in range(4)]
    u = mm(mm(rotation(0, 2, z(1)), rotation(0, 3, z(0, 1))), base)
    assert mm(adj(u), u) == eye(4)
    roots = [F(1, 16), F(1, 2), F(1, 8), F(1)]
    mass = sum(t**3 for t in roots)
    eig = [t**3/mass for t in roots]
    rho = spectral(u, eig)
    assert rho == adj(rho) and trace(rho) == z(1) and min(eig) > 0
    sigma = [[add(rho[i][j], rho[i+2][j+2]) for j in range(2)] for i in range(2)]
    q = sigma[0][0][0]
    w = rho[0][0][0]+rho[1][1][0]
    assert F(1067, 10000) < q < F(1068, 10000)
    assert F(1111, 10000) < w < F(1112, 10000)
    normalized_spectral_cell(sigma, F(195, 100000), F(196, 100000))
    assert F(195, 100000) > max(F(1, 32768), (3*q/4)**3)
    assert 1-max(eig) > F(1, 10**6)
    assert mul(mul(rho[0][1], rho[1][2]), rho[2][0])[1] > 0
    noncommuting_pinch(rho)
    fs = [[z(int((i, j) in [(0, 0), (1, 2), (2, 1)])
             - int((i, j) == (3, 3))) for j in range(4)] for i in range(4)]
    noncommuting_pinch(mm(mm(fs, rho), adj(fs)))
    jr = [[z(int((i, j) in [(0, 2), (1, 3)])) for j in range(4)] for i in range(4)]
    jc = [[z(int((i, j) == (0, 1))-int((i, j) == (2, 3)))
           for j in range(4)] for i in range(4)]
    y, y2 = spectral(u, roots), spectral(u, [t*t for t in roots])
    energies = []
    for t, jump in [(2, jr), (16, jc)]:
        jt = mm(mm(adj(u), jump), u)
        cell_energy = F(9, 4*(1+t**3)*mass)*sum(
            (t*roots[i]-roots[j])**2*(t*roots[i]+roots[j])*norm(jt[i][j])
            for i in range(4) for j in range(4))
        target, source = mm(jump, adj(jump)), mm(adj(jump), jump)
        affine = trace(mm(rho, [[add(scale(target[i][j], t**3), source[i][j])
                                for j in range(4)] for i in range(4)]))
        m1 = trace(mm(mm(mm(y2, jump), y), adj(jump)))
        m2 = trace(mm(mm(mm(y, jump), y2), adj(jump)))
        assert affine[1] == m1[1] == m2[1] == 0
        direct = F(9, 4*(1+t**3))*(affine[0]-(t*t*m1[0]+t*m2[0])/mass)
        assert direct == cell_energy
        energies.append(direct)
    er, ec = energies
    assert F(17, 10**7) < er < F(18, 10**7) < F(1, 2000)
    relative = (F(0), F(0))
    for p in eig:
        relative = ia(relative, it(logarithm(p), p))
    for i, numerator in enumerate([1, 4096, 8, 32768]):
        relative = ia(relative, it(logarithm(F(numerator, 9*4097)), -rho[i][i][0]))
    l2 = logarithm(F(2))
    alpha = (F(255, 1456)/l2[1], F(255, 1456)/l2[0])
    cost = im(alpha, relative)
    deficit = (er+ec-cost[1], er+ec-cost[0])
    assert F(288, 100000) < deficit[0] <= deficit[1] < F(289, 100000)

    # Independent elementary constants for the all-state scalar cold floor.
    loglo = 2*sum(F(1, 3)**(2*j+1)/F(2*j+1) for j in range(3))
    assert loglo == F(842, 1215)
    assert F(255, 1456)/loglo < F(253, 1000)
    assert alpha[0] > F(1, 4) and alpha[1] < F(51, 200)
    assert 1-F(253, 1000)*F(4*4097, 9*4096) > F(887, 1000)
    x = F(127, 1000)
    assert x**3 > F(1, 500)
    aq = 256*(1-x)+16*(1-x*x)
    assert -4+2*aq*F(1, 10) > 0
    bracket = F(887, 1000)-F(4, 10)+aq/F(100)-256*x*x-16*x
    assert bracket == -F(20510779, 6250000)
    cold_floor = F(9, 4*4097)*bracket+F(1, 4*600)*(6+F(599, 600))
    assert cold_floor == F(4106571979, 3687300000000) > F(11, 10000)
    e = F(1, 2000)
    assert e*(2-e)/(4*(1-e)) == F(3999, 15992000) < F(1, 3900)
    assert F(1, 3900) < F(1, 600)*(1-F(1, 600))
    assert F(8, 3)**11 > 30420
    assert F(11, 10000)-F(51, 200*300) == F(1, 4000)

    # Old warm occupation ray: both cold conditionals lie in the same
    # scalar cell, which proves Delta(P) > cold_floor independently of A/B.
    a, b, c = [r[:2] for r in rho[:2]], [r[2:] for r in rho[2:]], [r[2:] for r in rho[:2]]
    normalized_spectral_cell(a)
    normalized_spectral_cell(b)
    bi = [[scale(b[1][1], 1/det(b)), scale(neg(b[0][1]), 1/det(b))],
          [scale(neg(b[1][0]), 1/det(b)), scale(b[0][0], 1/det(b))]]
    assert mm(b, bi) == eye(2)
    n = mm(mm(c, bi), adj(c))
    kappa = F(1, 250)
    positive([[sub(scale(a[i][j], kappa), n[i][j]) for j in range(2)] for i in range(2)])
    # Hence s_ray^2 < kappa. In Section 39.1(6), g>=0 and H(1)<=log 2.
    ray_floor = cold_floor-F(255, 1456)*kappa
    assert ray_floor > F(1, 2500)
    print('PASS: independent exact complex fixture, both signed energy formulas, physical deficit.')
    print('PASS: exact Schur bound s_ray^2 < 1/250 and conditional cold spectral cells.')
    print('Section 39.1 RHS >', str(ray_floor), '> 1/2500')
    print('Physical deficit enclosure (display only):', float(deficit[0]), float(deficit[1]))


if __name__ == '__main__':
    main()
