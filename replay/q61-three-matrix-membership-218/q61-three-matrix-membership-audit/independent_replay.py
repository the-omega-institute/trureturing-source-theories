#!/usr/bin/env python3
"""Independent literal-matrix replay. Standard library; exact ordered Q(sqrt(2)).

Run: python3 -I -B independent_replay.py
No author code is imported. Graph successors and gains come from column minima.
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
class Quad:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    def __add__(self, other):
        o = asquad(other)
        return Quad(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __sub__(self, other):
        return self + -asquad(other)

    def __rsub__(self, other):
        return asquad(other) + -self

    def __mul__(self, other):
        o = asquad(other)
        return Quad(self.a*o.a + 2*self.b*o.b, self.a*o.b + self.b*o.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        o = asquad(other)
        norm = o.a*o.a - 2*o.b*o.b
        assert norm != 0
        return self * Quad(o.a/norm, -o.b/norm)

    def __eq__(self, other):
        o = asquad(other)
        return self.a == o.a and self.b == o.b

    def __lt__(self, other):
        d = self - other
        if d.a >= 0 and d.b >= 0:
            return False
        if d.a <= 0 and d.b <= 0:
            return d.a != 0 or d.b != 0
        # Opposite signs: compare squares of two positive rational numbers.
        if d.a > 0:
            return d.a*d.a < 2*d.b*d.b
        return d.a*d.a > 2*d.b*d.b

    def __abs__(self):
        return -self if self < 0 else self


def asquad(v):
    return v if isinstance(v, Quad) else Quad(v)


Z, S, R = Quad(), Quad(0, 1), Quad(F(3, 4))
LO, HI, MID = Quad(F(7, 2), -2), Quad(1), Quad(F(4, 5))
OUT = Path(__file__).resolve().parent
SOURCE = OUT.parent / 'q61-three-matrix-membership'


def literal_matrices(rho, p=Quad(1), q=S, r=R, rewards=(Quad(1), Quad(1))):
    # Row = Bob source, column = Bob destination. Retain all 12 costs.
    tp, tn = rewards
    return {
        'P': ((tp+p/2, tp+p/2+r), (tp-p/2+r, tp-p/2)),
        'N': ((tn-q/2, tn-q/2+r), (tn+q/2+r, tn+q/2)),
        'J': ((rho+r, rho), (rho, rho+r)),
    }


def raw_step(row, matrix):
    return tuple(min(row[i] + matrix[i][j] for i in (0, 1)) for j in (0, 1))


def literal_edge(x, letter, matrices):
    row = raw_step((x/2, -x/2), matrices[letter])
    return row[0] - row[1], (row[0] + row[1])/2


def formula_edge(x, letter, rho, p=Quad(1), q=S, r=R, rewards=(Quad(1), Quad(1))):
    y = {'P': x+p, 'N': x-q, 'J': -x}[letter]
    nxt = max(-r, min(r, y))
    reward = {'P': rewards[0], 'N': rewards[1], 'J': rho}[letter]
    return nxt, reward - abs(y-nxt)/2, y != nxt


def graph(letters, rho=MID, controller=None, initial=None):
    matrices = literal_matrices(rho)
    if controller is None:
        controller = {0: [(0, c) for c in letters]}
    states = list(initial or [(0, Z)])
    seen = set(states)
    edges = {}
    access = {st: '' for st in states}
    for st in states:
        v, x = st
        edges[st] = []
        for w, c in controller[v]:
            y, gain = literal_edge(x, c, matrices)
            assert (y, gain) == formula_edge(x, c, rho)[:2]
            dst = (w, y)
            cut = formula_edge(x, c, rho)[2]
            edges[st].append((dst, c, gain, cut))
            if dst not in seen:
                seen.add(dst)
                states.append(dst)
                access[dst] = access[st]+c
        assert len(states) < 2000
    return states, edges, access


def simple_cycles(states, edges):
    # Unique minimum vertex on a simple cycle removes rotational duplicates.
    rank = {v: i for i, v in enumerate(states)}
    found = []
    for root in states:
        def walk(v, visited, trace):
            for edge in edges[v]:
                dst = edge[0]
                nxttrace = trace + [(v, edge)]
                if dst == root:
                    found.append(nxttrace)
                elif rank[dst] > rank[root] and dst not in visited:
                    walk(dst, visited | {dst}, nxttrace)
        walk(root, {root}, [])
    return found


def cycle_record(cycle):
    gain = sum((e[2] for _, e in cycle), Z)
    return {'start': cycle[0][0], 'word': ''.join(e[1] for _, e in cycle),
            'gain': gain, 'duration': len(cycle), 'rate': gain/len(cycle),
            'reset_count': sum(e[3] for _, e in cycle)}


def trace_word(word, rho=MID, x=Z):
    matrices = literal_matrices(rho)
    gain, cuts, xs = Z, [], [x]
    for i, c in enumerate(word):
        y, g = literal_edge(x, c, matrices)
        expected = formula_edge(x, c, rho)
        assert (y, g) == expected[:2]
        if expected[2]:
            cuts.append(i+1)
        gain += g
        x = y
        xs.append(x)
    return {'word': word, 'states': xs, 'gain': gain, 'duration': len(word),
            'reset_steps': cuts, 'terminal_score': gain-abs(x)/2}


def bob_bruteforce(word, matrices, start=None):
    best, count = None, 0
    starts = (0, 1) if start is None else (start,)
    for first in starts:
        for tail in product((0, 1), repeat=len(word)):
            path = (first,) + tail
            cost = sum((matrices[c][path[i]][path[i+1]] for i, c in enumerate(word)), Z)
            best = cost if best is None else min(best, cost)
            count += 1
    return best, count


def encode(v):
    if isinstance(v, Quad):
        return [str(v.a), str(v.b)]
    if isinstance(v, dict):
        return {str(k): encode(x) for k, x in v.items()}
    if isinstance(v, (tuple, list)):
        return [encode(x) for x in v]
    return v


def main():
    result = {'arithmetic': 'Exact rational coefficients a+b*sqrt(2); rational squared comparisons; no floats',
              'source_hashes': {n: hashlib.sha256((SOURCE/n).read_bytes()).hexdigest()
                                for n in ('proof.txt', 'replay.py', 'replay-output.json')},
              'matrices_at_4_over_5': literal_matrices(MID)}
    # Generic identity checks include narrow equality, equal translations,
    # inactive branches, negative rewards and points outside the invariant strip.
    normal_checks = 0
    for p, q, r in [(Quad(1), S, R), (R, R, R), (R, S, R),
                    (S, R, R), (Quad(3), Quad(4), R),
                    (Quad(1), Quad(1)+S/100, R)]:
        rewards, rho = (Quad(-3), Quad(2, 1)), Quad(-2, 1)
        matrices = literal_matrices(rho, p, q, r, rewards)
        for x in {Z, r, -r, r-p, -r-p, q-r, q+r, r*3, -r*3}:
            for c in 'PNJ':
                y, g = literal_edge(x, c, matrices)
                assert (y, g) == formula_edge(x, c, rho, p, q, r, rewards)[:2]
                if abs(x) <= r:
                    assert abs(y) <= r
                    cut = formula_edge(x, c, rho, p, q, r, rewards)[2]
                    expected = r if cut else {'P': p-abs(x), 'N': q-abs(x), 'J': abs(x)}[c]
                    assert abs(y) == expected
                normal_checks += 1
    result['generic_exact_normal_form_checks'] = normal_checks

    states, edges, access = graph('PNJ')
    expected_x = [Z, R, -R, R-S, Quad(F(1,4)), Quad(F(7,4))-S,
                  S-R, Quad(F(-1,4)), S-Quad(F(7,4))]
    assert [x for _, x in states] == expected_x
    result['physical_states_and_access_words'] = [{'state': st, 'access': access[st]} for st in states]
    result['literal_edges'] = [{'source': st, 'target': dst, 'letter': c, 'gain': g, 'strict_reset': cut}
                               for st in states for dst, c, g, cut in edges[st]]
    cycles = [cycle_record(c) for c in simple_cycles(states, edges)]
    assert len(cycles) == 30
    uncut = [c for c in cycles if c['reset_count'] == 0]
    reset = [c for c in cycles if c['reset_count'] > 0]
    assert max(c['rate'] for c in cycles) == Quad(F(19,20))
    assert max(c['rate'] for c in uncut) == Quad(F(19,20))
    assert max(c['rate'] for c in reset) == Quad(F(47,40))-S/6
    result['all_simple_cycles_at_4_over_5'] = cycles

    # Derive the exact rho interval from every simple-cycle affine inequality,
    # independently of the proposed potential and of finite horizon samples.
    lower, upper, interval_rows = [], [], []
    for c in cycles:
        word = c['word']
        const = trace_word(word, Z, c['start'][1])['gain']/len(word)
        slope = F(word.count('J'), len(word))
        coefficient, rhs = slope-F(1,4), Quad(F(3,4))-const
        if coefficient > 0:
            upper.append(rhs/coefficient)
        elif coefficient < 0:
            lower.append(rhs/coefficient)
        else:
            assert rhs >= 0
        interval_rows.append({'word': word, 'constant': const, 'rho_slope': str(slope)})
    assert max(lower) == LO and min(upper) == HI
    result['cycle_derived_closed_reward_interval'] = [max(lower), min(upper)]
    result['cycle_affine_rates'] = interval_rows

    endpoint_certificates = []
    for rho in (LO, HI):
        st, es, _ = graph('PNJ', rho)
        a, lam = (1-rho)/4, (3+rho)/4
        H = [-Quad(F(1,8))+3*a, 2*a, a, a, Z, Z, 2*a, 3*a, 3*a]
        pot = dict(zip(st, H))
        slacks = [lam+pot[src]-g-pot[dst] for src in st for dst, _, g, _ in es[src]]
        assert all(s >= 0 for s in slacks)
        expected_slacks = [
            Z, (S-1)/2+a, 3*a,
            Quad(F(1,2))-a, Z, 4*a,
            Z, S/2-a, 2*a,
            Z, S-Quad(F(3,4))-a, 2*a,
            Quad(F(1,4))-3*a, (S-1)/2-2*a, Z,
            1-S/2-3*a, S-Quad(F(5,4))-2*a, Z,
            S/2-Quad(F(1,4))-a, Z, 4*a,
            Z, S/2-Quad(F(1,4))+a, 6*a,
            Z, Quad(F(1,2))+a, 6*a,
        ]
        assert slacks == expected_slacks  # Proof (11), including every edge.
        assert all(pot[src]+abs(src[1])/2 >= H[0] for src in st)
        # Telescoping gives the upper bound for every word and every horizon.
        # A single ultimately periodic physical word supplies all lower horizons.
        row = (Z, Z)
        matrices = literal_matrices(rho)
        for n, letter in enumerate('P'+'NPJPNPJP'*40, 1):
            row = raw_step(row, matrices[letter])
            assert min(row) >= n*lam-Quad(F(1,2))
        cs = [cycle_record(c) for c in simple_cycles(st, es)]
        assert max(c['rate'] for c in cs) == lam
        endpoint_certificates.append({'rho': rho, 'potential': H, 'slacks': slacks,
                                      'all_terminal_inequalities': True})
    result['affine_endpoint_certificates'] = endpoint_certificates

    restrictions = []
    for rho in (LO, MID, HI):
        for letters in ('PN', 'PJ', 'NJ'):
            st, es, _ = graph(letters, rho)
            cs = [cycle_record(c) for c in simple_cycles(st, es)]
            expected = (6-S)/5 if letters == 'PN' else (1+rho)/2
            assert max(c['rate'] for c in cs) == expected
            # Independent upper potential computed by longest reduced paths.
            h = {v: Z for v in st}
            for _ in range(len(st)-1):
                h = {v: max([Z]+[g-expected+h[w] for w, _, g, _ in es[v]]) for v in st}
            assert all(expected+h[v]-g-h[w] >= 0 for v in st for w, _, g, _ in es[v])
            if letters == 'PN':
                printed = [Quad(F(1,8)), Quad(F(9,20))-S/5, (S-1)/5,
                           Quad(F(13,20))-2*S/5, Z, Quad(F(17,20))-3*S/5]
            else:
                b = (1-rho)/2
                h0 = (Quad(F(7,8)) if letters == 'PJ' else Quad(F(11,8))-S/2)-expected
                printed = [h0, Z, b, Z, b]
            printed = dict(zip(st, printed))
            assert all(expected+printed[v]-g-printed[w] >= 0
                       for v in st for w, _, g, _ in es[v])
            restrictions.append({'rho': rho, 'letters': letters, 'states': len(st),
                                 'simple_cycles': len(cs), 'value': expected,
                                 'upper_potential': [h[v] for v in st],
                                 'best_cycle': max(cs, key=lambda c: c['rate'])})
    result['pair_restrictions'] = restrictions
    assert (3+LO)/4-(6-S)/5 == (17-12*S)/40 > 0
    assert Quad(F(19,20))-(6-S)/5 == (4*S-5)/20 > 0

    witnesses = []
    for word, x in [('NPJPNPJP', R), ('NPNPJP', R), ('NPNPP', R),
                    ('JPJP', R), ('JNJN', -R)]:
        t = trace_word(word, MID, x)
        assert t['states'][-1] == x
        witnesses.append(t)
    assert witnesses[0]['gain'] == 8*Quad(F(19,20)) and not witnesses[0]['reset_steps']
    assert witnesses[1]['gain'] == Quad(F(141,20))-S and witnesses[1]['reset_steps'] == [3]
    for rho in (LO-1, LO, LO+Quad(F(1,100)), HI+1):
        b = trace_word('NPNPJP', rho, R)
        assert b['gain']/6-(3+rho)/4 == (LO-rho)/12
        if rho > 1:
            assert trace_word('J', rho)['terminal_score'] == rho > (3+rho)/4
    result['native_clock_witnesses'] = witnesses
    returns = []
    for k in (0, 1, 2, 7, 31):
        t = trace_word('NPJPNPJP'*k+'P', MID, R)
        assert t['states'][-1] == R and t['reset_steps'] == [8*k+1]
        assert t['gain'] == 8*k*Quad(F(19,20))+Quad(F(1,2))
        assert t['gain']/t['duration'] < Quad(F(19,20))
        returns.append({'k': k, 'duration': t['duration'], 'gain': t['gain'],
                        'rate': t['gain']/t['duration'], 'first_reset_at_last_edge': True})
    result['unattained_reset_return_supremum_witnesses'] = returns

    # Literal whole-walk verification: both terminal Bob vertices remain free.
    checks, walks = 0, 0
    matrices = literal_matrices(MID)
    D = max(abs(mat[i][j]-mat[ii][j]) for mat in matrices.values()
            for i in (0,1) for ii in (0,1) for j in (0,1))
    assert D == S+R
    for n in range(7):
        for word_tuple in product('PNJ', repeat=n):
            word = ''.join(word_tuple)
            row = (Z, Z)
            for c in word:
                row = raw_step(row, matrices[c])
            score, count = bob_bruteforce(word, matrices)
            checks += 1
            walks += count
            assert min(row) == score == trace_word(word)['terminal_score']
            if 0 < n <= 4:
                for start in (0, 1):
                    fixed = matrices[word[0]][start]
                    for c in word[1:]:
                        fixed = raw_step(fixed, matrices[c])
                    direct, count = bob_bruteforce(word, matrices, start)
                    checks += 1
                    walks += count
                    assert min(fixed) == direct
                    assert 0 <= direct-score <= D
    assert checks == 1333 and walks == 115082
    result['literal_offline_checks'] = {'word_start_checks': checks, 'Bob_walks': walks,
                                      'free_start_max_horizon': 6, 'fixed_start_max_horizon': 4,
                                      'fixed_start_uniform_bound_D': D}

    # A nontrivial primitive Alice controller: do not substitute the full
    # unconstrained alphabet graph for the actual product reachability graph.
    controller = {0: [(0,'J'), (1,'P')], 1: [(0,'N'), (2,'P')], 2: [(1,'J')]}
    controllers = []
    for start in controller:
        st, es, _ = graph('PNJ', MID, controller, [(start, Z)])
        cs = [cycle_record(c) for c in simple_cycles(st, es)]
        controllers.append({'Alice_start': start, 'reachable_product_states': len(st),
                            'value': max(c['rate'] for c in cs)})
        for bob_start in (0, 1):
            # The first physical edge makes both columns finite; retain its
            # actual Alice target and row difference rather than seed x=0.
            seeds = []
            for target, letter in controller[start]:
                first_row = matrices[letter][bob_start]
                profile = (target, first_row[0]-first_row[1])
                if profile not in seeds:
                    seeds.append(profile)
            fs, fe, _ = graph('PNJ', MID, controller, seeds)
            fixed_cycles = [cycle_record(c) for c in simple_cycles(fs, fe)]
            assert max(c['rate'] for c in fixed_cycles) == controllers[-1]['value']
    assert len({r['value'] for r in controllers}) == 1
    result['actual_primitive_controller_checks'] = controllers

    # Dynamic programming over exactly reached signed states, not online Bob.
    horizon_records = []
    for rho in (LO, MID, HI):
        st, es, _ = graph('PNJ', rho)
        best, lam = {(0,Z): Z}, (3+rho)/4
        for n in range(257):
            value = max(m-abs(v[1])/2 for v, m in best.items())
            assert n*lam-Quad(F(1,2)) <= value <= n*lam
            if n in (0,1,2,3,4,8,9,32,128,256):
                horizon_records.append({'rho': rho, 'n': n, 'optimized_literal_score': value})
            nxt = {}
            for v, m in best.items():
                for w, _, g, _ in es[v]:
                    if w not in nxt or nxt[w] < m+g:
                        nxt[w] = m+g
            best = nxt
    result['finite_horizon_crosschecks'] = horizon_records
    # Compare the already computed independent graph against the supplied
    # author receipt. The receipt is never used to compute successors or gains.
    author = json.loads((SOURCE/'replay-output.json').read_text())
    full = next(s for s in author['solutions'] if ''.join(s['letters']) == 'PNJ')
    assert full['states'] == encode([x for _, x in states])
    assert full['value'] == encode(Quad(F(19,20)))
    assert full['simple_cycle_count'] == len(cycles)
    for entry, (source, target, letter, gain, cut) in zip(full['edges'],
            [(v[1], w[1], c, g, cut) for v in states for w, c, g, cut in edges[v]]):
        assert full['states'][entry['source']] == encode(source)
        assert full['states'][entry['target']] == encode(target)
        assert entry['letter'] == letter and entry['gain'] == encode(gain)
        assert entry['strict_reset'] == cut
    for solution in author['solutions']:
        letters = ''.join(solution['letters'])
        if letters == 'PNJ':
            continue
        independent = next(r for r in restrictions if r['rho'] == MID and r['letters'] == letters)
        assert solution['value'] == encode(independent['value'])
        assert solution['simple_cycle_count'] == independent['simple_cycles']
    result['author_receipt_comparison'] = 'All 27 full-graph transitions, four values, states and cycle counts agree'
    result['checks_passed'] = True
    output = OUT/'independent-replay-output.json'
    output.write_text(json.dumps(encode(result), indent=2)+'\n')
    print(json.dumps({'checks_passed': True, 'physical_states': len(states),
                      'simple_cycles': len(cycles), 'literal_checks': checks, 'Bob_walks': walks,
                      'reward_interval': encode([LO,HI]), 'value_at_4_over_5': encode(Quad(F(19,20))),
                      'output': str(output)}, indent=2))


if __name__ == '__main__':
    main()
