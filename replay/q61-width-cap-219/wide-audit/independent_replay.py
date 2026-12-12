"""Independent exact audit; standard library; no imports of author code.

Run: python3 -I -B independent_replay.py
Only this directory receives generated output. Tests supplement the proof audit.
"""
from fractions import Fraction as F
from functools import total_ordering
from itertools import product
from pathlib import Path
import hashlib
import json
import os
import subprocess


@total_ordering
class Q:
    __slots__ = ('r', 's')
    def __init__(self, r=0, s=0):
        if isinstance(r, Q):
            self.r, self.s = r.r, r.s
        else:
            self.r, self.s = F(r), F(s)
    def __add__(self, y):
        y = Q(y)
        return Q(self.r+y.r, self.s+y.s)
    __radd__ = __add__
    def __neg__(self):
        return Q(-self.r, -self.s)
    def __sub__(self, y):
        return self+-Q(y)
    def __rsub__(self, y):
        return Q(y)+-self
    def __mul__(self, y):
        y = Q(y)
        return Q(self.r*y.r+2*self.s*y.s, self.r*y.s+self.s*y.r)
    __rmul__ = __mul__
    def __truediv__(self, y):
        y = Q(y)
        d = y.r*y.r-2*y.s*y.s
        return self*Q(y.r/d, -y.s/d)
    def __eq__(self, y):
        y = Q(y)
        return self.r == y.r and self.s == y.s
    def __hash__(self):
        return hash((self.r, self.s))
    def __lt__(self, y):
        d = self-Q(y)
        if d.s == 0:
            return d.r < 0
        if d.r == 0 or d.r*d.s > 0:
            return d.s < 0
        # Opposite rational and radical signs: compare their exact squares.
        return (d.r*d.r < 2*d.s*d.s) if d.r > 0 else (d.r*d.r > 2*d.s*d.s)
    def __abs__(self):
        return -self if self < 0 else self
    def data(self):
        return [str(self.r), str(self.s)]


Z, S = Q(), Q(0, 1)
OUT = Path(__file__).resolve().parent
COUNTS = {}


def tick(name, n=1):
    COUNTS[name] = COUNTS.get(name, 0)+n


def physical(p, q, r, tp=Z, tn=Z, rho=Z):
    # All twelve finite entries, including the two Bob loops.
    return {
        'P': ((tp+p/2, tp+p/2+r), (tp-p/2+r, tp-p/2)),
        'N': ((tn-q/2, tn-q/2+r), (tn+q/2+r, tn+q/2)),
        'J': ((rho+r, rho), (rho, rho+r)),
    }


def raw(row, word, mats):
    for e in word:
        row = tuple(min(row[i]+mats[e][i][j] for i in range(2)
                        if row[i] is not None) for j in range(2))
    return row


def execute(x, word, pars):
    p, q, r, tp, tn, rho = pars
    mats = physical(*pars)
    row = (x/2, -x/2)
    debit = Z
    cuts = []
    signed = []
    for e in word:
        nxt = raw(row, e, mats)
        y = nxt[0]-nxt[1]
        shift = p if e == 'P' else -q if e == 'N' else Z
        over = Z if e == 'J' else x+shift-y
        reward = tp if e == 'P' else tn if e == 'N' else rho
        gain = (nxt[0]+nxt[1]-row[0]-row[1])/2
        assert gain == reward-abs(over)/2
        assert y == (-x if e == 'J' else min(r, max(-r, x+shift)))
        if over != 0:
            cuts.append(e)
            signed.append(over)
        debit += abs(over)
        row, x = nxt, y
        tick('literal_matrix_steps')
    return x, (row[0]+row[1])/2, debit, cuts, signed


def displacement(word, p, q):
    u = [Z]
    for e in word:
        u.append(u[-1]+(p if e == 'P' else -q))
    return u


def greedy(a, b, p, q, r):
    d = a*p-b*q
    w = 2*r
    start = -r if d >= 0 else -r-d if d >= -w else r
    x, letters = start, []
    while a and b:
        if x+p <= r:
            x += p
            a -= 1
            letters.append('P')
        else:
            assert x-q >= -r
            x -= q
            b -= 1
            letters.append('N')
    letters.extend('P'*a+'N'*b)
    return start, ''.join(letters)


