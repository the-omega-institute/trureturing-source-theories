#!/usr/bin/env python3
"""Independent exact audit. Run python3 -B replay.py; writes only here.

Reuse the attributed predecessor review's exact integer-triple field class
read-only, without running its main. The new slope, enumeration, continued
fraction, even envelope and original-edge grammar checks are local. No float
is used for any mathematical decision; large words remain compressed.
"""
import contextlib
import hashlib
import importlib.util
from itertools import product
import json
from pathlib import Path
import sys
import time

sys.dont_write_bytecode = True
SOURCE = Path(__file__).resolve().parent
BUNDLE = SOURCE.parent
HERE = Path(__import__('os').environ.get('Q61_REPLAY_OUT', str(SOURCE))).resolve()
HERE.mkdir(parents=True, exist_ok=True)
ANTECEDENT = Path(__import__('os').environ.get('Q61_ANTECEDENT_DIR', str(BUNDLE.parent/'q61-reset-cutoff-pell-20261204'))).resolve()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


LIB = load('readonly_silver_review', ANTECEDENT/'pell-replay.py')
E = LIB.E
ZERO, ONE, SQ = E(), E(1), E(0, 1)
ALPHA, S, LAM, INV = SQ/4, 1-SQ/4, 3+2*SQ, 3-2*SQ
COUNTS = {}
TOP = 128


def count(name, n=1):
    COUNTS[name] = COUNTS.get(name, 0)+n


def power(x, n):
    answer = ONE
    while n:
        if n & 1:
            answer *= x
        x *= x
        n //= 2
    return answer


def pack(mat):
    return [[x.pair() for x in row] for row in mat]


def matrices(e):
    return {'A': ((ALPHA/2, -ALPHA/2), (ALPHA/2+S, -ALPHA/2)),
            'B': ((-S/2, -S/2), (1-S/2, S/2)),
            'Z': ((e-S/2, e-S/2), (e+S/2, e+S/2))}


def mul(a, b):
    count('raw_original_matrix_products')
    return tuple(tuple(min(a[i][0]+b[0][j], a[i][1]+b[1][j])
                       for j in (0, 1)) for i in (0, 1))


def row_step(r, mat):
    return tuple(min(r[0]+mat[0][j], r[1]+mat[1][j]) for j in (0, 1))


def physical(x, letter, e):
    if letter == 'A':
        return min(x, S)+ALPHA, -max(ZERO, x-S)/2
    if letter == 'B':
        return max(x, S)-S, -max(ZERO, S-x)/2
    return ZERO, e-abs(x-S)/2


def phase(n):
    x = n*ALPHA
    return x-x.floor()


def actual_rate(d, e):
    return (e-abs(phase(d-1)-S)/2)/d


P, Q, ERR, DIGITS = [], [], [], []
pp, p, qq, q = 0, 1, 1, 0
complete = ALPHA
for j in range(2*TOP+3):
    digit = complete.floor()
    expected = 0 if j == 0 else 2 if j == 1 else 1 if j % 2 == 0 else 4
    assert digit == expected
    if j == 1:
        assert complete == 2*SQ
    if j >= 2:
        assert complete == ((SQ+1)/2 if j % 2 == 0 else 2*(SQ+1))
    pp, p, qq, q = p, digit*p+pp, q, digit*q+qq
    DIGITS.append(digit)
    P.append(p)
    Q.append(q)
    ERR.append(abs(q*ALPHA-p)/2)
    complete = 1/(complete-digit)
    count('exact_continued_fraction_digits')

EP, EQ = P[::2], Q[::2]
BREAK = [ONE/(2*(EQ[m+1]-EQ[m])) for m in range(TOP+1)]


def score(j, e):
    return (e-ERR[j])/Q[j]


def even_score(m, e):
    return (e+E(EP[m])/2)/EQ[m]-ALPHA/2


def solve(e):
    assert ZERO < e <= ONE/8
    m = 1
    while BREAK[m] > e:
        m += 1
        assert m <= TOP
    winners = [m]+([m+1] if e == BREAK[m] else [])
    v = even_score(m, e)
    assert v > ZERO
    return v, winners


