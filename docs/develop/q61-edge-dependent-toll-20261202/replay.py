"""Exact replay of the four-vertex edge-dependent switching example."""

from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from itertools import product


@total_ordering
@dataclass(frozen=True)
class Quadratic:
    rational: Fraction
    radical: Fraction

    def __add__(self, other):
        return Quadratic(self.rational + other.rational,
                         self.radical + other.radical)

    def __neg__(self):
        return Quadratic(-self.rational, -self.radical)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        a, b = self.rational, self.radical
        c, d = other.rational, other.radical
        return Quadratic(a * c + 2 * b * d, a * d + b * c)

    def __truediv__(self, divisor):
        return Quadratic(self.rational / divisor, self.radical / divisor)

    def __lt__(self, other):
        difference = self - other
        a, b = difference.rational, difference.radical
        if a >= 0 and b >= 0:
            return False
        if a <= 0 and b <= 0:
            return True
        if a > 0:
            return a * a < 2 * b * b
        return a * a > 2 * b * b

    def __abs__(self):
        return -self if self < ZERO else self


def q(rational=0, radical=0):
    return Quadratic(Fraction(rational), Fraction(radical))


ZERO, ONE = q(), q(1)
HALF = ONE / 2
ALPHA = q(-1, 1)
LOW, EPSILON, SLOPE = ONE / 3, ONE / 1000, ONE / 32
HIGH = ONE - ALPHA - EPSILON
BONUS = ONE / 20
RATE = q(Fraction(8707, 864000), Fraction(-1, 288))


@dataclass(frozen=True)
class Edge:
    label: str
    source: str
    target: str
    drift: Quadratic
    mean: Quadratic
    low: Quadratic = ZERO
    high: Quadratic = ONE

    def fees(self):
        f0 = self.mean + self.drift / 2
        f1 = self.mean - self.drift / 2
        return ((f0, f0 + HALF - self.low),
                (f1 + self.high - HALF, f1))


def graph(bonus, high=HIGH):
    return (
        Edge("+", "A", "A", ALPHA, ZERO),
        Edge("-", "A", "A", ALPHA - ONE, ZERO),
        Edge("a", "B", "B", -ALPHA, -SLOPE * ALPHA),
        Edge("b", "B", "B", ONE - ALPHA, SLOPE * (ONE - ALPHA)),
        Edge("x", "A", "B", ZERO, SLOPE * LOW, low=LOW),
        Edge("y", "B", "A", ZERO, -SLOPE * high, high=high),
        Edge("c", "A", "C", ZERO, -ONE),
        Edge("e", "C", "E", ALPHA, ALPHA),
        Edge("r", "E", "A", q(2), q(3) / 2 - ALPHA / 2 + bonus),
    )


def step(z, edge):
    trial = z + edge.drift
    target = min(edge.high, max(edge.low, trial))
    overshoot = trial - target
    return target, edge.mean - abs(overshoot) / 2, overshoot


def walk(z, edges):
    gain = ZERO
    for edge in edges:
        z, reward, _ = step(z, edge)
        gain += reward
    return z, gain


def score_by_columns(edges):
    scores = (ZERO, ZERO)
    for edge in edges:
        fees = edge.fees()
        scores = tuple(min(scores[i] + fees[i][j] for i in range(2))
                       for j in range(2))
    return min(scores)


def exhaustive_bob_minimum(edges):
    matrices = tuple(edge.fees() for edge in edges)
    minimum = None
    for vertices in product(range(2), repeat=len(edges) + 1):
        payoff = sum((fees[i][j]
                      for fees, i, j in zip(matrices, vertices, vertices[1:])),
                     ZERO)
        minimum = payoff if minimum is None else min(minimum, payoff)
    return minimum


def alice_words(edges, source, length):
    if length == 0:
        yield ()
        return
    for edge in edges:
        if edge.source == source:
            for suffix in alice_words(edges, edge.target, length - 1):
                yield (edge,) + suffix


def verify_literal_payoffs():
    checks = 0
    for bonus in (-BONUS, ZERO, BONUS):
        edges = graph(bonus)
        for length in range(1, 6):
            for word in alice_words(edges, "A", length):
                z, gain = walk(HALF, word)
                payoff = gain - abs(z - HALF) / 2
                assert payoff == exhaustive_bob_minimum(word)
                checks += 1
    return checks


def period_candidates(edges, bonus):
    for length in range(7):
        for prefix in alice_words(edges[:6], "A", length):
            if prefix and prefix[-1].target != "A":
                continue
            z, gain = walk(ONE, prefix)
            cost = z - q(2) * gain
            labels = "".join(edge.label for edge in prefix)
            rate = (bonus - cost / 2) / (length + 3)
            yield length, labels, cost, rate