def access(word, pars):
    p, q, r, *_ = pars
    sums = displacement(word, p, q)
    lo, hi = -r-min(sums), r-max(sums)
    assert lo <= hi
    x, prefix = Z, ''
    if lo == hi:
        a = lo
        j = next(i for i, u in enumerate(sums) if abs(a+u) == r)
        y = a+sums[j]
        e = 'P' if -y == r else 'N'
        # Explicitly include a true clip, even if earlier contact was exact.
        while True:
            x, _, _, cuts, _ = execute(x, e, pars)
            prefix += e
            if cuts:
                break
        assert x == -y
        tail = word[:j][::-1]+'J'
        x, _, _, cuts, _ = execute(x, tail, pars)
        assert not cuts and x == a
        prefix += tail
        tick('singleton_accesses')
    else:
        lower = min(r-p-q, max(-r, (lo+hi-p-q)/2))
        while x < lower or x >= lower+p+q:
            e = 'P' if x < lower else 'N'
            x, _, _, cuts, _ = execute(x, e, pars)
            assert not cuts
            prefix += e
        while not lo <= x <= hi:
            e = 'P' if x < lower+q else 'N'
            x, _, _, cuts, _ = execute(x, e, pars)
            assert not cuts
            prefix += e
            assert len(prefix) < 100000
        tick('positive_interval_accesses')
    assert execute(Z, prefix, pars)[0] == x
    return x, prefix


def count_block_checks():
    # Every affine starting-phase cell is covered: before the first clip the
    # phase is x+partial_sum; afterwards it no longer depends on initial x.
    for p, q in [(S, Q(1)), (Q(1), S)]:
        for w in [p+q, Q(F(5, 2)), 2*max(p, q), Q(5)]:
            r, best = w/2, {}
            pars = p, q, r, Z, Z, Z
            for k in range(6):
                for letters in product('PN', repeat=k):
                    word = ''.join(letters)
                    sums = displacement(word, p, q)
                    points = sorted({-r, r} | {v for s in sums for v in [-r-s, r-s]
                                               if -r <= v <= r})
                    samples = points+[(x+y)/2 for x, y in zip(points, points[1:])]
                    a, b = word.count('P'), word.count('N')
                    bound = max(Z, abs(a*p-b*q)-w)
                    for x in samples:
                        y, g, debit, _, signed = execute(x, word, pars)
                        assert debit >= bound and g == -debit/2
                        assert sum(signed, Z) == a*p-b*q-(y-x)
                        best[a, b] = min(best.get((a, b), debit), debit)
                        tick('word_phase_checks')
            for (a, b), debit in best.items():
                assert debit == max(Z, abs(a*p-b*q)-w)
                tick('all_order_count_optima')
            for k in range(11):
                for a in range(k+1):
                    b, d = k-a, a*p-(k-a)*q
                    x, word = greedy(a, b, p, q, r)
                    y, _, debit, _, signed = execute(x, word, pars)
                    assert debit == max(Z, abs(d)-w)
                    if abs(d) <= w:
                        x, prefix = access(word, pars)
                        period = word+'J'+word[::-1]+'J'
                        y, gain, _, cuts, _ = execute(x, period, pars)
                        assert y == x and not cuts and gain == 0
                    else:
                        assert x == (-r if d > 0 else r)
                        assert y == -x and all(z*d > 0 for z in signed)
                        e = 'N' if d > 0 else 'P'
                        z = Z
                        while z != x:
                            z, *_ = execute(z, e, pars)
                        y, *_ = execute(x, word+'J', pars)
                        assert y == x
                    tick('greedy_count_and_physical_return_checks')
            # An actual word with strict clips on BOTH sides, not just the
            # optimized one-sign clip pattern.
            _, _, _, cuts, signed = execute(Z, 'PPPPPPNNNNNN', pars)
            assert 'P' in cuts and 'N' in cuts
            assert any(z > 0 for z in signed) and any(z < 0 for z in signed)
    # Non-endpoint singleton starts; the endpoint prefix is nonempty.
    for p, q, word in [(S, Q(1), 'NPP'), (Q(1), S, 'PNN')]:
        r = max(p, q)
        pars = p, q, r, Q(F(2, 3)), Q(F(-4, 5)), Q(F(1, 7))
        a, prefix = access(word, pars)
        assert abs(a) < r and a != 0
        period = word+'J'+word[::-1]+'J'
        y, g, debit, cuts, _ = execute(a, period, pars)
        assert y == a and debit == 0 and not cuts
        assert g == 2*(word.count('P')*pars[3]+word.count('N')*pars[4]+pars[5])
        tick('nonendpoint_singleton_fixtures')


