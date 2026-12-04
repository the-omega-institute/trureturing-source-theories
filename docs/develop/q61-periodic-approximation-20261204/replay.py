"""Exact finite corroboration of the two physical period constructions.

Uses only the standard library and the attributed Fraction-pair K class
from the reviewed section-19 replay. Matrices are assembled directly here;
the section-19 fixture, physical update and test functions are not called.
Finite checks supplement the ordinary all-period proof, not replace it.
"""
import argparse
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from pathlib import Path
import runpy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--family-replay', type=Path,
                        default=Path(__file__).resolve().parent.parent /
                        'q61-three-track-reset-20261204/replay.py')
    parser.add_argument('--output', type=Path,
                        default=Path(__file__).with_name('replay-result.json'))
    args = parser.parse_args()
    original = args.family_replay.read_bytes()
    assert hashlib.sha256(original).hexdigest() == (
        '7e9784c4ffe55c884f693722c2b60c84c3d6d29f9f37ea298dc906d223ffadfa')
    K = runpy.run_path(str(args.family_replay), run_name='periodic_dependency')['K']
    zero, one = K(), K(1)

    def floor(x):
        lo = (x.a - 2*abs(x.b)).numerator // (x.a - 2*abs(x.b)).denominator
        bound = x.a + 2*abs(x.b)
        hi = bound.numerator // bound.denominator + 1
        while hi-lo > 1:
            mid = (lo+hi)//2
            if x < mid:
                hi = mid
            else:
                lo = mid
        return lo

    def propagate(row, word, matrices):
        for edge in word:
            q = matrices[edge]
            row = tuple(min(row[i]+q[i][j] for i in range(2)) for j in range(2))
        return row

    def period_matrix(word, matrices):
        # Propagate the two finite rows of its first original matrix.
        q = matrices[word[0]]
        return tuple(propagate(q[i], word[1:], matrices) for i in range(2))

    cases = [
        (K(1, F(-1, 2)), (K(F(1, 12)),)*3),
        (K(1, F(-1, 2)), (zero,)*3),
        (K(1, F(-1, 2)), (K(F(1, 6)), K(0, F(1, 30)), K(F(1, 20)))),
        (K(F(-7, 5), 1), (K(F(1, 10)), K(F(1, 20)), K(F(1, 25)))),
        (K(F(26, 15), -1), (K(F(1, 8)),)*3),
        (K(1, F(-1, 2)), (K(F(1, 2)-F(1, 10000)), zero, zero)),
    ]
    total = dict(short_closed_periods=0, positive_error_periods=0,
                 negative_error_periods=0, exact_eigenrows=0,
                 actual_start_comparisons=0, minimizer_realizations=0)
    records = []
    for alpha, rewards in cases:
        assert zero < alpha < one/3
        u, v, w = rewards
        S = u+v+w
        assert zero <= S < one/2
        rho_minus, rho_plus = one/2-S, one/2+S
        s, delta, value = one-alpha, one-3*alpha, alpha*S
        rewards_by_chart = (
            ((zero, u, K(-3)), (K(-3), zero, K(-3)), (w, K(-3), zero)),
            ((zero, K(-3), K(-3)), (K(-3), zero, v), (K(-3), K(-3), zero)))
        matrices = {}
        for chart, i, j in product(range(2), range(3), range(3)):
            k = alpha-chart
            lo, hi = (zero, s) if chart == 0 else (s, one)
            tau = rewards_by_chart[chart][i][j]
            matrices[chart, i, j] = (
                (tau+k/2, tau-k/2-lo), (tau+k/2+hi, tau-k/2))

        def error(p, m):
            d = p*alpha-m
            return (rho_plus*max(d, zero)+rho_minus*max(-d, zero))/p

        # An independent rate: minimum cycle mean of the full Bob period matrix.
        for p in range(1, 5):
            for vertices in product(range(3), repeat=p):
                for charts in product(range(2), repeat=p):
                    word = tuple((charts[t], vertices[t], vertices[(t+1) % p])
                                 for t in range(p))
                    q = period_matrix(word, matrices)
                    rate = min(q[0][0], q[1][1], (q[0][1]+q[1][0])/2)/p
                    assert error(p, sum(charts)) <= value-rate
                    total['short_closed_periods'] += 1

        def critical(x, i):
            if i == 2:
                assert zero <= x < alpha
                return (0, 2, 0), x+alpha
            if i == 0:
                assert alpha <= x < 2*alpha
                return (0, 0, 1), x+alpha
            assert 2*alpha <= x < one
            if x < s:
                return (0, 1, 1), x+alpha
            return (1, 1, 2), x+alpha-one

        realized = {}
        for p in range(5, 129):
            low = floor(p*alpha)
            for m in (low, low+1):
                d = p*alpha-m
                if zero < d < alpha:
                    base, x0, x = 1, one, 3*alpha
                    word = [(1, 1, 2), (0, 2, 0), (0, 0, 1)]
                    while len(word) < p-1:
                        edge, x = critical(x, word[-1][2])
                        word.append(edge)
                    assert x == s+d and word[-1][2] == 1
                    word.append((0, 1, 1))
                    total['positive_error_periods'] += 1
                elif zero < -d < delta:
                    base, x0, x, word = 2, zero, zero, []
                    while len(word) < p-1:
                        edge, x = critical(x, base if not word else word[-1][2])
                        word.append(edge)
                    assert x == s+d and word[-1][2] == 1
                    word.append((1, 1, 2))
                    total['negative_error_periods'] += 1
                else:
                    continue
                assert len(word) == p and word[0][1] == word[-1][2] == base
                assert sum(e[0] for e in word) == m
                assert all(e[2] == f[1] for e, f in zip(word, word[1:]))
                rstar = (x0/2, -x0/2)
                expected = p*(value-error(p, m))
                endpoint = propagate(rstar, word, matrices)
                assert endpoint == tuple(r+expected for r in rstar)
                q = period_matrix(word, matrices)
                assert min(q[0][0], q[1][1], (q[0][1]+q[1][0])/2) == expected
                total['exact_eigenrows'] += 1
                for start in range(3):
                    connector = () if start == base else ((0, start, base),)
                    row = propagate((zero, zero), connector, matrices)
                    bound = max(abs(row[i]-rstar[i]) for i in range(2))
                    for repetitions in range(1, 4):
                        row = propagate(row, word, matrices)
                        target = tuple(r+repetitions*expected for r in rstar)
                        assert max(abs(row[i]-target[i]) for i in range(2)) <= bound
                        assert abs(min(row)-min(target)) <= bound
                        total['actual_start_comparisons'] += 1
                realized[p, m] = error(p, m)

        found, candidates = 0, []
        for N in range(1, 129):
            low = floor(N*alpha)
            candidates.extend((error(N, m), N, m) for m in (low, low+1))
            best = min(item[0] for item in candidates)
            minimizers = [(p, m) for e, p, m in candidates if e == best]
            if all((p, m) in realized for p, m in minimizers):
                assert all(realized[p, m] == best for p, m in minimizers)
                found += 1
                total['minimizer_realizations'] += len(minimizers)
        assert found
        records.append(dict(alpha=alpha.pair(), rewards=[r.pair() for r in rewards],
                            checked_caps_with_all_minimizers_realized=found,
                            constructed_periods=len(realized)))

    assert total['positive_error_periods'] and total['negative_error_periods']
    receipt = dict(status='PASS', family_replay_sha256=hashlib.sha256(original).hexdigest(),
                   arithmetic='exact Fraction pairs in Q(sqrt(2)); no floating-point decisions',
                   period_cap=128, exhaustive_closed_period_cap=4,
                   cases=records, totals=total,
                   limitation='Finite corroboration; the manuscript proves the all-period and late-N assertions.')
    args.output.write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
