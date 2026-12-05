"""Exact replay for the cold occupation bound and complex CAR fixture.

Fraction intervals and matrix primitives come from the Theory #206 replay.
"""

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


def block_stats(block, t):
    a, b, c = block[0][0][0], block[1][1][0], block[0][1]
    gap = root((a-b)**2+4*norm2(c), 2)
    eigenvalues = [(a+b-gap)*Q(1, 2), (a+b+gap)*Q(1, 2)]
    prob = (1+(a-b)/gap)*Q(1, 2)
    occ = [1-prob, prob]
    cubic = [root(x, 3) for x in eigenvalues]
    mixed = sum(
        occ[i]*(1-occ[j])*cubic[i]*cubic[j]*(t*t*cubic[i]+t*cubic[j])
        for i, j in product(range(2), repeat=2)
    )
    return gamma(t)*(t**3*a+b-mixed), sum(x*log(x) for x in eigenvalues)


def invert_block(M):
    a, b, c = M[0][0][0], M[1][1][0], M[0][1]
    determinant = a*b-norm2(c)
    return [[(b/determinant, Q(0)), mul((-1/determinant, Q(0)), c)],
            [mul((-1/determinant, Q(0)), conj(c)), (a/determinant, Q(0))]]


def endpoint_bounds():
    assert Q(56, 81) < LOG2.lo <= LOG2.hi < Q(56, 81)+Q(1, 540)
    assert LOG2.hi < Q(7, 10)
    assert alpha(16).hi < Q(13, 50)
    assert Q(4, 9)*Q(13, 50)*(1+Q(1, 4096)) < Q(3, 25)
    assert Q(85, 91)*Q(40, 21) > Q(7, 4)
    assert Q(22, 25)/Q(21, 100)-4 == Q(4, 21)
    assert -Q(13, 2240) == (Q(22, 25)/Q(7, 20)-4)/256 > -Q(3, 500)
    assert Q(9, 50*16**3)-Q(1, 23000) == Q(11, 23552000) > 0

    tangent_point = Q(7, 50)
    for q, required, lo, hi in [(Q(1, 5), Q(7, 5000), 1431386, 1433240),
                                (Q(21, 100), Q(1, 50), 20331589, 20333410)]:
        b = 1-q
        assert b**3 > q
        a = (1+tangent_point/q)*(b*b+q*tangent_point)
        a_prime = b*b/q+q+2*tangent_point
        scale = 1+root(b/q, 3)/16
        cube_root = root(a, 3)
        value = scale*cube_root
        slope = scale*a_prime/(3*cube_root.square())
        quadratic = Q(7, 2)/b
        margin = Q(17, 16)-value+slope*tangent_point-slope.square()/(4*quadratic)
        assert required < Q(lo, 10**9) <= margin.lo <= margin.hi <= Q(hi, 10**9)
        print(f"q*={q}: tangent minimum > {required}.")
    assert Q(7, 5000) > Q(1, 1000)
    assert Q(1, 50)-Q(3, 500) > Q(1, 1000)


