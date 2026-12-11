#!/usr/bin/env python3
"""Reviewer's exact computations; imports no author or repository code.

Run with python3 -B independent_check.py.  Stdout is the only output.
Field elements are rational coefficient pairs in the positive sqrt(2) embedding.
"""
from fractions import Fraction as Q
from functools import cmp_to_key
from itertools import permutations, product
from math import gcd
import json


def k(a=0, b=0):
    return (Q(a), Q(b))


def add(x, y):
    return (x[0]+y[0], x[1]+y[1])


def neg(x):
    return (-x[0], -x[1])


def sub(x, y):
    return add(x, neg(y))


def scale(x, q):
    return (x[0]*q, x[1]*q)


def sign(x):
    a, b = x
    if b == 0:
        return (a > 0)-(a < 0)
    if a == 0:
        return (b > 0)-(b < 0)
    if a*b > 0:
        return (a > 0)-(a < 0)
    # sqrt(2) is irrational: this norm cannot vanish for nonzero x.
    norm = a*a-2*b*b
    assert norm
    return ((a > 0)-(a < 0))*((norm > 0)-(norm < 0))


def cmp(x, y):
    return sign(sub(x, y))


def minimum(xs):
    return min(xs, key=cmp_to_key(cmp))


def maximum(xs):
    return max(xs, key=cmp_to_key(cmp))


def floor(x):
    lo, hi = -1, 1
    while cmp(k(lo), x) > 0:
        lo *= 2
    while cmp(k(hi), x) <= 0:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if cmp(k(mid), x) <= 0:
            lo = mid
        else:
            hi = mid
    return lo


def frac(x):
    return sub(x, k(floor(x)))


def div(x, y):
    a, b = y
    n = a*a-2*b*b
    assert n
    return ((x[0]*a-2*x[1]*b)/n, (x[1]*a-x[0]*b)/n)


ZERO, ONE = k(), k(1)
RETURN = [[k(x) for x in r] for r in ((0, 1, 1), (0, 0, 1), (0, 1, 0))]
LOOP = [[k(-1) for _ in range(3)] for _ in range(3)]


def edge(theta, toll, plus, axis, preparation=False):
    # Expanded entries, derived directly from pinned (213.1), rather than
    # importing the author's C/d assembly or normalized pair maps.
    if plus:
        d3 = scale(theta, Q(1, 3))
        a = neg(d3)
        c = sub(ONE, d3)
        m = [[a, c, c], [a, scale(d3, 2), c],
             [a, sub(scale(d3, 2), toll), a]]
        if preparation:
            m[2][1] = add(ONE, scale(d3, 2))
    else:
        q3 = scale(sub(ONE, theta), Q(1, 3))
        c = add(ONE, q3)
        m = [[q3, sub(ONE, scale(q3, 2)), c],
             [scale(q3, -2), scale(q3, -2), c],
             [q3, sub(scale(q3, -2), toll), q3]]
        if preparation:
            m[2][1] = sub(ONE, scale(q3, 2))
    p = (0, 1, 2) if axis == 0 else (0, 2, 1)
    return [[sub(m[p[i]][p[j]], k(10 if preparation else 0))
             for j in range(3)] for i in range(3)]


def step(s, m):
    return [minimum(add(s[i], m[i][j]) for i in range(3) if s[i] is not None)
            for j in range(3)]


def mm(a, b):
    return [[minimum(add(a[i][h], b[h][j]) for h in range(3))
             for j in range(3)] for i in range(3)]


def matrix(word):
    a = word[0]
    for b in word[1:]:
        a = mm(a, b)
    return a


def total(xs):
    a = ZERO
    for x in xs:
        a = add(a, x)
    return a


def serialize(x):
    if isinstance(x, tuple) and len(x) == 2 and all(isinstance(y, Q) for y in x):
        return [str(y) for y in x]
    if isinstance(x, dict):
        return {key: serialize(value) for key, value in x.items()}
    if isinstance(x, (tuple, list)):
        return [serialize(y) for y in x]
    return x


def cycles(a):
    out = []
    for n in (1, 2, 3):
        for p in permutations(range(3), n):
            if p[0] != min(p):
                continue
            cost = total(a[p[i]][p[(i+1) % n]] for i in range(n))
            out.append(dict(vertices=p, mean=scale(cost, Q(1, n))))
    assert len(out) == 8
    return out


