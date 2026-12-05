#!/usr/bin/env python3
"""Exact algebra checks for audit.txt; no Lean or external checker imports."""
import json
import sys
from pathlib import Path

assert sys.version_info >= (3, 12)
import sympy as S

Q = S.Rational
I2 = S.eye(2)
Z = S.diag(1, -1)
e = S.Matrix([[0, 1], [0, 0]])


def zero(expr):
    assert S.cancel(expr) == 0, expr


def matrix_zero(a):
    for x in a:
        zero(x)


def tr(a):
    return S.expand(S.trace(a))


def ch(x, n=1):
    return (x**n + x**(-n)) / 2


def sh(x, n=1):
    return (x**n - x**(-n)) / 2


def symbolic_checks():
    # v=exp(h/3), x=exp(u/3), z points towards the larger Gibbs level.
    v, x, z, kappa, u = S.symbols('v x z kappa u', positive=True)
    H, c, shh, shkh = ch(v, 3), ch(v), sh(v, 3), sh(v)
    C0, ck, su, sku = ch(x, 3), ch(x), sh(x, 3), sh(x)
    t = v**2
    gamma = Q(9, 4) / (1 + t**3)
    q = (1 - z * su / C0) / 2
    mixed1 = (ch(x, 2) - sh(x, 2)*z) * (ck + sku*z) / (2*C0)
    mixed2 = (ck - sku*z) * (ch(x, 2) + sh(x, 2)*z) / (2*C0)
    physical = gamma * (t**3*q + 1-q-t**2*mixed1-t*mixed2)
    scaled = 1-c/(2*H)*(1-z**2+(1+z**2)*ck/C0) \
        -shh/H*su/C0*z+shkh*sku/(H*C0)*z
    zero(Q(8, 9)*physical-scaled)

    # Complete the angular square; the logarithmic term is kept separate.
    b0 = (1-H*c)/shh
    B = (b0*su+shkh*sku)/(H*C0)
    C = c/(2*H)*(1-ck/C0)
    A0 = 1-c/(2*H)*(1+ck/C0)
    G0 = S.cancel(A0-B**2/(4*C))
    zero(A0+B*z+C*z**2-(G0+C*(z+B/(2*C))**2))
    # d/du is (x/3)d/dx. The entropy radial derivative is u sech(u)^2.
    radial_derivative = S.cancel(x*S.diff(G0, x)/3)
    aa = 2*sh(v, 2)**4/shh**2
    bb = 2*sh(v)**4/shh**2
    R = ck*su-sku*C0/3
    Jf = Q(4, 3)*sh(x, 2)-sh(x)/ch(x)
    Jg = Q(2, 3)*sh(x, 4)+Q(4, 3)*sh(x, 2)
    V = R+aa*Jf+bb*Jg
    zero(radial_derivative-V/(2*H*c*C0**2))
    hkap = (H-c)/shh
    # At u=h, entropy radial value is h*tanh(h); kappa*h=hkap.
    zero((G0-hkap*su/C0).subs(x, v))
    zero((B+2*C).subs(x, v))
    zero((V/(2*H*c)-hkap).subs(x, v))

    # Independent derivative and refined scalar Young factorization checks.
    y = S.symbols('y', positive=True)
    zero(y**6-3*y**4+2*y**3-y**3*(y-1)**2*(y+2))
    du = lambda f: S.cancel(x*S.diff(f, x)/3)
    zero(du(du(Jf))-(Q(16, 27)*sh(x, 2)
         +Q(2, 9)*(1/ch(x)**2)*(sh(x)/ch(x))))
    zero(du(du(Jg))-(Q(32, 27)*sh(x, 4)+Q(16, 27)*sh(x, 2)))
    return 9


def unitary(a, imaginary=False):
    c, s = (1-a*a)/(1+a*a), 2*a/(1+a*a)
    return S.Matrix([[c, S.I*s], [S.I*s, c]]) if imaginary \
        else S.Matrix([[c, s], [-s, c]])


def energy_root(A, t, J):
    mass = tr(A**3)
    return S.cancel(Q(9, 4)/(1+t**3)/mass*(
        tr(A**3*(t**3*J*J.H+J.H*J))
        -t**2*tr(A**2*J*A*J.H)-t*tr(A*J*A**2*J.H)))


