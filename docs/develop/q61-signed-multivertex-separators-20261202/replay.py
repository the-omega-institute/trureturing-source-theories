"""Exact fixture checks for the published signed-strip theorem."""

from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from itertools import product


@total_ordering
@dataclass(frozen=True)
class Quadratic:
    rational: Fraction
    irrational: Fraction = Fraction(0)

    def __add__(self, other):
        return Quadratic(self.rational + other.rational,
                         self.irrational + other.irrational)

    def __neg__(self):
        return Quadratic(-self.rational, -self.irrational)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        a, b = self.rational, self.irrational
        c, d = other.rational, other.irrational
        return Quadratic(a * c + 2 * b * d, a * d + b * c)

    def __truediv__(self, divisor):
        return Quadratic(self.rational / divisor, self.irrational / divisor)

    def __lt__(self, other):
        a, b = (self - other).pair
        if a >= 0 and b >= 0:
            return False
        if a <= 0 and b <= 0:
            return True
        return a * a < 2 * b * b if a > 0 else a * a > 2 * b * b

    def __abs__(self):
        return -self if self < ZERO else self

    @property
    def pair(self):
        return self.rational, self.irrational


def q(rational, irrational=0):
    return Quadratic(Fraction(rational), Fraction(irrational))


ZERO, ONE, HALF = q(0), q(1), q(Fraction(1, 2))
ROOT = q(0, 1)
ALPHA = ROOT - ONE
STEPS = ALPHA, ALPHA - ONE


@dataclass(frozen=True)
class Edge:
    source: str
    target: str
    displacement: Quadratic
    gain: Quadratic


def graph(bonus):
    return (
        Edge("A", "A", ALPHA, ZERO),
        Edge("A", "A", ALPHA - ONE, ZERO),
        Edge("B", "B", -ALPHA, -ALPHA / 4),
        Edge("B", "B", ONE - ALPHA, (ONE - ALPHA) / 4),
        Edge("A", "B", ZERO, -ONE),
        Edge("B", "A", ZERO, -ROOT),
        Edge("A", "C", ZERO, -ONE),
        Edge("C", "E", ALPHA, ALPHA),
        Edge("E", "A", q(2), q(3) / 2 - ALPHA / 2 + bonus),
    )


def step(score, edge):
    trial = score + edge.displacement
    new_score = min(ONE, max(ZERO, trial))
    overshoot = trial - new_score
    return new_score, edge.gain - abs(overshoot) / 2, overshoot


def walk(score, edges):
    gain = ZERO
    for edge in edges:
        score, reward, _ = step(score, edge)
        gain += reward
    return score, gain


def offline_minimum(edges):
    costs = []
    for bob in product(range(2), repeat=len(edges) + 1):
        cost = ZERO
        for edge, i, j in zip(edges, bob, bob[1:]):
            sign = ONE if i == 0 else -ONE
            cost += edge.gain + sign * edge.displacement / 2
            if i != j:
                cost += HALF
        costs.append(cost)
    return min(costs)


def alice_words(edges, source, length):
    if length == 0:
        yield ()
        return
    for edge in edges:
        if edge.source == source:
            for tail in alice_words(edges, edge.target, length - 1):
                yield (edge,) + tail


def check_offline_scores(bonus):
    edges = graph(bonus)
    count = 0
    for length in range(1, 6):
        for word in alice_words(edges, "A", length):
            score, gain = walk(HALF, word)
            assert gain - abs(score - HALF) / 2 == offline_minimum(word)
            count += 1
    return count


