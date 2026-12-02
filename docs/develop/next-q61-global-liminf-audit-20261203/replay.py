"""Independent exact Q(sqrt(2)) endpoint replay. Run: python3 -B replay.py.

No imports of predecessor checkers; no floating point; no file writes.
The symbolic all-n proof is in proof.txt. Finite tests do not replace it.
"""
from fractions import Fraction as F
from functools import total_ordering
from hashlib import sha256
from pathlib import Path


@total_ordering
class K:
    __slots__ = ('p', 'q')

    def __init__(self, p=0, q=0):
        self.p, self.q = F(p), F(q)

    @staticmethod
    def cast(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, x):
        x = K.cast(x)
        return K(self.p + x.p, self.q + x.q)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.p, -self.q)

    def __sub__(self, x):
        return self + -K.cast(x)

    def __rsub__(self, x):
        return K.cast(x) - self

    def __mul__(self, x):
        x = K.cast(x)
        return K(self.p*x.p + 2*self.q*x.q, self.p*x.q + self.q*x.p)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = K.cast(x)
        norm = x.p*x.p - 2*x.q*x.q
        assert norm != 0
        return self * K(x.p/norm, -x.q/norm)

    def __rtruediv__(self, x):
        return K.cast(x) / self

    def __pow__(self, n):
        assert n >= 0
        z, x = K(1), self
        while n:
            if n % 2:
                z = z*x
            x, n = x*x, n//2
        return z

    def sign(self):
        p, q = self.p, self.q
        if p == 0:
            return (q > 0) - (q < 0)
        if q == 0 or (p > 0) == (q > 0):
            return (p > 0) - (p < 0)
        z = p*p - 2*q*q
        return ((z > 0) - (z < 0)) * ((p > 0) - (p < 0))

    def __eq__(self, x):
        x = K.cast(x)
        return self.p == x.p and self.q == x.q

    def __lt__(self, x):
        return (self-x).sign() < 0

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def __hash__(self):
        return hash((self.p, self.q))

    def __repr__(self):
        return f'({self.p})+({self.q})sqrt(2)'


Z, t = K(), K(0, 1)
a, b, L = t-1, 1-t/2, t/2
tau, kap, S = a*a, 2-t, 2+t
cm, cp, h, lam = (2-t)/4, (2+t)/4, t/4, a/8
c0 = cm*tau
stats = dict(certificates=0, arc_inequalities=0, marker_inequalities=0,
             physical_macros=0, signature_comparisons=0, direct_matrix_updates=0,
             direct_periods=0)


def macro(x, action, e):
    if action == 'P':
        y = min(L, max(a+e, x+a))
        R = x+a-y
        return y, cm*R if R >= 0 else -cp*R, 2
    if action == 'Q':
        return max(Z, x-b), cp*max(Z, b-x), 2
    assert action == 'r'
    return Z, 1+cm*x, 1


def physical(x, action, e):
    """Literal two-column minimization, with arbitrary initial mean 0."""
    edges = {
        'P': [(a, lam+h*a+K(F(1, 7)), Z, K(1), K(F(1, 7)), 0),
              (Z, lam-K(F(1, 7)), a+e, L, -K(F(1, 7)), 0)],
        'Q': [(-b, lam-h*b-K(F(1, 11)), Z, K(1), -K(F(1, 11)), 0),
              (Z, lam+K(F(1, 11)), Z, a, K(F(1, 11)), 0)],
        'r': [(Z, lam-1, Z, Z, Z, 1)]}
    v = [(x-K(F(1, 2)))/2, -(x-K(F(1, 2)))/2]
    z, loss = x, Z
    for d, g, lo, hi, dk, marker in edges[action]:
        M = [[g+d/2, g+d/2+K(F(1, 2))-lo],
             [g-d/2+hi-K(F(1, 2)), g-d/2]]
        nv = [min(v[i]+M[i][j] for i in range(2)) for j in range(2)]
        nz = nv[0]-nv[1]+K(F(1, 2))
        assert nz == min(hi, max(lo, z+d))
        R = z+d-nz
        ell = abs(R)/2-h*R+marker
        assert ell >= 0
        assert sum(nv, Z)/2-sum(v, Z)/2 == lam+h*(nz-z)+dk-ell
        z, v, loss = nz, nv, loss+ell
    y, c, duration = macro(x, action, e)
    assert z == y and loss == c and duration == len(edges[action])
    assert min(v) == sum(v, Z)/2-abs(z-K(F(1, 2)))/2
    stats['physical_macros'] += 1
    return y, c, duration


