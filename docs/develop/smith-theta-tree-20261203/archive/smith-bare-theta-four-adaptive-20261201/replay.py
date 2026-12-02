#!/usr/bin/env python3
"""Cap-55 decoder and signed physical replay for the bare shared-edge theta."""
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'mask-bare-triangle-four-error-exact'))
from decode import BALANCED, EXTENDED, GAIN, STANDARD, U, P, L, Q, Decoder, local
from local_check import verify as verify_triangle
from verify import endpoint_read, incidence, integer_word, probe_functions

EDGES = ((0, 1), (0, 2), (2, 1), (0, 3), (3, 1))
DETOURS = ((1, 2), (3, 4))
BRANCHES = ((0,), *DETOURS)
N = 4


def fit_totals(values, modulus):
    """Extend at least three prescribed row totals, or return None."""
    totals = []
    for branch in BRANCHES:
        named = {values[e] for e in branch if values[e] is not None}
        if len(named) > 1:
            return None
        totals.append(next(iter(named), None))
    known = sum(v for v in totals if v is not None)
    if None in totals:
        assert totals.count(None) == 1
        totals[totals.index(None)] = -known % modulus
    elif known % modulus:
        return None
    a, b, c = totals
    return a, b, b, c, c


def gain(row):
    return row[U] + row[Q]


