"""Independent exact native-matrix audit of useful-plus deletion.

Python standard library; no imports from an author or repository checker.
Finite replays supplement the universal proof. All order tests are exact.
"""
from fractions import Fraction as F
from dataclasses import dataclass
from functools import total_ordering
from collections import deque
from itertools import product as words
import json
import random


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
    def data(self): return [str(self.a), str(self.b)]


Z, I = Q(), Q(1)
R = ((Z, I, I), (Z, Z, I), (Z, I, Z))
L = ((-I,)*3,)*3
C = (Z, I, Z)


def floor(x):
    lo, hi = -1, 1
    while Q(lo) > x: lo *= 2
    while Q(hi) <= x: hi *= 2
    while hi-lo > 1:
        m = (lo+hi)//2
        if Q(m) <= x: lo = m
        else: hi = m
    return lo


def row(s, m):
    return tuple(min(s[i]+m[i][j] for i in range(3)
                     if s[i] is not None and m[i][j] is not None)
                 for j in range(3))


def matmul(m, n): return tuple(row(s, n) for s in m)


def step(s, m):
    v = row(s, m); g = min(v)
    return tuple(z-g for z in v), g


def matrix(t, r, minus=False, swap=False, prep=False):
    h = t-int(minus)
    base = ((Z, min(I, 1-h), I), (-max(Z, -h), Z, I),
            (Z, I if prep else -r, Z))
    shift = (-h/3, 2*h/3, -h/3)
    m = tuple(tuple(base[i][j]+shift[j]-(10 if prep else 0)
                    for j in range(3)) for i in range(3))
    pi = (0, 2, 1) if swap else (0, 1, 2)
    return tuple(tuple(m[i][j] for j in pi) for i in pi)


def native(t, r, ys):
    m = [matrix(t, r, k) for k in (False, True)]
    for b, a in ys:
        m += [matrix(b, b+a, k, True) for k in (False, True)]
    return m, [matmul(u, R) for u in m]


def closure(pair, a, p, J=0):
    states = [(0, C)]; ix = {states[0]: 0}; edges = []; deleted = 0
    for j, s in states:
        u = ix[j, s]
        keep = [0, 1]
        out = row(s, pair[2]); centered = tuple(x-p for x in out)
        useful = s[1] > a and s[2] < s[1]-a
        assert useful == any(centered[k] > s[k] for k in range(3))
        if useful: keep.append(2)
        else:
            assert all(centered[k] <= s[k] for k in range(3))
            deleted += 1
        if j < J: keep += list(range(4, len(pair), 2))
        for e in keep:
            ss, g = step(s, pair[e]); jj = j+int(e >= 4)
            if (jj, ss) not in ix:
                ix[jj, ss] = len(states); states.append((jj, ss))
            edges.append((u, ix[jj, ss], g, e))
        for e in range(3, len(pair), 2):
            ss, g = step(s, pair[e]); assert ss == C
            edges.append((u, 0, g, e))
    return states, edges, deleted


def potential(states, edges, rate):
    n = len(states); v = [Z]*n; adj = [[] for _ in states]
    for u, w, g, e in edges: adj[u].append((w, g-rate))
    queue = deque(range(n)); pending = set(queue)
    updates = 0
    while queue:
        u = queue.popleft(); pending.remove(u)
        for w, g in adj[u]:
            if v[w] < v[u]+g:
                v[w] = v[u]+g; updates += 1
                # This is a replay resource guard, not an algorithmic premise.
                assert updates < n*n
                if w not in pending: queue.append(w); pending.add(w)
    assert all(g+v[u]-v[w] <= rate for u, w, g, e in edges)
    return updates


