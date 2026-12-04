#!/usr/bin/env python3
"""Independent finite replay of the specified graph; standard library only.

Run: python3.12 -B replay.py > replay-output.txt
Scores (a,b) mean a+b*sqrt(2). Histogram exponents are formal scores,
not evaluations of exp(beta*score). No real arithmetic decides a sign.
No repository, subprocess, network, build, or output-file writes occur here.
"""

import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import comb, isqrt
from pathlib import Path
import json
import resource
import sys
from time import monotonic_ns


THEORY_PIN = "4953e1905756c45929eab84cc9ea258e64430093"
MAIN_PIN = "8577ad3ae83c6b149a1dffef702fef78b8403b5b"
ZERO = (0, 0)
ZERO_ROW = (ZERO, ZERO, ZERO)
MOVES = ("I", "X+", "X-", "Y+", "Y-")
ALPHABET = MOVES + ("p0", "p1", "p2")
C = ((0, 10, 11), (12, 0, 13), (14, 15, 0))
D = {
    "I": ZERO_ROW,
    "X+": (ZERO, (-1, 1), ZERO),
    "X-": (ZERO, (-2, 1), ZERO),
    "Y+": (ZERO, ZERO, (-1, 1)),
    "Y-": (ZERO, ZERO, (-2, 1)),
}
MATRICES = {
    e: tuple(tuple((C[i][j] + D[e][j][0], D[e][j][1])
                   if e in MOVES else (-32 if i == int(e[1]) else 1, 0)
                   for j in range(3)) for i in range(3))
    for e in ALPHABET
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def sign(x):
    a, b = x
    if a == 0:
        return (b > 0) - (b < 0)
    if b == 0 or (a > 0) == (b > 0):
        return (a > 0) - (a < 0)
    delta = a * a - 2 * b * b
    return ((delta > 0) - (delta < 0)) * (1 if a > 0 else -1)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def minimum(xs):
    best = None
    for x in xs:
        if best is None or sign(sub(x, best)) < 0:
            best = x
    require(best is not None, "empty minimum")
    return best


def step(row, e):
    """Column minima of the actual three-by-three matrix; None is +infinity."""
    m = MATRICES[e]
    return tuple(minimum(add(row[i], m[i][j]) for i in range(3)
                         if row[i] is not None) for j in range(3))


def run(word, initial=ZERO_ROW):
    row = initial
    for e in word:
        row = step(row, e)
    return row


def edge(e, i, j):
    """Literal scoring, independently spelled out without the matrix table."""
    if e.startswith("p"):
        return (-32 if i == int(e[1]) else 1), 0
    a, b = C[i][j], 0
    if (j == 1 and e in ("X+", "X-")) or (j == 2 and e in ("Y+", "Y-")):
        a -= 1 if e.endswith("+") else 2
        b = 1
    return a, b


def literal(word, fixed=False):
    """Enumerate every Bob vertex sequence, with no dynamic minimization."""
    n = len(word)
    if fixed and n == 0:
        return ZERO, 1
    best = [None, None, None]
    walks = 0
    paths = ((0,) + mid + (0,) for mid in product(range(3), repeat=n - 1)) \
        if fixed and n else product(range(3), repeat=n + 1)
    for vertices in paths:
        a = b = 0
        for t, e in enumerate(word):
            da, db = edge(e, vertices[t], vertices[t + 1])
            a += da
            b += db
        value = (a, b)
        j = vertices[-1]
        if best[j] is None or sign(sub(value, best[j])) < 0:
            best[j] = value
        walks += 1
    return (best[0] if fixed else tuple(best)), walks


def direct_ground(word):
    """Fresh fixed-start DP on uI, without state aggregation or early rejection."""
    row = (ZERO, None, None)
    for e in word + ("I",):
        nxt = []
        for j in range(3):
            candidates = [add(value, edge(e, i, j))
                          for i, value in enumerate(row) if value is not None]
            nxt.append(minimum(candidates))
        row = tuple(nxt)
    return sign(row[0]) >= 0, row[0]


def coefficient_tests():
    # Independent rational enclosure of sqrt(2), including near-zero Pell scores.
    q = 10 ** 100
    p = isqrt(2 * q * q)
    samples = [(a, b) for a in range(-60, 61) for b in range(-40, 41)]
    a, b = 1, 1
    for _ in range(80):
        samples.extend(((a, -b), (-a, b)))
        a, b = a + 2 * b, a + b
    for x in samples:
        a, b = x
        lo, hi = sorted((a * q + b * p, a * q + b * (p + 1)))
        expected = 0 if x == ZERO else (1 if lo > 0 else -1 if hi < 0 else None)
        require(expected is not None and sign(x) == expected, ("integer sign", x))
    return len(samples)


def histogram(states):
    out = Counter()
    for weights in states.values():
        out.update(weights)
    return out


def check_normal(row, depth):
    require(ZERO in row, ("normalization", depth, row))
    for x in row:
        require(sign(x) >= 0 and sign(sub((17, 0), x)) >= 0,
                ("spread", depth, row))
        require(abs(x[1]) <= depth, ("normalized coefficient", depth, row))


def normalized_step(row, e):
    nxt = step(row, e)
    gain = minimum(nxt)
    return tuple(sub(x, gain) for x in nxt), gain


def weighted_series(alphabet, horizon, with_blocks=False):
    states = {ZERO_ROW: Counter({ZERO: 1})}
    histograms, blocks, widths = [], [None], []
    for n in range(horizon + 1):
        histograms.append(histogram(states))
        widths.append(len(states))
        require(sum(histograms[-1].values()) == len(alphabet) ** n, ("mass", n))
        if n == horizon:
            break
        if with_blocks:
            a = Counter()
            for row, weights in states.items():
                for x in row:
                    for score, count in weights.items():
                        a[add(score, add(x, (-32, 0)))] += count
            require(sum(a.values()) == 3 * 5 ** n, ("block mass", n))
            blocks.append(a)
        nxt = defaultdict(Counter)
        for row, weights in states.items():
            for e in alphabet:
                newrow, gain = normalized_step(row, e)
                check_normal(newrow, n + 1)
                for score, count in weights.items():
                    nxt[newrow][add(score, gain)] += count
        states = dict(nxt)
    return histograms, blocks, widths, {r: sum(h.values()) for r, h in states.items()}


def renewal(b, a):
    z = [Counter({ZERO: 1})]
    for n in range(1, len(b)):
        total = b[n].copy()
        for m in range(1, n + 1):
            for x, c in a[m].items():
                for y, d in z[n - m].items():
                    total[add(x, y)] += c * d
        z.append(total)
    return z


def canonical_hist(h):
    return [[a, b, count] for (a, b), count in sorted(h.items())]


def digest(h):
    data = json.dumps(canonical_hist(h), separators=(",", ":")).encode()
    return sha256(data).hexdigest()


def exhaustive(horizon, full, moves, blocks):
    words = bob_walks = reset_checks = first_probe_checks = 0
    for n in range(horizon + 1):
        literal_h, move_h, reset_h = Counter(), Counter(), Counter()
        for word in product(ALPHABET, repeat=n):
            row, walks = literal(word)
            dynamic = run(word)
            require(row == dynamic, ("literal conditional row", word, row, dynamic))
            w = minimum(row)
            literal_h[w] += 1
            require(sign(w) <= 0, ("W positive", word, w))
            for i in range(3):
                designated = add(row[i], (-32, 0))
                require(step(row, "p" + str(i)) == (designated,) * 3,
                        ("reset", word, i))
                for j in range(3):
                    if j != i:
                        require(sign(sub(add(row[j], (1, 0)), designated)) > 0,
                                ("non-strict reset", word, i, j))
                reset_checks += 1
            first = next((t for t, e in enumerate(word) if e.startswith("p")), None)
            if first is None:
                move_h[w] += 1
                for value in row:
                    reset_h[add(value, (-32, 0))] += 1
            else:
                prefix, suffix = run(word[:first]), run(word[first + 1:])
                expected = add(add(prefix[int(word[first][1])], (-32, 0)), minimum(suffix))
                require(w == expected, ("first-probe identity", word))
                first_probe_checks += 1
            words += 1
            bob_walks += walks
        require(literal_h == full[n] and move_h == moves[n], ("literal histogram", n))
        if n + 1 < len(blocks):
            require(reset_h == blocks[n + 1], ("literal block histogram", n))
        print("literal n=%d words=%d Bob_walks=%d W_bins=%d histogram=%s" %
              (n, 8 ** n, 3 ** (n + 1) * 8 ** n, len(literal_h),
               json.dumps(canonical_hist(literal_h), separators=(",", ":"))), flush=True)
    return dict(Alice_words=words, Bob_walks=bob_walks, strict_reset_checks=reset_checks,
                first_probe_identities=first_probe_checks)


def extend_widths(states, alphabet, start, stop, widths):
    for n in range(start + 1, stop + 1):
        nxt = Counter()
        for row, count in states.items():
            for e in alphabet:
                newrow, _ = normalized_step(row, e)
                check_normal(newrow, n)
                nxt[newrow] += count
        states = nxt
        widths.append(len(states))
        require(sum(states.values()) == len(alphabet) ** n, ("width mass", n))
    return widths


def ground_counts(horizon, direct_max, literal_max):
    states = {(ZERO, None, None): 1}
    rows, direct_words, literal_walks = [], 0, 0
    for n in range(horizon + 1):
        count = sum(c for r, c in states.items() if sign(step(r, "I")[0]) >= 0)
        if n <= direct_max:
            direct_count = 0
            for word in product(MOVES, repeat=n):
                good, score = direct_ground(word)
                direct_count += good
                direct_words += 1
                if n <= literal_max:
                    actual, walks = literal(word + ("I",), fixed=True)
                    require(actual == score, ("literal fixed00 uI", word, actual, score))
                    literal_walks += walks
            require(count == direct_count, ("ground aggregate/direct count", n))
        record = dict(n=n, live_rows=len(states), live_words=sum(states.values()),
                      accepted_uI=count, rejected_by_extra_I=sum(states.values()) - count)
        rows.append(record)
        print("ground " + json.dumps(record, sort_keys=True), flush=True)
        if n == horizon:
            break
        nxt = Counter()
        for row, multiplicity in states.items():
            for e in MOVES:
                newrow = step(row, e)
                if sign(newrow[0]) < 0:
                    continue
                require(newrow[0] == ZERO, ("ground coordinate0", n + 1, newrow))
                require(all(sign(add(x, (17, 0))) >= 0 and
                            sign(sub((17, 0), x)) >= 0 and 0 <= x[1] <= n + 1
                            for x in newrow), ("ground live bound", n + 1, newrow))
                nxt[newrow] += multiplicity
        states = nxt
    return dict(rows=rows, direct_words=direct_words, literal_fixed00_walks=literal_walks,
                direct_through=direct_max, literal_through=literal_max)


def forbidden_and_grids(grid_max):
    initial = (ZERO, None, None)
    for n in range(40):
        word = ("X-",) * n
        fixed = run(word, initial)[0]
        good, extra = direct_ground(word)
        require((sign(fixed) < 0) == (n >= 39), ("X- first forbidden", n, fixed))
        require(good == (n < 38), ("X- uI first rejection", n, extra))
        if n in (37, 38, 39):
            print("Xminus n=%d fixed00=%s uI_fixed00=%s accepted_uI=%s" %
                  (n, fixed, extra, good), flush=True)
    negative = (-54, 38)
    require(run(("X-",) * 39, initial)[0] == negative, "39-letter witness cost")
    require(direct_ground(("X-",) * 38)[1] == negative, "38-letter uI cost")
    # Every nonconstant 0->0 path pays at least 22 in switching tolls,
    # and at most ell-1 negative shifts. This certifies the shortest
    # negative 0->0 length, independently of an exponential enumeration.
    require(sign(add((22, 0), (-74, 37))) > 0, "length38 universal lower bound")
    require(sign(negative) < 0, "length39 negative cost")
    grids = []
    for k in range(grid_max + 1):
        rotations, values = [()], [ZERO]
        x = ZERO
        for _ in range(k):
            e = "X+" if sign(sub(add(x, (-1, 1)), (1, 0))) < 0 else "X-"
            x = add(x, D[e][1])
            rotations.append(rotations[-1] + (e,))
            values.append(x)
        actual_rows = set()
        for a in range(k + 1):
            for b in range(k + 1):
                word = rotations[a] + ("I",) * (k - a) + \
                    tuple(e.replace("X", "Y") for e in rotations[b]) + ("I",) * (k - b)
                row = run(word)
                require(len(word) == 2 * k and row == (ZERO, values[a], values[b]),
                        ("actual same-time grid", k, a, b, row))
                require(direct_ground(word)[0], ("grid uI", k, a, b))
                actual_rows.add(row)
        require(len(actual_rows) == (k + 1) ** 2, ("grid collision", k))
        grids.append(dict(n=2 * k, verified_distinct_rows=len(actual_rows)))
    print("actual same-time grids " + json.dumps(grids, separators=(",", ":")), flush=True)
    return dict(shortest_negative_fixed00_length=39, cited_word="(X-)^39",
                cited_cost=list(negative), first_Xminus_uI_rejection=38,
                grids=grids)


def binary_ground():
    """Small nontrivial pruning test, not full-alphabet enumeration to 40.

    On {I,X-}, with c minus letters in u, the fixed00 cost of uI is
    min(0,22+c*(sqrt(2)-2)): entering 1 at the first letter and returning
    on the appended I attains the second cost; every nonconstant path
    pays at least 22 in switching tolls and collects at most c shifts.
    Thus the independently counted accepted set has c<=37.
    """
    states = {(ZERO, None, None): 1}
    records = []
    for n in range(41):
        count = sum(c for r, c in states.items() if sign(step(r, "I")[0]) >= 0)
        expected = sum(comb(n, c) for c in range(min(n, 37) + 1))
        require(count == expected, ("binary ground/binomial count", n, count, expected))
        if n >= 37:
            record = dict(n=n, accepted_uI=count, rejected=2 ** n - count,
                          live_words=sum(states.values()), live_rows=len(states))
            records.append(record)
            print("binary ground " + json.dumps(record, sort_keys=True), flush=True)
        nxt = Counter()
        if n < 40:
            for row, c in states.items():
                for e in ("I", "X-"):
                    newrow = step(row, e)
                    if sign(newrow[0]) >= 0:
                        nxt[newrow] += c
            states = nxt
    direct_checks = 0
    # All rejected binary words at lengths 38,39,40, plus accepted boundary samples.
    for n in range(38, 41):
        for idle_count in range(n - 38 + 1):
            for idle_positions in combinations(range(n), idle_count):
                idle_set = set(idle_positions)
                word = tuple("I" if t in idle_set else "X-" for t in range(n))
                good, cost = direct_ground(word)
                expected = add((22, 0), (-2 * (n - idle_count), n - idle_count))
                require(not good and cost == expected, ("binary direct rejected", word))
                direct_checks += 1
        for idle_positions in (range(n - 37), range(37, n), range(1, n - 36)):
            idle_set = set(idle_positions)
            word = tuple("I" if t in idle_set else "X-" for t in range(n))
            require(direct_ground(word) == (True, ZERO), ("binary accepted boundary", word))
            direct_checks += 1
    return dict(through=40, comparison="exact binomial count at every horizon 0..40",
                alphabet=["I", "X-"], boundary_direct_checks=direct_checks, rows=records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--literal-max", type=int, default=4)
    parser.add_argument("--formal-max", type=int, default=8)
    parser.add_argument("--direct-ground-max", type=int, default=7)
    parser.add_argument("--width-max", type=int, default=16)
    parser.add_argument("--grid-max", type=int, default=16)
    args = parser.parse_args()
    require(4 <= args.literal_max <= args.formal_max <= args.width_max,
            "require 4 <= literal-max <= formal-max <= width-max")
    require(args.literal_max <= args.direct_ground_max <= args.width_max and args.grid_max >= 0,
            "ground/grid horizon ordering")
    started = monotonic_ns()
    here = Path(__file__).resolve().parent
    print("Exact Q6.1 graph replay; score [a,b] denotes a+b*sqrt(2).", flush=True)
    print("Theory=" + THEORY_PIN + " main=" + MAIN_PIN, flush=True)
    print("proof_sha256=" + sha256((here.parent / "proof.txt").read_bytes()).hexdigest())
    print("replay_sha256=" + sha256(Path(__file__).read_bytes()).hexdigest())
    print("Python=" + sys.version.replace("\n", " ") + " limits=" + json.dumps(vars(args)), flush=True)
    signs = coefficient_tests()
    full, _, fw, fs = weighted_series(ALPHABET, args.formal_max)
    moves, blocks, mw, ms = weighted_series(MOVES, args.formal_max, with_blocks=True)
    renewed = renewal(moves, blocks)
    require(full == renewed, "formal histogram renewal convolution")
    for n in range(args.formal_max + 1):
        print("formal n=%d mass=%d W_bins=%d move_W_bins=%d full_rows=%d move_rows=%d sha256=%s" %
              (n, sum(full[n].values()), len(full[n]), len(moves[n]), fw[n], mw[n], digest(full[n])),
              flush=True)
    exact = exhaustive(args.literal_max, full, moves, blocks)
    fw = extend_widths(fs, ALPHABET, args.formal_max, args.width_max, fw)
    mw = extend_widths(ms, MOVES, args.formal_max, args.width_max, mw)
    print("reachable normalized row widths full=" + str(fw) + " moves=" + str(mw), flush=True)
    ground = ground_counts(args.width_max, args.direct_ground_max, args.literal_max)
    witnesses = forbidden_and_grids(args.grid_max)
    binary = binary_ground()
    result = dict(
        status="PASS", theory_pin=THEORY_PIN, main_pin=MAIN_PIN, integer_sign_tests=signs,
        exact_exhaustive=exact, literal_through=args.literal_max,
        formal_histogram_renewal_through=args.formal_max,
        formal_histograms=[canonical_hist(h) for h in full],
        formal_b=[canonical_hist(h) for h in moves],
        formal_a=[None] + [canonical_hist(h) for h in blocks[1:]],
        full_widths=fw, move_widths=mw, ground=ground, witnesses=witnesses, binary_ground=binary,
        elapsed_ms=(monotonic_ns() - started) // 1_000_000,
        max_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        scope="Finite checks of this specified pair only. No numerical pressure/root, "
              "all-length renewal/asymptotics/analyticity/entropy-rate proof, "
              "320-letter gluing proof, or unrestricted Q6.1 solution is certified.")
    print("SUMMARY_JSON=" + json.dumps(result, sort_keys=True, separators=(",", ":")), flush=True)
    print("PASS: exact finite histograms, renewal, ground uI counts, witnesses and grids.", flush=True)


if __name__ == "__main__":
    main()
