#!/usr/bin/env python3
"""Publication owner's separate physical-matrix audit of the mixed strip.

Standard library, assertions enabled. No author/reviewer checker is imported.
Run python3 -B mixed_positive_check.py. Writes exact evidence beside this file.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from itertools import product
from pathlib import Path
import hashlib
import json


@total_ordering
@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    def __add__(self, other):
        o = other if isinstance(other, K) else K(other)
        return K(self.a+o.a, self.b+o.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self+-scalar(other)

    def __rsub__(self, other):
        return scalar(other)+-self

    def __mul__(self, other):
        o = scalar(other)
        return K(self.a*o.a+2*self.b*o.b, self.a*o.b+self.b*o.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        o = scalar(other)
        den = o.a*o.a-2*o.b*o.b
        assert den
        return self*K(o.a/den, -o.b/den)

    def __eq__(self, other):
        if not isinstance(other, (K, int, F)):
            return NotImplemented
        o = scalar(other)
        return self.a == o.a and self.b == o.b

    def __lt__(self, other):
        d = self-scalar(other)
        if not d.b:
            return d.a < 0
        if d.a >= 0:
            return d.b < 0 and d.a*d.a < 2*d.b*d.b
        return d.b <= 0 or d.a*d.a > 2*d.b*d.b

    def __hash__(self):
        return hash(self.a) if not self.b else hash((self.a, self.b))


def scalar(x):
    return x if isinstance(x, K) else K(x)


Z, O = K(), K(1)
T, R_TOLL, V = K(0, F(1, 2)), K(0, F(1, 4)), K(0, F(1, 3))
D, Q = T-R_TOLL, O-T
RETURN = tuple(tuple(K(x) for x in row) for row in ((0, 1, 1), (0, 0, 1), (0, 1, 0)))
SHORT = ('X+', 'R', 'Y+', 'R')
LONG = ('X-', 'R', 'X+', 'R', 'Y+', 'R')


def physical(t, r, axis, minus=False):
    # Expanded independently from the displayed physical cost definition.
    q = O-t
    m = ((q/3, O-2*q/3, O+q/3),
         (-2*q/3, -2*q/3, O+q/3),
         (q/3, -r-2*q/3, q/3)) if minus else (
         (-t/3, O-t/3, O-t/3),
         (-t/3, 2*t/3, O-t/3),
         (-t/3, 2*t/3-r, -t/3))
    p = (0, 1, 2) if axis == 'X' else (0, 2, 1)
    return tuple(tuple(m[p[i]][p[j]] for j in range(3)) for i in range(3))


def game(a, ty):
    out = {'R': RETURN}
    for axis, t, r in [('X', T, R_TOLL), ('Y', ty, ty+a)]:
        for minus, sign in enumerate('+-'):
            out[axis+sign] = physical(t, r, axis, bool(minus))
    return out


def run(edges, s, word):
    for label in word:
        m = edges[label]
        s = tuple(min(s[i]+m[i][j] for i in range(3)) for j in range(3))
    return s


def line(a, z):
    return Z, z, z-a


def norm(s):
    g = min(s)
    return tuple(x-g for x in s), g


def floor_k(x):
    # No float conversion; fixtures and loop lengths make this bound cheap.
    lo, hi = -1, 1
    while K(lo) > x:
        lo *= 2
    while K(hi) <= x:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if K(mid) <= x:
            lo = mid
        else:
            hi = mid
    return lo


def fixture(a, ty, count=384):
    e = D-a
    assert Z < a < D and Z < e < Q and ty >= e
    assert e.a*Q.b != e.b*Q.a  # e/q is irrational, by coefficient comparison.
    edges = game(a, ty)
    contacts = []
    for z in (a, T, O-e, O):
        if z <= O-e:
            raw = run(edges, line(a, z), SHORT)
            g = -(T+ty)/3
            assert raw == tuple(g+x for x in line(a, z+e))
            contacts.append({'z': z, 'word': SHORT, 'phase': line(a, z+e), 'gain': g})
        if z >= O-e:
            raw = run(edges, line(a, z), LONG)
            g = (Q-T-ty)/3
            assert raw == tuple(g+x for x in line(a, z+e-Q))
            contacts.append({'z': z, 'word': LONG, 'phase': line(a, z+e-Q), 'gain': g})
    phase, init_gain = norm(run(edges, (Z,)*3, ('Y+', 'R')))
    assert phase == line(a, a) and init_gain == -a-ty/3
    z, entry = a, 0
    while z < T:
        phase, g = norm(run(edges, phase, SHORT))
        assert g == -(T+ty)/3
        z += e
        assert phase == line(a, z)
        entry += 1
    assert entry == -floor_k(-(T-a)/e)
    z0, eta = z, (z-T)/Q
    assert Z <= eta < O
    raw, gain, length, longs = phase, Z, 0, 0
    suffixes, visited = set(), set()
    rate = -(T+ty-e)/(3*(4+2*e/Q))
    records = []
    for k in range(1, count+1):
        long = z >= O-e
        word = LONG if long else SHORT
        raw = run(edges, raw, word)
        z += e-(Q if long else Z)
        gain += -(T+ty)/3+(Q/3 if long else Z)
        length += len(word)
        longs += int(long)
        assert raw == tuple(gain+x for x in line(a, z))
        assert T <= z < O
        assert longs == floor_k(eta+k*e/Q)
        assert length == 4*k+2*longs
        assert gain == -k*(T+ty)/3+Q*longs/3
        assert abs_k(gain-rate*length) <= abs_k(Q/3-2*rate)
        if T < z < O-e:
            suffix = min(run(edges, line(a, z), ('X-', 'R')))
            assert suffix == Q/3-(Q-z+a+R_TOLL)
            visited.add(z)
            suffixes.add(suffix)
        if k in (1, 2, count):
            records.append({'k': k, 'z': z, 'longs': longs, 'length': length,
                            'gain': gain, 'rate_discrepancy': gain-rate*length})
    assert len(visited) == len(suffixes) > 10
    return {'a': a, 'theta_Y': ty, 'e': e, 'entry_macros': entry,
            'entry_phase': z0, 'rate': rate, 'contacts': contacts,
            'macros': count, 'distinct_suffixes': len(suffixes), 'records': records}


def abs_k(x):
    return -x if x < Z else x


def main():
    assert __debug__
    fixtures = [fixture(K(F(1, 8)), V),
                fixture(K(F(1, 8)), D-K(F(1, 8))),  # angular equality theta_Y=e
                fixture(D-(D-K(F(1, 8)))/4, V),
                fixture(D-(D-K(F(1, 8)))/16, V)]
    # A direct whole-Bob-path check includes the six-edge wrap word.
    e = game(K(F(1, 8)), V)
    s = line(K(F(1, 8)), O-(D-K(F(1, 8))))
    brute = min(sum((e[a][p[j]][p[j+1]] for j, a in enumerate(LONG)), Z)+s[p[0]]
                for p in product(range(3), repeat=len(LONG)+1))
    assert min(run(e, s, LONG)) == brute
    pure_rate = K(F(1, 9), F(-1, 12))
    eigen = (Z, D, O)
    period = ('X-', 'R', 'X+', 'R', 'X-', 'R')
    assert run(e, eigen, period) == tuple(x+6*pure_rate for x in eigen)
    assert pure_rate > fixtures[0]['rate']
    for item in fixtures:
        print('PASS:', item['macros'], 'physical macros;', item['distinct_suffixes'],
              'distinct suffix gains; exact duration/rate discrepancy and contacts')
    print('PASS: exhaustive 3^7 whole offline Bob responses for six-edge contact')
    print('PASS: exact pure-X eigenperiod rate strictly exceeds the positive-strip witness')
    out = {'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           'fixtures': fixtures, 'six_edge_whole_Bob_paths': 3**7,
           'pure_X_eigenperiod_rate': pure_rate,
           'proof_scope': 'Finite checks supplement the universal macro, residual, pressure and discontinuity proofs.'}
    (Path(__file__).parent/'mixed-positive-results.json').write_text(
        json.dumps(out, default=lambda x: {'rational': str(x.a), 'sqrt2': str(x.b)}, indent=2)+'\n')


if __name__ == '__main__':
    main()