def native_chamber(t, r, b, v):
    # Independent transcription of each line of (213.3).
    d = sub(t, r)
    e = sub(b, v)
    c = sub(scale(b, 3), k(2))
    h = sub(sub(ONE, d), e)
    w = add(c, h)
    ell = k(Q(1, 3))
    slacks = [r, sub(t, r), sub(ONE, t), v, sub(d, v), sub(b, d), sub(ONE, b), c, h]
    lower = [ZERO, sub(ONE, b), add(sub(ONE, scale(t, 2)), r), sub(sub(k(2), scale(b, 2)), d)]
    slacks += [sub(ell, x) for x in lower]
    upper = [sub(sub(k(2), scale(b, 2)), v), sub(sub(k(3), scale(b, 3)), d)]
    slacks += [sub(x, add(ell, h)) for x in upper]
    slacks += [sub(sub(ONE, d), add(ell, w)),
               sub(sub(ONE, b), sub(d, v)),
               sub(ONE, total([ONE, neg(b), d, t])),
               sub(total([ONE, neg(b), d, t]), add(b, v)),
               sub(sub(scale(b, 2), ONE), t),
               sub(scale(t, 2), c),
               sub(sub(scale(b, 2), ONE), ell),
               sub(add(ell, w), sub(scale(b, 2), ONE))]
    assert len(slacks) == 23
    assert all(sign(x) > 0 for x in slacks)
    return minimum(slacks)


def rotation_word(theta, toll, axis, n):
    phase = ZERO
    row = [ZERO, ONE if axis else ZERO, ZERO if axis else ONE]
    initial = row[:]
    word, letters = [], []
    for j in range(n):
        assert phase == frac(scale(theta, j))
        assert cmp(phase, sub(ONE, toll)) <= 0
        plus = cmp(phase, sub(ONE, theta)) < 0
        delta = theta if plus else sub(theta, ONE)
        sh = [scale(delta, Q(-1, 3)), scale(delta, Q(2, 3)), scale(delta, Q(-1, 3))]
        if axis:
            sh[1], sh[2] = sh[2], sh[1]
        a = edge(theta, toll, plus, axis)
        new = step(row, a)
        expected = [add(x, z) for x, z in zip(row, sh)]
        assert new == expected  # All three predecessors in each column.
        assert step(new, RETURN) == new
        row = new
        phase = add(phase, delta)
        word += [a, RETURN]
        letters.append('+' if plus else '-')
    return dict(initial=initial, final=row, spelling=''.join(letters), word=word)


def cover(theta, g, H):
    pts = sorted((frac(scale(theta, j)) for j in range(H)), key=cmp_to_key(cmp))
    assert len(set(pts)) == H
    gaps = [sub(pts[j+1], pts[j]) for j in range(H-1)]
    gaps += [add(sub(pts[0], pts[-1]), ONE)]
    biggest = maximum(gaps)
    assert cmp(biggest, g) < 0
    return dict(H=H, largest_gap=biggest, target=g)


def rational_cover(theta, g):
    p, q = theta[0].numerator, theta[0].denominator
    assert theta[1] == 0 and gcd(p, q) == 1
    # Check the complete finite orbit exactly as integer residues.
    assert sorted((p*j) % q for j in range(q)) == list(range(q))
    gap = k(Q(1, q))
    assert cmp(gap, g) < 0
    return dict(H=q, largest_gap=gap, target=g)


def rejection(t, r, b, v, fixed_a=None):
    cuts = [k(Q(1, x[0].denominator)) if x[1] == 0 else ZERO for x in (t, b)]
    margins = [sub(r, cuts[0]), sub(v, cuts[1])]
    assert all(sign(x) > 0 for x in margins)
    a = fixed_a or minimum([k(Q(1, 12))]+[scale(x, Q(1, 6)) for x in margins])
    assert sign(a) > 0 and cmp(a, k(Q(1, 12))) <= 0
    assert all(cmp(scale(a, 6), x) <= 0 for x in margins)
    cs = []
    for theta, toll in ((t, r), (b, v)):
        g = sub(toll, scale(a, 3))
        if cmp(g, ONE) > 0:
            cs.append(cover(theta, g, 1))
        elif theta[1] == 0:
            cs.append(rational_cover(theta, g))
        else:
            # Independently verify a small finite cover; the native high fixture
            # needs 7 points, while the nearby-b fixtures can need a finer net.
            for H in (7, 14, 28, 56, 112):
                try:
                    c = cover(theta, g, H)
                except AssertionError:
                    continue
                cs.append(c)
                break
            else:
                raise AssertionError('No small independent cover found')
    rmax = 1+floor(div(add(ONE, scale(a, 2)), sub(minimum([r, v]), a)))
    N = rmax*(max(x['H'] for x in cs)-1)+1
    T = 2*N+2
    return dict(a=a, covers=cs, max_runs=rmax, forbidden_pairs=N,
                physical_block=T, upper=scale(a, Q(-1, 3*T)))


