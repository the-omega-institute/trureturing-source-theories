#!/usr/bin/env python3
"""Independent exact audit of proof.txt; Python standard library, no repository writes.
Run: python3 -B replay.py > replay.txt
All decisions use Q(sqrt(2)), including Karp's maximum cycle mean.
None denotes +infinity in conditional Bob rows (never in edge weights).
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from itertools import product
import hashlib


@total_ordering
@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    def __add__(self, o):
        o = as_k(o)
        return K(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, o):
        return self + -as_k(o)

    def __rsub__(self, o):
        return as_k(o) + -self

    def __mul__(self, o):
        o = as_k(o)
        return K(self.a*o.a + 2*self.b*o.b, self.a*o.b + self.b*o.a)

    __rmul__ = __mul__

    def __truediv__(self, n):
        return K(self.a/F(n), self.b/F(n))

    def sign(self):
        a, b = self.a, self.b
        if not b:
            return (a > 0) - (a < 0)
        if not a or (a > 0) == (b > 0):
            return (b > 0) - (b < 0)
        d = a*a - 2*b*b
        return ((a > 0) - (a < 0)) * ((d > 0) - (d < 0))

    def __eq__(self, o):
        if not isinstance(o, (K, int, F)):
            return NotImplemented
        o = as_k(o)
        return self.a == o.a and self.b == o.b

    def __lt__(self, o):
        return (self - o).sign() < 0

    def __hash__(self):
        return hash(self.a) if not self.b else hash((self.a, self.b))

    def __str__(self):
        return str(self.a) if not self.b else f'({self.a})+({self.b})*sqrt(2)'


def as_k(x):
    return x if isinstance(x, K) else K(x)


Z, O = K(), K(1)
R = tuple(tuple(K(x) for x in row) for row in ((0, 1, 1), (0, 0, 1), (0, 1, 0)))
L = ((K(-1),)*3,)*3
ZERO = (Z, Z, Z)
STARTS = [('A', ZERO), ('B', ZERO)] + [
    (a, tuple(Z if i == h else None for i in range(3)))
    for a in 'AB' for h in range(3)]


def physical(t, r, axis, minus=False, prep=False):
    """Literal (206.1), including both Y permutations and the column shift."""
    d = t - int(minus)
    c = ((Z, min(O, O-d), O), (-max(Z, -d), Z, O),
         (Z, O if prep else -r, Z))
    shift = (-d/3, 2*d/3, -d/3)
    p = (0, 1, 2) if axis == 'X' else (0, 2, 1)
    return tuple(tuple(c[p[i]][p[j]] + shift[p[j]] - 10*int(prep)
                       for j in range(3)) for i in range(3))


def game(parameters):
    e = {'R': R, 'L': L, 'UI': tuple(tuple(x-10 for x in row) for row in R)}
    for axis, (t, a) in zip('XY', parameters):
        assert Z < t < O and a >= Z
        for minus, sign in enumerate('+-'):
            e[axis+sign] = physical(t, t+a, axis, bool(minus))
            e['U'+axis+sign] = physical(t, t+a, axis, bool(minus), True)
    return e


def row(s, m):
    return tuple(min(s[i]+m[i][j] for i in range(3) if s[i] is not None)
                 for j in range(3))


def mm(a, b):
    return tuple(tuple(min(a[i][k]+b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def normalize(s):
    g = min(x for x in s if x is not None)
    return tuple(None if x is None else x-g for x in s), g


def actions(a, axes='XY', preparations=False):
    if a == 'B':
        return ('R',)
    c = ('L',) + tuple(i+s for i in axes for s in '+-')
    return c + tuple('U'+i+s for i in axes for s in '+-') + ('UI',) if preparations else c


def target(label):
    return 'A' if label in ('L', 'R') else 'B'


def graph(e, starts=STARTS, axes='XY'):
    nodes, ids, edges = [], {}, []

    def add(state):
        if state not in ids:
            ids[state] = len(nodes)
            nodes.append(state)
        return ids[state]

    roots = [add(s) for s in starts]
    i = 0
    while i < len(nodes):
        assert len(nodes) < 5000, 'diagnostic bound exceeded (not a finiteness proof)'
        a, s = nodes[i]
        for label in actions(a, axes):
            out, g = normalize(row(s, e[label]))
            if label == 'R':
                assert g == Z
            edges.append((i, add((target(label), out)), g, label))
        i += 1
    return nodes, edges, roots


def maximum_cycle_mean(nodes, edges):
    """Karp with a zero-cost super-source to every node; exact upper/lower certificates."""
    n = len(nodes)
    dp = [[Z]*n]
    for _ in range(n):
        d = [None]*n
        for u, v, w, _ in edges:
            if dp[-1][u] is not None:
                z = dp[-1][u] + w
                if d[v] is None or z > d[v]:
                    d[v] = z
        dp.append(d)
    lam = max(min((dp[n][v]-dp[k][v])/(n-k)
                  for k in range(n) if dp[k][v] is not None)
              for v in range(n) if dp[n][v] is not None)
    h = [Z]*n
    for _ in range(n-1):
        d = h.copy()
        for u, v, w, _ in edges:
            d[v] = max(d[v], h[u]+w-lam)
        if d == h:
            break
        h = d
    assert all(w-lam+h[u] <= h[v] for u, v, w, _ in edges)
    tight = [[] for _ in nodes]
    for edge in edges:
        u, v, w, label = edge
        if w-lam+h[u] == h[v]:
            tight[u].append(edge)
    color, stack, positions = [0]*n, [], {}

    def dfs(u):
        color[u], positions[u] = 1, len(stack)
        for edge in tight[u]:
            _, v, _, _ = edge
            if color[v] == 1:
                return stack[positions[v]:] + [edge]
            if color[v] == 0:
                stack.append(edge)
                answer = dfs(v)
                if answer:
                    return answer
                stack.pop()
        color[u] = 2
        return None

    cycle = None
    for u in range(n):
        if color[u] == 0:
            cycle = dfs(u)
            if cycle:
                break
    assert cycle and sum((z[2] for z in cycle), Z) == lam*len(cycle)
    return lam, cycle, h


def horizon_graph(nodes, edges, root, nmax):
    d, out = {root: Z}, [Z]
    for _ in range(nmax):
        nxt = {}
        for u, v, w, _ in edges:
            if u in d:
                nxt[v] = max(nxt.get(v, d[u]+w), d[u]+w)
        d = nxt
        out.append(max(d.values()))
    return out


def literal_horizons(e, start, preparations, nmax):
    """Enumerate actual Alice words and retain unnormalized conditional Bob rows."""
    rows, out = [start], [Z]
    for _ in range(nmax):
        rows = [(target(label), row(s, e[label])) for a, s in rows
                for label in actions(a, preparations=preparations)]
        out.append(max(min(s) for _, s in rows))
    return out


def local_checks(parameters, e):
    vals = (Z, K(F(1, 4)), K(F(1, 2)), K(0, F(1, 2)), O)
    checks = 0
    for axis, (t, a) in zip('XY', parameters):
        samples = set(product(vals, vals))
        if a <= O:
            samples.update((x, a) for x in vals)  # y=a floor ties
        # plus cap tie x+t=y-a, and minus tie x-q=y-1-a.
        if t+a <= O:
            samples.add((Z, t+a))
        if t+a <= O:
            samples.add((O-t-a, O))
        for x, y in samples:
            s = (Z, x, y) if axis == 'X' else (Z, y, x)
            for sign in '+-':
                raw = row(s, e[axis+sign])
                returned = row(raw, R)
                q = O-t
                if sign == '+':
                    literal = (Z, min(O, x+t, y-a), y)
                    gain = -t/3-max(Z, a-y)
                    phase = (Z, max(Z, min(x+t, y-a)), max(y, min(O, a)))
                else:
                    m = min(x-q, y-O-a)
                    literal = (min(Z, x-q), m, y)
                    gain, phase = q/3+m, (Z, Z, O)
                shift = -t/3 if sign == '+' else q/3
                if axis == 'Y':
                    literal = (literal[0], literal[2], literal[1])
                    phase = (phase[0], phase[2], phase[1])
                assert raw == tuple(v+shift for v in literal)
                assert returned == tuple(v+gain for v in phase)
                assert min(raw) == min(returned)
                checks += 1
    for label in ('UX+', 'UX-', 'UY+', 'UY-', 'UI'):
        assert all(v <= -O for r in e[label] for v in r)
        assert all(v <= -2*O for r in mm(e[label], R) for v in r)
    return checks


def whole_bob_checks(e):
    count = 0
    for labels in product(('X+', 'X-', 'Y+', 'Y-'), repeat=2):
        word = (labels[0], 'R', labels[1], 'R')
        for start in (None, 0, 1, 2):
            s = ZERO if start is None else tuple(Z if i == start else None for i in range(3))
            for label in word:
                s = row(s, e[label])
            costs = [sum((e[label][p[k]][p[k+1]] for k, label in enumerate(word)), Z)
                     for p in product(range(3), repeat=5) if start is None or p[0] == start]
            assert min(s) == min(costs)
            count += 1
    return count


def switch_checks(parameters, e):
    count = 0
    if any(a >= O for _, a in parameters):
        return count
    for i, j in ((0, 1), (1, 0)):
        ai, aj = parameters[i][1], parameters[j][1]
        for y in (ai, (ai+O)/2, O):
            for x in (Z, (y-ai)/2, y-ai):
                s = (Z, x, y) if i == 0 else (Z, y, x)
                out, _ = normalize(row(row(s, e['XY'[j]+'+']), R))
                z = max(x, aj)
                expected = (Z, z-aj, z) if j == 0 else (Z, z, z-aj)
                assert out == expected
                fixed, g = normalize(row(row(out, e['XY'[j]+'+']), R))
                assert fixed == out and g == -parameters[j][0]/3
                twice = row(row(row(row(out, e['XY'[i]+'+']), R), e['XY'[j]+'+']), R)
                twice, _ = normalize(twice)
                z2 = max(z-ai-aj, aj)
                assert twice == ((Z, z2-aj, z2) if j == 0 else (Z, z2, z2-aj))
                count += 1
    return count


def pure_pair_value(t, a):
    """Independent closed finite formula proved in audit.txt (per two-edge pair)."""
    if a >= O:
        return O-a-t/3
    n = 0
    while n*t < O-a:
        n += 1
    q = O-t
    return max([-t/3] + [(-k*t/3+q/3+min(k*t-q, -a))/(k+1)
                         for k in range(n+1)])


def block_checks(parameters, e):
    if any(a >= O for _, a in parameters):
        return 0
    beta = max(pure_pair_value(t, a) for t, a in parameters)
    count = 0
    for i, j in product(range(2), repeat=2):
        for length in range(5):
            for word in product('XY', repeat=length):
                s = (Z, Z, O) if i == 0 else (Z, O, Z)
                for label in tuple(k+'+' for k in word) + ('XY'[j]+'-',):
                    s = row(row(s, e[label]), R)
                assert min(s) <= beta*(length+1)+(parameters[i][0]-parameters[j][0])/3
                count += 1
    return count


def report(name, parameters, deep=False, dump=False):
    e = game(parameters)
    checks = local_checks(parameters, e)
    switches = switch_checks(parameters, e)
    nodes, edges, roots = graph(e)
    lam, cycle, potentials = maximum_cycle_mean(nodes, edges)
    pure = []
    for axis in 'XY':
        ns, es, _ = graph(e, axes=axis)
        pure.append(maximum_cycle_mean(ns, es)[0])
    formula = tuple(max(K(-1), pure_pair_value(t, a)/2) for t, a in parameters)
    assert tuple(pure) == formula and lam == max(formula)
    print('\nFIXTURE', name)
    print('  (theta_X,a_X),(theta_Y,a_Y) =', '; '.join(f'({t}; {a})' for t, a in parameters))
    print('  core physical graph:', len(nodes), 'nodes,', len(edges), 'edges;',
          sum(a == 'A' for a, _ in nodes), 'A nodes (includes singular sources)')
    print('  V =', lam, '; X-only =', pure[0], '; Y-only =', pure[1])
    print('  strict mixed-axis benefit =', lam > max(pure))
    print('  attaining physical cycle =', ' '.join(z[3] for z in cycle))
    print('  local literal-row checks =', checks, '; cycle certificates and independent pure formula PASS')
    print('  first-switch/fixed-phase/two-switch literal checks =', switches)
    print('  literal reset-block potential inequalities =', block_checks(parameters, e))
    for root, start in zip(roots, STARTS):
        quotient = horizon_graph(nodes, edges, root, 6 if deep else 4)
        assert quotient == literal_horizons(e, start, False, len(quotient)-1)
        original = literal_horizons(e, start, True, 5 if deep else 3)
        assert quotient[:len(original)] == original
    print('  all 8 prescribed/free Bob and prescribed Alice starts: literal core and 11-edge horizons PASS')
    if deep:
        print('  exhaustive whole Bob path checks =', whole_bob_checks(e))
        for threshold in (lam-K(F(1, 100)), lam, lam+K(F(1, 100)), Z):
            print('  closed comparison V >=', threshold, ':', lam >= threshold)
    if dump:
        print('  PHYSICAL MATRICES (each entry is an actual Bob edge cost):')
        for label, matrix in e.items():
            print('   ', label, ':', '; '.join(', '.join(map(str, r)) for r in matrix))
        s = (Z, Z, O)
        total = Z
        print('  X-only attaining trace from C_X=(0,0,1):')
        for label in ('X+', 'R', 'X+', 'R', 'X-', 'R'):
            s, g = normalize(row(s, e[label]))
            total += g
            print('   ', label, ': phase', tuple(map(str, s)), '; increment', g)
        assert s == (Z, Z, O) and total == 6*lam
        print('    total over six physical edges =', total)
        print('  ACTUAL CORE GRAPH: node = (Alice vertex, normalized conditional Bob row); h is potential')
        for i, (a, s) in enumerate(nodes):
            print(f'    {i}: {a} [{", ".join("inf" if v is None else str(v) for v in s)}]; h={potentials[i]}')
        for u, v, w, label in edges:
            print(f'    {u} --{label}, weight {w}--> {v}')
        print('  roots (A free, B free, A Bob0/1/2, B Bob0/1/2) =', roots)
    return lam, tuple(pure)


def main():
    print('Independent replay; Theory pin 09c8d757e653656ade1402a163469f97f895b2de, IV section 206')
    print('proof.txt sha256 =', hashlib.sha256(open('proof.txt', 'rb').read()).hexdigest())
    tx, ty = K(0, F(1, 5)), K(0, F(1, 2))
    # Both tolls lie strictly between theta and 1+theta; angles are unequal irrational.
    intermediate = ((tx, K(F(1, 7))), (ty, K(F(1, 9))))
    report('genuinely intermediate unequal irrational angles', intermediate, True, True)
    report('swapped angle and toll orders', tuple(reversed(intermediate)), True)
    report('r_X=r_Y=1 (a_i=1-theta_i)', ((tx, O-tx), (ty, O-ty)))
    report('rational sign/cap tie and zero value', ((K(F(1, 2)), Z), (ty, K(F(1, 4)))))
    report('both angles above 1/2', ((K(0, F(1, 2)), K(F(1, 5))),
                                   (K(F(1, 2), F(1, 5)), K(F(1, 3)))))
    cases = [
        ('both a=0', Z, Z),
        ('X a=0', Z, K(F(1, 4))),
        ('Y a=0', K(F(1, 4)), Z),
        ('both a=1', O, O),
        ('X a=1; Y intermediate', O, K(F(1, 4))),
        ('Y a=1; X intermediate', K(F(1, 4)), O),
        ('X a>1; Y intermediate', K(2), K(F(1, 4))),
        ('Y a>1; X intermediate', K(F(1, 4)), K(2)),
        ('both a>1', K(2), K(3)),
        ('small positive switch decrement', K(F(1, 40)), K(F(1, 30))),
    ]
    for name, ax, ay in cases:
        report(name, ((tx, ax), (ty, ay)))
    for bump in (K(F(-1, 10)), Z, K(F(1, 10))):
        params = ((tx, 3-tx/3+bump), (ty, 3-ty/3+bump+K(F(1, 10))))
        lam, _ = report('D=3+('+str(bump)+')', params)
        assert lam == max(K(-1), (O-(3+bump))/2)
    print('\nPASS: exact graph closure, branch/seam rows, physical durations, starts, finite horizons, cycle certificates.')
    print('No strict mixing benefit in these exact fixtures. The universal no-mixing proof is in audit.txt.')


if __name__ == '__main__':
    main()
