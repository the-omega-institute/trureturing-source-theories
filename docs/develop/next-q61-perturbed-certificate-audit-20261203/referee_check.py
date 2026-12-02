"""Independent, standard-library referee of the pinned physical Q6.1 fixture.

Does not import the author's arithmetic, graph builder, or verifier.
Runs no Lean, git mutation, remote call, or external solver.
"""
from fractions import Fraction as F
from functools import total_ordering
from collections import deque, Counter
from itertools import product
from pathlib import Path
import hashlib
import json

SOURCE = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/next-q61-perturbed-exact-anchor-20261203')


@total_ordering
class K:
    __slots__ = ('p', 'q')

    def __init__(self, p=0, q=0):
        if isinstance(p, K):
            self.p, self.q = p.p, p.q
        else:
            self.p, self.q = F(p), F(q)

    def __add__(self, y):
        y = K(y)
        return K(self.p+y.p, self.q+y.q)
    __radd__ = __add__

    def __neg__(self):
        return K(-self.p, -self.q)

    def __sub__(self, y):
        return self+-K(y)

    def __rsub__(self, y):
        return K(y)+-self

    def __mul__(self, y):
        y = K(y)
        return K(self.p*y.p+2*self.q*y.q, self.p*y.q+self.q*y.p)
    __rmul__ = __mul__

    def __truediv__(self, y):
        y = K(y)
        norm = y.p*y.p-2*y.q*y.q
        assert norm != 0
        return self*K(y.p/norm, -y.q/norm)

    def sign(self):
        if not self.q:
            return (self.p > 0)-(self.p < 0)
        # Compare sqrt(2) with the rational cutoff -p/q.
        cutoff = -self.p/self.q
        root_sign = 1 if cutoff <= 0 else ((2 > cutoff*cutoff)-(2 < cutoff*cutoff))
        return root_sign if self.q > 0 else -root_sign

    def __eq__(self, y):
        y = K(y)
        return (self.p, self.q) == (y.p, y.q)

    def __lt__(self, y):
        return (self-y).sign() < 0

    def __hash__(self):
        return hash((self.p, self.q))

    def __abs__(self):
        return -self if self < 0 else self

    def pair(self):
        return [str(self.p), str(self.q)]


def decode(pair):
    return K(*pair)


t = K(0, 1)
a, b, L, h = t-1, 1-t/2, t/2, t/4
half, e0 = K(F(1, 2)), K(F(1, 20))
lam, cm, cp = (t-1)/8, half-h, half+h
rho, value = (29*t-41)/96, (29-17*t)/96
offset = {'A': K(), 'B': K(F(1, 7)), 'C': K(F(-1, 11))}
word = {'P': ('p1', 'p2'), 'Q': ('q1', 'q2'), 'r': ('r',)}
period = 'QQPQPQQPQPQP'


def physical_input(epsilon):
    # Gains simplified independently from the supplied affine presentation.
    return {
        'p1': ('A', 'B', a, (29-7*t)/56, K(), K(1)),
        'p2': ('B', 'A', K(), (-15+7*t)/56, a+epsilon, L),
        'q1': ('A', 'C', -b, (3-11*t)/88, K(), K(1)),
        'q2': ('C', 'A', K(), (-3+11*t)/88, K(), a),
        'r': ('A', 'A', K(), (t-9)/8, K(), K())}


def matrix(edge):
    src, dst, d, g, lo, hi = edge
    return ((g+d/2, g+d/2+half-lo),
            (g-d/2+hi-half, g-d/2))


def column_min(v, edge):
    mat = matrix(edge)
    return tuple(min(v[0]+mat[0][j], v[1]+mat[1][j]) for j in (0, 1))


def execute(vertex, v, labels, epsilon=e0):
    data = physical_input(epsilon)
    for label in labels:
        assert data[label][0] == vertex
        v = column_min(v, data[label])
        vertex = data[label][1]
    return vertex, v


def phase_step(state, label, epsilon=e0):
    vertex, x = state
    edge = physical_input(epsilon)[label]
    assert edge[0] == vertex
    # Recover normalized scores, use only the actual physical column minima.
    v = ((x-half)/2, -(x-half)/2)
    w = column_min(v, edge)
    y, gain = w[0]-w[1]+half, (w[0]+w[1])/2
    raw = x+edge[2]
    assert y == min(edge[5], max(edge[4], raw))
    assert gain == edge[3]-abs(raw-y)/2
    loss = lam+h*(y-x)+offset[edge[1]]-offset[vertex]-gain
    assert loss == abs(raw-y)/2-h*(raw-y)+(1 if label == 'r' else 0)
    assert loss >= 0
    return (edge[1], y), loss


