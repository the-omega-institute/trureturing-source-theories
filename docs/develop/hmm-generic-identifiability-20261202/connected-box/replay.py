"""Exact rational checks for proof.txt. Run with python3 replay.py."""

from fractions import Fraction as F
from itertools import product
from math import prod


def transition(s):
    stay = F(5, 8) + s * F(1, 8)
    return ((stay, 1 - stay), (1 - stay, stay))


def emissions(v):
    m = len(v) + 1
    first = tuple((1 + F(a)) / (2 * m) for a in v)
    p = first + (1 - sum(first),)
    assert sum(p) == 1 and min(p) >= F(1, 2 * m)
    return p


def word_probability(s, p, word):
    if not word:
        return F(1)
    a = transition(s)
    return sum(
        F(1, 2) * p[word[0]] * prod(
            a[i][j] * p[symbol]
            for i, j, symbol in zip(path, path[1:], word[1:])
        )
        for path in product(range(2), repeat=len(word))
    )


def chain_length(k, r):
    height = max(576 * r, 6 * k)
    exponent = k * 8**k * (4 + height.bit_length() + 2 * k)
    exponent += 8 + r.bit_length()
    assert 1 << exponent.bit_length() > exponent
    return exponent.bit_length()


def exact_chain(length):
    chain = [F(1, 4)]
    for _ in range(length):
        chain.append(chain[-1] ** 2)
    return chain


def fold(s, h_total, tolerance):
    return s * h_total - tolerance * s * (1 - s)


def main():
    # Feasible oracle system x = 1.
    u = F(1, 3)
    h = (3 * u - 1) ** 2 / 64
    assert h == 0
    p = emissions((F(1, 2), 0, 0))
    assert emissions((F(1, 2), h, h * u)) == p
    assert p == (F(3, 16), F(1, 8), F(1, 8), F(9, 16))
    for length in range(4):
        for word in product(range(len(p)), repeat=length):
            iid = prod(p[symbol] for symbol in word)
            assert word_probability(0, p, word) == word_probability(1, p, word) == iid

    # Infeasible oracle system x = y = z = 1 and x + y = z.
    # The residual relation d − a − b + c = 1 gives the global bound.
    x, y, z = F(3, 4), F(3, 4), F(5, 4)
    a, b, c, d = x - 1, y - 1, z - 1, x + y - z
    assert d - a - b + c == 1
    assert (a*a + b*b + c*c + d*d) / 64 == F(1, 256)

    # The connected example x = 1, x + x = y has its root on y = 2.
    length = chain_length(2, 2)
    chain = exact_chain(length)
    assert all(0 < t < F(1, 4) for t in chain[1:])
    assert chain[-1] == F(1, 1 << (2 * (1 << length)))
    tolerance = chain[-1] ** 2 / 16
    w = (F(1, 3), F(1)) + tuple(4 * t for t in chain[1:])
    zero = F(0)
    assert fold(0, zero, tolerance) == fold(1, zero, tolerance)
    assert fold(F(1, 4), zero, tolerance) == fold(F(3, 4), zero, tolerance)
    p_box = emissions(w + (F(1, length + 2),))
    assert word_probability(0, p_box, (1, 0)) == word_probability(1, p_box, (1, 0))

    # Move into the box interior while preserving the strict inequality.
    u_y = 1 - chain[-1] / 64
    residual = 2 - (1 + 3 * u_y) / 2
    h_total = residual ** 2 / 32
    assert 0 < u_y < 1 and 0 < h_total < tolerance
    partner_sum = 1 - h_total / tolerance
    first, second = partner_sum / 4, 3 * partner_sum / 4
    assert 0 < first < second < 1
    assert fold(first, h_total, tolerance) == fold(second, h_total, tolerance)
    assert fold(first, tolerance, tolerance) < fold(second, tolerance, tolerance)
    assert fold(first, F(1, 256), zero) < fold(second, F(1, 256), zero)

    low, high = (transition(s)[0][0] - transition(s)[0][1] for s in (0, 1))
    assert (low, high) == (F(1, 4), F(1, 2))
    assert (high - low) / 2 == F(1, 8)
    assert ((high - low) / 2) ** 2 == F(1, 64)
    print("Passed exact oracle, connected-box, and minimax endpoint checks.")


if __name__ == "__main__":
    main()
