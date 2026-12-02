from fractions import Fraction as Q
from itertools import product


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = self.lo if hi is None else Q(hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        other = interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-interval(other))

    def __rsub__(self, other):
        return interval(other) + (-self)

    def __mul__(self, other):
        other = interval(other)
        corners = [x*y for x, y in product((self.lo, self.hi), (other.lo, other.hi))]
        return Interval(min(corners), max(corners))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = interval(other)
        assert other.lo > 0
        return self * Interval(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return interval(other) / self

    def square(self):
        ends = (self.lo**2, self.hi**2)
        return Interval(0 if self.lo <= 0 <= self.hi else min(ends), max(ends))


def interval(value):
    return value if isinstance(value, Interval) else Interval(value)


def root(x, degree):
    x = interval(x)
    assert x.lo >= 0

    def bounds(a):
        lo, hi = Q(0), max(Q(1), a)
        for _ in range(64):
            mid = (lo + hi) / 2
            if mid**degree <= a:
                lo = mid
            else:
                hi = mid
        assert lo**degree <= a <= hi**degree
        return lo, hi

    return Interval(bounds(x.lo)[0], bounds(x.hi)[1])


def unit_log(x):
    assert 1 <= x <= 2
    z = (x - 1) / (x + 1)
    n = 24
    partial = 2 * sum(z**(2*j + 1) / (2*j + 1) for j in range(n))
    tail = 2*z**(2*n + 1) / ((2*n + 1)*(1-z*z))
    return Interval(partial, partial + tail)


LOG2 = unit_log(Q(2))


def log(x):
    x = interval(x)
    assert x.lo > 0

    def bounds(a):
        shift = 0
        while a < 1:
            shift -= 1
            a *= 2
        while a > 2:
            shift += 1
            a /= 2
        return unit_log(a) + shift * LOG2

    return Interval(bounds(x.lo).lo, bounds(x.hi).hi)


def h(x):
    x = interval(x)
    return -x*log(x)-(1-x)*log(1-x)


def alpha(t):
    return Q(3, 4)*(t*t-1)/(t*t+t+1)/log(t)


def gamma(t):
    return Q(9, 4)/(1+t**3)


def uniform_bounds():
    assert alpha(16).hi < Q(13, 50)
    assert alpha(16).lo > Q(1, 4)
    assert ((18*log(18)-17)/(root(18, 2)-1).square()).lo > 2
    assert 4*LOG2.hi < Q(11, 60)*16
    assert Q(16**2-1, 16**2+16+1) > Q(9, 10)
    assert Q(4, 9)*Q(13, 50)*(1+Q(1, 16**3)) < Q(3, 25)
    assert Q(4, 65) < Q(22, 25)
    assert Q(1, 65)**2 < Q(1, 16)**3
    assert Q(1, 65) < Q(1, 4)**3
    assert Q(9, 4)*(Q(1, 16**2)+Q(1, 4*16**2)) < Q(33, 2500)
    assert Q(11, 108)*(5+Q(17, 16)) == Q(1067, 1728) < Q(309, 500)
    for k, bound in [(1, Q(3, 40)), (2, Q(21, 80))]:
        assert (Q(3, k)*bound)**k * (Q(3, 3-k)*(1+bound))**(3-k) > Q(5, 6)**3
    cost = Q(9, 4)*(Q(3, 40*16)+Q(21, 80*16**2)+Q(13, 25*16**3))
    assert cost == Q(2691, 204800) < Q(33, 2500)

    assert (1-alpha(16)/alpha(Q(9, 4))).lo > Q(11, 25)
    assert Q(255, 1456)/Q(15, 56) == Q(17, 26)
    omega = root(4, 3)
    for t, share in [(Q(2), Q(11, 25)), (Q(9, 4), Q(9, 26))]:
        energy = gamma(t)/5 * (t-omega).square() * (t+omega)
        assert (share*energy).lo > Q(67, 5000)
    assert Q(67, 5000)-Q(33, 2500) == Q(1, 5000)
    print("Uniform rational constants verified.")


# Gaussian rational arithmetic for the exact frame and state.
ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))
IMAG = (Q(0), Q(1))


