"""Small independent checks; standard library only, no numerical MPS workload."""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import ceil, factorial, log
from pathlib import Path
import json

# Exact Q(sqrt(3), i), ordered basis 1, sqrt(3), i, i*sqrt(3).
ZERO = (F(0),) * 4
ONE = (F(1), F(0), F(0), F(0))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, r):
    return tuple(x * r for x in a)


def mul(a, b):
    out = [F(0)] * 4
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i ^ j] += x * y * (3 if i & j & 1 else 1) * (-1 if i & j & 2 else 1)
    return tuple(out)


def conj(a):
    return tuple(-x if i & 2 else x for i, x in enumerate(a))


def padd(a, b):
    return {k: add(a.get(k, ZERO), b.get(k, ZERO)) for k in a.keys() | b.keys()}


def pscale(a, r):
    return {k: scale(x, r) for k, x in a.items()}


def pmul(a, b):
    out = {}
    for k, x in a.items():
        for l, y in b.items():
            out[k + l] = add(out.get(k + l, ZERO), mul(x, y))
    return out


omega = (F(-1, 2), F(0), F(0), F(1, 2))
roots = (ONE, omega, mul(omega, omega))


def q(delta, sigma, i, j):
    # Literal (116.1), with zeta = exp(i theta).
    s = (0, 1, -1)[(i - j) % 3]
    c = (F(74 + 3 * (i == j), 225), F(sigma * (1 - delta) * s, 450), F(0), F(0))
    p = scale(roots[(i + j) % 3], F(1 + delta, 450))
    return {-1: conj(p), 0: c, 1: p}


