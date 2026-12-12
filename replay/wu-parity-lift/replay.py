#!/usr/bin/env python3
"""Exact rational supporting checks. The all-real proofs are in proof.txt."""
from fractions import Fraction as F
from dataclasses import dataclass
import json


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def scale(c, A):
    return [[c*x for x in row] for row in A]


def add(A, B):
    return [[x+y for x, y in zip(a, b)] for a, b in zip(A, B)]


def sub(A, B):
    return add(A, scale(-1, B))


def mm(A, B):
    return [[sum(x*y for x, y in zip(a, b)) for b in zip(*B)] for a in A]


def tr(A):
    return sum(A[i][i] for i in range(len(A)))


def transpose(A):
    return list(map(list, zip(*A)))


def kron(A, B):
    return [[x*y for x in a for y in b] for a in A for b in B]


def power(A, n):
    R = eye(len(A))
    for _ in range(n):
        R = mm(R, A)
    return R


def comm(A, B):
    return sub(mm(A, B), mm(B, A))


def hs2(A):
    return tr(mm(transpose(A), A))


def K(V, A):
    W = mm(transpose(V), V)
    return sub(scale(F(1, 2), add(mm(W, A), mm(A, W))), mm(mm(transpose(V), A), V))


def generator(A, Js, zs):
    R = scale(0, A)
    for J, z in zip(Js, zs):
        R = add(R, scale(F(2, 1+z), add(K(J, A), scale(z, K(transpose(J), A)))))
    return R


I = eye(2)
e = [[F(0), F(1)], [F(0), F(0)]]
X = add(e, transpose(e))
Z = [[F(1), F(0)], [F(0), F(-1)]]


def car(n):
    Js = []
    for j in range(n):
        J = [[F(1)]]
        for h in range(n):
            J = kron(J, Z if h < j else e if h == j else I)
        Js.append(J)
    P = [[F(1)]]
    for _ in range(n):
        P = kron(P, Z)
    return Js, P


def split(A, P):
    PAP = mm(mm(P, A), P)
    return scale(F(1, 2), add(A, PAP)), scale(F(1, 2), sub(A, PAP))


def lift(A, P, Q):
    Ap, Am = split(A, P)
    return add(kron(Ap, eye(len(Q))), kron(Am, Q))


def energy_from_root(R, s, Js, zs):
    """rho=R^s/Tr(R^s); both mixed powers cancel their scalar roots."""
    Rs, Ra = power(R, s), power(R, s-1)
    T = tr(Rs)
    kval = F(s*s, s-1)
    result = F(0)
    for J, z in zip(Js, zs):
        # All chosen z are exact s-th powers.
        t = next(q for q in range(1, z+1) if q**s == z)
        assert t**s == z
        Jt = transpose(J)
        pure = z*tr(mm(Rs, mm(J, Jt))) + tr(mm(Rs, mm(Jt, J)))
        mixed = t**(s-1)*tr(mm(mm(mm(Ra, J), R), Jt))
        mixed += t*tr(mm(mm(mm(R, J), Ra), Jt))
        result += kval/F(2*(1+z)*T)*(pure-mixed)
    return result


