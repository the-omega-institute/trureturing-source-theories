"""Exact replay for Theory §46; standard library, no search or builds.

All decisions use rational outward intervals. Decimal numbers are displays.
The interval design follows the pinned Theory section 45 companion replay.
"""
from fractions import Fraction as Q
from math import factorial, isqrt

SCALE = 1 << 72


class B:
    def __init__(self, lo, hi=None):
        lo, hi = Q(lo), Q(lo if hi is None else hi)
        assert lo <= hi
        self.lo = Q(lo.numerator * SCALE // lo.denominator, SCALE)
        self.hi = Q(-(-hi.numerator * SCALE // hi.denominator), SCALE)

    def __add__(self, v):
        v = ib(v)
        return B(self.lo + v.lo, self.hi + v.hi)

    __radd__ = __add__

    def __neg__(self):
        return B(-self.hi, -self.lo)

    def __sub__(self, v):
        return self + -ib(v)

    def __rsub__(self, v):
        return ib(v) + -self

    def __mul__(self, v):
        v = ib(v)
        xs = [a*b for a in (self.lo, self.hi) for b in (v.lo, v.hi)]
        return B(min(xs), max(xs))

    __rmul__ = __mul__

    def __truediv__(self, v):
        v = ib(v)
        assert v.lo > 0
        return self * B(1/v.hi, 1/v.lo)

    def __rtruediv__(self, v):
        return ib(v) / self


def ib(v):
    return v if isinstance(v, B) else B(v)


def square(v):
    v = ib(v)
    return B(0 if v.lo <= 0 <= v.hi else min(v.lo*v.lo, v.hi*v.hi),
             max(v.lo*v.lo, v.hi*v.hi))


def sqrt(v):
    v = ib(v)
    assert v.lo >= 0
    def lower(x):
        return isqrt(x.numerator*SCALE*SCALE//x.denominator)
    return B(Q(lower(v.lo), SCALE), Q(lower(v.hi)+1, SCALE))


def cbrt(v):
    v = ib(v)
    assert v.lo >= 0
    def bracket(x):
        lo, hi = Q(0), max(Q(1), x)
        for _ in range(90):
            mid = (lo+hi)/2
            if mid**3 <= x:
                lo = mid
            else:
                hi = mid
        return lo, hi
    return B(bracket(v.lo)[0], bracket(v.hi)[1])


def unit_log(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    n = 28
    lo = 2*sum((z**(2*j+1)/Q(2*j+1) for j in range(n)), Q(0))
    return B(lo, lo+2*z**(2*n+1)/((2*n+1)*(1-z*z)))


LOG2 = unit_log(Q(2))


def log(v):
    v = ib(v)
    def endpoint(x):
        assert x > 0
        k = 0
        while x < 1:
            x *= 2
            k -= 1
        while x > 2:
            x /= 2
            k += 1
        return unit_log(x) + k*LOG2
    return B(endpoint(v.lo).lo, endpoint(v.hi).hi)


def xlog(v):
    # All present arguments are strictly positive, so multiplication suffices.
    return ib(v)*log(v)


class C:
    """Gaussian rationals, or complex intervals if r/i have type B."""
    def __init__(self, r=0, i=0):
        self.r, self.i = r, i

    def __add__(self, v):
        v = cc(v)
        return C(self.r+v.r, self.i+v.i)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.r, -self.i)

    def __sub__(self, v):
        return self + -cc(v)

    def __mul__(self, v):
        v = cc(v)
        return C(self.r*v.r-self.i*v.i, self.r*v.i+self.i*v.r)

    __rmul__ = __mul__

    def conj(self):
        return C(self.r, -self.i)

    def norm2(self):
        if isinstance(self.r, B) or isinstance(self.i, B):
            return square(self.r)+square(self.i)
        return self.r*self.r+self.i*self.i


def cc(v):
    return v if isinstance(v, C) else C(v)


def eye(n):
    return [[C(int(i == j)) for j in range(n)] for i in range(n)]


def adj(a):
    return [[a[j][i].conj() for j in range(len(a))] for i in range(len(a[0]))]


def mm(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), C())
             for j in range(len(b[0]))] for i in range(len(a))]


def spectral(u, weights):
    return [[sum((u[i][k]*u[j][k].conj()*weights[k]
                  for k in range(4)), C()) for j in range(4)] for i in range(4)]


def rotation(i, j, phase):
    t = Q(1, 2000)
    c, h = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    a = eye(4)
    a[i][i] = a[j][j] = C(c)
    a[j][i], a[i][j] = phase*h, -phase.conj()*h
    return a


def exact_identity(a):
    return all(v.r == int(i == j) and v.i == 0
               for i, row in enumerate(a) for j, v in enumerate(row))


def commutator_nonzero(rho):
    a = [row[:2] for row in rho[:2]]
    c = [row[2:] for row in rho[:2]]
    n = mm(c, adj(c))
    an, na = mm(a, n), mm(n, a)
    return sum((an[i][j]-na[i][j]).norm2()
               for i in range(2) for j in range(2)) > 0


def display(name, v):
    v = ib(v)
    print(name, '[%.15g, %.15g]' % (float(v.lo), float(v.hi)))


def main():
    assert sum(Q(93, 10)**n / factorial(n) for n in range(17)) > 10580
    cold = Q(4106571979, 3687300000000)
    assert cold + Q(71, 156*1150) - Q(51, 200)*Q(113, 23000) > Q(1, 4000)

    # Pure rational checks for the uniform theorem, not point sampling.
    x, q = Q(127, 1000), Q(1, 10)
    assert x**3 > Q(1, 500)
    aq = 256*(1-x)+16*(1-x*x)
    assert -4+2*aq*q > 0
    bracket = Q(887, 1000)-4*q+aq*q*q-256*x*x-16*x
    cold_floor = Q(9, 4*4097)*bracket + Q(1, 4*600)*(6+Q(599, 600))
    assert cold_floor == Q(4106571979, 3687300000000)
    assert cold_floor > Q(11, 10000)
    e = Q(1, 2000)
    f = e*(2-e)/(4*(1-e))
    assert f == Q(3999, 15992000) < Q(1, 3900)
    assert f < Q(1, 600)*(1-Q(1, 600))
    assert Q(8, 3)**11 > 30420
    assert Q(13, 3900) == Q(1, 300)
    assert Q(11, 10000)-Q(51, 200*300) == Q(1, 4000)
    alpha = Q(255, 1456)/LOG2
    assert alpha.lo > Q(1, 4) and alpha.hi < Q(51, 200)
    c16 = 1-alpha/Q(9, 4*4097)*log(Q(4097, 4096))
    assert c16.lo > Q(887, 1000)
    assert Q(16*(4*16+2), 16*16+16+1) < 4
    assert 9*LOG2.lo > 6 and LOG2.hi < Q(7, 10)

    # One exact physical fixture; all entries of U and rho are Gaussian rational.
    o = [[C(Q(35, 37)), C(Q(-12, 37))],
         [C(Q(12, 37)), C(Q(35, 37))]]
    u0 = [[o[i % 2][j % 2] if i//2 == j//2 else C()
           for j in range(4)] for i in range(4)]
    u = mm(mm(rotation(0, 2, C(1)), rotation(0, 3, C(0, 1))), u0)
    assert exact_identity(mm(adj(u), u))
    roots = [Q(1, 16), Q(1, 2), Q(1, 8), Q(1)]
    mass = sum(z**3 for z in roots)
    eigenvalues = [z**3/mass for z in roots]
    assert all(z > 0 for z in eigenvalues)
    rho = spectral(u, eigenvalues)
    sigma = [[rho[i][j]+rho[i+2][j+2] for j in range(2)] for i in range(2)]
    q, w = sigma[0][0].r, rho[0][0].r+rho[1][1].r
    assert sigma[0][0].i == sigma[1][1].i == 0
    gap = sqrt((2*q-1)**2+4*sigma[0][1].norm2())
    s = (1-gap)/2
    assert Q(1, 10) < q < Q(11, 100)
    assert Q(1, 14) < w < Q(4, 25)
    assert Q(1, 600) < s.lo < s.hi < Q(1, 500)
    assert Q(1067, 10000) < q < Q(1068, 10000)
    assert Q(1111, 10000) < w < Q(1112, 10000)
    assert Q(195, 100000) < s.lo < s.hi < Q(196, 100000)
    assert s.lo > max(Q(1, 8*4096), (3*q/4)**3)
    assert s.hi < Q(23, 1000)
    assert 1-max(eigenvalues) > Q(1, 10**6)
    # The triangle imaginary part is unchanged under diagonal rephasing.
    assert (rho[0][1]*rho[1][2]*rho[2][0]).i > 0
    assert commutator_nonzero(rho)
    fs = eye(4)
    fs[1][1] = fs[2][2] = C()
    fs[1][2] = fs[2][1] = C(1)
    fs[3][3] = C(-1)
    assert commutator_nonzero(mm(mm(fs, rho), fs))

    jr = [[C(int((i, j) in ((0, 2), (1, 3)))) for j in range(4)] for i in range(4)]
    jc = [[C(int((i, j) == (0, 1))-int((i, j) == (2, 3)))
           for j in range(4)] for i in range(4)]
    def energy(t, jump):
        ju = mm(mm(adj(u), jump), u)
        return Q(9, 4*(1+t**3))/mass * sum(
            (t*roots[i]-roots[j])**2*(t*roots[i]+roots[j])*ju[i][j].norm2()
            for i in range(4) for j in range(4))
    er, ec = energy(2, jr), energy(16, jc)
    assert 0 < er < Q(1, 2000)
    assert Q(17, 10**7) < er < Q(18, 10**7)
    # Full normalized physical deficit, evaluated without any block proxy.
    dg = [Q(k, 9*4097) for k in (1, 4096, 8, 32768)]
    rel = sum((xlog(p) for p in eigenvalues), B(0)) - sum(
        (rho[i][i].r*log(dg[i]) for i in range(4)), B(0))
    deficit = er+ec-alpha*rel
    assert Q(288, 100000) < deficit.lo < deficit.hi < Q(289, 100000)

    vr = spectral(u, [sqrt(p) for p in eigenvalues])
    vc = sum((vr[i][j].norm2() for i in (0, 2) for j in (1, 3)), B(0))
    b = 1-q
    mi = xlog(q-vc)+2*xlog(vc)+xlog(b-vc)-2*xlog(q)-2*xlog(b)
    m1 = cbrt(q*(q-vc)*(b-vc))
    m2 = cbrt(b*(q-vc)*(b-vc))
    b42 = Q(9, 4*4097)*(4096*q+b-256*m1-16*m2) - alpha*(
        log(Q(4097, 4096))+12*q*LOG2) + alpha*mi
    # C_r(P_c)+J_r^gain <= E_r, so this certifies the FULL old bound negative.
    assert (b42+er).hi < Q(-2, 1000)
    assert er < Q(27, 1000)*Q(9, 4*4097)*256
    print('PASS: uniform rational constants; exact complex faithful fixture; negative full old bound.')
    display('uniform cold floor', cold_floor)
    for name, value in [('q', q), ('w', w), ('s', s), ('actual warm energy', er),
                        ('physical deficit', deficit), ('old measured bound upper surrogate', b42+er)]:
        display(name, value)


if __name__ == '__main__':
    main()