def add(z, w):
    return z[0]+w[0], z[1]+w[1]


def mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def conj(z):
    return z[0], -z[1]


def norm2(z):
    return z[0]**2+z[1]**2


def dot(terms):
    result = ZERO
    for term in terms:
        result = add(result, term)
    return result


def matrix_product(A, B):
    return [[dot(mul(a, b) for a, b in zip(row, col)) for col in zip(*B)]
            for row in A]


def adjoint(A):
    return [[conj(z) for z in row] for row in zip(*A)]


def rotation(i, j, c, s, phase):
    U = [[ONE if row == col else ZERO for col in range(4)] for row in range(4)]
    assert c*c+s*s == 1 and norm2(phase) == 1
    U[i][i] = U[j][j] = (c, Q(0))
    U[j][i] = mul((s, Q(0)), phase)
    U[i][j] = mul((-s, Q(0)), conj(phase))
    return U


def jump(entries):
    J = [[ZERO]*4 for _ in range(4)]
    for i, j, value in entries:
        J[i][j] = (Q(value), Q(0))
    return J


def physical_energy(t, roots, U, J):
    J = matrix_product(adjoint(U), matrix_product(J, U))
    mass = sum(x**3 for x in roots)
    return gamma(t)/mass * sum(
        (t*x-y)**2*(t*x+y)*norm2(J[i][j])
        for i, x in enumerate(roots) for j, y in enumerate(roots)
    )


def block_stats(block):
    a, b, c = block[0][0][0], block[1][1][0], block[0][1]
    gap = root((a-b)**2+4*norm2(c), 2)
    eigenvalues = [(a+b-gap)*Q(1, 2), (a+b+gap)*Q(1, 2)]
    prob = (1+(a-b)/gap)*Q(1, 2)
    occ = [1-prob, prob]
    cubic = [root(x, 3) for x in eigenvalues]
    mixed = sum(
        occ[i]*(1-occ[j])*cubic[i]*cubic[j]*(4*cubic[i]+2*cubic[j])
        for i, j in product(range(2), repeat=2)
    )
    return gamma(Q(2))*(8*a+b-mixed), sum(x*log(x) for x in eigenvalues)


