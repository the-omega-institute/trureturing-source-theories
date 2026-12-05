"""Independent audit: no imports from the author's proof or replay programs.

Fraction-valued complex matrices, directed spectral cells, and a separate
rational logarithm enclosure. Run with python3 -B exact-check.py.
"""

from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING


@dataclass(frozen=True)
class G:
    a: Q = Q(0)
    b: Q = Q(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', Q(self.a))
        object.__setattr__(self, 'b', Q(self.b))

    def __add__(self, z):
        z = gauss(z)
        return G(self.a + z.a, self.b + z.b)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.a, -self.b)

    def __sub__(self, z):
        return self + -gauss(z)

    def __rsub__(self, z):
        return gauss(z) + -self

    def __mul__(self, z):
        z = gauss(z)
        return G(self.a*z.a - self.b*z.b, self.a*z.b + self.b*z.a)

    __rmul__ = __mul__

    def __truediv__(self, z):
        z = gauss(z)
        return self * G(z.a/z.norm2(), -z.b/z.norm2())

    def star(self):
        return G(self.a, -self.b)

    def norm2(self):
        return self.a*self.a + self.b*self.b

    def real(self):
        assert self.b == 0
        return self.a


def gauss(z):
    return z if isinstance(z, G) else G(z)


def mat(rows):
    return [[gauss(z) for z in row] for row in rows]


def eye(n):
    return mat([[int(i == j) for j in range(n)] for i in range(n)])


def diag(xs):
    return mat([[xs[i] if i == j else 0 for j in range(len(xs))]
                for i in range(len(xs))])


def adj(a):
    return [[z.star() for z in col] for col in zip(*a)]


def mul(a, b):
    return [[sum((x*y for x, y in zip(row, col)), G())
             for col in zip(*b)] for row in a]


def trace(a):
    return sum((a[i][i] for i in range(len(a))), G())


def conj(u, a):
    return mul(mul(u, a), adj(u))


def kron(a, b):
    return [[x*y for x in ar for y in br] for ar in a for br in b]


def rotation(parameter, phase=G(1)):
    assert phase.norm2() == 1
    c = (1-parameter**2)/(1+parameter**2)
    s = 2*parameter/(1+parameter**2)
    return mat([[c, -phase.star()*s], [phase*s, c]]), c, s


e = mat([[0, 1], [0, 0]])
jw = kron(e, eye(2))
jc = kron(diag([1, -1]), e)
h = Q(255, 1456)  # A_3(12 log 2) * log 2, from the pinned coefficient.
gamma_c = Q(9, 4*4097)
width_weight = gamma_c*272


def energy_cells(roots, u, jump, t):
    """Directed source identity, not the author's mixed-trace implementation."""
    pullback = mul(mul(adj(u), jump), u)
    mass = sum(z**3 for z in roots)
    return Q(9, 4*(1+t**3))*sum(
        (t*x-y)**2*(t*x+y)*pullback[i][j].norm2()
        for i, x in enumerate(roots) for j, y in enumerate(roots)
    )/mass


def powers(roots, u):
    mass = sum(z**3 for z in roots)
    m1, m2, m3 = [conj(u, diag([z**k for z in roots])) for k in (1, 2, 3)]
    rho = [[z/mass for z in row] for row in m3]
    return mass, rho, m1, m2


def energy_trace(rho, m1, m2, mass, jump, t):
    affine = (t**3*trace(mul(rho, mul(jump, adj(jump))))
              + trace(mul(rho, mul(adj(jump), jump)))).real()
    m21 = trace(mul(mul(mul(m2, jump), m1), adj(jump))).real()/mass
    m12 = trace(mul(mul(mul(m1, jump), m2), adj(jump))).real()/mass
    return Q(9, 4*(1+t**3))*(affine-t**2*m21-t*m12)


def algebraic_deficit(roots, u, check_trace=False):
    """Delta minus its common spectral entropy/log-partition constant."""
    mass, rho, m1, m2 = powers(roots, u)
    ew = energy_cells(roots, u, jw, 2)
    ec = energy_cells(roots, u, jc, 16)
    if check_trace:
        assert ew == energy_trace(rho, m1, m2, mass, jw, 2)
        assert ec == energy_trace(rho, m1, m2, mass, jc, 16)
    w = (rho[0][0] + rho[1][1]).real()
    q = (rho[0][0] + rho[2][2]).real()
    return ew+ec+h*(3*(1-w)+12*(1-q))


