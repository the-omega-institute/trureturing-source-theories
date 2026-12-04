#!/usr/bin/env python3
"""Independent exact audit: integer triples, direct isqrt phases, raw matrices.

Publication adaptation: sibling winning-word input and result filename only.
No import from the author's replay. No floating point enters a decision.
"""
from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import hashlib
import json


@total_ordering
@dataclass(frozen=True)
class E:
    a: int = 0
    b: int = 0
    c: int = 1

    def __post_init__(self):
        assert self.c != 0
        g = gcd(gcd(self.a, self.b), self.c)
        if self.c < 0:
            g = -g
        for name, value in zip(('a', 'b', 'c'), (self.a//g, self.b//g, self.c//g)):
            object.__setattr__(self, name, value)

    @staticmethod
    def coerce(x):
        return x if isinstance(x, E) else E(x)

    def __neg__(self):
        return E(-self.a, -self.b, self.c)

    def __add__(self, other):
        y = E.coerce(other)
        return E(self.a*y.c + y.a*self.c, self.b*y.c+y.b*self.c, self.c*y.c)

    __radd__ = __add__

    def __sub__(self, other):
        return self+-E.coerce(other)

    def __rsub__(self, other):
        return E.coerce(other)+-self

    def __mul__(self, other):
        y = E.coerce(other)
        return E(self.a*y.a+2*self.b*y.b, self.a*y.b+self.b*y.a, self.c*y.c)

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = E.coerce(other)
        norm = y.a*y.a-2*y.b*y.b
        assert norm != 0
        return E((self.a*y.a-2*self.b*y.b)*y.c,
                 (self.b*y.a-self.a*y.b)*y.c, self.c*norm)

    def __rtruediv__(self, other):
        return E.coerce(other)/self

    def sign(self):
        a, b = self.a, self.b
        if a >= 0 and b >= 0:
            return int(a+b > 0)
        if a <= 0 and b <= 0:
            return -int(a+b < 0)
        if a > 0:
            return 1 if a*a > 2*b*b else -1
        return 1 if 2*b*b > a*a else -1

    def __lt__(self, other):
        return (self-E.coerce(other)).sign() < 0

    def __eq__(self, other):
        if not isinstance(other, (E, int)):
            return False
        return (self-E.coerce(other)).a == 0 and (self-E.coerce(other)).b == 0

    def __hash__(self):
        return hash((self.a, self.b, self.c))

    def __abs__(self):
        return self if self.sign() >= 0 else -self

    def floor(self):
        lo = (self.a+min(self.b, 2*self.b))//self.c-1
        hi = (self.a+max(self.b, 2*self.b))//self.c+1
        while hi-lo > 1:
            mid = (lo+hi)//2
            if E(mid) <= self:
                lo = mid
            else:
                hi = mid
        assert E(lo) <= self < E(lo+1)
        return lo

    def pair(self):
        return [str(Fraction(self.a, self.c)), str(Fraction(self.b, self.c))]


Z, O = E(), E(1)
alpha, s = E(-1, 1), E(2, -1)
COUNTS = {}


def count(key, n=1):
    COUNTS[key] = COUNTS.get(key, 0)+n


def phase(n):
    # floor(n*sqrt(2)) is the INTEGER square root of 2*n*n.
    return E(-isqrt(2*n*n), n)


def matrices(e):
    return {'A': ((alpha/2, -alpha/2), (alpha/2+s, -alpha/2)),
            'B': ((-s/2, -s/2), (1-s/2, s/2)),
            'Z': ((e-s/2, e-s/2), (e+s/2, e+s/2))}


def row_step(row, q):
    return tuple(min(row[i]+q[i][j] for i in (0, 1)) for j in (0, 1))


def phase_step(x, letter, e):
    if letter == 'A':
        return (x+alpha, Z, False) if x <= s else (O, -(x-s)/2, True)
    if letter == 'B':
        return (x-s, Z, False) if x >= s else (Z, -(s-x)/2, True)
    return Z, e-abs(x-s)/2, True


def closed_test(e, theta):
    if theta < Z:
        return False
    if theta == Z:
        return e == Z
    for d in range(1, (e/theta).floor()+1):
        count('closed_threshold_return_comparisons')
        if e-abs(phase(d-1)-s)/2 > d*theta:
            return False
    return True


def solve(e):
    if e == Z:
        return Z, {'epsilon': e.pair(), 'maximum': Z.pair()}
    h, q = 3, 2
    while E(q) < 1/e:
        old_h, old_q = h, q
        h, q = 3*h+4*q, 2*h+3*q
        assert q <= 6*old_q
    assert h*h-2*q*q == 1
    eta = E(h, -q)
    assert Z < eta < E(1)/(2*q) <= e/2
    assert phase(q-1) == s-eta
    assert E(q) <= 6/e
    witness = (e-eta/2)/q
    assert witness > e*e/8
    cap = (e/witness).floor()
    best, records, first = Z, [], None
    for d in range(1, cap+1):
        displacement = phase(d-1)-s
        assert abs(displacement) > E(1)/(4*d)
        gain = e-abs(displacement)/2
        r = gain/d
        count('independent_return_comparisons')
        if r > Z:
            assert E(d) > 1/(8*e)
            assert r < 8*e*e
            first = first or d
        if r > best:
            best = r
            records.append({'duration': d, 'gain': gain.pair(), 'rate': r.pair()})
    assert best >= witness
    tail = (e/best).floor()
    assert tail <= cap and e/(tail+1) < best
    assert e*e/8 <= best < 8*e*e
    assert E(records[-1]['duration']) <= 8/e
    for theta in (-O, Z, best*999/1000, best, best*1001/1000, e):
        assert closed_test(e, theta) == (best <= theta)
        count('closed_threshold_decisions')
    return best, {'epsilon': e.pair(), 'maximum': best.pair(),
                  'pell_witness_duration': q, 'pell_certified_scan_cap': cap,
                  'optimal_tail_cutoff': tail, 'first_positive_duration': first,
                  'records': records}


def physical_and_words(e, value):
    qs = matrices(e)
    points = sorted({E(k, 0, 16) for k in range(17)} | {s, s-alpha/16, s+alpha/16})
    for x in points:
        for letter, mat in qs.items():
            raw = row_step((x/2, -x/2), mat)
            y, g, reset = phase_step(x, letter, e)
            assert raw == (g+y/2, g-y/2)
            assert Z <= y <= O
            if letter in 'AB':
                assert reset == ((x > s) if letter == 'A' else (x < s))
            count('raw_formula_and_guard_checks')
    assert phase_step(s, 'A', e) == (O, Z, False)
    assert phase_step(s, 'B', e) == (Z, Z, False)
    assert phase_step(s, 'Z', e) == (Z, e, True)
    count('literal_contacts', 3)
    maxima = [None]*8

    def visit(word, row, x, g):
        n = len(word)
        assert row == (g+x/2, g-x/2)
        assert min(row) == g-x/2 <= n*value
        count('original_word_upper_bounds')
        maxima[n] = min(row) if maxima[n] is None else max(maxima[n], min(row))
        if n <= 4:
            brute = min(sum((qs[c][states[i]][states[i+1]] for i, c in enumerate(word)), Z)
                        for states in product((0, 1), repeat=n+1))
            assert brute == min(row)
            count('independent_bob_walks', 2**(n+1))
        if n == 7:
            return
        for letter, mat in qs.items():
            y, dg, _ = phase_step(x, letter, e)
            visit(word+letter, row_step(row, mat), y, g+dg)
    visit('', (Z, Z), Z, Z)
    return [v.pair() for v in maxima]


def reset_graph(D):
    e = E(1, 0, 16*D)
    qs = matrices(e)
    arcs, types = [], {c: 0 for c in 'ABZ'}
    for seed in (0, 1):
        row = (E(seed)/2, -E(seed)/2)
        x = E(seed)
        for d in range(1, D+1):
            assert x != s
            assert abs(x-s) > E(1)/(4*d)
            assert row == (x/2, -x/2)
            for c, mat in qs.items():
                y, gain, reset = phase_step(x, c, e)
                raw = row_step(row, mat)
                assert raw == (gain+y/2, gain-y/2)
                if not reset:
                    continue
                assert y in (Z, O) and gain < Z
                if c == 'Z':
                    assert gain < e-E(1)/(8*D)
                target = 0 if y == Z else 1
                arcs.append((seed, target, d, gain))
                types[c] += 1
                count('negative_first_reset_arcs')
            c = 'A' if x < s else 'B'
            row = row_step(row, qs[c])
            x = row[0]-row[1]
    assert len(arcs) == 4*D
    candidates = [(g/d, (d,)) for u, v, d, g in arcs if u == v]
    left = [a for a in arcs if a[:2] == (0, 1)]
    right = [a for a in arcs if a[:2] == (1, 0)]
    for _, _, d, g in left:
        for _, _, d2, g2 in right:
            candidates.append(((g+g2)/(d+d2), (d, d2)))
    # Every simple cycle on two labels is one loop or a two-edge cycle.
    rate, durations = max(candidates)
    assert rate < Z
    count('truncated_simple_cycle_rates', len(candidates))
    return {'D': D, 'epsilon': e.pair(), 'edge_counts': types,
            'exact_S_D': rate.pair(), 'max_cycle_edge_durations': durations}


def multiply(p, q):
    return tuple(tuple(min(p[i][k]+q[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


def winning_word():
    e, expected = E(1, 0, 4096), E(-6887423, 4870144, 9740288)
    qs = matrices(e)
    word = ''.join('A' if phase(i) < s else 'B' for i in range(2377))+'Z'
    author = (Path(__file__).resolve().parent/'winning-word.txt').read_text()
    assert word+'\n' == author
    mat = qs[word[0]]
    for c in word[1:]:
        mat = multiply(mat, qs[c])
        count('raw_period_matrix_products')
    gain = 2378*expected
    assert row_step((Z, Z), mat) == (gain, gain)
    assert min(mat[0][0], mat[1][1], (mat[0][1]+mat[1][0])/2) == gain
    row = (Z, Z)
    for k in range(1, 6):
        row = row_step(row, mat)
        assert row == (k*gain, k*gain)
        count('exact_repeated_period_rows')
    for x in (Z, s, O):
        for c in 'ABZ':
            initial = row_step((x/2, -x/2), qs[c])
            bound = max(abs(v) for v in initial)
            row, reference = initial, (Z, Z)
            for _ in range(5):
                row = row_step(row, mat)
                reference = row_step(reference, mat)
                assert max(abs(a-b) for a, b in zip(row, reference)) <= bound
                count('connector_nonexpansiveness_checks')
    return {'length': len(word), 'letters': {c: word.count(c) for c in 'ABZ'},
            'value': expected.pair(), 'gain': gain.pair(),
            'matrix': [[v.pair() for v in r] for r in mat],
            'word_sha256': hashlib.sha256((word+'\n').encode()).hexdigest()}


def main():
    cases = []
    for e in (Z, E(1, 0, 8), E(1, 0, 16), E(1, 0, 64), E(1, 0, 256),
              E(1, 0, 1024), E(1, 0, 4096), alpha/8, s/32, E(3, -2, 128)):
        best, record = solve(e)
        if e in (Z, E(1, 0, 8), E(1, 0, 4096), alpha/8):
            record['finite_horizon_raw_maxima_0_to_7'] = physical_and_words(e, best)
        cases.append(record)
    for theta in (-O, Z, O):
        assert closed_test(Z, theta) == (Z <= theta)
        count('closed_threshold_decisions')
    result = {'status': 'PASS', 'arithmetic': 'independent normalized integer triples in Q(sqrt(2))',
              'phase_method': 'direct integer square roots, not author recurrence',
              'value_cases': cases, 'reset_graphs': [reset_graph(d) for d in (1, 4, 16, 64, 256)],
              'explicit_winner': winning_word(), 'counts': COUNTS}
    target = Path(__file__).with_name('cutoff-independent-result.json')
    target.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'counts': COUNTS, 'result': str(target)}, sort_keys=True))


if __name__ == '__main__':
    main()
