#!/usr/bin/env python3
"""Independent bounded audit: stdlib only, one thread, no author imports."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import gcd, lcm
from pathlib import Path
import hashlib
import json
import time

ROOT = Path(__file__).resolve().parent


def prime(m):
    return next(p for p in range(2, m + 1) if m % p == 0)


def literal_graph(m, lifted):
    # Labels and branches are reconstructed from the manuscript, independently
    # of both author scripts. The second alternate edge is the selected port.
    d = m + 1
    D = d + (3 * (4 * m - 1).bit_length() if lifted else 0)
    adj = defaultdict(list)
    def edge(u, v, h=0, ell=0):
        adj[u].append((v, h, ell))
        adj[v].append((u, -h, -ell))
    for i in range(1, D + 1):
        left, right = ('v', i - 1), ('v', i)
        edge(left, ('b', i))
        edge(('b', i), right)
        edge(left, ('a', i), int(i <= d))
        edge(('a', i), right)
    edge(('v', D), ('v', 0), ell=1)
    assert len(adj) == 3 * D + 1
    assert sum(map(len, adj.values())) == 2 * (4 * D + 1)
    assert [len(adj[v]) for v in [('a', 2), ('v', 1), ('v', 2)]] == [2, 4, 4]
    return d, D, adj


def shortest_scattering(adj, start, port_other, max_n):
    # Breadth-first search on directed bonds in the (h,ell) cover. Keep only
    # shortest arrivals at each directed state; a shorter identical prefix
    # always substitutes in a shortest finished route. Signed and absolute
    # masses separately certify that shortest-route cancellation is absent.
    front = {(port_other, start, 0, 0): (Q(1), Q(1), 1, 0)}
    seen = set(front)
    best = {}
    peak = 1
    for n in range(max_n + 1):
        peak = max(peak, len(front))
        for (prev, u, h, ell), (s, a, pos, neg) in front.items():
            if u not in (start, port_other):
                continue
            other = port_other if u == start else start
            amp = Q(2, len(adj[u])) - (prev == other)
            key = (u, h, ell)
            if not amp or (key in best and best[key][0] < n):
                continue
            p, z = (pos, neg) if amp > 0 else (neg, pos)
            if key not in best:
                best[key] = [n, Q(0), Q(0), 0, 0]
            row = best[key]
            row[1] += amp * s
            row[2] += abs(amp) * a
            row[3] += p
            row[4] += z
        if n == max_n:
            break
        nxt = {}
        for (prev, u, h, ell), (s, a, pos, neg) in front.items():
            for v, dh, de in adj[u]:
                amp = Q(2, len(adj[u])) - (prev == v)
                key = (u, v, h + dh, ell + de)
                if not amp or key in seen:
                    continue
                p, z = (pos, neg) if amp > 0 else (neg, pos)
                row = nxt.setdefault(key, [Q(0), Q(0), 0, 0])
                row[0] += amp * s
                row[1] += abs(amp) * a
                row[2] += p
                row[3] += z
        seen.update(nxt)
        front = nxt
    return best, peak, len(seen)


def major_coefficient(adj, d, r):
    # Independent positive major-vertex recurrence, checked against the full
    # directed-bond shortest search rather than used to choose its routes.
    row = {2: Q(1)}
    for _ in range(2 * r - 1):
        nxt = defaultdict(Q)
        for j, value in row.items():
            for k in (j - 1, j + 1):
                if 0 <= k <= d:
                    nxt[k] += value * Q(2, len(adj['v', j]))
        row = nxt
    return row[1] * Q(2, len(adj['v', 1]))


def check_graph(m, lifted):
    d, D, adj = literal_graph(m, lifted)
    tail, head = ('a', 2), ('v', 2)
    g = m // prime(m)
    rows, peaks, sizes = {}, [], []
    for start, other in ((tail, head), (head, tail)):
        found, peak, size = shortest_scattering(adj, start, other, 4 * g + 3)
        rows[start] = found
        peaks.append(peak)
        sizes.append(size)
        for (end, h, ell), result in found.items():
            closed = result[0] + (start != end)
            assert closed >= (2 * D + 1 if ell else 4 * abs(h))
    coefficients, counts = [], []
    for r in range(1, g + 1):
        q = major_coefficient(adj, d, r)
        positive = rows[head][tail, r, 0]
        negative = rows[tail][head, -r, 0]
        assert positive[:3] == negative[:3] == [4 * r - 1, q, q]
        assert positive[4] == negative[4] == 0
        assert positive[3] == negative[3] > 0
        assert q >= Q(1, 4 ** r)
        for start, end, h in ((tail, head, r), (head, tail, -r)):
            forbidden = rows[start].get((end, h, 0))
            assert forbidden is None or forbidden[0] >= 4 * r
        for start in (tail, head):
            for h in (r, -r):
                same = rows[start].get((start, h, 0))
                assert same is None or same[0] >= 4 * r
        coefficients.append(str(q))
        counts.append(positive[3])
    return dict(m=m, lifted=lifted, D=D, q=coefficients,
                positive_shortest_route_counts=counts,
                peak_layer_states=max(peaks), visited_directed_states=max(sizes))


def trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def quotient(a, b):
    a = list(a)
    out = [0] * (len(a) - len(b) + 1)
    while len(a) >= len(b):
        k, c = len(a) - len(b), a[-1]
        out[k] = c
        for j, v in enumerate(b):
            a[k+j] -= c * v
        trim(a)
    assert not any(a)
    return out


def remainder(a, b):
    a = list(a)
    while len(a) >= len(b):
        k, c = len(a) - len(b), a[-1]
        for j, v in enumerate(b):
            a[k+j] -= c * v
        trim(a)
    return tuple(a + [0] * (len(b) - 1 - len(a)))


def check_arithmetic():
    cyclo, report, pair_count = {}, [], 0
    for m in range(1, 13):
        p = [-1] + [0] * (m - 1) + [1]
        for d in range(1, m):
            if m % d == 0:
                p = quotient(p, cyclo[d])
        cyclo[m] = p
        if m == 1:
            continue
        g = m // prime(m)
        basis = [remainder([0] * k + [1], p) for k in range(m)]
        for f in (1, 2, 3):
            candidates = []
            for entries in combinations_with_replacement(range(m), f):
                n = [entries.count(k) for k in range(m)]
                moments = []
                for h in list(range(1, g + 1)) + list(range(-1, -g - 1, -1)):
                    moments.append(tuple(sum(n[k] * basis[(k*h) % m][j]
                                             for k in range(m)) for j in range(len(p)-1)))
                candidates.append((n, moments))
            worst, real_last = Q(0), False
            rf = max(r for r in range(1, m) if m % r == 0 and r <= f)
            for i, (n, moments) in enumerate(candidates):
                for other, om in candidates[:i]:
                    pair_count += 1
                    r = next(h for h in range(1, g+1) if moments[h-1] != om[h-1])
                    B = sum(max(a-b, 0) for a, b in zip(n, other))
                    assert m % r == 0 and r <= min(B, g, rf)
                    real = all(x-y == u-v for x, y, u, v in
                               zip(moments[r-1], om[r-1], moments[g+r-1], om[g+r-1]))
                    length = 4 * r - (Q(1, 8) if real else Q(1, 2))
                    worst = max(worst, length)
                    real_last |= r == rf and real
            assert worst == 4 * rf - (Q(1, 8) if real_last else Q(1, 2))
            if (m // rf) % 2 == 0 or f >= 2 * rf:
                assert worst == 4 * rf - Q(1, 8)
            if m % 2 and g <= f < 2 * g:
                assert worst == 4 * g - Q(1, 2)
            report.append(dict(m=m, f=f, candidates=len(candidates), L_star=str(worst)))
    return report, pair_count


def check_constants():
    w, L = Q(1, 8), Q(7, 2)
    norm = 30 / w**5
    assert norm * (w**5 / 3 - w**5 / 2 + w**5 / 5) == 1
    assert norm * (w**3 - 2*w**3 + 4*w**3/3) == 640
    slope2 = norm * w**2
    assert 8*slope2 == 240/w**3
    # With u=2tz/L, the two Gamma(2,1) endpoint integrals give factor
    # 8*slope2/sqrt(pi)/L^4, power 7/2, and relative correction below.
    first_relative_correction = -8/(L*w) - 20/L**2
    a0 = ((L+w)**2-L**2)/4
    assert a0 == Q(57, 256)
    t = Q(1, 64)
    assert t/L <= w/2 and 1+t/L**2 <= 2
    ranges = []
    for m in range(2, 31):
        g = m // prime(m)
        hm = sum(gcd(k, lcm(m, 4)) == 1 for k in range(1, lcm(m, 4)+1)) // 2
        for f in (1, 2, 7, 30):
            gamma = Q(1, 2) * Q(4*f)**(-(hm-1))
            kappa = 30*gamma / (256*f*w**3*(4*g)**4*4**g)
            K = 10*w/(3*kappa) * 4**(4*g)*(4*g+2)
            tau = min(Q(1, 64), a0**5/(240*K))
            assert 0 < tau <= Q(1, 64)
            assert 120*K*tau/a0**5 <= Q(1, 2)
            ranges.append(dict(m=m, f=f, tau=str(tau)))
    # Coherent phase: <(I+iJ)/sqrt2,K(I+iJ)/sqrt2> = D+Im h.
    h = complex(3, 5)
    cross = (1j*h.conjugate()-1j*h)/2
    assert cross == h.imag
    return dict(norm=1, energy=640, b_times_sqrt_pi_L4=str(8*slope2),
                minimum_gap_a0=str(a0),
                B_first_relative_correction_at_Lmin=str(first_relative_correction),
                rational_time_ranges=ranges)


def main():
    started = time.monotonic()
    graphs = []
    for m in range(2, 31):
        base, lifted = check_graph(m, False), check_graph(m, True)
        assert base['q'] == lifted['q']
        graphs.extend([base, lifted])
    arithmetic, pairs = check_arithmetic()
    constants = check_constants()
    result = dict(status='PASS', script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  graph_range='Every m=2..30, base and actual distinct-boundary tag lift',
                  graph_reports=graphs, arithmetic_reports=arithmetic,
                  exact_candidate_pairs=pairs, constants=constants,
                  elapsed_seconds=round(time.monotonic()-started, 3),
                  scope='Bounded checks; arbitrary-parameter proof is in audit.txt')
    (ROOT/'independent-results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: result[k] for k in ['status','graph_range','exact_candidate_pairs','elapsed_seconds']}))


if __name__ == '__main__':
    main()
