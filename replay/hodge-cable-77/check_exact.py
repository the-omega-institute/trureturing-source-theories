#!/usr/bin/env python3
"""Bounded exact corroboration of cable-heat-proof.txt; one standard-library process.

No BLAS, builds, subprocesses, manuscript or ledger writes,
candidate explosion, or sampled heat-kernel subtraction. Fractions retain
the signed Kirchhoff scattering factors on the literal full graph.
This publication adapter writes deterministic expected outputs here.
"""
import hashlib
import json
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent
AUTHOR = ROOT / 'author'
PIN = '11b49336a1af7d080800594ea9c7361f8baa0bbd'
PINNED_INPUTS = json.loads((AUTHOR / 'pinned-inputs.json').read_text())
assert PINNED_INPUTS['theory_pin'] == PIN
PRIOR_PATH = AUTHOR / 'pinned-check-exact-75.py'
assert hashlib.sha256(PRIOR_PATH.read_bytes()).hexdigest() == PINNED_INPUTS['pinned_replay_sha256']
PRIOR = runpy.run_path(str(PRIOR_PATH), run_name='read_only_definitions')
graph = PRIOR['graph']
character = PRIOR['character']
reduce_character = PRIOR['reduce_character']


def least_prime(m):
    return next(p for p in range(2, m + 1) if m % p == 0)


def add_pair(table, key, signed, absolute):
    old = table[key]
    table[key] = old[0] + signed, old[1] + absolute


