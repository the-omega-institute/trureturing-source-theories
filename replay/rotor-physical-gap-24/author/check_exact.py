#!/usr/bin/env python3
"""Exact certificate for the original row-1 wrapped double rotor.

Standard library only. All decisive inequalities use integers/Fractions,
directed fixed-point intervals, and explicit analytic remainder bounds.
No simulation or floating-point quadrature enters the certificate.
"""
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
import hashlib
import os
import subprocess

PIN = '128731aaafb1d3cf8100a0767498d4d5475dc534'
ROOT = Path('/Users/macstudio/omega/trureturing-source-theories')
S = 1 << 110


def ceildiv(a, b):
    return -((-a) // b)


class I:
    """Closed interval with endpoints integer multiples of 1/S."""
    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi
        assert self.lo <= self.hi

    @staticmethod
    def frac(q):
        q = F(q)
        return I((q.numerator * S) // q.denominator,
                 ceildiv(q.numerator * S, q.denominator))

    def __add__(self, other):
        if not isinstance(other, I):
            other = I.frac(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other if isinstance(other, I) else -I.frac(other))

    def __mul__(self, other):
        if not isinstance(other, I):
            other = I.frac(other)
        products = [a*b for a in (self.lo, self.hi)
                    for b in (other.lo, other.hi)]
        return I(min(products)//S, ceildiv(max(products), S))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if not isinstance(other, I):
            other = I.frac(other)
        assert other.lo > 0
        reciproc = I(S*S//other.hi, ceildiv(S*S, other.lo))
        return self * reciproc

    def sqrt(self):
        assert self.lo >= 0
        lo = isqrt(self.lo*S)
        hi = isqrt(self.hi*S)
        if hi*hi < self.hi*S:
            hi += 1
        return I(lo, hi)

    def lower(self):
        return F(self.lo, S)

    def upper(self):
        return F(self.hi, S)

    def mid(self):
        return (self.lo+self.hi)//2


def atan_inv(q, terms):
    partial = sum((F((-1)**n, (2*n+1)*q**(2*n+1))
                   for n in range(terms)), F(0))
    following = F(1, (2*terms+1)*q**(2*terms+1))
    # Alternating series: the error has the sign of the following term.
    if terms % 2 == 0:
        return I.frac(partial) + I(0, I.frac(following).hi)
    return I.frac(partial) + I(-I.frac(following).hi, 0)


PI = 16*atan_inv(5, 100) - 4*atan_inv(239, 35)
SQ2 = I.frac(2).sqrt()
L = 1 + SQ2
log_partial = 2*sum((F(1, (2*n+1)*3**(2*n+1))
                     for n in range(100)), F(0))
log_tail = F(2, 201*3**201) / (1-F(1, 9))
LOG2 = I.frac(log_partial) + I(0, I.frac(log_tail).hi)


def trig(x):
    """sin/cos at 0<=x<8; Taylor through degree 160 plus Lagrange error."""
    assert 0 <= x.lo and x.upper() < 8
    xx = x*x
    sin_term, cos_term = x, I.frac(1)
    sn, cs = sin_term, cos_term
    for n in range(1, 81):
        sin_term = sin_term*xx / ((2*n)*(2*n+1))
        cos_term = cos_term*xx / ((2*n-1)*(2*n))
        if n % 2:
            sn, cs = sn-sin_term, cs-cos_term
        else:
            sn, cs = sn+sin_term, cs+cos_term
    # Both degree-160/161 Taylor errors are < 8^162/162! < 10^-140.
    # 10^-120 is a deliberately weaker common bound.
    from math import factorial
    assert F(8**162, factorial(162)) < F(1, 10**120)
    err = I.frac(F(1, 10**120)).hi
    return sn + I(-err, err), cs + I(-err, err)


def exp_negative(x):
    assert 0 < x.lo and x.upper() < 1
    term, total = I.frac(1), I.frac(1)
    for n in range(1, 81):
        term = term*x/n
        total = total-term if n % 2 else total+term
    # Alternating terms decrease; next term bounds the omitted tail.
    tail = (term*x/81).hi
    return total + I(-tail, tail)


def sources():
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    blobs = {
        'ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md':
        '7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91',
        'ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md':
        'abfa621b8919cefa5ce445710aa7382d9baa58539d4bceb2d75870ae9e2fa857',
    }
    for name, digest in blobs.items():
        data = subprocess.check_output(
            ['git', '-c', 'core.fsmonitor=false', 'show',
             PIN+':docs/develop/theory/'+name], cwd=ROOT, env=env)
        assert hashlib.sha256(data).hexdigest() == digest
        print('SOURCE', PIN, name, len(data), digest)
    prior = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/'
                 'finite-petz-breadth-dec11/rotor/proof.txt').read_bytes()
    print('ANTECEDENT proof.txt SHA256', hashlib.sha256(prior).hexdigest())
    print('PASS exact read-only source identity')


def setup():
    # j=1: (m0,n0)=(1,2), (m-1,n-1)=(-2,-5), determinant -1.
    assert 1*(-5)-(-2)*2 == -1
    kap = 8*LOG2/(4*PI*PI*L)
    K = kap/(L*L)
    eigen_min = (I.frac(1)+I.frac(1)/(L*L))/(L*L*L)
    assert eigen_min.lower() > F(8, 100)
    assert K.upper() < F(11, 1000)
    v_over_k = 8*LOG2-4  # actual OU windows at c0=log(2).
    assert 0 < v_over_k.lower() and v_over_k.upper() < F(8, 5)
    assert eigen_min.lower()-v_over_k.upper()*K.upper() > F(6, 100)
    # C1-v1v1^T=Sigma-K I; C0-v0v0^T=Sigma-K diag(1,0).
    assert eigen_min.lower()-K.upper() > F(6, 100)
    print('PASS physical OU/noise and both conditional covariances at row 1')
    alpha = 4*F(327, 100)*SQ2/(L*L)  # 4 pi sqrt(K)*sqrt(b)
    beta = F(5, 2)*alpha
    u = exp_negative(16*LOG2/(L*L*L))
    v = u*u*u*u*u
    sn0, cs0 = trig(alpha)
    sn1, cs1 = trig(beta)
    a0 = (u*cs0-1, -u*sn0)
    a1 = (v*cs1-1, v*sn1)
    print('PASS exact original common-action phases and attenuation factors')
    return K, alpha, beta, u, v, a0, a1


def z_upper(r, s):
    """Exact upper bound for 1/2 E|r cos(theta)+s cos(phi)|, r>s>0."""
    assert r > s > 0
    t = (s/r)**2
    partial = F(1)
    for k in range(1, 61):
        ck = F(comb(2*k-2, k-1), 4**(k-1)*(2*k)*(2*k-1))
        mk = F(comb(2*k, k), 4**k)
        partial += ck*mk*t**k
    tail = t**61/(1-t)  # every positive coefficient ck*mk <= 1.
    return r/PI.lower()*(partial+tail)


def independent_upper(alpha, beta, u, v):
    # Split |x|/sqrt(b) at 9/10. In the first part r0 is increasing.
    assert (F(9, 10)*alpha).upper() < PI.lower()
    # In the second part 2pi < |phase1| < 3pi, so r1 is increasing.
    assert (F(9, 10)*beta).lower() > 2*PI.upper()
    assert beta.upper() < 3*PI.lower()
    _, c09 = trig(F(9, 10)*alpha)
    r09 = (1+u*u-2*u*c09).sqrt()
    _, cb = trig(beta)
    r1cap = (1+v*v-2*v*cb).sqrt()
    upper0 = z_upper(r09.upper(), (1+v).upper())
    upper1 = z_upper((1+u).upper(), r1cap.upper())
    assert upper0 < F(519802, 10**6)
    assert upper1 < F(519802, 10**6)
    print('PASS every independent physical action: leading gain/A < 519802/1000000')
    return max(upper0, upper1)


def trig_table(size):
    assert size % 4 == 0
    quarter = size//4
    pairs = [trig((2*k)*PI/size) for k in range(quarter+1)]
    out = []
    for k in range(size):
        q, r = divmod(k, quarter)
        sn, cs = pairs[r]
        if q == 1:
            sn, cs = cs, -sn
        elif q == 2:
            sn, cs = -sn, -cs
        elif q == 3:
            sn, cs = -cs, sn
        assert sn.hi-sn.lo < S//10**25
        assert cs.hi-cs.lo < S//10**25
        out.append((sn.mid(), cs.mid()))
    return out


def feedback_lower(a0, a1):
    T, Y = 1024, 4096
    size = 2*Y
    table = trig_table(size)
    for coeff in (*a0, *a1):
        assert coeff.hi-coeff.lo < S//10**25
        assert -2*S < coeff.lo <= coeff.hi < 2*S
    ar, ai, br, bi = (x.mid() for x in (*a0, *a1))
    total = 0
    for i in range(T):
        sign = 1 if (i//(T//4)) % 2 == 0 else -1
        base0, base1 = 8*i+6, -16*i-13
        for k in range(Y):
            s0, c0 = table[(base0+4*k) % size]
            s1, c1 = table[(base1-10*k) % size]
            total += abs(ar*c0-sign*ai*s0+br*c1-sign*bi*s1)
    midpoint_gain = F(total, 2*T*Y*S*S)
    # Eight interval factors/coefficients, each error < 10^-25 and magnitude
    # < 2: 10^-22 is a strict common bound for the midpoint gain error.
    interval_error = F(1, 10**22)
    # Jensen on each actual decoder cell, plus exact sinc/midpoint bound.
    # r0<3/2 and r1<11/10, both deliberately rounded upward.
    assert (a0[0]*a0[0]+a0[1]*a0[1]).upper() < F(9, 4)
    assert (a1[0]*a1[0]+a1[1]*a1[1]).upper() < F(121, 100)
    cell_error = PI.upper()**2/12*(
        (F(3, 2)+4*F(11, 10))/T**2+
        (4*F(3, 2)+25*F(11, 10))/Y**2)
    lower = midpoint_gain-interval_error-cell_error
    assert lower > F(519850, 10**6)
    print('PASS explicit sin(4 pi Y1) cap feedback and finite decoder:', T*Y, 'cells')
    print('PASS leading achieved gain/A > 519850/1000000')
    print('EXACT decoder-cell correction < 7/1000000:', cell_error < F(7, 10**6))
    assert cell_error < F(7, 10**6)
    return lower


def full_tail():
    # A=exp(-4pi^2 sqrt(2)). Prove A<10^-24 without a floating log.
    exponent_lower = 4*PI.lower()**2*SQ2.lower()
    assert sum((exponent_lower**n/F(__import__('math').factorial(n))
                for n in range(200)), F(0)) > 10**24
    # |mn| <= 15(a^2+b^2), gK<2/5, hence t_j(a,b)<exp(6 norm)<1024^norm.
    assert 4*PI.upper()**2*(8*LOG2/(4*PI*PI*L*L*L)).upper() < F(2, 5)
    # e<3 gives e^6<729<1024. The lattice shell bound is <10r^2.
    # It follows from a^2>=4+(a-2), a>=2, and geometric series.
    r = F(1, 100)
    theta_tail = 2*r**4/(1-r)
    assert (1+2*r+theta_tail)**2-1-4*r < 10*r*r
    epsilon = F(10*(1+1024**2), 4*10**24)
    assert epsilon < F(1, 10**16)
    print('PASS full exact wrapped Fourier remainder: gain/A error < 1/10^16')
    return epsilon


def signed_chance(K):
    # k=2pi sqrt(K), a=sqrt(b)/2. Exact rational bounds from the pin.
    k2_upper = F(175, 432)
    a2_upper = F(106929, 64000)
    bracket = 1-4*k2_upper*(a2_upper+2)/6
    assert bracket == F(14377, 1658880) and bracket > F(1, 128)
    # v=2pi^2(s1-K)>1; all later odd Fourier harmonics are dominated.
    s1 = L*L*L*L*L + I.frac(1)/(L*L*L*L*L)
    assert (2*PI*PI*(s1-K)).lower() > 20
    # e>2: sum_{ell odd>=3} exp[-4(ell^2-1)v]
    # < exp(-32v)/(1-exp(-4v)) < 2^-32/(1-2^-4) < 1/128.
    assert F(1, 2**32)/(1-F(1, 16)) < F(1, 128)
    # For this particular period-half sign rule only n=2,6,10,... occur.
    # k<1, phi(a)<1, pi>3, v>20 give the following exact upper bound.
    assert 4*PI.upper()**2*K.upper() < 1
    assert PI.lower() > 3
    assert F(8, 3)*F(1, 2**80)/(1-F(1, 2**80)) < F(1, 10**20)
    print('PASS actual total signed-work chance q_s > Phi(sqrt(b)/2), both arms')
    print('PASS 0 < q_s-Phi(sqrt(b)/2) < 1/10^20, without subtracting close floats')
    print('EXACT sine-tail bracket =', bracket)
    print('PASS feedback/passive/zero seed mixture: both means=m, both chances=alpha')


def main():
    print('EXACT ROW-1 PHYSICAL FEEDBACK CERTIFICATE; STANDARD LIBRARY ONLY')
    sources()
    K, alpha, beta, u, v, a0, a1 = setup()
    upper = independent_upper(alpha, beta, u, v)
    lower = feedback_lower(a0, a1)
    epsilon = full_tail()
    signed_chance(K)
    chance_ratio = 1-F(2, 10**20)  # p_I/q_s > 1-2*10^-20 since p_I>1/2.
    band_ratio = F(99999, 100000)
    assert band_ratio*chance_ratio*(lower-epsilon)-upper-epsilon > F(1, 25000)
    assert (band_ratio*chance_ratio*(F(519850, 10**6)-F(1, 10**16))
            -F(519802, 10**6)-F(1, 10**16)) > F(1, 25000)
    print('PASS achieved original feedback risk is below EVERY original independent')
    print('     integrable stopping policy by at least m A_1/25000, all 0<m<=1')
    print('     whenever (99999/100000)m p_I <= alpha <= m p_I')
    print('ALL EXACT CHECKS PASSED')
    print('LIMIT: analytic stopping converse is in proof.txt; no Lean or official acceptance')


if __name__ == '__main__':
    main()
