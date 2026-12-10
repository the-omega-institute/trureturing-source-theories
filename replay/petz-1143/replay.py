#!/usr/bin/env python3
"""One exact rational replay of the physical collapse obstruction.

Only standard-library rational arithmetic enters assertions. Decimal output
is for reading; replay.json retains exact interval endpoints. No sampling is
used to establish the asymptotic theorem, which is proved in proof.txt.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


@dataclass(frozen=True)
class G:
    r: F = F(0)
    i: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'r', F(self.r))
        object.__setattr__(self, 'i', F(self.i))

    @staticmethod
    def cast(x):
        return x if isinstance(x, G) else G(x)

    def __add__(self, x):
        x = self.cast(x)
        return G(self.r+x.r, self.i+x.i)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.r, -self.i)

    def __sub__(self, x):
        return self + (-self.cast(x))

    def __rsub__(self, x):
        return self.cast(x) - self

    def __mul__(self, x):
        x = self.cast(x)
        return G(self.r*x.r-self.i*x.i, self.r*x.i+self.i*x.r)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = self.cast(x)
        return self*x.conj()*(1/(x.r*x.r+x.i*x.i))

    def conj(self):
        return G(self.r, -self.i)


def diag(xs):
    return [[G(x) if j == k else G() for k in range(len(xs))]
            for j, x in enumerate(xs)]


def adj(a):
    return [[a[j][i].conj() for j in range(len(a))]
            for i in range(len(a[0]))]


def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def scale(a, z):
    return [[v*z for v in row] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def kron(a, b):
    return [[a[i][j]*b[k][l] for j in range(len(a[0]))
             for l in range(len(b[0]))] for i in range(len(a))
            for k in range(len(b))]


def ptr_e(a):
    return [[sum(a[2*i+e][2*j+e] for e in range(2))
             for j in range(2)] for i in range(2)]


def ptr_b(a):
    return [[sum(a[2*b+i][2*b+j] for b in range(2))
             for j in range(2)] for i in range(2)]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def log_unit_bounds(x, terms=40):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    total = sum((2*z**(2*j+1)/F(2*j+1) for j in range(terms)), F(0))
    tail = 2*z**(2*terms+1)/(F(2*terms+1)*(1-z*z))
    return total, total+tail


def log_bounds(x):
    assert x > 0
    shift = 0
    while x < 1:
        x *= 2
        shift -= 1
    while x > 2:
        x /= 2
        shift += 1
    lo, hi = log_unit_bounds(x)
    l2, u2 = log_unit_bounds(F(2))
    return ((lo+shift*l2, hi+shift*u2) if shift >= 0 else
            (lo+shift*u2, hi+shift*l2))


def neglog1m_bounds(x, terms=40):
    assert 0 < x < 1
    lo = sum((x**j/F(j) for j in range(1, terms+1)), F(0))
    return lo, lo+x**(terms+1)/(F(terms+1)*(1-x))


def rational_pair(xs):
    return [str(x) for x in xs]


def replay(n, exponent):
    # Pythagorean parametrization makes sqrt(1-t^2) exactly rational.
    h = F(1, 2**n)
    t, c = 2*h/(1+h*h), (1-h*h)/(1+h*h)
    assert c > 0 and c*c == 1-t*t and t < F(1, 16)
    eps = t**4
    normal = 1+eps*eps
    mu = 1/(1+t**exponent)
    nu = t**exponent*mu
    root_mu_nu = t**(exponent//2)*mu
    assert root_mu_nu**2 == mu*nu
    a, b = F(4, 5), F(1, 5)
    phase = G(F(3, 5), F(4, 5))
    assert phase*phase.conj() == G(1)
    p, tau = diag([a, b]), diag([mu, nu])
    q = diag([eps*eps/normal, 1/normal])
    rho = kron(p, tau)
    base = kron(q, tau)
    sigma = [row[:] for row in base]
    sigma[0][3] = phase.conj()*eps*t*root_mu_nu/normal
    sigma[3][0] = sigma[0][3].conj()
    assert ptr_e(rho) == p and ptr_e(sigma) == q
    assert ptr_b(rho) == tau and ptr_b(sigma) == tau
    assert trace(sigma) == trace(rho) == G(1)
    # The whitened reference increment has its only eigenvalues +/-t.
    assert ((sigma[0][3]*sigma[3][0]) /
            (base[0][0]*base[3][3])) == G(t*t)
    w = [[G(), G()], [phase*root_mu_nu, G()]]
    assert trace(w) == G() and w != adj(w)
    assert w[1][0]*w[1][0].conj() == G(mu*nu)
    u, v = eps*eps*mu, nu
    root_uv = eps*root_mu_nu
    block = [[G(u), phase.conj()*t*root_uv],
             [phase*t*root_uv, G(v)]]
    assert u*v*(1-t*t) > 0
    numerator = add(block, diag([c*root_uv, c*root_uv]))
    denominator = u+v+2*c*root_uv
    # Positive square-root formula: numerator/sqrt(denominator).
    assert mm(numerator, numerator) == scale(block, denominator)
    # Normalization cancels exactly in the actual Petz sandwich.
    active_y = scale(mm(mm(numerator, diag([a/(eps*eps), b])),
                        numerator), 1/denominator)
    A, B = a*mu, b*nu
    d, k = b*eps*eps/a, t**((exponent-8)//2)
    s = k*k
    den = 1+k*k+2*c*k
    y = A*t*k*(1+c*k+d*(k*k+c*k))/den
    z = A*t*t*k*k*(1-d)/den
    assert active_y == [[G(A-z), phase.conj()*y],
                        [phase*y, G(B+z)]]
    Y = diag([A-z, a*nu, b*mu, B+z])
    Y[0][3], Y[3][0] = phase.conj()*y, phase*y
    assert trace(Y) == G(1)
    assert ptr_e(Y) == diag([a-z, b+z])
    assert ptr_b(Y) == diag([mu-z, nu+z])
    # A nonreal environmental basis rotation counterchecks the full
    # environmental marginal identity, including its offdiagonal entries.
    U = [[G(F(3, 5)), G(0, F(4, 5))],
         [G(0, F(4, 5)), G(F(3, 5))]]
    assert mm(adj(U), U) == diag([1, 1])
    V = kron(diag([1, 1]), U)
    tau_rot = mm(mm(U, tau), adj(U))
    rho_rot = mm(mm(V, rho), adj(V))
    sigma_rot = mm(mm(V, sigma), adj(V))
    Y_rot = mm(mm(V, Y), adj(V))
    assert tau_rot[0][1].i != 0
    assert ptr_e(rho_rot) == p and ptr_e(sigma_rot) == q
    assert ptr_b(rho_rot) == tau_rot == ptr_b(sigma_rot)
    assert trace(Y_rot) == G(1)
    assert trace(mm(mm(U, w), adj(U))) == G()
    # Exact squared full trace norms of the traceless active blocks.
    e2 = 4*(y*y+z*z)
    mismatch2 = 4*((t*A-y)**2+z*z)
    # L_phys=A and ||M_phys||_1^2=4 A^2 for the unscaled tangent W.
    L = A
    if s == 1:
        h1lo = h1hi = h2lo = h2hi = F(1, 2)
        loglo, loghi = neglog1m_bounds(t*t)
        delta_lo, delta_hi = (A+B)*loglo/2, (A+B)*loghi/2
        assert y == (A+B)*t/2 and z == (A-B)*(1-c)/2
    else:
        loglo, loghi = log_bounds(s)
        h1lo = s*(s-1-loghi)/(s-1)**2
        h1hi = s*(s-1-loglo)/(s-1)**2
        h2lo, h2hi = 1-h1hi, 1-h1lo
        assert 0 < h1lo <= h1hi < 1
        delta_lo = t*t*(A*h1lo+B*h2lo)
        delta_hi = t*t*(A*h1hi+B*h2hi)/(1-t*t)
        # Check every coefficient of the rational partial fraction identity
        # s/((1+x)^2(s+x)) = alpha/(s+x)-alpha/(1+x)
        #                          + beta/(1+x)^2.
        alpha, beta = s/(s-1)**2, s/(s-1)
        assert alpha-alpha == 0
        assert 2*alpha-alpha*(s+1)+beta == 0
        assert alpha-alpha*s+beta*s == s
    Lfinite_lo, Lfinite_hi = A*h1lo+B*h2lo, A*h1hi+B*h2hi
    assert 0 < delta_lo <= delta_hi
    assert delta_lo >= t*t*Lfinite_lo
    assert delta_hi <= t*t*Lfinite_hi/(1-t*t)
    lower, upper = delta_lo/(t*t*L), delta_hi/(t*t*L)
    residual_sq_ratio = e2/(4*A*A*t*t)
    mismatch_sq_ratio = mismatch2/(t*t*L)
    score_lo, score_hi = e2/delta_hi, e2/delta_lo
    assert score_hi < 4  # These examples do not challenge C(2)=6.
    if exponent == 8:
        assert F(49, 100) < lower <= upper < F(51, 100)
        assert F(24, 100) < residual_sq_ratio < F(26, 100)
        assert F(79, 100) < mismatch_sq_ratio < F(81, 100)
    else:
        assert upper < F(1, 100)
        assert residual_sq_ratio < F(1, 100)
        assert 3 < mismatch_sq_ratio < F(33, 10)
    print(f'exponent={exponent}, h=2^-{n}: '
          f'Delta/(t^2 L) in [{float(lower):.12g}, {float(upper):.12g}], '
          f'e^2/Delta in [{float(score_lo):.12g}, {float(score_hi):.12g}]')
    return dict(n=n, exponent=exponent, t=str(t), epsilon=str(eps),
                mu=str(mu), nu=str(nu), spectral_ratio_s=str(s),
                delta_ratio=rational_pair([lower, upper]),
                residual_squared_ratio=str(residual_sq_ratio),
                mismatch_squared_over_t2L=str(mismatch_sq_ratio),
                actual_score=rational_pair([score_lo, score_hi]),
                exact_matrix_and_complex_marginal_checks='PASS')


if __name__ == '__main__':
    rows = [replay(n, exponent) for exponent in (8, 16)
            for n in (6, 10, 16, 24)]
    out = dict(status='PASS', arithmetic='exact Gaussian rationals and rational log intervals',
               phase='3/5+4i/5', rows=rows,
               replay_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    Path(__file__).with_name('replay.json').write_text(json.dumps(out, indent=2)+'\n')
    print('PASS: 8 exact physical pairs, both original marginals before/after complex rotation,')
    print('actual Petz roots/sandwiches, relative Loewner radius, log intervals, counterchecks.')
