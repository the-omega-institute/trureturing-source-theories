from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import isqrt
import hashlib
import json
from pathlib import Path


@dataclass(frozen=True)
class Q:
    p: F = F(0)
    q: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'p', F(self.p))
        object.__setattr__(self, 'q', F(self.q))

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Q) else Q(x)

    def __add__(self, x):
        x = Q.coerce(x)
        return Q(self.p + x.p, self.q + x.q)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.p, -self.q)

    def __sub__(self, x):
        return self + -Q.coerce(x)

    def __rsub__(self, x):
        return Q.coerce(x) - self

    def __mul__(self, x):
        x = Q.coerce(x)
        return Q(self.p*x.p + 2*self.q*x.q, self.p*x.q + self.q*x.p)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = Q.coerce(x)
        norm = x.p*x.p - 2*x.q*x.q
        assert norm
        return self * Q(x.p/norm, -x.q/norm)

    def __rtruediv__(self, x):
        return Q.coerce(x) / self

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out, base = Q(1), self
        while n:
            if n & 1:
                out = out * base
            base = base * base
            n //= 2
        return out

    def sign(self):
        if not self.q:
            return (self.p > 0) - (self.p < 0)
        if not self.p:
            return (self.q > 0) - (self.q < 0)
        if (self.p > 0) == (self.q > 0):
            return 1 if self.p > 0 else -1
        norm = self.p*self.p - 2*self.q*self.q
        return ((norm > 0) - (norm < 0)) * (1 if self.p > 0 else -1)

    def __lt__(self, x):
        return (self - x).sign() < 0

    def __le__(self, x):
        return (self - x).sign() <= 0

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def floor(self):
        ends = (self.p + self.q, self.p + 2*self.q)
        lo, hi = min(ends).__floor__(), max(ends).__floor__() + 1
        while hi - lo > 1:
            mid = (lo + hi)//2
            if Q(mid) <= self:
                lo = mid
            else:
                hi = mid
        return lo


t = Q(0, 1)
a, b, L = t-1, 1-t/2, t/2
cm, cp, lam, h = (2-t)/4, (2+t)/4, (t-1)/8, t/4
eta, beta, tau = a, t+1, (t-1)**2
zero = Q()


def macro(x, z, e):
    if z == 'P':
        y = min(L, max(a+e, x+a))
        residual = x+a-y
        return y, cm*residual if residual >= zero else cp*(-residual), 2
    if z == 'Q':
        return max(zero, x-b), cp*max(zero, b-x), 2
    return zero, 1+cm*x, 1


def canonical(x, e):
    assert x >= e
    return macro(x, 'P' if x < b else 'Q', e)[0]


def return_arcs(e):
    roots = [zero, L, a+e]
    arcs, first_hits = [], []
    for si, s in enumerate(roots):
        x, j = s, 0
        while True:
            choices = ['r']
            if x <= e:
                choices.append('P')
            elif x >= b:
                choices.append('P')
            if x <= b:
                choices.append('Q')
            for z in choices:
                y, cost, d = macro(x, z, e)
                arcs.append((si, roots.index(y), 2*j+d, cost))
            if x < e:
                first_hits.append(j)
                break
            x, j = canonical(x, e), j+1
            assert j < 100000
    return roots, arcs, first_hits


def closure(e):
    found = {zero, L, a+e}
    todo = list(found)
    while todo:
        x = todo.pop()
        for z in ('P', 'Q', 'r'):
            y = macro(x, z, e)[0]
            if y not in found:
                found.add(y)
                todo.append(y)
    return found


def lower_certificate(arcs, rho):
    dist = [zero]*3
    for _ in range(2):
        old = dist[:]
        for s, v, d, cost in arcs:
            dist[v] = min(dist[v], old[s]+cost-rho*d)
    assert all(cost-rho*d+dist[s]-dist[v] >= zero
               for s, v, d, cost in arcs)


def physical_check(x, z, e):
    params = {
        'p1': (a, lam+h*a+Q(F(1,7)), zero, Q(1)),
        'p2': (zero, lam-Q(F(1,7)), a+e, L),
        'q1': (-b, lam-h*b-Q(F(1,11)), zero, Q(1)),
        'q2': (zero, lam+Q(F(1,11)), zero, a),
        'r': (zero, lam-1, zero, zero),
    }
    word = {'P': ['p1', 'p2'], 'Q': ['q1', 'q2'], 'r': ['r']}[z]
    v = ((x-Q(F(1,2)))/2, -(x-Q(F(1,2)))/2)
    for edge in word:
        d, g, lo, hi = params[edge]
        mat = [[g+d/2, g+d/2+Q(F(1,2))-lo],
               [g-d/2+hi-Q(F(1,2)), g-d/2]]
        v = tuple(min(v[i]+mat[i][j] for i in range(2)) for j in range(2))
    y, cost, duration = macro(x, z, e)
    assert v[0]-v[1]+Q(F(1,2)) == y
    assert (v[0]+v[1])/2 == duration*lam+h*(y-x)-cost
    assert min(v) == (v[0]+v[1])/2-abs(y-Q(F(1,2)))/2


results = {'arithmetic': 'exact rational pairs; signs by rational squaring'}
e, rho = Q(F(1,4)), (5*t-7)/16
chains = [[zero], [L, a, a-b], [a+e, a+e-b, a+e-2*b],
          [Q(F(1,2)), Q(F(1,2))-b]]
Dorig = [zero, (-10+7*t)/16, zero, zero]
D = {x: ds-2*j*rho for chain, ds in zip(chains, Dorig)
     for j, x in enumerate(chain)}