class Theta:
    def __init__(self, modulus, horizontal, vertical, signs=(1,)*5):
        self.modulus = modulus
        self.horizontal = horizontal
        self.vertical = vertical
        self.signs = signs
        self.prefix = [[] for _ in EDGES]
        self.flags = {}

    def read(self, e, kind):
        reply = self.signs[e] * self.horizontal(e, kind) % self.modulus
        self.prefix[e].append((kind, reply))
        return reply

    def count(self, e, kind):
        return sum(j == kind for j, _ in self.prefix[e])

    def screen(self, e, order):
        for kind in order[len(self.prefix[e]):]:
            if self.read(e, kind) != self.first[e][kind]:
                self.flags[e] = (kind, len(self.prefix[e]))
                return

    def gain_sum(self, edges, rows):
        return sum(self.signs[e] * gain(rows[e]) for e in edges)

    def confirm(self, e):
        kind, _ = self.flags[e]
        if self.count(e, kind) == 2:
            self.read(e, kind)
        value, copies = Counter(v for j, v in self.prefix[e] if j == kind).most_common(1)[0]
        if copies == 1:
            return None
        row = self.first[e].copy()
        row[kind] = value
        return row

    def total(self, row):
        return None if row is None else sum(row) % self.modulus

    def fit(self, values, missing=()):
        return fit_totals([None if e in missing else v for e, v in enumerate(values)],
                          self.modulus)

    def detour_exit(self, frozen):
        a, b = next(pair for pair in DETOURS if pair != frozen)
        triangle = (0, b, a)
        vertices = (0, 1, EDGES[a][1])
        baseline = [[0]*4 for _ in EDGES]
        for e in frozen:
            baseline[e] = self.first[e]
        baseline[0][P] = -self.sums[frozen[0]]
        upper = incidence(EDGES, [row[U]+row[P] for row in baseline], N)
        issued = set()

        def horizontal(i, kind):
            e = triangle[i]
            key = (e, kind)
            if key in issued:
                value = self.read(e, kind)
            else:
                issued.add(key)
                value = self.first[e][kind]
            return self.signs[e] * (value - baseline[e][kind])

        # Actual triangle vertical = actual theta vertical minus baseline vertical.
        def vertical(i):
            return self.vertical(vertices[i]) + upper[vertices[i]]

        signs = tuple(self.signs[e]*direction for e, direction in zip(triangle, (1, -1, -1)))
        value, branch = Decoder(self.modulus, horizontal, vertical, signs).run()
        return value + self.gain_sum(frozen, baseline), 'detour / ' + branch

    def local_gain(self, e, total, budget, cap, use_verticals=False):
        endpoints = iter(EDGES[e])
        outside = [row[U]+row[P] if i != e else 0 for i, row in enumerate(self.first)]
        offsets = incidence(EDGES, outside, N)

        def vertical():
            assert use_verticals
            return endpoint_read(EDGES[e], next(endpoints), offsets, self.vertical, self.modulus)

        return self.signs[e] * local.decode(tuple(self.prefix[e]), total, budget, cap,
                                           lambda k: self.read(e, k), vertical,
                                           2 if use_verticals else 0, self.modulus)

    def truthful_gain(self, e):
        if self.flags[e][1] > 10:
            return self.signs[e] * gain(self.first[e])
        return self.signs[e] * sum(self.read(e, kind) for kind in GAIN)

    def finish_one(self, x, clean, fixed):
        known = self.fit(self.sums, (x,))
        if known is not None:
            assert known[x] == self.sums[x]
            return fixed + self.local_gain(x, known[x], 4, 15, True), 'one flag / isolated'

        majority = self.confirm(x)
        values = self.sums.copy()
        values[x] = self.total(majority)
        hazards = [e for e in clean if majority is not None and self.fit(values, (e,)) is not None]
        if not hazards:
            return fixed + self.truthful_gain(x), 'one flag / saturated'

        e, = hazards
        sign = self.signs[e]
        xsign = self.signs[x]
        first = self.first[e]
        fixed += xsign * gain(majority)
        u = self.read(e, U)
        if u != first[U]:
            changed = all(self.read(e, kind) == first[kind] for kind in (P, L))
            return fixed + sign * (u-first[U]) * changed, 'one flag / clean U'
        q = self.read(e, Q)
        if q != first[Q]:
            changed = self.read(e, Q) != first[Q]
            return fixed + sign * (q-first[Q]) * changed, 'one flag / clean Q'

        flagged_kind, length = self.flags[x]
        if length > 10:
            return fixed, 'one flag / late'
        for kind in GAIN:
            if kind != flagged_kind and self.count(x, kind) != 1:
                continue
            reply = self.read(x, kind)
            if reply == majority[kind]:
                continue
            if self.count(x, kind) < local.CAPACITY[kind]:
                actual = self.read(x, kind)
                return fixed + xsign * (actual-majority[kind]), 'one flag / flag gain'
            assert kind == U
            # P/L on the clean row are truthful now. They differ if the
            # flag retained its majority row, in which case its new U was false.
            changed = all(self.read(e, light) == first[light] for light in (P, L))
            return fixed + xsign * (reply-majority[kind]) * changed, 'one flag / exhausted U'
        return fixed, 'one flag / majority gain'

    def finish_many(self, clean, fixed):
        majority = {e: self.confirm(e) for e in self.flags}
        values = [self.total(majority[e]) if e in majority else s
                  for e, s in enumerate(self.sums)]
        if len(self.flags) == 2:
            if all(row is not None for row in majority.values()):
                if any((totals := self.fit(values, (e,))) is not None
                       and totals[e] != values[e] for e in clean):
                    return fixed + sum(self.truthful_gain(e) for e in self.flags), 'two flags / saturated'
            known = self.fit(self.sums, self.flags)
            assert known is not None
            return (fixed + sum(self.local_gain(e, known[e], 3, 12) for e in self.flags),
                    'two flags / known')

        totals = {fitted for e in self.flags
                  if all(v is not None for i, v in enumerate(values) if i != e)
                  and (fitted := self.fit(values, (e,))) is not None}
        known, = totals
        for e in self.flags:
            if known[e] == values[e]:
                fixed += self.signs[e] * gain(majority[e])
            else:
                fixed += self.truthful_gain(e)
        return fixed, 'three or four flags'

    def run(self):
        self.first = [[self.read(e, kind) for kind in range(4)] for e in range(len(EDGES))]
        self.sums = [self.total(row) for row in self.first]
        syndrome = incidence(EDGES, self.sums, N, self.modulus)
        support = {v for v, value in enumerate(syndrome) if value}
        reserve = next((e for e, edge in enumerate(EDGES) if set(edge) == support), None)
        screened = set()
        if reserve is not None:
            a, b = next(pair for pair in DETOURS if reserve not in pair)
            self.screen(a, BALANCED[:8])
            if a in self.flags:
                self.screen(b, STANDARD)
            else:
                self.screen(b, EXTENDED)
                if b not in self.flags:
                    return self.detour_exit((a, b))
                self.screen(a, BALANCED)
            screened.update((a, b))
        for e in range(len(EDGES)):
            if e not in screened:
                self.screen(e, STANDARD)
        clean = tuple(e for e in range(len(EDGES)) if e not in self.flags)
        fixed = self.gain_sum(clean, self.first)
        if not self.flags:
            return fixed, 'no flags'
        if len(self.flags) == 1:
            return self.finish_one(next(iter(self.flags)), clean, fixed)
        return self.finish_many(clean, fixed)


