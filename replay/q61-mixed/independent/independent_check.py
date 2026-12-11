#!/usr/bin/env python3
"""Exact original-matrix audit; standard library; writes only beside this file.

No supplied checker is imported.  The matrices below are expanded separately
from (206.1).  Assertions must be enabled.  Run python3 -B independent_check.py.
"""
from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from itertools import product
from pathlib import Path
import hashlib
import json


@total_ordering
@dataclass(frozen=True)
class Q2:
    p: Fraction = Fraction(0)
    q: Fraction = Fraction(0)

    def __post_init__(self):
        object.__setattr__(self, 'p', Fraction(self.p))
        object.__setattr__(self, 'q', Fraction(self.q))

    def __add__(self, other):
        z = coerce(other)
        return Q2(self.p + z.p, self.q + z.q)

    __radd__ = __add__

    def __neg__(self):
        return Q2(-self.p, -self.q)

    def __sub__(self, other):
        return self + -coerce(other)

    def __rsub__(self, other):
        return coerce(other) + -self

    def __mul__(self, other):
        z = coerce(other)
        return Q2(self.p*z.p + 2*self.q*z.q, self.p*z.q + self.q*z.p)

    __rmul__ = __mul__

    def __truediv__(self, other):
        z = coerce(other)
        norm = z.p*z.p - 2*z.q*z.q
        if not norm:
            raise ZeroDivisionError
        return self * Q2(z.p/norm, -z.q/norm)

    def __eq__(self, other):
        if not isinstance(other, (Q2, int, Fraction)):
            return NotImplemented
        z = coerce(other)
        return self.p == z.p and self.q == z.q

    def __lt__(self, other):
        z = self - coerce(other)
        if z.q == 0:
            return z.p < 0
        if z.p >= 0:
            return z.q < 0 and z.p*z.p < 2*z.q*z.q
        return z.q <= 0 or z.p*z.p > 2*z.q*z.q

    def __hash__(self):
        return hash(self.p) if self.q == 0 else hash((self.p, self.q))

    def __str__(self):
        return str(self.p) if self.q == 0 else f'{self.p} + ({self.q})*sqrt(2)'


def coerce(x):
    return x if isinstance(x, Q2) else Q2(x)


ZERO, ONE = Q2(), Q2(1)
TX, RX, TY = Q2(0, Fraction(1, 2)), Q2(0, Fraction(1, 4)), Q2(0, Fraction(1, 3))
D = TX - RX
R = tuple(tuple(Q2(v) for v in row) for row in ((0, 1, 1), (0, 0, 1), (0, 1, 0)))
L = tuple((Q2(-1),)*3 for _ in range(3))
STARTS = [(a, (ZERO,)*3) for a in 'AB'] + [
    (a, tuple(ZERO if j == i else None for j in range(3)))
    for a in 'AB' for i in range(3)]


def matrix(t, r, axis, minus=False, prep=False):
    q = ONE-t
    if minus:
        m = ((q/3, ONE-2*q/3, ONE+q/3),
             (-2*q/3, -2*q/3, ONE+q/3),
             (q/3, (ONE if prep else -r)-2*q/3, q/3))
    else:
        m = ((-t/3, ONE-t/3, ONE-t/3),
             (-t/3, 2*t/3, ONE-t/3),
             (-t/3, (ONE if prep else -r)+2*t/3, -t/3))
    perm = (0, 1, 2) if axis == 'X' else (0, 2, 1)
    return tuple(tuple(m[perm[i]][perm[j]] - (10 if prep else 0)
                       for j in range(3)) for i in range(3))


def game(a, ty=TY):
    e = {'R': R, 'L': L, 'UI': tuple(tuple(x-10 for x in row) for row in R)}
    for axis, t, r in [('X', TX, RX), ('Y', ty, ty+a)]:
        for minus, sign in enumerate('+-'):
            e[axis+sign] = matrix(t, r, axis, bool(minus))
            e['U'+axis+sign] = matrix(t, r, axis, bool(minus), True)
    assert len(e) == 11
    return e


