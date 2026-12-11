"""Exact, single-thread, standard-library replay of useful-plus deletion.

Standalone implementation: imports no repository checker or author code.
The universal argument is proof.txt; finite replay supplements it.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from collections import deque
from pathlib import Path
import argparse
import hashlib
import json


@total_ordering
@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    @staticmethod
    def of(v):
        return v if isinstance(v, K) else K(v)

    def __add__(self, v):
        v = K.of(v)
        return K(self.a+v.a, self.b+v.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, v):
        return self+-K.of(v)

    def __rsub__(self, v):
        return K.of(v)+-self

    def __mul__(self, v):
        v = K.of(v)
        return K(self.a*v.a+2*self.b*v.b, self.a*v.b+self.b*v.a)

    __rmul__ = __mul__

    def __truediv__(self, v):
        v = K.of(v)
        d = v.a*v.a-2*v.b*v.b
        assert d
        return K((self.a*v.a-2*self.b*v.b)/d,
                 (self.b*v.a-self.a*v.b)/d)

    def __eq__(self, v):
        v = K.of(v)
        return self.a == v.a and self.b == v.b

    def __lt__(self, v):
        v = self-K.of(v)
        a, b = v.a, v.b
        if not a:
            return b < 0
        if not b:
            return a < 0
        if (a < 0) == (b < 0):
            return a < 0
        return a*a < 2*b*b if a > 0 else a*a > 2*b*b

    def __str__(self):
        return f'{self.a} + ({self.b})sqrt(2)'

    def data(self):
        return [str(self.a), str(self.b)]


Z, ONE = K(), K(1)
R = ((Z, ONE, ONE), (Z, Z, ONE), (Z, ONE, Z))
L = ((-ONE,)*3,)*3
C = (Z, ONE, Z)


def floor(v):
    if v < 0:
        k = floor(-v)
        return -k if K(k) == -v else -k-1
    lo, hi = 0, 1
    while K(hi) <= v:
        hi *= 2
    while hi-lo > 1:
        m = (lo+hi)//2
        if K(m) <= v:
            lo = m
        else:
            hi = m
    return lo


def ceil(v):
    return -floor(-v)


def row(s, m):
    return tuple(min(s[i]+m[i][j] for i in range(3)
                     if s[i] is not None and m[i][j] is not None)
                 for j in range(3))


def product(m, n):
    return tuple(row(s, n) for s in m)


def native(s, m):
    v = row(s, m)
    g = min(v)
    return tuple(x-g for x in v), g


def matrix(angle, toll, minus=False, swap=False, prep=False):
    h = angle-int(minus)
    c = ((Z, min(ONE, 1-h), ONE), (-max(Z, -h), Z, ONE),
         (Z, ONE if prep else -toll, Z))
    shifts = (-h/3, 2*h/3, -h/3)
    m = tuple(tuple(c[i][j]+shifts[j]-(10 if prep else 0)
                    for j in range(3)) for i in range(3))
    if swap:
        m = tuple(tuple(m[i][j] for j in (0, 2, 1)) for i in (0, 2, 1))
    return m


def cover_bound(t, r):
    """Strict max-gap certificate for a cover by open rotation arcs."""
    endpoints = [Z]
    j = 0
    while True:
        ends = sorted(endpoints)
        gaps = [ends[k+1]-ends[k] for k in range(len(ends)-1)]
        gaps.append(1+ends[0]-ends[-1])
        if max(gaps) < r:
            return j+1, max(gaps), ends
        j += 1
        z = -j*t
        endpoints.append(z-floor(z))


def proof_bounds(t, r, b, a, seeds):
    H, gap, ends = cover_bound(t, r)
    trans = {n*t-k for n in range(H+1) for k in range(n+1)}
    bases = {Z, ONE, t-r, t-r-1} | {s[1] for s in seeds}
    cs = {v+w for v in bases for w in trans}
    inc = {b} | {1-t-c for c in cs if 1-t-c > 0}
    inc |= {c-a for c in cs if c-a > 0}
    targets = {ONE, 1-t+r} | {min(ONE, 1-t-c) for c in cs}
    targets |= {c-a for c in cs}
    targets = {v for v in targets if Z <= v <= ONE}
    delta = min(inc)
    N = ceil(ONE/b)
    B = floor(ONE/delta)+len(targets)
    assert delta > 0 and gap < r
    return dict(H=H, max_gap=gap.data(), translation_types=len(cs),
                delta=delta.data(), reset_targets=len(targets),
                max_U_run=N, max_U_blocks=B, max_U_pairs=N*B,
                rotation_endpoints=[x.data() for x in ends])


def pure_y(b, a):
    N = ceil((1-a)/b)
    return max([-b/3] + [-b/3+(ONE/3-max(1-b-min(k*b, 1-a), a))/(k+1)
                        for k in range(N+1)])


def x_certificate(pair, p, word, seed):
    states = [(Z, Z, ONE)]
    index = {states[0]: 0}
    edges = []
    for s in states:
        u = index[s]
        for e in (0, 1):
            ss, g = native(s, pair[e])
            if ss not in index:
                index[ss] = len(states)
                states.append(ss)
            edges.append((u, index[ss], g))
    # A finite exact feasible potential plus an attaining physical word.
    v = [Z]*len(states)
    for _ in range(len(states)):
        old = v[:]
        for u, w, g in edges:
            v[w] = max(v[w], old[u]+g-p)
        if old == v:
            break
    assert all(g+v[u]-v[w] <= p for u, w, g in edges)
    assert seed in index
    s, gain = seed, Z
    for e in word:
        s, g = native(s, pair[e])
        gain += g
    assert s == seed and gain == len(word)*p
    return states, edges, v, word


def build_graph(pair, a, p, J, priced, state_guard=None):
    states = [(0, C)]
    index = {states[0]: 0}
    edges = []
    paths = [()]
    removed = []
    for level, s in states:
        u = index[(level, s)]
        candidates = [0, 1]
        ss, g = native(s, pair[2])
        useful = s[1] > a and s[2] < s[1]-a
        centered = tuple(z+g-p for z in ss)
        assert useful == any(centered[k] > s[k] for k in range(3))
        if useful:
            assert g == p and ss[1] == s[1] and ss[2] > s[2]
            candidates.append(2)
        else:
            assert all(centered[k] <= s[k] for k in range(3))
            removed.append(u)
        if level < J:
            candidates += priced
        for e in candidates:
            ss, g = native(s, pair[e])
            newlevel = level+int(e in priced)
            key = (newlevel, ss)
            if key not in index:
                assert state_guard is None or len(states) < state_guard, 'Explicit replay resource guard'
                index[key] = len(states)
                states.append(key)
                paths.append(paths[u]+(e,))
            edges.append((u, index[key], g, e))
        for e in range(3, len(pair), 2):
            ss, g = native(s, pair[e])
            assert ss == C
            edges.append((u, 0, g, e))
    return states, edges, paths, removed


def potential(n, edges, rate):
    """Finite Bellman certificate. All starts super-sourced at zero."""
    adj = [[] for _ in range(n)]
    for u, v, g, e in edges:
        adj[u].append((v, g-rate, e))
    values = [Z]*n
    pending = deque(range(n))
    in_queue = [True]*n
    pred = [None]*n
    depth = [0]*n
    updates = 0
    while pending:
        u = pending.popleft()
        in_queue[u] = False
        for v, w, e in adj[u]:
            z = values[u]+w
            if z > values[v]:
                values[v] = z
                pred[v] = (u, e)
                depth[v] = depth[u]+1
                updates += 1
                if depth[v] >= n:
                    return None, dict(positive_cycle_detected=True, updates=updates)
                if not in_queue[v]:
                    pending.append(v)
                    in_queue[v] = True
    assert all(g+values[u]-values[v] <= rate for u, v, g, e in edges)
    return values, dict(updates=updates)


def karp(n, edges):
    """Exact maximum cycle mean; two passes, O(n) field storage.

    All callers supply strongly connected graphs. X-minus reaches x=0
    on the X boundary; every renewal-graph vertex has a reset to C.
    The zero super-source convention makes every fixed-length maximum
    finite. This is the standard maximum version of Karp's formula.
    """
    def advance(v):
        nxt = [None]*n
        for u, w, g, e in edges:
            z = v[u]+g
            if nxt[w] is None or nxt[w] < z:
                nxt[w] = z
        assert all(z is not None for z in nxt)
        return nxt

    fn = [Z]*n
    for _ in range(n):
        fn = advance(fn)
    fk = [Z]*n
    candidates = [None]*n
    for k in range(n):
        for v in range(n):
            z = (fn[v]-fk[v])/(n-k)
            if candidates[v] is None or z < candidates[v]:
                candidates[v] = z
        fk = advance(fk)
    return max(candidates)


def critical_cycle(n, edges, rate, v):
    """Return an attaining cycle from the tight arcs of a feasible potential."""
    adj = [[] for _ in range(n)]
    for edge in edges:
        u, w, g, e = edge
        assert g+v[u]-v[w] <= rate
        if g+v[u]-v[w] == rate:
            adj[u].append(edge)
    color, parent = [0]*n, [None]*n
    for root in range(n):
        if color[root]:
            continue
        color[root] = 1
        stack = [(root, iter(adj[root]))]
        while stack:
            u, it = stack[-1]
            edge = next(it, None)
            if edge is None:
                color[u] = 2
                stack.pop()
                continue
            w = edge[1]
            if color[w] == 0:
                parent[w] = edge
                color[w] = 1
                stack.append((w, iter(adj[w])))
            elif color[w] == 1:
                reverse, vertex = [], u
                while vertex != w:
                    z = parent[vertex]
                    reverse.append(z)
                    vertex = z[0]
                cycle = reverse[::-1]+[edge]
                assert sum((z[2] for z in cycle), Z) == len(cycle)*rate
                return cycle
    raise AssertionError('An attaining maximum cycle must have tight arcs')


def solve_tie(t, r, ys, state_guard=None):
    """Uniform exact solver for the simultaneous tie, not an incumbent search.

    ys is a finite list of (angle, excess) field pairs. No iteration or
    word-length limit is imposed by default. Finite closure is proved
    in proof.txt. An optional guard only limits a research replay.
    """
    assert Z < r < t < ONE and t.b != 0
    assert ys and all(Z < b < ONE and Z <= a < ONE for b, a in ys)
    xm = [matrix(t, r, k) for k in (False, True)]
    xp = [product(m, R) for m in xm]
    xs, xi, xe = [(Z, Z, ONE)], {(Z, Z, ONE): 0}, []
    for s in xs:
        u = xi[s]
        for e in (0, 1):
            ss, g = native(s, xp[e])
            if ss not in xi:
                xi[ss] = len(xs)
                xs.append(ss)
            xe.append((u, xi[ss], g, e))
    px = karp(len(xs), xe)
    p = max([px]+[pure_y(b, a) for b, a in ys])
    free = [i for i, (b, a) in enumerate(ys) if p+b/3 == Z]
    assert p == px and free, 'This entry point owns the simultaneous tie'
    star = min(free, key=lambda i: ys[i][1])
    b, a = ys[star]
    # Greater-excess zero-price labels are dominated in BOTH signs.
    positive = [i for i, (bb, aa) in enumerate(ys) if p+bb/3 > Z]
    order = [star]+positive
    D = max((1-bb)/3-aa-p for bb, aa in ys)
    xv, _ = potential(len(xs), xe, px)
    assert xv is not None
    xcycle = critical_cycle(len(xs), xe, px, xv)
    if D <= 0:
        return dict(pair_rate=p, value=p/2, equality=True,
                    lower_word=[('X', z[3]) for z in xcycle],
                    lower_seed=xs[xcycle[0][0]], states=0, arcs=0)
    assert positive
    c = min(p+ys[i][0]/3 for i in positive)
    J = floor(D/c)
    matrices = xm[:]
    for i in order:
        bb, aa = ys[i]
        matrices += [matrix(bb, bb+aa, k, True) for k in (False, True)]
    pairs = [product(m, R) for m in matrices]
    priced = list(range(4, len(pairs), 2))
    states, edges, paths, removed = build_graph(pairs, a, p, J, priced, state_guard)
    v, _ = potential(len(states), edges, p)
    if v is not None:
        rate = p
        word = [('X', z[3]) for z in xcycle]
        seed = xs[xcycle[0][0]]
        prefix = None  # A common-reset entry plus bounded row comparison.
    else:
        rate = max(p, karp(len(states), edges))
        v, _ = potential(len(states), edges, rate)
        assert v is not None and rate > p
        cycle = critical_cycle(len(states), edges, rate, v)
        seed = states[cycle[0][0]][1]
        def label(e):
            return ('X', e) if e < 2 else (order[(e-2)//2], e % 2)
        word = [label(z[3]) for z in cycle]
        prefix = [label(e) for e in paths[cycle[0][0]]]
    assert all(g+v[u]-v[w] <= rate for u, w, g, e in edges)
    return dict(pair_rate=rate, value=rate/2, equality=rate == p,
                lower_word=word, lower_seed=seed, prefix_from_C=prefix,
                states=len(states), arcs=len(edges), J=J,
                potential=v, normalized_states=states, edges=edges,
                original_Y_order=order)


def guard_checks(t, r, b, a):
    up = product(matrix(b, b+a, False, True), R)
    xp = [product(matrix(t, r, k), R) for k in (False, True)]
    probes = 0
    for x in {Z, ONE, a, a/2, min(ONE, a+b), t, 1-t}:
        for y in {Z, ONE, max(Z, x-a), max(Z, x-a-b), min(ONE, max(Z, x-a+b))}:
            s = (Z, x, y)
            ss, g = native(s, up)
            if x >= a:
                assert g == -b/3 and ss == (Z, x, min(y+b, x-a))
            else:
                assert g == -b/3-(a-x) and ss == (Z, a, Z)
            centered = tuple(z+g+b/3 for z in ss)
            useful = x > a and y < x-a
            if useful:
                xx, yy = ss[1:]
                out, gg = native(ss, xp[0])
                assert out == (Z, min(ONE, yy+t-r), yy) and gg == -t/3
                out, gg = native(ss, xp[1])
                assert out == (Z, max(Z, yy+t-r-1), max(yy, 1-t+r))
                assert gg == (1-t)/3-max(Z, 1-t+r-yy)
            else:
                assert all(centered[i] <= s[i] for i in range(3))
            probes += 1
    return probes


def verify_saved(path):
    """Static certificate replay: no reachability search or optimization."""
    cert = json.loads(path.read_text())
    info = cert['result']
    def dec(z):
        return K(F(z[0]), F(z[1]))
    t, r, b, a, bi, ai, p, rate = (dec(info[k]) for k in
                                    ('t', 'r', 'b', 'a', 'bi', 'ai', 'p', 'tested_rate'))
    matrices = [matrix(t, r, k) for k in (False, True)]
    for bb, aa in ((b, a), (bi, ai)):
        matrices += [matrix(bb, bb+aa, k, True) for k in (False, True)]
    pairs = [product(m, R) for m in matrices]
    states = [(j, tuple(dec(z) for z in s)) for j, s in cert['states']]
    index = {s: i for i, s in enumerate(states)}
    assert len(index) == len(states) == info['states'] and states[0] == (0, C)
    edges = [(u, w, dec(g), e) for u, w, g, e in cert['edges']]
    actual = set(edges)
    assert len(actual) == len(edges) == info['arcs']
    v = [dec(z) for z in cert['potential']]
    assert len(v) == len(states)
    J = info['J']
    D = max((1-b)/3-a-p, (1-bi)/3-ai-p)
    assert D == dec(info['D']) and D > 0
    assert p == -b/3 == pure_y(b, a) and pure_y(bi, ai) < p
    assert J == floor(D/(p+bi/3)) and (J+1)*(p+bi/3) > D
    expected, removed = set(), set()
    adj = [[] for _ in states]
    for u, (level, s) in enumerate(states):
        assert 0 <= level <= J and s[0] == 0 and all(Z <= z <= ONE for z in s)
        useful = s[1] > a and s[2] < s[1]-a
        labels = [0, 1, 3, 5] + ([2] if useful else []) + ([4] if level < J else [])
        for e in labels:
            ss, g = native(s, pairs[e])
            key = (0, C) if e in (3, 5) else (level+int(e == 4), ss)
            if e in (3, 5):
                assert ss == C
            if e < 3:
                assert ss[2] >= s[2]
            w = index[key]
            expected.add((u, w, g, e))
            adj[u].append(w)
        if not useful:
            ss, g = native(s, pairs[2])
            assert all(ss[i]+g-p <= s[i] for i in range(3))
            removed.add(u)
    assert expected == actual and removed == set(cert['deleted_U'])
    seen, pending = {0}, [0]
    for u in pending:
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                pending.append(w)
    assert len(seen) == len(states)
    assert all(g+v[u]-v[w] <= rate for u, w, g, e in edges)
    # Separate supplied pure-X upper potential and all its literal successors.
    xc = cert['pure_X']
    xs = [tuple(dec(z) for z in s) for s in xc['states']]
    xi = {s: i for i, s in enumerate(xs)}
    xe = {(u, w, dec(g)) for u, w, g in xc['edges']}
    xv = [dec(z) for z in xc['potential']]
    expected_x = set()
    for u, s in enumerate(xs):
        for e in (0, 1):
            ss, g = native(s, pairs[e])
            w = xi[ss]
            expected_x.add((u, w, g))
            assert g+xv[u]-xv[w] <= p
    assert xe == expected_x
    period = info['period_pairs']
    seed = (Z, t-r, ONE) if info['fixture'] == 'equality' else C
    P = tuple(tuple(Z if i == j else None for j in range(3)) for i in range(3))
    for e in period:
        P = product(product(P, matrices[e]), R)
    assert row(seed, P) == tuple(z+len(period)*rate for z in seed)
    assert all(P[i][j] >= len(period)*rate+seed[j]-seed[i]
               for i in range(3) for j in range(3))
    assert dec(info['value']) == rate/2 and rate >= p
    probes = guard_checks(t, r, b, a)
    print('PASS static', info['fixture'], ': all', len(edges), 'arcs and closure inventory,',
          len(removed), 'deleted U transitions,', probes, 'guard/cut probes;',
          'pure-X upper, physical attaining product and all nine Bob endpoints;',
          'V =', str(rate/2), flush=True)


def physical_checks(matrices, pair, t, r, b, a, bi, ai):
    # Both signs of all labels, original fee, actual one-edge preparations.
    preps = [matrix(t, r, k, prep=True) for k in (False, True)]
    for angle, excess in ((b, a), (bi, ai)):
        preps += [matrix(angle, angle+excess, k, True, True)
                  for k in (False, True)]
    preps.append(tuple(tuple(z-10 for z in row0) for row0 in R))
    assert len(preps) == 7 and len(matrices)+len(preps)+2 == 15
    for u in preps:
        assert all(z <= -ONE for rr in u for z in rr)
        assert all(z <= -2 for rr in product(u, R) for z in rr)
    roots = [(Z, Z, Z)] + [tuple(Z if i == j else None for i in range(3))
                           for j in range(3)]
    count = 0
    for s in roots:
        assert row(s, L) == (-ONE,)*3
        assert row(row(s, R), L) == (-ONE,)*3
        for u in pair+[R, L]:
            ss, g = native(s, u)
            assert ss[0] == Z and all(Z <= z <= ONE for z in ss)
            count += 1
        for u in matrices:
            v = row(s, u)
            assert min(v) == min(row(v, R))
    assert all(sum(u[i][i] for i in range(3)) == 0 for u in matrices)
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--fixture', choices=['equality', 'strict'], default='equality')
    parser.add_argument('--bounds-only', action='store_true')
    parser.add_argument('--verify-saved', action='store_true')
    parser.add_argument('--state-guard', type=int, default=5000)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    if args.verify_saved:
        verify_saved(root/f'{args.fixture}-certificate.json')
        return
    t, r = K(0, F(1, 2)), K(F(8, 25))
    p = ONE*F(2, 9)-t/3
    b = -3*p
    a = K(F(19, 50))  # strictly inside the previously unresolved strip
    bi = K(F(9, 200)) if args.fixture == 'equality' else K(F(9, 10))
    ai = (1-bi+b)/3-K(F(1, 1000)) if args.fixture == 'equality' else Z
    assert ONE/3+b < a < t-r
    matrices = [matrix(t, r, k) for k in (False, True)]
    for angle, excess in ((b, a), (bi, ai)):
        matrices += [matrix(angle, angle+excess, k, True) for k in (False, True)]
    pair = [product(m, R) for m in matrices]
    assert pure_y(b, a) == p and pure_y(bi, ai) < p
    D = max((1-b)/3-a-p, (1-bi)/3-ai-p)
    c = p+bi/3
    assert D > 0 and c > 0
    J = floor(D/c)
    assert J == 0
    bound = proof_bounds(t, r, b, a, [C])
    result = dict(fixture=args.fixture, t=t.data(), r=r.data(), b=b.data(),
                  a=a.data(), bi=bi.data(), ai=ai.data(), p=p.data(),
                  D=D.data(), positive_price=c.data(), J=J, bounds=bound)
    print(json.dumps(result, indent=2), flush=True)
    if args.bounds_only:
        return
    xseed = (Z, t-r, ONE)
    xs, xe, xv, xword = x_certificate(pair, p, [1, 0, 1], xseed)
    starts = physical_checks(matrices, pair, t, r, b, a, bi, ai)
    states, edges, paths, removed = build_graph(pair, a, p, J, [4], args.state_guard)
    print('Complete finite pruned closure:', len(states), 'states,', len(edges),
          'arcs,', len(removed), 'deleted U transitions', flush=True)
    k = ceil((1-bi)/b)
    strict_period = [2]*k+[5]
    s, gain = C, Z
    for e in strict_period:
        s, g = native(s, pair[e])
        gain += g
    assert s == C
    rate = p if args.fixture == 'equality' else gain/len(strict_period)
    v, stats = potential(len(states), edges, rate)
    result.update(states=len(states), arcs=len(edges), deleted_U=len(removed),
                  tested_rate=rate.data(), potential_found=v is not None,
                  potential_stats=stats, first_row_checks=starts)
    if v is not None:
        # Recheck every literal retained successor independently of construction.
        for u, w, g, e in edges:
            ss, gg = native(states[u][1], pair[e])
            assert ss == states[w][1] and gg == g
            assert g+v[u]-v[w] <= rate
        if args.fixture == 'equality':
            assert rate == p
            period = xword
            seed = xseed
        else:
            period = strict_period
            seed = C
        # Native physical product, with all nine Bob endpoint inequalities.
        P = tuple(tuple(Z if i == j else None for j in range(3)) for i in range(3))
        for e in period:
            P = product(product(P, matrices[e]), R)
        assert row(seed, P) == tuple(z+len(period)*rate for z in seed)
        assert all(P[i][j] >= len(period)*rate+seed[j]-seed[i]
                   for i in range(3) for j in range(3))
        result.update(value=(rate/2).data(), period_pairs=period,
                      physical_period=2*len(period))
        certificate = dict(result=result,
                           states=[[j, [z.data() for z in s]] for j, s in states],
                           edges=[[u, w, g.data(), e] for u, w, g, e in edges],
                           potential=[z.data() for z in v],
                           deleted_U=removed,
                           pure_X=dict(states=[[z.data() for z in s] for s in xs],
                                       edges=[[u, w, g.data()] for u, w, g in xe],
                                       potential=[z.data() for z in xv]))
        (root/f'{args.fixture}-certificate.json').write_text(json.dumps(certificate)+'\n')
        print('PASS exact all-arc potential, pure-X upper and attaining period;',
              'whole physical product and all 9 endpoint inequalities;',
              starts, 'free/singular first-row checks', flush=True)
    (root/f'{args.fixture}-result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
