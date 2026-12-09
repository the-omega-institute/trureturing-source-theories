#!/usr/bin/env python3
"""Exact Pell algebra plus numerical checks of proof.txt's smooth envelope.

Standard library only; no repository reads, simulation, builds or network.
The numerical part is a consistency check, not interval certification.
"""
from fractions import Fraction as Q
import math


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def neg(x):
    return -x[0], -x[1]


def sub(x, y):
    return add(x, neg(y))


def mul(x, y):
    a, b = x
    c, d = y
    return a*c + 2*b*d, a*d + b*c


def scale(x, a):
    return x[0]*a, x[1]*a


def inv(x):
    a, b = x
    den = a*a - 2*b*b
    return a/den, -b/den


def power(x, n):
    if n < 0:
        return power(inv(x), -n)
    ans = Q(1), Q(0)
    while n:
        if n & 1:
            ans = mul(ans, x)
        x = mul(x, x)
        n >>= 1
    return ans


def div(x, y):
    return mul(x, inv(y))


Lq = Q(1), Q(1)
Lpq = Q(1), Q(-1)
Deltaq = Q(0), Q(2)
one = Q(1), Q(0)
for j in range(1, 33):
    E = power(Lq, -2*j)
    for k in (0, -1):
        u = mul(power(neg(Lq), -j), power(Lq, k))
        m, n = -u[1], u[0] - u[1]
        assert m.denominator == n.denominator == 1
        assert mul(power(neg(Lq), j), sub(scale(one, n), scale(Lq, m))) == power(Lq, k)
        v = u[0], -u[1]
        assert div(sub(v, u), Deltaq) == scale(one, m)
        assert div(sub(mul(Lq, v), mul(Lpq, u)), Deltaq) == scale(one, n)
        parity = -1 if (j+k) % 2 else 1
        rhs = add(sub(power(Lq, 1-2*k), scale(E, 2*parity)),
                  mul(mul(Lpq, power(Lq, 2*k)), mul(E, E)))
        assert scale(E, m*n) == div(rhs, mul(Deltaq, Deltaq))
        rhs_phase = div(sub(power(Lq, 1-k),
                            scale(mul(mul(Lpq, power(Lq, k)), E), parity)),
                        Deltaq)
        assert scale(power(Lq, -j), abs(n)) == rhs_phase
print('PASS: 64 frequency pairs and both identities (9.1), exact in Q(sqrt(2)).')


# Rational interval certificate that the quadratic correction is nonzero
# at U=1/2. All assertions in this block use Fraction, no floating point.
def exp_interval(x, N=90):
    assert 0 <= x < 10
    term = total = Q(1)
    for n in range(1, N+1):
        term *= x/n
        total += term
    first_omitted = term*x/(N+1)
    tail = first_omitted/(1-x/(N+2))
    return total, total+tail


sqrt_lo, sqrt_hi = Q(14142, 10000), Q(14143, 10000)
assert sqrt_lo**2 < 2 < sqrt_hi**2
z = Q(1, 3)
Nlog = 20
log_lo = 2*sum((z**(2*n+1)/Q(2*n+1) for n in range(Nlog)), Q(0))
log_hi = log_lo + 2*z**(2*Nlog+1)/(Q(2*Nlog+1)*(1-z*z))
exponent_lo = (3+2*sqrt_lo)*log_lo
exponent_hi = (3+2*sqrt_hi)*log_hi
eta_lo = 1/exp_interval(exponent_hi)[1]
eta_hi = 1/exp_interval(exponent_lo)[0]
assert Q(17, 1000) < eta_lo <= eta_hi < Q(18, 1000)
c_lo, c_hi = Q(121, 50), Q(61, 25)  # 2.42, 2.44
assert c_lo < Q(1, 2)+2*(1-eta_hi)**2
assert Q(1, 2)+2*(1-eta_lo)**2 < c_hi
# pi is inside [0,3.27]. Evaluation at pi gives the lower bound;
# |cos|<=1 gives the upper bound, with BOTH harmonics retained.
d_lo, d_hi = Q(1607, 250), Q(6573, 1000)  # 6.428, 6.573
assert d_lo < Q(13, 2)-4*eta_hi
assert Q(13, 2)+4*eta_hi+2*eta_hi**2 < d_hi


def H_interval(t):
    lo, hi = exp_interval(t)
    return t*(lo-1)/(lo+1), t*(hi-1)/(hi+1)


def sinh_interval(t):
    lo, hi = exp_interval(t)
    return (lo-1/lo)/2, (hi-1/hi)/2


ell_lo = Q(23, 20)
assert H_interval(ell_lo)[1] < c_lo/4
lambda_hi = c_hi/(4*(ell_lo+sinh_interval(ell_lo)[0]))
assert lambda_hi < Q(119, 500)  # 0.238
assert Q(11, 5)+sinh_interval(Q(11, 5))[1] < d_lo/(4*lambda_hi)
assert H_interval(Q(11, 5))[0] > Q(44, 25)
v_lo = 2*Q(44, 25)/d_hi
assert v_lo > Q(107, 200) > Q(1, 2)
print('PASS: rational interval certificate U=1/2 has u_d>0.535>U, so D(U)>0.')

L = 1 + math.sqrt(2)
Lp = 1 - math.sqrt(2)
Delta = 2*math.sqrt(2)
g = 4*math.pi**2
mu = 2*math.sqrt(2)
kappa = Delta**2*math.log(2)/(g*L)
B = 3.27
bcap = B**2/(L*math.log(2))
U = 0.5


def H(t):
    return t*math.tanh(t/2)


def Hp(t):
    return math.tanh(t/2) + t/(2*math.cosh(t/2)**2)


