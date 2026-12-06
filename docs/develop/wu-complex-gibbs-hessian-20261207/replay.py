#!/usr/bin/env python3
"""Exact finite certificate for the Wu (2,16) Gibbs orbit. Standard library only.

No repository reads, imports from other research, builds, subprocesses, or network.
Writes certificate.json beside this script. Run with Python >= 3.10, without -O.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import factorial
from pathlib import Path
import hashlib
import json


@dataclass(frozen=True)
class G:
    r: F = F(0)
    i: F = F(0)

    def __add__(self, v):
        v = gauss(v)
        return G(self.r + v.r, self.i + v.i)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.r, -self.i)

    def __sub__(self, v):
        return self + -gauss(v)

    def __rsub__(self, v):
        return gauss(v) + -self

    def __mul__(self, v):
        v = gauss(v)
        return G(self.r*v.r - self.i*v.i, self.r*v.i + self.i*v.r)

    __rmul__ = __mul__

    def conj(self):
        return G(self.r, -self.i)

    def norm2(self):
        return self.r*self.r + self.i*self.i


def gauss(v):
    return v if isinstance(v, G) else G(F(v))


def zero():
    return [[G() for _ in range(4)] for _ in range(4)]


def diag(v):
    return [[gauss(v[i]) if i == j else G() for j in range(4)] for i in range(4)]


def add(A, B):
    return [[A[i][j]+B[i][j] for j in range(4)] for i in range(4)]


def neg(A):
    return [[-v for v in row] for row in A]


def scale(a, A):
    return [[a*v for v in row] for row in A]


def mul(A, B):
    return [[sum((A[i][k]*B[k][j] for k in range(4)), G())
             for j in range(4)] for i in range(4)]


def star(A):
    return [[A[j][i].conj() for j in range(4)] for i in range(4)]


def trace(A):
    return sum((A[i][i] for i in range(4)), G())


def realtrace(A):
    v = trace(A)
    assert v.i == 0
    return v.r


def power(A, n):
    B = diag([1]*4)
    for _ in range(n):
        B = mul(B, A)
    return B


def encode(A):
    return [[[str(v.r), str(v.i)] for v in row] for row in A]


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True,
                         separators=(',', ':')).encode()).hexdigest()


ROOTS = [1, 16, 2, 32]
EXPONENTS = [0, 4, 1, 5]
R = diag(ROOTS)
I = diag([1]*4)
Jw, Jc = zero(), zero()
Jw[0][2] = Jw[1][3] = G(F(1))
Jc[0][1], Jc[2][3] = G(F(1)), G(F(-1))
Pi = diag([1, -1, -1, 1])
Zw = diag([1, 1, -1, -1])
KAPPA = F(255, 1456)
N = sum(v**3 for v in ROOTS)
assert N == 36873


def gamma(t):
    return F(9, 4*(1+t**3))


def energy(Y, t, J):
    """Original directed mixed powers in unnormalized root coordinates."""
    Y2, Y3, Js = power(Y, 2), power(Y, 3), star(J)
    aff = add(scale(t**3, mul(J, Js)), mul(Js, J))
    return gamma(t)*(realtrace(mul(Y3, aff))
        - t*t*realtrace(mul(mul(mul(Y2, J), Y), Js))
        - t*realtrace(mul(mul(mul(Y, J), Y2), Js)))


def energy_square(Y, t, J):
    M = add(scale(t, mul(Y, J)), neg(mul(J, Y)))
    return gamma(t)*(t*realtrace(mul(mul(Y, M), star(M)))
                       + realtrace(mul(mul(Y, star(M)), M)))


def energy_q(W, t, J):
    L = add(scale(t, mul(W, J)), neg(mul(J, W)))
    return gamma(t)*sum((t*ROOTS[i]+ROOTS[j])*L[i][j].norm2()
                       for i in range(4) for j in range(4))


def entropy_q_scaled(W):
    """alpha times the FULL entropy Taylor coefficient at R, W diagonal=0.

    The analytic divided difference cancels log(2) exactly; no float log.
    """
    return sum(3*KAPPA*(ROOTS[i]**2+ROOTS[i]*ROOTS[j]+ROOTS[j]**2)
               * F(EXPONENTS[i]-EXPONENTS[j], ROOTS[i]-ROOTS[j])
               * W[i][j].norm2() for i, j in combinations(range(4), 2))


def Q(W):
    return energy_q(W, 2, Jw)+energy_q(W, 16, Jc)-entropy_q_scaled(W)


PAIRS = list(combinations(range(4), 2))
BASIS = []
for i, j in PAIRS:
    for z in [G(F(1)), G(F(0), F(1))]:
        W = zero()
        W[i][j], W[j][i] = z, z.conj()
        BASIS.append(W)


def gram(q):
    diagonal = [q(W) for W in BASIS]
    return [[diagonal[i] if i == j else
             (q(add(BASIS[i], BASIS[j]))-diagonal[i]-diagonal[j])/2
             for j in range(12)] for i in range(12)]


A, B, C = F(14119551, 852176), F(2620791, 53261), F(3456, 4097)
D, E = F(379953, 6448), F(245241, 5096)


def explicit_q(W):
    z01, z02, z03, z12, z13, z23 = [W[i][j] for i, j in PAIRS]
    return (17*(2*z01-z23).norm2()+A*z02.norm2()+B*z13.norm2()
            + 2*C*(z02*z13.conj()).r+D*z03.norm2()+E*z12.norm2())


def main():
    # Actual two-mode CAR and parity, not independently chosen transition tables.
    for J in [Jw, Jc]:
        assert mul(J, J) == zero()
        assert add(mul(J, star(J)), mul(star(J), J)) == I
        assert mul(mul(Pi, J), Pi) == neg(J)
    assert add(mul(Jw, Jc), mul(Jc, Jw)) == zero()
    assert add(mul(Jw, star(Jc)), mul(star(Jc), Jw)) == zero()
    assert mul(mul(Zw, Jw), Zw) == neg(Jw)
    assert mul(mul(Zw, Jc), Zw) == Jc
    for t, J in [(2, Jw), (16, Jc)]:
        assert scale(t, mul(R, J)) == mul(J, R)

    # Twelve real coordinates, every pair polarization: a full quadratic identity.
    matrices = {name: gram(q) for name, q in [
        ('warm_energy', lambda W: energy_q(W, 2, Jw)),
        ('cold_energy', lambda W: energy_q(W, 16, Jc)),
        ('alpha_full_entropy', entropy_q_scaled), ('full_deficit', Q)]}
    assert matrices['full_deficit'] == gram(explicit_q)
    directions = BASIS+[add(BASIS[i], BASIS[j])
                        for i, j in combinations(range(12), 2)]
    for W in directions:
        assert W == star(W)
        for t, J in [(2, Jw), (16, Jc)]:
            # Cubic central difference gives exactly the quadratic coefficient.
            coefficient = (energy(add(R, W), t, J)
                           + energy(add(R, neg(W)), t, J))/2-energy(R, t, J)
            assert coefficient == energy_q(W, t, J)
            assert energy(add(R, W), t, J) == energy_square(add(R, W), t, J)

    # Exact positive complement: shifted 2x2 principal minors and scalar blocks.
    shift_minor = (A-16)*(B-16)-C*C
    assert A == F(639, 208)+F(216*256, 4097)
    assert B == F(639, 13)+F(216, 4097)
    assert C == F(216*16, 4097)
    assert A-16 > 0 and B-16 > 0 and shift_minor > 0
    assert D > 16 and E > 16 and 85 > 16
    for phase in [G(F(1)), G(F(0), F(1))]:
        W = zero()
        W[0][1], W[1][0] = phase, phase.conj()
        W[2][3], W[3][2] = 2*phase, 2*phase.conj()
        assert Q(W) == 0
        assert energy_q(W, 2, Jw) == 0
        assert energy_q(W, 16, Jc) == entropy_q_scaled(W)
        assert mul(mul(Pi, W), Pi) == neg(W)

    # Symbolic cold product orbit: coefficients of u=|V_01|^2.
    # Moments are 1+255u, 16-15u and 1+15u, 256-255u.
    def pmul(p, q):
        out = [F(0)]*(len(p)+len(q)-1)
        for i, x in enumerate(p):
            for j, y in enumerate(q): out[i+j] += x*y
        return out
    mixed1 = pmul([F(1), F(255)], [F(16), F(-15)])
    mixed2 = pmul([F(1), F(15)], [F(256), F(-255)])
    e_coeff = [gamma(16)*([8192, 4095**2, 0][i]
               -256*mixed1[i]-16*mixed2[i]) for i in range(3)]
    assert e_coeff[0] == 0 and e_coeff[1] == 49140*KAPPA
    cold_orbit_quartic = e_coeff[2]/4097
    assert cold_orbit_quartic == F(8100, 58081)

    # Entire-neighborhood analytic bound reduced to rational arithmetic.
    M, m, Tmin = F(33), F(1, 2), F(30000)
    assert F(63, 2)**3 > Tmin and 4*M**3 < 2**18
    # log(33)<4 from a lower Taylor polynomial for exp(4).
    assert sum(F(4**k, factorial(k)) for k in range(5)) > 33
    # 2/3 < log(2) < 7/10 from positive atanh series with exact tail.
    z = F(1, 3)
    L2 = 2*sum(z**(2*k+1)/F(2*k+1) for k in range(8))
    U2 = L2+2*z**17/(17*(1-z*z))
    assert F(2, 3) < L2 < U2 < F(7, 10)
    assert KAPPA/L2 < F(1, 2)
    ce = 6*sum(gamma(t)*(t**3+t*t+t) for t in [2, 16])
    clog = 12*(6*4+18*M/m+9*M*M/(m*m)+2*M**3/m**3)
    cmass = 24*14+3*(12*M*M)*(24*M)/Tmin+(12*M*M)**3/Tmin**2
    total = ce+36+(clog+cmass)/2
    assert ce < 36 and cmass < 4000 and total < 4_000_000
    radius = F(1, 1_000_000)
    assert 16-4_000_000*radius == 12
    assert F(9, 28) > KAPPA  # alpha_w > alpha_c exactly

    # A genuinely complex full U(4) fixture, at exactly the actual Gibbs spectrum.
    q = F(1, 10**10)
    cs, sn = (1-q*q)/(1+q*q), 2*q/(1+q*q)
    U = I
    phases = [G(F(1)), G(F(1)), G(F(1)),
              G(F(0), F(1)), G(F(1)), G(F(1))]
    for (i, j), phase in zip(PAIRS, phases):
        V = diag([1]*4)
        V[i][i] = V[j][j] = G(cs)
        V[i][j], V[j][i] = -sn*phase.conj(), sn*phase
        assert mul(star(V), V) == I
        U = mul(U, V)
    assert mul(star(U), U) == I
    Y = mul(mul(U, R), star(U))
    Y3 = power(Y, 3)
    assert realtrace(Y3) == N
    assert all(Y[i][j].norm2() > 0 for i, j in PAIRS)
    triangle_imaginary = (Y[0][1]*Y[1][2]*Y[2][0]).i
    assert triangle_imaginary != 0
    assert 768*q < radius  # ||Y-R|| <= 64 ||U-I|| <= 768 q
    # Exact intrinsic-entropy cancellation, keeping the FULL Gibbs field.
    scaled_entropy = 3*KAPPA*sum(F(EXPONENTS[i])
                              *(F(ROOTS[i]**3)-Y3[i][i].r) for i in range(4))
    deficit_numerator = energy(Y, 2, Jw)+energy(Y, 16, Jc)-scaled_entropy
    delta = deficit_numerator/N
    assert delta > F(1, 10**24)
    Junsigned = zero()
    Junsigned[0][1] = Junsigned[2][3] = G(F(1))
    wrong_sign_difference = energy(Y, 16, Junsigned)-energy(Y, 16, Jc)
    assert wrong_sign_difference != 0

    out = {
        'status': 'PASS', 'arithmetic': 'integers and fractions.Fraction, Gaussian rationals',
        'quadratic_coefficient_not_hessian': True,
        'basis_order': [[i, j, part] for i, j in PAIRS for part in ['real', 'imaginary']],
        'quadratic_matrices': {k: [[str(x) for x in row] for row in mat]
                               for k, mat in matrices.items()},
        'all_real_basis_and_polarizations': len(directions),
        'directed_energy_and_square_checks': 2*len(directions),
        'offdiagonal_hessian_inertia': {'positive': 10, 'zero': 2, 'negative': 0},
        'kernel': 'W01=z, W23=2z; other upper entries zero; z arbitrary complex',
        'shifted_warm_minor': str(shift_minor),
        'warm_diagonal_shift_16': [str(A-16), str(B-16)],
        'cold_orbit_delta_exact': f'{cold_orbit_quartic} * |V01|^4',
        'derivative_bound_components': {'energy': str(ce), 'gibbs_field_upper': '36',
             'trace_cubic_log_upper': str(clog), 'mass_log_upper': str(cmass),
             'total_upper': str(total), 'rounded_upper': '4000000'},
        'root_op_radius': str(radius), 'warm_transverse_hessian_lower': '12',
        'pinching_remainder_lower': '6 * ||Y-P(Y)||_HS^2',
        'full_fixture': {'rotation_parameter': str(q), 'root_vector': ROOTS,
            'U': encode(U), 'Y_sha256': digest(encode(Y)),
            'all_six_coherences_nonzero': True, 'nonreal_triangle': True,
            'literal_signed_delta_lower': '1/1000000000000000000000000',
            'exact_delta_sha256': digest(str(delta)),
            'wrong_cold_sign_changes_energy': True,
            'exact_wrong_sign_difference_sha256': digest(str(wrong_sign_difference))},
        'scope': 'Explicit full complex local matrix neighborhood; no all-U(4) spectral box; no Lean build.'}
    dest = Path(__file__).resolve().with_name('certificate.json')
    dest.write_text(json.dumps(out, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'certificate_sha256': hashlib.sha256(dest.read_bytes()).hexdigest(),
                      'offdiagonal_hessian_rank': 10, 'nullity': 2, 'root_op_radius': str(radius),
                      'full_U4_fixture': 'PASS', 'replay': 'standard library, exact arithmetic'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
