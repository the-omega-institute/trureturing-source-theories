"""Exact continuum certificate for a two-parameter Wu compression rectangle.

Python 3.9+, standard library only. Run: python3 -B rectangle_replay.py
No floating-point sign decisions, network, subprocesses, or file writes.
Theory §463 gives the analytic interpolation proof. Gaussian rational and Sturm
ideas reuse Theory section 460; this implementation is self-contained.
"""
from fractions import Fraction as Q
from math import gcd, isqrt, lcm
from pathlib import Path
import hashlib
import json
import sys

S = 10**45
BITS = 105
NLOG = 60


def ceildiv(a, b):
    return -((-a)//b)


class I:
    __slots__ = ('lo', 'hi')

    def __init__(self, a=0, b=None, raw=False):
        if raw:
            self.lo, self.hi = a, b
        else:
            a, b = Q(a), Q(a if b is None else b)
            self.lo = a.numerator*S//a.denominator
            self.hi = ceildiv(b.numerator*S, b.denominator)
        assert self.lo <= self.hi

    @staticmethod
    def lift(x):
        return x if isinstance(x, I) else I(x)

    def __add__(self, x):
        x = I.lift(x)
        return I(self.lo+x.lo, self.hi+x.hi, raw=True)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo, raw=True)

    def __sub__(self, x):
        return self+-I.lift(x)

    def __rsub__(self, x):
        return I.lift(x)+-self

    def __mul__(self, x):
        x = I.lift(x)
        ps = [self.lo*x.lo, self.lo*x.hi, self.hi*x.lo, self.hi*x.hi]
        return I(min(ps)//S, ceildiv(max(ps), S), raw=True)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = I.lift(x)
        assert x.lo > 0 or x.hi < 0
        inv = I(S*S//x.hi, ceildiv(S*S, x.lo), raw=True)
        return self*inv

    def __rtruediv__(self, x):
        return I.lift(x)/self

    def sqrt(self):
        assert self.lo >= 0
        a, b = isqrt(self.lo*S), isqrt(self.hi*S)
        return I(a, b+(b*b < self.hi*S), raw=True)

    def log(self):
        assert self.lo > 0
        return I(logq(Q(self.lo, S)).lo, logq(Q(self.hi, S)).hi, raw=True)

    def coarse(self, d=10**12):
        return [str(Q(self.lo*d//S, d)), str(Q(ceildiv(self.hi*d, S), d))]


def logunit(y):
    assert 1 <= y <= 2
    z = I((y-1)/(y+1))
    zz, power, out = z*z, z, I(0)
    for j in range(NLOG):
        out = out+2*power/(2*j+1)
        power = power*zz
    # Exact analytic tail: |z| <= 1/3, all terms are nonnegative.
    tail = Q(2, 3**(2*NLOG+1)*(2*NLOG+1))*Q(9, 8)
    return I(out.lo, out.hi+ceildiv(tail.numerator*S, tail.denominator), raw=True)


LN2 = logunit(Q(2))


def logq(x):
    assert x > 0
    n = 0
    while x >= 2:
        x /= 2
        n += 1
    while x < 1:
        x *= 2
        n -= 1
    return logunit(x)+n*LN2


def z(a=0, b=0):
    return Q(a), Q(b)


def za(a, b):
    return a[0]+b[0], a[1]+b[1]


def zm(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def zs(a, q):
    return a[0]*q, a[1]*q


def zd(a):
    return a[0], -a[1]


def sumz(xs):
    a = z()
    for x in xs:
        a = za(a, x)
    return a


def mm(A, B):
    return [[sumz(zm(A[i][k], B[k][j]) for k in range(4))
             for j in range(4)] for i in range(4)]


def tr(A):
    a = sumz(A[i][i] for i in range(4))
    assert a[1] == 0
    return a[0]


def dag(A):
    return [[zd(A[j][i]) for j in range(4)] for i in range(4)]


def char(A):
    P, ts = A, []
    for i in range(4):
        ts.append(tr(P))
        if i < 3:
            P = mm(P, A)
    e = [Q(1)]
    for k in range(1, 5):
        e.append(sum((-1)**(j-1)*e[k-j]*ts[j-1] for j in range(1, k+1))/k)
    return [e[4], -e[3], e[2], -e[1], Q(1)]


def primitive(p):
    while len(p) > 1 and not p[-1]:
        p.pop()
    d = lcm(*(v.denominator for v in p))
    ns, g = [int(v*d) for v in p], 0
    for n in ns:
        g = gcd(g, abs(n))
    return [Q(n//g) for n in ns] if g else [Q(0)]


def rem(p, q):
    p = p[:]
    while len(p) >= len(q) and p != [0]:
        a, k = p[-1]/q[-1], len(p)-len(q)
        for j in range(len(q)):
            p[k+j] -= a*q[j]
        while len(p) > 1 and not p[-1]:
            p.pop()
    return p


def peval(p, x):
    a = Q(0)
    for c in p[::-1]:
        a = a*x+c
    return a


def roots(A):
    p = char(A)
    seq = [primitive(p[:]), primitive([j*p[j] for j in range(1, 5)])]
    while len(seq[-1]) > 1:
        r = primitive([-x for x in rem(seq[-2], seq[-1])])
        assert r != [0]
        seq.append(r)

    def v(x):
        signs = [1 if a > 0 else -1 for a in (peval(s, x) for s in seq) if a]
        return sum(a != b for a, b in zip(signs, signs[1:]))

    def count(a, b):
        return v(a)-v(b)

    assert peval(p, Q(1, 3)) and peval(p, Q(33))
    assert count(Q(1, 3), Q(33)) == 4
    stack, out, nodes = [(Q(1, 3), Q(33), 4)], [], 0
    while stack:
        a, b, n = stack.pop()
        nodes += 1
        assert nodes < 1000
        if not n:
            continue
        if n == 1:
            for _ in range(BITS):
                m = (a+b)/2
                assert peval(p, m)
                if count(a, m):
                    b = m
                else:
                    a = m
            assert count(a, b) == 1 and b-a < Q(33, 2**BITS)
            out.append((a, b))
        else:
            m = (a+b)/2
            assert peval(p, m)
            k = count(a, m)
            stack.extend([(a, m, k), (m, b, n-k)])
    out.sort()
    assert len(out) == 4 and all(out[i][1] < out[i+1][0] for i in range(3))
    return out


A0, B0, C0 = Q(184801, 160801), Q(2548816, 160801), Q(239400, 160801)
assert A0+B0 == 17 and A0*B0-C0*C0 == 16
ALPHA = I(Q(255, 1456))/LN2
GAMMA = Q(9, 16388)


def root(t, ell):
    return [[z(A0), z(), z(0, C0), z(t)],
            [z(), z(ell*A0), z(0, t/2), z(0, -ell*C0)],
            [z(0, -C0), z(0, -t/2), z(B0), z()],
            [z(t), z(0, ell*C0), z(), z(ell*B0)]]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def bloch(R, i):
    return R[i][i+1][0], -R[i][i+1][1], (R[i][i][0]-R[i+1][i+1][0])/2


def bt(R, i):
    return R[i][i][0]+R[i+1][i+1][0]


def block_eigen(R, i):
    r = I(dot(bloch(R, i), bloch(R, i))).sqrt()
    return [I(bt(R, i)/2)-r, I(bt(R, i)/2)+r]


def xlog(x):
    return x*x.log()


def certificate(t, ell, fixture=False):
    R = root(t, ell)
    R2, R3 = mm(R, R), None
    R3 = mm(R2, R)
    T, Q0 = tr(R3), bt(R3, 0)
    B, q = T-Q0, Q0/T
    rs = roots(R)
    rr = [I(a, b) for a, b in rs]
    pp = block_eigen(R3, 0)+block_eigen(R3, 2)
    # Raw TRUE pinching entropy. Normalization terms cancel exactly.
    Hraw = 3*sum((r*r*r*r.log() for r in rr), I(0))-sum((xlog(p) for p in pp), I(0))
    kraw = Q0*I(4097*q).log()+B*I(Q(4097, 4096)*(1-q)).log()
    a, aa, b, bb = bloch(R, 0), bloch(R2, 0), bloch(R, 2), bloch(R2, 2)
    ca = dot(a, a)*dot(aa, aa)-dot(a, aa)**2
    cb = dot(b, b)*dot(bb, bb)-dot(b, bb)**2
    assert ca > 0 and cb > 0
    N = 256**2*dot(aa, aa)*dot(b, b)+16**2*dot(a, a)*dot(bb, bb)+8192*dot(a, aa)*dot(b, bb)
    scalar = 128*bt(R2, 0)*bt(R, 2)+8*bt(R, 0)*bt(R2, 2)
    joint = scalar+2*(I(N)+8192*I(ca*cb).sqrt()).sqrt()
    f = GAMMA*(4096*Q0+B-joint)-ALPHA*(kraw+Hraw)
    h = f-T/100000
    out = {'t': str(t), 'ell': str(ell), 'T': str(T), 'q': str(q),
           'f_star_raw': f.coarse(), 'h_star_raw': h.coarse(),
           'F_star': (f/T).coarse()}
    if fixture:
        out.update({'root_intervals': [[str(a), str(b)] for a, b in rs],
                    'pinch_raw_eigenvalues': [p.coarse() for p in pp],
                    'gram_determinants': [str(ca), str(cb)],
                    'H_true': (Hraw/T).coarse(), 'k_cold': (kraw/T).coarse(),
                    'joint_trace_max': (joint/T).coarse()})
        out['physical_fixture'] = physical(R, R2, R3, T, rr, pp)
    return h.lo, out


def raw_energy(R, R2, R3, J, t):
    Js = dag(J)
    field = sum(R3[i][i][0]*(t**3 if i in [j for j in range(4) if any(J[j][k] != z() for k in range(4))] else 1) for i in range(4))
    return Q(9, 4*(1+t**3))*(field-t*t*tr(mm(mm(mm(R2, J), R), Js))-t*tr(mm(mm(mm(R, J), R2), Js)))


def physical(R, R2, R3, T, rr, pp):
    Jc = [[z(int((i, j) in [(0, 2), (1, 3)])) for j in range(4)] for i in range(4)]
    Jw = [[z(1 if (i, j) == (0, 1) else -1 if (i, j) == (2, 3) else 0) for j in range(4)] for i in range(4)]
    def mz(A, B):
        return [[za(A[i][j], B[i][j]) for j in range(4)] for i in range(4)]
    zero = [[z() for j in range(4)] for i in range(4)]
    identity = [[z(int(i == j)) for j in range(4)] for i in range(4)]
    assert mz(mm(Jc, Jw), mm(Jw, Jc)) == zero
    assert mz(mm(dag(Jc), Jw), mm(Jw, dag(Jc))) == zero
    assert mz(mm(Jc, dag(Jc)), mm(dag(Jc), Jc)) == identity
    assert mz(mm(Jw, dag(Jw)), mm(dag(Jw), Jw)) == identity
    ec, ew = raw_energy(R, R2, R3, Jc, 16)/T, raw_energy(R, R2, R3, Jw, 2)/T
    q, w = bt(R3, 0)/T, (R3[0][0][0]+R3[2][2][0])/T
    eig = [r*r*r/T for r in rr]
    ent = sum((xlog(p) for p in eig), I(0))
    rel = ent-sum((R3[i][i][0]/T*I(Q(d, 36873)).log() for i, d in enumerate([1, 8, 4096, 32768])), I(0))
    deficit = ec+ew-ALPHA*rel
    cr = zs(za(R3[0][2], zs(R3[1][3], -1)), 1/T)
    marginal_s = (1-I((1-2*q)**2+4*(cr[0]**2+cr[1]**2)).sqrt())/2
    displacement = marginal_s-eig[0]-eig[1]
    # Exact energy of the ACTUAL pinched state, using its two-by-two spectra.
    # For a Hermitian 2x2 B, B^p = u B+v I, with exact interval u,v.
    def pow2_entries(i, exponent):
        p0, p1 = pp[i], pp[i+1]
        def cbrt(x):
            def cb(n):
                a = 1 << ((n.bit_length()+2)//3)
                while True:
                    b = (2*a+n//(a*a))//3
                    if b >= a:
                        break
                    a = b
                assert a**3 <= n < (a+1)**3
                return a
            a, b = cb(x.lo*S*S), cb(x.hi*S*S)
            return I(a, b+(b**3 < x.hi*S*S), raw=True)
        v0, v1 = cbrt(p0), cbrt(p1)
        if exponent == 2:
            v0, v1 = v0*v0, v1*v1
        u = (v1-v0)/(p1-p0)
        v = v0-u*p0
        # Need the diagonal entries only: Tr(Y2 e Y e*)=(Y2)00*(Y)11.
        return [u*R3[i][i][0]+v, u*R3[i+1][i+1][0]+v]
    mixed1, mixed2 = I(0), I(0)
    for i in [0, 2]:
        p, p2 = pow2_entries(i, 1), pow2_entries(i, 2)
        mixed1 += p2[0]*p[1]
        mixed2 += p[0]*p2[1]
    epw = Q(1, 4)*(8*w+(1-w)-(4*mixed1+2*mixed2)/T)
    gain = ew-epw
    assert gain.lo > 0 and deficit.lo > 0
    assert Q(3, 25000) < q < Q(2724999, 50000000)
    assert Q(81, 1000) < w < Q(1451, 10000)  # Applicable q<=1/50 row.
    assert marginal_s.lo > max(Q(1, 32768), (3*q/4)**3)*S
    assert marginal_s.hi < min(Q(23, 1000), q)*S
    assert (ALPHA*(-xlog(marginal_s)-xlog(1-marginal_s))/Q(71, 156)-ew).lo > 0
    assert displacement.lo > S*(q-Q(1, 4097))**2/100 and q < Q(1, 25)
    assert (1-eig[3]).lo > Q(1, 10**6)*S
    ratios = [rr[3]/rr[2], rr[1]/rr[2], rr[0]/rr[1]]
    for x, a, b in zip(ratios, [Q(49, 25), Q(7, 100), Q(4, 25)], [Q(51, 25), Q(1, 5), Q(41, 50)]):
        assert a*S < x.lo <= x.hi < b*S
    loop = zm(zm(zm(R[0][2], R[2][1]), R[1][3]), R[3][0])
    assert loop[1] != 0
    # Separation from every density in the old raw tube: q is orbit invariant.
    qold = Q(175182682876154401, 17039227426802636897)
    Told = Q(153353046841223732073, 4157825282402401)
    old_eps = Q(1, 10**6)
    qold_lo = (Told*qold-6534*old_eps)/(Told+13068*old_eps)
    qold_hi = (Told*qold+6534*old_eps)/(Told-13068*old_eps)
    assert q > qold_hi or q < qold_lo
    assert ratios[0].lo > Q(2019, 1000)*S
    assert 2+3*old_eps/(16-old_eps) < Q(2001, 1000)
    # Two independent DENSITY invariants, so ell is not just a raw scaling.
    t, ell = Q(1, 2), Q(101, 50)
    qb = A0**3+(2*A0+B0)*C0**2
    tb = A0**3+B0**3+3*(A0+B0)*C0**2
    qt = 2*t*((2*A0+ell*B0)+(2*ell*A0+B0)/4)
    ql = 3*ell**2*qb+t*t*(B0+A0/2)
    tt = 6*t*((A0+ell*B0)+(ell*A0+B0)/4)
    tl = 3*ell**2*tb+3*t*t*(B0+A0/4)
    dqdt, dqdl = (qt*T-bt(R3, 0)*tt)/T**2, (ql*T-bt(R3, 0)*tl)/T**2
    v = 257*(1+ell**2)+Q(5, 2)*t*t
    dphidt = 5*t/(289*(1+ell)**2)
    dphidl = (514*ell*(1+ell)-2*v)/(289*(1+ell)**3)
    jacobian = dqdt*dphidl-dqdl*dphidt
    assert jacobian != 0
    return {'CAR_checked': True, 'rank': 4, 'w': str(w), 'Ec': str(ec), 'Ew': str(ew),
            'actual_signed_gain': gain.coarse(), 'Delta_original_normalized': deficit.coarse(),
            'physical_cold_least_eigenvalue': marginal_s.coarse(),
            'displacement_from_bottom_spectral_sum': displacement.coarse(),
            'root_ratios_r_c_d_over_c': [x.coarse() for x in ratios],
            'imaginary_rephasing_cycle': str(loop[1]),
            'old_tube_q_enclosure': [str(qold_lo), str(qold_hi)],
            'old_tube_disjoint_by_q': True,
            'Gibbs_cold_rotation_tubes_disjoint_by_top_root_ratio': True,
            'density_invariant_phi': str(v/(289*(1+ell)**2)),
            'Jacobian_q_phi_in_t_ell': str(jacobian)}


def main():
    assert ALPHA.hi < Q(253, 1000)*S
    assert (3*I(99).log()).hi < 14*S
    assert I(Q(4097, 50)).log().hi < 5*S
    # Sharper q bounds permit norm <4 for the binary-entropy gradient.
    Qbase = A0**3+(2*A0+B0)*C0**2
    Tbase = A0**3+B0**3+3*(A0+B0)*C0**2
    def masses(t, ell):
        q0 = (1+ell**3)*Qbase+t*t*((2*A0+ell*B0)+(2*ell*A0+B0)/4)
        total = (1+ell**3)*Tbase+3*t*t*((A0+ell*B0)+(ell*A0+B0)/4)
        R = root(t, ell)
        Rc = mm(mm(R, R), R)
        assert bt(Rc, 0) == q0 and tr(Rc) == total
        return q0, total
    qlo, tlo = masses(Q(1, 5), Q(99, 50))
    qhi, thi = masses(Q(3, 5), Q(101, 50))
    assert Q(9, 1000) < qlo/thi <= qhi/tlo < Q(3, 250)
    assert I(Q(4097*3, 250)).log().hi < 4*S
    assert I(Q(4097*247, 4096*250)).log().lo > -4*S
    assert qlo > 0 and thi < 38000
    assert tlo > 35000
    # The unperturbed blocks have eigenvalues (1,16) and ell*(1,16).
    assert 1-Q(3, 5) > Q(1, 3)
    assert 16*Q(101, 50)+Q(3, 5) < 33
    coeff = 6*33*(GAMMA*(4096+256+16)+Q(253, 1000)*18)
    assert coeff*Q(5, 2) < 3500
    assert A0*A0+B0*B0+2*C0*C0 == 257
    assert coeff*257 < 360000
    interpolation_error = Q(3500, 8*100**2)+Q(360000, 8*500**2)
    assert interpolation_error == Q(179, 800)
    # A full Hermitian tube about EVERY orbit of the whole rectangle.
    eps, derivative = Q(1, 10**6), Q(13068)
    assert 1-Q(3, 5)-eps > Q(1, 3)
    assert 16*Q(101, 50)+Q(3, 5)+eps < 33
    assert (qlo-6534*eps)/(thi+derivative*eps) > Q(9, 1000)
    assert (qhi+6534*eps)/(tlo-derivative*eps) < Q(3, 250)
    lipschitz = (GAMMA*4368+Q(253, 1000)*18+Q(1, 100000))*derivative
    assert lipschitz < 92000
    vertices, minimum, location = [], None, None
    for i in range(41):
        t = Q(20+i, 100)
        for j in range(21):
            ell = Q(990+j, 500)
            lower, cert = certificate(t, ell)
            assert lower > Q(171, 500)*S
            vertices.append(cert)
            if minimum is None or lower < minimum:
                minimum, location = lower, [str(t), str(ell)]
        if '--progress' in sys.argv:
            print('verified t = '+str(t), file=sys.stderr, flush=True)
    continuum_surplus = Q(minimum, S)-interpolation_error
    tube_surplus = continuum_surplus-92000*eps
    assert tube_surplus > 0
    fixture = certificate(Q(1, 2), Q(101, 50), fixture=True)[1]
    report = {'status': 'PASS_EXACT_TWO_PARAMETER_COMPLEX_ORBIT_RECTANGLE',
              'fixed_theory_revision': '9e52011f3b04d754e964ae7c42fa5c51f49a3f77',
              'rectangle': {'t': ['1/5', '3/5'], 'ell': ['99/50', '101/50']},
              'unitaries': 'all U=diag(U0,U1), U0,U1 independently in complex U(2)',
              'strict_bound': 'Delta > 1/100000 + (71/156) Ew + (85/156) actual_signed_g',
              'raw_root_spectral_interval': ['1/3', '33'],
              'uniform_q_enclosure': [str(qlo/thi), str(qhi/tlo)],
              'curvature_coefficient': str(coeff),
              'directional_upper_curvatures': ['3500', '360000'],
              'grid_steps': ['1/100', '1/500'], 'vertices': len(vertices), 'closed_cells': 800,
              'raw_interpolation_error': str(interpolation_error),
              'minimum_vertex_h_lower': str(Q(minimum, S)), 'minimum_location': location,
              'strict_continuum_raw_surplus': str(Q(minimum, S)-interpolation_error),
              'full_matrix_tube': {'radius': str(eps),
                                   'strict_F_floor': '1/100000',
                                   'raw_Lipschitz_upper': '92000',
                                   'computed_Lipschitz_bound': str(lipschitz),
                                   'uniform_raw_surplus': str(tube_surplus)},
              'fixture': fixture,
              'arithmetic': {'grid_scale': str(S), 'log_terms': NLOG, 'sturm_extra_bisections': BITS,
                             'no_floating_point_sign_admission': True},
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'vertex_certificates': vertices,
              'scope': 'Analytic proof plus exact rational continuum replay; no Lean/kernel or official acceptance claim.'}
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
