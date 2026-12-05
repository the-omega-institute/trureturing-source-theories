"""Independent rational replay; writes only its explicit output beside this file.

The signed energies use the factored directed cells, not the supplied
matrix-trace or cold-qubit shortcuts. Floating point is used only for labels.
The universal arguments and the asymptotic proof are in audit.txt.
"""
from fractions import Fraction as Q
from functools import lru_cache
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from pathlib import Path
import hashlib
import json


class Interval:
    def __init__(self, lower, upper=None):
        self.lower = Q(lower)
        self.upper = Q(lower if upper is None else upper)
        assert self.lower <= self.upper

    def __add__(self, other):
        other = box(other)
        return Interval(self.lower + other.lower, self.upper + other.upper)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.upper, -self.lower)

    def __sub__(self, other):
        return self + -box(other)

    def __rsub__(self, other):
        return box(other) + -self

    def __mul__(self, other):
        other = box(other)
        values = [a*b for a in (self.lower, self.upper)
                  for b in (other.lower, other.upper)]
        return Interval(min(values), max(values))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = box(other)
        assert other.lower * other.upper > 0
        return self * Interval(1/other.upper, 1/other.lower)

    def __rtruediv__(self, other):
        return box(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = Interval(1)
        for _ in range(n):
            out = out * self
        return out


def box(value):
    return value if isinstance(value, Interval) else Interval(value)


@lru_cache(None)
def ln_exact(value):
    value = Q(value)
    assert value > 0
    if value < 1:
        return -ln_exact(1/value)
    shifts = 0
    while value > 2:
        shifts += 1
        value /= 2
    z = (value-1)/(value+1)
    total, term, n = Q(0), z, 0
    while True:
        total += 2*term/(2*n+1)
        n += 1
        term *= z*z
        remainder = 2*term/((2*n+1)*(1-z*z))
        if remainder < Q(1, 10**65):
            result = Interval(total, total+remainder)
            break
    return result + shifts*ln_exact(Q(2)) if shifts else result


def ln(value):
    value = box(value)
    return Interval(ln_exact(value.lower).lower, ln_exact(value.upper).upper)


@lru_cache(None)
def root_exact(value, degree):
    value = Q(value)
    assert value >= 0
    scale = 10**70
    lo, hi = 0, scale
    while Q(hi, scale)**degree <= value:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if Q(mid, scale)**degree <= value:
            lo = mid
        else:
            hi = mid
    assert Q(lo, scale)**degree <= value <= Q(hi, scale)**degree
    return Interval(Q(lo, scale), Q(hi, scale))


def root(value, degree):
    value = box(value)
    return Interval(root_exact(value.lower, degree).lower,
                    root_exact(value.upper, degree).upper)


def entropy_term(value):
    value = box(value)
    if value.lower == value.upper == 0:
        return Interval(0)
    return -value*ln(value)


def h(value):
    return entropy_term(value)+entropy_term(1-box(value))


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def multiply(left, right):
    return [[sum(a*b for a, b in zip(row, col))
             for col in zip(*right)] for row in left]


def tensor(left, right):
    return [[a*b for a in r1 for b in r2] for r1 in left for r2 in right]


def identity(size):
    return [[Q(i == j) for j in range(size)] for i in range(size)]


def pulled_jump(frame, jump):
    return multiply(multiply(transpose(frame), jump), frame)


def directed_cubic(roots, frame, jump, t, normalizer=1):
    cells = pulled_jump(frame, jump)
    # Exact positive cell identity at p=3, with lowering target first.
    return Q(9, 4*(1+t**3))/normalizer * sum(
        (t*roots[i]-roots[j])**2 * (t*roots[i]+roots[j]) * cells[i][j]**2
        for i in range(len(roots)) for j in range(len(roots)))


def labels(value):
    value = box(value)
    out = {}
    for name, endpoint, rounding in [('lower', value.lower, ROUND_FLOOR),
                                      ('upper', value.upper, ROUND_CEILING)]:
        with localcontext() as context:
            context.prec = 25
            context.rounding = rounding
            out[name] = str(Decimal(endpoint.numerator)/Decimal(endpoint.denominator))
    return out


def main():
    roots = [Q(3, 40), Q(1), Q(1, 8), Q(2)]
    total = sum(r**3 for r in roots)
    masses = [r**3/total for r in roots]
    co, si = Q(9999, 10001), Q(200, 10001)
    rotation = identity(4)
    rotation[0][0] = rotation[3][3] = co
    rotation[0][3], rotation[3][0] = -si, si
    a, b, c, d = (co**2*masses[0]+si**2*masses[3], masses[1], masses[2],
                  si**2*masses[0]+co**2*masses[3])
    k = co*si*(masses[0]-masses[3])
    s, warm_zero = a+c, a+b
    assert sum((a, b, c, d)) == 1 and a*d-k*k > 0
    A = 2*b/(1-s)-1
    B = 2*a/s-1-A
    K = 4*k*k/(s*(1-s))
    quad, linear = B*B-K, 2*A*B+K
    vertex = A*A-linear*linear/(4*quad)
    assert -Q(89, 100) < quad < -Q(88, 100)
    assert Q(64, 100) < vertex < Q(65, 100)
    assert (A+B*s)**2+K*s*(1-s) == (2*warm_zero-1)**2+4*k*k
    # Nontrivial three-atom posterior distribution and its exact inverse POVM.
    atoms = [(1-2*s, Q(0)), (3*s/2, Q(1, 3)), (s/2, Q(1))]
    sum_w = sum_wz = Q(0)
    for probability, posterior in atoms:
        denominator = s*(1-posterior)+posterior*(1-s)
        z = (posterior-s)/denominator
        p = 1+(2*s-1)*z
        w = probability/p
        assert posterior == s*(1+z)/p and -1 <= z <= 1
        sum_w += w
        sum_wz += w*z
    assert sum_w == 1 and sum_wz == 0
    e, parity = [[Q(0), Q(1)], [Q(0), Q(0)]], [[Q(1), Q(0)], [Q(0), Q(-1)]]
    joint_entropy = sum((entropy_term(x) for x in masses), Interval(0))
    warm_field = warm_zero*ln_exact(9)+(1-warm_zero)*ln_exact(Q(9, 8))
    alpha, aw = Q(255, 1456)/ln_exact(2), Q(9, 28)/ln_exact(2)
    warm_roots = [root_exact(warm_zero, 3), root_exact(1-warm_zero, 3)]
    ew1 = directed_cubic(warm_roots, identity(2), e, 2)
    slack = ew1-aw*(warm_field-h(warm_zero))
    best_conditional = h((1-root_exact((2*warm_zero-1)**2+4*k*k, 2))/2)
    loss = h(s)-joint_entropy+best_conditional
    H = warm_field+h(s)-joint_entropy
    states = []
    for co2, si2 in [(Q(437, 445), Q(84, 445)), (Q(60, 61), Q(11, 61))]:
        cold_frame = [[co2, si2], [-si2, co2]]
        frame = multiply(tensor(identity(2), cold_frame), rotation)
        assert multiply(transpose(frame), frame) == identity(4)
        ew = directed_cubic(roots, frame, tensor(e, identity(2)), 2, total)
        ec = directed_cubic(roots, frame, tensor(parity, e), 16, total)
        cold_energy = directed_cubic([root_exact(s, 3), root_exact(1-s, 3)],
                                    cold_frame, e, 16)
        q = s+(1-2*s)*si2**2
        cold_field = q*ln_exact(4097)+(1-q)*ln_exact(Q(4097, 4096))
        dc = cold_energy-alpha*(cold_field-h(s))
        simple = dc+Q(71, 156)*ew-alpha*loss
        upper = dc+ew-alpha*H
        one = upper-Q(85, 156)*slack
        actual = ew+ec-alpha*(warm_field+cold_field-joint_entropy)
        assert actual.lower > upper.upper
        states.append(dict(E_w=labels(ew), E_c_signed=labels(ec), delta_c=labels(dc),
                           simplified_optimum=labels(simple), full_one_effect=labels(one),
                           full_upper=labels(upper), actual_signed_deficit=labels(actual)))
    assert Q(states[0]['simplified_optimum']['lower']) > Q(1, 50000)
    assert Q(states[1]['simplified_optimum']['upper']) < -Q(1, 100000)
    assert Q(states[1]['full_one_effect']['lower']) > Q(198, 10**6)
    assert Q(states[1]['full_upper']['upper']) < Q(199, 10**6)

    # Exact counterexample to Shi v1's literal printed scalar criterion.
    # Both coherences are positive and both 2x2 blocks are positive definite.
    ca = cd = Q(2, 5)
    cb = cc = Q(1, 10)
    ck, cl = Q(4, 25), Q(1, 1000)
    assert ca*cd > ck**2 and cb*cc > cl**2
    assert ck+cl > abs(ca*cd-cb*cc)
    vertical_radius = ca-cb-cc+cd
    horizontal_radius = 2*(ck+cl)
    assert vertical_radius > horizontal_radius > 0

    # Collapse: an exact rational member with equal warm weights.
    # There X is a single matrix unit, so the two transverse Gram entries
    # are 2*x^2 and K_z=diag(-z,z); no floating eigenvalue routine is needed.
    fam_a = fam_b = Q(1, 2)
    u, eps = Q(1, 100), Q(1, 10**6)
    fam_s = eps+(fam_b-eps)*u
    tau0 = fam_a+(fam_b-eps)*u
    x2 = (fam_b-eps)**2*u*(1-u)
    # The rare block warm-zero mass follows directly from the rotated product.
    rare_zero = fam_a*eps*(1-u)+fam_b*(1-eps)*u
    kz0 = 2*(fam_s*tau0-rare_zero)
    transverse_eigen = 2*x2
    longitudinal_eigen = 2*kz0**2/(4*fam_s*(1-fam_s))
    kappa = max(transverse_eigen, longitudinal_eigen)
    trace_bound = 4*x2+2*kz0**2/(4*fam_s*(1-fam_s))
    assert kappa <= trace_bound <= 6*fam_s
    for z in [Q(-3, 5), Q(0), Q(5, 13), Q(1)]:
        gn = 2*x2*(1-z*z)+2*kz0*kz0*z*z
        bloch_dot = (1-2*fam_s)*z
        projective_variance = gn/(1-bloch_dot*bloch_dot)
        assert projective_variance <= kappa
    assert 2*x2 == kappa  # Equatorial projectors realize this exact maximum.

    # A different faithful state tests a genuinely tilted optimizing axis.
    # Warm blocks have mass 1/2 and normalized cold Bloch vectors
    # (3/25,0,31/50) and (-3/25,0,19/50). Their average is (0,0,1/2).
    # K_x=K_z=diag(3/50,-3/50), so G has nonzero xz entries.
    for bx, bz in [(Q(3, 25), Q(31, 50)), (-Q(3, 25), Q(19, 50))]:
        assert bx*bx+bz*bz < 1
    vx = vz = Q(3, 50)
    tilted_kappa = 2*(vx*vx+vz*vz/Q(3, 4))
    nx, nz = Q(3, 5), Q(4, 5)
    assert nx*nx+nz*nz == 1
    assert 2*(vx*nx+vz*nz)**2/(1-(nz/2)**2) == tilted_kappa == Q(21, 1250)

    # a=b coefficient: derivative of entropy in squared Bloch radius at zero.
    assert Q(1, 2) == 2*fam_a*fam_b
    # Unequal coefficient identity after differentiating the exact rank-two J.
    aa, bb = Q(1, 3), Q(2, 3)
    assert bb+aa*bb/(bb-aa) == bb*bb/(bb-aa)
    asymptotic_checks = []
    for aa, bb in [(Q(1, 3), Q(2, 3)), (Q(1, 2), Q(1, 2))]:
        coefficient = bb*bb/(bb-aa)*ln_exact(bb/aa) if bb != aa else Interval(Q(1, 2))
        for small_u in [Q(1, 10**4), Q(1, 10**8)]:
            j0 = h(aa+bb*small_u)-h((1-root_exact((bb-aa)**2+4*aa*bb*small_u, 2))/2)
            error = j0/small_u-coefficient
            assert -3*small_u < error.lower <= error.upper < 3*small_u
            asymptotic_checks.append(dict(a=str(aa), b=str(bb), u=str(small_u),
                                          coefficient=labels(coefficient), J0_over_u=labels(j0/small_u)))
    report = dict(status='PASS', proof_arithmetic='rational outward intervals',
                  source_code_reuse='none; directed factored spectral cells',
                  quadratic=labels(quad), vertex=labels(vertex),
                  conditional_entropy=labels(best_conditional), optimized_loss=labels(loss),
                  warm_slack=labels(slack), states=states,
                  shi_v1_counterexample=dict(diagonal=list(map(str, [ca, cb, cc, cd])),
                                             corners=list(map(str, [ck, cl])),
                                             vertical_radius=str(vertical_radius),
                                             horizontal_radius=str(horizontal_radius)),
                  collapse_exact_member=dict(u=str(u), epsilon=str(eps), s=str(fam_s),
                                             kappa=str(kappa), trace_bound=str(trace_bound)),
                  tilted_variation_check=dict(axis=[str(nx), '0', str(nz)],
                                              exact_kappa=str(tilted_kappa)),
                  coefficient_checks=asymptotic_checks,
                  limitations=['Finite replay supplements the universal proofs in audit.txt.',
                               'No exact maximizing POVM for the full energy-retaining bound is claimed.'])
    out = Path(__file__).with_name('independent-replay-output.json')
    out.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