def recover(query, modulus, signs=(1,)*5):
    edges = tuple(edge if sign == 1 else edge[::-1] for edge, sign in zip(EDGES, signs))
    horizontal, vertical, _, _, _ = probe_functions(edges, N, query)
    result, branch = Theta(modulus, horizontal, vertical, signs).run()
    return result % modulus, branch


def exact_gains(transcript, modulus, edges):
    """Independent residue enumeration with true source totals and actual verticals."""
    _, _, signs, chains, verticals = probe_functions(edges, N, lambda _: None)
    paths = [Counter(signs[edge] * transcript[edge] % modulus
                     for edge in chain if edge in transcript) for chain in chains]
    row_options = [[[] for _ in range(modulus)] for _ in edges]
    for e in range(len(edges)):
        counts = paths[4*e:4*e+4]
        probes = sum(sum(counter.values()) for counter in counts)
        best = {}
        for row in product(range(modulus), repeat=4):
            cost = probes - sum(counter[value] for counter, value in zip(counts, row))
            if cost <= 4:
                key = (sum(row) % modulus, (row[U]+row[P]) % modulus, gain(row) % modulus)
                best[key] = min(cost, best.get(key, 5))
        for (total, upper, g), cost in best.items():
            row_options[e][total].append((upper, g, cost))
    directions = [1 if edge == normalized else -1 for edge, normalized in zip(edges, EDGES)]
    gains = set()
    for x, y in product(range(modulus), repeat=2):
        totals = (-x-y, x, x, y, y)
        options = [row_options[e][directions[e]*t % modulus] for e, t in enumerate(totals)]
        if any(not rows for rows in options):
            continue
        minima = [min(row[2] for row in rows) for rows in options]
        if sum(minima) > 4:
            continue
        limited = [[row for row in rows if row[2] + sum(minima) - minima[e] <= 4]
                   for e, rows in enumerate(options)]
        for rows in product(*limited):
            cost = sum(row[2] for row in rows)
            if cost > 4:
                continue
            upper = incidence(edges, [row[0] for row in rows], N, modulus)
            cost += sum(upper[v] != transcript[edge]
                        for v, edge in enumerate(verticals) if edge in transcript)
            if cost <= 4:
                gains.add(sum(row[1] for row in rows) % modulus)
    return gains


def replay(rows, replacements, modulus, directions, exhaustive=False):
    """Build the whole integral input and its static substituted word first."""
    edges = tuple(edge if s == 1 else edge[::-1] for edge, s in zip(EDGES, directions))
    source_rows = [tuple(s*v for v in row) for row, s in zip(rows, directions)]
    word, chains, verticals = integer_word(edges, N, source_rows)
    _, _, signs, _, _ = probe_functions(edges, N, lambda _: None)
    corrupt = word.copy()
    for key, delta in replacements.items():
        if len(key) == 1:
            edge = verticals[key[0]]
        else:
            e, kind, index = key
            edge = chains[4*e+kind][index]
            delta *= directions[e] * signs[edge]
        assert delta % modulus
        corrupt[edge] += delta
    assert sum(word[edge] % modulus != corrupt[edge] % modulus for edge in word) == len(replacements) <= 4
    transcript = {}

    def query(edge):
        assert edge in word and edge not in transcript
        transcript[edge] = corrupt[edge] % modulus
        return transcript[edge]

    actual, branch = recover(query, modulus, directions)
    expected = sum(map(gain, source_rows)) % modulus
    assert actual == expected, (rows, replacements, modulus, directions, actual, expected, branch)
    assert len(transcript) <= 55
    if exhaustive:
        assert exact_gains(transcript, modulus, edges) == {expected}
    return branch, len(transcript)