assert len(D) == 9
expected = [[1-9*t/16], [zero, zero, (19-13*t)/8],
            [zero, zero, (25-17*t)/8], [zero, (30-21*t)/16]]
for chain, wanted in zip(chains, expected):
    actual = []
    for x in chain:
        residuals = []
        for z in ('P', 'Q', 'r'):
            y, c, d = macro(x, z, e)
            assert y in D
            residuals.append(c-rho*d+D[x]-D[y])
            physical_check(x, z, e)
        assert min(residuals) >= zero
        actual.append(min(residuals))
    assert actual == wanted
assert macro(macro(L, 'Q', e)[0], 'P', e)[0] == L
assert macro(a, 'P', e)[1] == 4*rho
results['plateau'] = {'phases': 9, 'all_macro_inequalities': 27,
                      'all_literal_matrix_macro_checks': 27, 'status': 'pass'}

endpoint_checks = 0
for e in [Q(F(1,4)), Q(F(1,20)), Q(F(1,2))-a, 2*a-L, b*tau]:
    assert zero < e < b
    assert macro(e, 'P', e) == (a+e, zero, 2)
    assert macro(b, 'P', e) == (L, zero, 2)
    assert macro(b, 'Q', e) == (zero, zero, 2)
    assert macro(Q(F(1,2)), 'P', e)[0] == L
    assert macro(a, 'P', e)[0] == L
    for x in [zero, L, e, b, 1-a, Q(F(1,2))]:
        for z in ('P', 'Q', 'r'):
            physical_check(x, z, e)
            endpoint_checks += 1
results['endpoint_literal_matrix_checks'] = endpoint_checks

qn, pn = [0, 2], [-1, 1]
for _ in range(6):
    qn.append(6*qn[-1]-qn[-2])
    pn.append(6*pn[-1]-pn[-2])
pell = []
for n in range(1, 7):
    q, p = qn[n], pn[n]
    m, k = (qn[n+1]-q)//2, (pn[n+1]-p)//2
    delta, d = L*tau**n, eta*L*tau**n
    assert q*a-p*L == delta and k*L-m*a == d
    assert q*k-p*m == 1 and q*delta == (1-tau**(2*n))/4
    assert beta < Q(F(m,q)) <= Q(F(5,2))
    row = {'n': n, 'q': q, 'm': m}
    if n <= 5:
        residues = [(i, i*a-((i*a/L).floor())*L) for i in range(1, q)]
        imin, vmin = min(residues, key=lambda pair: pair[1])
        assert imin == 3*q-m and vmin == (2+t)*delta
        row['all_positive_residues'] = q-1
    if 2 <= n <= 4:
        sectors = [t+Q(F(1,1000)), Q(2), Q(3), 2+t]
        sector_rows = []
        for s in sectors:
            e = s*delta
            assert zero < e < b
            x, loss = L, zero
            for j in range(q):
                z = 'P' if j == q-1 else ('P' if x < b else 'Q')
                y, cost, dur = macro(x, z, e)
                if j < q-1:
                    assert cost == zero
                else:
                    assert x == b+delta
                x, loss = y, loss+cost
            assert x == L and loss == cm*delta
            roots, arcs, hits = return_arcs(e)
            assert hits[0] == 0 and hits[1] <= q and hits[2] <= m-q-1
            count = len(closure(e))
            assert count <= m+2
            lower_certificate(arcs, cp*d/(2*m))
            sector_rows.append({'s': [str(s.p), str(s.q)],
                                'reset_closure': count, 'all_return_arcs': len(arcs),
                                'first_hole_indices': hits})
        row['sector_tests'] = sector_rows
    pell.append(row)
results['pell'] = pell


def norm_sign_check(U, V, M):
    f = Q(U, V)
    if f != zero:
        assert abs(f) >= Q(F(1,3*M))
    bits = (20*M*M).bit_length()+1
    den = 1 << bits
    approx = F(isqrt(2*den*den), den)
    assert zero < t-Q(approx) < Q(F(1,20*M*M))
    fa = U+V*approx
    tol = F(1,10*M)
    assert (f >= zero) == (fa >= -tol)
    assert (f > zero) == (fa >= tol)
    assert (f <= zero) == (fa <= tol)
    assert (f < zero) == (fa <= -tol)


sign_checks = 0
for U, V in product(range(-40,41), repeat=2):
    norm_sign_check(U, V, 40)
    sign_checks += 1
norm_sign_check(0, 0, 1)
U, V = 1, 0
for _ in range(100):
    U, V = 3*U+4*V, 2*U+3*V
    norm_sign_check(U, -V, max(U,V))
    norm_sign_check(-U, V, max(U,V))
    sign_checks += 2
results['rationalized_signs'] = {'exhaustive_and_Pell_near_zero_cases': sign_checks+1,
                                 'strict_weak_zero_four_comparisons': 'pass'}

for relative in ['../next-q61-positive-clipping-family-audit-20261203/proof.txt',
                 '../next-q61-perturbed-exact-anchor-20261203/positive-clipping-parameter-family.txt',
                 '../next-q61-perturbed-exact-anchor-20261203/proof.txt']:
    results.setdefault('source_sha256', {})[relative] = hashlib.sha256(Path(relative).read_bytes()).hexdigest()
Path('audit-results.json').write_text(json.dumps(results, indent=2)+'\n')
print(json.dumps({'status': 'pass', 'plateau': results['plateau'],
                  'endpoint_literal_matrix_checks': endpoint_checks,
                  'pell_n': [r['n'] for r in pell],
                  'sector_sandwich_tests': sum(len(r.get('sector_tests', [])) for r in pell),
                  'rationalized_signs': results['rationalized_signs']}, indent=2))