def q0(t):
    return 1/(1+math.exp(t))


def root(fn, val, low=0.0, high=1.0):
    while fn(high) < val:
        high *= 2
    for _ in range(100):
        mid = (low+high)/2
        if fn(mid) < val:
            low = mid
        else:
            high = mid
    return (low+high)/2


def modes(j=None):
    E = 0 if j is None else L**(-2*j)
    ans = []
    for k in (0, -1):
        parity = 1 if j is None or (j+k) % 2 == 0 else -1
        mn = kappa/Delta**2*(L**(1-2*k)-2*parity*E+Lp*L**(2*k)*E**2)
        omega = 2*math.pi*math.sqrt(kappa)/Delta*(L**(1-k)-Lp*parity*L**k*E)
        ans.append((math.exp(-g*mn), omega))
    return ans


def rate_phase(theta, ms):
    x = theta/math.sqrt(L*math.log(2))
    return 2*sum(1+eta*eta-2*eta*math.cos(omega*x) for eta, omega in ms)


def maximize(fn):
    # Bracket all local grid maxima; polish each bracket by golden section.
    N = 2000
    ys = [fn(B*i/N) for i in range(N+1)]
    candidates = [(ys[0], 0.0), (ys[-1], B)]
    ratio = (math.sqrt(5)-1)/2
    for i in range(1, N):
        if ys[i] >= ys[i-1] and ys[i] >= ys[i+1]:
            a, b = B*(i-1)/N, B*(i+1)/N
            x, y = b-ratio*(b-a), a+ratio*(b-a)
            fx, fy = fn(x), fn(y)
            for _ in range(90):
                if fx < fy:
                    a, x, fx = x, y, fy
                    y = a+ratio*(b-a)
                    fy = fn(y)
                else:
                    b, y, fy = y, x, fx
                    x = b-ratio*(b-a)
                    fx = fn(x)
            t = (a+b)/2
            candidates.append((fn(t), t))
    return max(candidates)


def data(c, d, exposure):
    ell = root(H, c*exposure/2)
    lam = c/(4*(ell+math.sinh(ell)))
    td = root(lambda t: t+math.sinh(t), d/(4*lam))
    v = 2*H(td)/d
    fpp = c*c*(1+math.cosh(ell))/(8*Hp(ell)*(ell+math.sinh(ell))**2)
    C = q0(ell)+lam*exposure-q0(td)-lam*v
    D = 0.5*fpp*(exposure-v)**2
    return ell, lam, td, v, C, D, fpp


def envelope(c, d, exposure, alpha):
    def total(u):
        return (1-alpha)*u+alpha*data(c, d, u)[3]
    u = root(total, exposure)
    ell, lam, td, v, *_ = data(c, d, u)
    passive = q0(root(H, c*exposure/2))
    risk = (1-alpha)*q0(ell)+alpha*q0(td)
    assert abs((1-alpha)*u+alpha*v-exposure) < 2e-14
    assert abs(c/(4*(ell+math.sinh(ell)))-d/(4*(td+math.sinh(td)))) < 2e-14
    return passive-risk, u, v


ms = modes()
c = rate_phase(0, ms)
d, theta = maximize(lambda t: rate_phase(t, ms))
ell, lam, td, v, C, D, fpp = data(c, d, U)
assert 2.4302 < c < 2.4303
assert 6.4888 < d < 6.4890
assert 0.1287 < C < 0.1289
assert D > 0
print(f'U={U}: c={c:.15g}, d={d:.15g}, theta_max={theta:.12g}')
print(f'lambda={lam:.15g}, u_d={v:.15g}, C={C:.15g}, D={D:.15g}')

# The two independent directions in the price-identification argument.
t = ell
h = 1e-5


def exit_values(a, bb):
    den = math.expm1(a+bb)
    e0, e1 = math.expm1(a)/den, math.expm1(bb)/den
    return (e0+e1)/2, 2/c*(a-(a+bb)*e0), 2/c*(bb-(a+bb)*e1)


rp, m0p, m1p = exit_values(t-h, t+h)
rm, m0m, m1m = exit_values(t+h, t-h)
antider = ((m1p-m0p)-(m1m-m0m))/(2*h)
expected = 4/c*(1-t/math.sinh(t))
assert abs(antider-expected) < 2e-8
assert abs(rp-rm) < 2e-14
print('PASS: asymmetric exposure derivative and nondegenerate two-price directions.')

previous = None
for alpha in (0.04, 0.02, 0.01, 0.005):
    gain, up, vp = envelope(c, d, U, alpha)
    remainder = gain-alpha*C+alpha*alpha*D
    scaled = remainder/alpha**3
    if previous is not None:
        assert abs(scaled-previous) < 0.1
    assert abs(scaled) < 1
    previous = scaled
    print(f'alpha={alpha:g}: allocated u={up:.12g}, v={vp:.12g}; '
          f'(gain-alpha*C+alpha^2*D)/alpha^3={scaled:.8g}')

for j in (4, 5, 6, 7, 8):
    row = modes(j)
    cj = rate_phase(0, row)
    dj, _ = maximize(lambda t: rate_phase(t, row))
    Cj, Dj = data(cj, dj, U)[4:6]
    E = L**(-2*j)
    assert abs(Cj-C) < 100*E
    assert abs(Dj-D) < 100*E
    print(f'j={j}: (C_j-C)/E_j={(Cj-C)/E:.9g}, '
          f'(D_j-D)/E_j={(Dj-D)/E:.9g}')

nu = 4*math.log(L)/(g*mu)
assert 0 < nu < 0.5
print(f'Pell exponent nu={nu:.15g}; all numerical consistency checks passed.')