def xmean(pair):
    states = [(Z, Z, I)]; ix = {states[0]: 0}; arcs = []
    for s in states:
        for e in (0, 1):
            ss, g = step(s, pair[e])
            if ss not in ix: ix[ss] = len(states); states.append(ss)
            arcs.append((ix[s], ix[ss], g, e))
    n = len(states); dp = [[Z]*n]
    for _ in range(n):
        nxt = [None]*n
        for u, w, g, e in arcs:
            val = dp[-1][u]+g
            nxt[w] = val if nxt[w] is None else max(val, nxt[w])
        assert all(x is not None for x in nxt); dp.append(nxt)
    p = max(min((dp[n][v]-dp[k][v])/(n-k) for k in range(n))
            for v in range(n))
    return p, len(states)


def pure_y(b, a):
    N = -floor(-(1-a)/b)
    return max([-b/3]+[-b/3+(I/3-max(1-b-min(k*b, 1-a), a))/(k+1)
                        for k in range(N+1)])


def period(m, w, seed, rate):
    P = tuple(tuple(Z if i == j else None for j in range(3)) for i in range(3))
    for e in w: P = matmul(matmul(P, m[e]), R)
    assert row(seed, P) == tuple(x+len(w)*rate for x in seed)
    assert all(P[i][j] >= len(w)*rate+seed[j]-seed[i]
               for i in range(3) for j in range(3))


def transfer(t, r, ys, m, pair):
    preps = [matrix(t, r, k, prep=True) for k in (False, True)]
    for b, a in ys: preps += [matrix(b, b+a, k, True, True) for k in (False, True)]
    preps += [tuple(tuple(z-10 for z in s) for s in R)]
    assert len(m)+len(preps)+2 == 4*len(ys)+7
    for u in preps:
        assert all(x <= -1 for s in u for x in s)
        assert all(x <= -2 for s in matmul(u, R) for x in s)
    assert all(x > -1 for s in pair[1] for x in s)
    roots = [(Z, Z, Z)]+[tuple(Z if i == j else None for i in range(3)) for j in range(3)]
    for s in roots:
        assert row(s, L) == (-I,)*3 and row(row(s, R), L) == (-I,)*3
        for u in pair:
            ss, g = step(s, u)
            assert ss[0] == Z and all(Z <= x <= I for x in ss)
        for u in m: assert min(row(s, u)) == min(row(row(s, u), R))


def deletion(pair, a, p, word):
    s, ss = C, C
    n = kept = 0; deleted = 0
    for e in word:
        useful = ss[1]-ss[0] > a and ss[2]-ss[0] < ss[1]-ss[0]-a
        s = tuple(x-p for x in row(s, pair[e])); n += 1
        if e != 2 or useful:
            ss = tuple(x-p for x in row(ss, pair[e])); kept += 1
        else: deleted += 1
        assert all(ss[i] >= s[i] for i in range(3))
    assert n-kept == deleted
    assert tuple(x-min(s) for x in s) == C
    assert tuple(x-min(ss) for x in ss) == C
    d, dd = min(s), min(ss)
    assert dd >= d
    if d >= 0: assert dd/kept >= d/n  # includes equality at p
    # Compare every renewal to a retained upper rate without assuming G>mp.
    lam = p+max(Z, dd/kept)
    assert p+d/n <= lam
    return deleted


def cuts(pair, t, r, b, a):
    q, d = 1-t, t-r; count = 0
    for x in {Z, I, a, q, t, Q(F(1, 2))}:
        for y in {Z, I, x+r, max(Z, x-a), Q(F(1, 2))}:
            if not Z <= y <= I: continue
            s = (Z, x, y)
            for e in (0, 1):
                u = min(x, y-r)
                if e == 0: expect, gain = (Z, min(x+t, I, y+d), y), -t/3
                else:
                    beta = max(Z, q-u)
                    expect, gain = (Z, max(u-q, Z), min(I, y+beta)), q/3-beta
                assert step(s, pair[e]) == (expect, gain); count += 1
            if x > a and y < x-a:
                ss, g = step(s, pair[2]); assert g == -b/3
                assert ss == (Z, x, min(y+b, x-a))
                xx, yy = ss[1:]
                assert xx > yy-r
                assert step(ss, pair[0])[0] == (Z, min(I, yy+d), yy)
                assert step(ss, pair[1])[0] == (Z, max(yy+d-1, Z), max(yy, 1-d))
    return count


