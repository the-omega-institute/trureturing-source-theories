#!/usr/bin/env python3
"""Independent research audit: literal unit-weight graphs and exact arithmetic.

No source modules are imported. Bounded searches use <=3654 candidates/case.
JSON goes to stdout; no files are written. Theory input bytes are checked.
"""
import os
for key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
            'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[key] = '1'

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from math import comb, factorial, gcd, lcm
from pathlib import Path
import json

OUT = Path(__file__).resolve().parent
THEORY = OUT.parents[1]
AUTHOR = OUT / 'author'
PIN = '2d094fc83ee81b573a4d462a0dea28b780aa6316'
SOURCE = 'docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md'


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def prime(n):
    return divisors(n)[1]


def trim(v):
    while v and v[-1] == 0:
        v.pop()
    return v


def divmod_poly(v, w):
    v = trim(list(v))
    result = [0] * max(0, len(v) - len(w) + 1)
    while len(v) >= len(w):
        k, c = len(v) - len(w), v[-1]
        result[k] += c
        for i, b in enumerate(w):
            v[k + i] -= c * b
        trim(v)
    return trim(result), v


@lru_cache(None)
def phi_poly(n):
    v = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n)[:-1]:
        v, rem = divmod_poly(v, phi_poly(d))
        assert not rem
    return tuple(v)


@lru_cache(None)
def roots(n):
    poly = phi_poly(n)
    d = len(poly) - 1
    result = []
    for k in range(n):
        _, r = divmod_poly([0] * k + [1], poly)
        result.append(tuple(r + [0] * (d - len(r))))
    return result


def linear_root(n, terms):
    rs = roots(n)
    value = [0] * len(rs[0])
    for k, c in terms:
        if c:
            for j, b in enumerate(rs[k % n]):
                value[j] += c * b
    return tuple(value)


def moment(m, a, r):
    return linear_root(m, ((k * r, c) for k, c in enumerate(a)))


def feature(m, a, r, imag):
    return linear_root(m, ((h, c * sign) for k, c in enumerate(a)
                          for h, sign in ((r * k, 1), (-r * k, -1 if imag else 1))))