def arcs(e):
    roots = [Z, L, a+e]
    out, hits, ties = [], [], []
    for si, root in enumerate(roots):
        x, j = root, 0
        chain_ties = []
        while True:
            if x == e or x == b:
                chain_ties.append((j, 'e' if x == e else 'b'))
            actions = ['r']
            if x <= e or x >= b:
                actions.append('P')
            if x <= b:
                actions.append('Q')
            for action in actions:
                y, c, duration = macro(x, action, e)
                assert y in roots
                out.append((si, roots.index(y), action, j, c, 2*j+duration))
            if x < e:
                hits.append(j)
                ties.append(chain_ties)
                break
            y, c, duration = macro(x, 'P' if x < b else 'Q', e)
            assert c == 0 and duration == 2
            x, j = y, j+1
            assert j < 100000, 'unexpected chain length'
    return out, hits, ties


def certificate(e, bound, data=None):
    data = arcs(e) if data is None else data
    aa = data[0]
    # Super-source of weight zero to all three roots. Two synchronous
    # passes suffice for shortest simple paths on three vertices.
    D = [Z, Z, Z]
    for _ in range(2):
        new = D[:]
        for i, j, action, age, cost, duration in aa:
            new[j] = min(new[j], D[i]+cost-bound*duration)
        D = new
    for i, j, action, age, cost, duration in aa:
        assert cost-bound*duration+D[i]-D[j] >= 0, (e, i, j, action, age)
        stats['arc_inequalities'] += 1
        stats['marker_inequalities'] += action == 'r'
    stats['certificates'] += 1
    return D


def zero_step(x, e, check=False):
    assert x >= e
    action = 'P' if x < b else 'Q'
    result = physical(x, action, e) if check else macro(x, action, e)
    assert result[1] == 0
    return result[0]


def equality_cycle(e, length, residual):
    x = L
    for _ in range(length-1):
        x = zero_step(x, e, True)
    assert x == b+residual
    y, cost, duration = physical(x, 'P', e)
    assert y == L and cost == cm*residual and duration == 2


def direct_periods(e, length, residual):
    """Actual zero start, P prelude, then two complete physical periods."""
    matrices = {
        'P': [(a, lam+h*a+K(F(1, 7)), Z, K(1)),
              (Z, lam-K(F(1, 7)), a+e, L)],
        'Q': [(-b, lam-h*b-K(F(1, 11)), Z, K(1)),
              (Z, lam+K(F(1, 11)), Z, a)]}
    v = [Z, Z]

    def execute(action):
        nonlocal v
        for d, g, lo, hi in matrices[action]:
            M = [[g+d/2, g+d/2+K(F(1, 2))-lo],
                 [g-d/2+hi-K(F(1, 2)), g-d/2]]
            v = [min(v[i]+M[i][j] for i in range(2)) for j in range(2)]
            stats['direct_matrix_updates'] += 1

    execute('P')
    assert v[0]-v[1]+K(F(1, 2)) == L
    for _ in range(2):
        old = v[:]
        x = L
        for _ in range(length-1):
            act = 'P' if x < b else 'Q'
            y, cost, _ = macro(x, act, e)
            assert cost == 0
            execute(act)
            x = y
            assert v[0]-v[1]+K(F(1, 2)) == x
        assert x == b+residual
        execute('P')
        assert v[0]-v[1]+K(F(1, 2)) == L
        increment = 2*length*lam-cm*residual
        assert all(v[i]-old[i] == increment for i in range(2))
        stats['direct_periods'] += 1