def check_exact_returns():
    bonus = ALPHA / 2
    rate = (q(3) * ALPHA - ONE) / 10
    assert q(8) * rate <= bonus < q(9) * rate
    edges = graph(bonus)
    outward, contact, back = edges[-3:]
    assert step(ONE - ALPHA, contact) == (ONE, ALPHA, ZERO)
    a_to_b, b_to_a = edges[4:6]
    seam_return = (a_to_b, edges[2], b_to_a, outward, contact, back)
    score = ONE
    for edge, expected_score in zip(
        seam_return, (ONE, ONE - ALPHA, ONE - ALPHA, ONE - ALPHA, ONE, ONE)
    ):
        score, _, overshoot = step(score, edge)
        assert score == expected_score
        assert overshoot == (q(2) if edge == back else ZERO)

    for score in (ZERO, HALF, ONE - ALPHA, ONE):
        assert walk(score, (outward, contact, back)) == (ONE, bonus - score / 2)

    observed = []
    for n in range(6):
        costs = []
        for word in product(edges[:2], repeat=n):
            score, gain = walk(ONE, word)
            assert walk(score, (outward, contact, back))[1] == bonus - score / 2
            costs.append(score - q(2) * gain)
        observed.append(min(costs))

    expected = (ONE, ALPHA, ONE - q(2) * ALPHA, q(3) * ALPHA - ONE,
                q(2) - q(4) * ALPHA, q(5) * ALPHA - q(2))
    assert tuple(observed) == expected
    rates = [(bonus - loss / 2) / (n + 3) for n, loss in enumerate(observed)]
    assert rates[2] == max(rates) == rate
    return rate


IMAGES = ("01", "010")
ERRORS = STEPS


def substitution_addresses(glyph, depth):
    """Yield leaves in word order with their bottom-to-top digits."""
    if depth == 0:
        yield glyph, ()
        return
    preceding_error = ZERO
    for child in IMAGES[int(glyph)]:
        for leaf, digits in substitution_addresses(child, depth - 1):
            yield leaf, digits + (preceding_error,)
        preceding_error += ERRORS[int(child)]


def fractional_part_bounded(value):
    assert -ONE <= value < ONE
    return ONE + value if value < ZERO else value


def check_joint_phase_digits():
    leaves = list(substitution_addresses("0", 7))
    phases = []
    ones = 0
    for n, (letter, digits) in enumerate(leaves):
        error = ZERO
        scale = ONE
        for digit in digits:
            error += scale * digit
            scale *= -ALPHA
        assert error == q(n) * ALPHA - q(ones)
        phases.append(fractional_part_bounded(error))
        ones += int(letter)

    # A->C and the terminal at E have adjacent positions in the same
    # positive strip when C->E is no-clipping. Each pair uses one word.
    coupled, entry_projection, terminal_projection = [], [], []
    for z, y in zip(phases[1:], phases[2:]):
        if ZERO < z < ONE - ALPHA:
            assert y == z + ALPHA
            entry = -ONE - z
            terminal = ONE - ALPHA / 2 + y / 2
            coupled.append(entry + terminal)
            entry_projection.append(entry)
            terminal_projection.append(terminal)
            assert entry + terminal == -z / 2
    assert max(coupled) < ZERO
    assert max(entry_projection) + max(terminal_projection) > ZERO
    for entry_n, terminal_n, mixed_gain in (
        (5, 1, (q(13) - q(9) * ROOT) / 2),
        (29, 5, (q(75) - q(53) * ROOT) / 2),
    ):
        entry_score = phases[entry_n]
        terminal_source = phases[terminal_n]
        assert ZERO < entry_score < ONE - ALPHA
        assert ZERO < terminal_source < ONE - ALPHA
        entry = -ONE - entry_score
        terminal = ONE - ALPHA / 2 + phases[terminal_n + 1] / 2
        assert entry + terminal == mixed_gain > ZERO
    assert (ONE - ALPHA) / 2 > ZERO
    return len(coupled)


if __name__ == "__main__":
    rate = check_exact_returns()
    pair_count = check_joint_phase_digits()
    word_count = check_offline_scores(ZERO) + check_offline_scores(ALPHA / 2)
    print(f"Exact strict value (rational, sqrt(2) coefficient): {rate.pair}")
    print(f"Correlated two-mark checks: {pair_count}")
    print(f"Direct offline Bob payoff checks: {word_count}")