def word_poly(n, delta, sigma):
    out = {0: ONE}
    for i, j in product(range(3), repeat=2):
        for _ in range(n[3 * i + j] // 2):
            out = pmul(out, q(delta, sigma, i, j))
    return out


def tuples(lengths, vertices):
    paths = []
    for length, v in zip(lengths, vertices):
        paths.append([(v,) + w + (v,) for w in product(range(3), repeat=length - 1)])
    yield from product(*paths)


def counts(words):
    n = [0] * 9
    for w in words:
        for j, i in zip(w, w[1:]):
            n[3 * i + j] += 1
    return tuple(n)


def queues(words):
    out = [[] for _ in range(3)]
    for w in words:
        for j, i in zip(w, w[1:]):
            out[j].append(i)
    return tuple(tuple(x) for x in out)


def recover(qs, lengths, vertices):
    cursor = [0] * 3
    out = []
    for length, v in zip(lengths, vertices):
        w = [v]
        for _ in range(length):
            j = w[-1]
            w.append(qs[j][cursor[j]])
            cursor[j] += 1
        out.append(tuple(w))
    return tuple(out)


fixtures = []
for lengths, vertices in [((8,), (0,)), ((4, 4), (0, 1)), ((2, 3, 2), (2, 0, 1))]:
    ws = list(tuples(lengths, vertices))
    ns = Counter(map(counts, ws))
    for w in ws:
        assert recover(queues(w), lengths, vertices) == w
    for n, number in ns.items():
        bound = 1
        th = 0.0
        for j in range(3):
            nj = sum(n[3 * i + j] for i in range(3))
            bound *= factorial(nj) // reduce(
                lambda a, b: a * b, (factorial(n[3 * i + j]) for i in range(3)), 1)
            th -= sum(x * log(x / nj) for x in (n[3 * i + j] for i in range(3)) if x)
        assert number <= bound
        assert log(bound) <= th + 1e-12
    fixture = {'lengths': lengths, 'closed_vertices': vertices, 'word_tuples': len(ws),
               'count_classes': len(ns), 'queue_reconstruction_and_entropy': True}
    if sum(lengths) % 2:
        fixtures.append(fixture)
        continue
    even = {n: number for n, number in ns.items() if all(x % 2 == 0 for x in n)}
    d = sum(lengths) // 2
    cuts = [tuple(k for k in range(-d, d + 1)
                  if k not in {d, d - 1, -d, -d + 1} and abs(k) <= ceil(sum(lengths) / den))
            for den in (18000, 9000)]
    raw = {n: (word_poly(n, 0, 1), word_poly(n, 0, -1), word_poly(n, 1, 1)) for n in even}
    polys = {n: (pscale(padd(p, m), F(1, 2)), pscale(padd(p, pscale(m, -1)), F(1, 2)), y)
             for n, (p, m, y) in raw.items()}
    for n, number in even.items():
        nt = tuple(n[3 * j + i] for i, j in product(range(3), repeat=2))
        assert even[nt] == number
        assert raw[n][1] == raw[nt][0]
        assert raw[n][2] == raw[nt][2]

    def gram(left, right, kl, kr, mode='count'):
        out = {(k, l): ZERO for k in kl for l in kr}
        iterator = even.items() if mode == 'count' else ((counts(w), 1) for w in ws if counts(w) in even)
        for n, number in iterator:
            a, b = polys[n][left], polys[n][right]
            for k, l in out:
                out[k, l] = add(out[k, l], scale(mul(conj(a.get(k, ZERO)), b.get(l, ZERO)), F(number, 3 ** len(lengths))))
        return out

    D = gram(0, 2, cuts[0], cuts[1])
    assert D == gram(0, 2, cuts[0], cuts[1], 'word')
    assert gram(0, 0, cuts[0], cuts[0]) == gram(0, 0, cuts[0], cuts[0], 'word')
    assert gram(2, 2, cuts[1], cuts[1]) == gram(2, 2, cuts[1], cuts[1], 'word')
    assert all(x == ZERO for x in gram(1, 2, cuts[0], cuts[1]).values())
    assert all(x == ZERO for x in gram(0, 1, cuts[0], cuts[0]).values())
    A = gram(0, 0, cuts[0], cuts[0])
    for k, l in A:
        hp = bp = ZERO
        for n, number in even.items():
            pp, mm, _ = raw[n]
            hp = add(hp, scale(mul(conj(pp.get(k, ZERO)), pp.get(l, ZERO)), F(number, 3 ** len(lengths))))
            bp = add(bp, scale(mul(conj(pp.get(k, ZERO)), mm.get(l, ZERO)), F(number, 3 ** len(lengths))))
        assert A[k, l] == scale(add(hp, bp), F(1, 2))
    # Full angular kernel coefficient [-k,l] equals conjugate(left_k)*right_l.
    kernel = {}
    for n, number in even.items():
        z, _, y = polys[n]
        for k, a in z.items():
            for l, b in y.items():
                kernel[k, l] = add(kernel.get((k, l), ZERO), scale(mul(a, b), F(number, 3 ** len(lengths))))
    assert all(D[k, l] == kernel.get((-k, l), ZERO) for k, l in D)
    nonreal = sum(bool(x[2] or x[3]) for x in D.values())
    mixed_parity = sum(counts(w) in even and any(any(x % 2 for x in counts((block,))) for block in w) for w in ws)
    fixture.update({'even_count_classes': len(even), 'original_cuts': cuts,
                    'physical_vs_normalized_count_A_C_D_exact': True,
                    'A_equals_H_plus_B_over_2_exact': True,
                    'reversal_and_zero_odd_source_exact': True,
                    'negative_first_positive_second_fourier_exact': True,
                    'retained_global_even_tuples_with_odd_true_blocks': mixed_parity,
                    'nonreal_source_entries': nonreal})
    fixtures.append(fixture)

scalar_cases = 0
for a, b, t in product([F(0), F(1, 100), F(1, 3), F(1), F(3)],
                       [F(0), F(1, 100), F(1, 3), F(1), F(3)],
                       [F(1, 1000), F(1, 10), F(1), F(10)]):
    assert t * min(1, a / t) * min(1, b / t) <= min(a, b)
    scalar_cases += 1
cx = F(13814, 13819)
px = F(3098986675611904, 77883695068359375)
tau = F(1, 100)
curvature = (px - tau) ** 2 / (14 * px * (1 - px))
assert 2 * curvature > F(158, 3110321)
dbern = float(tau) * log(float(tau / px)) + float(1 - tau) * log(float((1 - tau) / (1 - px)))
result = {'method': 'standard-library exact Fractions in Q(sqrt(3),i); tiny legal-word enumeration',
          'fixtures': fixtures, 'scalar_leverage_cases': scalar_cases,
          'bad_source_curvature_lower_D_over_7': str(curvature),
          'bad_source_actual_2D_over_7_approx': 2 * dbern / 7,
          'bad_source_2D_over_7_exceeds_pair_upper_exact': True,
          'scope': 'small identity checks only; no large-clock numerical replay or build'}
out = Path(__file__).with_name('independent-checks.json')
out.write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
