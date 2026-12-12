#!/usr/bin/env python3
"""Exact rational interval certificate. Standard library only; no float math."""
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal, localcontext, ROUND_FLOOR, ROUND_CEILING
import json

GRID = 10**60


class I:
    def __init__(self, lo=0, hi=None):
        if isinstance(lo, I):
            self.lo, self.hi = lo.lo, lo.hi
            return
        lo, hi = F(lo), F(lo if hi is None else hi)
        assert lo <= hi
        self.lo = F((lo * GRID).__floor__(), GRID)
        self.hi = F((hi * GRID).__ceil__(), GRID)

    def __add__(self, other):
        other = I(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -I(other)

    def __rsub__(self, other):
        return I(other) + -self

    def __mul__(self, other):
        other = I(other)
        products = [a * b for a in (self.lo, self.hi)
                    for b in (other.lo, other.hi)]
        return I(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = I(other)
        assert other.lo > 0 or other.hi < 0
        return self * I(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return I(other) / self

    def sq(self):
        if self.lo >= 0:
            return I(self.lo**2, self.hi**2)
        if self.hi <= 0:
            return I(self.hi**2, self.lo**2)
        return I(0, max(self.lo**2, self.hi**2))

    def sqrt(self):
        assert self.lo >= 0
        def floor_root(x):
            return isqrt((x.numerator * GRID**2) // x.denominator)
        return I(F(floor_root(self.lo), GRID),
                 F(floor_root(self.hi) + 1, GRID))

    def log(self):
        assert self.lo > 0
        return I(log_point(self.lo).lo, log_point(self.hi).hi)

    def inside(self, lo, hi):
        return F(lo) < self.lo <= self.hi < F(hi)

    def strings(self, digits=42):
        def endpoint(x, rounding):
            with localcontext() as ctx:
                ctx.prec = digits
                ctx.rounding = rounding
                return str(Decimal(x.numerator) / Decimal(x.denominator))
        return [endpoint(self.lo, ROUND_FLOOR),
                endpoint(self.hi, ROUND_CEILING)]


def log_reduced(x):
    """1 <= x <= 2. atanh series plus a rational geometric tail."""
    assert 1 <= x <= 2
    y = I((x - 1) / (x + 1))
    y2, power, total = y.sq(), y, I(0)
    terms = 80
    for j in range(terms):
        total += power / (2 * j + 1)
        power *= y2
    remainder = F(2, (2 * terms + 1) * 3**(2 * terms + 1)) / F(8, 9)
    return 2 * total + I(0, remainder)


LOG2 = log_reduced(F(2))


def log_point(x):
    assert x > 0
    k = 0
    while x < 1:
        x *= 2
        k -= 1
    while x > 2:
        x /= 2
        k += 1
    return log_reduced(x) + k * LOG2


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def partial_env(a, n):
    return [[sum(a[i*n+k][j*n+k] for k in range(n))
             for j in range(2)] for i in range(2)]


def block(s, u, eta):
    """Reference [[1,eta],[eta,s]], source diag(1,u), likelihood .1,2."""
    s, u, eta = I(s), I(u), I(eta)
    determinant = s - eta.sq()
    assert determinant.lo > 0
    root_det = determinant.sqrt()
    denominator = (1 + s + 2*root_det).sqrt()
    G = [[(1+root_det)/denominator, eta/denominator],
         [eta/denominator, (s+root_det)/denominator]]
    Y = matmul(matmul(G, [[I(F(1,10)), I(0)], [I(0), I(2)]]), G)
    H = [[I(int(i == j)) * ([I(1), u][i]) - Y[i][j]
          for j in range(2)] for i in range(2)]
    discriminant = ((H[0][0]-H[1][1]).sq()+4*H[0][1].sq()).sqrt()
    eig = [(trace(H)-discriminant)/2, (trace(H)+discriminant)/2]
    if eig[0].lo > 0:
        norm = trace(H)
    else:
        assert eig[0].hi < 0 < eig[1].lo
        norm = discriminant
    ds = ((1-s).sq()+4*eta.sq()).sqrt()
    lm, lp = (1+s-ds)/2, (1+s+ds)/2
    log_lm, log_lp = lm.log(), lp.log()
    slope = (log_lp-log_lm)/ds
    intercept = (lp*log_lm-lm*log_lp)/ds
    log_s00, log_s11 = intercept+slope, intercept+slope*s
    entropy = u*u.log() - log_s00-u*log_s11
    return norm, entropy, Y, eig


def physical_checks():
    # Retained-first order in both the four-dimensional tail and full carrier.
    eta = F(1, 1000)
    U = [[F(0) for _ in range(4)] for _ in range(4)]
    S = [[F(0) for _ in range(4)] for _ in range(4)]
    for k, x in enumerate([1, 1, F(7,100), F(193,100)]):
        U[k][k] = F(x)
    for k, x in enumerate([1, 1, F(1,50), F(99,50)]):
        S[k][k] = F(x)
    S[0][2] = S[2][0] = eta
    S[1][3] = S[3][1] = -eta
    assert partial_env(U, 2) == partial_env(S, 2) == [[2,0],[0,2]]
    # Both matrices lie strictly between (1-epsilon)I and (1+epsilon)I.
    epsilon = F(99,100)
    assert all(1-epsilon < U[k][k] < 1+epsilon for k in range(4))
    for s in (F(1,50), F(99,50)):
        for a, b in ((epsilon, s-1+epsilon),
                     (epsilon, 1+epsilon-s)):
            assert a > 0 and b > 0 and a*b-eta**2 > 0
    theta, bias = F(1,100), F(1,1000)
    P, Q, L = [F(1,19),F(18,19)], [F(10,19),F(9,19)], [F(1,10),F(2)]
    A, B = [p-theta/2 for p in P], [q-theta/2 for q in Q]
    assert min(A+B) > 0 and sum(A) == sum(B) == 1-theta
    rho, sigma = [[[F(0) for _ in range(8)] for _ in range(8)]
                  for _ in range(2)]
    for i in range(2):
        for e, prob in enumerate([1-bias, bias]):
            rho[4*i+e][4*i+e] = A[i]*prob
            sigma[4*i+e][4*i+e] = B[i]*(1-prob)
        for j in range(2):
            for a in range(2):
                for b in range(2):
                    rho[4*i+2+a][4*j+2+b] = theta*U[2*i+a][2*j+b]/4
                    sigma[4*i+2+a][4*j+2+b] = theta*S[2*i+a][2*j+b]/4
    assert trace(rho) == trace(sigma) == 1
    assert partial_env(rho,4) == [[P[0],0],[0,P[1]]]
    assert partial_env(sigma,4) == [[Q[0],0],[0,Q[1]]]
    assert [P[i]/Q[i] for i in range(2)] == L
    # Exact Kraus certificate for environmental 4 -> 3 keep-plus-one-flag.
    kraus = [[[F(0) for _ in range(4)] for _ in range(3)]
             for _ in range(3)]
    kraus[0][0][0] = kraus[0][1][1] = 1
    kraus[1][2][2] = kraus[2][2][3] = 1
    assert [[sum(K[a][i]*K[a][j] for K in kraus for a in range(3))
             for j in range(4)] for i in range(4)] == [
                 [F(i == j) for j in range(4)] for i in range(4)]
    def compress(X):
        return [[sum(K[a][x]*X[4*i+x][4*j+y]*K[b][y]
                     for K in kraus for x in range(4) for y in range(4))
                 for j in range(2) for b in range(3)]
                for i in range(2) for a in range(3)]
    rhoT, sigmaT = compress(rho), compress(sigma)
    assert partial_env(rhoT,3) == partial_env(rho,4)
    assert partial_env(sigmaT,3) == partial_env(sigma,4)
    for i in range(2):
        assert rhoT[3*i+2][3*i+2] == sigmaT[3*i+2][3*i+2] == theta/2
        for p in (1-bias, bias):
            # Signs giving the exact head residual norm.
            if p > F(1,2):
                assert A[i]*p - L[i]*B[i]*(1-p) > 0
            else:
                assert A[i]*p - L[i]*B[i]*(1-p) < 0
    return theta, bias, P, Q, A, B


def main():
    theta, bias, P, Q, A, B = physical_checks()
    # Nontrivial root of 2 log k = k-1, k>2, for the sharp diagonal constant.
    kl, kh = F(35128,10000), F(35130,10000)
    assert (2*I(kl).log()-kl+1).lo > 0
    assert (2*I(kh).log()-kh+1).hi < 0
    kappa_two = I(2)/I(kl,kh).log()
    assert kappa_two.inside('1.5917','1.5920')
    rare = block(F(1,50), F(7,100), F(1,1000))
    common = block(F(99,50), F(193,100), -F(1,1000))
    v, debit = (rare[0]+common[0])/4, (rare[1]+common[1])/4
    z, local_constant = F(19,20), F(19,18)
    gain = v-z
    assert v.inside('0.96500008617022','0.96500008617024')
    assert debit.inside('0.00958428243124','0.00958428243125')
    assert gain.lo > local_constant*debit.hi
    a_head = (1-2*bias)*(2-theta*F(41,20))
    eT, e = I(a_head+theta*z), a_head+theta*v
    delta = theta*debit
    deltaT = sum(I(A[i])*I(A[i]/B[i]).log() for i in range(2))
    deltaT += (1-theta)*(1-2*bias)*I((1-bias)/bias).log()
    deltaT -= sum(I(P[i])*I(P[i]/Q[i]).log() for i in range(2))
    Delta = deltaT+delta
    surplus = 6*delta-(e+eT)*(e-eT)
    score, scoreT = e.sq()/Delta, eT.sq()/deltaT
    assert deltaT.lo > 0 and delta.lo > 0
    assert surplus.inside('-0.000020482','-0.000020480')
    assert scoreT.hi < score.lo < 1
    # Direct benchmark drift: partial trace of actual root-return versus L/2.
    drift = [[theta*((rare[2][i][j]+common[2][i][j])/4
                      - ([F(1,20),1][i] if i == j else 0))
              for j in range(2)] for i in range(2)]
    assert drift[0][1].lo > 0 or drift[0][1].hi < 0
    output = {'method': 'outward rational grid 10^-60; integer sqrt; '
                        '80-term atanh log series with proved tail',
              'physical_checks': 'PASS: density, support, common marginal, '
                        'epsilon=99/100 bounds, global likelihood, Kraus CPTP',
              'alpha':'9/10','beta':'1','tail_dimension':2,
              'head_dimension':2,'input_environment_dimension':4,
              'output_environment_dimension':3,
              'tail_source_mass':'1/100','tail_return_mass':'21/2000',
              'local_constant':'19/18',
              'intervals': {name:x.strings() for name,x in {
                  'tail_norm_v':v,'tail_debit_D':debit,'tail_gain':gain,
                  'sharp_retained_diagonal_constant_kappa_2':kappa_two,
                  'loss_debit_ratio':gain/debit,
                  'gain_minus_local_constant_D':gain-local_constant*debit,
                  'eT':eT,'e':e,'DeltaT':deltaT,'Delta':Delta,
                  'delta':delta,'coefficient_six_surplus_gain':surplus,
                  'score':score,'scoreT':scoreT,
                  'benchmark_drift_00':drift[0][0],
                  'benchmark_drift_01':drift[0][1],
                  'rare_H_small_eigenvalue':rare[3][0],
                  'common_H_small_eigenvalue':common[3][0]}.items()},
              'verdict':'PASS: finite coherent counterexample, both scores below six'}
    print(json.dumps(output,indent=2))


if __name__ == '__main__':
    main()
