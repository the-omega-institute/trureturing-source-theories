#!/usr/bin/env python3
"""Exact algebra and rational directed scalar bounds for proof.txt.

Requires sympy. No downloaded inputs, approximate eigensolver, randomness,
repository writes, or claim that the toy unitaries certify an expander gap.
"""
from fractions import Fraction as F
from math import isqrt
import json
import sympy as s

checks = 0


def exact_zero(x):
    global checks
    if isinstance(x, s.MatrixBase):
        for z in x:
            assert s.simplify(s.expand_complex(z)) == 0, z
            checks += 1
    else:
        assert s.simplify(s.expand_complex(x)) == 0, x
        checks += 1


def hs2(x):
    return s.simplify(s.trace(x.H * x))


def kron(a, b):
    return s.kronecker_product(a, b)


def ptrace_env(x, m):
    return s.Matrix(2, 2, lambda a, b: s.trace(x[a*m:(a+1)*m,
                                                   b*m:(b+1)*m]))


def direct_environment(a, b, r, n):
    out = s.zeros(2*(r+n))
    for i in range(2):
        for j in range(2):
            out[i*(r+n):(i+1)*(r+n), j*(r+n):(j+1)*(r+n)] = s.diag(
                a[i*r:(i+1)*r, j*r:(j+1)*r],
                b[i*n:(i+1)*n, j*n:(j+1)*n])
    return out