def check_arithmetic():
    for j in range(2*TOP+1):
        assert Q[j] < Q[j+1]
        assert abs(P[j]*Q[j+1]-P[j+1]*Q[j]) == 1
        assert ((Q[j]*ALPHA-P[j]) > ZERO) == (j % 2 == 0)
        if j % 2 == 0:
            q, big = Q[j], Q[j+1]
            assert Q[j+2] == q+big and ERR[j] == ERR[j+1]+ERR[j+2]
            left = (big*ERR[j]-q*ERR[j+1])/(big-q)
            right = (Q[j+2]*ERR[j+1]-big*ERR[j+2])/(Q[j+2]-big)
            assert ERR[j+2]/ERR[j+1] < ONE/4 < 1-E(q)/big
            assert left < right
            for e in (left, right, (left+right)/2, ONE/8):
                assert score(j+1, e) < max(score(j, e), score(j+2, e))
            count('odd_convergent_strict_neighbor_dominations')
    for m in range(TOP+1):
        u = power(INV, m)
        assert EQ[m]*EQ[m]-8*EP[m]*EP[m] == 1
        assert EQ[m] == (power(LAM, m)+u)/2
        assert EP[m] == (power(LAM, m)-u)/(4*SQ)
        assert EQ[m]*ALPHA-EP[m] == ALPHA*u
        assert EQ[m]*abs(EQ[m]*ALPHA-EP[m]) <= ALPHA < ONE
        assert EQ[m]*EP[m+1]-EQ[m+1]*EP[m] == 1
        assert BREAK[m] > BREAK[m+1] if m < TOP else True
        if m:
            assert EQ[m+1] > 2*EQ[m]
        count('even_closed_form_and_rational_crossovers')
    assert BREAK[0] == ONE/4
    assert phase(0)-S == -S and ALPHA > ONE/4
    assert score(0, ONE/8) < ZERO and score(1, ONE/8) < ZERO
    ties = []
    for m in (1, 2, 3, 8, 32, 64, 127):
        e = BREAK[m]
        v, indices = solve(e)
        assert indices == [m, m+1]
        assert v == even_score(m+1, e)
        assert even_score(m-1, e) < v and even_score(m+2, e) < v
        assert score(2*m+1, e) < v
        delta = min(BREAK[m-1]-e, e-BREAK[m+1])/4
        assert solve(e-delta)[1] == [m+1]
        assert solve(e+delta)[1] == [m]
        ties.append({'m': m, 'epsilon': e.pair(), 'value': v.pair(),
                     'durations': [EQ[k] for k in indices]})
        count('exact_ties_and_both_sides')
    return ties


def finite_scan(e):
    d = 1
    while actual_rate(d, e) <= ZERO:
        d += 1
    witness = actual_rate(d, e)
    cap = (e/witness).floor()
    best, winners = ZERO, []
    for d in range(1, cap+1):
        delta = phase(d-1)-S
        canonical = ((d-1)*ALPHA).floor()+1
        assert delta == d*ALPHA-canonical and -S <= delta < ALPHA
        r = (e-abs(delta)/2)/d
        if r > ZERO:
            assert abs(delta) < 2*e <= ONE/4 < min(ALPHA, S)
            assert canonical == (d*ALPHA+ONE/2).floor()
            j = 0
            while Q[j+1] <= d:
                j += 1
            det = P[j]*Q[j+1]-P[j+1]*Q[j]
            a = (canonical*Q[j+1]-P[j+1]*d)//det
            b = (P[j]*d-canonical*Q[j])//det
            assert (canonical, d) == (a*P[j]+b*P[j+1], a*Q[j]+b*Q[j+1])
            if b:
                assert a*b < 0 and abs(delta) > 2*ERR[j]
            else:
                assert a >= 1
            if d != Q[j]:
                assert r < score(j, e)
                count('positive_nonconvergent_strict_dominations')
            assert abs(Q[j]*ALPHA-P[j]) < ONE/4
            assert actual_rate(Q[j], e) == score(j, e)
            count('physical_nearest_integer_and_unimodular_basis_checks')
        if r > best:
            best, winners = r, [d]
        elif r == best:
            winners.append(d)
        count('finite_physical_duration_comparisons')
    assert e/(cap+1) < witness <= best
    v, indices = solve(e)
    assert best == v and winners == [EQ[k] for k in indices]
    return {'epsilon': e.pair(), 'independent_finite_cap': cap,
            'tail_bound': (e/(cap+1)).pair(), 'value': v.pair(),
            'winning_durations': winners}