def endpoint_frame(se, so):
    order = list(range(4))
    if se == 1:
        order[0], order[3] = order[3], order[0]
    if so == -1:
        order[1], order[2] = order[2], order[1]
    return mat([[int(j == order[i]) for j in range(4)] for i in range(4)])


@lru_cache(maxsize=None)
def endpoint_polynomial(roots, se, so):
    frame = endpoint_frame(se, so)
    os = [eye(2), mat([[0, -1], [1, 0]]), mat([[Q(4, 5), -Q(3, 5)],
                                                            [Q(3, 5), Q(4, 5)]])]
    f0, f1, fm = [algebraic_deficit(roots, mul(kron(eye(2), o), frame)) for o in os]
    v = Q(9, 25)
    quad = (fm-f0-v*(f1-f0))/(v*v-v)
    return (f0, f1-f0-quad, quad)


def evaluate(poly, v):
    a, b, c = poly
    return a+b*v+c*v*v


def interpolate(roots, x, y, v):
    return sum((1+se*x)*(1+so*y)*evaluate(endpoint_polynomial(roots, se, so), v)/4
               for se in (-1, 1) for so in (-1, 1))


def parity_frame(ue, uo, ze, zo):
    frame = eye(4)
    coordinates = []
    product = Q(1)
    for sites, parameter, phase in [((0, 3), ue, ze), ((1, 2), uo, zo)]:
        block, c, s = rotation(parameter, phase)
        for i, row in enumerate(sites):
            for j, col in enumerate(sites):
                frame[row][col] = block[i][j]
        coordinates.append(c*c-s*s)
        product *= 2*abs(c*s)
    return frame, -coordinates[0], coordinates[1], product


fixtures = [
    (Q(3, 40), Q(1), Q(1, 8), Q(2)),
    (Q(0), Q(1), Q(1, 8), Q(2)),  # rank three
    (Q(0), Q(1), Q(0), Q(2)),     # rank two
    (Q(0), Q(0), Q(0), Q(2)),     # rank one
    (Q(1), Q(3), Q(3), Q(2)),     # repeated odd block
    (Q(1), Q(2), Q(1), Q(1)),     # repeated even block
    (Q(0), Q(1), Q(1), Q(0)),     # zero scalar even block
    (Q(1), Q(1), Q(1), Q(1)),     # completely repeated
]
checks = 0
for roots in fixtures:
    for ue, uo, ze, zo in [
        (Q(1, 3), Q(2, 5), G(Q(3, 5), Q(4, 5)), G(Q(5, 13), Q(12, 13))),
        (Q(2, 3), Q(3, 7), G(0, 1), G(0, -1)),
        (Q(1, 3), Q(2, 5), G(Q(3, 5), Q(4, 5)), G(Q(3, 5), Q(4, 5))),
    ]:
        seed, x, y, sqrt_product = parity_frame(ue, uo, ze, zo)
        mass, _, m1, m2 = powers(roots, seed)
        phase_trace = trace(mul(mul(mul(m1, jc), m2), jc))/mass
        corner_formula = -(m1[0][3].star()*m2[1][2]
                           + m2[0][3].star()*m1[1][2])/mass
        assert phase_trace == corner_formula
        span = ((roots[3]-roots[0])*(roots[1]**2-roots[2]**2)
                + (roots[3]**2-roots[0]**2)*(roots[1]-roots[2]))
        abs_phase = span*sqrt_product/(4*mass)
        assert phase_trace.norm2() == abs_phase**2
        assert sqrt_product**2 == (1-x*x)*(1-y*y)
        for uc, zc in [(Q(0), G(1)), (Q(1), G(1)),
                       (Q(1, 2), G(Q(3, 5), Q(4, 5))),
                       (Q(1, 2), G(0, 1))]:
            o, c, s = rotation(uc, zc)
            u = mul(kron(eye(2), o), seed)
            assert mul(adj(u), u) == eye(4)
            v = s*s
            pulled = mul(mul(adj(o), e), o)
            a, b = pulled[0][1], pulled[1][0]
            cross = (a*b.star()*phase_trace).a
            actual = algebraic_deficit(roots, u, check_trace=True)
            baseline = interpolate(roots, x, y, v)
            assert actual == baseline-2*width_weight*cross
            exact_phase_min = baseline-2*width_weight*v*(1-v)*abs_phase
            assert actual >= exact_phase_min
            if ze == zo and zc == G(0, 1):
                assert actual == exact_phase_min
            checks += 1