def macro(x, name, epsilon=e0):
    state, cost = ('A', x), K()
    for label in word[name]:
        state, loss = phase_step(state, label, epsilon)
        cost += loss
    assert state[0] == 'A'
    return state[1], cost


def listed_chains(epsilon):
    return {
        '0': [K()],
        'L': [-j+K(0, F(c, 2)) for j, c in enumerate((1,2,3,5,6,8,9,10,12,13,15,16,17))],
        'u': [epsilon-1-j+K(0, F(c, 2)) for j, c in enumerate((2,3,5,6,8,9,10,12,13,15,16,17,19,20,22,23,24))],
        'start': [half-j+K(0, F(c, 2)) for j, c in enumerate((0,1,3,4,5))]}


def potential_roots(epsilon):
    return {'0': (994-703*t)/240-cp*(epsilon-e0),
            'L': (-194+137*t)/240+cm*(epsilon-e0),
            'u': K(), 'start': K(1)}


def endpoint_certificate(epsilon):
    chains = listed_chains(epsilon)
    roots = potential_roots(epsilon)
    phases = {}
    for s, xs in chains.items():
        for j, x in enumerate(xs):
            assert x not in phases
            assert 0 <= x <= L
            assert x != b and x != epsilon
            phases[x] = (roots[s]-2*j*rho, s, j)
        assert xs[-1] < epsilon
        for j, x in enumerate(xs[:-1]):
            assert x >= epsilon
            name = 'P' if x < b else 'Q'
            assert macro(x, name, epsilon) == (xs[j+1], K())
    assert len(phases) == 36
    assert half in phases and a in phases
    assert all(-1 <= d <= 1 for d, _, _ in phases.values())
    rows, tight, branches = {}, [], {}
    for x, (d, s, j) in phases.items():
        for name in word:
            y, loss = macro(x, name, epsilon)
            assert y in phases
            duration = len(word[name])
            residual = loss-rho*duration+d-phases[y][0]
            assert residual >= 0, (epsilon.pair(), s, j, name, residual.pair())
            rows[s,j,name] = (x,y,duration,loss,residual)
            if residual == 0:
                tight.append((s,j,name))
            # Identify the exact affine branch, including its reset/translation target.
            if name == 'r':
                kind = 'marker'
            elif name == 'P':
                kind = 'low' if x < epsilon else ('upper' if x > b else 'translate')
                expected_y = a+epsilon if kind == 'low' else (L if kind == 'upper' else x+a)
                expected_loss = cp*(epsilon-x) if kind == 'low' else (cm*(x-b) if kind == 'upper' else K())
                assert (y,loss) == (expected_y,expected_loss)
            else:
                kind = 'low' if x < b else 'translate'
                assert (y,loss) == ((K(),cp*(b-x)) if kind == 'low' else (x-b,K()))
            if name == 'r':
                assert (y,loss) == (K(),1+cm*x)
            branches[s,j,name] = (kind,phases[y][1:])
    return chains, phases, rows, tight, branches


