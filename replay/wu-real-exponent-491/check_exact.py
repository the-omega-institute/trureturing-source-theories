#!/usr/bin/env python3
"""Exact replay for the fixed-physical-field, real-exponent Wu orbit.

Standard library only. No floats, files, network, optimizer, or compiler.
All cost identities are Laurent-polynomial identities in a=2^(3/s).
Universal frame geometry and real-variable sign arguments are in proof.txt.
"""
from fractions import Fraction as F
import json
import sys

if sys.flags.optimize:
    raise SystemExit("Assertions must be enabled.")


class L:
    """Finite Laurent polynomials over Q in one indeterminate a."""
    def __init__(self, terms):
        self.t = {k: F(c) for k, c in terms.items() if c}

    @staticmethod
    def of(c):
        return c if isinstance(c, L) else L({0: F(c)})

    def __add__(self, other):
        d = dict(self.t)
        for k, c in L.of(other).t.items():
            d[k] = d.get(k, F(0)) + c
        return L(d)
    __radd__ = __add__

    def __neg__(self):
        return L({k: -c for k, c in self.t.items()})

    def __sub__(self, other):
        return self + -L.of(other)

    def __rsub__(self, other):
        return L.of(other) + -self

    def __mul__(self, other):
        d = {}
        for k, c in self.t.items():
            for j, b in L.of(other).t.items():
                d[k+j] = d.get(k+j, F(0)) + c*b
        return L(d)
    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = L.of(1)
        for _ in range(n):
            out = out*self
        return out

    def __truediv__(self, c):
        return self * (1/F(c))

    def at(self, a):
        a = F(a)
        assert a > 0
        return sum((c*a**k for k, c in self.t.items()), F(0))


def same(x, y):
    assert not (L.of(x)-y).t, (L.of(x)-y).t


def mon(k):
    return L({k: 1})