def verify_period_scan():
    edges = graph(BONUS)
    by_label = {edge.label: edge for edge in edges}
    detour = edges[-3:]
    assert q(9) * RATE <= BONUS < q(10) * RATE
    assert q(10) * RATE - BONUS > ONE / 100000
    expected = (ONE, ALPHA, ONE - q(2) * ALPHA,
                q(3) * ALPHA - ONE, q(Fraction(1997, 48000)),
                q(5) * ALPHA - q(2),
                ALPHA / 16 - q(Fraction(907, 48000)))
    minimizing = (("",), ("-",), ("--",), ("-+-",), ("-xay",),
                  ("-+-+-",), ("-xbay-", "-xaby-"))
    winners = set(minimizing[6])
    candidates = list(period_candidates(edges, BONUS))
    for length, count in enumerate((1, 2, 5, 14, 41, 122, 365)):
        group = [(labels, cost) for n, labels, cost, _ in candidates
                 if n == length]
        assert len(group) == count
        assert min(cost for _, cost in group) == expected[length]
        assert {labels for labels, cost in group if cost == expected[length]} == set(
            minimizing[length])
    assert max(rate for _, _, _, rate in candidates) == RATE
    assert {labels for _, labels, _, rate in candidates if rate == RATE} == winners
    competing = max(rate for _, labels, _, rate in candidates if labels not in winners)
    assert competing == q(Fraction(2803, 672000)) < RATE - ONE / 100000

    for labels, seam in (("-xbay-cer", ONE), ("-xaby-cer", ZERO)):
        period = tuple(by_label[label] for label in labels)
        endpoints = (ALPHA, ALPHA, seam, ONE - ALPHA, HIGH, ZERO, ZERO, ALPHA, ONE)
        overshoots = (ZERO, ZERO, ZERO, ZERO, EPSILON, -EPSILON, ZERO, ZERO, q(0, 1))
        z = ONE
        for edge, endpoint, expected_overshoot in zip(period, endpoints, overshoots):
            z, _, overshoot = step(z, edge)
            assert (z, overshoot) == (endpoint, expected_overshoot)
        assert walk(ONE, period) == (ONE, q(9) * RATE)
        assert exhaustive_bob_minimum(detour + period) == BONUS - HALF + q(9) * RATE
        for copies in range(9):
            word = detour + period * copies
            assert score_by_columns(word) == BONUS - HALF + q(9 * copies) * RATE

    for epsilon in (EPSILON - ONE / 1000000, EPSILON + ONE / 1000000):
        candidates = list(period_candidates(graph(BONUS, ONE - ALPHA - epsilon), BONUS))
        rate = (BONUS - SLOPE * (ALPHA - LOW) - (ONE - SLOPE) * epsilon) / 9
        assert q(9) * rate <= BONUS < q(10) * rate
        assert max(candidate for _, _, _, candidate in candidates) == rate
        assert {labels for _, labels, _, candidate in candidates
                if candidate == rate} == winners


def verify_contacts_and_threshold_witnesses():
    edges = graph(ZERO)
    first_switch, second_switch = edges[4:6]
    detour = edges[-3:]
    assert step(LOW, first_switch) == (LOW, SLOPE * LOW, ZERO)
    assert step(HIGH, second_switch) == (HIGH, -SLOPE * HIGH, ZERO)
    assert step(ONE - ALPHA, detour[1]) == (ONE, ALPHA, ZERO)
    for score in (ZERO, LOW, HALF, HIGH, ONE - ALPHA, ONE):
        assert walk(score, detour) == (ONE, -score / 2)
    assert walk(LOW, edges[4:6]) == (LOW, SLOPE * (LOW - HIGH))
    inverse = (edges[0], first_switch, edges[2], second_switch)
    assert walk(LOW, inverse) == (LOW, SLOPE * (LOW - HIGH - ALPHA))
    by_label = {edge.label: edge for edge in edges}
    z = ONE
    contacts = (ONE, ONE - ALPHA, ONE - q(2) * ALPHA, ONE - q(2) * ALPHA,
                ONE - ALPHA, ONE - ALPHA, ONE, ONE)
    for label, endpoint in zip("xaay+cer", contacts):
        z, _, overshoot = step(z, by_label[label])
        assert (z, overshoot) == (endpoint, q(2) if label == "r" else ZERO)

    first_entry = ALPHA
    fifth_entry = q(5) * ALPHA - q(2)
    assert ZERO < fifth_entry < first_entry < ONE - ALPHA
    assert first_entry / 2 - fifth_entry == (q(13) - q(0, 9)) / 2 > ZERO

    # Follow the A rotation and test smaller positive translated detour
    # entries. The proof uses density to obtain the full supremum.
    entry = ONE
    smallest = ONE
    improvements = 0
    for _ in range(500):
        edge = edges[0] if entry + ALPHA <= ONE else edges[1]
        entry, gain, overshoot = step(entry, edge)
        assert gain == overshoot == ZERO
        assert entry > ZERO
        if entry < smallest and entry < ONE - ALPHA:
            smallest = entry
            final, gain = walk(entry, detour)
            assert final == ONE and gain == -entry / 2
            improvements += 1
    assert improvements >= 4


if __name__ == "__main__":
    verify_period_scan()
    verify_contacts_and_threshold_witnesses()
    checks = verify_literal_payoffs()
    print("Exact value: 8707/864000 - sqrt(2)/288")
    print("Seven duration minima, literal contacts and both genuine-start periods verified.")
    print(f"{checks} direct comparisons with exhaustive offline Bob paths passed.")
