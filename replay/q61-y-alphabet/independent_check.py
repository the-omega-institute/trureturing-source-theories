"""Independent native-matrix checks for the proposed Theory section 211.

Standard library only. Imports no author or recovered replay. The 9743-arc
optimizer certificate belongs to replay.py and is not repeated here.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering


@total_ordering
@dataclass(frozen=True)
class Q:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    @staticmethod
    def co(x): return x if isinstance(x, Q) else Q(x)
    def __add__(self, x):
        x = Q.co(x); return Q(self.a+x.a, self.b+x.b)
    __radd__ = __add__
    def __neg__(self): return Q(-self.a, -self.b)
    def __sub__(self, x): return self+-Q.co(x)
    def __rsub__(self, x): return Q.co(x)+-self
    def __mul__(self, x):
        x = Q.co(x)
        return Q(self.a*x.a+2*self.b*x.b, self.a*x.b+self.b*x.a)
    __rmul__ = __mul__
    def __truediv__(self, x):
        x = Q.co(x); d = x.a*x.a-2*x.b*x.b
        assert d
        return Q((self.a*x.a-2*self.b*x.b)/d,
                 (self.b*x.a-self.a*x.b)/d)
    def __eq__(self, x):
        x = Q.co(x); return (self.a, self.b) == (x.a, x.b)
    def __lt__(self, x):
        x = self-Q.co(x); a, b = x.a, x.b
        if not a: return b < 0
        if not b: return a < 0
        if (a < 0) == (b < 0): return a < 0
        return a*a < 2*b*b if a > 0 else a*a > 2*b*b


Z, I = Q(), Q(1)
R = ((Z, I, I), (Z, Z, I), (Z, I, Z))
L = ((-I,)*3,)*3


def floor(x):
    if x < 0:
        n = floor(-x)
        return -n if Q(n) == -x else -n-1
    lo, hi = 0, 1
    while Q(hi) <= x: hi *= 2
    while hi-lo > 1:
        m = (lo+hi)//2
        if Q(m) <= x: lo = m
        else: hi = m
    return lo


def ceil(x):
    n = floor(x)
    return n if Q(n) == x else n+1


def row(s, M):
    return tuple(min(s[i]+M[i][j] for i in range(3) if s[i] is not None)
                 for j in range(3))


def product(M, N): return tuple(row(s, N) for s in M)


def matrix(theta, toll, neg=False, swap=False, prep=False):
    h = theta-int(neg); u = (-h/3, 2*h/3, -h/3)
    c = ((Z, min(I, 1-h), I), (-max(Z, -h), Z, I),
         (Z, I if prep else -toll, Z))
    M = tuple(tuple(c[i][j]+u[j]-(10 if prep else 0)
                    for j in range(3)) for i in range(3))
    return (tuple(tuple(M[i][j] for j in (0, 2, 1)) for i in (0, 2, 1))
            if swap else M)


def step(s, M):
    v = row(s, M); g = min(v)
    return tuple(z-g for z in v), g


t, r = Q(0, F(1, 2)), Q(F(1, 10))
p = Q(F(-31, 170), F(13, 102))
b, a = -3*p, Q(F(1, 3))
b1, q, d = Q(F(9, 10)), 1-t, t-r
M = ([matrix(t, r, k) for k in (False, True)]
     + [matrix(b, b+a, k, True) for k in (False, True)]
     + [matrix(b1, b1, k, True) for k in (False, True)])
A = [product(U, R) for U in M]
C = (Z, I, Z)

# Compute p_X by Karp, rather than testing the claimed p as a potential target.
xs, ix, arcs = [(Z, Z, I)], {(Z, Z, I): 0}, []
for S in xs:
    i = ix[S]
    for B in A[:2]:
        T, g = step(S, B)
        if T not in ix: ix[T] = len(xs); xs.append(T)
        arcs.append((i, ix[T], g))
n = len(xs); values = [[Z]*n]
for k in range(n):
    v = [None]*n
    for u, w, g in arcs:
        z = values[-1][u]+g
        v[w] = z if v[w] is None else max(v[w], z)
    values.append(v)
karp = max(min((values[n][j]-values[k][j])/(n-k) for k in range(n))
           for j in range(n))
assert n == 19 and len(arcs) == 38 and karp == p

period = [2]*16+[5]
P = tuple(tuple(Z if i == j else None for j in range(3)) for i in range(3))
for k in period:
    P = product(product(P, M[k]), R)
eta = Q(F(-1471, 8670), F(104, 867))
assert row(C, P) == tuple(z+17*eta for z in C)
assert all(P[i][j] >= 17*eta+C[j]-C[i] for i in range(3) for j in range(3))
delta = eta-p
assert delta > 0 and (1-b1)/3-p == 17*delta
assert 15*b < Q(F(1, 10)) <= 16*b < 1-d
assert a < d < 1-16*b

# Literal counts and preparation elimination in the enlarged original graph.
preps = ([matrix(t, r, k, prep=True) for k in (False, True)]
         + [matrix(b, b+a, k, True, True) for k in (False, True)]
         + [matrix(b1, b1, k, True, True) for k in (False, True)]
         + [tuple(tuple(z-10 for z in s) for s in R)])
assert len(M) == 6 and len(preps) == 7
assert len(M)+2 == 8 and len(M)+len(preps)+2 == 15
assert all(len(B) == 3 and all(len(s) == 3 for s in B)
           for B in M+preps+[R, L])
for U in preps:
    assert all(z <= -1 for s in U for z in s)
    assert all(z <= -2 for s in product(U, R) for z in s)
assert all(z > -1 for s in A[1] for z in s)
assert all(sum(M[k][i][i] for i in range(3)) == 0 for k in range(6))
roots = [(Z, Z, Z)]+[tuple(Z if i == j else None for i in range(3))
                     for j in range(3)]
start_checks = 0
for S in roots:
    assert row(S, L) == (-I,)*3 and row(row(S, R), L) == (-I,)*3
    for B in A+[R, L]:
        T = row(S, B); low = min(T)
        assert all(low <= z <= low+1 for z in T)
        start_checks += 1
    for U in M:
        T = row(S, U)
        assert min(row(T, R)) == min(T)

# Entrywise monotonicity and exact period at the full cap endpoint.
for excess in (d, 1-16*b):
    changed = M[:]
    for k in (False, True):
        changed[2+int(k)] = matrix(b, b+excess, k, True)
        assert all(changed[2+int(k)][i][j] <= M[2+int(k)][i][j]
                   for i in range(3) for j in range(3))
    S, gain = C, Z
    for k in period:
        T = row(row(S, changed[k]), R); g = min(T)
        S = tuple(z-g for z in T); gain += g
    assert S == C and gain == 17*eta

# Saturated strict bootstrap at the new closed boundary, including a guard tie.
astar, bi, ai = Q(F(1, 3))+b, b+Q(F(1, 1000)), Q(F(1, 3))-Q(F(1, 1000))
Bplus = product(matrix(b, b+astar, False, True), R)
Bminus = product(matrix(bi, bi+ai, True, True), R)
N = ceil((1-astar)/b); S, gain = C, Z
for _ in range(N): S, g = step(S, Bplus); gain += g
assert S == (Z, I, 1-astar) and gain == N*p
S, g = step(S, Bminus); gain += g
Di = (1-bi)/3-ai-p
assert S == C and gain-(N+1)*p == min(Di, (1+2*bi+b)/3-astar)
assert Di == Q(F(1, 1500)) and gain > (N+1)*p

# Dense physical macros: 44 native Y pairs, never a duration-two surrogate.
e, B = d-a, 44*b
assert Z < e < q and e <= B < I
assert e/q == Q(F(2, 15), F(17, 30))
for z in (t, (t+1-e)/2, 1-e, (2-e)/2):
    S, gain = (Z, z, z-a), Z
    long = z >= 1-e
    word = ([1, 0] if long else [0])+[2]*44
    for k in word: S, g = step(S, A[k]); gain += g
    zz = z+e-(q if long else 0)
    assert S == (Z, zz, zz-a)
    assert gain == -t/3+44*p+(q/3 if long else 0)
    assert 2*len(word) == (92 if long else 90)
for z in (t, (t+1-e)/2):
    _, g = step((Z, z, z-a), A[1])
    assert g == z-a-r-2*q/3

print('PASS independent Karp: 19 X states, 38 arcs, exact p_X')
print('PASS native 34-edge product: row identity and all nine endpoint inequalities')
print('PASS 15 original / 8 core letters, seven preparation dominations,', start_checks, 'first-row checks')
print('PASS strip endpoint, closed bootstrap boundary, dense 90/92-edge macros and gains')
print('No author imports; no floating-point decisions; 9743-arc optimizer replay not duplicated.')