print('PASS: exact complex cell/trace/bilinear/cross-term checks:', checks)
print('PASS: all ranks, repeated/scalar blocks and zero scalar block included')


@dataclass(frozen=True)
class I:
    lo: Q
    hi: Q

    def __add__(self, z):
        z = interval(z)
        return I(self.lo+z.lo, self.hi+z.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, z):
        return self + -interval(z)

    def __rsub__(self, z):
        return interval(z) + -self

    def __mul__(self, z):
        z = interval(z)
        vals = [a*b for a in (self.lo, self.hi) for b in (z.lo, z.hi)]
        return I(min(vals), max(vals))

    __rmul__ = __mul__

    def __truediv__(self, z):
        z = interval(z)
        assert z.lo*z.hi > 0
        return self*I(1/z.hi, 1/z.lo)


def interval(z):
    return z if isinstance(z, I) else I(Q(z), Q(z))


@lru_cache(maxsize=None)
def log_interval(z):
    assert z > 0
    if z < 1:
        return -log_interval(1/z)
    if z >= 2 and z != 2:
        k = z.numerator.bit_length()-z.denominator.bit_length()
        while z < 2**k:
            k -= 1
        return log_interval(z/2**k) + k*log_interval(Q(2))
    q = (z-1)/(z+1)
    term, partial, n = q, Q(0), 0
    while True:
        partial += 2*term/(2*n+1)
        term *= q*q
        n += 1
        remainder = 2*term/((2*n+1)*(1-q*q))
        if remainder <= Q(1, 10**75):
            return I(partial, partial+remainder)


def label(z):
    z = interval(z)
    with localcontext() as ctx:
        ctx.prec = 32
        ctx.rounding = ROUND_FLOOR
        lo = str(Decimal(z.lo.numerator)/Decimal(z.lo.denominator))
        ctx.rounding = ROUND_CEILING
        hi = str(Decimal(z.hi.numerator)/Decimal(z.hi.denominator))
    return '['+lo+', '+hi+']'


roots = fixtures[0]
mass = sum(z**3 for z in roots)
probabilities = [z**3/mass for z in roots]
entropy = sum((-z*log_interval(z) for z in probabilities if z), interval(0))
common = h*(entropy-log_interval(Q(9))-log_interval(Q(4097)))/log_interval(Q(2))
best = endpoint_polynomial(roots, -1, 1)
minimum = common+best[0]
assert Q(865, 10**8) < minimum.lo <= minimum.hi < Q(866, 10**8)
assert best[1] > 0 and best[2] > 0
assert (common+sum(best)).hi < Q(7, 50)
for signs in [(-1, -1), (1, 1), (1, -1)]:
    poly = endpoint_polynomial(roots, *signs)
    assert poly[2] > 0
    vertex = min(Q(1), max(Q(0), -poly[1]/(2*poly[2])))
    lower = common+evaluate(poly, vertex)
    assert lower.lo > Q(1, 4)
    # Entropy cancels: certify endpoint gaps independently of log intervals.
    difference = tuple(a-b for a, b in zip(poly, best))
    candidates = [Q(0), Q(1)]
    if difference[2] > 0:
        candidates.append(min(Q(1), max(Q(0), -difference[1]/(2*difference[2]))))
    gap = min(evaluate(difference, v) for v in candidates)
    assert gap > Q(11, 100)
    print('Endpoint', signs, 'linear =', poly[1], 'quadratic =', poly[2])
    print('  full endpoint minimum enclosure:', label(lower), 'at v =', vertex)
    print('  rational gap lower bound:', gap)

span = ((roots[3]-roots[0])*(roots[1]**2-roots[2]**2)
        + (roots[3]**2-roots[0]**2)*(roots[1]-roots[2]))
lmax = width_weight*span/(8*mass)
assert lmax < Q(3, 250)
assert Q(11, 100) > 4*lmax
print('Preferred endpoint linear =', best[1], 'quadratic =', best[2])
print('Preferred endpoint at v=1:', label(common+sum(best)))
print('L_max =', lmax, label(lmax))
print('Exact physical minimum enclosure:', label(minimum))
print('Physical diagonal minimizer:', ', '.join(map(str, probabilities)))
print('Mass =', mass, '; exact energy =',
      energy_cells(roots, eye(4), jw, 2)+energy_cells(roots, eye(4), jc, 16))
print('PASS: uniform endpoint-gap certificate, strict positive exact attained minimum')