def fixture(d):
    global checks
    n = 4*d
    I = s.eye(n)
    c4 = s.Matrix([[0, 1, 1, 1], [-1, 0, 1, -1],
                   [-1, -1, 0, 1], [-1, 1, -1, 0]]) / s.sqrt(3)
    if d == 1:
        v1 = s.Matrix([[s.I]])
        v2 = s.Matrix([[(3+4*s.I)/5]])
    else:
        assert d == 2
        v1 = s.Matrix([[s.Rational(3, 5), s.Rational(-4, 5)],
                       [s.Rational(4, 5), s.Rational(3, 5)]])
        v2 = s.diag(s.I, (5+12*s.I)/13)
    exact_zero(v1.H*v1-s.eye(d))
    exact_zero(v2.H*v2-s.eye(d))
    U = kron(c4, s.eye(d))*s.diag(s.eye(d), v1, v2, s.eye(d))
    D = kron(s.diag(-s.Rational(3,4), -s.Rational(1,4),
                    s.Rational(1,4), s.Rational(3,4)), s.eye(d))
    R0 = kron(s.diag(s.sqrt(7)/4, s.sqrt(15)/4,
                     s.sqrt(15)/4, s.sqrt(7)/4), s.eye(d))
    C = R0*U
    S = s.BlockMatrix([[D, C], [C.H, -U.H*D*U]]).as_explicit()
    exact_zero(U.H*U-I)
    exact_zero(S.H-S)
    exact_zero(S*S-s.eye(2*n))
    exact_zero(ptrace_env(S, n))
    exact_zero(hs2(D)/n-s.Rational(5,16))
    exact_zero(hs2(C)/n-s.Rational(11,16))

    projectors = []
    for j in range(4):
        e = s.zeros(4); e[j,j] = 1
        projectors.append(U.H*kron(e, s.eye(d))*U)
    exact_zero(sum(projectors, s.zeros(n))-I)
    for i, p in enumerate(projectors):
        exact_zero(p.H-p)
        exact_zero(s.trace(p)-d)
        for j, z in enumerate(projectors):
            exact_zero(p*z-(p if i == j else s.zeros(n)))

    def expect(x):
        return sum((s.trace(p*x)*p/d for p in projectors), s.zeros(n))

    exact_zero(expect(I)-I)
    exact_zero(expect(U.H*D*U)-U.H*D*U)
    eD, eC = expect(D), expect(C)
    a, b = s.simplify(hs2(D-eD)/n), s.simplify(hs2(C-eC)/n)
    # Exact orthogonal-projection norm identity, including complex C.
    exact_zero(hs2(D-eD)+hs2(eD)-hs2(D))
    exact_zero(hs2(C-eC)+hs2(eC)-hs2(C))
    assert 0 <= a <= s.Rational(5,16)
    assert 0 <= b <= s.Rational(11,16)
    checks += 2

    # A retained filter with rational square roots. All physical matrices
    # below have exact algebraic entries.
    q, t = s.Rational(9,25), s.Rational(1,7)
    rootq = s.diag(s.Rational(3,5), s.Rational(4,5))
    Qq = rootq*rootq
    sigma_h = kron(Qq, I)/n
    Aq = kron(rootq, I)
    rho_h = Aq*(s.eye(2*n)+t*S)*Aq/n
    exact_zero(s.trace(rho_h)-1)
    exact_zero(s.trace(sigma_h)-1)
    exact_zero(ptrace_env(rho_h, n)-Qq)
    H = Aq*S*Aq/n
    # The RLD quadratic form is exactly one, with no spectral floor.
    exact_zero(s.trace(H*sigma_h.inv()*H)-1)

    # A coherent head, with actual P != Q. This checks transport of the
    # actual global benchmark, rather than substituting the tail L=I.
    theta = s.Rational(1,3)
    ph = s.Matrix([[s.Rational(3,5),s.Rational(1,10)],
                   [s.Rational(1,10),s.Rational(2,5)]])
    qh = s.diag(s.Rational(2,3),s.Rational(1,3))
    rho = direct_environment((1-theta)*ph, theta*rho_h, 1, n)
    sigma = direct_environment((1-theta)*qh, theta*sigma_h, 1, n)
    P, Q = ptrace_env(rho, n+1), ptrace_env(sigma, n+1)
    exact_zero(P-((1-theta)*ph+theta*Qq))
    exact_zero(Q-((1-theta)*qh+theta*Qq))
    Qi = s.diag(1/s.sqrt(Q[0,0]),1/s.sqrt(Q[1,1]))
    L = Qi*P*Qi
    assert L[0,1] != 0
    checks += 1

    def block_map(x, fn, m, k):
        out = s.zeros(2*k)
        for i in range(2):
            for j in range(2):
                out[i*k:(i+1)*k,j*k:(j+1)*k] = fn(
                    x[i*m:(i+1)*m,j*m:(j+1)*m])
        return out

    def T(x):
        tail = x[1:,1:]
        return s.diag(x[0,0],*[s.trace(p*tail) for p in projectors])

    def J(x):
        return s.diag(x[0,0],sum((x[j+1,j+1]*p/d
                     for j,p in enumerate(projectors)),s.zeros(n)))

    def adjT(x):
        return s.diag(x[0,0],sum((x[j+1,j+1]*p
                     for j,p in enumerate(projectors)),s.zeros(n)))

    M = lambda x: block_map(x,T,n+1,5)
    decode = lambda x: block_map(x,J,5,n+1)
    adjM = lambda x: block_map(x,adjT,5,n+1)
    rhoT, sigmaT = M(rho), M(sigma)
    exact_zero(ptrace_env(rhoT,5)-P)
    exact_zero(ptrace_env(sigmaT,5)-Q)
    # Reference is diagonal in this fixture, despite the coherent source.
    rootsigma = s.diag(*[s.sqrt(sigma[i,i]) for i in range(2*(n+1))])
    rootT = s.diag(*[s.sqrt(sigmaT[i,i]) for i in range(10)])
    invrootT = s.diag(*[1/s.sqrt(sigmaT[i,i]) for i in range(10)])
    exact_zero(rootsigma*rootsigma-sigma)
    exact_zero(rootT*rootT-sigmaT)
    Y = rootsigma*kron(L,s.eye(n+1))*rootsigma
    YT = rootT*kron(L,s.eye(5))*rootT
    exact_zero(s.trace(Y)-1)
    exact_zero(s.trace(YT)-1)
    exact_zero(M(Y)-YT)
    for x, target in [(sigmaT,sigma),(YT,Y),(rhoT,decode(rhoT))]:
        actual_petz = rootsigma*adjM(invrootT*x*invrootT)*rootsigma
        exact_zero(actual_petz-target)
    exact_zero(decode(sigmaT)-sigma)
    exact_zero(decode(YT)-Y)

    # Verify the literal source residual used in (A4),(A8), not rho-Y.
    residual_tail = (theta*t/n)*s.BlockMatrix([
        [q*(D-eD),s.Rational(12,25)*(C-eC)],
        [s.Rational(12,25)*(C-eC).H,s.zeros(n)]]).as_explicit()
    exact_zero(rho-decode(rhoT)-direct_environment(s.zeros(2),
                                                 residual_tail,1,n))
    source_rare = theta*q
    return_rare = theta*q*L[0,0]
    exact_zero(source_rare-s.trace(theta*rho_h[:n,:n]))
    exact_zero(return_rare-s.trace(Y[1:n+1,1:n+1]))
    assert source_rare != return_rare
    checks += 1
    return {'n':n,'output_environment_dimension':5,
            'diagonal_hs_residual_per_n':str(a),
            'coherent_hs_residual_per_n':str(b),
            'source_rare_mass':str(source_rare),
            'global_return_rare_mass':str(s.simplify(return_rare))}