def main():
    target = Path(__file__).with_name('input-proof.txt')
    print('target SHA256', sha256(target.read_bytes()).hexdigest(), flush=True)
    print('exact arithmetic: rational pair, sign by rational squares; no floats', flush=True)
    qs, ps = [0, 2], [-1, 1]
    for _ in range(5):
        qs.append(6*qs[-1]-qs[-2]); ps.append(6*ps[-1]-ps[-2])
    for n in (2, 3, 4):
        q, p = qs[n], ps[n]
        m, k = (qs[n+1]-q)//2, (ps[n+1]-p)//2
        N, delta = q+m, L*tau**n
        d = a*delta
        A, B, Bnext = cm*kap*delta/(2*N), cp*d/(2*m), cp*a*tau*delta/(2*((qs[n+2]-qs[n+1])//2))
        assert q*k-p*m == 1 and q*a-p*L == delta and k*L-m*a == d
        assert A/delta**2 == 2*c0/(1-tau**(2*n+1))
        assert B/delta**2 == 2*cm/(1+tau**(2*n+1))
        assert S*delta == a**(2*n-1)
        # Independently generate all residues by exact rotation.
        rr, x = {}, L
        for i in range(1, N+1):
            y = x+a
            x = y-L if y >= L else y
            rr[i] = x
        assert min(rr[i] for i in range(1, q)) == S*delta == rr[3*q-m]
        assert min(rr[i] for i in range(1, N)) == delta == rr[q]
        assert min(L-rr[i] for i in range(1, m)) == t*delta == L-rr[m-q]
        assert rr[N] == kap*delta and rr[N-1] == b+kap*delta
        for name, s, bound in [('kap', kap, Bnext), ('one', K(1), A),
                               ('sqrt2', t, B), ('S', S, B)]:
            e = s*delta
            data = arcs(e)
            certificate(e, bound, data)
            certificate(e, c0*e*e/(1+e*e), data)
            print('endpoint', n, name, 'holes', data[1], 'ties', data[2],
                  'arcs', len(data[0]), 'potential', certificate(e, bound, data), flush=True)
            for phase in (Z, e, b, L, K(F(1, 2)), 1-a):
                for action in ('P', 'Q', 'r'):
                    physical(phase, action, e)
        # Near both sides of the period-changing endpoints.
        eps = K(F(1, 1000))
        for name, s in [('kap-', kap-eps), ('kap+', kap+eps),
                        ('one-', 1-eps), ('one+', 1+eps),
                        ('sqrt2-', t-eps), ('sqrt2+', t+eps),
                        ('S-', S-eps), ('S+', S+eps)]:
            e = s*delta
            data = arcs(e)
            certificate(e, c0*e*e/(1+e*e), data)
            print('near', n, name, 'holes', data[1], 'arcs', len(data[0]), flush=True)
        for samples, expected in [([kap+eps, K(F(3, 4)), 1-eps], N),
                                  ([1+eps, K(F(6, 5)), t-eps], q)]:
            signatures = []
            for s in samples:
                data = arcs(s*delta)
                assert data[1] == [0, expected, m-1]
                signatures.append([(i, j, act, age, dur) for i, j, act, age, cost, dur in data[0]])
            assert signatures[0] == signatures[1] == signatures[2]
            stats['signature_comparisons'] += 2
        # Full closure at the tied delta anchor, and the literal equality word.
        phases = {Z, L, *rr.values()}
        assert len(phases) == N+2 and a+delta in phases
        for x in phases:
            for action in ('P', 'Q', 'r'):
                assert macro(x, action, delta)[0] in phases
        equality_cycle(delta, N, kap*delta)
        equality_cycle(S*delta, q, delta)
        direct_periods(delta, N, kap*delta)
        direct_periods(S*delta, q, delta)
        # At kap*delta, r_N=e is uncut; the first hole is q_{n+1}.
        e = kap*delta
        x = L
        for i in range(qs[n+1]):
            assert x >= e
            if i == N:
                assert x == e
                assert physical(x, 'P', e)[0] == a+e
            x = zero_step(x, e)
        assert x == tau*delta < e
        # The b tie at sqrt(2)*delta has two distinct zero successors.
        e = t*delta
        x = a+e
        for _ in range(m-q-2):
            x = zero_step(x, e)
        assert x == b
        assert physical(x, 'P', e) == (L, Z, 2)
        assert physical(x, 'Q', e) == (Z, Z, 2)
        print('closure', n, len(phases), 'anchor physical period', 2*N,
              'sharpness physical period', 2*q, flush=True)
    print('PASS', stats, flush=True)


if __name__ == '__main__':
    main()