def advance(row, m):
    return tuple(min(x+m[i][j] for i, x in enumerate(row) if x is not None)
                 for j in range(3))


def multiply(a, b):
    return tuple(tuple(min(a[i][k]+b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def minimum(s):
    return min(x for x in s if x is not None)


def normalize(s):
    g = minimum(s)
    return tuple(None if v is None else v-g for v in s), g


def run(e, s, word):
    for a in word:
        s = advance(s, e[a])
    return s


def choices(alice, original=False):
    if alice == 'B':
        return ('R',)
    core = ('L', 'X+', 'X-', 'Y+', 'Y-')
    return core + ('UX+', 'UX-', 'UY+', 'UY-', 'UI') if original else core


def destination(a):
    return 'A' if a in ('R', 'L') else 'B'


def check_formula(t, r, axis):
    q, d, a = ONE-t, t-r, r-t
    candidates = {ZERO, ONE, t, q, r, q+r, d, a, ONE-a,
                  Q2(Fraction(1, 3)), Q2(Fraction(2, 3))}
    candidates = [x for x in candidates if ZERO <= x <= ONE]
    points = set(product(candidates, repeat=2))
    for y in candidates:
        if ZERO <= y-r <= ONE:
            points.add((y-r, y))
        if ZERO <= y-r-t+ONE <= ONE:
            points.add((y-r-t+ONE, y))
    if ZERO <= q+r <= ONE:
        points.update((x, q+r) for x in candidates)
    strict, tied, n = 0, 0, 0
    for x, y in points:
        s = (ZERO, x, y) if axis == 'X' else (ZERO, y, x)
        for minus, sign in enumerate('+-'):
            raw = advance(s, matrix(t, r, axis, bool(minus)))
            returned = advance(raw, R)
            if minus:
                u = min(x, y-r)
                beta = max(ZERO, q-u)
                gain = q/3-beta
                xx, yy = max(ZERO, u-q), min(ONE, y+beta)
            else:
                z = min(x+t, ONE, y+t-r)
                alpha = max(ZERO, -z)
                gain = -t/3-alpha
                xx, yy = max(ZERO, z), min(ONE, y+alpha)
            expected = (gain, gain+xx, gain+yy) if axis == 'X' else (gain, gain+yy, gain+xx)
            assert returned == expected
            assert minimum(raw) == minimum(returned) == gain
            if ZERO < r < t:
                before_mean = (x+y)/3
                after_mean = gain+(xx+yy)/3
                loss = before_mean-after_mean
                uncut = x <= y-r and (x >= q if minus else x <= q)
                assert loss >= ZERO and (loss == ZERO) == uncut
                if not uncut:
                    assert xx in (ZERO, ONE, yy+d, yy+d-ONE)
                    strict += 1
                if x == q or x == y-r:
                    tied += 1
            if a >= ONE:
                assert (xx, yy) == (ZERO, ONE)
            if a >= ZERO and minus:
                assert (xx, yy) == (ZERO, ONE)
            if a >= ZERO and not minus:
                assert yy == max(y, min(ONE, a))
                assert xx == max(ZERO, min(x+t, y-a))
            n += 1
    return {'formula_checks': n, 'strict_low_cuts': strict, 'low_guard_contacts': tied}


def check_preparations(e):
    assert multiply(R, R) == R
    n = 0
    for a in ('UX+', 'UX-', 'UY+', 'UY-', 'UI'):
        pair = multiply(e[a], R)
        for i, j in product(range(3), repeat=2):
            assert e[a][i][j] <= -ONE
            assert pair[i][j] <= -2*ONE
            n += 2
    return n


def literal_horizons(e, start, original, bound):
    frontier = [start]
    values = [ZERO]
    for _ in range(bound):
        frontier = [(destination(a), advance(s, e[a]))
                    for alice, s in frontier for a in choices(alice, original)]
        values.append(max(minimum(s) for _, s in frontier))
    return values


def closure(e):
    states, ids, arcs = [], {}, []

    def insert(state):
        if state not in ids:
            ids[state] = len(states)
            states.append(state)
        return ids[state]

    roots = [insert(s) for s in STARTS]
    pos = 0
    while pos < len(states):
        assert len(states) < 20000, 'Diagnostic cap; not a finiteness theorem'
        alice, s = states[pos]
        for a in choices(alice):
            out, weight = normalize(advance(s, e[a]))
            if a == 'R':
                assert weight == ZERO and out[0] == ZERO and all(ZERO <= x <= ONE for x in out)
            arcs.append((pos, insert((destination(a), out)), weight, a))
        pos += 1
    return states, arcs, roots


def graph_horizons(arcs, root, n):
    frontier, values = {root: ZERO}, [ZERO]
    for _ in range(n):
        nxt = {}
        for u, v, w, _ in arcs:
            if u in frontier:
                new = frontier[u]+w
                if v not in nxt or new > nxt[v]:
                    nxt[v] = new
        frontier = nxt
        values.append(max(nxt.values()))
    return values


def cycle_certificate(states, arcs):
    n = len(states)
    # A zero-cost super-source reaches all states; no floating point occurs.
    dp = [[ZERO]*n]
    for _ in range(n):
        nxt = [None]*n
        for u, v, w, _ in arcs:
            if dp[-1][u] is not None:
                z = dp[-1][u]+w
                if nxt[v] is None or z > nxt[v]:
                    nxt[v] = z
        dp.append(nxt)
    lam = max(min((dp[n][v]-dp[k][v])/(n-k)
                  for k in range(n) if dp[k][v] is not None)
              for v in range(n) if dp[n][v] is not None)
    potential = [ZERO]*n
    for _ in range(n-1):
        nxt = potential.copy()
        for u, v, w, _ in arcs:
            nxt[v] = max(nxt[v], potential[u]+w-lam)
        if nxt == potential:
            break
        potential = nxt
    assert all(w-lam+potential[u] <= potential[v] for u, v, w, _ in arcs)
    tight = [[] for _ in states]
    for edge in arcs:
        u, v, w, _ = edge
        if w-lam+potential[u] == potential[v]:
            tight[u].append(edge)
    # Every vertex has nonnegative slack, and a tight cycle supplies equality.
    active, done, trail, index = set(), set(), [], {}

    def visit(u):
        active.add(u)
        index[u] = len(trail)
        for edge in tight[u]:
            v = edge[1]
            if v in active:
                return trail[index[v]:]+[edge]
            if v not in done:
                trail.append(edge)
                result = visit(v)
                if result:
                    return result
                trail.pop()
        active.remove(u)
        done.add(u)
        return None

    cycle = None
    for u in range(n):
        if u not in done:
            cycle = visit(u)
            if cycle:
                break
    assert cycle and sum((edge[2] for edge in cycle), ZERO) == lam*len(cycle)
    return lam, potential, cycle


def finite_fixture(a, ty=TY):
    e = game(a, ty)
    states, arcs, roots = closure(e)
    horizons = []
    for start, root in zip(STARTS, roots):
        g = graph_horizons(arcs, root, 4)
        assert g == literal_horizons(e, start, False, 4)
        assert g == literal_horizons(e, start, True, 4)
        horizons.append(g)
    lam, potential, cycle = cycle_certificate(states, arcs)
    if a >= ONE and ty == TY:
        assert lam == Q2(Fraction(1, 9), Fraction(-1, 12))
    print(f'FINITE a_Y={a}, theta_Y={ty}: {len(states)} states, {len(arcs)} physical arcs; V={lam}', flush=True)
    print('  tight cycle:', ' '.join(edge[3] for edge in cycle), flush=True)
    return {'a_Y': a, 'theta_Y': ty, 'states': states, 'arcs': arcs, 'roots': roots,
            'value': lam, 'potential': potential, 'tight_cycle': cycle,
            'all_eight_start_horizons_0_to_4': horizons,
            'preparation_entry_checks': check_preparations(e)}


def seam_fixture(ty=TY):
    e = game(ZERO, ty)
    assert D <= ty < ONE
    for x in (ZERO, ONE-D, ONE):
        if x <= ONE-D:
            out = run(e, (ZERO, x, x), ('X+', 'R', 'Y+', 'R'))
            gain = -(TX+ty)/3
            assert out == (gain, gain+x+D, gain+x+D)
        if x >= ONE-D:
            out = run(e, (ZERO, x, x), ('X-', 'R', 'Y+', 'R'))
            gain = (ONE-TX-ty)/3
            assert out == (gain, gain+x+D-ONE, gain+x+D-ONE)
    s, x, wraps = (ZERO,)*3, ZERO, 0
    suffixes = set()
    for k in range(1, 257):
        minus = x >= ONE-D
        s = run(e, s, ('X-' if minus else 'X+', 'R', 'Y+', 'R'))
        x += D-(ONE if minus else ZERO)
        wraps += int(minus)
        gain = -k*(TX+ty)/3+Q2(wraps)/3
        assert s == (gain, gain+x, gain+x)
        assert ZERO <= k*D-wraps < ONE
        if ZERO < x < ONE-D:
            suffix = minimum(run(e, (ZERO, x, x), ('X-', 'R')))
            assert suffix == (ONE-TX)/3-(ONE-D-x)
            suffixes.add(suffix)
    eigen = (ZERO, D, ONE)
    period = ('X-', 'R', 'X+', 'R', 'X-', 'R')
    pure_value = Q2(Fraction(1, 9), Fraction(-1, 12))
    assert run(e, eigen, period) == tuple(v+6*pure_value for v in eigen)
    witness_rate = -(RX+ty)/12
    assert pure_value > witness_rate
    print(f'SEAM theta_Y={ty}: 256 macros, {len(suffixes)} distinct suffix scores; ties PASS', flush=True)
    return {'theta_Y': ty, 'macros': 256, 'distinct_suffix_scores': len(suffixes),
            'macro_rate': witness_rate, 'strictly_better_X_eigenperiod_rate': pure_value,
            'last_raw_row': s, 'last_phase': x, 'wraps': wraps}


def extension_contacts(a, ty=TY):
    assert D <= a <= ONE
    e = game(a, ty)
    for z in (a, (a+ONE)/2, ONE):
        phase = (ZERO, z, z-a)
        plus = run(e, phase, ('X+', 'R'))
        pnorm, _ = normalize(plus)
        assert pnorm == (ZERO, z-a+D, z-a)
        out, _ = normalize(run(e, phase, ('X+', 'R', 'Y+', 'R')))
        znew = max(z-a+D, a)
        assert out == (ZERO, znew, znew-a)
        minus, _ = normalize(run(e, phase, ('X-', 'R')))
        assert minus == (ZERO, ZERO, ONE-D)
    print(f'EXTENSION a_Y={a}, theta_Y={ty}: decrement/floor and minus-reset contacts PASS', flush=True)


def offline_paths():
    e = game(D)
    checked = 0
    for labels in product(('X+', 'X-', 'Y+', 'Y-'), repeat=2):
        word = (labels[0], 'R', labels[1], 'R')
        for bob in (None, 0, 1, 2):
            start = (ZERO,)*3 if bob is None else tuple(ZERO if j == bob else None for j in range(3))
            brute = min(sum((e[label][p[k]][p[k+1]] for k, label in enumerate(word)), ZERO)
                        for p in product(range(3), repeat=5) if bob is None or p[0] == bob)
            assert minimum(run(e, start, word)) == brute
            checked += 1
    print(f'OFFLINE: {checked} comparisons with exhaustive whole Bob paths PASS', flush=True)
    return checked


def preparation_grid():
    # This tests original reachable rows even in the finite-OPTIMUM regime.
    e, k, grid, witnessed = game(ONE), 6, [], set()
    for nx, ny in product(range(k+1), repeat=2):
        s = advance((ZERO,)*3, L)
        phase_values = []
        for axis, t, count, coordinate in [('X', TX, nx, 1), ('Y', TY, ny, 2)]:
            for _ in range(count):
                phase, _ = normalize(s)
                sign = '-' if phase[coordinate] >= ONE-t else '+'
                s = run(e, s, ('U'+axis+sign, 'R'))
            for _ in range(k-count):
                s = run(e, s, ('UI', 'R'))
            phase, _ = normalize(s)
            phase_values.append(phase[coordinate])
        x, y = phase_values
        assert ZERO <= nx*TX-x < nx+1 and (nx*TX-x).q == 0 and (nx*TX-x).p.denominator == 1
        assert ZERO <= ny*TY-y < ny+1 and (ny*TY-y).q == 0 and (ny*TY-y).p.denominator == 1
        expected = (Q2(-1-20*k)-(x+y)/3,
                    Q2(-1-20*k)+(2*x-y)/3,
                    Q2(-1-20*k)+(2*y-x)/3)
        assert s == expected
        phase, _ = normalize(s)
        assert phase == (ZERO, x, y)
        suffix = minimum(run(e, phase, ('Y+', 'R')))
        assert suffix == x-ONE-TY/3
        witnessed.add(suffix)
        grid.append({'nx': nx, 'ny': ny, 'phase': phase, 'raw_row': s})
    assert len({tuple(row['phase']) for row in grid}) == (k+1)**2
    assert len(witnessed) == k+1
    print(f'PREPARATIONS: {(k+1)**2} distinct physical square-grid rows at horizon {1+4*k}; high-Y suffix distinguishes X phases PASS', flush=True)
    return {'k': k, 'physical_horizon': 1+4*k, 'grid': grid,
            'distinct_high_Y_suffix_scores': len(witnessed)}


def encode(x):
    if isinstance(x, Q2):
        return {'rational': str(x.p), 'sqrt2': str(x.q)}
    raise TypeError(type(x).__name__)


def main():
    assert __debug__, 'Assertions are required'
    print('Independent exact audit; Theory 09c8d757e653656ade1402a163469f97f895b2de', flush=True)
    results = {'theory_pin': '09c8d757e653656ade1402a163469f97f895b2de',
               'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    formulas = []
    for a in (ZERO, D, D+Q2(Fraction(1, 12)), ONE, Q2(Fraction(4, 3))):
        for axis, t, r in [('X', TX, RX), ('Y', TY, TY+a)]:
            formulas.append({'a_Y': a, 'axis': axis, **check_formula(t, r, axis)})
    results['formulas'] = formulas
    print('FORMULAS:', sum(v['formula_checks'] for v in formulas), 'exact physical pair checks PASS', flush=True)
    results['seams'] = [seam_fixture(), seam_fixture(D)]
    for a in (D, D+Q2(Fraction(1, 12)), ONE):
        extension_contacts(a)
    results['finite_fixtures'] = [finite_fixture(a) for a in
                                  (D, D+Q2(Fraction(1, 12)), ONE, Q2(Fraction(4, 3)))]
    small_ty = Q2(0, Fraction(1, 10))
    extension_contacts(D, small_ty)
    results['finite_fixtures'].append(finite_fixture(D, small_ty))
    results['offline_word_start_comparisons'] = offline_paths()
    results['original_preparation_grid'] = preparation_grid()
    results['literal_matrices_at_a_Y_equals_D'] = game(D)
    output = Path(__file__).resolve().parent/'independent-results.json'
    output.write_text(json.dumps(results, default=encode, indent=2)+'\n')
    print('PASS. Exact states, weights, potentials, tight cycles and horizon scores saved in', output.name, flush=True)


if __name__ == '__main__':
    main()