def old_triangle_failure(detour, modulus, delta):
    """Two static physical words share the old screens, with different gains."""
    a, b = detour
    base = [[0]*4 for _ in EDGES]
    base[b][P] = -delta
    base[b][U] = delta
    alternative = [[0]*4 for _ in EDGES]
    alternative[0][P] = delta
    alternative[a][P] = alternative[b][P] = -delta
    low_cost = [[0]*4 for _ in EDGES]
    words = [integer_word(EDGES, N, rows)[0] for rows in (base, alternative, low_cost)]
    _, _, signs, chains, _ = probe_functions(EDGES, N, lambda _: None)

    prefix = {}
    for e in range(5):
        counts = (3, 1, 1, 1) if e == 0 else (3, 2, 2, 3)
        for kind, count in enumerate(counts):
            for index, edge in enumerate(chains[4*e+kind][:count]):
                value = 0
                if e == 0 and kind == U and index == 0:
                    value = 2*delta
                if e == b and kind == P:
                    value = -delta
                prefix[edge] = signs[edge]*value % modulus
    assert all(prefix.keys() <= word.keys() for word in words)
    assert [sum(word[edge] % modulus != value for edge, value in prefix.items())
            for word in words] == [4, 4, 3]
    assert [sum(map(gain, rows)) % modulus for rows in (base, alternative, low_cost)] == [delta, 0, 0]

    # Replay the old literal screen and confirmation on each static extension.
    for word in words:
        full = word | prefix
        seen = set()

        def query(edge):
            assert edge not in seen and edge in word
            seen.add(edge)
            return full[edge] % modulus

        read, _, _, _, _ = probe_functions(EDGES, N, query)
        first = [[read(e, kind) % modulus for kind in range(4)] for e in range(5)]
        guesses = [sum(row) % modulus for row in first]
        assert all(fit_totals([None if i == e else v for i, v in enumerate(guesses)], modulus)
                   is None for e in range(5))
        flagged = []
        for e in range(5):
            for kind in STANDARD[4:]:
                if read(e, kind) % modulus != first[e][kind]:
                    flagged.append((e, kind))
                    break
        assert flagged == [(0, U)]
        assert read(0, U) % modulus == 0
        assert seen == prefix.keys()
        assert sum(map(gain, first)) % modulus == 2*delta % modulus
        first[0][U] = 0
        assert sum(map(gain, first)) % modulus == 0

    first_bug = {(0, U, 0): 2*delta, **{(b, U, j): -delta for j in range(3)}}
    second_bug = {(0, U, 0): 2*delta, (0, P, 0): -delta,
                  (a, P, 0): delta, (a, P, 1): delta}
    return ((base, first_bug), (alternative, second_bug))