def check_serialized_certificate(cert):
    chains, phases, rows, tight, branches = endpoint_certificate(e0)
    assert decode(cert['epsilon']) == e0
    assert decode(cert['value']) == value == lam-rho
    assert decode(cert['loss_per_physical_edge']) == rho
    assert {s:list(map(decode,xs)) for s,xs in cert['chains'].items()} == chains
    assert {s:decode(d) for s,d in cert['reset_potentials'].items()} == potential_roots(e0)
    seen = set()
    for row in cert['macro_arcs']:
        key = row['chain'],row['index'],row['label']
        assert key not in seen
        seen.add(key)
        actual = (decode(row['source']),decode(row['destination']),row['duration'],
                  decode(row['loss']),decode(row['certificate_residual']))
        assert actual == rows[key]
    assert seen == set(rows) and len(seen) == 108 and len(tight) == 35
    # Check every compressed exit and independently identify every group minimum.
    returns = {}
    roots = potential_roots(e0)
    for s in ('0','L','u'):
        for j,x in enumerate(chains[s]):
            actions = [('r','0',1+cm*x,2*j+1)]
            if x < b:
                actions.append(('Qlow','0',cp*(b-x),2*j+2))
            if x < e0:
                actions.append(('Plow','u',cp*(e0-x),2*j+2))
            elif x > b:
                actions.append(('Pupper','L',cm*(x-b),2*j+2))
            for kind,dst,loss,duration in actions:
                reduced = loss-rho*duration
                residual = reduced+roots[s]-roots[dst]
                assert residual >= 0
                returns[s,j,kind] = (dst,duration,loss,reduced,residual)
    assert len(returns) == 65 == len(cert['first_clip_returns'])
    seen = set()
    for row in cert['first_clip_returns']:
        key = row['source'],row['index'],row['kind']
        assert key not in seen
        seen.add(key)
        assert returns[key] == (row['destination'],row['duration'],decode(row['loss']),
                                decode(row['reduced']),decode(row['residual']))
    assert seen == set(returns)
    minima = {}
    for key, data in returns.items():
        s,j,kind = key
        if (s,kind) not in minima or data[-1] < minima[s,kind][1][-1]:
            minima[s,kind] = (j,data)
    assert len(minima) == 11 == len(cert['first_clip_group_minima'])
    assert {(r['source'],r['kind']) for r in cert['first_clip_group_minima']} == set(minima)
    for r in cert['first_clip_group_minima']:
        j,data = minima[r['source'],r['kind']]
        assert j == r['index']
        assert data == (r['destination'],r['duration'],decode(r['loss']),
                        decode(r['reduced']),decode(r['residual']))
    assert cert['lower_certificate'] == {
        'macro_word':period,'duration':24,'P_count':5,'Q_count':7,
        'total_centered_loss':(24*rho).pair(),'strict_clip_macro_index':11,
        'strict_physical_clips':[{'index':23,'label':'p2'}],
        'phase':L.pair(),'gain':(24*value).pair(),'physical_prelude':['p1','p2']}
    assert cert['checks'] == {
        'closed_A_phases':36,'macro_inequalities':108,'tight_macro_inequalities':35,
        'first_clip_arrows':65,'physical_states':90,'physical_arcs':162,
        'all_Alice_words_tested_with_all_Bob_endpoints':336,'brute_force_max_horizon':6}
    return phases, tight, minima


def check_physical_graph(cert):
    starts = [(v,half) for v in 'ABC']
    reached, queue, arcs = set(starts), deque(starts), {}
    while queue:
        state = queue.popleft()
        for label,edge in physical_input(e0).items():
            if edge[0] != state[0]:
                continue
            target,loss = phase_step(state,label)
            assert (state,label) not in arcs
            arcs[state,label] = (target,loss)
            if target not in reached:
                reached.add(target)
                queue.append(target)
            assert len(reached) <= 90
    assert len(reached) == 90 and len(arcs) == 162
    physical = cert['independent_physical_graph']
    states = [(r['vertex'],decode(r['phase'])) for r in physical['states']]
    assert len(set(states)) == len(states) == 90 and set(states) == reached
    ds = [decode(r['potential']) for r in physical['states']]
    seen, tight = set(), 0
    for r in physical['arcs']:
        i,j,label = r['source'],r['destination'],r['label']
        assert 0 <= i < 90 and 0 <= j < 90
        key = states[i],label
        assert key not in seen
        seen.add(key)
        loss = decode(r['loss'])
        assert arcs[key] == (states[j],loss)
        residual = loss-rho+ds[i]-ds[j]
        assert residual >= 0
        tight += residual == 0
    assert seen == set(arcs) and tight == 89 == physical['tight_arc_count']
    return len(reached),len(arcs),tight


def check_lower_and_endpoints():
    state,loss,strict = ('A',L),K(),[]
    physical_word = tuple(label for symbol in period for label in word[symbol])
    for j,label in enumerate(physical_word):
        nxt,cost = phase_step(state,label)
        if nxt[1] != state[1]+physical_input(e0)[label][2]:
            strict.append((j,label))
        state,loss = nxt,loss+cost
    assert state == ('A',L) and strict == [(23,'p2')]
    assert loss == 24*rho == cm*(17*t/2-12)
    assert period.count('P') == 5 and period.count('Q') == 7
    assert 5*a-7*b == 17*t/2-12
    for start,prelude in [('A',('p1','p2')),('B',('p2','p1','p2')),('C',('q2','p1','p2'))]:
        vertex,v = execute(start,(K(),K()),prelude)
        assert vertex == 'A' and v[0]-v[1]+half == L
        base_min,base_mean = min(v),(v[0]+v[1])/2
        if start == 'A':
            assert base_min == K(F(3,4))-t/2 and base_mean == half-t/4
        for n in range(4):
            assert min(v) == base_min+24*n*value
            before = v
            vertex,v = execute(vertex,v,physical_word)
            assert vertex == 'A'
            assert tuple(v[j]-before[j] for j in (0,1)) == (24*value,24*value)
    # Explicit Bob vertex sequences, independently of the dynamic-program recurrence.
    words_checked = 0
    for start in 'ABC':
        frontier = [(start,(),(K(),K()))]
        for n in range(1,7):
            following = []
            for vertex,w,v in frontier:
                for label,edge in physical_input(e0).items():
                    if edge[0] != vertex:
                        continue
                    seq = w+(label,)
                    dp = column_min(v,edge)
                    mats = [matrix(physical_input(e0)[s]) for s in seq]
                    brute = min(sum((mats[i][path[i]][path[i+1]] for i in range(n)),K())
                                for path in product((0,1),repeat=n+1))
                    assert min(dp) == brute
                    following.append((edge[1],seq,dp))
                    words_checked += 1
            frontier = following
    assert words_checked == 336
    return strict,words_checked


