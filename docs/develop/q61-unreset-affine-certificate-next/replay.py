"""Exact arithmetic replay for the closed-corridor physical fixture."""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
import json
import sys

assert sys.version_info >= (3, 12), sys.version


@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    @staticmethod
    def coerce(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, other):
        other = K.coerce(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + -K.coerce(other)

    def __rsub__(self, other):
        return K.coerce(other) + -self

    def __mul__(self, other):
        other = K.coerce(other)
        return K(self.a * other.a + 2 * self.b * other.b,
                 self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = K.coerce(other)
        denominator = other.a**2 - 2 * other.b**2
        assert denominator
        return self * K(other.a / denominator, -other.b / denominator)

    def sign(self):
        a, b = self.a, self.b
        if not b:
            return (a > 0) - (a < 0)
        if not a:
            return (b > 0) - (b < 0)
        if a > 0 and b > 0:
            return 1
        if a < 0 and b < 0:
            return -1
        discriminant = a * a - 2 * b * b
        assert discriminant
        return ((discriminant > 0) - (discriminant < 0)) * (1 if a > 0 else -1)

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __le__(self, other):
        return (self - other).sign() <= 0

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def pair(self):
        return [str(self.a), str(self.b)]


ZERO, ONE, HALF, SQRT2 = K(), K(1), K(F(1, 2)), K(0, 1)
alpha = SQRT2 - 1
beta = 1 - SQRT2 / 2
width = alpha + beta
lam = (SQRT2 - 1) / 8
slope = SQRT2 / 4
offset = {"A": ZERO, "B": K(F(1, 7)), "C": K(F(-1, 11))}


@dataclass(frozen=True)
class Edge:
    name: str
    src: str
    dst: str
    displacement: K
    gain: K
    lo: K
    hi: K

    def matrix(self):
        f0 = self.gain + self.displacement / 2
        f1 = self.gain - self.displacement / 2
        return ((f0, f0 + HALF - self.lo),
                (f1 + self.hi - HALF, f1))

    def step(self, z):
        y = z + self.displacement
        out = min(self.hi, max(self.lo, y))
        return out, self.gain - abs(y - out) / 2

    def slack(self, z):
        out, gain = self.step(z)
        return gain - lam + slope * (z - out) + offset[self.src] - offset[self.dst]


edges = [
    Edge("p1", "A", "B", alpha, lam + slope * alpha + offset["B"], ZERO, ONE),
    Edge("p2", "B", "A", ZERO, lam - offset["B"], alpha, width),
    Edge("q1", "A", "C", -beta, lam - slope * beta + offset["C"], ZERO, ONE),
    Edge("q2", "C", "A", ZERO, lam - offset["C"], ZERO, alpha),
    Edge("r", "A", "A", ZERO, lam - 1, ZERO, ZERO),
]
by_name = {edge.name: edge for edge in edges}
outgoing = {v: [edge for edge in edges if edge.src == v] for v in offset}


def execute(word, z=HALF):
    total = ZERO
    for edge in word:
        z, gain = edge.step(z)
        total += gain
    return z, total


def vector_execute(word, scores=(ZERO, ZERO)):
    for edge in word:
        matrix = edge.matrix()
        scores = tuple(min(scores[i] + matrix[i][j] for i in range(2)) for j in range(2))
    return scores


def brute_bob(word):
    # Every initial state and every terminal state is included independently.
    return min(sum((edge.matrix()[path[i]][path[i + 1]] for i, edge in enumerate(word)), ZERO)
               for path in product(range(2), repeat=len(word) + 1))


def words(start, max_length):
    frontier = [(start, ())]
    for length in range(1, max_length + 1):
        next_frontier = []
        for vertex, prefix in frontier:
            for edge in outgoing[vertex]:
                word = prefix + (edge,)
                next_frontier.append((edge.dst, word))
                yield edge.dst, word
        frontier = next_frontier


def translation_guard(word):
    lo, hi, displacement = ZERO, ONE, ZERO
    for edge in word:
        displacement += edge.displacement
        lo = max(lo, edge.lo - displacement)
        hi = min(hi, edge.hi - displacement)
    return lo, hi


assert alpha > ZERO and beta > ZERO
assert alpha / beta == SQRT2
assert alpha.a * beta.b - alpha.b * beta.a != 0
assert width == SQRT2 / 2 and width < ONE
assert ZERO < slope < HALF
P = (by_name["p1"], by_name["p2"])
Q = (by_name["q1"], by_name["q2"])
assert translation_guard(P) == (ZERO, beta)
assert translation_guard(Q) == (beta, width)
gain_P = sum((edge.gain for edge in P), ZERO)
gain_Q = sum((edge.gain for edge in Q), ZERO)
assert gain_P == K(F(1, 4)) and gain_Q == ZERO
assert (beta * gain_P + alpha * gain_Q) / (2 * beta + 2 * alpha) == lam
assert (gain_P - gain_Q) / width == slope

rank_one = by_name["r"].matrix()
assert rank_one[0][0] + rank_one[1][1] == rank_one[0][1] + rank_one[1][0]
for z in [K(-100), ZERO, beta, HALF, ONE, K(100)]:
    # Check global matrix rank-one output, also beyond the invariant interval.
    scores = vector_execute((by_name["r"],), ((z - HALF) / 2, -(z - HALF) / 2))
    assert scores[0] - scores[1] + HALF == ZERO

knot_checks = 0
for edge in edges:
    knots = {ZERO, ONE}
    knots.update(x for x in [edge.lo - edge.displacement, edge.hi - edge.displacement]
                 if ZERO <= x <= ONE)
    for z in sorted(knots):
        assert edge.slack(z) <= ZERO, (edge.name, z, edge.slack(z))
        out, gain = edge.step(z)
        scores = vector_execute((edge,), ((z - HALF) / 2, -(z - HALF) / 2))
        assert scores[0] - scores[1] + HALF == out
        assert (scores[0] + scores[1]) / 2 == gain
        knot_checks += 1
    raw = edge.gain - lam - slope * edge.displacement + offset[edge.src] - offset[edge.dst]
    assert raw == (K(-1) if edge.name == "r" else ZERO)

bob_words, periodic_words = 0, 0
for start in offset:
    for end, word in words(start, 8):
        scores = vector_execute(word)
        z, mean = execute(word)
        assert min(scores) == mean - abs(z - HALF) / 2
        assert min(scores) == brute_bob(word)
        bob_words += 1
        if end == start:
            displacement = sum((edge.displacement for edge in word), ZERO)
            if any(edge.name == "r" for edge in word):
                fixed, _ = execute(word, ZERO)
            else:
                assert displacement != ZERO
                fixed, _ = execute(word, ONE if displacement > ZERO else ZERO)
            fixed_after, cycle_gain = execute(word, fixed)
            assert fixed_after == fixed
            assert cycle_gain < lam * len(word)
            periodic_words += 1

# Execute an actual aperiodic word from the genuine score vector.
z, mean, score_vector = HALF, ZERO, (ZERO, ZERO)
physical_length, plus_count, minus_count = 0, 0, 0
first_returns = []
for k in range(1, 4097):
    word = P if z < beta else Q
    if word == P:
        plus_count += 1
    else:
        minus_count += 1
    for edge in word:
        y = z + edge.displacement
        assert edge.lo <= y <= edge.hi
        assert edge.slack(z) == ZERO
        z, gain = edge.step(z)
        mean += gain
    physical_length += len(word)
    score_vector = vector_execute(word, score_vector)
    assert mean == physical_length * lam + slope * (z - HALF)
    assert score_vector[0] - score_vector[1] + HALF == z
    assert min(score_vector) == physical_length * lam + slope * (z - HALF) - abs(z - HALF) / 2
    assert z == HALF + plus_count * alpha - minus_count * beta
    assert ZERO <= z < width
    if k <= 8:
        first_returns.append({"word": [edge.name for edge in word], "phase": z.pair()})

print(json.dumps({
    "lambda_rational_sqrt2_coefficients": lam.pair(),
    "rank_one_marker": "r",
    "exact_branch_knot_checks": knot_checks,
    "legal_words_checked_against_all_free_endpoint_bob_walks": bob_words,
    "maximum_short_word_length": 8,
    "closed_words_with_strict_periodic_rate_check": periodic_words,
    "executed_rotation_returns": plus_count + minus_count,
    "executed_physical_edges": physical_length,
    "plus_returns": plus_count,
    "minus_returns": minus_count,
    "first_returns": first_returns,
    "all_assertions_passed": True,
}, indent=2))