def guards_check():
    checked = 0
    for theta in (k(Q(2, 5)), k(Q(1, 4), Q(2, 15))):
        for toll, axis, plus in product((k(-2), ZERO, k(Q(1, 5)), k(Q(1, 2)), k(2)), (0, 1), (False, True)):
            delta = theta if plus else sub(theta, ONE)
            low = maximum([ZERO, neg(delta)])
            high = minimum([ONE, sub(ONE, delta)])
            # Include both wrap endpoints, coupling contacts, and physical 0/1.
            coordinates = [ZERO, k(Q(1, 4)), sub(ONE, theta), k(Q(3, 4)), ONE]
            for active, parked in product(coordinates, repeat=2):
                local = [ZERO, active, parked]
                s = local if axis == 0 else [local[0], local[2], local[1]]
                a = edge(theta, toll, plus, axis)
                out = step(s, a)
                assert cmp(total(out), total(s)) <= 0
                out_pair = step(out, RETURN)
                guard = (cmp(active, sub(parked, toll)) <= 0
                         and cmp(active, low) >= 0 and cmp(active, high) <= 0)
                assert (total(out) == total(s)) == guard
                assert (total(out_pair) == total(s)) == guard
                checked += 1
    # Literal wrap endpoints are distinct and both closed at sufficient separation.
    t, u = k(Q(2, 5)), k(Q(1, 5))
    s = [ZERO, sub(ONE, t), ONE]
    endpoints = []
    for plus in (True, False):
        row = step(step(s, edge(t, u, plus, 0)), RETURN)
        endpoints.append(sub(row[1], row[0]))
    assert endpoints == [ONE, ZERO]
    return dict(exact_cases=checked, wrap_outputs=endpoints)


