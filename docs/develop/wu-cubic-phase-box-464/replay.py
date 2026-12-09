"""Exact certificate for the independent crossed-amplitude, all-phase Wu box.

Run with Python 3.9+ standard library: python3 -B replay.py
Loads the existing exact arithmetic from the Theory §463 replay.
No floating-point admission, network access, or subprocesses. See Theory §464 for the all-phase and interpolation proofs.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import sys
from importlib.util import module_from_spec, spec_from_file_location

helper_path = Path(__file__).resolve().parent.parent / "wu-cubic-orbit-463" / "replay.py"
helper_spec = spec_from_file_location("wu_cubic_orbit_replay", helper_path)
A = module_from_spec(helper_spec)
helper_spec.loader.exec_module(A)

a, b, d = A.A0, A.B0, A.C0
I, S = A.I, A.S
mm, tr, z, dot, bt, bloch = A.mm, A.tr, A.z, A.dot, A.bt, A.bloch
alpha, gamma = A.ALPHA, A.GAMMA


def root(x, y, c=-1, s=0):
    assert Q(c)**2+Q(s)**2 == 1
    return [[z(a), z(), z(0, d), z(x)],
            [z(), z(2*a), z(y*c, y*s), z(0, -2*d)],
            [z(0, -d), z(y*c, -y*s), z(b), z()],
            [z(x), z(0, 2*d), z(), z(2*b)]]


def masses(x, y):
    qbase = a**3+(2*a+b)*d*d
    return 9*qbase+34*x*x+(4*a+b)*y*y, 9*4097+3*((a+2*b)*x*x+(2*a+b)*y*y)


def certificate(x, y, c=-1, s=0, detailed=False):
    R = root(x, y, c, s)
    R2 = mm(R, R)
    R3 = mm(R2, R)
    T, Q0 = tr(R3), bt(R3, 0)
    assert (Q0, T) == masses(x, y)
    q = Q0/T
    rs = A.roots(R)
    rr = [I(lo, hi) for lo, hi in rs]
    pp = A.block_eigen(R3, 0)+A.block_eigen(R3, 2)
    Hraw = 3*sum((r*r*r*r.log() for r in rr), I(0))-sum((A.xlog(p) for p in pp), I(0))
    kraw = Q0*I(4097*q).log()+(T-Q0)*I(Q(4097, 4096)*(1-q)).log()
    v, vv, w, ww = bloch(R, 0), bloch(R2, 0), bloch(R, 2), bloch(R2, 2)
    ca = dot(v, v)*dot(vv, vv)-dot(v, vv)**2
    cb = dot(w, w)*dot(ww, ww)-dot(w, ww)**2
    assert ca > 0 and cb > 0
    N = 256**2*dot(vv, vv)*dot(w, w)+16**2*dot(v, v)*dot(ww, ww)+8192*dot(v, vv)*dot(w, ww)
    scalar = 128*bt(R2, 0)*bt(R, 2)+8*bt(R, 0)*bt(R2, 2)
    joint = scalar+2*(I(N)+8192*I(ca*cb).sqrt()).sqrt()
    f = gamma*(4096*Q0+T-Q0-joint)-alpha*(kraw+Hraw)
    h = f-T/100000
    out = {'x': str(x), 'y': str(y), 'cos_phase': str(c), 'sin_phase': str(s),
           'T': str(T), 'q': str(q), 'f_star_raw': f.coarse(),
           'h_star_raw': h.coarse(), 'F_star': (f/T).coarse()}
    if detailed:
        out.update({'root_eigenvalues': [r.coarse() for r in rr],
                    'pinch_raw_eigenvalues': [p.coarse() for p in pp],
                    'gram_determinants': [str(ca), str(cb)],
                    'H_true': (Hraw/T).coarse(), 'k_cold': (kraw/T).coarse(),
                    'joint_trace_max': (joint/T).coarse(),
                    'physical': physical(R, R2, R3, T, rr, pp)})
    return h.lo, out


def physical(R, R2, R3, T, rr, pp):
    """Original signed warm energy and actual pinched state (no relaxation)."""
    Jc = [[z(int((i, j) in [(0, 2), (1, 3)])) for j in range(4)] for i in range(4)]
    Jw = [[z(1 if (i, j) == (0, 1) else -1 if (i, j) == (2, 3) else 0) for j in range(4)] for i in range(4)]
    def add(M, N):
        return [[A.za(M[i][j], N[i][j]) for j in range(4)] for i in range(4)]
    zero = [[z() for j in range(4)] for i in range(4)]
    identity = [[z(int(i == j)) for j in range(4)] for i in range(4)]
    assert add(mm(Jc, Jw), mm(Jw, Jc)) == zero
    assert add(mm(A.dag(Jc), Jw), mm(Jw, A.dag(Jc))) == zero
    assert add(mm(Jc, A.dag(Jc)), mm(A.dag(Jc), Jc)) == identity
    assert add(mm(Jw, A.dag(Jw)), mm(A.dag(Jw), Jw)) == identity
    ec, ew = A.raw_energy(R, R2, R3, Jc, 16)/T, A.raw_energy(R, R2, R3, Jw, 2)/T
    q, w = bt(R3, 0)/T, (R3[0][0][0]+R3[2][2][0])/T
    eig = [r*r*r/T for r in rr]
    ent = sum((A.xlog(p) for p in eig), I(0))
    rel = ent-sum((R3[i][i][0]/T*I(Q(v, 36873)).log() for i, v in enumerate([1, 8, 4096, 32768])), I(0))
    deficit = ec+ew-alpha*rel
    cr = A.zs(A.za(R3[0][2], A.zs(R3[1][3], -1)), 1/T)
    marginal_s = (1-I((1-2*q)**2+4*(cr[0]**2+cr[1]**2)).sqrt())/2
    displacement = marginal_s-eig[0]-eig[1]
    # Localize the exact helper's existing two-by-two power calculation by
    # reproducing it here, without its old-family fixture-specific assertions.
    def cbrt(x):
        def cb(n):
            v = 1 << ((n.bit_length()+2)//3)
            while True:
                u = (2*v+n//(v*v))//3
                if u >= v:
                    break
                v = u
            assert v**3 <= n < (v+1)**3
            return v
        lo, hi = cb(x.lo*S*S), cb(x.hi*S*S)
        return I(lo, hi+(hi**3 < x.hi*S*S), raw=True)
    def powers(i, exponent):
        p0, p1 = pp[i], pp[i+1]
        u0, u1 = cbrt(p0), cbrt(p1)
        if exponent == 2:
            u0, u1 = u0*u0, u1*u1
        u = (u1-u0)/(p1-p0)
        v = u0-u*p0
        return [u*R3[i][i][0]+v, u*R3[i+1][i+1][0]+v]
    mixed1, mixed2 = I(0), I(0)
    for i in (0, 2):
        p, p2 = powers(i, 1), powers(i, 2)
        mixed1 += p2[0]*p[1]
        mixed2 += p[0]*p2[1]
    epw = (8*w+1-w-(4*mixed1+2*mixed2)/T)/4
    gain = ew-epw
    assert gain.lo > 0 and deficit.lo > 0
    assert Q(3, 25000) < q < Q(1, 50)
    assert Q(81, 1000) < w < Q(1451, 10000)
    assert marginal_s.lo > max(Q(1, 32768), (3*q/4)**3)*S
    assert marginal_s.hi < min(Q(23, 1000), q)*S
    assert (alpha*(-A.xlog(marginal_s)-A.xlog(1-marginal_s))/Q(71, 156)-ew).lo > 0
    assert displacement.lo > S*(q-Q(1, 4097))**2/100 and q < Q(1, 25)
    assert (1-eig[3]).lo > Q(1, 10**6)*S
    ratios = [rr[3]/rr[2], rr[1]/rr[2], rr[0]/rr[1]]
    for v, lo, hi in zip(ratios, [Q(49, 25), Q(7, 100), Q(4, 25)], [Q(51, 25), Q(1, 5), Q(41, 50)]):
        assert lo*S < v.lo <= v.hi < hi*S
    cycle = A.zm(A.zm(A.zm(R[0][2], R[2][1]), R[1][3]), R[3][0])
    # Scale-invariant density separation from all of 463 is proved in
    # proof.txt by the two crossed amplitudes in the compression eigenbases.
    return {'rank': 4, 'literal_signed_CAR_checked': True,
            'q': str(q), 'w': str(w), 'Ec': str(ec), 'Ew': str(ew),
            'actual_pinched_warm_energy': epw.coarse(),
            'actual_signed_gain': gain.coarse(),
            'Delta_original_normalized': deficit.coarse(),
            'D_relative_original': rel.coarse(),
            'physical_cold_least_eigenvalue': marginal_s.coarse(),
            'displacement_from_bottom_spectral_sum': displacement.coarse(),
            'root_ratios_r_c_d_over_c': [v.coarse() for v in ratios],
            'imaginary_rephasing_cycle': str(cycle[1]),
            'central_cuts_checked': True}


def analytic_constants():
    assert 1 < a < Q(6, 5) and 15 < b < 16 and Q(7, 5) < d < Q(3, 2)
    assert a+b == 17 and a*b-d*d == 16
    assert alpha.lo > Q(1, 4)*S and alpha.hi < Q(253, 1000)*S
    assert I(Q(31, 15)).log().hi < Q(3, 4)*S
    qlo, tlo = masses(Q(2, 5), Q(2, 5))
    qhi, thi = masses(Q(3, 5), Q(3, 5))
    assert 36000 < tlo < thi < 38000 and qhi < 400
    assert Q(9, 1000) < qlo/thi < qhi/tlo < Q(3, 250)
    # See proof: V' >= vprime*x*y; U' <= uprime*x*y;
    # joint directed trace J' <= jprime*x*y, with derivative in cos(phi).
    vprime = 4*Q(49, 25)*19*70/400
    uprime = Q(243, 64)
    jprime = (9*(256**2*64+16**2*Q(9, 25))+
              8192*Q(3, 5)*8*Q(9, 4)*2*Q(17, 4))/10000
    phase_lower = (vprime-uprime)/4-gamma*jprime
    assert phase_lower > Q(5, 2)
    # Upper curvature bound for either independent amplitude direction;
    # squared Hilbert-Schmidt norm of each root derivative is 2.
    assert (3*I(99).log()).hi < 14*S
    assert I(Q(4097*3, 250)).log().hi < 4*S
    assert I(Q(4097*247, 4096*250)).log().lo > -4*S
    curvature = 6*33*(gamma*4368+Q(253, 1000)*18)*2
    assert curvature < 2800
    error = 2*Q(2800, 8*100**2)
    assert error == Q(7, 100)
    # Verify determinant dependence and both compression-square invariants
    # using exact matrices at rational phase points, not floating point.
    x, y = Q(1, 2), Q(11, 20)
    chars = [A.char(root(x, y, c, s)) for c, s in [(1, 0), (-1, 0), (Q(3, 5), Q(4, 5))]]
    assert chars[0][1:] == chars[1][1:] == chars[2][1:]
    assert chars[0][0]-chars[1][0] == -8*d*d*x*y
    assert chars[2][0] == chars[1][0]-4*d*d*x*y*Q(8, 5)
    for xx in (Q(2, 5), Q(3, 5)):
        for yy in (Q(2, 5), Q(3, 5)):
            for cc, ss in ((1, 0), (-1, 0), (Q(3, 5), Q(4, 5))):
                R = root(xx, yy, cc, ss)
                R2 = mm(R, R)
                R3 = mm(R2, R)
                assert A.char(R)[0] == 1024-2*a*b*(xx*xx+yy*yy)+xx*xx*yy*yy-4*d*d*xx*yy*cc
                assert R3[0][1] == z(d*(17+2*a)*yy*ss,
                                       d*((17+2*a)*yy*cc+2*(a+34)*xx))
                assert R3[2][3] == z(-2*d*(b+34)*yy*ss,
                                       -d*((17+2*b)*xx+2*(b+34)*yy*cc))
                ua = Q(3, 2)*(a*a+d*d)-(xx*xx-yy*yy)/2
                ub = Q(3, 2)*(b*b+d*d)+(xx*xx-yy*yy)/2
                assert dot(bloch(R2, 0), bloch(R2, 0)) == ua*ua+d*d*(yy*yy+4*xx*xx+4*xx*yy*cc)
                assert dot(bloch(R2, 2), bloch(R2, 2)) == ub*ub+d*d*(xx*xx+4*yy*yy+4*xx*yy*cc)
    ua = Q(3, 2)*(a*a+d*d)-(x*x-y*y)/2
    ub = Q(3, 2)*(b*b+d*d)+(x*x-y*y)/2
    c = Q(3, 5)
    gapA = [4*(-2*ua*x+d*d*(8*x+4*y*c)),
            4*(2*ua*y+d*d*(2*y+4*x*c)), 16*d*d*x*y]
    gapB = [4*(2*ub*x+d*d*(2*x+4*y*c)),
            4*(-2*ub*y+d*d*(8*y+4*x*c)), 16*d*d*x*y]
    determinant = [-4*a*b*x+2*x*y*y-4*d*d*y*c,
                   -4*a*b*y+2*x*x*y-4*d*d*x*c, -4*d*d*x*y]
    ja = (gapA[0]*(gapB[1]*determinant[2]-gapB[2]*determinant[1])
          -gapA[1]*(gapB[0]*determinant[2]-gapB[2]*determinant[0])
          +gapA[2]*(gapB[0]*determinant[1]-gapB[1]*determinant[0]))
    assert ja != 0
    # Explicit projector-perturbation constants for separation at raw
    # canonical-root distance <= 1/200, including normalized old tubes.
    eps = Q(1, 200)
    assert 2/(a-2*eps) < 2 and 2/(b-2*eps) < Q(1, 7)
    assert 1+4*(2+Q(1, 7)) < 10
    assert 30*eps < Q(1, 5)
    assert Q(3, 1)/Q(149, 50)*(Q(101, 50)*d+Q(3, 5)) < 4
    return {'V_prime_lower_coefficient': str(vprime), 'U_prime_upper_coefficient': str(uprime),
            'J_prime_upper_coefficient': str(jprime), 'f_prime_lower_coefficient': str(phase_lower),
            'claimed_phase_slope': '5/2', 'amplitude_curvature_upper': '2800',
            'computed_curvature_bound': str(curvature), 'interpolation_error': str(error),
            'T_enclosure': [str(tlo), str(thi)], 'Q_enclosure': [str(qlo), str(qhi)],
            'q_enclosure': [str(qlo/thi), str(qhi/tlo)],
            'Jacobian_squared_compression_gaps_and_det_in_x_y_cos': str(ja),
            'canonical_root_distance_from_entire_463_orbits_greater_than': '1/200'}


def main():
    constants = analytic_constants()
    vertices, minimum, location = [], None, None
    for i in range(21):
        x = Q(40+i, 100)
        for j in range(21):
            y = Q(40+j, 100)
            lower, out = certificate(x, y)
            assert lower > Q(1, 3)*S
            vertices.append(out)
            if minimum is None or lower < minimum:
                minimum, location = lower, [str(x), str(y)]
        if '--progress' in sys.argv:
            print('certified x = '+str(x), file=sys.stderr, flush=True)
    continuum = Q(minimum, S)-Q(7, 100)
    assert continuum > Q(79, 300)
    fixture = certificate(Q(1, 2), Q(11, 20), Q(3, 5), Q(4, 5), detailed=True)[1]
    report = {'status': 'PASS_EXACT_INDEPENDENT_CROSSED_AMPLITUDE_ALL_PHASE_BOX',
              'theory_base': '9ce636781b601f488e4079ae969a1137464a1665',
              'physical_odds': ['2', '16'], 'exponent': 3,
              'box': {'x': ['2/5', '3/5'], 'y': ['2/5', '3/5'],
                      'ell': '2', 'phase': 'all real phi modulo 2*pi'},
              'unitaries': 'all independent complex U0,U1 in U(2), U=diag(U0,U1)',
              'strict_bound': 'Delta > 1/100000 + (5*x*y/(2*T))*(1+cos(phi)) + (71/156)*Ew + (85/156)*actual_signed_g',
              'analytic_constants': constants, 'vertices': len(vertices), 'closed_cells': 400,
              'grid_steps': ['1/100', '1/100'], 'phase_at_vertices': 'pi (analytic phase minimum)',
              'minimum_vertex_h_lower': str(Q(minimum, S)), 'minimum_location': location,
              'strict_continuum_raw_surplus': str(continuum), 'fixture': fixture,
              'arithmetic': {'integer_grid': str(S), 'log_terms': A.NLOG,
                             'Sturm_bisections': A.BITS, 'no_floating_point_sign_admission': True},
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'helper_sha256': hashlib.sha256(Path(A.__file__).read_bytes()).hexdigest(),
              'vertex_certificates': vertices,
              'scope': 'Analytic entire phase/orbit proof plus exact rational continuum certificate; no Lean or official universal-conjecture acceptance.'}
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
