#!/usr/bin/env python3
"""Small independent rational replay; the continuum proof is in audit.txt."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib
import json
import os
import subprocess

HERE = Path(__file__).resolve().parent
PIN = "99886e73f04d3a8632ef2b42f9ba67cc85b964a0"
THEORY = Path("/Users/macstudio/omega/trureturing-source-theories")
PREFIX = "docs/develop/theory/ContextualSpacetimeQuantum/"


def raw_log_bounds(q):
    assert 1 <= q <= 2
    t = (q - 1) / (q + 1)
    power, total = t, F(0)
    for j in range(28):
        total += 2 * power / (2 * j + 1)
        power *= t * t
    tail = 2 * power / (57 * (1 - t * t))
    return total, total + tail


LOG2 = raw_log_bounds(F(2))


@lru_cache(None)
def log_bounds(q):
    assert q > 0
    y, e = q, 0
    while y < 1:
        y *= 2
        e -= 1
    while y > 2:
        y /= 2
        e += 1
    lo, hi = raw_log_bounds(y)
    if e >= 0:
        return lo + e * LOG2[0], hi + e * LOG2[1]
    return lo + e * LOG2[1], hi + e * LOG2[0]


def entropy_bounds(entries):
    lo, hi = F(0), F(0)
    for q in entries:
        assert q >= 0
        if q:
            a, b = log_bounds(q)
            lo -= q * b
            hi -= q * a
    return lo, hi


def pair_check(upper, lower, v):
    assert 0 <= v <= upper - lower
    diagonal_low, diagonal_high = lower + v, upper - v
    off_squared = v * (upper - lower - v)
    assert diagonal_low + diagonal_high == upper + lower
    assert diagonal_low * diagonal_high - off_squared == upper * lower
    return diagonal_low, diagonal_high, off_squared


def one_case(lam, s):
    l1, l2, l3, l4 = lam
    L, k = l3 + l4, l2 + l3
    z, D = s - L, 1 - 2 * L
    d, delta = l1 - l4, l2 - l3
    sc = l3 / k
    assert L <= s <= F(9, 1000)
    x = s - l3 if s <= 2 * l3 else max(l3, s * k)
    y = l2 if s <= 2 * l3 else k - x
    target = sorted((s - x, x, 1 - s - y, y))
    # The physical construction is checked by pair trace/determinant,
    # not by importing an author's entropy evaluator.
    a, b = (F(0), z) if s <= sc else (s * k - l3, s * (1 - k) - l4)
    low14, high14, sq14 = pair_check(l1, l4, b)
    low23, high23, sq23 = pair_check(l2, l3, a)
    assert low14 + low23 == s
    assert high14 + high23 == 1 - s
    assert sorted((low14, low23, high14, high23)) == target
    assert min(low14, low23) == x and min(high14, high23) == y
    assert a + b == z and sq14 >= 0 and sq23 >= 0
    # Both cross cells have distinct warm labels, so Tr_w cross = 0.
    warm_cross_support = ((0, 1), (1, 0))
    assert all(i != j for i, j in warm_cross_support)
    # Trace-maximizer with common angle and opposite eigenvalue pairing.
    u = z / D
    t14 = pair_check(l1, l4, u * d)
    t23 = pair_check(l2, l3, u * delta)
    trace_entries = (t14[0], t23[0], t14[1], t23[1])
    assert t14[0] + t23[0] == s
    assert t14[2] == d * d * u * (1 - u)
    assert t23[2] == delta * delta * u * (1 - u)
    assert D * D * u * (1 - u) == z * (D - z)
    # Exact Cauchy determinant checks strict trace separation for EVERY
    # entropy maximizer, using its analytically proved pair structure.
    mismatch = a * d - b * delta
    if z:
        assert mismatch < 0
        if s > sc:
            assert mismatch == -(1 - 2 * s) * (l1 * l3 - l2 * l4)
        cross = a * (d - b) + b * (delta - a)
        assert cross >= 0
        assert cross * cross - 4 * sq14 * sq23 == mismatch * mismatch > 0
        global_lo, global_hi = entropy_bounds(target)
        trace_lo, trace_hi = entropy_bounds(trace_entries)
        assert global_lo > trace_hi
        gap = global_lo - trace_hi
    else:
        assert mismatch == 0
        assert sorted(trace_entries) == sorted(lam)
        gap = None
    # The simpler entropy expression has only the genuine threshold sc.
    simple = ((s - l3, l3, 1 - s - l2, l2) if s <= sc else
              (s * (1 - k), s * k, (1 - s) * (1 - k), (1 - s) * k))
    assert sorted(simple) == target
    return gap


def main():
    fixtures = [(F(2), F(1, 8), F(1, 2))]
    fixtures += list(product((F(49, 25), F(51, 25)),
                             (F(7, 100), F(1, 5)),
                             (F(4, 25), F(41, 50))))
    cases, strict_cases, minimum_gap = 0, 0, None
    branches = set()
    for r, c, ratio in fixtures:
        d = c * ratio
        roots = (r, F(1), c, d)
        T = sum(q ** 3 for q in roots)
        lam = tuple(q ** 3 / T for q in roots)
        l1, l2, l3, l4 = lam
        L, k = l3 + l4, l2 + l3
        assert all(lam[i] > lam[i + 1] for i in range(3)) and l4 > 0
        assert l1 > F(22, 25) and F(21, 200) < l2 < F(59, 500)
        assert L < F(3, 2000) and l4 > F(1, 7000000)
        sc, cap = l3 / k, F(9, 1000)
        assert sc == c ** 3 / (1 + c ** 3)
        assert L < 2 * l3 < sc < cap
        eps = F(1, 10 ** 12)
        samples = {L, L + eps, 2 * l3, sc, cap,
                   (L + 2 * l3) / 2, (2 * l3 + sc) / 2,
                   (sc + cap) / 2, sc - eps, sc + eps}
        samples.update(L + (cap - L) * j / 16 for j in range(17))
        for s in sorted(samples):
            gap = one_case(lam, s)
            branches.add(0 if s <= 2 * l3 else 1 if s <= sc else 2)
            cases += 1
            if gap is not None:
                strict_cases += 1
                minimum_gap = gap if minimum_gap is None else min(gap, minimum_gap)
    # Gaussian-rational character sums for orders 2 and 4; the general
    # geometric-series identity and PSD factorization are analytic.
    for chars in (((1, 0), (-1, 0)), ((1, 0), (0, 1), (-1, 0), (0, -1))):
        assert tuple(sum(x[i] for x in chars) for i in range(2)) == (0, 0)
        assert all(a * a + b * b == 1 for a, b in chars)
    # The fully mixed tail L=1/2 has zero coherence and no angle division.
    for m in (2, 3, 5):
        spectrum = (F(1, 2 * m),) * (2 * m)
        assert sum(spectrum[m:]) == F(1, 2)
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0")
    pinned = {}
    for name in ("WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
                 "WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md"):
        data = subprocess.check_output(["git", "show", PIN + ":" + PREFIX + name],
                                       cwd=THEORY, env=env)
        pinned[name] = hashlib.sha256(data).hexdigest()
    inputs = {}
    for name in ("exact-entropy-envelope.txt", "trace-distance-transfer.txt", "entropy-transverse.txt"):
        inputs[name] = hashlib.sha256((HERE.parent / "ky-fan-face-20261205" / name).read_bytes()).hexdigest()
    # Keep the receipt compact using a rounded-DOWN rational certificate.
    grid = 10 ** 30
    compact_gap = F((minimum_gap.numerator * grid) // minimum_gap.denominator, grid)
    assert 0 < compact_gap <= minimum_gap
    result = {"status": "PASS", "arithmetic": "fractions.Fraction; 28-term positive atanh series with geometric tail",
              "fixtures": len(fixtures), "physical_slice_cases": cases,
              "strict_entropy_and_trace_separation_cases": strict_cases,
              "all_three_optimizer_branches_checked": sorted(branches),
              "uniform_lower_bound_for_replayed_positive_entropy_gaps": str(compact_gap),
              "minimum_certified_entropy_gap_decimal_diagnostic": float(minimum_gap),
              "coverage": "central Gibbs roots and eight CLOSED root-box corners; all thresholds, cap, tiny positive displacement, and fixed rational grid",
              "limits": "Finite replay supports the independent analytic continuum proof; it is not a numerical optimization or Lean/kernel acceptance.",
              "theory_pin": PIN, "pinned_source_sha256": pinned, "reviewed_input_sha256": inputs}
    (HERE / "audit-replay.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