def check_interval():
    lo,hi = K(F(499,10000)),K(F(501,10000))
    center = endpoint_certificate(e0)
    low,high = endpoint_certificate(lo),endpoint_certificate(hi)
    assert low[4] == center[4] == high[4]
    assert low[3] == center[3] == high[3]
    # Every branch guard and phase difference is affine in epsilon. Identical
    # strict signs at the endpoints prove no branch changes or collisions inside.
    ordered = [(s,j) for s,xs in center[0].items() for j in range(len(xs))]
    for endpoint in (low,high):
        for n,(s,j) in enumerate(ordered):
            x,xc = endpoint[0][s][j],center[0][s][j]
            eps = lo if endpoint is low else hi
            for guard,guardc in ((K(),K()),(b,b),(eps,e0),(L,L)):
                assert (x-guard).sign() == (xc-guardc).sign()
            for q,k in ordered[n+1:]:
                assert (x-endpoint[0][q][k]).sign() == (xc-center[0][q][k]).sign()
    # Potentials, losses, and all residuals are affine on this common branch cell.
    # Endpoint nonnegativity therefore proves all 108 inequalities on the interval.
    for key, row in center[2].items():
        lr,hr = low[2][key],high[2][key]
        for index in (0,1,3,4):
            assert lr[index]+hr[index] == 2*row[index]
    # The controlling physical word is independent of epsilon and only its final
    # upper p2 clip is strict, at both endpoints; its positive guard slack persists.
    for eps in (lo,hi):
        state,cost,strict = ('A',L),K(),[]
        labels = [label for s in period for label in word[s]]
        for j,label in enumerate(labels):
            nxt,ell = phase_step(state,label,eps)
            if nxt[1] != state[1]+physical_input(eps)[label][2]:
                strict.append((j,label))
            state,cost = nxt,cost+ell
        assert state == ('A',L) and cost == 24*rho and strict == [(23,'p2')]
        assert a+eps < half < L and eps < 5*t-7
    positive = [(row[4],s,j,name,side) for side,data in [('left',low),('right',high)]
                for (s,j,name),row in data[2].items() if row[4] > 0]
    smallest = min(positive)
    return {'closed_interval':[lo.pair(),hi.pair()],
            'inequalities_per_endpoint':108,'tight_inequalities_throughout':35,
            'minimum_positive_endpoint_residual':smallest[0].pair(),
            'minimum_positive_location':list(smallest[1:]),
            'nearby_u3_Q_guard_equality':(5-7*t/2).pair(),
            'controlling_W_lower_P_guard_equality':(5*t-7).pair()}


def main():
    cert = json.loads((SOURCE/'certificate.json').read_text())
    phases,tight,minima = check_serialized_certificate(cert)
    physical_counts = check_physical_graph(cert)
    strict,bob_count = check_lower_and_endpoints()
    interval = check_interval()
    assert 0 < rho < K(F(1,1000))
    assert rho > (2-t)/128000 and value == lam-rho
    result = {'status':'CERTIFIED','value':value.pair(),'rho':rho.pair(),
              'closed_A_phases':len(phases),'macro_inequalities':108,
              'tight_macro_inequalities':len(tight),'compressed_returns':65,
              'return_minima_groups':len(minima),'physical_states':physical_counts[0],
              'physical_arcs':physical_counts[1],'tight_physical_arcs':physical_counts[2],
              'all_Alice_words_brute_Bob':bob_count,'brute_horizon':6,
              'period':period,'strict_period_clips':strict,'robust_interval':interval,
              'input_sha256':{name:hashlib.sha256((SOURCE/name).read_bytes()).hexdigest()
                              for name in ('proof.txt','certificate.json','verify.py','exact_explore.py')}}
    output = json.dumps(result,indent=2)+'\n'
    Path(__file__).with_name('referee-results.json').write_text(output)
    print(output,end='')


if __name__ == '__main__':
    main()