def route_rows(m, tags):
    """All signed port-to-port route coefficients to the needed full-edge count.

    State (incoming_neighbor,current_vertex,winding,return_flow) retains
    incoming cable identity, unlike a discrete adjacency walk. A finish
    scatters onto the port cable, including the last vertex factor.
    """
    _, D, edges, deg, _ = graph(m, tags)
    tail, head = D + 4, 2  # a_2 -> v_2, a tree edge with charge zero
    assert (tail, head, 0, 0) in edges
    assert deg[tail] == 2 and deg[head] == 4 and deg[1] == 4
    adj = defaultdict(list)
    for u, v, h, ell in edges:
        adj[u].append((v, h, ell))
        adj[v].append((u, -h, -ell))
    maximum = 4 * (m // least_prime(m)) - 1
    out = {}
    peak_states = 0
    for start, other in ((tail, head), (head, tail)):
        state = {(other, start, 0, 0): (F(1), F(1))}
        for n in range(maximum + 1):
            peak_states = max(peak_states, len(state))
            row = defaultdict(lambda: (F(0), F(0)))
            for (prev, u, h, ell), (weight, absolute) in state.items():
                if u in (tail, head):
                    other_port = head if u == tail else tail
                    amp = F(2, deg[u]) - int(prev == other_port)
                    if amp:
                        add_pair(row, (u, h, ell), weight * amp, absolute * abs(amp))
            for (end, h, ell), (weight, absolute) in row.items():
                assert absolute >= abs(weight)
                closed_count = n + int(start != end)
                if absolute:
                    if ell:
                        assert closed_count >= 2 * D + 1
                    else:
                        assert 4 * abs(h) <= closed_count
                out[start, end, n, h, ell] = weight, absolute
            if n == maximum:
                break
            nxt = defaultdict(lambda: (F(0), F(0)))
            for (prev, u, h, ell), (weight, absolute) in state.items():
                for v, dh, dl in adj[u]:
                    amp = F(2, deg[u]) - int(v == prev)
                    if amp:
                        add_pair(nxt, (u, v, h + dh, ell + dl),
                                 weight * amp, absolute * abs(amp))
            state = nxt
    return out, D, deg, peak_states


def positive_coefficient(m, deg, r):
    """Independently derived major-vertex formula, not the heat generator."""
    d = m + 1
    state = {2: F(1)}
    for _ in range(2 * r - 1):
        nxt = defaultdict(F)
        for j, weight in state.items():
            for k in (j - 1, j + 1):
                if 0 <= k <= d:
                    nxt[k] += weight * F(2, deg[j])
        state = nxt
    return state.get(1, F(0)) * F(2, deg[1])


def check_graph(m, tags):
    rows, D, deg, peak = route_rows(m, tags)
    tail, head = D + 4, 2
    assert rows[head, head, 0, 0, 0] == (F(-1, 2), F(1, 2))
    assert rows.get((tail, tail, 0, 0, 0), (F(0), F(0))) == (0, 0)
    q_values = []
    for r in range(1, m // least_prime(m) + 1):
        n = 4 * r - 1
        positive = rows.get((head, tail, n, r, 0), (F(0), F(0)))
        negative = rows.get((tail, head, n, -r, 0), (F(0), F(0)))
        forbidden_positive = rows.get((tail, head, n, r, 0), (F(0), F(0)))
        forbidden_negative = rows.get((head, tail, n, -r, 0), (F(0), F(0)))
        q = positive_coefficient(m, deg, r)
        assert positive == negative == (q, q), (m, tags, r, positive, negative, q)
        assert forbidden_positive == forbidden_negative == (0, 0)
        assert q >= F(1, 4 ** r)
        assert rows.get((tail, tail, n, r, 0), (F(0), F(0))) == (0, 0)
        assert rows.get((head, head, n, r, 0), (F(0), F(0))) == (0, 0)
        q_values.append(str(q))
    if m == 4:
        assert q_values[:2] == ['1/4', '5/24']
    return {'m': m, 'tags': tags, 'D': D, 'q_r': q_values,
            'peak_sparse_states': peak, 'signed_route_coefficients': len(rows)}


def moment(m, a, r):
    return reduce_character(m, character(m, a, r))


def is_real_moment(m, a, r):
    left, right = moment(m, a, r), moment(m, a, -r)
    size = max(len(left), len(right))
    return all((left[i] if i < len(left) else 0)
               == (right[i] if i < len(right) else 0) for i in range(size))


def conductor(m, a):
    value = 1
    for k, count in enumerate(a):
        assert count >= 0
        if count:
            value = lcm(value, m // gcd(m, k))
    return value


def H(m, r, j):
    n = m // r
    return [int(k % n == j % n) for k in range(m)]


def witnesses():
    out = []
    for m in range(2, 31):
        for r in range(1, m):
            if m % r:
                continue
            n = m // r
            if n % 2 == 0:
                cases = [('even', H(m, r, 0), H(m, r, n // 2), r, 2 * r, True)]
            else:
                left = [2 * v for v in H(m, r, 0)]
                right = [a + b for a, b in zip(H(m, r, 1), H(m, r, n - 1))]
                cases = [('symmetric', left, right, r, m, True)]
            if n >= 3:
                cases.append(('imaginary', H(m, r, 0), H(m, r, 1), r, m, False))
            for kind, left, right, cond_l, cond_r, real in cases:
                a = [u - v for u, v in zip(left, right)]
                assert sum(left) == sum(right)
                assert not any(any(moment(m, a, h)) for h in range(1, r))
                assert any(moment(m, a, r))
                assert is_real_moment(m, a, r) == real
                assert (conductor(m, left), conductor(m, right)) == (cond_l, cond_r)
                for pad in (0, 1, 7):
                    lp, rp = left[:], right[:]
                    lp[0] += pad
                    rp[0] += pad
                    assert sum(lp) == sum(rp)
                    assert (conductor(m, lp), conductor(m, rp)) == (cond_l, cond_r)
                out.append({'m': m, 'r': r, 'kind': kind, 'rank': sum(left),
                            'conductors': [cond_l, cond_r],
                            'length': str(4 * r - (F(1, 8) if real else F(1, 2)))})
    return out


def geometry():
    w = F(1, 8)
    I, J = (F(1, 4), F(3, 8)), (F(5, 8), F(3, 4))
    assert I[1] - I[0] == J[1] - J[0] == w
    s, gap = J[1] - I[0], J[0] - I[1]
    assert (s, gap) == (F(1, 2), F(1, 4))
    # Integral [u(w-u)]^2 = w^5/30, integral (w-2u)^2=w^3/3.
    raw_norm = w * w * w**3 / 3 - 2 * w * w**4 / 4 + w**5 / 5
    norm_square_factor = 30 / w**5
    assert norm_square_factor * raw_norm == 1
    raw_energy = w**2 * w - 4 * w * w**2 / 2 + 4 * w**3 / 3
    energy = norm_square_factor * raw_energy
    assert energy == 10 / w**2 == 640
    endpoint_slope_square = norm_square_factor * w**2
    assert 8 * endpoint_slope_square == 240 / w**3
    Lmin = 4 - s
    a0 = ((Lmin + w)**2 - Lmin**2) / 4
    assert a0 == F(57, 256)
    return {'w': str(w), 'I': list(map(str, I)), 'J': list(map(str, J)),
            's': str(s), 'gap': str(gap), 'state_norm_squared': '1',
            'state_form_energy': str(energy),
            'B_leading_coefficient_times_sqrt_pi_L4': str(8 * endpoint_slope_square),
            'tail_exponential_gap_a0': str(a0)}


def provenance():
    saved_sections = AUTHOR / 'pinned-sections-73-75.txt'
    saved_bytes = saved_sections.read_bytes()
    assert hashlib.sha256(saved_bytes).hexdigest() == PINNED_INPUTS['saved_sections_sha256']
    assert PINNED_INPUTS['saved_sections_are_verbatim_at_pin']
    author_proof = ROOT.parents[1] / 'replay/hodge-noise-76/author/instrument-noise-proof.txt'
    return {'theory_pin': PIN,
            'author_discrete_proof_recorded_pin': '2d094fc83ee81b573a4d462a0dea28b780aa6316',
            'author_saved_sections_are_verbatim_at_requested_pin': True,
            'author_saved_sections_sha256': hashlib.sha256(saved_bytes).hexdigest(),
            'primary_literature': {
                'url': 'https://arxiv.org/abs/math-ph/0701009v1',
                'source_url': 'https://arxiv.org/src/math-ph/0701009v1',
                'decompressed_tex_sha256': 'b1f3f3658ebca4eedc5d627957600b9093c76a80b9716422f1ee2d948aefa3ad',
                'verified': ['vertexwise standard scattering', 'magnetic perturbations',
                             'Corollary 3.4 heat path sum', 'absolute and uniform convergence'],
                'excerpt_sha256': hashlib.sha256((AUTHOR / 'verified-sources.txt').read_bytes()).hexdigest(),
            },
            'exact_pin_read_method': PINNED_INPUTS['method'],
            'read_only_inputs': PINNED_INPUTS['read_only_inputs'],
            'author_proof': {'path': 'replay/hodge-noise-76/author/instrument-noise-proof.txt',
                             'sha256': hashlib.sha256(author_proof.read_bytes()).hexdigest()}}


def main():
    graph_reports = []
    for m in (2, 3, 4, 5, 6, 8, 9, 10, 12):
        graph_reports.append(check_graph(m, 0))
    for m in (2, 4, 5):
        tags = 3 * ((4 * m - 1).bit_length())
        graph_reports.append(check_graph(m, tags))
    witness_reports = witnesses()
    report = {
        'status': 'PASS', 'theory_pin': PIN,
        'proof_sha256': hashlib.sha256((AUTHOR / 'cable-heat-proof.txt').read_bytes()).hexdigest(),
        'check_script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'geometry': geometry(), 'literal_signed_scattering_graphs': graph_reports,
        'conductor_witness_count': len(witness_reports), 'conductor_witnesses': witness_reports,
        'maximum_sparse_states': max(r['peak_sparse_states'] for r in graph_reports),
        'scope': 'Bounded exact corroboration; the written proof supplies all-parameter and infinite-tail statements.',
    }
    (ROOT / 'exact-output.json').write_text(json.dumps(report, separators=(',', ':')) + '\n')
    (ROOT / 'author-replay-inputs.json').write_text(json.dumps(provenance(), indent=2) + '\n')
    lines = [json.dumps({k: report[k] for k in ('status', 'theory_pin', 'conductor_witness_count',
                                             'maximum_sparse_states')}, sort_keys=True)]
    for r in graph_reports:
        lines.append('m=%d tags=%d q=%s peak_states=%d' %
                     (r['m'], r['tags'], ','.join(r['q_r']), r['peak_sparse_states']))
    summary = '\n'.join(lines) + '\n'
    # Expected exact-output.json is deterministic; no runtime log is committed.
    print(summary, end='')


if __name__ == '__main__':
    main()