def check_lift():
    Js, P = car(2)
    H = add(kron(I, X), add(scale(F(3, 20), kron(X, I)), scale(F(1, 5), kron(Z, X))))
    R = add(eye(4), scale(F(1, 10), H))
    A = add(scale(F(2), eye(4)), scale(F(1, 7), kron(X, Z)))
    # A second nonsymmetric matrix checks multiplication beyond densities.
    B = add(Js[0], scale(F(2, 3), kron(I, Z)))
    count = 0
    for n in (1, 2):
        Fs, PF = car(n)
        k = 2**n
        Qmin = X if n == 1 else kron(X, I)
        qs = [Qmin]
        if n == 2:
            qs += [kron(I, X), add(scale(F(3, 5), kron(X, I)), scale(F(4, 5), kron(Z, X)))]
        for qi, Q in enumerate(qs):
            assert power(Q, 2) == eye(k)
            assert transpose(Q) == Q and tr(Q) == 0
            assert mm(mm(PF, Q), PF) == scale(-1, Q)
            C = lift(A, P, Q)
            assert lift(mm(A, B), P, Q) == mm(C, lift(B, P, Q))
            assert mm(mm(kron(P, PF), C), kron(P, PF)) == C
            Bq = tr(mm(Q, generator(Q, Fs, [1]*n)))
            factor = 2*n-Bq/k
            assert factor >= 1
            assert (factor == 1) == (qi != 1)
            for s in (2, 3, 4):
                zs = [2**(2*s), 3**(2*s)]
                LJs = [kron(J, eye(k)) for J in Js]+[kron(P, J) for J in Fs]
                expected_Js, _ = car(2+n)
                assert LJs == expected_Js
                for j, J in enumerate(LJs):
                    assert power(J, 2) == scale(0, J)
                    assert add(mm(J, transpose(J)), mm(transpose(J), J)) == eye(4*k)
                    for HJ in LJs[j+1:]:
                        assert add(mm(J, HJ), mm(HJ, J)) == scale(0, J)
                        assert add(mm(J, transpose(HJ)), mm(transpose(HJ), J)) == scale(0, J)
                LR = lift(R, P, Q)
                orig = energy_from_root(R, s, Js, zs)
                active = energy_from_root(LR, s, LJs[:2], zs)
                assert active == orig
                if qi == 0 and s == 3:
                    # Direct original Lindblad readback with rational Gibbs
                    # congruence; the common normalization scalar cancels.
                    def direct_native(root, jumps, odds, diagonal):
                        dim = len(root)
                        G = [[F(diagonal[i] if i == j else 0) for j in range(dim)] for i in range(dim)]
                        Gi = [[F(1, diagonal[i]) if i == j else F(0) for j in range(dim)] for i in range(dim)]
                        physical_input = mm(mm(Gi, root), Gi)
                        native = mm(mm(G, generator(physical_input, jumps, odds)), G)
                        return F(s*s, 4*(s-1))*tr(mm(power(root, s-1), native))/tr(power(root, s))
                    assert direct_native(R, Js, zs, [1, 3, 2, 6]) == orig
                    assert direct_native(LR, LJs, zs+[1]*n,
                                         [g for g in [1, 3, 2, 6] for _ in range(k)]) == energy_from_root(LR, s, LJs, zs+[1]*n)
                total = energy_from_root(LR, s, LJs, zs+[1]*n)
                T = tr(power(R, s))
                overlap = tr(mm(mm(mm(power(R, s-1), P), R), P))/T
                tax = F(s*s, 8*(s-1))*factor*(1-overlap)
                assert tax > 0 and total-orig == tax
                for p in (1, 2, 3):
                    assert tr(power(LR, p)) == k*tr(power(R, p))
                count += 1
            if qi == 0:
                zs = [8, 4096]
                LJs = [kron(J, eye(k)) for J in Js]+[kron(P, J) for J in Fs]
                rhs = lift(add(generator(A, Js, zs), split(A, P)[1]), P, Q)
                assert generator(C, LJs, zs+[1]*n) == rhs
                # Odd contribution of each flag, including every CAR prefix.
                for l, J in enumerate(LJs[2:]):
                    expect = lift(split(A, P)[1], P, Q) if l == 0 else scale(0, C)
                    assert generator(C, [J], [1]) == expect
    # All-CAR active copies retain a nontrivial preceding-parity overlap.
    s, zs = 3, [64, 729]
    orig = energy_from_root(R, s, Js, zs)
    R3, T = power(R, s), tr(power(R, s))
    f = tr(mm(mm(mm(power(R, s-1), P), R), P))/T
    pure = sum((F(s*s, 2*(s-1)*(1+z)*T)*
                (z*tr(mm(R3, mm(J, transpose(J))))+
                 tr(mm(R3, mm(transpose(J), J))))
                for J, z in zip(Js, zs)), F(0))
    mixed = pure-orig
    assert mixed > 0 and 0 < f < 1
    two_jumps, _ = car(4)
    assert two_jumps == [kron(J, eye(4)) for J in Js]+[kron(P, J) for J in Js]
    assert energy_from_root(kron(R, R), s, two_jumps, zs+zs) == 2*orig+(1-f)*mixed
    return count


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi

    def __add__(self, other):
        b = iv(other)
        return Interval(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self+-iv(other)

    def __rsub__(self, other):
        return iv(other)+-self

    def __mul__(self, other):
        b = iv(other)
        vals = [self.lo*b.lo, self.lo*b.hi, self.hi*b.lo, self.hi*b.hi]
        return Interval(min(vals), max(vals))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = iv(other)
        assert b.lo*b.hi > 0
        return self*Interval(1/b.hi, 1/b.lo)


def iv(a):
    return a if isinstance(a, Interval) else Interval(F(a), F(a))


def log_near(x, terms=100):
    """For 1<=x<=2, exact atanh sum and geometric tail."""
    assert 1 <= x <= 2
    y = (x-1)/(x+1)
    v = 2*sum((y**(2*j+1)/F(2*j+1) for j in range(terms)), F(0))
    rem = 2*y**(2*terms+1)/(F(2*terms+1)*(1-y*y))
    return Interval(v, v+rem)


LOG2 = log_near(F(2))


def log_interval(x):
    assert x > 0
    b = 0
    while x < 1:
        x *= 2
        b -= 1
    while x > 2:
        x /= 2
        b += 1
    return log_near(x)+b*LOG2


def cube_interval(x):
    lo, hi = F(0), max(F(1), x)
    for _ in range(150):
        mid = (lo+hi)/2
        if mid**3 <= x:
            lo = mid
        else:
            hi = mid
    assert lo**3 <= x <= hi**3
    return Interval(lo, hi)


def field_native(t):
    Js, P = car(2)
    H = add(kron(I, X), add(scale(F(3, 20), kron(X, I)), scale(F(1, 5), kron(Z, X))))
    rho = add(scale(F(1, 4), eye(4)), scale(t, H))
    A, B = scale(iv(0), eye(4)), scale(iv(0), eye(4))
    entropy = iv(0)
    masses = []
    U = kron(I, X)
    V = add(scale(F(3, 5), kron(X, I)), scale(F(4, 5), kron(Z, X)))
    for eps in (1, -1):
        for eta in (1, -1):
            mass = F(1, 4)+t*(eps+F(eta, 4))
            projector = scale(F(1, 4), mm(add(eye(4), scale(eps, U)), add(eye(4), scale(eta, V))))
            root = cube_interval(mass)
            B = add(B, scale(root, projector))
            A = add(A, scale(root*root, projector))
            entropy += mass*log_interval(mass)
            masses.append(mass)
    Ds = [F(1, 36873), F(4096, 36873), F(8, 36873), F(32768, 36873)]
    entropy -= sum((rho[i][i]*log_interval(Ds[i]) for i in range(4)), iv(0))
    energy = iv(0)
    for J, z in zip(Js, (8, 4096)):
        zroot = 2 if z == 8 else 16
        Jt = transpose(J)
        pure = z*tr(mm(rho, mm(J, Jt)))+tr(mm(rho, mm(Jt, J)))
        m1 = tr(mm(mm(mm(A, J), B), Jt))
        m2 = tr(mm(mm(mm(B, J), A), Jt))
        energy += F(9, 4*(1+z))*(pure-zroot**2*m1-zroot*m2)
    alpha = iv(F(255, 1456))/LOG2
    return energy-alpha*entropy


def check_real_obstruction():
    Js, P = car(2)
    H = add(kron(I, X), add(scale(F(3, 20), kron(X, I)), scale(F(1, 5), kron(Z, X))))
    assert transpose(H) == H
    assert mm(mm(P, H), P) == scale(-1, H)
    assert tr(mm(H, H)) == F(17, 4)
    assert [hs2(comm(H, J)) for J in Js] == [F(41, 100), F(217, 50)]
    assert hs2(comm(H, kron(I, e))) == F(104, 25)
    assert hs2(comm(H, Js[1]))-hs2(comm(H, kron(I, e))) == F(9, 50)
    # Characteristic polynomial from the minimal factorization.
    assert mm(sub(power(H, 2), scale(F(25, 16), eye(4))),
              sub(power(H, 2), scale(F(9, 16), eye(4)))) == scale(0, H)
    A = F(41, 100)*F(136, 375)+F(217, 50)*F(260, 4097)
    curvature = 4*(F(20, 19)**3*A-F(17, 16)*F(20, 21))
    assert A == F(16289968, 38409375)
    assert curvature == F(-30523688719, 14753194575) and curvature < -1
    assert F(6, 5)**4 > 2
    assert LOG2.hi < F(7, 10)
    assert F(255, 1456)/LOG2.hi > F(1, 4)
    phizero = iv(F(9, 4)*(1-F(1, 3)-F(136, 4097)))
    phizero -= (iv(F(255, 1456))/LOG2)*(log_interval(F(36873))-F(19, 2)*LOG2)
    assert phizero.lo > F(43, 100) and phizero.hi < F(9, 20)
    t = F(1, 100)
    phit = field_native(t)
    assert phit.lo > F(21, 50)
    assert (phizero-phit).lo > t*t/2
    assert F(43, 100)-F(17, 38000) == F(16323, 38000) > F(21, 50)
    def outward(v):
        den = 10**15
        lower = (v.lo.numerator*den)//v.lo.denominator
        upper = -((-v.hi.numerator*den)//v.hi.denominator)
        return [str(F(lower, den)), str(F(upper, den))]
    return {
        'uniform_native_phi3_outward_rational': outward(phizero),
        't_1_over_100_native_phi3_outward_rational': outward(phit),
        'curvature_upper_exact': str(curvature),
        'uniform_native_phi3_enclosure': [str(float(phizero.lo)), str(float(phizero.hi))],
        't_1_over_100_native_phi3_enclosure': [str(float(phit.lo)), str(float(phit.hi))],
        'pinch_raise_lower_exact_comparison': '(Phi3(I/4)-Phi3(rho(1/100))) > 1/20000',
        'all_comparisons_use_exact_rational_intervals': True,
        'decimal_displays_are_diagnostic_only': True,
    }


def main():
    count = check_lift()
    result = {'PASS': True, 'lift_exact_fixtures': count, 'real_obstruction': check_real_obstruction(),
              'continuum_proofs': 'proof.txt; integer fixtures do not establish the real exponent band'}
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
