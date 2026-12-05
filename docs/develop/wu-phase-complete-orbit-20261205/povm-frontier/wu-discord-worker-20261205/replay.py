"""Standard-library exact replay for the physical Wu/discord fixture.

All sign certificates use rational intervals, rational matrix arithmetic,
integer root isolation and an atanh series with an explicit positive tail.
The optional JSON decimals are outward-rounded labels, never proof inputs.
Run: python3 -B replay.py
"""

from dataclasses import dataclass
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Q
from functools import lru_cache
import json
from pathlib import Path


@dataclass(frozen=True)
class Iv:
    lo: Q
    hi: Q

    def __init__(self, lo, hi=None):
        object.__setattr__(self, 'lo', Q(lo))
        object.__setattr__(self, 'hi', Q(lo if hi is None else hi))
        assert self.lo <= self.hi

    def __add__(self, other):
        other = iv(other)
        return Iv(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -iv(other)

    def __rsub__(self, other):
        return iv(other) + -self

    def __mul__(self, other):
        other = iv(other)
        products = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Iv(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = iv(other)
        assert not other.lo <= 0 <= other.hi
        return self * Iv(1/other.hi, 1/other.lo)

    def __rtruediv__(self, other):
        return iv(other) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        result = Iv(1)
        for _ in range(n):
            result = result * self
        return result


def iv(x):
    return x if isinstance(x, Iv) else Iv(x)


@lru_cache(maxsize=None)
def log12(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    z2 = z*z
    term, total = z, Q(0)
    n = 64
    for k in range(n):
        total += term/(2*k+1)
        term *= z2
    tail = 2*term/((2*n+1)*(1-z2))
    return Iv(2*total, 2*total+tail)


@lru_cache(maxsize=None)
def logq(x):
    assert x > 0
    if x < 1:
        return -logq(1/x)
    k = max(0, x.numerator.bit_length()-x.denominator.bit_length())
    while x / 2**k < 1:
        k -= 1
    while x / 2**k > 2:
        k += 1
    return log12(x / 2**k) + k*log12(Q(2))


def log(x):
    x = iv(x)
    return Iv(logq(x.lo).lo, logq(x.hi).hi)


def introot(n, k):
    assert n >= 0
    lo, hi = 0, 1 << ((n.bit_length()+k-1)//k)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    if hi**k <= n:
        lo = hi
    assert lo**k <= n < (lo+1)**k
    return lo


@lru_cache(maxsize=None)
def rootq(x, k):
    assert x >= 0
    scale = 10**55
    n = introot(x.numerator*scale**k//x.denominator, k)
    assert Q(n, scale)**k <= x < Q(n+1, scale)**k
    return Iv(Q(n, scale), Q(n+1, scale))


def root(x, k):
    x = iv(x)
    return Iv(rootq(x.lo, k).lo, rootq(x.hi, k).hi)


def entterm(x):
    x = iv(x)
    if x.lo == x.hi == 0:
        return Iv(0)
    return -x*log(x)


def binary(x):
    return entterm(x) + entterm(1-iv(x))


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def diag(v):
    return [[v[i] if i == j else Q(0) for j in range(len(v))] for i in range(len(v))]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def transpose(a):
    return [list(x) for x in zip(*a)]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def madd(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(a, t):
    return [[x*t for x in row] for row in a]


def kron(a, b):
    return [[x*y for x in ra for y in rb] for ra in a for rb in b]


def conjugate(u, a):
    return mm(mm(u, a), transpose(u))


def rotation(t):
    c, h = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    return [[c, -h], [h, c]]


def cold_trace(a):
    return [[sum(a[2*i+k][2*j+k] for k in range(2)) for j in range(2)] for i in range(2)]


def warm_trace(a):
    return [[sum(a[2*k+i][2*k+j] for k in range(2)) for j in range(2)] for i in range(2)]


def exact_energy(rho, x1, x2, total, t, jump):
    jt = transpose(jump)
    affine = tr(mm(rho, madd(scale(mm(jump, jt), t**3), mm(jt, jump))))
    m1 = tr(mm(mm(mm(x2, jump), x1), jt))/total
    m2 = tr(mm(mm(mm(x1, jump), x2), jt))/total
    return Q(9, 4*(1+t**3))*(affine-t*t*m1-t*m2)


def diagonal_warm(x, y):
    a, b = rootq(x, 3), rootq(y, 3)
    return (8*x+y-4*a*a*b-2*a*b*b)/4


def cold_qubit(s, q, v):
    a, b = rootq(s, 3), rootq(1-s, 3)
    m1 = (a*a*(1-v)+b*b*v)*(a*v+b*(1-v))
    m2 = (a*(1-v)+b*v)*(a*a*v+b*b*(1-v))
    return Q(9, 4*4097)*(1+4095*q-256*m1-16*m2)


def labels(x):
    x = iv(x)
    with localcontext() as ctx:
        ctx.prec = 20
        ctx.rounding = ROUND_FLOOR
        low = str(Decimal(x.lo.numerator)/Decimal(x.lo.denominator))
        ctx.rounding = ROUND_CEILING
        high = str(Decimal(x.hi.numerator)/Decimal(x.hi.denominator))
    return {'lo': low, 'hi': high}


def main():
    roots = [Q(3, 40), Q(1), Q(1, 8), Q(2)]
    total = sum(x**3 for x in roots)
    masses = [x**3/total for x in roots]
    t = Q(1, 100)
    rot = rotation(t)
    r = eye(4)
    for i, a in enumerate([0, 3]):
        for j, b in enumerate([0, 3]):
            r[a][b] = rot[i][j]
    # O=[[437,84],[-84,437]]/445, low-cold line first.
    o = transpose(rotation(Q(2, 21)))
    u = mm(kron(eye(2), o), r)
    assert mm(transpose(u), u) == eye(4)
    rho0 = conjugate(r, diag(masses))
    rho = conjugate(u, diag(masses))
    x1, x2 = (conjugate(u, diag([x**k for x in roots])) for k in [1, 2])
    assert scale(mm(mm(x1, x1), x1), 1/total) == rho
    assert tr(rho) == 1
    assert all(x > 0 for x in masses)
    sigma, tau = warm_trace(rho), cold_trace(rho)
    s = rho0[0][0]+rho0[2][2]
    w = rho0[0][0]+rho0[1][1]
    v = o[0][1]**2
    q = sigma[0][0]
    ell = masses[0]+masses[2]
    z = s-ell
    off = rho0[0][3]
    assert sigma == conjugate(o, diag([s, 1-s]))
    assert tau == diag([w, 1-w])
    assert q == s+(1-2*s)*v
    assert z == (masses[3]-masses[0])*rot[0][1]**2
    assert 0 < s < Q(9, 1000)
    assert Q(1, 10240) < q < Q(2724999, 50000000)
    assert Q(49, 25) < roots[3] < Q(51, 25)
    assert Q(7, 100) < roots[2] < Q(1, 5)
    assert Q(4, 25) < roots[0]/roots[2] < Q(41, 50)
    assert masses[0] > Q(1, 7000000)
    assert Q(1, 14) < w < Q(4, 25)
    assert q-s > Q(1, 400)
    assert z < Q(3, 400)
    assert z > Q(1, 15000)  # Outside the uniform Ky Fan strips.
    assert z > (q-Q(1, 4097))**2/100  # Outside the parabolic strip.
    assert s > Q(1, 8*4096) and s > (3*q/4)**3

    e = [[Q(0), Q(1)], [Q(0), Q(0)]]
    jw, jc = kron(e, eye(2)), kron(diag([Q(1), Q(-1)]), e)
    ew = exact_energy(rho, x1, x2, total, 2, jw)
    ec = exact_energy(rho, x1, x2, total, 16, jc)
    assert 0 < ew < Q(9477, 1136000)
    alpha = Q(255, 1456)/logq(Q(2))
    aw = Q(9, 28)/logq(Q(2))
    theta = Q(71, 156)
    kappa = aw-alpha
    assert theta == 1-Q(255, 1456)/Q(9, 28)
    sr = sum((entterm(x) for x in masses), Iv(0))
    field_w = w*logq(Q(9))+(1-w)*logq(Q(9, 8))
    field_c = q*logq(Q(4097))+(1-q)*logq(Q(4097, 4096))
    h_s = binary(s)
    delta_c = cold_qubit(s, q, v)-alpha*(field_c-h_s)
    conditional_h = field_w+h_s-sr

    # Actual cold-eigenbasis conditionals, not joint spectral surrogates.
    entropy_eig = s*binary(rho0[0][0]/s)+(1-s)*binary(rho0[1][1]/(1-s))
    energy_eig = diagonal_warm(rho0[0][0], rho0[2][2])+diagonal_warm(rho0[1][1], rho0[3][3])
    pinch_cost = h_s-sr+entropy_eig
    old_actual = delta_c+energy_eig-alpha*(field_w-entropy_eig)-alpha*pinch_cost
    old_coefficient = delta_c+theta*ew-alpha*pinch_cost

    # The two physical effects are O (I +/- X) O^T / 2.
    effects0 = [[[Q(1, 2), Q(sign, 2)], [Q(sign, 2), Q(1, 2)]] for sign in [1, -1]]
    effects = [conjugate(o, m) for m in effects0]
    assert madd(*effects) == eye(2)
    for sign, effect in zip([1, -1], effects):
        assert mm(effect, effect) == effect and tr(effect) == 1
        unnormalized = [[sum(rho[2*a+i][2*b+j]*effect[j][i] for i in range(2) for j in range(2)) for b in range(2)] for a in range(2)]
        assert tr(unnormalized) == Q(1, 2)
        assert scale(unnormalized, 2) == [[w, sign*off], [sign*off, 1-w]]
    discr = (1-2*w)**2+4*off*off
    assert 0 < discr < 1
    low_cond = (1-rootq(discr, 2))/2
    entropy_m = binary(low_cond)
    discord_m = h_s-sr+entropy_m
    classical_relative_m = field_w-entropy_m
    assert (conditional_h-classical_relative_m-discord_m).lo <= 0 <= (conditional_h-classical_relative_m-discord_m).hi
    new_cut = delta_c+theta*ew-alpha*discord_m
    delta = ew+ec-alpha*(field_w+field_c-sr)
    warm_aw_shortcut = ew-aw*conditional_h
    warm_alpha_shortcut = ew-alpha*conditional_h

    # These are the final exact sign certificates, proved without floats.
    assert new_cut.lo > Q(1, 50000)
    assert old_actual.hi < -Q(1, 7000)
    assert old_coefficient.hi < -Q(1, 16000)
    assert (pinch_cost-discord_m).lo > Q(1, 3000)
    assert warm_aw_shortcut.hi < -Q(1, 1200)
    assert warm_alpha_shortcut.hi < -Q(1, 10000)
    assert delta.lo > Q(79, 100000) and delta.hi < Q(81, 100000)
    assert (delta-new_cut).lo > 0
    assert delta_c.lo > Q(337, 10**6)
    assert ew > Q(778, 10**6)
    assert discord_m.hi < Q(2656, 10**6)
    assert alpha.hi < Q(253, 1000)
    sector_margin = Q(337, 10**6)+theta*Q(778, 10**6)-Q(253, 1000)*Q(2656, 10**6)
    assert sector_margin == Q(186437, 9750000000) > Q(1, 60000)

    # A nearby second fixture: the explicit transverse cut need not certify.
    # Same spectrum and interaction, O is instead the rotation at 1/11.
    # No optimal-discord failure is claimed from this negative chosen-M cut.
    o2 = transpose(rotation(Q(1, 11)))
    v2 = o2[0][1]**2
    q2 = s+(1-2*s)*v2
    field_c2 = q2*logq(Q(4097))+(1-q2)*logq(Q(4097, 4096))
    dc2 = cold_qubit(s, q2, v2)-alpha*(field_c2-h_s)
    cut2 = dc2+theta*ew-alpha*discord_m
    assert cut2.hi < -Q(1, 100000)

    quantities = dict(q=q, s=s, L=ell, z=z, w=w, lambda_min=masses[0],
                      E_w=ew, E_c=ec, delta_c=delta_c, conditional_H=conditional_h,
                      K_eigenbasis=pinch_cost, d_transverse=discord_m,
                      conditional_entropy_eigenbasis=entropy_eig,
                      conditional_entropy_transverse=entropy_m,
                      old_actual_cut=old_actual, old_coefficient_cut=old_coefficient,
                      new_transverse_cut=new_cut, actual_signed_deficit=delta,
                      E_w_minus_A_w_H=warm_aw_shortcut,
                      E_w_minus_alpha_H=warm_alpha_shortcut,
                      second_fixture_q=q2, second_fixture_transverse_cut=cut2)
    result = {'status': 'PASS', 'arithmetic': 'rational outward intervals; no floating-point proof inputs',
              'theory_pin': 'e8b6a13f30565ab3808f57664a5ca8c1f51775ab',
              'fixture': {'roots_base_order': [str(x) for x in roots],
                          'rotation_t': str(t), 'physical_cold_O': [[str(x) for x in row] for row in o],
                          'rho': [[str(x) for x in row] for row in rho],
                          'effects': [[[str(x) for x in row] for row in m] for m in effects]},
              'quantities': {k: labels(v) for k, v in quantities.items()},
              'strict_certificates': {'new_cut_gt': '1/50000', 'old_actual_cut_lt': '-1/7000',
                                      'old_coefficient_cut_lt': '-1/16000',
                                      'K_minus_d_gt': '1/3000', 'Ew_minus_Aw_H_lt': '-1/1200',
                                      'Ew_minus_alpha_H_lt': '-1/10000',
                                      'sector_margin_gt': '1/60000',
                                      'actual_deficit_range': ['79/100000', '81/100000']},
              'qualifications': ['Chosen rank-one projective measurement; no claim it is globally optimal.',
                                 'The second negative cut does not prove failure of the optimized cut.',
                                 'Continuum channel/discord/KW results are proved in proof.txt.']}
    Path(__file__).with_name('replay-output.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'quantities': result['quantities'],
                      'strict_certificates': result['strict_certificates']}, indent=2))


if __name__ == '__main__':
    main()
