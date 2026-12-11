#!/usr/bin/env python3
"""Independent exact checks for forest-proof.txt. Standard library; one thread.

All writes use the script's authorized persistent directory. Source imports,
bytecode caches, random external state, Lean and repository mutation are absent.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import random
import subprocess
import time

HERE = Path(__file__).resolve().parent
AUTHORIZED = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/crossdomain-next-dec11/smith')
assert HERE == AUTHORIZED
PIN = '013b719c03379627d4afb6152c666f40ed6ed67f'
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
STATS = Counter()
WITNESSES = {}


class Mask:
    def __init__(self, name, extra=()):
        self.name = name
        self.rows = ((0, 1), (0, 2), (2, 1), (0, 3), (3, 1)) + tuple(extra)
        self.m = len(self.rows)
        self.n = max(max(e) for e in self.rows) + 1
        assert self.n == self.m-1
        self.lens = (4, 5, 4, 5)*self.m + (1,)*self.n
        self.off = tuple(sum(self.lens[:q]) for q in range(len(self.lens)))
        self.E = sum(self.lens)
        self.cover = next(w for size in range(self.n+1)
                          for w in combinations(range(self.n), size)
                          if all(a in w or b in w for a, b in self.rows))
        self.nu = len(self.cover)
        self.cap = 10*self.m+self.nu+4
        self.prefix = tuple(p for q in range(4*self.m)
                            for p in (self.off[q], self.off[q]+1))
        self.used = (2,)*(4*self.m)+(0,)*self.n
        self.neighbors = tuple(tuple(w for w in range(self.n)
                                     if (v, w) in self.rows or (w, v) in self.rows)
                               for v in range(self.n))
        # Literal subdivided graph, independently checked for girth nine.
        edges = []
        nxt = 2*self.n
        for e, (a, b) in enumerate(self.rows):
            for kind, length in enumerate((4, 5, 4, 5)):
                layer = int(kind >= 2)
                path = [2*a+layer] + list(range(nxt, nxt+length-1)) + [2*b+layer]
                nxt += length-1
                edges.extend(zip(path, path[1:]))
        edges.extend((2*v+1, 2*v) for v in range(self.n))
        assert len(edges) == self.E
        self.graph_edges = tuple(edges)
        self.vertices = nxt
        assert self.vertices == 2*self.n+14*self.m
        assert self.E-self.vertices+1 == 3*self.m+2
        self.girth = self.find_girth()
        assert self.girth == 9

    def find_girth(self):
        adj = defaultdict(list)
        for a, b in self.graph_edges:
            adj[a].append(b)
            adj[b].append(a)
        best = self.E
        for root in range(self.vertices):
            dist, parent, todo = {root: 0}, {root: -1}, [root]
            for v in todo:
                for w in adj[v]:
                    if w not in dist:
                        dist[w], parent[w] = dist[v]+1, v
                        todo.append(w)
                    elif parent[v] != w:
                        best = min(best, dist[v]+dist[w]+1)
        return best

    def incidence(self, values, d):
        ans = [0]*self.n
        for e, (a, b) in enumerate(self.rows):
            ans[a] -= values[e]
            ans[b] += values[e]
        return tuple(x % d for x in ans)

    def syndrome(self, horizontal, d):
        return self.incidence([sum(horizontal[4*e:4*e+4]) for e in range(self.m)], d)

    def current(self, horizontal, d):
        assert not any(self.syndrome(horizontal, d))
        upper = self.incidence([sum(horizontal[4*e:4*e+2]) for e in range(self.m)], d)
        return tuple(x % d for x in horizontal)+tuple(-x % d for x in upper)

    def physical(self, w):
        return tuple(a for a, length in zip(w, self.lens) for _ in range(length))

    def column(self, sigma, d):
        for e, (a, b) in enumerate(self.rows):
            delta = sigma[b]
            if delta and sigma == tuple((-delta if v == a else delta if v == b else 0) % d
                                         for v in range(self.n)):
                return e, delta
        return None

    def sparse_groups(self, d):
        """Exhaustive errors on <=2 of the actual horizontal coefficient types."""
        groups = defaultdict(list)
        zero = (0,)*self.n
        groups[zero].append(((), 0))
        for q in range(4*self.m):
            for a in range(1, d):
                err = [0]*(4*self.m)
                err[q] = a
                groups[self.syndrome(err, d)].append((((q, a),), 2))
        for i, j in combinations(range(4*self.m), 2):
            for a, b in product(range(1, d), repeat=2):
                err = [0]*(4*self.m)
                err[i], err[j] = a, b
                groups[self.syndrome(err, d)].append((((i, a), (j, b)), 4))
        return groups

    def fibre(self, report, d, sparse=None):
        if sparse is None:
            sparse = self.sparse_groups(d)
        out = {}
        for changes, cost in sparse[self.syndrome(report, d)]:
            h = list(report)
            for q, a in changes:
                h[q] = (h[q]-a) % d
            w = self.current(h, d)
            assert w not in out
            out[w] = cost
        return out


def weight(live):
    return sum(5-c for c in live.values())


def update(live, q, reply):
    return {w: c+(w[q] != reply) for w, c in live.items()
            if c+(w[q] != reply) <= 4}


def add_current(mask, d, baseline, relative):
    return tuple((a+b) % d for a, b in zip(baseline, relative))


def single_prelude(mask, e, delta, d, read):
    a, b = mask.rows[e]
    ar = read(4*mask.m+a)
    br = read(4*mask.m+b)
    if ar not in (0, delta) or br not in (0, -delta % d):
        return
    q = 4*e if ar == 0 else 4*e+2
    distinguished = delta if ar == 0 else 0
    if read(q) != distinguished:
        return
    if e == 0:
        read(5 if ar == 0 else 6)  # P_ac or L_ac; original third segment.


def marked_list(mask, d, samples):
    marked = [q for q in range(4*mask.m) if len(set(samples[q])) > 1]
    unmarked = [q for q in range(4*mask.m) if q not in marked]
    assert marked
    report = [a[0] for a in samples[:4*mask.m]]
    possible = []
    minima = []
    for q in marked:
        assert len(samples[q]) == mask.lens[q]
        costs = [(a, sum(r != a for r in samples[q])) for a in range(d)]
        possible.append(costs)
        minima.append(min(c for _, c in costs))
    out = {}

    def rec(i, h, c):
        if c+sum(minima[i:]) > 4:
            return
        if i < len(marked):
            for a, cc in possible[i]:
                h[marked[i]] = a
                rec(i+1, h, c+cc)
            return
        sigma = mask.syndrome(h, d)
        if not any(sigma):
            out[mask.current(h, d)] = c
        elif c <= 2:
            col = mask.column(sigma, d)
            if col:
                e, delta = col
                for q in unmarked:
                    if q//4 == e:
                        hh = h.copy()
                        hh[q] = (hh[q]-delta) % d
                        out[mask.current(hh, d)] = c+2
    rec(0, report, 0)
    for w, c in out.items():
        assert c == sum(sum(r != w[q] for r in samples[q]) for q in range(4*mask.m))
    return out


def marked_bruteforce(mask, d, samples):
    """Separate coefficient recursion; no syndrome-column shortcut."""
    costs = [[sum(r != a for r in samples[q]) for a in range(d)]
             for q in range(4*mask.m)]
    tail = [0]*(4*mask.m+1)
    for q in reversed(range(4*mask.m)):
        tail[q] = tail[q+1]+min(costs[q])
    out = {}

    def rec(q, h, c):
        if c+tail[q] > 4:
            return
        if q == 4*mask.m:
            if not any(mask.syndrome(h, d)):
                out[mask.current(h, d)] = c
            return
        for a, cc in enumerate(costs[q]):
            h.append(a)
            rec(q+1, h, c+cc)
            h.pop()
    rec(0, [], 0)
    return out


def recover(mask, d, word, sparse, baseline_expected=None, brute=False):
    used, samples, trace = [0]*len(mask.lens), [[] for _ in mask.lens], []

    def read(q):
        assert used[q] < mask.lens[q]
        p = mask.off[q]+used[q]
        assert p not in trace
        used[q] += 1
        r = word[p] % d
        samples[q].append(r)
        trace.append(p)
        return r

    for q in range(4*mask.m):
        read(q)
        read(q)
    marked = [q for q in range(4*mask.m) if len(set(samples[q])) > 1]
    if marked:
        for q in marked:
            while used[q] < mask.lens[q]:
                read(q)
        live = marked_list(mask, d, samples)
        if brute:
            assert live == marked_bruteforce(mask, d, samples)
            STATS['marked_independent_recursions'] += 1
        bound = {1: 13, 2: 11, 3: 10, 4: 12}[len(marked)]
        assert len(trace)-8*mask.m+weight(live)-1 <= bound
        branch = 'marked_'+str(len(marked))
    else:
        report = [samples[q][0] for q in range(4*mask.m)]
        live = mask.fibre(report, d, sparse)
        sigma = mask.syndrome(report, d)
        col = mask.column(sigma, d)
        baseline = (0,)*len(mask.lens)
        if not any(sigma):
            baseline = mask.current(report, d)
            branch = 'unanimous_zero'
        elif col:
            h = report.copy()
            h[4*col[0]] = (h[4*col[0]]-col[1]) % d
            baseline = mask.current(h, d)
            branch = 'unanimous_column'
        else:
            branch = 'unanimous_other'

        def observe(q):
            nonlocal live
            r = read(q)
            live = update(live, q, r)
            assert live
            return (r-baseline[q]) % d

        if not any(sigma):
            first = None
            for v in mask.cover:
                if observe(4*mask.m+v):
                    first = v
                    break
            if first is None:
                for e in range(mask.m):
                    stop = False
                    for kind in (0, 2):
                        if observe(4*e+kind):
                            stop = True
                            break
                    if stop:
                        break
            else:
                for v in mask.neighbors[first]:
                    q = 4*mask.m+v
                    if not used[q] and observe(q):
                        break
            assert len(trace)-8*mask.m+weight(live)-1 <= 2*mask.m+mask.nu+4
        elif col:
            single_prelude(mask, *col, d, observe)
            local_bound = 16 if col[0] == 0 else 13 if col[0] < 5 else 9
            assert len(trace)-8*mask.m+weight(live)-1 <= local_bound
        else:
            changed = set()
            for errors, c in sparse[sigma]:
                assert c == 4 and len(errors) == 2 and errors[0][0]//4 != errors[1][0]//4
                changed.update(q//4 for q, _ in errors)
            assert len(changed) <= 4
            for e in sorted(changed):
                for kind in range(4):
                    observe(4*e+kind)
            assert len(live) == 1
    assert live
    while len(live) > 1:
        q = next(q for q in range(len(mask.lens)) if used[q] < mask.lens[q]
                 and len({w[q] for w in live}) > 1)
        old = weight(live)
        live = update(live, q, read(q))
        assert live and weight(live) < old
    answer = next(iter(live))
    assert len(trace) <= mask.cap
    if baseline_expected is not None:
        assert answer == baseline_expected
    STATS['static_words_replayed'] += 1
    STATS[branch] += 1
    STATS['maximum_query_count'] = max(STATS['maximum_query_count'], len(trace))
    STATS['maximum_excess_over_10m'] = max(STATS['maximum_excess_over_10m'], len(trace)-10*mask.m)
    if branch not in WITNESSES or len(trace) > WITNESSES[branch]['queries']:
        WITNESSES[branch] = dict(mask=mask.name, rows=mask.rows, modulus=d, queries=len(trace),
                                 theorem_cap=mask.cap, honest_current=list(answer),
                                 static_word=list(word), physical_query_ids=trace,
                                 replies=[word[p] for p in trace])
    return answer, len(trace)


def all_preludes(mask, d, report, sparse, kind):
    """Exhaust ALL legal residue replies during the specified short prelude.

    The weighted finish is justified by the universal physical-distance lemma.
    This procedure separately checks the cap at every legal prelude leaf.
    """
    original = mask.fibre(report, d, sparse)
    sigma = mask.syndrome(report, d)
    col = mask.column(sigma, d)
    if kind == 'zero':
        baseline = mask.current(report, d)
    else:
        assert col
        h = report.copy()
        h[4*col[0]] = (h[4*col[0]]-col[1]) % d
        baseline = mask.current(h, d)
    # Execute the literal prelude repeatedly from a growing prescribed trace;
    # missing replies are extended by exhaustive branching, not random sampling.
    pending = [()]
    while pending:
        prescribed = pending.pop()
        live = original.copy()
        used = list(mask.used)
        seen = []

        def observe(q):
            nonlocal live
            assert used[q] < mask.lens[q]
            used[q] += 1
            if len(seen) == len(prescribed):
                raise NeedReply(q, live, seen)
            expected_q, raw = prescribed[len(seen)]
            assert expected_q == q
            seen.append((q, raw))
            live = update(live, q, raw)
            assert live
            return (raw-baseline[q]) % d

        try:
            if kind == 'column':
                single_prelude(mask, *col, d, observe)
            else:
                first = None
                for v in mask.cover:
                    if observe(4*mask.m+v):
                        first = v
                        break
                if first is None:
                    stop = False
                    for e in range(mask.m):
                        for k in (0, 2):
                            if observe(4*e+k):
                                stop = True
                                break
                        if stop:
                            break
                else:
                    for v in mask.neighbors[first]:
                        q = 4*mask.m+v
                        if not used[q] and observe(q):
                            break
        except NeedReply as need:
            q, current_live, prefix = need.args
            for raw in range(d):
                if update(current_live, q, raw):
                    pending.append(tuple(prefix)+((q, raw),))
            continue
        assert tuple(seen) == prescribed
        cap = (2*mask.m+mask.nu+4 if kind == 'zero' else
               16 if col[0] == 0 else 13 if col[0] < 5 else 9)
        assert len(seen)+weight(live)-1 <= cap, (mask.name, d, kind, prescribed, weight(live), cap)
        STATS['exhaustive_'+kind+'_prelude_leaves'] += 1
        # Preserve a worst permissible static branch and test every survivor
        # on it, using honest values on every unused original coordinate.
        if len(seen)+weight(live)-1 == cap or (kind == 'zero' and len(seen) >= 2*mask.m):
            for w, c in live.items():
                word = list(mask.physical(w))
                for q in range(4*mask.m):
                    word[mask.off[q]] = word[mask.off[q]+1] = report[q]
                counts = list(mask.used)
                for q, raw in prescribed:
                    word[mask.off[q]+counts[q]] = raw
                    counts[q] += 1
                assert sum(a != b for a, b in zip(word, mask.physical(w))) == c
                recover(mask, d, tuple(word), sparse, w)


class NeedReply(Exception):
    pass


def translate(mask, report, d, rng):
    x, y = rng.randrange(d), rng.randrange(d)
    totals = [-x-y, x, x, y, y]+[0]*(mask.m-5)
    h = []
    for t in totals:
        u, p, l = (rng.randrange(d) for _ in range(3))
        h.extend((u, p, l, (t-u-p-l) % d))
    baseline = mask.current(h, d)
    return [(a+b) % d for a, b in zip(report, baseline)], baseline


def run():
    started = time.monotonic()
    fixtures = [
        Mask('native'),
        Mask('one_leaf_at_a', ((0, 4),)),
        Mask('two_edge_path_at_c', ((2, 4), (4, 5))),
        Mask('four_edge_path_at_c', ((2, 4), (4, 5), (5, 6), (6, 7))),
        Mask('branching_at_a', ((0, 4), (0, 5), (4, 6), (4, 7))),
        Mask('multiple_roots', ((0, 4), (2, 5), (5, 6))),
        Mask('three_edge_tail', ((3, 4), (4, 5), (5, 6))),
    ]
    rng = random.Random(2026121105)
    fixture_results = []
    for mask in fixtures:
        ring_results = []
        for d in (2, 3, 4, 6, 8, 9):
            sparse = mask.sparse_groups(d)
            STATS['sparse_error_patterns'] += sum(map(len, sparse.values()))
            for sigma, errors in sparse.items():
                if not any(sigma):
                    assert len(errors) == 1+6*mask.m*(d-1)
                elif col := mask.column(sigma, d):
                    e, _ = col
                    triangles = 2 if e == 0 else 1 if e < 5 else 0
                    assert len(errors) == 4+6*(d-2)+16*triangles
                else:
                    union = {q//4 for es, _ in errors for q, _ in es}
                    assert len(union) <= 4
                    assert all(c == 4 and len(es) == 2 for es, c in errors)
                    STATS['other_syndrome_fibres'] += 1
                STATS['complete_unanimous_fibres'] += 1
            # Full reply enumeration for zero and every single-column fibre.
            report = [0]*(4*mask.m)
            all_preludes(mask, d, report, sparse, 'zero')
            for e in range(mask.m):
                for delta in range(1, d):
                    report = [0]*(4*mask.m)
                    report[4*e] = delta
                    all_preludes(mask, d, report, sparse, 'column')
                    STATS['column_cases_all_replies'] += 1
            # Static whole words at sampled baselines for EVERY syndrome, all
            # sparse candidates at d=2, and representatives otherwise.
            for sigma, es in sparse.items():
                if any(sigma) and not mask.column(sigma, d):
                    chosen = es if d == 2 else es[:1]
                    err0 = es[0][0]
                    report = [0]*(4*mask.m)
                    for q, a in err0:
                        report[q] = a
                    translated, _ = translate(mask, report, d, rng)
                    for changes, cost in chosen:
                        h = translated.copy()
                        for q, a in changes:
                            h[q] = (h[q]-a) % d
                        w = mask.current(h, d)
                        word = list(mask.physical(w))
                        for q in range(4*mask.m):
                            word[mask.off[q]] = word[mask.off[q]+1] = translated[q]
                        assert sum(a != b for a, b in zip(word, mask.physical(w))) == 4
                        recover(mask, d, tuple(word), sparse, w)
            # Independent static tests: translations and 0..4 substitutions,
            # including marked, unmarked and real shared-vertical corruption.
            for k in range(5):
                for trial in range(24):
                    _, w = translate(mask, [0]*(4*mask.m), d, rng)
                    word = list(mask.physical(w))
                    for p in rng.sample(range(mask.E), k):
                        word[p] = (word[p]+rng.randrange(1, d)) % d
                    recover(mask, d, tuple(word), sparse, w,
                            brute=(trial < 2 and d <= 4))
            # Force one through four marks, both physical path lengths, with
            # minima 1,2 and all four-error distributions where applicable.
            for marks, errors in ((1, (1,)), (1, (2,)), (1, (3,)), (1, (4,)),
                                  (2, (1, 1)), (2, (1, 2)), (2, (2, 2)),
                                  (3, (1, 1, 1)), (3, (2, 1, 1)), (4, (1, 1, 1, 1))):
                for rotation in range(4):
                    _, w = translate(mask, [0]*(4*mask.m), d, rng)
                    word = list(mask.physical(w))
                    for j, count in enumerate(errors):
                        q = 4*((j+rotation) % mask.m)+(j+rotation) % 4
                        # One error in the initial pair creates the mark;
                        # further errors lie beyond that pair, if possible.
                        positions = [0]+list(range(2, mask.lens[q]))
                        if count > len(positions):
                            positions = list(range(mask.lens[q]))
                        for pos in positions[:count]:
                            word[mask.off[q]+pos] = (word[mask.off[q]+pos]+1) % d
                    recover(mask, d, tuple(word), sparse, w, brute=(d <= 4))
            ring_results.append(dict(modulus=d, syndromes=len(sparse)))
        fixture_results.append(dict(name=mask.name, source_edges=mask.m,
                                    source_vertices=mask.n, mask_edges=mask.E,
                                    mask_vertices=mask.vertices, actual_girth=mask.girth,
                                    minimum_cover=mask.cover, nu=mask.nu,
                                    exact_current_response_cap=mask.cap,
                                    inherited_label_cap=10*mask.m+5,
                                    exact_gap=mask.nu-1, rings=ring_results))
    # Explicit, arbitrarily extensible bounded-degree exact-gap family.
    gaps = []
    for q in range(5):
        extra = tuple((2 if j == 0 else 3+j, 4+j) for j in range(2*q))
        mask = Mask('tail_2q_'+str(q), extra)
        assert mask.nu == q+2 and mask.cap == 56+21*q
        cover = {0, 1} | set(range(4, 4+2*q, 2))
        matching = ((0, 2), (3, 1))+tuple((4+2*j, 5+2*j) for j in range(q))
        assert all(a in cover or b in cover for a, b in mask.rows)
        assert len({v for e in matching for v in e}) == 2*(q+2)
        assert all(e in mask.rows or tuple(reversed(e)) in mask.rows for e in matching)
        assert max(map(len, mask.neighbors)) <= 3
        gaps.append(dict(q=q, m=mask.m, nu=mask.nu, full=mask.cap,
                         label=10*mask.m+5, gap=q+1))
    result = dict(status='PASS', theory_pin=PIN, single_process=True,
                  threads=1, dependencies='Python standard library only',
                  seconds=round(time.monotonic()-started, 3),
                  counters=dict(STATS), fixtures=fixture_results,
                  bounded_degree_gap_family=gaps,
                  evidence_scope='Exact sparse fibres and exhaustive short prelude reply trees in the listed rings; fixed-word replays and independently enumerated marked lists. Universal theorem is the ordinary proof, not extrapolation from tests.',
                  not_claimed=['Lean/kernel verification', 'official acceptance',
                               'numerical ambient Smith/Hodge matrix construction',
                               'exhaustive enumeration of all full received words',
                               'new real scalar heat or quantum adaptive recovery theorem'])
    (HERE/'forest-verification.json').write_text(json.dumps(result, indent=2)+'\n')
    (HERE/'forest-witnesses.json').write_text(json.dumps(WITNESSES, indent=2)+'\n')
    print(json.dumps(dict(status='PASS', seconds=result['seconds'], counters=dict(STATS),
                         exact_gap_family=gaps), indent=2), flush=True)


if __name__ == '__main__':
    run()
