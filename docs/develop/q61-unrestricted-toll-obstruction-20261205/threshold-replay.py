"""Replay the closed-threshold suffixes over the original quadratic field."""

from fractions import Fraction
from itertools import combinations

from replay import K, ONE, THETA, ZERO, propagate, rotations


def main():
    cases = longest = 0
    for k in range(1, 21):
        previous, denominator = 0, 1
        while denominator < 32 * k:
            previous, denominator = denominator, 2 * denominator + previous
        assert denominator < 96 * k
        orbit = [ZERO]
        for _ in range(1, denominator):
            value = orbit[-1] + THETA
            orbit.append(value if value < ONE else value - ONE)
        occupied = sorted(orbit[:k + 1])
        for left, right in combinations(occupied, 2):
            assert K(Fraction(1, 4 * k)) < right - left
            j = next(j for j, phase in enumerate(orbit) if ONE - right < phase < ONE - left)
            suffix, _ = rotations(j, 'X')
            assert suffix[0] == 'X+'
            suffix[0] = 'X-'
            suffix.append('p1')
            assert len(suffix) <= 96 * k + 1
            assert min(propagate(suffix, (ZERO, left, occupied[-1]))) < K(-32)
            assert min(propagate(suffix, (ZERO, right, occupied[0]))) > K(-32)
            cases += 1
            longest = max(longest, len(suffix))
    assert min(propagate(['p1'])) == K(-32)
    print(f'{cases} exact closed-threshold separations, longest tested suffix {longest}')


if __name__ == '__main__':
    main()