def fixture(roots, n):
    roots = list(map(Q, roots))
    U = rotation(0, 1, Q(24, 25), Q(7, 25), ONE)
    for V in [rotation(2, 3, Q(24, 25), Q(-7, 25), ONE),
              rotation(0, 3, Q(n*n-1, n*n+1), Q(2*n, n*n+1), IMAG),
              rotation(0, 2, Q(9999, 10001), Q(200, 10001), ONE)]:
        U = matrix_product(V, U)
    assert matrix_product(U, adjoint(U)) == jump((i, i, 1) for i in range(4))

    mass = sum(x**3 for x in roots)
    p = [x**3/mass for x in roots]
    weights = [[[mul(U[i][k], conj(U[j][k])) for k in range(4)]
                for j in range(4)] for i in range(4)]
    rho = [[dot(mul((p[k], Q(0)), weights[i][j][k]) for k in range(4))
            for j in range(4)] for i in range(4)]
    assert mul(mul(rho[0][1], rho[1][2]), rho[2][0])[1] != 0

    def submatrix(rows, cols):
        return [[rho[i][j] for j in cols] for i in rows]

    q = rho[0][0][0]+rho[2][2][0]
    w = rho[0][0][0]+rho[1][1][0]
    phi_p = Interval(0)
    e_pinched = Interval(0)
    for left, right in [([0, 1], [2, 3]), ([0, 2], [1, 3])]:
        A, B, C = submatrix(left, left), submatrix(right, right), submatrix(left, right)
        for block in (A, B):
            assert block[0][0][0] > Q(1, 1000)
            assert (block[0][0][0]-Q(1, 1000))*(block[1][1][0]-Q(1, 1000)) > norm2(block[0][1])
        gram = matrix_product(C, adjoint(C))
        assert matrix_product(A, gram) != matrix_product(gram, A)
        if left == [0, 2]:
            for block in (A, B):
                energy, phi = block_stats(block)
                phi_p += phi
                e_pinched += energy

    sqrt_p = [root(x, 2) for x in p]
    v = sum(
        sum(weights[i][j][k][axis]*sqrt_p[k] for k in range(4)).square()
        for i, j, axis in product([0, 2], [1, 3], range(2))
    )
    cold, warm = Q(16), Q(2)
    a = alpha(cold)
    omega = root((1-q)/q, 3)
    L = gamma(cold)/3*(cold**2*(omega+1/omega.square())+cold*(1/omega+omega.square()))
    cold_field = log(1+1/cold**3)+12*q*LOG2
    warm_field = log(1+1/warm**3)+3*w*LOG2
    warm_omega = root((1-w)/w, 3)
    warm_score = gamma(warm)*w*(warm-warm_omega).square()*(warm+warm_omega)-a*warm_field
    assert warm_score.hi < 0
    f = gamma(cold)*q*(cold-omega).square()*(cold+omega)-a*cold_field
    old_entropy_cap = log(1+2*root(2*v*(1-2*v), 2))
    assert old_entropy_cap.lo > h(q).hi
    old_score = f+L*v
    old_coherence = sum(norm2(rho[i][j]) for i, j in product([0, 2], [1, 3]))
    old_frobenius_cap = log(1+2*root(2*old_coherence, 2))
    assert old_frobenius_cap.lo > h(q).hi
    assert (f+L*old_coherence/3).hi < -Q(1, 100)
    improvement = h(q)-h(2*v)
    assert improvement.lo > 0
    score = old_score+a*improvement
    conditional = e_pinched-a*(phi_p+h(q)+warm_field)
    J_warm = jump([(0, 2, 1), (1, 3, 1)])
    J_cold = jump([(0, 1, 1), (2, 3, -1)])
    J_wrong = jump([(0, 2, 1), (1, 3, -1)])
    warm_energy = physical_energy(warm, roots, U, J_warm)
    gain = warm_energy-e_pinched
    wrong_gain = physical_energy(warm, roots, U, J_wrong)-e_pinched
    cold_energy = physical_energy(cold, roots, U, J_cold)
    phi_rho = sum(x*log(x) for x in p)
    direct = warm_energy+cold_energy-a*(phi_rho+cold_field+warm_field)
    active = cold_energy-a*(cold_field-h(q)+phi_rho-phi_p)
    split = active+conditional+gain
    # Exact identity (2) gives equality. Check interval consistency.
    assert max(split.lo, direct.lo) <= min(split.hi, direct.hi)
    assert active.lo > score.hi

    m, y, x, top = sorted(roots)
    assert 0 < m < y < x < top == 1
    assert x**3-y**3 > Q(1, 12) and x < Q(3, 4) and y < Q(999, 1000)
    assert Q(1, 10) < q < Q(3, 25) and Q(1, 32) < w < Q(3, 7)
    assert old_score.hi < -Q(1, 100)
    if n == 20:
        assert Q(1, 5) < w < Q(1, 4)
        assert direct.lo > Q(17, 100)
    else:
        assert w < Q(1, 5)
        assert Q(6, 10000) < conditional.lo <= conditional.hi < Q(8, 10000)
        assert -Q(36, 10000) < score.lo <= score.hi < -Q(34, 10000)
        assert Q(75, 1000) < gain.lo <= gain.hi < Q(76, 1000)
        assert (score+conditional).hi < 0
        assert (score+conditional+gain).lo > Q(7, 100)
        assert (score+conditional+wrong_gain).hi < -Q(7, 10000)
        assert direct.lo > Q(1, 10)
    print(f"Fixture n={n} verified, including spectra, matching and signed energy.")


if __name__ == "__main__":
    uniform_bounds()
    fixture(["1/4", "2/3", "1/3", 1], 20)
    fixture(["1/6", "1/2", "1/3", 1], 40)
