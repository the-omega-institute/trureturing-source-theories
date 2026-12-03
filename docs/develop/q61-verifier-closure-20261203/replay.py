"""Exact small replay: guard-closure saturation and a nonhalting period.

Uses Fraction pairs a+b*sqrt(2). No floats, repository writes, or builds.
Theory section 60 proves the universal closure statement.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from itertools import product
import json


@total_ordering
@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    def __add__(self, x):
        if not isinstance(x, K):
            x = K(x)
        return K(self.a+x.a, self.b+x.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, x):
        return self + (-x if isinstance(x, K) else -K(x))

    def __mul__(self, x):
        if isinstance(x, K):
            return K(self.a*x.a+2*self.b*x.b, self.a*x.b+self.b*x.a)
        return K(self.a*x, self.b*x)

    __rmul__ = __mul__

    def __truediv__(self, x):
        return K(self.a/x, self.b/x)

    def __lt__(self, x):
        x = x if isinstance(x, K) else K(x)
        a, b = self.a-x.a, self.b-x.b
        if a < 0 < b:
            return a*a > 2*b*b
        if b < 0 < a:
            return a*a < 2*b*b
        return a < 0 or b < 0

    def serial(self):
        return [str(self.a), str(self.b)]


Z, O, TH = K(), K(1), K(-1, 1)
ZERO = (Z, Z, Z)


def update(a, m):
    return tuple(min(a[i]+m[i][j] for i in range(3)) for j in range(3))


def mm(a, b):
    return tuple(tuple(min(a[i][k]+b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def shift(m, t):
    return tuple(tuple(x+t for x in row) for row in m)


def score(z):
    x, y = z
    return ((-x-y)/3, (2*x-y)/3, (2*y-x)/3)


def offset(p):
    return Z if p == "P" else K(2)


def branches(src, dst, d, tests=(), literal=False):
    choices = []
    for i, drift in enumerate(d):
        intervals = ((Z, Z), (O, O)) if i in tests else ((Z, O),)
        axis = []
        for l, u in intervals:
            for k in range(-abs(drift)-1, abs(drift)+2):
                eta = TH*drift-K(k)
                lo, hi = max(l, -eta), min(u, (Z if literal else O)-eta)
                if lo <= hi:
                    axis.append((lo+offset(src), hi+offset(src),
                                 eta+offset(dst)-offset(src)))
        choices.append(axis)
    for (l1, u1, e1), (l2, u2, e2) in product(*choices):
        c = ((Z, u1, u2), (-l1, Z, O), (-l2, O, Z))
        a = (-(e1+e2)/3, (2*e1-e2)/3, (2*e2-e1)/3)
        m = tuple(tuple(c[i][j]+a[j] for j in range(3)) for i in range(3))
        yield {"src": src, "dst": dst, "lo": (l1, l2),
               "hi": (u1, u2), "eta": (e1, e2), "c": c, "m": m}


def choose(src, dst, d, tests, z, literal=False):
    candidates = []
    for e in branches(src, dst, d, tests, literal):
        zz = tuple(z[i]+e["eta"][i] for i in range(2))
        if (all(e["lo"][i] <= z[i] <= e["hi"][i] for i in range(2))
                and all(offset(dst) <= zz[i] < offset(dst)+O for i in range(2))):
            candidates.append((e, zz))
    assert len(candidates) == 1, (src, dst, z, len(candidates))
    return candidates[0]


def reset(e):
    assert e["lo"] == e["hi"]
    u = score(e["lo"])
    return tuple(tuple(-u[i] for _ in range(3)) for i in range(3))


# q0 tests the first counter: zero returns to q0, positive decrements to H.
# The actual run from both counters zero never halts. Select its false
# positive row (b,a,r,s)=(2,5,2,5), as a syntactic path to H.
z, edges, tags, snaps = (Z, Z), [], [], []


def take(tag, src, dst, d, tests=(), snap=None, literal=False):
    global z
    if snap is not None:
        i, target = snap
        delta = target-z[i]
        snaps.append({"tag": tag, "coordinate": i+1, "delta": delta.serial()})
        z = tuple(target if j == i else z[j] for j in range(2))
    e, zz = choose(src, dst, d, tests, z, literal)
    assert update(score(z), e["m"]) == score(zz)
    edges.append(e)
    tags.append(tag)
    z = zz


take("prelude", "P", "X", (0, 0))
take("after-x", "X", "Y", (0, 0), (0,))
take("seed", "Y", "S", (1, 0), (0, 1))
take("start-machine", "S", "q0", (0, 0), (1,))
take("dec-entry", "q0", "L", (-2, 0), (1,))
for i in range(14):
    take(f"bulk-{i+1}", "L", "L", (-2, 5))
take("first-exit", "L", "R", (5, 0), (0,), snap=(0, K(3)))
take("second-exit", "R", "H", (0, 0), (1,), snap=(1, K(3)))
take("halt", "H", "C", (0, 0), (1,))
for i in range(5):
    take(f"cleanup-{i+1}", "C", "C", (-1, 0), (1,))
take("return", "C", "P", (0, 0), (0, 1), literal=True)
assert z == (Z, Z) and len(edges) == 28

closure_checks = 0
for e in edges:
    c, m = e["c"], e["m"]
    c2 = mm(c, c)
    assert mm(c2, c) == c2 and mm(c2, c2) == c2
    assert mm(c, m) == mm(c2, m)
    closure_checks += 3
    if e["lo"] == e["hi"]:
        q = (Z, *e["lo"])
        assert c2 == tuple(tuple(q[j]-q[i] for j in range(3)) for i in range(3))


def period(k, repetitions=1, reward=K(F(1, 10)), start=ZERO):
    a = start
    word = []
    for e in edges:
        word += [e["c"]]*k
        # Keep the literal original singleton-guard return matrix.  The
        # rank-one reset is used only in the separate robust construction.
        word.append(shift(e["m"], reward) if e is edges[-1] else e["m"])
    for _ in range(repetitions):
        for mat in word:
            a = update(a, mat)
    return a, word


period_results = []
reference, _ = period(1)
assert reference[0] == reference[1] == reference[2]
assert reference[0] > K(F(1, 20))
debits = []
a = ZERO
for tag, e in zip(tags, edges):
    before = sum(a, Z)/3
    checked = update(a, e["c"])
    loss = before-sum(checked, Z)/3
    after_second = update(checked, e["c"])
    after_third = update(after_second, e["c"])
    assert after_second == after_third
    if loss != Z or after_second != checked:
        debits.append({"tag": tag, "first_check_mean_loss": loss.serial(),
                       "second_check_mean_loss":
                       ((sum(checked, Z)-sum(after_second, Z))/3).serial(),
                       "third_and_later_mean_loss": Z.serial()})
    mat = shift(e["m"], K(F(1, 10))) if e is edges[-1] else e["m"]
    a = update(checked, mat)
assert a == reference
for k in (0, 1, 2, 7):
    a, word = period(k)
    if k >= 1:
        assert a == reference
    twice, _ = period(k, repetitions=2)
    assert twice == tuple(x*2 for x in a)
    virtual = (K(F(1, 7)), K(F(-2, 9), F(1, 10)), K(F(5, 8)))
    actual_virtual, _ = period(k, repetitions=2, start=virtual)
    lo, hi = min(virtual), max(virtual)
    assert all(twice[j]+lo <= actual_virtual[j] <= twice[j]+hi for j in range(3))
    period_results.append({"checks_per_branch": k, "physical_length": len(word),
                           "scalar_gain": a[0].serial(),
                           "rate": (a[0]/len(word)).serial(),
                           "two_repetitions_exact": True,
                           "arbitrary_finite_start_bound_checked": True})

# Each branch has two effective cases: no check or at least one check.
states = {ZERO}
maximum_states = 1
for edge in edges:
    matrix = shift(edge["m"], K(F(1, 10))) if edge is edges[-1] else edge["m"]
    states = {
        successor
        for state in states
        for successor in (update(state, matrix), update(update(state, edge["c"]), matrix))
    }
    maximum_states = max(maximum_states, len(states))
assert states == {reference}

# Independent complete offline enumeration for two physical matrices.
short = [edges[4]["c"], edges[4]["m"]]
dp = min(update(update(ZERO, short[0]), short[1]))
walk_costs = [sum((short[t][p[t]][p[t+1]] for t in range(2)), Z)
              for p in product(range(3), repeat=3)]
assert dp == min(walk_costs)

# The residual verifier stabilizes after its second application.
q = (Z, K(2), K(2))
c = ((Z, K(2), K(2)), (K(-2), Z, O), (K(-2), O, Z))
u = score(q[1:])
for delta in (K(F(1, 100)), K(F(-1, 100))):
    a = (u[0]-delta/3, u[1]+2*delta/3, u[2]-delta/3)
    for _ in range(2):
        a = update(a, c)
    projected = a
    for _ in range(17):
        a = update(a, c)
    assert a == projected
    assert a[1]-a[0] == K(2) and a[2]-a[0] == K(2)

result = {"arithmetic": "exact Fraction pairs in Q(sqrt(2)); no floats",
          "machine": "test c1: zero->q0; positive decrement->H",
          "actual_run": "c1=c2=0 forever; nonhalting",
          "base_branch_count": 28, "corrections_used_only_to_choose_edges": snaps,
          "actual_nonzero_verifier_debits_for_one_check_per_branch": debits,
          "closure_equalities_checked": closure_checks,
          "mixed_verifier_counts": True,
          "maximum_exact_prefix_states": maximum_states,
          "periods": period_results,
          "offline_vertex_walks_enumerated": len(walk_costs),
          "short_offline_payoff": dp.serial(),
          "singleton_repeated_verifier_checks": 19,
          "all_assertions_passed": True}
print(json.dumps(result, indent=2))