def car_checks():
    def mul(A, B):
        return [[sum(A[i][k]*B[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    def adj(A):
        return [list(col) for col in zip(*A)]
    def add(A, B):
        return [[A[i][j]+B[i][j] for j in range(4)] for i in range(4)]
    Jw = [[0]*4 for _ in range(4)]
    Jc = [[0]*4 for _ in range(4)]
    Jw[1][0] = Jw[3][2] = 1
    Jc[2][0], Jc[3][1] = -1, 1
    I = [[int(i == j) for j in range(4)] for i in range(4)]
    Z = [[0]*4 for _ in range(4)]
    for J in (Jw, Jc):
        assert mul(J, J) == Z
        assert add(mul(J, adj(J)), mul(adj(J), J)) == I
    assert add(mul(Jw, Jc), mul(Jc, Jw)) == Z
    assert add(mul(Jw, adj(Jc)), mul(adj(Jc), Jw)) == Z
    return True


def main():
    a, ai = mon(1), mon(-1)
    v = a+8*ai
    x = [a, L.of(1), mon(-3), mon(-4)]
    xi = [ai, L.of(1), mon(3), mon(4)]
    m = [F(8), F(1), F(1, 512), F(1, 4096)]
    T = sum(m)
    assert T == F(36873, 4096)
    fc = (mon(4)-1)*(4096-mon(4))*mon(-4)/4095
    fw = fc/4

    # Every quantity below has been divided by g=s*s' / 2 > 0.
    def mode(t, ti, M, f):
        k = (1+M-M*ti-t)/(1+M)-f
        G = [[(M*m[i]+m[j]-M*ti*m[i]*xi[i]*x[j]
               -t*x[i]*m[j]*xi[j])/(1+M)-f*m[i]
              for j in range(4)] for i in range(4)]
        y = [k*b/2 for b in m]
        for i in range(4):
            same(G[i][i], 2*y[i])
        C = [[G[i][j]-y[i]-y[j] for j in range(4)]
             for i in range(4)]
        for i in range(4):
            same(C[i][i], 0)
        return G, y, C

    Gw, yw, w = mode(a, ai, 8, fw)
    Gc, yc, c = mode(mon(4), mon(-4), 4096, fc)
    A, p, h, u = -w[1][0], -c[1][0], -c[2][1], c[3][0]
    q = p/4096
    d4 = A-p-64*h
    d5 = (A-p)/4096
    U = 1314-49*v-9*v**2-v**3
    D = 7927659-117809*v-46089*v**2-9281*v**3
    P = 73*v**3+657*v**2+7737*v-63747
    Z = v**4-32*v**2+128
    gap = (a-1)*(8-a)*ai/7-fw

    same(gap, (9-v)**2*(v**2+18*v+211)/16380)
    same(A, (9-v)**2*(v**2+18*v+211)/4680)
    same(p, 8*(9-v)*(73*v**3+72*v**2-1688*v-1152)/2396745)
    same(h, (9-v)*(v**3+9*v**2+49*v-144)/2396745)
    same(w[2][1], (9-v)*P/2396160)
    same(u-2*h, (9-v)*U/2396745)
    same(d4, (9-v)*D/19173960)
    same(c[0][2], Z*(4097-Z)/2097664)
    same(c[1][3], c[0][2]/8)
    same(c[2][0], 0)
    same(c[3][1], 0)
    same(w[3][2], -A/4096)
    same(c[3][2], -q)

    # Gibbs-frame calibration and the exact constant, without logarithm rounding.
    K = fw*(1+F(1, 4096))+fc*F(9, 4096)
    same(K+sum(yw, L.of(0))+sum(yc, L.of(0)), A*(1+F(1, 4096)))
    same(p+q+64*h+d4+d5, A*(1+F(1, 4096)))
    same(K+Gw[1][0]+Gw[3][2]+Gc[2][0]+Gc[3][1], 0)

    # All 32 dual residuals: no unlisted residual modification.
    sw = [[w[i][j] for j in range(4)] for i in range(4)]
    sc = [[c[i][j] for j in range(4)] for i in range(4)]
    sw[1][0] = sw[1][0]+p+64*h+d4
    sw[3][2] = sw[3][2]+q+d5
    sc[1][0] = sc[1][0]+p
    sc[3][2] = sc[3][2]+q
    sc[2][1] = sc[2][1]+h
    sc[3][0] = sc[3][0]-2*h
    for i in range(4):
        for j in range(4):
            same(sw[i][j], 0 if (i, j) in ((1, 0), (3, 2)) else w[i][j])
            if (i, j) in ((1, 0), (3, 2), (2, 1)):
                same(sc[i][j], 0)
            else:
                same(sc[i][j], u-2*h if (i, j) == (3, 0) else c[i][j])

    # The only inequalities needed by the analytic monotonicity proof.
    vf, vl = F(28, 5), F(38, 5)
    Ufun = lambda t: 1314-49*t-9*t*t-t**3
    Dfun = lambda t: 7927659-117809*t-46089*t*t-9281*t**3
    Pfun = lambda t: 73*t**3+657*t*t+7737*t-63747
    Zfun = lambda t: t**4-32*t*t+128
    assert vf*vf < 32
    assert Ufun(F(15, 2)) == F(147, 8) > 0
    assert Ufun(vl) == -F(2152, 125) < 0
    assert Dfun(vl) == F(37009213, 125) > 0
    assert Pfun(vf) == F(1625461, 125) > 0
    d4_lower = F(7, 5)*Dfun(vl)/19173960
    assert d4_lower > F(1, 50)
    cold02_lower = 128*(4097-Zfun(vl))/2097664
    assert cold02_lower == F(91217, 602500) > F(1, 7)
    # 8/7 <= s <= 8 implies this exact outer rational a-interval.
    al, au = F(22, 17), F(68, 11)
    assert al*au == 8
    assert al**8 < 8
    assert al+8/al == au+8/au == F(1398, 187) < F(15, 2)

    # Conjugate-exponent invariance: a -> 8/a leaves every G cell fixed.
    def conjugate(poly):
        return L({-k: c*F(8)**k for k, c in poly.t.items()})
    for G in (Gw, Gc):
        for row in G:
            for entry in row:
                same(conjugate(entry), entry)
    same(conjugate(fc), fc)

    # Exact failure of this residual at a=5/4; no physical negative state inferred.
    outside = F(5, 4)
    outside_v = outside+8/outside
    outside_residual = (u-2*h).at(outside)
    assert outside_v == F(153, 20)
    assert Ufun(outside_v) == -F(281997, 8000)
    assert outside_residual == -F(845991, 42608800000) < 0
    for expr in (d4, d5, p, h, A, gap, w[2][1], c[0][2]):
        assert expr.at(outside) > 0
    # A real physical cold-flip frame still has positive original deficit there.
    cold_flip = (c[0][2]+c[1][3]).at(outside)/T
    assert cold_flip > 0
    # Pure cold rotations have Delta/g = Z(4097-Z)/(4097^2) sin(theta)^4.
    same((c[0][2]+c[1][3])/T, Z*(4097-Z)/(4097**2))

    # One rational cubic anchor agrees with the pre-existing certificate.
    assert F(9, 4)*A.at(2) == F(639, 416)
    assert F(9, 4)*p.at(2) == F(8496, 53261)
    assert F(9, 4)*h.at(2) == F(207, 106522)
    assert F(9, 4)*(u-2*h).at(2) == F(72, 53261)
    assert F(9, 4)*d4.at(2) == F(2134143, 1704352)

    print(json.dumps({
        "status": "PASS",
        "arithmetic": "fractions.Fraction, Laurent polynomial identities; no floating point",
        "signed_CAR": car_checks(),
        "directed_residuals_checked_symbolically": 32,
        "scope": "All complex frames of the fixed physical Gibbs spectrum; v <= v_star",
        "v_star": "unique positive zero of v^3+9v^2+49v-1314",
        "root_bracket": ["15/2", "38/5"],
        "included_exponent_interval": ["8/7", "8"],
        "uniform_bounds_after_dividing_by_g": {
            "d4_strict_lower": str(d4_lower),
            "d4_claim": "1/50",
            "d5_claim": "1/204800",
            "cold02_strict_lower": str(cold02_lower),
            "cold02_claim": "1/7"
        },
        "certificate_failure": {
            "a": str(outside), "v": str(outside_v),
            "exponent_exact": "3 log(2)/log(5/4)",
            "cold30_residual_over_g": str(outside_residual),
            "all_other_scalar_tests_still_pass_at_this_point": True,
            "physical_cold_flip_deficit_over_g": str(cold_flip),
            "physical_counterexample_claimed": False
        },
        "kernel_or_Lean_verification": False
    }, indent=2))


if __name__ == "__main__":
    main()
