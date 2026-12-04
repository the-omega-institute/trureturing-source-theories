#!/usr/bin/env python3
"""Exact original-row replay for the shrinking-target reset obstruction.

Standard library only. Run with python3 -B cutoff-replay.py. All writes stay beside
this file. The Fraction-pair Q(sqrt(2)) representation is adapted from the
shared read-only ../next-q61-critical-equal-mean-20261204/replay.py.
The new matrices, enumeration, reset tests and certificates are local.
Publication adaptation: only this header, sibling provenance inputs, output
filenames and the scope string change; arithmetic and checks are preserved.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json


@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    @staticmethod
    def of(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, x):
        x = K.of(x)
        return K(self.a+x.a, self.b+x.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, x):
        return self+-K.of(x)

    def __rsub__(self, x):
        return K.of(x)+-self

    def __mul__(self, x):
        x = K.of(x)
        return K(self.a*x.a+2*self.b*x.b, self.a*x.b+self.b*x.a)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = K.of(x)
        norm = x.a*x.a-2*x.b*x.b
        if not norm:
            raise ZeroDivisionError
        return self*K(x.a/norm, -x.b/norm)

    def __rtruediv__(self, x):
        return K.of(x)/self

    def sign(self):
        if not self.b:
            return (self.a > 0)-(self.a < 0)
        if not self.a:
            return (self.b > 0)-(self.b < 0)
        if self.a*self.b > 0:
            return (self.a > 0)-(self.a < 0)
        norm = self.a*self.a-2*self.b*self.b
        return ((norm > 0)-(norm < 0))*((self.a > 0)-(self.a < 0))

    def __lt__(self, x):
        return (self-x).sign() < 0

    def __le__(self, x):
        return (self-x).sign() <= 0

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def pair(self):
        return [str(self.a), str(self.b)]


ZERO, ONE = K(), K(1)
ALPHA, S = K(-1, 1), K(2, -1)
assert ZERO < ALPHA < S < ONE


def floor_exact(x):
    """Integer binary search with exact signs; no floating-point estimate."""
    if x < ZERO:
        k = floor_exact(-x)
        return -k if x == K(k)*-1 else -k-1
    lo, hi = 0, 1
    while K(hi) <= x:
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        if K(mid) <= x:
            lo = mid
        else:
            hi = mid
    return lo


def matrices(epsilon):
    return {
        "A": ((ALPHA/2, -ALPHA/2), (ALPHA/2+S, -ALPHA/2)),
        "B": ((-S/2, -S/2), (ONE-S/2, S/2)),
        "Z": ((epsilon-S/2, epsilon-S/2),
              (epsilon+S/2, epsilon+S/2)),
    }


def row_step(row, q):
    return tuple(min(row[0]+q[0][j], row[1]+q[1][j]) for j in (0, 1))


def phase_step(x, edge, epsilon):
    if edge == "A":
        p = min(x, S)
        return p+ALPHA, -abs(x-p)/2, x > S
    if edge == "B":
        p = max(x, S)
        return p-S, -abs(x-p)/2, x < S
    return ZERO, epsilon-abs(x-S)/2, True


def physical_word(word, epsilon, x=ZERO):
    gain = ZERO
    clips = []
    for i, e in enumerate(word):
        x, dg, reset = phase_step(x, e, epsilon)
        gain += dg
        if reset:
            clips.append(i)
    return x, gain, clips


def raw_word(word, qs, row=(ZERO, ZERO)):
    for e in word:
        row = row_step(row, qs[e])
    return row


def brute_bob(word, qs):
    return min(sum((qs[e][states[i]][states[i+1]]
                    for i, e in enumerate(word)), ZERO)
               for states in product((0, 1), repeat=len(word)+1))


def rotate(x):
    y = x+ALPHA
    return y-ONE if y >= ONE else y


def uncut_edge(x):
    # Never called at s in the endpoint-seeded orbits.
    assert x != S
    return "A" if x < S else "B"


def check_physical(counts):
    for epsilon in (ZERO, ONE/8, ONE/32, ONE/4096):
        qs = matrices(epsilon)
        points = sorted({ZERO, ONE/4, ONE/2, S, (S+ONE)/2, ONE})
        for x in points:
            for e in "ABZ":
                row = row_step((x/2, -x/2), qs[e])
                y, dg, _ = phase_step(x, e, epsilon)
                assert row[0]-row[1] == y
                assert (row[0]+row[1])/2 == dg
                counts["raw_matrix_physical_formulas"] += 1
        assert phase_step(S, "A", epsilon)[:2] == (ONE, ZERO)
        assert phase_step(S, "B", epsilon)[:2] == (ZERO, ZERO)
        assert phase_step(S, "Z", epsilon)[:2] == (ZERO, epsilon)
        counts["literal_contact_outputs"] += 3


def check_short_words(counts):
    for epsilon in (ZERO, ONE/8, ONE/4096):
        qs = matrices(epsilon)
        for length in range(1, 6):
            for word in product("ABZ", repeat=length):
                row = raw_word(word, qs)
                x, g, _ = physical_word(word, epsilon)
                assert row == (g+x/2, g-x/2)
                assert min(row) == g-x/2
                assert min(row) == brute_bob(word, qs)
                counts["original_alice_words"] += 1
                counts["enumerated_bob_walks"] += 2**(length+1)


def check_replacements(counts):
    epsilon = ONE/8
    qs = matrices(epsilon)
    for length in range(11):
        for word0 in product("AB", repeat=length):
            word = "".join(word0)
            x, g, clips = physical_word(word, epsilon)
            gain = g+epsilon-abs(x-S)/2
            counts["replacement_candidates"] += 1
            if gain <= ZERO:
                continue
            if not clips:
                shortened = word
            else:
                k = clips[-1]
                if word[k] == "B":
                    shortened = word[k+1:]
                else:
                    assert k+1 < len(word) and word[k+1] == "B"
                    shortened = "A"+word[k+2:]
            y, new_g, new_clips = physical_word(shortened, epsilon)
            assert not new_clips and new_g == ZERO and x == y
            new_gain = epsilon-abs(y-S)/2
            assert new_gain >= gain and len(shortened) <= len(word)
            assert new_gain/(len(shortened)+1) >= gain/(len(word)+1)
            row = raw_word(shortened+"Z", qs)
            assert row == (new_gain, new_gain)
            counts["positive_replacements"] += 1
            if clips:
                assert new_gain > gain and len(shortened) < len(word)
                counts["positive_clipped_replacements"] += 1


def exact_value(epsilon, counts):
    x, best, records, first_positive = ZERO, ZERO, [], None
    d = 1
    while True:
        displacement = x-S
        assert abs(displacement) > ONE/(4*d)
        gain = epsilon-abs(displacement)/2
        rate = gain/d
        if rate > ZERO and first_positive is None:
            first_positive = d
        if rate > best:
            best = rate
            records.append({"duration": d, "phase": x.pair(),
                            "gain": gain.pair(), "rate": rate.pair()})
        counts["exact_renewal_comparisons"] += 1
        if best > ZERO and epsilon/(d+1) < best:
            break
        x = rotate(x)
        d += 1
    assert d == floor_exact(epsilon/best)
    assert ONE/(8*epsilon) < K(first_positive)
    assert epsilon*epsilon/8 <= best < 8*epsilon*epsilon
    assert K(records[-1]["duration"]) <= 8/epsilon
    return best, {"epsilon": epsilon.pair(), "maximum": best.pair(),
                  "first_positive_duration": first_positive,
                  "last_duration_checked": d, "records": records}


def check_truncation(D, counts):
    epsilon = ONE/(16*D)
    largest = None
    edge_counts = {"A": 0, "B": 0, "Z": 0}
    for seed in (ZERO, ONE):
        x = seed
        prefix_gain = ZERO
        for d in range(1, D+1):
            assert prefix_gain == ZERO
            assert x != S
            assert abs(x-S) > ONE/(4*d)
            for edge in "ABZ":
                y, dg, reset = phase_step(x, edge, epsilon)
                if not reset:
                    continue
                assert y in (ZERO, ONE)
                assert dg < ZERO
                if edge == "Z":
                    assert dg < epsilon-ONE/(8*D)
                largest = dg if largest is None else max(largest, dg)
                edge_counts[edge] += 1
                counts["strictly_negative_truncated_reset_edges"] += 1
            edge = uncut_edge(x)
            x, dg, reset = phase_step(x, edge, epsilon)
            assert not reset
            prefix_gain += dg
    assert sum(edge_counts.values()) == 4*D
    assert largest < ZERO
    best, value_record = exact_value(epsilon, counts)
    assert best > ZERO
    assert value_record["first_positive_duration"] > 2*D
    return {"D": D, "epsilon": epsilon.pair(),
            "all_first_reset_edges": edge_counts,
            "largest_arc_reward": largest.pair(),
            "S_D": "strictly negative: every edge is strictly negative",
            "true_uncut_rate": ZERO.pair(),
            "reduced_value": ZERO.pair(),
            "true_value": best.pair(),
            "renewal_certificate": value_record}


def minplus(a, b):
    return tuple(tuple(min(a[i][0]+b[0][j], a[i][1]+b[1][j])
                       for j in (0, 1)) for i in (0, 1))


def closed_threshold(epsilon, theta, counts):
    if theta < ZERO:
        return False
    if theta == ZERO:
        return epsilon == ZERO
    horizon = floor_exact(epsilon/theta)
    x = ZERO
    answer = True
    for d in range(1, horizon+1):
        if epsilon-abs(x-S)/2 > theta*d:
            answer = False
        x = rotate(x)
        counts["closed_threshold_return_comparisons"] += 1
    return answer


def check_closed_thresholds(cases, counts):
    for case in cases:
        epsilon = K(*(F(x) for x in case["epsilon"]))
        best = K(*(F(x) for x in case["true_value"]))
        for theta in (-ONE, ZERO, best/2, best, best*2, epsilon):
            assert closed_threshold(epsilon, theta, counts) == (best <= theta)
            counts["closed_threshold_cases"] += 1
    for theta in (-ONE, ZERO, ONE/4096):
        assert closed_threshold(ZERO, theta, counts) == (ZERO <= theta)
        counts["closed_threshold_cases"] += 1


def verify_winning_word(best, counts):
    epsilon = ONE/4096
    assert best == K(F(-6887423, 9740288), F(1, 2))
    qs = matrices(epsilon)
    word, x = [], ZERO
    for _ in range(2377):
        edge = uncut_edge(x)
        word.append(edge)
        x, dg, reset = phase_step(x, edge, epsilon)
        assert dg == ZERO and not reset
    word.append("Z")
    gain = 2378*best
    assert gain > ZERO
    assert raw_word(word, qs) == (gain, gain)
    counts["winner_raw_zero_row_checks"] += 1
    composite = qs[word[0]]
    for edge in word[1:]:
        composite = minplus(composite, qs[edge])
    # An independent finite Bob-period graph has loops at 0,1 and a 2-cycle.
    period_minimum_cycle_mean = min(composite[0][0], composite[1][1],
                                    (composite[0][1]+composite[1][0])/2)
    assert period_minimum_cycle_mean == gain
    counts["independent_period_bob_cycle_mean"] += 1
    for repetition in range(1, 4):
        assert raw_word(word*repetition, qs) == (repetition*gain,)*2
        counts["winner_raw_repeated_zero_rows"] += 1
    for virtual_x in (ZERO, S, ONE):
        row = (virtual_x/2, -virtual_x/2)
        reference = (ZERO, ZERO)
        for e in word*2:
            row = row_step(row, qs[e])
            reference = row_step(reference, qs[e])
            assert max(abs(row[j]-reference[j]) for j in (0, 1)) <= virtual_x/2
            counts["raw_initial_row_nonexpansiveness"] += 1
    # Word is the entire original sequence, retained for replay/review.
    target = Path(__file__).with_name("winning-word.txt")
    target.write_text("".join(word)+"\n")
    return {"duration": len(word), "gain": gain.pair(), "value": best.pair(),
            "raw_period_matrix": [[v.pair() for v in row] for row in composite],
            "word_sha256": hashlib.sha256(("".join(word)+"\n").encode()).hexdigest()}


def source_hashes():
    here = Path(__file__).resolve().parent
    sources = [here/name for name in ("cutoff-proof.txt", "cutoff-audit.txt")]
    return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}


def main():
    counts = {key: 0 for key in (
        "raw_matrix_physical_formulas", "literal_contact_outputs",
        "original_alice_words", "enumerated_bob_walks", "replacement_candidates",
        "positive_replacements", "positive_clipped_replacements",
        "exact_renewal_comparisons", "strictly_negative_truncated_reset_edges",
        "closed_threshold_return_comparisons", "closed_threshold_cases",
        "winner_raw_zero_row_checks", "independent_period_bob_cycle_mean",
        "winner_raw_repeated_zero_rows", "raw_initial_row_nonexpansiveness")}
    check_physical(counts)
    check_short_words(counts)
    check_replacements(counts)
    cases = [check_truncation(D, counts) for D in (1, 4, 16, 64, 256)]
    check_closed_thresholds(cases, counts)
    best = K(F(-6887423, 9740288), F(1, 2))
    assert cases[-1]["true_value"] == best.pair()
    winner = verify_winning_word(best, counts)
    result = {"status": "PASS", "arithmetic": "exact Fraction pairs in Q(sqrt(2))",
              "theory_commit": "d57fc4b30997e6c7bf2462ad564a251114cc4817",
              "pinned_theory_sha256": "1b0df6656bac61b6366f8b05da6f194fce39d8330ca8a048475ea99d60a06f90",
              "source_sha256": source_hashes(), "counts": counts,
              "strict_obstruction_cases": cases, "explicit_winner": winner,
              "scope": "Publication replay of author arithmetic; all-length statements are in appendix-21 and the preserved proof. Supplied independent review is cutoff-audit.txt. No Lean verification."}
    output = Path(__file__).with_name("cutoff-result.json")
    output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({"status": "PASS", "counts": counts, "explicit_winner": winner}, sort_keys=True))


if __name__ == "__main__":
    main()
