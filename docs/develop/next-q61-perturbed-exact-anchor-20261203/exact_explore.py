"""Small exact reachable-profile graph; Q(sqrt(2)) arithmetic, no solvers."""
from collections import deque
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
    def cast(value):
        return value if isinstance(value, Q) else Q(value)

    def __add__(self, other):
        other = Q.cast(other)
        return Q(self.a+other.a, self.b+other.b)
    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, other):
        return self+-Q.cast(other)

    def __rsub__(self, other):
        return Q.cast(other)+-self

    def __mul__(self, other):
        other = Q.cast(other)
        return Q(self.a*other.a+2*self.b*other.b,
                 self.a*other.b+self.b*other.a)
    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Q.cast(other)
        norm = other.a*other.a-2*other.b*other.b
        assert norm
        return self*Q(other.a/norm, -other.b/norm)

    def sign(self):
        p, q = self.a, self.b
        if not q:
            return (p > 0)-(p < 0)
        if not p:
            return (q > 0)-(q < 0)
        if (p > 0) == (q > 0):
            return 1 if p > 0 else -1
        square_difference = p*p-2*q*q
        return ((square_difference > 0)-(square_difference < 0))*(1 if p > 0 else -1)

    def __lt__(self, other):
        return (self-Q.cast(other)).sign() < 0

    def __abs__(self):
        return self if self.sign() >= 0 else -self

    def pair(self):
        return [str(self.a), str(self.b)]


Z, HALF, ROOT = Q(), Q(F(1, 2)), Q(0, 1)
a, b, L = ROOT-1, 1-ROOT/2, ROOT/2
h, lam = ROOT/4, (ROOT-1)/8
cm, cp = HALF-h, HALF+h
eps = Q(F(1, 20))
offsets = {'A': Z, 'B': Q(F(1, 7)), 'C': Q(F(-1, 11))}
# name, Alice source/target, displacement, gain, lower/upper clip endpoints.
edges = [
    ('p1', 'A', 'B', a, lam+h*a+offsets['B'], Z, Q(1)),
    ('p2', 'B', 'A', Z, lam-offsets['B'], a+eps, L),
    ('q1', 'A', 'C', -b, lam-h*b+offsets['C'], Z, Q(1)),
    ('q2', 'C', 'A', Z, lam-offsets['C'], Z, a),
    ('r', 'A', 'A', Z, lam-1, Z, Z),
]


def fmt(x):
    return f'{x.a} + ({x.b}) sqrt(2)'


def physical_step(state, edge):
    vertex, x = state
    assert vertex == edge[1]
    raw = x + edge[3]
    y = min(edge[6], max(edge[5], raw))
    overshoot = raw - y
    loss = abs(overshoot)/2 - h*overshoot + (1 if edge[0] == 'r' else 0)
    return (edge[2], y), loss


def graph():
    states = [(v, HALF) for v in ('A', 'B', 'C')]
    index = {s: i for i, s in enumerate(states)}
    queue = deque(states)
    arcs = []
    while queue:
        s = queue.popleft()
        for edge in edges:
            if edge[1] != s[0]:
                continue
            t, loss = physical_step(s, edge)
            if t not in index:
                assert len(states) < 1000, 'Unexpected failure of finite closure'
                index[t] = len(states)
                states.append(t)
                queue.append(t)
            arcs.append((index[s], index[t], edge[0], loss))
    return states, arcs


def minimum_mean(n, arcs):
    # All vertices can start with cost zero; min-plus Karp formula.
    rows = [[Z]*n]
    for _ in range(n):
        row = [None]*n
        for i, j, _, cost in arcs:
            if rows[-1][i] is None:
                continue
            new = rows[-1][i]+cost
            if row[j] is None or new < row[j]:
                row[j] = new
        rows.append(row)
    rates = [(max((rows[n][v]-rows[k][v])/(n-k)
                  for k in range(n) if rows[k][v] is not None), v)
             for v in range(n) if rows[n][v] is not None]
    return min(rates)


def potential(n, arcs, rho):
    # Shortest paths for reduced costs loss-rho; certificate checked directly.
    d = [Z]*n
    for _ in range(n-1):
        new = d.copy()
        for i, j, _, loss in arcs:
            new[j] = min(new[j], d[i]+loss-rho)
        if new == d:
            break
        d = new
    assert all(loss-rho+d[i]-d[j] >= Z for i,j,_,loss in arcs)
    tight = [(i,j,name,loss) for i,j,name,loss in arcs
             if loss-rho+d[i]-d[j] == Z]
    return d, tight


def tight_cycle(n, arcs):
    adj = [[] for _ in range(n)]
    for edge in arcs:
        adj[edge[0]].append(edge)
    active, done, stack = {}, set(), []
    def visit(i):
        active[i] = len(stack)
        for edge in adj[i]:
            j = edge[1]
            if j in active:
                return stack[active[j]:] + [edge]
            if j not in done:
                stack.append(edge)
                result = visit(j)
                if result:
                    return result
                stack.pop()
        active.pop(i)
        done.add(i)
        return None
    for i in range(n):
        if i not in done:
            cycle = visit(i)
            if cycle:
                return cycle
    raise AssertionError('No tight cycle')


def main():
    states, arcs = graph()
    rho, vertex = minimum_mean(len(states), arcs)
    d, tight = potential(len(states), arcs, rho)
    cycle = tight_cycle(len(states), tight)
    assert sum((e[3] for e in cycle), Z) == rho*len(cycle)
    print('states', len(states), 'arcs', len(arcs), 'tight', len(tight))
    print('rho', fmt(rho), 'value', fmt(lam-rho))
    print('cycle length', len(cycle), 'word', ' '.join(e[2] for e in cycle))
    for edge in cycle:
        i,j,name,loss = edge
        print(name, states[i][0], fmt(states[i][1]), '->',
              states[j][0], fmt(states[j][1]), 'loss', fmt(loss))
    print('A phases and shortest-path certificate:')
    for i,(v,x) in enumerate(states):
        if v == 'A':
            print(i, fmt(x), 'd=',fmt(d[i]))


if __name__ == '__main__':
    main()