def check_original_words():
    for e in (ONE/8, ONE/200):
        qs, v = matrices(e), solve(e)[0]
        for x in (ZERO, S, ALPHA, ONE/4, ONE/2, ONE):
            for letter in 'ABZ':
                y, dg = physical(x, letter, e)
                assert row_step((x/2, -x/2), qs[letter]) == (dg+y/2, dg-y/2)
                assert ZERO <= y <= ONE
                count('raw_physical_formula_checks')
        assert physical(S, 'A', e) == (ONE, ZERO)
        assert physical(S, 'B', e) == (ZERO, ZERO)
        assert physical(S, 'Z', e) == (ZERO, e)
        for length in range(1, 5):
            for word in product('ABZ', repeat=length):
                row, x, g = (ZERO, ZERO), ZERO, ZERO
                for letter in word:
                    row = row_step(row, qs[letter])
                    x, dg = physical(x, letter, e)
                    g += dg
                assert row == (g+x/2, g-x/2)
                brute = min(sum((qs[letter][states[i]][states[i+1]]
                                 for i, letter in enumerate(word)), ZERO)
                            for states in product((0, 1), repeat=length+1))
                assert min(row) == brute == g-x/2 <= g <= length*v
                count('original_alice_words')
                count('offline_bob_walks', 2**(length+1))
    e = ONE/8
    for length in range(10):
        for letters in product('AB', repeat=length):
            word = ''.join(letters)
            x, g, clips = ZERO, ZERO, []
            for k, letter in enumerate(word):
                if (letter == 'A' and x > S) or (letter == 'B' and x < S):
                    clips.append(k)
                x, dg = physical(x, letter, e)
                g += dg
            old_gain = g+e-abs(x-S)/2
            count('all_word_replacement_candidates')
            if old_gain <= ZERO or not clips:
                continue
            k = clips[-1]
            if word[k] == 'B':
                short = word[k+1:]
            else:
                assert k+1 < len(word) and word[k+1] == 'B'
                short = 'A'+word[k+2:]
            y, new_g = ZERO, ZERO
            for letter in short:
                y, dg = physical(y, letter, e)
                assert dg == ZERO
                new_g += dg
            new_gain = new_g+e-abs(y-S)/2
            assert x == y and new_gain > old_gain and len(short) < len(word)
            assert new_gain/(len(short)+1) > old_gain/(len(word)+1)
            count('positive_clipped_block_strict_replacements')


class Grammar:
    def __init__(self):
        self.nodes = ['A', 'B', 'Z']
        self.lengths, self.ones = [1, 1, 1], [0, 1, 0]
        self.roots = [0, self.cat(0, 1)]
        self.mediants = []
        for j in range(2, 2*TOP+1):
            root = self.roots[j-2]
            for _ in range(DIGITS[j]):
                root = self.mediant(root, self.roots[j-1])
            self.roots.append(root)
            assert (self.ones[root], self.lengths[root]) == (P[j], Q[j])

    def cat(self, left, right):
        if left is None:
            return right
        if right is None:
            return left
        self.nodes.append([left, right])
        self.lengths.append(self.lengths[left]+self.lengths[right])
        self.ones.append(self.ones[left]+self.ones[right])
        return len(self.nodes)-1

    def mediant(self, left, right):
        if self.ones[left]*self.lengths[right] > self.ones[right]*self.lengths[left]:
            left, right = right, left
        assert self.lengths[left]*self.ones[right]-self.ones[left]*self.lengths[right] == 1
        root = self.cat(left, right)
        self.mediants.append([left, right, root])
        count('determinant_one_mediant_concatenations')
        return root

    def period(self, m):
        node, lefts = self.roots[2*m], []
        while isinstance(self.nodes[node], list):
            left, node = self.nodes[node]
            lefts.append(left)
        assert self.nodes[node] == 'B'
        prefix = None
        for left in reversed(lefts):
            prefix = self.cat(left, prefix)
        root = self.cat(prefix, 2)
        assert self.lengths[root] == EQ[m]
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
        assert self.lengths[root] < 5000
        stack, word = [root], []
        while stack:
            data = self.nodes[stack.pop()]
            if isinstance(data, str):
                word.append(data)
            else:
                stack.extend(reversed(data))
        return ''.join(word)


