#!/usr/bin/env python3
"""Independent exact finite checks for proof.txt. Standard library only."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from random import Random
import json


@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    @staticmethod
    def of(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, other):
        o = self.of(other)
        return K(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.of(other)

    def __rsub__(self, other):
        return self.of(other) + -self

    def __mul__(self, other):
        o = self.of(other)
        return K(self.a*o.a + 2*self.b*o.b, self.a*o.b + self.b*o.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        o = self.of(other)
        norm = o.a*o.a - 2*o.b*o.b
        if not norm:
            raise ZeroDivisionError
        return self * K(o.a/norm, -o.b/norm)

    def sign(self):
        if not self.b:
            return (self.a > 0) - (self.a < 0)
        if not self.a:
            return (self.b > 0) - (self.b < 0)
        if self.a > 0 and self.b > 0:
            return 1
        if self.a < 0 and self.b < 0:
            return -1
        norm = self.a*self.a - 2*self.b*self.b
        assert norm
        return ((norm > 0) - (norm < 0)) * ((self.a > 0) - (self.a < 0))

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __le__(self, other):
        return (self - other).sign() <= 0

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def pair(self):
        return [str(self.a), str(self.b)]


ZERO, ONE, RHO = K(), K(1), K(0, 1)


def raw_step(q, a):
    # These are conditional minima, one for each real Bob terminal state.
    return tuple(min(a[0]+q[0][j], a[1]+q[1][j]) for j in (0, 1))


def raw_word(matrices, word, a=(ZERO, ZERO)):
    for e in word:
        a = raw_step(matrices[e], a)
    return a


def brute_bob(matrices, word):
    # Independent inner optimization over complete Bob walks, free at BOTH ends.
    return min(sum((matrices[e][states[t]][states[t+1]]
                    for t, e in enumerate(word)), ZERO)
               for states in product((0, 1), repeat=len(word)+1))


def data(q):
    a, b, c, d = q[0][0], q[0][1], q[1][0], q[1][1]
    alpha, beta = c-a, d-b
    lo, hi = min(alpha, beta), max(alpha, beta)
    if beta <= alpha:
        s, kappa = 1, a-d
    else:
        s, kappa = -1, c-b
    return lo, hi, s, kappa, min(a+d, b+c)/2


def normal_step(q, x):
    lo, hi, s, kappa, tau = data(q)
    p = max(lo, min(hi, x))
    return s*p+kappa, tau-abs(x-p)/2


def from_isometry(s, kappa, tau, lo=K(-2), hi=K(2)):
    if s == 1:
        return ((tau+kappa/2, tau-kappa/2-lo),
                (tau+kappa/2+hi, tau-kappa/2))
    return ((tau+kappa/2-lo, tau-kappa/2),
            (tau+kappa/2, tau-kappa/2+hi))


def switch(delta, tau, c):
    return ((tau+delta/2, tau+delta/2+c),
            (tau-delta/2+c, tau-delta/2))


def finite_orbit(matrices):
    seen, pending = {ZERO}, [ZERO]
    while pending:
        x = pending.pop()
        for q in matrices:
            y, _ = normal_step(q, x)
            if y not in seen:
                seen.add(y)
                pending.append(y)
        assert len(seen) < 2000, 'unexpectedly large orbit in finite example'
    return sorted(seen)


def run():
    stats = {}
    rnd = Random(260321449)
    entries = [K(-1), ZERO, ONE, RHO]
    pool = [((v[0], v[1]), (v[2], v[3])) for v in product(entries, repeat=4)]
    constant = from_isometry(1, ONE, ZERO, RHO, RHO)
    pairs = [tuple(rnd.sample(pool, 2)) for _ in range(24)]
    pairs += [(constant, from_isometry(1, RHO, ONE)),
              (from_isometry(-1, ZERO, ZERO), from_isometry(-1, RHO, ONE)),
              (from_isometry(1, RHO, ONE), from_isometry(-1, ONE, ZERO)),
              (from_isometry(1, ONE, ZERO), from_isometry(1, K(F(-1, 2)), ONE))]

    # Finite affine-cell checking of the symbolic normal form: on each tail
    # and each guard interval both raw minima and (1) are affine. Endpoints
    # plus an interior/tail point identify those affine formulas exactly.
    normal_checks = 0
    for q in pool + [constant]:
        lo, hi, _, _, _ = data(q)
        for x in [lo-1, lo, (lo+hi)/2, hi, hi+1]:
            a = raw_step(q, (x/2, -x/2))
            y, gain = normal_step(q, x)
            assert a[0]-a[1] == y
            assert (a[0]+a[1])/2 == gain
            normal_checks += 1
    stats['exact_normal_form_phase_checks'] = normal_checks
    stats['normal_form_matrices'] = len(pool)+1

    words, bob_walks = 0, 0
    for matrices in pairs:
        for n in range(1, 5):
            for word in product((0, 1), repeat=n):
                a = raw_word(matrices, word)
                assert min(a) == brute_bob(matrices, word)
                x, gain = ZERO, ZERO
                for e in word:
                    x, inc = normal_step(matrices[e], x)
                    gain += inc
                assert gain-abs(x)/2 == min(a)
                words += 1
                bob_walks += 2**(n+1)
    stats['matrix_pairs_with_literal_offline_checks'] = len(pairs)
    stats['alice_words_checked'] = words
    stats['bob_walks_enumerated_with_free_endpoints'] = bob_walks

    group_fixtures = {
        'one_constant': pairs[-4],
        'two_reflections': pairs[-3],
        'translation_and_reflection': pairs[-2],
        'commensurate_translations': pairs[-1],
    }
    stats['finite_group_reached_score_counts'] = {
        name: len(finite_orbit(matrices)) for name, matrices in group_fixtures.items()
    }

    c, h, lam = ONE+RHO, RHO-ONE, 2-RHO
    matrices = (switch(ONE, ONE, c), switch(-RHO, ZERO, c))
    assert h == ONE/(ONE+RHO)
    assert abs(h) < K(F(1, 2))
    affine_checks = 0
    for q in matrices:
        lo, hi, _, _, _ = data(q)
        cuts = sorted(set([-c, c, max(-c, min(c, lo)), max(-c, min(c, hi))]))
        for x in cuts:
            y, inc = normal_step(q, x)
            assert inc-lam <= h*(y-x)
            affine_checks += 1
    stats['example_all_phase_affine_upper_checks'] = affine_checks

    a, x, visited = (ZERO, ZERO), ZERO, {ZERO}
    rotation_steps = 512
    for n in range(1, rotation_steps+1):
        e = 0 if x < RHO else 1
        delta = ONE if e == 0 else -RHO
        y = x+delta
        assert ZERO <= y < c
        a = raw_step(matrices[e], a)
        assert a[0]-a[1] == y
        assert min(a) == n*lam-(K(F(1, 2))-h)*y
        assert n*lam-(K(F(1, 2))-h)*c <= min(a) <= n*lam
        assert y not in visited
        visited.add(y)
        x = y
    stats['physical_rotation_steps_checked'] = rotation_steps
    stats['physical_rotation_distinct_scores'] = len(visited)
    stats['infinite_score_example_value'] = lam.pair()

    strict_pairs = 0
    for n in range(1, 41):
        for p in range(n+1):
            q = n-p
            drift = p-q*RHO
            assert drift != ZERO
            periodic_upper = (p-abs(drift)/2)/n
            assert periodic_upper == lam+(h*drift-abs(drift)/2)/n
            assert periodic_upper < lam
            strict_pairs += 1
    stats['periodic_count_pairs_with_strict_gap'] = strict_pairs

    dominated = (switch(ONE, K(3), c), switch(-RHO, ZERO, c))
    baseline = 3*RHO/(ONE+RHO)
    actual = K(F(5, 2))
    assert baseline < actual
    for n in range(1, 41):
        assert min(raw_word(dominated, [0]*n)) == n*actual
    assert dominated[0][1][1] == actual
    assert dominated[1][1][1] <= actual
    stats['reset_dominated_value'] = actual.pair()
    stats['reset_dominated_baseline'] = baseline.pair()

    # A three-matrix/two-shift fixture demonstrates why forgetting rewards
    # would overstate the new theorem: the third linear equation fails.
    redundant_shift = (switch(ONE, ZERO, c), switch(-RHO, ZERO, c),
                       switch(ONE, ONE, c))
    for x in [-c, ZERO, c]:
        y0, gain0 = normal_step(redundant_shift[0], x)
        y1, gain1 = normal_step(redundant_shift[2], x)
        assert y0 == y1
        assert gain1-gain0 == ONE
    h0 = ZERO
    lam0 = ZERO
    assert h0*ONE+lam0 == ZERO
    assert h0*(-RHO)+lam0 == ZERO
    assert h0*ONE+lam0 != ONE
    stats['two_projective_maps_do_not_imply_two_reward_types'] = True
    stats['status'] = 'PASS'
    print(json.dumps(stats, indent=2, sort_keys=True))


if __name__ == '__main__':
    run()