def fixture():
    # Cold-first fermionic coordinates.
    n = 100
    cosine, sine = Q(56, 65), Q(33, 65)
    c, s = Q(n*n-1, n*n+1), Q(2*n, n*n+1)
    U = rotation(0, 2, cosine, sine, ONE)
    for V in [rotation(1, 3, cosine, -sine, ONE),
              rotation(0, 3, c, s, IMAG),
              rotation(0, 1, c, s, ONE)]:
        U = matrix_product(V, U)
    assert matrix_product(U, adjoint(U)) == jump((i, i, 1) for i in range(4))

    roots = [Q(1, 8), Q(1, 4), Q(1, 2), Q(1)]
    mass = sum(x**3 for x in roots)
    p = [x**3/mass for x in roots]
    weights = [[[mul(U[i][k], conj(U[j][k])) for k in range(4)]
                for j in range(4)] for i in range(4)]
    rho = [[dot(mul((p[k], Q(0)), weights[i][j][k]) for k in range(4))
            for j in range(4)] for i in range(4)]
    assert mul(mul(rho[0][1], rho[1][2]), rho[2][0])[1] != 0

    def block(rows, cols):
        return [[rho[i][j] for j in cols] for i in rows]

    q = rho[0][0][0]+rho[1][1][0]
    w = rho[0][0][0]+rho[2][2][0]
    assert Q(265, 1000) < q < Q(266, 1000)
    assert Q(111, 1000) < w < Q(112, 1000)

    a = alpha(16)
    cold_field = log(1+Q(1, 4096))+12*q*LOG2
    warm_field = log(Q(9, 8))+3*w*LOG2
    phi_p = Interval(0)
    e_pinched = Interval(0)
    for left, right in [([0, 1], [2, 3]), ([0, 2], [1, 3])]:
        A, B, C = block(left, left), block(right, right), block(left, right)
        for M in (A, B):
            floor = Q(1, 1000)
            assert M[0][0][0] > floor
            assert (M[0][0][0]-floor)*(M[1][1][0]-floor) > norm2(M[0][1])
        gram = matrix_product(C, adjoint(C))
        assert matrix_product(A, gram) != matrix_product(gram, A)
        if left == [0, 1]:
            for M in (A, B):
                energy, phi = block_stats(M, Q(2))
                phi_p += phi
                e_pinched += energy
        else:
            energy_A, phi_A = block_stats(A, Q(16))
            energy_B, phi_B = block_stats(B, Q(16))
            conditional_cold = energy_A+energy_B-a*(phi_A+phi_B+h(w)+cold_field)
            sandwich = matrix_product(matrix_product(invert_block(A), C),
                                      matrix_product(invert_block(B), adjoint(C)))
            amplitude_sq_bound = sandwich[0][0][0]+sandwich[1][1][0]
            ray_bound = conditional_cold-a*amplitude_sq_bound*h(w)
            assert ray_bound.lo > Q(1, 100)

    sqrt_p = [root(x, 2) for x in p]
    v = sum(sum(weights[i][j][k][axis]*sqrt_p[k] for k in range(4)).square()
            for i, j, axis in product([0, 1], [2, 3], range(2)))
    assert v.lo > q/2 and v.hi < Q(1, 4)
    b = 1-q
    z = root(b/q, 3)
    L = gamma(16)/3*(16**2*(z+1/z.square())+16*(1/z+z.square()))
    f = gamma(16)*q*(16-z).square()*(16+z)-a*cold_field
    # The two entropy improvements vanish since h(q) < h(2v), and
    # the cap from #202 is at least h(2v). Use their common cold bound.
    assert h(q).hi < h(2*v).lo
    bound_206 = f+L*v

    coherence_sq = sum(norm2(rho[i][j]) for i, j in product([0, 1], [2, 3]))
    cap_194 = log(1+2*root(2*coherence_sq, 2))
    assert cap_194.lo > h(q).hi
    bound_194 = f+L*coherence_sq/3
    z_warm = root((1-w)/w, 3)
    warm_scalar = gamma(2)*w*(2-z_warm).square()*(2+z_warm)-a*warm_field
    assert warm_scalar.hi < 0

    warm_jump = jump([(0, 1, 1), (2, 3, -1)])
    cold_jump = jump([(0, 2, 1), (1, 3, 1)])
    warm_energy = physical_energy(Q(2), roots, U, warm_jump)
    cold_energy = physical_energy(Q(16), roots, U, cold_jump)
    conditional = e_pinched-a*(phi_p+h(q)+warm_field)
    gain = warm_energy-e_pinched
    phi_rho = sum(x*log(x) for x in p)
    direct = warm_energy+cold_energy-a*(phi_rho+cold_field+warm_field)

    mixed_product = (q-v)*(b-v)
    mixed_1 = root(q*mixed_product, 3)
    mixed_2 = root(b*mixed_product, 3)
    energy_bound = gamma(16)*(16**3*q+b-16**2*mixed_1-16*mixed_2)
    info = h(q)-q*h(v/q)-b*h(v/b)
    row_pinsker = 2*(v-q*b).square()/(q*b)
    old_signed = bound_206+conditional+gain
    new_signed = energy_bound-a*(cold_field-info)+conditional+gain
    new_pinsker = energy_bound-a*(cold_field-row_pinsker)+conditional+gain

    # The independent audit brackets each fixture value on the 10^-12 grid.
    audited_intervals = [
        ("q", q, 265454703483),
        ("w", w, 111442926728),
        ("v", v, 144312958659),
        ("conditional", conditional, 157920246),
        ("gain", gain, 245754089),
        ("#194 signed cold", bound_194+conditional+gain, -12325146688),
        ("#194 warm scalar", warm_scalar, -88313120752),
        ("#194 warm-ray lower bound", ray_bound, 11161536227),
        ("#202 and #206 signed cold", old_signed, -2951913685),
        ("new signed with row Pinsker", new_pinsker, 5842569492),
        ("new signed with mutual information", new_signed, 7211579826),
        ("direct deficit", direct, 23201028390),
    ]
    for name, value, lo in audited_intervals:
        enclosure = interval(value)
        assert Q(lo, 10**12) <= enclosure.lo <= enclosure.hi <= Q(lo+1, 10**12), name

    assert roots[0]**3 > Q(1, 2*4097)
    assert roots[2]**3-roots[1]**3 == Q(7, 64)
    assert p[2]-p[1] > Q(1, 12)
    assert rho[0][0][0] > Q(1, 1000)
    assert q-Q(1, 4097) > Q(1, 4)
    print("Faithful complex fixture verified, including both pinches.")
    print("Theory #206 signed test < -0.0029.")
    print("Theory #194 statewise warm-ray test > 0.01.")
    print("New signed test with row Pinsker > 0.0058.")
    print("New signed test with mutual information > 0.0072.")
    print("Direct CAR deficit > 0.023.")


if __name__ == "__main__":
    endpoint_bounds()
    fixture()