def main():
    t, r, b = k(Q(1, 4), Q(2, 15)), k(Q(1, 5)), k(Q(18, 23))
    vc, vh = k(Q(1, 23)), k(Q(1, 20))
    E = [ZERO, ONE, ZERO]
    tests = []
    for label, bb, vv in [
        ('old_face', b, k(Q(1, 25))), ('closed_contact', b, vc),
        ('v_below_contact', b, sub(vc, k(Q(1, 23000)))),
        ('v_above_contact', b, add(vc, k(Q(1, 23000)))),
        ('high_toll', b, vh),
        ('b_left_nearby', sub(b, k(Q(1, 23000))), k(Q(1, 25))),
        ('b_right_nearby', add(b, k(Q(1, 23000))), k(Q(1, 25)))]:
        chamber_margin = native_chamber(t, r, bb, vv)
        cut = k(Q(1, bb[0].denominator))
        equality = cmp(vv, cut) <= 0
        item = dict(label=label, b=bb, v=vv, Y_cutoff=cut,
                    closed_zero=equality, smallest_chamber_slack=chamber_margin)
        if not equality:
            item['all_word_certificate'] = rejection(t, r, bb, vv)
        else:
            rw = rotation_word(bb, vv, 1, bb[0].denominator)
            assert rw['initial'] == rw['final']
            item['period_pairs'] = bb[0].denominator
        tests.append(item)
    rw = rotation_word(b, vc, 1, 23)
    spelling = rw['spelling']
    assert spelling == '+---+----+---+----+----'
    high_word = []
    for c in spelling:
        high_word += [edge(b, vh, c == '+', 1), RETURN]
    mat = matrix(high_word)
    expected = [[Q(-3, 460), Q(457, 460), Q(-3, 460)],
                [Q(-463, 460), Q(-3, 460), Q(-463, 460)],
                [Q(-3, 460), Q(457, 460), Q(-3, 460)]]
    assert mat == [[k(x) for x in row] for row in expected]
    cy = cycles(mat)
    assert all(c['mean'] == k(Q(-3, 460)) for c in cy)
    assert step(E, mat) == [add(x, k(Q(-3, 460))) for x in E]
    constant_paths = [total(m[j][j] for m in high_word) for j in range(3)]
    assert constant_paths == [ZERO]*3
    # Independent DP with explicit Bob paths, including the two endpoints.
    paths = {0: (ZERO, [0])}
    for a in high_word:
        nxt = {}
        for dest in range(3):
            candidates = [(add(cost, a[src][dest]), path+[dest])
                          for src, (cost, path) in paths.items()]
            nxt[dest] = min(candidates, key=cmp_to_key(lambda x, y: cmp(x[0], y[0])))
        paths = nxt
    cost, response = paths[0]
    assert cost == k(Q(-3, 460)) and len(response) == 47
    direct = total(high_word[j][response[j]][response[j+1]] for j in range(46))
    assert cost == direct
    cert = rejection(t, r, b, vh, k(Q(1, 920)))
    assert cert['max_runs'] == 21 and cert['forbidden_pairs'] == 463
    assert cert['physical_block'] == 928 and cert['upper'] == k(Q(-1, 2561280))
    # All real Bob predecessors retained for physical entry and bounded prefixes.
    entry_cases = 0
    for initial in ([ZERO]*3, [ZERO, None, None], [None, ZERO, None], [None, None, ZERO]):
        for prefix in ([LOOP], [RETURN, LOOP]):
            row = initial
            for a in prefix:
                row = step(row, a)
            assert row == [k(-1)]*3
            for a in rw['word']*3:
                row = step(row, a)
                assert cmp(minimum(row), k(Q(-7, 3))) >= 0
            entry_cases += 1
    # Irrational nonpositive toll branch: not periodicity or a density assumption.
    for toll in (ZERO, k(-7)):
        rr = rotation_word(t, toll, 0, 120)
        assert total(rr['final']) == ONE
        assert cmp(minimum(rr['final']), k(Q(-1, 3))) >= 0
    # Equal rational angles, reduced denominator, and unrestricted high tolls.
    rational_boundary = rotation_word(k(Q(2, 6)), k(Q(1, 3)), 0, 3)
    assert rational_boundary['initial'] == rational_boundary['final']
    same_angles = rotation_word(k(Q(1, 2)), k(Q(1, 2)), 1, 2)
    assert same_angles['initial'] == same_angles['final']
    high_cert = rejection(k(Q(1, 2)), k(3), k(Q(1, 2)), k(3))
    assert all(c['H'] == 1 for c in high_cert['covers'])
    # Each of the literal 99 entries is included; verify all diagonal mean costs.
    for rt in (k(-7), ZERO, r, k(100)):
        criticals = [edge(th, u, plus, axis) for axis, (th, u) in enumerate(((t, rt), (b, vh))) for plus in (True, False)]
        preparations = [edge(th, u, plus, axis, True) for axis, (th, u) in enumerate(((t, rt), (b, vh))) for plus in (True, False)]
        preparations += [[[sub(x, k(10)) for x in row] for row in RETURN]]
        all_edges = criticals+preparations+[RETURN, LOOP]
        assert len(all_edges) == 11 and sum(len(row) for m in all_edges for row in m) == 99
        assert all(total(m[i][i] for i in range(3)) == ZERO for m in criticals+[RETURN])
        assert all(total(m[i][i] for i in range(3)) == k(-30) for m in preparations)
        assert total(LOOP[i][i] for i in range(3)) == k(-3)
    tau = k(Q(-3, 2), 1)
    shifted = matrix([[[add(x, tau) for x in row] for row in m] for m in high_word])
    assert shifted == [[add(x, scale(tau, 46)) for x in row] for row in mat]
    result = dict(status='PASS', independent_of_author_code=True,
                  guards=guards_check(), nearby_points=tests,
                  spelling=spelling, high_period_matrix=mat,
                  all_eight_cycle_means=cy, constant_state_costs=constant_paths,
                  closed_Bob_path=response, closed_Bob_path_cost=cost,
                  physical_period_rate=scale(cost, Q(1, 46)),
                  all_word_high_certificate=cert, physical_entry_cases=entry_cases,
                  irrational_nonpositive_toll_prefix_pairs=120,
                  reduced_rational_denominator_test='PASS',
                  equal_angles_test='PASS', arbitrary_high_toll_certificate=high_cert,
                  all_99_physical_costs_and_uniform_shift='PASS')
    print(json.dumps(serialize(result), indent=2))


if __name__ == '__main__':
    main()