def targeted(modulus, d):
    zero = [[0]*4 for _ in EDGES]
    yield zero, {}, 'no flags'
    # Two clean wrong sums on different detours leave a four-cycle alternative.
    yield zero, {(1, P, 0): d, (1, P, 1): d,
                 (3, P, 0): -d, (3, P, 1): -d}, 'no flags'
    yield zero, {(1, U, 1): d, (0,): -d}, 'one flag / isolated'
    yield zero, {(0, U, 0): d, (0,): d}, 'detour / '
    nonzero = [[0, -3*d, 0, 0], [d, 0, 0, 0], [0, d, 0, 0],
               [0, 2*d, 0, 0], [0, 0, 0, 2*d]]
    yield nonzero, {(0, U, 0): d, (0,): -d}, 'detour / '
    yield nonzero, {(1, P, 0): -d, (2,): d}, 'detour / '
    yield zero, {(3, U, i): d for i in range(3)} | {(2, L, 2): d}, 'one flag / clean U'
    yield zero, {(3, Q, i): d for i in range(3)} | {(2, L, 2): d}, 'one flag / clean Q'
    yield zero, {(3, P, i): d for i in range(2)} | {(2, L, 2): d}, 'one flag / late'
    yield zero, {(0, U, 0): d, (2, P, 2): d}, 'two flags / known'
    yield zero, {(1, U, i): d for i in range(2)} | {(2, U, i): d for i in range(2)}, 'two flags / saturated'
    yield zero, {(1, U, i): d for i in range(2)} | {(2, P, i): d for i in range(2)}, 'two flags / saturated'
    yield zero, {(1, P, 0): d, (1, P, 1): d, (3, U, 1): d, (3, U, 2): 2*d}, 'one flag / saturated'
    yield zero, {(e, U, 1): d for e in range(4)}, 'three or four flags'
    yield zero, {(0, U, 1): d, (0, U, 2): 2*d, (1, P, 1): d, (2, L, 1): d}, 'three or four flags'
    yield zero, {(0, P, 0): d, (0, P, 1): d, (2, U, 2): -d, (2, U, 3): -d}, 'one flag / exhausted U'
    change_u = [[0]*4 for _ in EDGES]
    change_u[0][P], change_u[1][P], change_u[2][U] = d, -d, -d
    yield change_u, {(1, P, 0): d, (1, P, 1): d, (2, U, 0): d, (2, U, 1): d}, 'one flag / exhausted U'
    flag_gain = [[0]*4 for _ in EDGES]
    flag_gain[0][P], flag_gain[1][P], flag_gain[2][Q] = d, -d, -d
    yield flag_gain, {(1, P, 0): d, (1, P, 1): d, (2, Q, 0): d, (2, Q, 1): d}, 'one flag / flag gain'
    for detour in DETOURS:
        for rows, replacements in old_triangle_failure(detour, modulus, d):
            yield rows, replacements, 'one flag / '


def run_replay():
    inherited = run_path(str(ROOT / 'theory-smith-gluing-20261201' / 'shared-edge-replay.py'))
    inherited['check_adaptive_four_errors']()
    print(f'{verify_triangle()} inherited all-residue local certificate states passed.')
    rng = Random(13655)
    branches = Counter()
    targeted_count = random_count = exact_count = max_queries = 0
    for modulus, d in ((9, 1), (9, 3), (25, 1), (25, 5), (27, 9), (49, 7)):
        for rows, replacements, wanted in targeted(modulus, d):
            directions = tuple(rng.choice((-1, 1)) for _ in EDGES)
            exact = modulus == 9
            branch, queries = replay(rows, replacements, modulus, directions, exact)
            assert branch.startswith(wanted), (branch, wanted, rows, replacements)
            branches[branch] += 1
            targeted_count += 1
            exact_count += exact
            max_queries = max(max_queries, queries)

        positions = [(e, j, i) for e in range(5) for j, length in enumerate(local.CAPACITY[:4])
                     for i in range(length)] + [(v,) for v in range(N)]
        for count in range(5):
            for _ in range(80):
                x, y = (rng.randint(-modulus, modulus) for _ in range(2))
                rows = []
                for total in (-x-y, x, x, y, y):
                    first = [rng.randint(-modulus, modulus) for _ in range(3)]
                    rows.append(first + [total-sum(first)])
                errors = {edge: rng.randrange(1, modulus) for edge in rng.sample(positions, count)}
                directions = tuple(rng.choice((-1, 1)) for _ in EDGES)
                branch, queries = replay(rows, errors, modulus, directions)
                branches[branch] += 1
                random_count += 1
                max_queries = max(max_queries, queries)

    assert max_queries == 55
    print(f'{targeted_count} targeted and {random_count} randomized static physical theta transcripts, '
          f'{exact_count} terminals verified over the entire residue candidate set, maximum {max_queries}.')
    print(dict(sorted(branches.items())))


if __name__ == '__main__':
    run_replay()