def parameters(p, q, r, h, lam, rho):
    return p, q, r, lam+h*p, lam-h*q, rho


def optimizer(pars):
    p, q, r, tp, tn, rho = pars
    lam = (q*tp+p*tn)/(p+q)
    h = (tp-tn)/(p+q)
    mu = max(lam, tp-p/2, tn-q/2)
    m = rho-mu+(abs(h)*2*r if abs(h) <= Q(F(1, 2)) else r)
    def excess(a, b):
        d, k = a*p-b*q, a+b
        f = k*(lam-mu)+h*d-max(Z, abs(d)-2*r)/2+rho-mu
        assert f <= m
        return f/(k+1)
    if m <= 0:
        for k in range(16):
            for a in range(k+1):
                assert excess(a, k-a) <= 0
        return mu, None, m, 0
    k, witness = 0, None
    while witness is None:
        for a in range(k+1):
            e = excess(a, k-a)
            if e > 0:
                witness = a, k-a, e
                break
        k += 1
        assert k < 100000
    best, pair = witness[2], witness[:2]
    k, evaluated = 0, 0
    while Q(k+1)*witness[2] <= m:
        for a in range(k+1):
            v = excess(a, k-a)
            if v > best:
                best, pair = v, (a, k-a)
            evaluated += 1
        k += 1
    # Exact proof of excluding EVERY longer count: F<=M and k+1>M/m0.
    assert Q(k+1)*witness[2] > m and best >= witness[2]
    for length in range(k, k+8):
        for a in range(length+1):
            assert excess(a, length-a) < witness[2]
    tick('finite_optimizer_candidates', evaluated)
    return mu+best, pair, m, k


def reward_checks():
    summaries = []
    for p, q in [(S, Q(1)), (Q(1), S)]:
        for w in [p+q, Q(F(5, 2)), 2*max(p, q)]:
            r, lam = w/2, Q(F(-2, 7), F(1, 9))
            for h in map(Q, [F(-1), F(-3, 4), F(-1, 2), F(-1, 4), F(0),
                             F(1, 4), F(1, 2), F(3, 4), F(1)]):
                mu = max(lam, lam+(h-Q(F(1, 2)))*p,
                         lam+(-h-Q(F(1, 2)))*q)
                cap = mu-(abs(h)*w if abs(h) <= Q(F(1, 2)) else r)
                for rho in [cap-Q(F(1, 3)), cap, cap+Q(F(1, 3))]:
                    pars = parameters(p, q, r, h, lam, rho)
                    value, pair, m, cutoff = optimizer(pars)
                    assert (value > mu) == (m > 0)
                    if pair is not None:
                        a, b = pair
                        d = a*p-b*q
                        x, word = greedy(a, b, p, q, r)
                        if abs(d) <= w:
                            x, prefix = access(word, pars)
                            period = word+'J'+word[::-1]+'J'
                        else:
                            period = word+'J'
                        y, gain, debit, _, _ = execute(x, period, pars)
                        assert y == x and gain == len(period)*value
                    if h > Q(F(1, 2)) or h < -Q(F(1, 2)):
                        k = 0
                        while k*(p if h > 0 else q) < w:
                            k += 1
                        a, b = (k, 0) if h > 0 else (0, k)
                        d = a*p-b*q
                        f = k*(lam-mu)+h*d-max(Z, abs(d)-w)/2+rho-mu
                        assert f == m
                    tick('arbitrary_reward_regimes')
                    summaries.append({'p': p.data(), 'q': q.data(), 'W': w.data(),
                                      'h': h.data(), 'rho': rho.data(),
                                      'value': value.data(), 'count_pair': pair,
                                      'M': m.data(), 'first_excluded_k': cutoff})
    return summaries