def mechanical(p, q):
    return ''.join('B' if j*p//q > (j-1)*p//q else 'A' for j in range(1, q+1))


def check_grammar():
    grammar = Grammar()
    for b in range(1, 8):
        for d in range(1, 8):
            for a in range(b+1):
                for c in range(d+1):
                    if b*c-a*d == 1:
                        assert mechanical(a+c, b+d) == mechanical(a, b)+mechanical(c, d)
                        count('independent_small_mediant_floor_checks')
    short, huge = [], []
    for m in range(1, 6):
        e = min(ONE/8, (BREAK[m]+BREAK[m-1])/2)
        root = grammar.period(m)
        word = grammar.expand(root)
        full = mechanical(EP[m], EQ[m])
        irrational = ''.join('B' if (j*ALPHA).floor() > ((j-1)*ALPHA).floor() else 'A'
                             for j in range(1, EQ[m]))+'Z'
        assert full[-1] == 'B' and word == full[:-1]+'Z' == irrational
        row, qs = (ZERO, ZERO), matrices(e)
        for letter in word:
            row = row_step(row, qs[letter])
            count('expanded_original_period_edges')
        mat = grammar.raw(root, e)
        gain = e-ERR[2*m]
        assert row == row_step((ZERO, ZERO), mat) == (gain, gain)
        assert mat[0][0] == mat[0][1] and mat[1][0] == mat[1][1]
        short.append({'m': m, 'duration': EQ[m], 'raw_product': pack(mat),
                      'zero_row_gain': gain.pair()})
    cases = [(m, (BREAK[m]+BREAK[m-1])/2) for m in (16, 64, 128)]
    cases += [(32, BREAK[32]), (33, BREAK[32])]
    e = ONE/(2**128)
    cases += [(solve(e)[1][0], e)]
    for m, e in cases:
        root = grammar.period(m)
        mat = grammar.raw(root, e)
        gain = e-ERR[2*m]
        v, indices = solve(e)
        assert m in indices and v == gain/EQ[m]
        assert row_step((ZERO, ZERO), mat) == (gain, gain)
        assert row_step((gain, gain), mat) == (2*gain, 2*gain)
        assert mat[0][0] == mat[0][1] and mat[1][0] == mat[1][1]
        reachable = len(grammar.reachable(root))
        assert reachable <= 12*m+10
        huge.append({'m': m, 'epsilon': e.pair(), 'duration': EQ[m],
                     'duration_bits': EQ[m].bit_length(), 'root': root,
                     'reachable_nodes': reachable, 'raw_product': pack(mat),
                     'zero_row_gain': gain.pair(), 'value': v.pair()})
        count('huge_compressed_original_products')
    data = {'encoding': 'A/B/Z original leaves or [left,right] earlier node IDs',
            'nodes': grammar.nodes, 'convergent_roots': grammar.roots,
            'mediants': grammar.mediants, 'periods': huge}
    (HERE/'compressed-witnesses.json').write_text(json.dumps(data, separators=(',', ':'))+'\n')
    return short, huge


def check_cluster():
    def f(y):
        return max(ZERO, 2*y-1)/(ALPHA*y*y)
    cross = (LAM+1)/2
    assert f(cross) == f(cross/LAM) == SQ
    assert f(ONE) == f(LAM/LAM) == 2*SQ
    assert 4*LAM/((LAM+1)*(LAM+1)*ALPHA) == SQ
    records = []
    for n in (8, 32, 120):
        for t in range(17):
            x = 1+(LAM-1)*E(t)/16
            e = ALPHA*x*power(INV, n)
            v, _ = solve(e)
            leading = max(f(x), f(x/LAM))
            assert SQ <= leading <= 2*SQ
            assert max(even_score(n, e), even_score(n-1, e)) == v
            assert (e/ALPHA)*power(LAM, n-2) < ONE/2
            assert e/EQ[n+1] < e/(2*EQ[n]) <= even_score(n, e)
            for m in (n-1, n):
                y = (e/ALPHA)*power(LAM, m)
                r = even_score(m, e)
                if r > ZERO:
                    correction = power(INV, 2*m)
                    assert r/(e*e) == f(y)/(1+correction)
                    assert correction < 4*e*e/(ALPHA*ALPHA)
                    count('exact_normalized_coefficient_identities')
            bound = 4*e*e/(ALPHA*ALPHA*ALPHA)
            assert abs(v/(e*e)-leading) < bound
            count('uniform_cluster_error_and_two_branch_checks')
            if t in (0, 8, 16):
                records.append({'n': n, 'x': x.pair(), 'normalized_value': (v/(e*e)).pair(),
                                'leading_envelope': leading.pair(), 'error_bound': bound.pair()})
    return {'interval': [SQ.pair(), (2*SQ).pair()], 'crossing': cross.pair(),
            'exact_samples': records}


def main():
    start = time.monotonic()
    sources = {
        'reviewed_proof': SOURCE/'proof.txt',
        'author_replay': SOURCE/'author-replay.py',
        'author_fixture': SOURCE/'fixture-replay.json',
        'physical_proof': ANTECEDENT/'cutoff-proof.txt',
        'physical_field_implementation': ANTECEDENT/'cutoff-replay.py',
        'silver_proof': ANTECEDENT/'pell-proof.txt',
        'reused_exact_field': ANTECEDENT/'pell-replay.py',
        'independent_review': SOURCE/'review.txt',
        'reviewed_varying_proof': BUNDLE/'varying/proof.txt',
    }
    hashes = {k: {'path': str(p), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}
              for k, p in sources.items()}
    author = load('readonly_alternating_author', sources['author_replay'])
    # ROOT is used for output only after import. Execute the exact author's main,
    # redirecting its output path and stdout to this independent directory.
    author.ROOT = HERE
    with (HERE/'author-replay-stdout.txt').open('w') as stream, contextlib.redirect_stdout(stream):
        author.main()
    reproduced = HERE/'fixture-replay.json'
    assert reproduced.read_bytes() == sources['author_fixture'].read_bytes()
    print('PASS exact author main reproduced; fixture bytes identical', flush=True)
    ties = check_arithmetic()
    grid = [ONE/d for d in (8, 9, 16, 32, 164, 200, 512)]
    grid += [ALPHA/8, S/16, BREAK[1], BREAK[3]]
    scans = [finite_scan(e) for e in grid]
    print('PASS CF, odd domination, rational ties and independent physical finite scans', flush=True)
    check_original_words()
    short, huge = check_grammar()
    print('PASS offline Bob walks, strict clipped replacements and raw compressed products', flush=True)
    cluster = check_cluster()
    for k, p in sources.items():
        assert hashlib.sha256(p.read_bytes()).hexdigest() == hashes[k]['sha256']
    result = {'status': 'PASS', 'arithmetic': '(a+b*sqrt(2))/c; integer exact signs',
              'sources': hashes, 'source_inputs_unchanged': True,
              'author_main_reproduction': {'identical_fixture_bytes': True,
                  'raw_reset_checks': 4000, 'receipt': str(reproduced)},
              'counts': COUNTS, 'exact_ties': ties, 'finite_physical_scans': scans,
              'expanded_original_products': short, 'compressed_original_products': huge,
              'cluster': cluster, 'elapsed_seconds': round(time.monotonic()-start, 3),
              'scope': 'ordinary all-index proof audit plus finite exact corroboration; no Lean run'}
    (HERE/'replay-result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'status': 'PASS', 'counts': COUNTS,
                      'largest_duration_bits': max(x['duration_bits'] for x in huge),
                      'elapsed_seconds': result['elapsed_seconds']}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
