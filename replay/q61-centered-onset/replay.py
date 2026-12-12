"""Check the Q6.1 physical periods and exact finite values over Q(sqrt(2))."""

from fractions import Fraction
from pathlib import Path
import json
import sys

# Portable in the accepted repository; also runnable from the author directory.
root = Path(__file__).resolve().parent
candidates = [root.parent / "q61-width-cap-219" / "q61-three-next",
              *[ancestor / "trureturing-source-theories/replay/q61-width-cap-219/q61-three-next"
                for ancestor in root.parents]]
helper = next((p for p in candidates if (p / "replay.py").is_file()), None)
if helper is None:
    raise RuntimeError("Run inside the Theory repository beside the accepted q61-width-cap-219 packet")
sys.path.insert(0, str(helper))
from replay import J, K, N, P, S, Z, matrices  # noqa: E402

p, q, width = S, K(1), 3 * S
radius = width / 2
h = K(Fraction(1, 4))


def winning_counts(modes, epsilon):
    best = Z
    counts = None
    length = 0
    while best == Z or epsilon >= (length + 1) * best:
        for plus in range(length + 1):
            minus = length - plus
            displacement = plus * p - minus * q
            debit = max(Z, abs(displacement) - width) / 2
            rate = (epsilon + h * (displacement - width) - debit) / (length + 1)
            if rate > best:
                best, counts = rate, (plus, minus)
        length += modes
    return best, counts, length


def physical_period(plus, minus):
    phase = -radius
    word = []
    while plus or minus:
        if plus and (phase + p <= radius or not minus):
            phase = min(radius, phase + p)
            word.append(P)
            plus -= 1
        else:
            assert phase - q >= -radius
            phase -= q
            word.append(N)
            minus -= 1
    return word + [J] if phase == radius else word + [J] + word[::-1] + [J]


def raw_apply(row, word, matrix):
    for edge in word:
        row = tuple(min(row[i] + matrix[edge][i][j] for i in (0, 1)) for j in (0, 1))
    return row


fixtures = {
    4: (K(Fraction(-1, 18), Fraction(1, 18)), (5, 3)),
    10: (K(Fraction(-13, 180), Fraction(1, 18)), (5, 3)),
    20: (K(Fraction(-7, 55), Fraction(1, 11)), (15, 17)),
    40: (K(Fraction(-169, 1320), Fraction(1, 11)), (15, 17)),
}
results = []
for denominator, parity_fixture in fixtures.items():
    epsilon = K(Fraction(1, denominator))
    matrix = matrices(p, q, radius, h * p, -h * q, epsilon - h * width)
    for modes in (1, 2):
        rate, counts, cutoff = winning_counts(modes, epsilon)
        expected = (epsilon / 4, (3, 0)) if modes == 1 else parity_fixture
        assert (rate, counts) == expected
        word = physical_period(*counts)
        vertex = 0
        for edge in word:
            if edge == J:
                assert vertex == 0
            else:
                vertex = (vertex + 1) % modes
        assert vertex == 0
        start = (-radius / 2, radius / 2)
        out = raw_apply(start, word, matrix)
        assert all(y - x == len(word) * rate for x, y in zip(start, out))
        free = raw_apply((Z, Z), word * 3, matrix)
        assert all(abs(y - x - 3 * len(word) * rate) <= radius / 2 for x, y in zip(start, free))
        results.append(
            {"epsilon": epsilon.data(), "modes": modes, "counts": counts,
             "rate": rate.data(), "period_length": len(word), "first_omitted_length": cutoff}
        )
assert 3 * p == width and sum((3, 0)) % 2 == 1
print(json.dumps({"status": "PASS", "literal_periods": results}, indent=2))