def first_order(m, a):
    assert sum(a) == 0 and any(a)
    mass = sum(max(c, 0) for c in a)
    for r in range(1, m // prime(m) + 1):
        if any(moment(m, a, r)):
            assert m % r == 0 and r <= mass
            return 4 * r - bool(any(feature(m, a, r, True))), r
    raise AssertionError('all moments vanished for nonzero difference')


def conductor(m, a):
    result = 1
    for k, c in enumerate(a):
        assert c >= 0
        if c:
            result = lcm(result, m // gcd(m, k))
    return result


def graph(m, tags):
    """Independent numbering: hubs 3i, baseline 3i+1, alternate 3i+2."""
    D = m + 1 + tags
    edges = []
    for i in range(D):
        edges += [(3*i, 3*i+1, 0), (3*i+1, 3*i+3, 0),
                  (3*i, 3*i+2, int(i <= m)), (3*i+2, 3*i+3, 0)]
    edges.append((3*D, 0, 0))
    adj = [[] for _ in range(3*D + 1)]
    degree = [0] * len(adj)
    for a, b, charge in edges:
        adj[a].append((b, charge, 1))
        adj[b].append((a, -charge, 1))
        degree[a] += 1
        degree[b] += 1
    for v, d in enumerate(degree):
        assert d <= 4
        if d < 4:
            adj[v].append((v, 0, 4-d))
        assert sum(c for _, _, c in adj[v]) == 4
    return adj, degree


def ports(m, stages):
    for i in stages:
        # Both incident choices at both private vertices, positive cycle direction.
        yield i, 'base-left', 3*i+1, 3*i, 0
        yield i, 'base-right', 3*i+3, 3*i+1, 0
        yield i, 'alternate-left', 3*i, 3*i+2, 1
        yield i, 'alternate-right', 3*i+2, 3*i+3, 0


def walk_rows(adj, start, targets, order):
    state = {(start, 0): 1}
    output = {v: [] for v in targets}
    for j in range(order + 1):
        rows = {v: {} for v in targets}
        for (v, winding), c in state.items():
            if v in rows:
                rows[v][winding] = c
        for v in targets:
            output[v].append(rows[v])
        if j < order:
            nxt = defaultdict(int)
            for (v, winding), c in state.items():
                for w, charge, weight in adj[v]:
                    nxt[w, winding + charge] += c * weight
            state = nxt
    return output


def two_q(m, a, aa, bb, edge):
    """2 * derivative of e^(4t) Delta Q_+, in Q(zeta_lcm(m,4))."""
    ell = lcm(m, 4)
    step, ii = ell // m, ell // 4
    terms = []
    for k, c in enumerate(a):
        if not c:
            continue
        for row in (aa, bb):
            terms += [(step * k * w, c * count) for w, count in row.items()]
        for w, count in edge.items():
            terms += [(ii + step*k*w, -c*count), (ii - step*k*w, c*count)]
    return linear_root(ell, terms)


def twice_part(m, a, r, imag=False):
    ell = lcm(m, 4)
    step, ii = ell // m, ell // 4
    terms = []
    for k, c in enumerate(a):
        if imag:
            terms += [(ii + step*k*r, -c), (ii - step*k*r, c)]
        else:
            terms += [(step*k*r, c), (-step*k*r, c)]
    return linear_root(ell, terms)


def families(m):
    for r in divisors(m)[:-1]:
        n = m // r
        H = lambda s: [int(k % n == s % n) for k in range(m)]
        if n % 2 == 0:
            yield r, 'even', H(0), H(n//2), 4*r, (r, 2*r)
        else:
            yield r, 'symmetric', [2*x for x in H(0)], \
                [x+y for x,y in zip(H(1), H(n-1))], 4*r, (r, m)
        if n >= 3:
            yield r, 'odd', H(0), H(1), 4*r-1, (r, m)


def walk_checks():
    result, port_count, jet_count = [], 0, 0
    configs = [(m, 0) for m in range(2, 13)]
    configs += [(m, 3*(4*m-1).bit_length()) for m in (2, 3, 6, 9, 12)]
    configs += [(m, 0) for m in (15, 18, 21)]
    for m, tags in configs:
        adj, deg = graph(m, tags)
        order = 4*(m // prime(m))
        stages = range(m+1) if m <= 12 else (0, m//2, m)
        ps = list(ports(m, stages))
        needed = defaultdict(set)
        for _, _, a, b, _ in ps:
            needed[a].update((a, b))
            needed[b].add(b)
        walks = {a: walk_rows(adj, a, targets, order) for a, targets in needed.items()}
        coefficients = []
        for stage, name, a, b, charge in ps:
            aa, bb = walks[a][a], walks[b][b]
            edge = [{r-charge: c for r,c in row.items()} for row in walks[a][b]]
            for j in range(order+1):
                assert all(4*abs(r) <= j for row in (aa[j], bb[j]) for r in row)
                assert all(4*abs(r) <= j+1 for r in edge[j])
                assert all(row.get(-r, 0) == c for row in (aa[j], bb[j]) for r,c in row.items())
                assert sum(aa[j].values()) <= 4**j
                assert sum(bb[j].values()) <= 4**j
            alphas, betas = [], []
            for r in range(1, m//prime(m)+1):
                alpha = aa[4*r].get(r, 0) + bb[4*r].get(r, 0)
                beta = edge[4*r-1].get(-r, 0)
                assert alpha >= 2 and beta >= 1 and edge[4*r-1].get(r, 0) == 0
                alphas.append(alpha)
                betas.append(beta)
            # Actual normalized coherent input has source-independent first derivative.
            for k in range(m):
                n = [int(j == k) for j in range(m)]
                q0, q1 = (two_q(m, n, aa[j], bb[j], edge[j]) for j in (0, 1))
                assert q0 == (2,) + (0,)*(len(q0)-1)
                assert tuple(x-4*y for x,y in zip(q1,q0)) == \
                    (-(deg[a]+deg[b]),) + (0,)*(len(q0)-1)
            for r, kind, left, right, nu, cond in families(m):
                diff = [x-y for x,y in zip(left,right)]
                for j in range(nu):
                    assert not any(two_q(m, diff, aa[j], bb[j], edge[j]))
                actual = two_q(m, diff, aa[nu], bb[nu], edge[nu])
                coefficient = -betas[r-1] if nu % 4 else alphas[r-1]
                expected = tuple(coefficient*x for x in twice_part(m,diff,r,nu % 4 == 3))
                assert actual == expected and any(actual)
                jet_count += 1
            coefficients.append({'stage': stage, 'edge': name, 'c': str(Q(deg[a]+deg[b],2)),
                                 'alpha': alphas, 'beta': betas})
            port_count += 1
        result.append({'m': m, 'tags': tags, 'vertices': len(adj), 'ports': coefficients})
    return {'port_count': port_count, 'family_jet_checks': jet_count, 'graphs': result}


def compositions(f, m):
    if m == 1:
        yield (f,)
    else:
        for c in range(f+1):
            for v in compositions(f-c,m-1):
                yield (c,)+v


def rank_search(m, f, support=None):
    support = list(range(m)) if support is None else list(support)
    candidates = []
    for v in compositions(f, len(support)):
        n = [0]*m
        for k,c in zip(support,v):
            n[k] = c
        candidates.append(tuple(n))
    assert len(candidates) == comb(f+len(support)-1,len(support)-1) <= 3654
    groups, last_order, witness = [candidates], None, None
    for r in range(1,m//prime(m)+1):
        for imag, order in ((True,4*r-1),(False,4*r)):
            refined = []
            for group in groups:
                if len(group) == 1:
                    continue
                buckets = defaultdict(list)
                for n in group:
                    buckets[feature(m,n,r,imag)].append(n)
                bs = list(buckets.values())
                if len(bs) > 1:
                    last_order, witness = order, (bs[0][0],bs[1][0])
                refined += [b for b in bs if len(b) > 1]
            groups = refined
    assert not groups and witness is not None
    a = [x-y for x,y in zip(*witness)]
    assert first_order(m,a)[0] == last_order
    rf = max(d for d in divisors(m)[:-1] if d <= f)
    if len(support) == m:
        n = m//rf
        assert last_order in (4*rf-1,4*rf)
        prime_power = all(d % prime(m) == 0 for d in divisors(m)[1:]) and \
            len([d for d in divisors(m)[1:] if len(divisors(d)) == 2]) == 1
        prediction = None
        if n % 2 == 0 or f >= 2*rf:
            prediction = 4*rf
        elif prime_power or (m % 2 and f >= m//prime(m)):
            prediction = 4*rf-1
        if prediction is not None:
            assert prediction == last_order
    else:
        p = len(support)
        assert last_order == (3 if p % 2 and f == 1 else 4)
    return {'m':m,'f':f,'candidate_count':len(candidates),'R':last_order,'r_f':rf,
            'support':support,'witness':witness,'witness_conductors':[conductor(m,n) for n in witness]}


def arithmetic_checks():
    count, ramanujan = 0, []
    for m in range(2,61):
        for r,kind,left,right,nu,cond in families(m):
            a = [x-y for x,y in zip(left,right)]
            assert sum(left) == sum(right)
            assert first_order(m,a) == (nu,r)
            assert tuple(conductor(m,n) for n in (left,right)) == cond
            for padding in (0,1,7):
                lp,rp = left[:],right[:]
                lp[0] += padding
                rp[0] += padding
                assert tuple(conductor(m,n) for n in (lp,rp)) == cond
            # Check the full finite Fourier identity directly in Q(zeta_m).
            n = m//r
            for s in (0,1,n//2,n-1):
                H = [int(k % n == s % n) for k in range(m)]
                for ell in range(m):
                    expected = linear_root(m,[(s*ell,r)]) if ell % r == 0 else (0,)*len(roots(m)[0])
                    assert moment(m,H,ell) == expected
            count += 1
        # The original integral real-jet extremizer and odd Ramanujan extremizer.
        p,g = prime(m),m//prime(m)
        even = [p*int(k % p == 0)-1 for k in range(m)]
        assert first_order(m,even) == (4*g,g)
        assert sum(max(x,0) for x in even) == m*(p-1)//p
        if m > 2:
            n = next(d for d in divisors(m) if d >= 3)
            values = []
            for k in range(n):
                exact = linear_root(n,[(u*k,1) for u in range(n) if gcd(u,n) == 1])
                assert not any(exact[1:])
                values.append(exact[0])
            a = [values[(k-1)%n]-values[(k+1)%n] for k in range(m)]
            assert all(a[k] == -a[-k % m] for k in range(m))
            assert first_order(m,a) == (4*(m//n)-1,m//n)
            for r in range(m):
                assert bool(any(moment(m,a,r))) == (m//gcd(m,r) == n)
            ramanujan.append({'m':m,'n_star':n,'R':4*(m//n)-1,'rank':sum(max(x,0) for x in a)})
    cases = [(m,f) for m in range(2,13) for f in range(1,5)]
    cases += [(15,f) for f in range(1,5)] + [(18,2),(21,2),(25,3),(27,3)]
    ranks = [rank_search(m,f) for m,f in cases]
    flux = [rank_search(m,f,range(0,m,m//p))
            for m,p in ((2,2),(6,2),(6,3),(10,5),(12,3),(15,5)) for f in (1,2,3)]
    return {'physical_families':count,'ramanujan':ramanujan,'rank_search':ranks,'flux_search':flux}


def constants(m,f,R):
    h = (len(phi_poly(lcm(m,4)))-1)//2
    gamma = Q(1,2*(4*f)**(h-1))
    tau = min(Q(1,8),gamma/(32*f*4**R))
    # Exact rational envelope; exp(4t)<2 for t<=1/8.
    for nu in range(1,R+1):
        relative_tail = Q(4*f*4**(nu+1),nu+1)*tau/gamma
        assert relative_tail <= Q(1,2)
    assert Q(5,18) > Q(2,9) and Q(9,2) < 5
    s = gamma*tau**R/(4*f*factorial(R))
    return gamma,tau,s


def multiply(n, a, b):
    return linear_root(n,((i+j,x*y) for i,x in enumerate(a) for j,y in enumerate(b)))


def prefactor_checks():
    symmetric_cases, norms = [], 0
    for m in (3,5,7,9,15,25):
        p,g = prime(m),m//prime(m)
        d = (p-1)//2
        for F in (2,3,4,8):
            vectors = []
            for budget in range(F//2+1):
                for v in compositions(budget,d):
                    n = [0]*p
                    n[0] = F-2*budget
                    for s,c in enumerate(v,1):
                        n[s] = n[-s] = c
                    vectors.append(n)
            M = comb(F//2+d,d)
            assert len(vectors) == M <= 35
            assert len({moment(p,n,1) for n in vectors}) == M
            f,R = g*F+min(1,g-1),4*g
            gamma,tau,_ = constants(m,f,R)
            btop = Q(g,(4*F)**(d-1))
            tautop = min(tau,gamma/btop)
            assert btop*tautop <= gamma
            for i,u in enumerate(vectors):
                for v in vectors[:i]:
                    b = [x-y for x,y in zip(u,v)]
                    a = [b[k%p] for k in range(m)]
                    assert first_order(m,a) == (R,g)
                    # Direct exact norm of 2 A_g/g over the maximal real p-field.
                    value = (1,)+(0,)*(p-2)
                    for h in range(1,d+1):
                        value = multiply(p,value,tuple(2*x for x in moment(p,b,h)))
                    assert value[0] != 0 and not any(value[1:])
                    norms += 1
            symmetric_cases.append({'m':m,'f':f,'F':F,'degree':d,'M_sym':M,
                                    'b_top':str(btop),'tau_top':str(tautop)})
    gaps = []
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
        ell = 4*p
        # (twice the proposed minimal sine gap)^2, in Q(zeta_4p).
        first = linear_root(ell,[(0,2),(4,-1),(-4,-1)])
        second = linear_root(ell,[(0,2),(2,-1),(-2,-1)])
        expected = multiply(ell,first,second)
        attained = []
        for s in range(p):
            for t in range(s):
                a = [int(k==s)-int(k==t) for k in range(p)]
                twice_gap = twice_part(p,a,1,True)
                assert any(twice_gap)
                if multiply(ell,twice_gap,twice_gap) == expected:
                    attained.append((s,t))
        assert attained
        gaps.append({'p':p,'attaining_root_pairs':attained})
    return {'symmetric_cases':symmetric_cases,'nonzero_integer_real_norms':norms,
            'exact_sine_gap_attainment':gaps}


def finite_time_checks():
    reports = []
    for m,r,kind in ((2,1,'even'),(3,1,'symmetric'),(4,2,'even'),(6,3,'even')):
        _,_,left,right,R,_ = next(x for x in families(m) if x[0] == r and x[1] == kind)
        f = sum(left)
        a = [x-y for x,y in zip(left,right)]
        gamma,t,s = constants(m,f,R)
        adj,deg = graph(m,0)
        _,_,u,v,charge = next(ports(m,[0]))
        K = R+8
        wu,wv = walk_rows(adj,u,{u,v},K),walk_rows(adj,v,{v},K)
        values = []
        for j in range(K+1):
            edge = {w-charge:c for w,c in wu[v][j].items()}
            exact = two_q(m,a,wu[u][j],wv[v][j],edge)
            assert not any(exact[1:])
            values.append(Q(exact[0],2))
        polynomial = sum(b*t**j/factorial(j) for j,b in enumerate(values))
        tail = 4*f*(4*t)**(K+1)/factorial(K+1)
        # e^(-4t)>=1/2, hence a rigorous rational lower bound on |Delta y|.
        lower = (abs(polynomial)-tail)/(2*f)
        assert lower >= s > 0
        leading = abs(values[R])*t**R/factorial(R)
        assert abs(polynomial-leading) <= leading/2 or abs(polynomial+leading) <= leading/2
        reports.append({'m':m,'f':f,'R':R,'gamma':str(gamma),'tau':str(t),
                        'claimed_margin':str(s),'rigorous_lower_enclosure':str(lower)})
    return reports


def inputs_and_predecessor():
    manifest = json.loads((OUT/'provenance.json').read_text())
    records = []
    for relative, digest in manifest['author_sha256'].items():
        assert sha256((OUT/relative).read_bytes()).hexdigest() == digest
        records.append({'path':relative,'sha256':digest})
    raw = (THEORY/manifest['source_path']).read_bytes()
    assert sha256(raw[:manifest['prior_source_length']]).hexdigest() == manifest['prior_source_sha256']
    start = raw.index(b'\n## 76.')+1
    end = raw.index('\n## 追加锚（本行以下为增补区）'.encode(),start)
    assert sha256(raw[start:end]).hexdigest() == manifest['section_76_sha256']
    records.append({'path':manifest['source_path'],'prior_source_sha256':manifest['prior_source_sha256'],
                    'section_76_sha256':manifest['section_76_sha256']})
    return records


def main():
    provenance = inputs_and_predecessor()
    walks = walk_checks()
    arithmetic = arithmetic_checks()
    for case in arithmetic['rank_search']:
        constants(case['m'],case['f'],case['R'])
    prefactors = prefactor_checks()
    finite = finite_time_checks()
    data = {'status':'PASS','pin':PIN,'provenance':provenance,
            'script_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
            'walks':walks,'arithmetic':arithmetic,'prefactors':prefactors,'finite_time':finite,
            'scope':'Finite exact corroboration; universal proofs in Theory section 76. No Lean/kernel claim.'}
    print(json.dumps(data,indent=2,sort_keys=True))


if __name__ == '__main__':
    main()
