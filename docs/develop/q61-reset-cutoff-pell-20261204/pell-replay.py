#!/usr/bin/env python3
"""Independent exact Pell/physical replay. Run python3 -B pell-replay.py.

Standard library; one process; all outputs beside this script. The normalized
integer-triple field representation is adapted from the predecessor's
independent/audit_replay.py. No predecessor code is imported or executed.
No floating point enters a decision; large words are never expanded.
Publication adaptation changes only provenance lookup and output paths, removes
the proof-snapshot write, and checks the two preserved reviewed proof hashes.
No checkout, historical research tree or external package is needed.
"""
from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import hashlib
import json
import time


@total_ordering
@dataclass(frozen=True)
class E:
    a: int = 0
    b: int = 0
    c: int = 1

    def __post_init__(self):
        assert self.c
        g = gcd(gcd(self.a, self.b), self.c)
        if self.c < 0:
            g = -g
        for key, v in zip(('a', 'b', 'c'), (self.a//g, self.b//g, self.c//g)):
            object.__setattr__(self, key, v)

    @staticmethod
    def of(x):
        return x if isinstance(x, E) else E(x)

    def __add__(self, x):
        x = E.of(x)
        return E(self.a*x.c+x.a*self.c, self.b*x.c+x.b*self.c, self.c*x.c)

    __radd__ = __add__

    def __neg__(self):
        return E(-self.a, -self.b, self.c)

    def __sub__(self, x):
        return self+-E.of(x)

    def __rsub__(self, x):
        return E.of(x)+-self

    def __mul__(self, x):
        x = E.of(x)
        return E(self.a*x.a+2*self.b*x.b, self.a*x.b+self.b*x.a, self.c*x.c)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = E.of(x)
        n = x.a*x.a-2*x.b*x.b
        assert n
        return E((self.a*x.a-2*self.b*x.b)*x.c,
                 (self.b*x.a-self.a*x.b)*x.c, self.c*n)

    def __rtruediv__(self, x):
        return E.of(x)/self

    def sign(self):
        if self.a >= 0 and self.b >= 0:
            return int(self.a+self.b > 0)
        if self.a <= 0 and self.b <= 0:
            return -int(self.a+self.b < 0)
        if self.a > 0:
            return 1 if self.a*self.a > 2*self.b*self.b else -1
        return 1 if 2*self.b*self.b > self.a*self.a else -1

    def __eq__(self, x):
        return isinstance(x, (E, int)) and (self-E.of(x)).sign() == 0

    def __lt__(self, x):
        return (self-E.of(x)).sign() < 0

    def __hash__(self):
        return hash((self.a, self.b, self.c))

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def floor(self):
        # Integer sqrt gives the floor of b*sqrt(2), including negative b.
        t = isqrt(2*self.b*self.b)
        numerator_floor = self.a+(t if self.b >= 0 else -t-1)
        return numerator_floor//self.c

    def pair(self):
        return [str(Fraction(self.a, self.c)), str(Fraction(self.b, self.c))]


Z, O, SQ = E(), E(1), E(0, 1)
ALPHA, S, LAM = SQ-1, 2-SQ, 1+SQ
HERE = Path(__file__).resolve().parent
COUNTS = {}


def count(name, n=1):
    COUNTS[name] = COUNTS.get(name, 0)+n


def phase(n):
    assert n >= 0
    return E(-isqrt(2*n*n), n)


def matrices(e):
    return {'A': ((ALPHA/2, -ALPHA/2), (ALPHA/2+S, -ALPHA/2)),
            'B': ((-S/2, -S/2), (1-S/2, S/2)),
            'Z': ((e-S/2, e-S/2), (e+S/2, e+S/2))}


def mul(a, b):
    count('raw_min_plus_matrix_multiplications')
    return tuple(tuple(min(a[i][0]+b[0][j], a[i][1]+b[1][j])
                       for j in (0, 1)) for i in (0, 1))


def row_step(r, mat):
    return tuple(min(r[0]+mat[0][j], r[1]+mat[1][j]) for j in (0, 1))


def phys(x, letter, e):
    if letter == 'A':
        return min(x, S)+ALPHA, -max(Z, x-S)/2
    if letter == 'B':
        return max(x, S)-S, -max(Z, S-x)/2
    return Z, e-abs(x-S)/2


# Full consecutive Pell sequence, including both error signs.
MAX_K = 520
P, Q = [1, 1], [0, 1]
for k in range(2, MAX_K+1):
    P.append(2*P[-1]+P[-2])
    Q.append(2*Q[-1]+Q[-2])
A = [abs(E(P[k], -Q[k]))/2 for k in range(MAX_K+1)]
SWITCH = [None]+[(Q[k+1]*A[k]-Q[k]*A[k+1])/(Q[k+1]-Q[k])
                    for k in range(1, MAX_K)]


def score(k, e):
    return (e-A[k])/Q[k]


def solve(e):
    assert Z <= e <= O/8
    if e == Z:
        return Z, []
    k = 2
    while SWITCH[k] > e:
        k += 1
        assert k < MAX_K
    winners = [k]+([k+1] if e == SWITCH[k] else [])
    v = score(k, e)
    assert v > Z and e < SWITCH[k-1]
    return v, winners


def closed(e, theta):
    # No duration enumeration: genuinely closed comparison in the field.
    return solve(e)[0] <= theta


def valid_rate(d, e):
    assert isinstance(d, int) and d >= 1
    return (e-abs(phase(d-1)-S)/2)/d


def brute_valid(e):
    # Independent stopping certificate: find an actual positive return, then
    # scan the finite cap e/witness. No use of the Pell-only upper bound.
    d = 1
    while valid_rate(d, e) <= Z:
        d += 1
    witness = valid_rate(d, e)
    cap = (e/witness).floor()
    best, winners = Z, []
    for d in range(1, cap+1):
        displacement = phase(d-1)-S
        m = d+isqrt(2*(d-1)*(d-1))-(d-1)+1
        assert displacement == E(-m, d)
        assert -S <= displacement < ALPHA
        r = (e-abs(displacement)/2)/d
        if r > Z:
            nearest = isqrt(2*d*d)
            if abs(E(-nearest-1, d)) < abs(E(-nearest, d)):
                nearest += 1
            assert m == nearest and abs(displacement) < O/4
            k = 1
            while Q[k+1] <= d:
                k += 1
            det = P[k]*Q[k+1]-P[k+1]*Q[k]
            aa = (m*Q[k+1]-P[k+1]*d)//det
            bb = (P[k]*d-m*Q[k])//det
            assert aa*P[k]+bb*P[k+1] == m
            assert aa*Q[k]+bb*Q[k+1] == d
            if bb:
                assert aa*bb < 0 and abs(displacement) > 2*A[k]
            if d != Q[k]:
                assert r < score(k, e)
                count('positive_non_pell_strict_dominations')
            count('physical_nearest_integer_basis_checks')
        if r > best:
            best, winners = r, [d]
        elif r == best:
            winners.append(d)
        count('finite_valid_duration_comparisons')
    assert e/(cap+1) < witness <= best
    value, indices = solve(e)
    assert best == value and winners == [Q[k] for k in indices]
    for theta in (-O, Z, value*1023/1024, value, value*1025/1024, e):
        if theta <= Z:
            independent = False
        else:
            bound = (e/theta).floor()
            independent = all(valid_rate(t, e) <= theta for t in range(1, bound+1))
        assert closed(e, theta) == independent == (value <= theta)
        count('finite_closed_threshold_cross_checks')
    return {'epsilon': e.pair(), 'first_positive_duration':
            next(t for t in range(1, cap+1) if valid_rate(t, e) > Z),
            'finite_certified_cap': cap, 'value': best.pair(),
            'winning_indices': indices, 'winning_durations': winners}


class Grammar:
    def __init__(self):
        self.nodes = ['A', 'B', 'Z']
        self.lengths, self.ones = [1, 1, 1], [0, 1, 0]
        self.roots = [None, 0, self.cat(0, 1)]
        self.mediants = []

    def cat(self, a, b):
        if a is None:
            return b
        if b is None:
            return a
        self.nodes.append([a, b])
        self.lengths.append(self.lengths[a]+self.lengths[b])
        self.ones.append(self.ones[a]+self.ones[b])
        return len(self.nodes)-1

    def mediant(self, a, b):
        if self.ones[a]*self.lengths[b] > self.ones[b]*self.lengths[a]:
            a, b = b, a
        assert self.lengths[a]*self.ones[b]-self.ones[a]*self.lengths[b] == 1
        root = self.cat(a, b)
        self.mediants.append([a, b, root])
        return root

    def build(self, top):
        for k in range(3, top+1):
            mid = self.mediant(self.roots[k-2], self.roots[k-1])
            root = self.mediant(mid, self.roots[k-1])
            self.roots.append(root)
            assert self.lengths[root] == Q[k] and self.ones[root] == P[k]-Q[k]
            count('determinant_one_mediant_nodes', 2)

    def period(self, k):
        node, lefts = self.roots[k], []
        while isinstance(self.nodes[node], list):
            left, node = self.nodes[node]
            lefts.append(left)
        assert self.nodes[node] == 'B'
        prefix = None
        for left in reversed(lefts):
            prefix = self.cat(left, prefix)
        root = self.cat(prefix, 2)
        assert self.lengths[root] == Q[k]
        return root

    def reachable(self, root):
        todo, seen = [root], set()
        while todo:
            node = todo.pop()
            if node in seen:
                continue
            seen.add(node)
            if isinstance(self.nodes[node], list):
                todo.extend(self.nodes[node])
        return sorted(seen)

    def raw(self, root, e):
        qs, values = matrices(e), {}
        for node in self.reachable(root):
            data = self.nodes[node]
            if isinstance(data, str):
                values[node] = qs[data]
            else:
                left, right = data
                assert left < node and right < node
                values[node] = mul(values[left], values[right])
        return values[root]

    def expand(self, root):
        assert self.lengths[root] <= 5000
        stack, word = [root], []
        while stack:
            node = stack.pop()
            data = self.nodes[node]
            if isinstance(data, str):
                word.append(data)
            else:
                stack.extend(reversed(data))
        return ''.join(word)


def mechanical(a, b):
    return ''.join('B' if j*a//b > (j-1)*a//b else 'A' for j in range(1, b+1))


def check_short(grammar):
    for b in range(1, 9):
        for d in range(1, 9):
            for a in range(b+1):
                for c in range(d+1):
                    if b*c-a*d == 1:
                        assert mechanical(a+c, b+d) == mechanical(a, b)+mechanical(c, d)
                        count('independent_small_mediant_floor_tests')
    records = []
    for k in range(2, 11):
        e = min(O/8, (SWITCH[k]+SWITCH[k-1])/2)
        root = grammar.period(k)
        word = grammar.expand(root)
        full = mechanical(P[k]-Q[k], Q[k])
        assert full[-1] == 'B' and word == full[:-1]+'Z'
        # Independent irrational floor coding, not the rational grammar.
        uncut = ''.join('B' if isqrt(2*j*j)-j >
                        isqrt(2*(j-1)*(j-1))-(j-1) else 'A'
                        for j in range(1, Q[k]))
        assert word == uncut+'Z'
        qs, row, mat, x, g = matrices(e), (Z, Z), None, Z, Z
        for i, letter in enumerate(word):
            if letter != 'Z':
                assert x != S and letter == ('A' if x < S else 'B')
                assert (E((i+1)*(P[k]-Q[k]), 0, Q[k])).floor() == (
                    isqrt(2*(i+1)*(i+1))-(i+1))
            mat = qs[letter] if mat is None else mul(mat, qs[letter])
            row = row_step(row, qs[letter])
            x, dg = phys(x, letter, e)
            g += dg
            assert row == (g+x/2, g-x/2)
            count('explicit_original_edges')
        assert mat == grammar.raw(root, e)
        assert x == Z and row == (e-A[k], e-A[k])
        assert (min(mat[0][0], mat[1][0]), min(mat[0][1], mat[1][1])) == row
        records.append({'k': k, 'duration': Q[k], 'raw_product': packmat(mat),
                        'zero_row_gain': g.pair()})
    for e in (O/8, O/32):
        qs, v = matrices(e), solve(e)[0]
        for x in (Z, O, S, ALPHA, O/2):
            for letter in 'ABZ':
                y, dg = phys(x, letter, e)
                assert row_step((x/2, -x/2), qs[letter]) == (dg+y/2, dg-y/2)
                count('literal_physical_formula_checks')
        for n in range(1, 5):
            for letters in product('ABZ', repeat=n):
                row = (Z, Z)
                for letter in letters:
                    row = row_step(row, qs[letter])
                raw = min(sum((qs[letter][states[i]][states[i+1]]
                               for i, letter in enumerate(letters)), Z)
                          for states in product((0, 1), repeat=n+1))
                assert raw == min(row) <= n*v
                count('all_short_original_words')
                count('explicit_bob_walks', 2**(n+1))
    return records


def packmat(mat):
    return [[entry.pair() for entry in row] for row in mat]


def check_compressed(grammar):
    cases = [(k, (SWITCH[k]+SWITCH[k-1])/2, 'interior')
             for k in (64, 65, 128, 129, 256, 257, 512, 513)]
    cases += [(k, SWITCH[128], 'exact_adjacent_tie') for k in (128, 129)]
    tiny = O/(2**512)
    cases.append((solve(tiny)[1][0], tiny, 'dyadic_512_bit_exponent'))
    records = []
    for k, e, kind in cases:
        value, winners = solve(e)
        assert k in winners
        root = grammar.period(k)
        mat = grammar.raw(root, e)
        gain = e-A[k]
        actual = row_step((Z, Z), mat)
        assert actual == (gain, gain) and mat[0][0] == mat[0][1]
        assert mat[1][0] == mat[1][1] and gain/Q[k] == value > Z
        assert row_step((Z, Z), mul(mat, mat)) == (2*gain, 2*gain)
        # The output phase is literally zero for other virtual rows too.
        for x in (O, S):
            r = row_step((x/2, -x/2), mat)
            assert r[0] == r[1]
        assert closed(e, value) and not closed(e, value-value/(2**20))
        count('huge_compressed_original_products')
        records.append({'kind': kind, 'k': k, 'epsilon': e.pair(),
                        'duration': str(Q[k]), 'duration_bits': Q[k].bit_length(),
                        'period_root': root, 'reachable_nodes': len(grammar.reachable(root)),
                        'winning_indices': winners, 'raw_product': packmat(mat),
                        'actual_zero_row': [x.pair() for x in actual],
                        'gain': gain.pair(), 'value': value.pair()})
    return records


def fun(y):
    return SQ*max(Z, 2*y-1)/(y*y)


def check_cluster():
    crossing, lower, upper = (LAM+1)/2, 4-2*SQ, SQ
    assert fun(crossing) == fun(crossing/LAM) == lower
    assert fun(O) == fun(LAM/LAM) == upper
    # Dense rational choices on a full fundamental interval, plus its exact
    # minimum and both ends; only field operations and integer exponents.
    xs = [1+(LAM-1)*j/16 for j in range(16)]+[crossing]
    records = []
    for x in xs:
        leading = max(fun(x), fun(x/LAM))
        assert lower <= leading <= upper
        # All other multiplicative grid positions are weaker.
        for h in (-4, -3, -2, 1, 2, 3, 4):
            yy = x
            for _ in range(abs(h)):
                yy = yy/LAM if h < 0 else yy*LAM
            assert fun(yy) <= leading
            count('leading_grid_neighbor_checks')
        samples = []
        for m in (16, 64, 256, 512):
            e = x*(2*A[m])
            assert 1 <= e/(2*A[m]) < LAM
            v, winners = solve(e)
            bound = 4*SQ*e*e/(1-4*e*e)
            error = abs(v/(e*e)-leading)
            assert error <= bound
            for k in winners:
                y = e/(2*A[k])
                correction = 1-((-1)**k)*(2*A[k])*(2*A[k])
                assert score(k, e)/(e*e) == fun(y)/correction
                count('exact_quadratic_coefficient_identities')
            count('uniform_cluster_error_checks')
            samples.append({'m': m, 'winning_indices': winners,
                            'absolute_error': error.pair(), 'rigorous_bound': bound.pair()})
        records.append({'x': x.pair(), 'leading_coefficient': leading.pair(), 'samples': samples})
    return {'cluster_interval': [lower.pair(), upper.pair()],
            'crossing': crossing.pair(), 'uniform_error_bound':
            '4*sqrt(2)*epsilon^2/(1-4*epsilon^2)', 'samples': records}


def main():
    start = time.monotonic()
    sources = {'reviewed_proof': HERE/'pell-proof.txt',
               'physical_reduction': HERE/'cutoff-proof.txt',
               'physical_audit': HERE/'cutoff-audit.txt',
               'pell_review': HERE/'pell-review.txt',
               'pro_audit': HERE/'pell-pro-audit.txt',
               'pro_receipt': HERE/'pell-pro-receipt.json'}
    hashes = {key: {'path': path.name, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
              for key, path in sources.items()}
    assert hashes['reviewed_proof']['sha256'] == (
        'd4984b044459645310ae978fe51d18c17fe9c7edb5341cccef0a0371b8b7e9d8')
    assert hashes['physical_reduction']['sha256'] == (
        '12f869833eb4777918af1c5caf069b22bdca69e522a4dcdd2b9ceb7eeb896567')
    assert phase(0)-S == -S and abs(phase(0)-S) > O/4
    assert ALPHA > O/4 and SWITCH[1] > O/8
    for k in range(1, MAX_K-1):
        assert P[k]*P[k]-2*Q[k]*Q[k] == (-1)**k
        assert abs(P[k]*Q[k+1]-P[k+1]*Q[k]) == 1
        assert 2*Q[k] <= Q[k+1] and 2*Q[k+1] <= 5*Q[k]
        assert A[k] < SWITCH[k] < 2*A[k]
        assert SWITCH[k+1] < 2*A[k+1] < A[k] < SWITCH[k]
        count('exact_adjacent_order_checks')
    ties = []
    for k in (2, 3, 4, 8, 32, 128, 256, 512):
        e = SWITCH[k]
        v, winners = solve(e)
        assert winners == [k, k+1] and v == score(k+1, e) > Z
        assert score(k-1, e) < v and score(k+2, e) < v
        delta = min(e-SWITCH[k+1], SWITCH[k-1]-e, O/8-e)/4
        assert solve(e-delta)[1] == [k+1] and solve(e+delta)[1] == [k]
        assert closed(e, v) and not closed(e, v-v/(2**20))
        count('exact_switch_ties_and_sides')
        ties.append({'k': k, 'epsilon': e.pair(), 'value': v.pair(), 'winners': winners})
    assert closed(Z, Z) and not closed(Z, -O)
    grid = [O/d for d in (8, 9, 16, 32, 128, 256)]
    grid += [ALPHA/8, S/16, 2*A[4], SWITCH[2], SWITCH[3], SWITCH[6], SWITCH[8]]
    brute = [brute_valid(e) for e in grid]
    print('PASS finite durations, nearest-integer basis, closed thresholds and exact ties', flush=True)
    grammar = Grammar()
    grammar.build(513)
    short = check_short(grammar)
    print('PASS explicit original products and independent Bob walk enumeration', flush=True)
    compressed = check_compressed(grammar)
    print('PASS huge compressed ORIGINAL min-plus products and exact zero-row gains', flush=True)
    cluster = check_cluster()
    witness_data = {'encoding': 'nodes are A/B/Z leaves or [left,right] earlier node IDs',
                    'nodes': grammar.nodes, 'pell_roots': grammar.roots,
                    'mediant_certificates': grammar.mediants,
                    'periods': [{'root': x['period_root'], 'k': x['k'], 'duration': x['duration']}
                                for x in compressed]}
    witness_path = HERE/'pell-compressed-witnesses.json'
    witness_path.write_text(json.dumps(witness_data, separators=(',', ':'))+'\n')
    result = {'status': 'PASS', 'arithmetic': 'normalized (a+b*sqrt(2))/c, exact integer signs',
              'source_commit': 'd57fc4b30997e6c7bf2462ad564a251114cc4817',
              'sources': hashes, 'counts': COUNTS, 'small_finite_grid': brute,
              'switch_ties': ties, 'short_original_products': short,
              'huge_compressed_original_products': compressed, 'cluster': cluster,
              'grammar': {'path': witness_path.name, 'nodes': len(grammar.nodes),
                          'sha256': hashlib.sha256(witness_path.read_bytes()).hexdigest()},
              'elapsed_seconds': round(time.monotonic()-start, 3),
              'scope': 'finite exact corroboration; all-index claims rest on reviewed ordinary proof'}
    (HERE/'pell-result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'status': result['status'], 'counts': COUNTS,
                      'maximum_duration_bits': max(x['duration_bits'] for x in compressed),
                      'elapsed_seconds': result['elapsed_seconds']}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