def dense(pair, t, r, b, a):
    e, q = t-r-a, 1-t
    assert Z < e < q and e <= b
    assert e/q == Q(F(-2, 5), F(3, 10))
    for z in (t, (t+1-e)/2, 1-e, I):
        for long in (False, True):
            if (not long and z > 1-e) or (long and z < 1-e): continue
            s = (Z, z, z-a); gain = Z
            w = [1, 0, 2] if long else [0, 2]
            for k in w: s, g = step(s, pair[k]); gain += g
            zz = z+e-(q if long else 0)
            assert s == (Z, zz, zz-a)
            assert gain == -(t+b)/3+(q/3 if long else 0)
    # Same-angle higher-excess labels are dominated in both physical signs.
    for minus in (False, True):
        low = matrix(b, b+a, minus, True)
        high = matrix(b, b+(a+I)/2, minus, True)
        assert all(high[i][j] <= low[i][j] for i in range(3) for j in range(3))


if __name__ == '__main__':
    t, r = Q(0, F(1, 2)), Q(F(8, 25))
    p = Q(F(2, 9), F(-1, 6)); b, a = -3*p, Q(F(19, 50))
    assert I/3+b < a < t-r
    summaries = []
    for name, bi, ai, rate, word, seed in [
        ('strict', Q(F(9, 10)), Z, Q(F(7, 40), F(-1, 8)), [2]*3+[5], C),
        ('equality', Q(F(9, 200)), Q(F(107, 1125), F(1, 6)), p, [1, 0, 1], (Z, t-r, I))]:
        ys = [(b, a), (bi, ai)]; m, pair = native(t, r, ys)
        px, nx = xmean(pair); assert px == p
        assert pure_y(b, a) == p and pure_y(bi, ai) < p
        D = max((1-bb)/3-aa-p for bb, aa in ys)
        assert D > 0 and floor(D/(p+bi/3)) == 0
        states, arcs, dropped = closure(pair, a, p)
        assert len(states) == 1490 and len(arcs) == 6698 and dropped == 752
        updates = potential(states, arcs, rate)
        period(m, word, seed, rate); transfer(t, r, ys, m, pair)
        probes = cuts(pair, t, r, b, a); dense(pair, t, r, b, a)
        # Many strict X cuts and U deletions, including changed retained rows.
        count = removed = 0
        for k in range(7):
            for w in words((0, 1, 2), repeat=k):
                removed += deletion(pair, a, p, w+(5,)); count += 1
        rng = random.Random(211212)
        for _ in range(100):
            w = tuple(rng.choice((0, 1, 2, 4)) for _ in range(32))+(5,)
            removed += deletion(pair, a, p, w); count += 1
        summaries.append(dict(fixture=name, X_states=nx, states=len(states), arcs=len(arcs),
                              dropped=dropped, value=(rate/2).data(), potential_updates=updates,
                              cut_probes=probes, deletion_words=count, deletion_steps=removed))
        print(json.dumps(summaries[-1]), flush=True)
    # Complete closures with counted letters, at two CLOSED budget contacts.
    for J in (1, 2):
        eps = Q(F(1, 100)); bi = b+eps; ai = I/3-(J+1)*eps/3
        ys = [(b, a), (bi, ai)]; m, pair = native(t, r, ys)
        assert pure_y(bi, ai) < p
        D = (1-bi)/3-ai-p; c = p+bi/3
        assert D == J*c and floor(D/c) == J
        states, arcs, removed = closure(pair, a, p, J)
        assert {j for j, s in states} == set(range(J+1))
        assert all((states[v][0] == 0 if e >= 3 and e%2 else
                    states[v][0] == states[u][0]+int(e >= 4)) for u, v, g, e in arcs)
        print(json.dumps(dict(counted_budget=J, states=len(states), arcs=len(arcs),
                              layers=[sum(j == k for j, s in states) for k in range(J+1)])), flush=True)
    print('PASS independent native graphs, exact strict/equality values, multiple cuts, counted closure and physical transfer')