def log_enclosure(x, terms=96):
    """Directed rational enclosure, via the positive atanh series."""
    assert x > 0
    k = 0
    while x >= 2:
        x /= 2; k += 1
    while x < 1:
        x *= 2; k -= 1

    def core(y):
        z = (y-1)/(y+1)
        zz = z*z
        power = z
        ans = F(0)
        for j in range(terms):
            ans += 2*power/(2*j+1)
            power *= zz
        rem = 2*power/((2*terms+1)*(1-zz))
        return ans,ans+rem
    a,b = core(x); c,d = core(F(2))
    return (a+k*c,b+k*d) if k >= 0 else (a+k*d,b+k*c)


def sqrt_enclosure(x, digits=24):
    scale = 10**digits
    m = isqrt(x.numerator*scale*scale//x.denominator)
    return F(m,scale),F(m+1,scale)


def decimal_enclosure(bounds, digits=20):
    scale = 10**digits
    a,b = bounds
    lo = a.numerator*scale//a.denominator
    hi = -((-b.numerator*scale)//b.denominator)
    def fmt(x):
        sign = '-' if x < 0 else ''
        x = abs(x)
        return sign+str(x//scale)+'.'+str(x%scale).zfill(digits)
    return [fmt(lo),fmt(hi)]


def scalar_checks():
    global checks
    rows=[]
    for q in [F(1,100),F(1,10_000),F(1,100_000_000)]:
        lo,hi = log_enclosure((1-q)/q)
        coeff = F(11,8)*q*(1-q)/(1-2*q)
        blo,bhi = F(5,16)*q+coeff*lo,F(5,16)*q+coeff*hi
        llo,lhi = log_enclosure(1/q)
        assert bhi <= F(5,16)*q+F(11,4)*q*llo
        assert blo > 0
        checks += 2
        # (A11), N Delta <=3 and t <=1/2: half-error squared <=48 B/5.
        error2 = F(48,5)*bhi
        rows.append({'q':str(q),'B_directed':decimal_enclosure((blo,bhi)),
                     'sqrtDelta_error_coefficient_upper':
                         decimal_enclosure(sqrt_enclosure(160*q)),
                     'reverse_half_error_upper_NDelta_le_3_t_le_half':
                         decimal_enclosure(sqrt_enclosure(error2))})
    # An exact witness that benchmark weight need not vanish with source q.
    q=s.symbols('q',positive=True)
    theta=s.Rational(1,2)
    L00=(1+q)/(2*q)
    exact_zero(theta*q*L00-(1+q)/4)
    return rows


if __name__ == '__main__':
    rows=[fixture(1),fixture(2)]
    scalars=scalar_checks()
    print(json.dumps({'status':'passed','exact_scalar_or_entry_checks':checks,
        'fixtures':rows,'rational_directed_scalars':scalars,
        'scope':'Exact physical algebra, actual decoder/benchmark and scalar '
                'bounds. Analytic proof supplies arbitrary dimensions and '
                'entropy inequalities. No expander-gap or strict-seed '
                'certificate; no approximate numerical assertion.'},indent=2))