def offline_start_checks():
    pars = parameters(S, Q(1), Q(F(5, 4)), Q(F(3, 4)), Q(F(-2, 7)), Q(F(2, 5)))
    mats = physical(*pars)
    bound = pars[2]+max(pars[:2])
    for n in range(1, 5):
        for word in map(''.join, product('PNJ', repeat=n)):
            row = raw((Z, Z), word, mats)
            x, gain, *_ = execute(Z, word, pars)
            assert min(row) == gain-abs(x)/2
            for start in [None, 0, 1]:
                costs = []
                for bob in product(range(2), repeat=n+1):
                    if start is None or bob[0] == start:
                        costs.append(sum((mats[e][bob[i]][bob[i+1]]
                                          for i, e in enumerate(word)), Z))
                init = (Z, Z) if start is None else (Z, None) if start == 0 else (None, Z)
                actual = min(raw(init, word, mats))
                assert actual == min(costs)
                assert min(row) <= actual <= min(row)+bound
                tick('offline_word_start_checks')
                tick('complete_bob_walks', len(costs))


def fixture():
    p, q, r, h = S, Q(1), Q(F(5, 4)), Q(F(9, 20))
    pars = parameters(p, q, r, h, Z, Z)
    full, pair, _, _ = optimizer(pars)
    uncut = Q(0, F(9, 40))
    assert full == Q(F(5, 12), F(-1, 30)) and pair == (2, 0)
    assert full > uncut > Q(F(9, 32))
    # The uniform numerator 9/8 bounds every k>=3 term by 9/32.
    assert abs(h)*2*r/4 == Q(F(9, 32))
    for k in range(3):
        for a in range(k+1):
            d = a*p-(k-a)*q
            rate = (h*d-max(Z, abs(d)-2*r)/2)/(k+1)
            assert rate <= full
            if abs(d) <= 2*r:
                assert rate <= uncut
    head = raw((Z, Z), 'NN', physical(*pars))
    assert head[0]-head[1] == -r
    for period, value, clips in [('PPJ', full, 1), ('PJPJ', uncut, 0)]:
        y, gain, debit, cuts, _ = execute(-r, period, pars)
        assert y == -r and gain == len(period)*value and len(cuts) == clips
        if clips:
            assert debit == 2*S-Q(F(5, 2)) > 0
        for repeats in [1, 2, 7]:
            tail = raw(head, period*repeats, physical(*pars))
            assert all(tail[j]-head[j] == repeats*len(period)*value for j in range(2))
    return {'full': full.data(), 'eventually_uncut': uncut.data(),
            'strict_gap': (full-uncut).data(), 'full_period': 'PPJ',
            'uncut_period': 'PJPJ', 'strict_clip_per_full_period': 1,
            'full_period_overshoot': (2*S-Q(F(5, 2))).data()}


def source_checks():
    receipt = json.loads((OUT.parent/'q61-three-next/source-receipt.json').read_text())
    root, pin = Path(receipt['read_only_checkout']), receipt['pin']
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=root, env=env,
                                   text=True).strip() == pin
    sources = []
    for v in receipt['volumes']:
        data = subprocess.check_output(['git', 'show', pin+':'+v['path']], cwd=root, env=env)
        assert data == (root/v['path']).read_bytes()
        assert hashlib.sha256(data).hexdigest() == v['sha256']
        sources.append({'path': v['path'], 'sha256': v['sha256']})
    inputs = {}
    for rel in ['q61-wide-one-vertex-exact-value.txt', 'q61-wide-exact-replay.py',
                'q61-three-next/proof.txt', 'q61-three-next/replay.py']:
        inputs[rel] = hashlib.sha256((OUT.parent/rel).read_bytes()).hexdigest()
    return {'pin': pin, 'sources': sources, 'inputs': inputs}


def main():
    sources = source_checks()
    author = subprocess.run(['python3', '-I', '-B', str(OUT.parent/'q61-wide-exact-replay.py')],
                            text=True, capture_output=True, check=True)
    (OUT/'author-replay.stdout.txt').write_text(author.stdout)
    assert not author.stderr
    count_block_checks()
    rewards = reward_checks()
    offline_start_checks()
    result = {'status': 'pass', 'arithmetic': 'exact Q(sqrt(2)); no float decisions',
              'counts': COUNTS, 'fixture': fixture(), 'source_verification': sources,
              'reward_regimes': rewards,
              'limits': 'Finite tests supplement, and do not replace, universal proof audit.'}
    (OUT/'independent-replay-output.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k: result[k] for k in ['status', 'arithmetic', 'counts', 'fixture']}, indent=2))


if __name__ == '__main__':
    main()
