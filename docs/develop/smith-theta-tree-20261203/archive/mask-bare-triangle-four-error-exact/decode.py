#!/usr/bin/env python3
"""Cap-35 decoder on a cyclically oriented triangle."""
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'mask-adaptive-four-errors'))
import symbolic_replay as local

U, P, L, Q = range(4)
GAIN = (U, Q)
CAPACITY = local.CAPACITY[:4]
STANDARD = local.SCREEN
BALANCED = (U, P, L, Q, U, L, Q, P, U, Q)
EXTENDED = STANDARD + (P, L)


def gain(row):
    return row[U] + row[Q]


class Decoder:
    def __init__(self, modulus, horizontal, vertical, signs):
        self.modulus = modulus
        self.horizontal = horizontal
        self.vertical = vertical
        self.signs = signs
        self.prefix = [[] for _ in range(3)]
        self.first = []
        self.sums = []
        self.flags = {}

    def read(self, edge, kind):
        reply = self.signs[edge] * self.horizontal(edge, kind) % self.modulus
        self.prefix[edge].append((kind, reply))
        return reply

    def count(self, edge, kind):
        return sum(j == kind for j, _ in self.prefix[edge])

    def screen(self, edge, schedule):
        for kind in schedule[len(self.prefix[edge]):]:
            if self.read(edge, kind) != self.first[edge][kind]:
                self.flags[edge] = (kind, len(self.prefix[edge]))
                break

    def confirm(self, edge):
        kind, _ = self.flags[edge]
        if self.count(edge, kind) == 2:
            self.read(edge, kind)
        counts = Counter(value for j, value in self.prefix[edge] if j == kind)
        value, copies = counts.most_common(1)[0]
        if copies == 1:
            return None
        row = list(self.first[edge])
        row[kind] = value
        return row

    def row_sum(self, row):
        return sum(row) % self.modulus

    def row_gain(self, edge, row):
        return self.signs[edge] * gain(row)

    def local_gain(self, edge, total, budget, cap, outside=None):
        endpoints = iter((edge, (edge + 1) % 3))

        def vertical():
            vertex = next(endpoints)
            # V[v] = S[v] - S[v-1] in cyclic orientation.
            value = self.vertical(vertex)
            if vertex == edge:
                return (value + outside[(edge - 1) % 3]) % self.modulus
            return (outside[(edge + 1) % 3] - value) % self.modulus

        return local.decode(tuple(self.prefix[edge]), total, budget, cap,
                            lambda kind: self.read(edge, kind), vertical,
                            0 if outside is None else 2, self.modulus)

    def isolate(self, edge, total):
        outside = [row[U] + row[P] for row in self.first]
        return (self.signs[edge] * self.local_gain(edge, total, 4, 15, outside)
                + sum(self.row_gain(i, row) for i, row in enumerate(self.first) if i != edge))

    def finish_one(self, edge, a, b):
        if self.sums[a] == self.sums[b]:
            return self.isolate(edge, self.sums[a]), 'one flag, equal clean sums'

        majority = self.confirm(edge)
        total = None if majority is None else self.row_sum(majority)
        if total not in (self.sums[a], self.sums[b]):
            return (self.row_gain(a, self.first[a]) + self.row_gain(b, self.first[b])
                    + self.signs[edge] * sum(self.read(edge, kind) for kind in GAIN),
                    'one flag, both clean gains fixed')

        # At total a the flagged row equals the majority. At total b it
        # changes exactly one path, and all future replies are truthful.
        if total == self.sums[b]:
            a, b = b, a
        first = self.first[b]
        fixed = self.row_gain(a, self.first[a]) + self.row_gain(edge, majority)
        observed = self.row_gain(b, first)

        u = self.read(b, U)
        if u != first[U]:
            for kind in (P, L):
                if self.read(b, kind) != first[kind]:
                    return fixed + observed, 'one flag, clean U reply corrupt'
            return fixed + observed + self.signs[b] * (u - first[U]), 'one flag, clean U changed'

        q = self.read(b, Q)
        if q != first[Q]:
            if self.read(b, Q) != first[Q]:
                return fixed + observed + self.signs[b] * (q - first[Q]), 'one flag, clean Q changed'
            return fixed + observed, 'one flag, clean Q reply corrupt'

        # Both gain paths on b are now determined. At total b, changing
        # a gain path of the flagged row would have to incur exactly two
        # old discrepancies.
        delta = (self.sums[b] - total) % self.modulus
        fixed += observed
        for kind in GAIN:
            changed = list(majority)
            changed[kind] = (changed[kind] + delta) % self.modulus
            if sum(changed[j] != v for j, v in self.prefix[edge]) > 2:
                continue
            reply = self.read(edge, kind)
            if reply == majority[kind]:
                continue
            if self.count(edge, kind) < CAPACITY[kind]:
                actual = self.read(edge, kind)
                return fixed + self.signs[edge] * (actual - majority[kind]), 'one flag, confirm gain reply'
            for light in (P, L):
                if self.read(a, light) != self.first[a][light]:
                    return fixed + self.signs[edge] * (reply - majority[kind]), 'one flag, exhausted U changed'
            return fixed, 'one flag, exhausted U reply corrupt'
        return fixed, 'one flag, majority gain'

    def finish_two(self, edges, clean, majorities):
        a, b = edges
        total = self.sums[clean]
        fixed = self.row_gain(clean, self.first[clean])
        if (majorities[a] is not None and majorities[b] is not None
                and self.row_sum(majorities[a]) == self.row_sum(majorities[b]) != total):
            for edge in edges:
                if self.flags[edge][1] > 10:
                    fixed += self.row_gain(edge, majorities[edge])
                else:
                    fixed += self.signs[edge] * sum(self.read(edge, kind) for kind in GAIN)
            return fixed, 'two flags, saturation'
        return (fixed + sum(self.signs[edge] * self.local_gain(edge, total, 3, 12) for edge in edges),
                'two flags, known total')

    def finish_three(self, majorities):
        totals = {edge: self.row_sum(row) for edge, row in majorities.items()
                  if row is not None}
        total, copies = Counter(totals.values()).most_common(1)[0]
        assert copies >= 2
        fixed = sum(self.row_gain(edge, majorities[edge]) for edge in totals if totals[edge] == total)
        if copies == 3:
            return fixed, 'three flags, all majority rows'
        edge, = (i for i in range(3) if totals.get(i) != total)
        return (fixed + self.signs[edge] * sum(self.read(edge, kind) for kind in GAIN),
                'three flags, one saturated row')

    def run(self):
        self.first = [[self.read(edge, kind) for kind in range(4)] for edge in range(3)]
        self.sums = [self.row_sum(row) for row in self.first]
        if len(set(self.sums)) == 2:
            outlier = next(edge for edge in range(3) if self.sums.count(self.sums[edge]) == 1)
            short, long = (edge for edge in range(3) if edge != outlier)
            self.screen(short, BALANCED[:8])
            if short in self.flags:
                self.screen(long, STANDARD)
            else:
                self.screen(long, EXTENDED)
                if long not in self.flags:
                    return self.isolate(outlier, self.sums[short]), 'unanimous 8/12 peers'
                self.screen(short, BALANCED)
            self.screen(outlier, STANDARD)
        else:
            for edge in range(3):
                self.screen(edge, STANDARD)

        flagged = tuple(self.flags)
        clean = tuple(edge for edge in range(3) if edge not in self.flags)
        if not flagged:
            return sum(self.row_gain(edge, row) for edge, row in enumerate(self.first)), 'all clean'
        if len(flagged) == 1:
            return self.finish_one(*flagged, *clean)
        majorities = {edge: self.confirm(edge) for edge in flagged}
        if len(flagged) == 2:
            return self.finish_two(flagged, *clean, majorities)
        return self.finish_three(majorities)


def recover(modulus, horizontal, vertical, signs=(1, 1, 1)):
    """The horizontal callback reads a fresh oriented segment on a path.

    The vertical callback reads the physical lower-to-upper vertical at the
    specified vertex. Edge e joins vertex e to vertex e+1 mod 3, and signs[e]
    is the sign of that traversal relative to the original path directions.
    Returns full original-orientation residue gain and the terminal branch.
    """
    value, branch = Decoder(modulus, horizontal, vertical, signs).run()
    return value % modulus, branch
