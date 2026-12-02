"""Independent exact replay. Standard library only; no imported audit code."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from itertools import permutations, product
from collections import deque
from decimal import Decimal, localcontext
import json


@total_ordering
@dataclass(frozen=True)
class K:
    p: F = F(0)
    q: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'p', F(self.p))
        object.__setattr__(self, 'q', F(self.q))

    @staticmethod
    def of(x):
        return x if isinstance(x, K) else K(x)

    def __add__(self, y):
        y = K.of(y)
        return K(self.p+y.p, self.q+y.q)
    __radd__ = __add__
    def __neg__(self):
        return K(-self.p, -self.q)
    def __sub__(self, y):
        return self + -K.of(y)
    def __rsub__(self, y):
        return K.of(y) + -self
    def __mul__(self, y):
        y = K.of(y)
        return K(self.p*y.p+2*self.q*y.q, self.p*y.q+self.q*y.p)
    __rmul__ = __mul__
    def __truediv__(self, y):
        y = K.of(y)
        norm = y.p*y.p-2*y.q*y.q
        assert norm
        return self*K(y.p/norm, -y.q/norm)
    def __pow__(self, n):
        if n < 0:
            return (K(1)/self)**(-n)
        r, x = K(1), self
        while n:
            if n & 1:
                r = r*x
            x, n = x*x, n//2
        return r
    def sign(self):
        p, q = self.p, self.q
        if p == 0:
            return (q > 0)-(q < 0)
        if q == 0 or (p > 0) == (q > 0):
            return (p > 0)-(p < 0)
        z = p*p-2*q*q
        return ((z > 0)-(z < 0))*((p > 0)-(p < 0))
    def __lt__(self, y):
        return (self-K.of(y)).sign() < 0
    def __abs__(self):
        return self if self.sign() >= 0 else -self
    def __float__(self):
        with localcontext() as ctx:
            ctx.prec = 70
            return float(Decimal(self.p.numerator)/Decimal(self.p.denominator)+
                         Decimal(self.q.numerator)/Decimal(self.q.denominator)*Decimal(2).sqrt())
    def pair(self):
        return [str(self.p), str(self.q)]


O, H, T = K(), K(F(1, 2)), K(0, 1)
a, b, L = T-1, 1-T/2, T/2
h, lam, cm, cp = T/4, (T-1)/8, (2-T)/4, (2+T)/4
tau = 3-2*T
offset = {'A': O, 'B': K(F(1, 7)), 'C': K(F(-1, 11))}


def fixture(e):
    return {
        'p1': ('A', 'B', a, lam+h*a+offset['B'], O, K(1)),
        'p2': ('B', 'A', O, lam-offset['B'], a+e, L),
        'q1': ('A', 'C', -b, lam-h*b+offset['C'], O, K(1)),
        'q2': ('C', 'A', O, lam-offset['C'], O, a),
        'r': ('A', 'A', O, lam-1, O, O),
    }


def physical(x, name, edges, check=False):
    src, dst, d, g, lo, hi = edges[name]
    y = min(hi, max(lo, x+d))
    R = x+d-y
    loss = abs(R)/2-h*R+(1 if name == 'r' else 0)
    if check:
        v = [(x-H)/2, -(x-H)/2]
        M = [[g+d/2, g+d/2+H-lo], [g-d/2+hi-H, g-d/2]]
        w = [min(v[i]+M[i][j] for i in range(2)) for j in range(2)]
        assert w[0]-w[1]+H == y
        assert (w[0]+w[1])/2 == g-abs(R)/2
        assert (w[0]+w[1])/2 == lam+h*(y-x)+offset[dst]-offset[src]-loss
    return y, loss


def macro(x, name, edges, e, check=False):
    y, c = x, O
    for edge in {'P': ('p1', 'p2'), 'Q': ('q1', 'q2'), 'r': ('r',)}[name]:
        y, z = physical(y, edge, edges, check)
        c += z
    if check:
        if name == 'P':
            assert y == min(L, max(a+e, x+a))
            assert c == (cp*(e-x) if x < e else cm*(x-b) if b < x else O)
        elif name == 'Q':
            assert y == max(O, x-b)
            assert c == cp*max(O, b-x)
        else:
            assert y == O and c == 1+cm*x
    return y, c, 1 if name == 'r' else 2


def compressed(e, check=True):
    """All first-return arcs to reset origins, following only zero arcs inside."""
    assert O < e < b
    edges, roots = fixture(e), [O, L, a+e]
    arcs, chains = [], []
    for src, x0 in enumerate(roots):
        x, j, word, seen = x0, 0, [], set()
        chain = []
        while True:
            assert x not in seen
            seen.add(x)
            chain.append(x)
            onward = []
            for name in ('P', 'Q', 'r'):
                y, c, d = macro(x, name, edges, e, check)
                if y in roots:
                    arcs.append((src, roots.index(y), 2*j+d, c, (j,name)))
                else:
                    assert c == O and d == 2
                    onward.append((y, name))
            if not onward:
                break
            assert len(onward) == 1
            x, name = onward[0]
            word.append(name)
            j += 1
        chains.append(chain)
    return roots, chains, arcs


def hull(arcs):
    best = {}
    for arc in arcs:
        d, c = arc[2:4]
        if d not in best or c < best[d][3]:
            best[d] = arc
    ans = []
    for d in sorted(best):
        z = best[d]
        while len(ans) > 1:
            x, y = ans[-2:]
            if (y[3]-x[3])*(z[2]-y[2]) < (z[3]-y[3])*(y[2]-x[2]):
                break
            ans.pop()
        ans.append(z)
    return ans


def solve(e, check=True):
    roots, chains, arcs = compressed(e, check)
    grouped = {}
    for arc in arcs:
        grouped.setdefault(arc[:2], []).append(arc)
    grouped = {k: hull(v) for k, v in grouped.items()}
    optimum, cycle = None, None
    for k in (1, 2, 3):
        for nodes in permutations(range(3), k):
            if nodes[0] != min(nodes):
                continue
            links = [(nodes[i], nodes[(i+1) % k]) for i in range(k)]
            if any(link not in grouped for link in links):
                continue
            for combo in product(*(grouped[link] for link in links)):
                rat = sum((arc[3] for arc in combo), O)/sum(arc[2] for arc in combo)
                if optimum is None or rat < optimum:
                    optimum, cycle = rat, combo
    # Independent all-arcs Bellman certificate. Hull pruning alone is not evidence.
    D = [O]*3
    for _ in range(2):
        old = D.copy()
        for s, t, d, c, _ in arcs:
            D[t] = min(D[t], old[s]+c-optimum*d)
    assert all(c-optimum*d+D[s]-D[t] >= O for s,t,d,c,_ in arcs)
    assert sum((arc[3] for arc in cycle), O) == optimum*sum(arc[2] for arc in cycle)
    # Actual start transient, including B's parameter-dependent first output.
    for vertex in ('A', 'B', 'C'):
        x = H
        if vertex != 'A':
            x, _ = physical(x, 'p2' if vertex == 'B' else 'q2', fixture(e), check)
        seen = set()
        while x not in roots:
            assert x not in seen
            seen.add(x)
            options = [macro(x, z, fixture(e), e, check) for z in ('P','Q','r')]
            assert all(c == O or y in roots for y,c,d in options)
            uncut = [y for y,c,d in options if c == O]
            if not uncut:
                break
            x = uncut[0]
    assert cm*e*e/(400*L) <= optimum <= 2*cp*e*e/L
    def spell(s, descriptor):
        j, exit_name = descriptor
        x, word = roots[s], []
        for _ in range(j):
            z = 'P' if e <= x <= b else 'Q'
            word.append(z)
            x, c, d = macro(x,z,fixture(e),e)
            assert c == O
        return ''.join(word+[exit_name])
    return dict(e=e.pair(), rho=optimum.pair(), normalized=float(optimum/(e*e)),
                chain_lengths=[len(c) for c in chains], arc_count=len(arcs),
                D=[x.pair() for x in D],
                cycle=[dict(src=s,dst=t,duration=d,cost=c.pair(),word=spell(s,w))
                       for s,t,d,c,w in cycle])


def physical_graph(e):
    edges = fixture(e)
    queue = deque((v,H) for v in ('A','B','C'))
    states, arcs = set(queue), []
    while queue:
        vertex,x = queue.popleft()
        for name,(src,dst,*_) in edges.items():
            if src == vertex:
                y,c = physical(x,name,edges,True)
                target = dst,y
                arcs.append(((vertex,x),target,name,c))
                if target not in states:
                    states.add(target)
                    queue.append(target)
    return states,arcs


def certify_physical(e, rho):
    states, arcs = physical_graph(e)
    D = {s: O for s in states}
    for _ in range(len(states)-1):
        old = D.copy()
        for s,t,name,c in arcs:
            D[t] = min(D[t],old[s]+c-rho)
        if D == old:
            break
    assert all(c-rho+D[s]-D[t] >= O for s,t,name,c in arcs)
    return len(states),len(arcs)


def enumerate_bob(e, max_length=5):
    edges=fixture(e)
    count=0
    for initial in ('A','B','C'):
        words=[(initial,())]
        for n in range(1,max_length+1):
            words=[(edge[1],w+(name,)) for v,w in words for name,edge in edges.items() if edge[0]==v]
            for final,w in words:
                matrices=[]
                x,m,c=H,O,O
                for name in w:
                    src,dst,d,g,lo,hi=edges[name]
                    matrices.append([[g+d/2,g+d/2+H-lo],[g-d/2+hi-H,g-d/2]])
                    y,z=physical(x,name,edges,True)
                    m += g-abs(x+d-y)/2
                    c += z
                    x=y
                literal=min(sum((matrices[i][q[i]][q[i+1]] for i in range(n)),O)
                            for q in product(range(2),repeat=n+1))
                assert literal == m-abs(x-H)/2
                assert literal == n*lam+offset[final]-offset[initial]+h*(x-H)-abs(x-H)/2-c
                count+=1
    return count


def main():
    examples=[('one_twentieth',K(F(1,20))),('one_fifth',K(F(1,5))),
              ('start_tie',H-a),('rotation_tie',2*a-L),('half_b',b/2),
              ('small',K(F(1,200)))]
    result={'examples':{},'scaled':{},'short_bob_words':{}}
    for name,e in examples:
        z=solve(e)
        states,arcs=physical_graph(e)
        z['physical_states'],z['physical_arcs']=len(states),len(arcs)
        result['examples'][name]=z
        print(name,z['rho'],z['normalized'],z['chain_lengths'],[(c['src'],c['dst'],c['duration']) for c in z['cycle']],flush=True)
    for e in [K(F(1,20)),H-a,2*a-L,b/2]:
        result['short_bob_words'][str(e.pair())]=enumerate_bob(e)
    for base in [F(1,25),F(3,50)]:
        rows=[]
        for n in range(4):
            z=solve(K(base)*tau**n,check=False)
            rows.append(z)
            print('scaled',base,n,z['normalized'],z['rho'],z['chain_lengths'],flush=True)
        result['scaled'][str(base)]=rows
    with open('replay-results.json','w') as f:
        json.dump(result,f,indent=2)


def extra_checks():
    rows = []
    for e in [K(F(1,20)),K(F(1,5)),H-a,2*a-L,b/2,b*tau,K(F(1,4))]:
        z = solve(e)
        counts = certify_physical(e,K(*z['rho']))
        for x in [O,L,e,b,1-a,H]:
            for name in ['P','Q','r']:
                macro(x,name,fixture(e),e,True)
        if e == b*tau:
            roots,chains,arcs=compressed(e)
            assert b in set().union(*map(set,chains))
            z['tie_b_reached'] = True
        if e == K(F(1,4)):
            rho = (5*T-7)/16
            chains = [[O],[L,a,a-b],[a+e,a+e-b,a+e-2*b],[H,H-b]]
            bases = [O,(-10+7*T)/16,O,O]
            D = {x:bases[s]-2*j*rho for s,c in enumerate(chains) for j,x in enumerate(c)}
            assert len(D) == 9 and K(*z['rho']) == rho
            expected = [[1-9*T/16],[O,O,(19-13*T)/8],
                        [O,O,(25-17*T)/8],[O,(30-21*T)/16]]
            residuals = []
            for s,chain in enumerate(chains):
                minima = []
                for x in chain:
                    rr = []
                    for name in ['P','Q','r']:
                        y,c,d = macro(x,name,fixture(e),e,True)
                        assert y in D
                        v = c-rho*d+D[x]-D[y]
                        assert v >= O
                        rr.append(v)
                    minima.append(min(rr))
                    residuals.extend(rr)
                assert minima == expected[s]
            z['plateau_residuals'] = [v.pair() for v in residuals]
            z['plateau_minima'] = [[v.pair() for v in row] for row in expected]
        z['physical_potential_counts'] = counts
        rows.append(z)
        print('physical certificate',e.pair(),counts,'rho',z['rho'],flush=True)
    with open('extra-replay-results.json','w') as f:
        json.dump(rows,f,indent=2)


def pell_checks():
    q0,p0,q,p = 0,-1,2,1
    rows = []
    for n in range(1,6):
        qnext,pnext = 6*q-q0,6*p-p0
        m,k = (qnext-q)//2,(pnext-p)//2
        delta,d = L*tau**n,(T-1)*L*tau**n
        assert q*a-p*L == delta and k*L-m*a == d
        assert q*k-p*m == 1
        assert K(q)*delta == (1-tau**(2*n))/4
        assert K(m)/q > 1+T
        if n >= 2:
            low,high = cp*d/(2*m),cm*delta/(2*q)
            for s in [2,3]:
                z = solve(s*delta,check=False)
                rho = K(*z['rho'])
                assert low <= rho <= high
                assert z['chain_lengths'][1] <= q+1
                assert z['chain_lengths'][2] <= m-q
                assert sum(z['chain_lengths']) <= m+2 < q+m
                assert K(1)/(2*(m+2)) > high
                rows.append(dict(n=n,s=s,q=q,p=p,m=m,k=k,delta=delta.pair(),
                                 lower=low.pair(),upper=high.pair(),replay=z))
                print('Pell',n,s,'q',q,'m',m,'rho/e2',z['normalized'],
                      'rho_is_upper',rho==high,flush=True)
        q0,p0,q,p = q,p,qnext,pnext
    with open('pell-replay-results.json','w') as f:
        json.dump(rows,f,indent=2)


if __name__ == '__main__':
    import sys
    if '--extra' in sys.argv:
        extra_checks()
    elif '--pell' in sys.argv:
        pell_checks()
    else:
        main()
