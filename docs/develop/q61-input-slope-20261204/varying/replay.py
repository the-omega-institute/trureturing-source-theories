#!/usr/bin/env python3
"""Exact varying-slope physical Q6.1 replay, standard library, one process.
Field class E is copied with attribution from bounded-reset independent/
audit_replay.py; all optimizers, power grammar and tests below are new.
Run: python3 -B replay.py
Only writes to this script's directory. No float enters mathematical decisions.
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


ZERO, ONE, SQ = E(), E(1), E(0, 1)
SOURCE = Path(__file__).resolve().parent
BUNDLE = SOURCE.parent
HERE = Path(__import__('os').environ.get('Q61_REPLAY_OUT', str(SOURCE))).resolve()
HERE.mkdir(parents=True, exist_ok=True)
COUNTS = {}


def count(key, n=1):
    COUNTS[key] = COUNTS.get(key, 0) + n


def bits(x):
    return max(abs(x.a).bit_length(), abs(x.b).bit_length(), x.c.bit_length())


def encoding_bits(x):
    return sum(abs(t.numerator).bit_length()+t.denominator.bit_length()+1
               for t in (Fraction(x.a, x.c), Fraction(x.b, x.c)))


def field_power(x, n):
    out = ONE
    while n:
        if n & 1:
            out *= x
        n >>= 1
        if n:
            x *= x
    return out


def unpack(pair):
    a, b = map(Fraction, pair)
    return E(a.numerator*b.denominator, b.numerator*a.denominator,
             a.denominator*b.denominator)


def matrices(alpha, e):
    s = 1-alpha
    return {'A': ((alpha/2, -alpha/2), (alpha/2+s, -alpha/2)),
            'B': ((-s/2, -s/2), (1-s/2, s/2)),
            'Z': ((e-s/2, e-s/2), (e+s/2, e+s/2))}


def mul(a, b):
    count('raw_min_plus_multiplications')
    return tuple(tuple(min(a[i][0]+b[0][j], a[i][1]+b[1][j])
                       for j in (0, 1)) for i in (0, 1))


def row_step(row, mat):
    return tuple(min(row[0]+mat[0][j], row[1]+mat[1][j]) for j in (0, 1))


def packmat(mat):
    return [[v.pair() for v in row] for row in mat]


def phys(alpha, e, x, letter):
    s = 1-alpha
    if letter == 'A':
        return min(x, s)+alpha, -max(ZERO, x-s)/2
    if letter == 'B':
        return max(x, s)-s, -max(ZERO, s-x)/2
    assert letter == 'Z'
    return ZERO, e-abs(x-s)/2


def phase(alpha, n):
    v = n*alpha
    return v-v.floor()


def actual_rate(alpha, e, d):
    return (e-abs(phase(alpha, d-1)-(1-alpha))/2)/d


def convergents(alpha, cap):
    """Direct LFT complete quotients; compute precisely one denominator past cap."""
    assert alpha.b != 0 and ONE/4 < alpha < ONE/2 and cap >= 1
    pprev, qprev, p, q, digit = 1, 0, 0, 1, 0
    rows = []
    while True:
        error = E(p)-q*alpha
        row = {'i': len(rows), 'p': p, 'q': q, 'digit': digit, 'error': error}
        rows.append(row)
        if q > cap:
            break
        # Solve alpha=(p*x+pprev)/(q*x+qprev) afresh from original input.
        x = (E(pprev)-qprev*alpha)/(q*alpha-p)
        assert x > 1
        assert alpha == (p*x+pprev)/(q*x+qprev)
        assert abs(error) == ONE/(q*x+qprev)
        digit = x.floor()
        assert digit >= 1 and digit <= x < digit+1
        pn, qn = digit*p+pprev, digit*q+qprev
        assert qn > q and abs(p*qn-pn*q) == 1
        assert error*(E(pn)-qn*alpha) < ZERO
        assert gcd(p, q) == 1 and 0 <= p <= q
        row.update(next_complete=x, next_digit=digit)
        pprev, qprev, p, q = p, q, pn, qn
        count('continued_fraction_steps')
    return rows


def solve(alpha, e):
    assert alpha.b != 0 and ONE/4 < alpha < ONE/2 and ZERO <= e <= ONE/8
    if e == ZERO:
        return {'alpha': alpha, 'epsilon': e, 'value': ZERO, 'winners': [],
                'rows': [], 'M': None, 'cap': None}
    M = -( -(ONE/e)).floor()
    assert M-1 < ONE/e <= M
    rows = convergents(alpha, 2*M)
    value, winners = ZERO, []
    for row in rows[:-1]:
        r = (e-abs(row['error'])/2)/row['q']
        row['rate'] = r
        if r > value:
            value, winners = r, [row['i']]
        elif r == value:
            winners.append(row['i'])
    assert value > e/(2*M) > ZERO
    # An arithmetic certificate for the pigeonhole lower bound, without
    # enumerating the M points when the input makes M enormous.
    lower = next(row for row, nxt in zip(rows, rows[1:])
                 if row['q'] <= M < nxt['q'])
    assert abs(lower['error']) < ONE/M <= e
    assert actual_rate(alpha, e, lower['q']) > e/(2*M)
    for i in winners:
        row = rows[i]
        assert row['p'] > 0 and row['q'] <= 2*M
        assert abs(row['error']) < 2*e <= ONE/4
        assert row['rate'] == actual_rate(alpha, e, row['q']) == value
    return {'alpha': alpha, 'epsilon': e, 'value': value, 'winners': winners,
            'rows': rows, 'M': M, 'cap': 2*M,
            'lower_bound_index': lower['i']}


def closed(result, theta):
    return result['value'] <= theta


class Grammar:
    """Binary concatenation SLP. Powers use doubling, never digit enumeration."""
    def __init__(self):
        self.nodes = ['A', 'B', 'Z']
        self.lengths = [1, 1, 1]
        self.ones = [0, 1, 0]
        self.powers = []

    def cat(self, left, right):
        if left is None:
            return right
        if right is None:
            return left
        self.nodes.append([left, right])
        self.lengths.append(self.lengths[left]+self.lengths[right])
        self.ones.append(self.ones[left]+self.ones[right])
        return len(self.nodes)-1

    def power(self, node, exponent):
        assert exponent >= 0
        original, n, out = node, exponent, None
        while n:
            if n & 1:
                out = self.cat(out, node)
            n >>= 1
            if n:
                node = self.cat(node, node)
        self.powers.append((original, exponent, out))
        if out is not None:
            assert self.lengths[out] == self.lengths[original]*exponent
        count('binary_power_requests')
        return out

    def build(self, rows, top):
        roots = [0]
        if top >= 1:
            roots.append(self.cat(self.power(0, rows[1]['digit']-1), 1))
        for i in range(2, top+1):
            old, fixed, digit = roots[i-2], roots[i-1], rows[i]['digit']
            det = self.ones[fixed]*self.lengths[old]-self.ones[old]*self.lengths[fixed]
            assert abs(det) == 1
            powroot = self.power(fixed, digit)
            root = self.cat(old, powroot) if det > 0 else self.cat(powroot, old)
            roots.append(root)
            count('power_mediant_updates')
        for row, root in zip(rows, roots):
            assert self.lengths[root] == row['q'] and self.ones[root] == row['p']
        return roots

    def period(self, full):
        node, lefts = full, []
        while isinstance(self.nodes[node], list):
            left, node = self.nodes[node]
            lefts.append(left)
        assert self.nodes[node] == 'B'
        prefix = None
        for left in reversed(lefts):
            prefix = self.cat(left, prefix)
        root = self.cat(prefix, 2)
        assert self.lengths[root] == self.lengths[full]
        count('rightmost_path_rebuild_nodes', len(lefts))
        return root

    def reachable(self, *roots):
        todo, seen = list(roots), set()
        while todo:
            node = todo.pop()
            if node in seen:
                continue
            seen.add(node)
            if isinstance(self.nodes[node], list):
                todo.extend(self.nodes[node])
        return sorted(seen)

    def raw(self, root, alpha, e):
        leaves, values, peak_bits = matrices(alpha, e), {}, 0
        for node in self.reachable(root):
            v = self.nodes[node]
            values[node] = leaves[v] if isinstance(v, str) else mul(values[v[0]], values[v[1]])
            peak_bits = max(peak_bits, *(bits(x) for row in values[node] for x in row))
        return values[root], peak_bits

    def expand(self, root):
        assert self.lengths[root] <= 2048
        todo, out = [root], []
        while todo:
            v = self.nodes[todo.pop()]
            if isinstance(v, str):
                out.append(v)
            else:
                todo.extend(reversed(v))
        return ''.join(out)


def mechanical(p, q):
    assert q <= 2048
    return ''.join('B' if j*p//q > (j-1)*p//q else 'A' for j in range(1, q+1))


def short_scan(result):
    alpha, e, rows = result['alpha'], result['epsilon'], result['rows']
    assert e > ZERO and result['cap'] <= 2048
    best, winners, i = ZERO, [], 0
    for d in range(1, result['cap']+1):
        while rows[i+1]['q'] <= d:
            i += 1
        cur, nxt = rows[i], rows[i+1]
        det = cur['p']*nxt['q']-nxt['p']*cur['q']
        da = d*alpha
        m = da.floor()
        # Several integer numerators, not only physical/nearest numerators.
        for p in range(m-1, m+3):
            aa = (p*nxt['q']-nxt['p']*d)//det
            bb = (cur['p']*d-p*cur['q'])//det
            assert aa*cur['p']+bb*nxt['p'] == p
            assert aa*cur['q']+bb*nxt['q'] == d
            error = E(p)-da
            assert error == aa*cur['error']+bb*nxt['error']
            if bb:
                assert aa*bb < 0 and abs(error) > abs(cur['error'])
                assert abs(error) == abs(aa)*abs(cur['error'])+abs(bb)*abs(nxt['error'])
            else:
                assert aa >= 1 and (abs(error) == abs(cur['error'])) == (aa == 1)
            count('general_unimodular_integer_checks')
        delta = phase(alpha, d-1)-(1-alpha)
        assert -(1-alpha) <= delta < alpha and (da-delta).b == 0
        near = min(abs(da-m), abs(da-(m+1)))
        if near < 2*e:
            assert abs(delta) == near
        rate = (e-abs(delta)/2)/d
        if rate > ZERO:
            assert near == abs(delta) < 2*e
            assert rate <= cur['rate']
            if d != cur['q']:
                assert rate < cur['rate']
                count('positive_nonconvergent_strict_dominations')
        if rate > best:
            best, winners = rate, [d]
        elif rate == best:
            winners.append(d)
        count('explicit_duration_comparisons')
    assert best == result['value'] and winners == [rows[j]['q'] for j in result['winners']]
    # Execute the literal M-bin pigeonhole construction on small cases only.
    bins = {}
    for j in range(result['M']+1):
        x = phase(alpha, j)
        box = (result['M']*x).floor()
        assert 0 <= box < result['M']
        if box in bins:
            k, y = bins[box]
            d = j-k
            assert 1 <= d <= result['M'] and abs(x-y) < ONE/result['M'] <= e
            assert actual_rate(alpha, e, d) > e/(2*result['M'])
            break
        bins[box] = (j, x)
    else:
        raise AssertionError('pigeonhole failure')
    count('literal_pigeonhole_certificates')
    for theta in (-ONE, ZERO, best-best/(2**20), best, best+best/(2**20), e):
        independent = False if theta <= ZERO else all(
            actual_rate(alpha, e, d) <= theta
            for d in range(1, min(result['cap'], (e/theta).floor())+1))
        # For theta < V an explicit winner already refutes the test. For
        # theta >= V the strict tail bound excludes every omitted duration.
        assert closed(result, theta) == independent
        count('closed_threshold_physical_cross_checks')
    return {'cap': result['cap'], 'winning_durations': winners,
            'pigeonhole_pair': [k, j], 'pigeonhole_duration': d}


def short_physical(alphas):
    replacements = {'A': 0, 'B': 0}
    examples = []
    for alpha in alphas:
        s = 1-alpha
        for e in (ZERO, ONE/8):
            mats, solved = matrices(alpha, e), solve(alpha, e)
            for x in (ZERO, ONE, s, alpha, ONE/2, s-ONE/100, s+ONE/100):
                for letter in 'ABZ':
                    y, dg = phys(alpha, e, x, letter)
                    assert row_step((x/2, -x/2), mats[letter]) == (dg+y/2, dg-y/2)
                    assert ZERO <= y <= ONE
                    count('physical_column_minimum_checks')
            assert phys(alpha, e, s, 'A') == (ONE, ZERO)
            assert phys(alpha, e, s, 'B') == (ZERO, ZERO)
            assert phys(alpha, e, s, 'Z') == (ZERO, e)
            assert phys(alpha, e, ONE, 'Z')[1] < ZERO
            for n in range(1, 5):
                for word in product('ABZ', repeat=n):
                    row, x, g = (ZERO, ZERO), ZERO, ZERO
                    for letter in word:
                        row = row_step(row, mats[letter])
                        x, dg = phys(alpha, e, x, letter)
                        g += dg
                        assert row == (g+x/2, g-x/2)
                    bob = min(sum((mats[t][v[k]][v[k+1]] for k, t in enumerate(word)), ZERO)
                              for v in product((0, 1), repeat=n+1))
                    assert bob == min(row) == g-x/2 <= n*solved['value']
                    assert g <= n*solved['value']
                    count('all_short_original_words')
                    count('all_explicit_bob_walks', 2**(n+1))
        e, mats = ONE/8, matrices(alpha, ONE/8)
        # DFS reuses phases; it does not restart a trajectory for every word.
        stack = [('', ZERO, ZERO, None)]
        while stack:
            word, x, g, last = stack.pop()
            gain = g+e-abs(x-s)/2
            count('shortening_candidates')
            if gain > ZERO and last is not None:
                pos, label = last
                if label == 'B':
                    shorter = word[pos+1:]
                else:
                    assert pos+1 < len(word) and word[pos+1] == 'B'
                    shorter = 'A'+word[pos+2:]
                assert len(shorter) < len(word)
                y, reward = ZERO, ZERO
                for letter in shorter:
                    assert (letter == 'A' and y <= s) or (letter == 'B' and y >= s)
                    y, dg = phys(alpha, e, y, letter)
                    assert dg == ZERO
                    reward += dg
                assert y == x
                reward += e-abs(y-s)/2
                assert reward > gain > ZERO
                for w, target in ((word+'Z', gain), (shorter+'Z', reward)):
                    row = (ZERO, ZERO)
                    for letter in w:
                        row = row_step(row, mats[letter])
                    assert row == (target, target)
                replacements[label] += 1
                if len(examples) < 8:
                    examples.append({'alpha': alpha.pair(), 'old': word+'Z',
                                     'new': shorter+'Z', 'last_clip': label})
            if len(word) < 11:
                for letter in 'AB':
                    clipped = (letter == 'A' and x > s) or (letter == 'B' and x < s)
                    y, dg = phys(alpha, e, x, letter)
                    stack.append((word+letter, y, g+dg,
                                  (len(word), letter) if clipped else last))
    assert all(replacements.values())
    return {'positive_clipped_blocks': replacements, 'examples': examples}


def certify(result, label):
    alpha, e, rows = result['alpha'], result['epsilon'], result['rows']
    grammar = Grammar()
    roots = grammar.build(rows, max(result['winners']))
    periods, records = [], []
    for i in result['winners']:
        row, full = rows[i], roots[i]
        root = grammar.period(full)
        mat, peak = grammar.raw(root, alpha, e)
        gain = e-abs(row['error'])/2
        assert row_step((ZERO, ZERO), mat) == (gain, gain)
        assert mat[0][0] == mat[0][1] and mat[1][0] == mat[1][1]
        assert gain/row['q'] == result['value'] > ZERO
        assert row_step((ZERO, ZERO), mul(mat, mat)) == (2*gain, 2*gain)
        assert min(mat[0][0], mat[1][1], (mat[0][1]+mat[1][0])/2) == gain
        expanded = False
        if row['q'] <= 2048:
            rational, word = mechanical(row['p'], row['q']), grammar.expand(root)
            assert grammar.expand(full) == rational and rational[-1] == 'B'
            irrational = ''.join('B' if (j*alpha).floor() > ((j-1)*alpha).floor()
                                 else 'A' for j in range(1, row['q']))
            assert word == rational[:-1]+'Z' == irrational+'Z'
            raw, x, g = None, ZERO, ZERO
            for letter in word:
                if letter != 'Z':
                    assert x != 1-alpha
                    assert letter == ('A' if x < 1-alpha else 'B')
                raw = matrices(alpha, e)[letter] if raw is None else mul(raw, matrices(alpha, e)[letter])
                x, dg = phys(alpha, e, x, letter)
                g += dg
                count('expanded_original_edges')
            assert raw == mat and x == ZERO and g == gain
            expanded = True
        assert closed(result, result['value'])
        assert not closed(result, result['value']-result['value']/(2**20))
        periods.append({'index': i, 'mechanical_root': full, 'period_root': root})
        records.append({'index': i, 'p': str(row['p']), 'duration': str(row['q']),
                        'duration_bits': row['q'].bit_length(),
                        'reachable_nodes': len(grammar.reachable(root)),
                        'raw_product': packmat(mat), 'gain': gain.pair(),
                        'peak_raw_coordinate_bits': peak, 'expanded': expanded})
        count('compressed_original_product_certificates')
    selected = grammar.reachable(*(r[k] for r in periods for k in ('mechanical_root', 'period_root')))
    mapping = {old: new for new, old in enumerate(selected)}
    nodes = [grammar.nodes[n] if isinstance(grammar.nodes[n], str)
             else [mapping[c] for c in grammar.nodes[n]] for n in selected]
    for r in periods:
        r['mechanical_root'], r['period_root'] = mapping[r['mechanical_root']], mapping[r['period_root']]
    data = {'label': label, 'alpha': alpha.pair(), 'epsilon': e.pair(),
            'value': result['value'].pair(), 'M': str(result['M']),
            'cap': str(result['cap']), 'winners': result['winners'],
            'lower_bound_index': result['lower_bound_index'],
            'convergents': [{key: (v.pair() if isinstance(v, E) else str(v))
                            for key, v in r.items()} for r in rows],
            'nodes': nodes, 'periods': periods}
    max_cf_bits = max(bits(v) if isinstance(v, E) else abs(v).bit_length()
                      for row in rows for v in row.values())
    return data, {'label': label, 'alpha': alpha.pair(), 'epsilon': e.pair(),
                  'input_encoding_bits': encoding_bits(alpha)+encoding_bits(e),
                  'value': result['value'].pair(), 'cap_bits': result['cap'].bit_length(),
                  'convergent_count': len(rows)-1, 'peak_cf_coordinate_bits': max_cf_bits,
                  'first_excluded_denominator_bits': rows[-1]['q'].bit_length(),
                  'largest_partial_quotient': str(max(r['digit'] for r in rows)),
                  'largest_partial_quotient_bits': max(r['digit'] for r in rows).bit_length(),
                  'total_nodes_constructed': len(grammar.nodes),
                  'published_nodes': len(nodes), 'periods': records}


def verify_serialized(data):
    """Read-back verifier uses ONLY published JSON and original matrix leaves."""
    alpha, e = unpack(data['alpha']), unpack(data['epsilon'])
    solved = solve(alpha, e)
    assert solved['value'] == unpack(data['value'])
    assert solved['winners'] == data['winners'] and solved['cap'] == int(data['cap'])
    assert len(data['convergents']) == len(solved['rows'])
    for recorded, row in zip(data['convergents'], solved['rows']):
        assert set(recorded) == set(row)
        assert all((unpack(recorded[k]) if isinstance(v, E) else int(recorded[k])) == v
                   for k, v in row.items())
    mats, products, lengths, ones = matrices(alpha, e), [], [], []
    for n, v in enumerate(data['nodes']):
        if isinstance(v, str):
            assert v in 'ABZ'
            mat, length, mass = mats[v], 1, int(v == 'B')
        else:
            l, r = v
            assert 0 <= l < n and 0 <= r < n
            mat = mul(products[l], products[r])
            length, mass = lengths[l]+lengths[r], ones[l]+ones[r]
        products.append(mat)
        lengths.append(length)
        ones.append(mass)
    for period in data['periods']:
        row = solved['rows'][period['index']]
        full, root = period['mechanical_root'], period['period_root']
        assert lengths[root] == lengths[full] == row['q']
        assert ones[full] == row['p'] and ones[root] == row['p']-1
        gain = e-abs(row['error'])/2
        assert row_step((ZERO, ZERO), products[root]) == (gain, gain)
        assert gain/row['q'] == solved['value']
        count('serialized_certificate_readback_checks')


def main():
    start = time.monotonic()
    manifest = json.loads((BUNDLE/'provenance.json').read_text())
    expected = {str((BUNDLE/r['path']).resolve()): r['sha256'] for r in manifest['local_inputs']}
    assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest() == digest
               for p, digest in expected.items())
    # Cross-check floor with a separate integer-square-root formula, including
    # negative irrational coordinates and rational integers.
    for a, b, c in product(range(-5, 6), range(-5, 6), range(1, 6)):
        v = E(a, b, c)
        t = isqrt(2*b*b)
        expected_floor = (a+(t if b >= 0 else -t-1))//c
        assert v.floor() == expected_floor
        count('independent_field_floor_checks')
    for b, d in product(range(1, 10), repeat=2):
        for a, c in product(range(b+1), range(d+1)):
            if b*c-a*d == 1:
                assert mechanical(a+c, b+d) == mechanical(a, b)+mechanical(c, d)
                count('small_mediant_floor_identities')
    silver, alt = SQ-1, SQ/4
    near = ONE/3+SQ/(2**8)
    cases = [('silver_1_8', silver, ONE/8), ('silver_1_32', silver, ONE/32),
             ('silver_1_128', silver, ONE/128), ('alternating_1_8', alt, ONE/8),
             ('alternating_even_tie', alt, ONE/164), ('alternating_1_200', alt, ONE/200),
             ('near_rational_small', near, SQ/(2**10)),
             ('near_quarter_boundary', ONE/4+SQ/(2**16), ONE/8),
             ('near_half_boundary', ONE/2-SQ/(2**16), ONE/8)]
    sr = convergents(silver, 100)
    i, j = 3, 4
    a, b = abs(sr[i]['error'])/2, abs(sr[j]['error'])/2
    tie = (sr[j]['q']*a-sr[i]['q']*b)/(sr[j]['q']-sr[i]['q'])
    cases.append(('silver_exact_tie', silver, tie))
    small, certificates, records = [], [], []
    for label, alpha, e in cases:
        solved = solve(alpha, e)
        small.append({'label': label, **short_scan(solved)})
        if label == 'silver_exact_tie':
            assert solved['winners'] == [i, j]
        if label == 'alternating_even_tie':
            assert [solved['rows'][t]['q'] for t in solved['winners']] == [17, 99]
            assert solved['value'] == E(29, 0, 164)-SQ/8
            skipped = next(r for r in solved['rows'] if r['q'] == 82)
            assert skipped['rate'] < solved['value']
        data, record = certify(solved, label)
        certificates.append(data)
        records.append(record)
    print('PASS modest duration scans, lattice bounds, pigeonhole, exact ties and skipped winner', flush=True)
    replacements = short_physical([silver, alt, near])
    print('PASS original offline Bob enumeration, physical endpoints and both shortening branches', flush=True)
    for alpha in (silver, alt, near):
        zero = solve(alpha, ZERO)
        for t in (-ONE, ZERO, ONE/100):
            assert closed(zero, t) == (t >= ZERO)
            count('zero_bonus_closed_threshold_checks')
    huge = [('silver_dyadic_256', silver, ONE/(2**256)),
            ('alternating_dyadic_256', alt, ONE/(2**256)),
            ('silver_cancelling_field_bonus', silver, field_power(3-2*SQ, 64))]
    for k in (32, 128, 512, 1024):
        delta = SQ/(2**k)
        huge.append((f'near_rational_growing_digit_{k}', ONE/3+delta, delta/4))
    for label, alpha, e in huge:
        solved = solve(alpha, e)
        data, record = certify(solved, label)
        if label.startswith('near_rational'):
            assert solved['rows'][2]['p'] == 1 and solved['rows'][2]['q'] == 3
            assert solved['rows'][2]['rate'] < ZERO
            assert min(solved['winners']) >= 3
            assert solved['rows'][3]['digit'] > 2**(int(label.rsplit('_', 1)[1])-5)
            assert record['periods'][0]['reachable_nodes'] < 8*record['periods'][0]['duration_bits']+32
        assert all(not r['expanded'] for r in record['periods'])
        certificates.append(data)
        records.append(record)
    print('PASS huge raw min-plus certificates, including direct near-rational growing digits', flush=True)
    witness = HERE/'compressed-witnesses.json'
    witness.write_text(json.dumps({'encoding': 'original A/B/Z leaves or [left,right] earlier node IDs',
                                   'cases': certificates}, separators=(',', ':'))+'\n')
    for data in json.loads(witness.read_text())['cases']:
        verify_serialized(data)
    assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest() == digest
               for p, digest in expected.items())
    result = {'status': 'PASS', 'command': 'python3 -B replay.py',
              'arithmetic': 'normalized (a+b*sqrt(2))/c; integer signs, binary-search floor; no floating decisions',
              'sources_read_only_unchanged': expected, 'counts': COUNTS,
              'small_scans': small, 'shortening': replacements,
              'certificates': records, 'maximum_bruteforce_duration': max(r['cap'] for r in small),
              'witness_file': {'path': str(witness), 'sha256': hashlib.sha256(witness.read_bytes()).hexdigest()},
              'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'elapsed_seconds': round(time.monotonic()-start, 3),
              'scope': 'exact finite replay certificates and ordinary proof audit; no Lean/kernel verification; special displayed family only'}
    (HERE/'receipt.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'counts': COUNTS,
                      'maximum_bruteforce_duration': result['maximum_bruteforce_duration'],
                      'largest_duration_bits': max(p['duration_bits'] for r in records for p in r['periods']),
                      'elapsed_seconds': result['elapsed_seconds']}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()