def exact_example():
    r, R = S.Integer(2), S.Integer(16)
    U0, U1, Uc = unitary(Q(1, 7), True), unitary(Q(1, 11)), unitary(Q(1, 10), True)
    for U in [U0, U1, Uc]:
        matrix_zero(U.H*U-I2)
    A = [U*S.diag(1, 2)*U.H for U in [U0, U1]]
    P = [Uc[:, a]*Uc[:, a].H for a in range(2)]
    coldroot = [Q(1, 16), S.Integer(1)]
    M = S.kronecker_product(A[0]/16, P[0])+S.kronecker_product(A[1], P[1])
    T = tr(M**3)
    rho = M**3/T
    matrix_zero(rho-rho.H)
    zero(T-Q(9*4097, 4096))
    sigma = S.Matrix(2, 2, lambda a, b: sum(rho[2*w+a, 2*w+b] for w in range(2)))
    tc = sum(x**3 for x in coldroot)
    p = [x**3/tc for x in coldroot]
    sigma_expected = p[0]*P[0]+p[1]*P[1]
    matrix_zero(sigma-sigma_expected)
    # Eigenvalues are known by the explicit orthogonal direct sum, no root solver.
    L = Q(1, 4097)
    zero(p[0]-L)
    jw, jc = S.kronecker_product(e, I2), S.kronecker_product(Z, e)
    matrix_zero(jw*jc+jc*jw)
    Ew, Ec = energy_root(M, r, jw), energy_root(M, R, jc)
    for t, J, energy in [(r, jw, Ew), (R, jc, Ec)]:
        a, b = 1/(1+t**3), t**3/(1+t**3)
        N, P0 = J.H*J, J*J.H
        modular = a*(N*M+M*N)+b*(P0*M+M*P0) \
            -2*a*t*J.H*M*J-2*b/t*J*M*J.H
        zero(energy-Q(9, 8)*tr(M**2*modular)/T)
    Ew_cond = sum(p[a]*energy_root(A[a], r, e) for a in range(2))
    zero(Ew-Ew_cond)
    coldM = coldroot[0]*P[0]+coldroot[1]*P[1]
    Ec_marginal = energy_root(coldM, R, e)
    weights = [[S.expand_complex((Uc[:, a].H*e*Uc[:, b])[0] *
                S.conjugate((Uc[:, a].H*e*Uc[:, b])[0])) for b in range(2)] for a in range(2)]
    penalty = 0
    for a in range(2):
        for b in range(2):
            F = tr(A[a]**2*Z*A[b]*Z)/9
            G = tr(A[a]*Z*A[b]**2*Z)/9
            assert F <= 1 and G <= 1
            roots = [U*S.diag(1, 2*S.sqrt(2))*U.H/3 for U in [U0, U1]]
            hsq = S.simplify(tr((roots[a]-Z*roots[b]*Z)**2))
            assert S.simplify(1-F-hsq/3).is_nonnegative
            assert S.simplify(1-G-hsq/3).is_nonnegative
            penalty += Q(9, 4)/(1+R**3)*weights[a][b]/tc * (
                R**2*coldroot[a]**2*coldroot[b]*(1-F)
                +R*coldroot[a]*coldroot[b]**2*(1-G))
    penalty = S.cancel(penalty)
    zero(Ec-Ec_marginal-penalty)
    q = sigma[0, 0]
    warmq = sum(rho[a, a] for a in [0, 1])
    # Same joint spectrum as D: alpha(R)*entropy is exactly rational.
    entropy_cost = Q(765, 1456)*((warmq-Q(1, 9))+4*(q-L))
    deficit = S.cancel(Ew+Ec-entropy_cost)
    cold_deficit = S.cancel(Ec_marginal-Q(765, 364)*(q-L))
    conditional_deficit = S.cancel(Ew_cond-Q(765, 1456)*(warmq-Q(1, 9)))
    zero(deficit-cold_deficit-conditional_deficit-penalty)
    assert deficit > 0 and penalty > 0 and cold_deficit > 0 and conditional_deficit > 0
    assert sigma[0, 1] != 0
    assert (A[0]*A[1]-A[1]*A[0]) != S.zeros(2)
    assert tr(rho*S.kronecker_product(I2, P[0])) == L
    return {name: {'exact': str(v), 'decimal': str(S.N(v, 18))}
            for name, v in dict(s=L, L=L, q=q, warm_occupation=warmq,
                  cold_marginal_deficit=cold_deficit,
                  warm_conditional_deficit=conditional_deficit,
                  signed_penalty=penalty, total_deficit=deficit).items()}


def main():
    checks = symbolic_checks()
    example = exact_example()
    result = {'status': 'passed', 'kind': 'exact-rational-and-symbolic-algebra',
              'symbolic_identity_checks': checks, 'example': example,
              'limitation': 'Algebra replay supports the analytic proof; it is not Lean/kernel verification.'}
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
