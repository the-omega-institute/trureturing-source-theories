#!/usr/bin/env python3
"""Exact native higher-Bockstein replay; Python standard library only.

Reads the saved lower DAG and four literal upper trees. Does not invoke the
search program, a compiler, a service, or any manuscript/ledger writer.
Writes verification.json and static-witnesses.json beside this file.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
import gzip
import hashlib
import json
import time

HERE = Path(__file__).resolve().parent
PIN = '1105aa3e4ac98693e9ed570ce4c927d17914d563'
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
ROWS = ((0,1),(0,2),(2,1),(0,3),(3,1))
LENGTHS = (4,5,4,5)*5+(1,)*4
USED = (2,)*4+(3,2,2,3)*4+(0,)*4
OFFSETS = tuple(sum(LENGTHS[:q]) for q in range(24))
SCREEN = (0,1,2,3,0,2,3,0,1,3)
used = [0]*24
PREFIX = []
for q in range(20):
    PREFIX.append(OFFSETS[q]); used[q] += 1
for row in range(5):
    for kind in SCREEN[4:]:
        q = 4*row+kind
        if used[q] < USED[q]:
            PREFIX.append(OFFSETS[q]+used[q]); used[q] += 1
PREFIX = tuple(PREFIX)
assert tuple(used) == USED and len(PREFIX) == 48


def graph():
    edges, vertex = [], 8
    for row,(v,w) in enumerate(ROWS):
        for kind,length in enumerate((4,5,4,5)):
            layer = int(kind >= 2)
            path = [2*v+layer]+list(range(vertex,vertex+length-1))+[2*w+layer]
            vertex += length-1
            edges.extend(zip(path,path[1:]))
    edges.extend((2*v+1,2*v) for v in range(4))
    assert len(edges) == 94 and vertex == 78
    return tuple(edges)


EDGES = graph()


def current(horizontal, modulus=None):
    boundary, upper = [0]*4,[0]*4
    for q,x in enumerate(horizontal):
        v,w = ROWS[q//4]
        boundary[v] -= x; boundary[w] += x
        if q%4 < 2:
            upper[v] -= x; upper[w] += x
    assert all(x == 0 if modulus is None else x%modulus == 0 for x in boundary)
    out = tuple(horizontal)+tuple(-x for x in upper)
    return out if modulus is None else tuple(x%modulus for x in out)


def physical(c):
    return tuple(x for q,x in enumerate(c) for _ in range(LENGTHS[q]))


def gain(c):
    return sum(c[q] for q in range(20) if q%4 in (0,3))


def integral_lift(c,d):
    x,y = sum(c[4:8]),sum(c[12:16])
    h = []
    for row,total in enumerate((-x-y,x,x,y,y)):
        u,pp,ll = c[4*row:4*row+3]
        h.extend((u,pp,ll,total-u-pp-ll))
    lifted = current(h)
    assert tuple(v%d for v in lifted) == c
    boundary = [0]*78
    for (v,w),a in zip(EDGES,physical(lifted)):
        boundary[v] -= a; boundary[w] += a
    assert not any(boundary)
    return lifted


@cache
def fibre(d,delta):
    reports = (delta,)+(0,)*19
    out = {}
    def add(errors):
        h = [(a-errors.get(q,0))%d for q,a in enumerate(reports)]
        c = current(h,d)
        cost = sum(USED[q] for q in range(20) if h[q] != reports[q])
        assert cost in (2,4)
        out[c] = cost
    for i in range(4):
        add({i:delta})
    for i,j in combinations(range(4),2):
        for a in range(d):
            if a not in (0,delta):
                add({i:a,j:(delta-a)%d})
    for left,right in ((1,2),(3,4)):
        for i,j in product((1,2),repeat=2):
            add({4*left+i:delta,4*right+j:delta})
    assert len(out) == 6*d and Counter(out.values()) == {2:4,4:6*d-4}
    for c in out:
        integral_lift(c,d)
    return tuple(out.items())


def complete_word(c,delta):
    word = list(physical(c))
    for q in range(20):
        for segment in range(USED[q]):
            word[OFFSETS[q]+segment] = delta if q == 0 else 0
    return word


def shapes(all_detours=False):
    words = [current([0]*20)]
    for j in (1,2,3):
        h = [0]*20; h[0],h[j] = 1,-1
        words.append(current(h))
    for left,right in ((1,2),(3,4)):
        pairs = ((1,1),(1,2),(2,1),(2,2)) if all_detours else ((1,1),(1,2),(2,2))
        for i,j in pairs:
            h = [0]*20; h[0],h[4*left+i],h[4*right+j] = 1,-1,-1
            words.append(current(h))
    return tuple(words)


def prediction_groups(words):
    grouped = {}
    for q,n in enumerate(LENGTHS):
        cap = n-USED[q]
        raw = tuple(w[q] for w in words)
        vals = tuple(sorted(set(raw)))
        if not cap or len(vals) < 2:
            continue
        assert len(vals) == 2 and 0 in vals and vals[1]-vals[0] == 1
        pred = tuple(vals.index(a) for a in raw)
        grouped.setdefault(pred,[]).append((q,cap,vals))
    return tuple(grouped),tuple(tuple(g) for g in grouped.values())


def verify_lower():
    path = HERE/'lower-nine-certificate.json.gz'
    with gzip.open(path,'rt') as f:
        data = json.load(f)
    words = shapes()
    pred,groups = prediction_groups(words)
    limits = (2,)*4+(0,)*6
    labels = tuple(gain(w) for w in words)
    assert labels == (0,1,1,0,1,1,1,1,1,1)
    assert data['word_shapes'] == [list(w) for w in words]
    assert data['predictions'] == [list(p) for p in pred]
    assert data['limits'] == list(limits) and data['labels'] == list(labels)
    assert json.dumps(data['groups']) == json.dumps(groups)
    initial_caps = tuple(sum(n for q,n,v in g) for g in groups)

    def live(costs):
        return tuple(i for i in range(10) if costs[i] <= limits[i])
    def normalized(caps,costs,h):
        alive = live(costs)
        return [min(n,h) if len({pred[q][i] for i in alive})>1 else 0
                for q,n in enumerate(caps)]

    nodes = data['nodes']
    root = nodes[data['root']]
    assert root['caps'] == normalized(initial_caps,[0]*10,9)
    assert root['costs'] == [0]*10 and root['h'] == 9
    histogram = Counter()
    reached = {data['root']}
    for index,node in enumerate(nodes):
        caps,costs,h = node['caps'],node['costs'],node['h']
        alive = live(costs)
        assert len({labels[i] for i in alive}) == 2
        assert caps == normalized(caps,costs,h)
        histogram[h] += 1
        if 'pair_leaf' in node:
            i,j = node['pair_leaf']
            assert i in alive and j in alive and labels[i] != labels[j]
            assert h <= limits[i]-costs[i]+limits[j]-costs[j]
            assert 'branches' not in node
            continue
        assert h > 0
        branches = node['branches']
        assert len(branches) == len({q for q,a,ch in branches})
        assert {q for q,a,ch in branches} == {q for q,n in enumerate(caps) if n}
        for q,a,ch in branches:
            assert a in (0,1) and 0 <= ch < len(nodes)
            expected_caps = [n-(q == t) for t,n in enumerate(caps)]
            expected_costs = [min(limits[i]+1,c+(pred[q][i] != a))
                              for i,c in enumerate(costs)]
            child = nodes[ch]
            assert child['h'] == h-1 and child['costs'] == expected_costs
            assert child['caps'] == normalized(expected_caps,expected_costs,h-1)
            reached.add(ch)
    assert len(reached) == len(nodes)
    return dict(nodes=len(nodes),pair_leaves=sum('pair_leaf' in n for n in nodes),
                horizons=dict(sorted(histogram.items())),groups=len(groups),
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())


TREES = json.loads((HERE/'upper-ten-trees.json').read_text())


def verify_upper_trees():
    records = []
    all_words = shapes(True)
    for tree in TREES:
        observations = tree['prelude']
        live,limits = [],[]
        for i,w in enumerate(all_words):
            r = (2 if i<4 else 0)-sum(w[q] != a for q,a in observations)
            if r >= 0:
                live.append(w); limits.append(r)
        assert len(live) == 6
        assert tree['word_shapes'] == [list(w) for w in live]
        assert tree['limits'] == limits and tree['labels'] == [gain(w) for w in live]
        used = list(USED)
        for q,a in observations:
            used[q] += 1
        count,maxdepth = 0,0
        def check(index,used,costs,depth):
            nonlocal count,maxdepth
            count += 1; maxdepth = max(maxdepth,depth)
            n = tree['nodes'][index]
            alive = [i for i,c in enumerate(costs) if c <= limits[i]]
            if 'answer' in n:
                assert {gain(live[i]) for i in alive} <= {n['answer']}
                return
            q,segment,vals = n['q'],n['segment'],n['values']
            assert segment == used[q]+1 <= LENGTHS[q]
            assert len(vals) == 2 and 0 in vals and vals[1]-vals[0] == 1
            assert {w[q] for w in live} <= set(vals)
            used = used.copy(); used[q] += 1
            for a,ch in zip(vals,n['children']):
                newcost = [c+(w[q] != a) for c,w in zip(costs,live)]
                check(ch,used,newcost,depth+1)
        check(0,used,[0]*6,0)
        assert maxdepth <= 6 and count == len(tree['nodes'])
        # Check the full 6d fibre's exact prelude survivors, including order two.
        for d,delta in ((4,2),(8,2),(9,3),(16,4),(25,5)):
            expected = {tuple(delta*x%d for x in w):r for w,r in zip(live,limits)}
            actual = {}
            for c,cost in fibre(d,delta):
                r = 4-cost-sum(c[q] != a*delta%d for q,a in observations)
                if r >= 0:
                    actual[c] = r
            assert actual == expected
        records.append(dict(prelude=observations,nodes=count,maximum_finish=maxdepth))
    return records


def four_policy(word,modulus):
    trace = []
    def read(q,segment):
        pos = OFFSETS[q]+segment-1
        assert pos not in PREFIX and pos not in trace
        trace.append(pos)
        return word[pos]%modulus
    x = read(0,3)
    if x == 0:
        y = read(3,3)
        if y == 0: return 0,trace
        if read(3,4) != y: return 0,trace
        return (y if read(3,5) == y else 0),trace
    s = read(1,3)
    if s == -x%modulus:
        return (x if read(0,4) == x else 0),trace
    if s != 0: return 0,trace
    if read(2,3) != -x%modulus: return 0,trace
    return (x if read(2,4) == -x%modulus else 0),trace


def ten_policy(word,d,delta):
    used,trace = list(USED),[]
    live = dict(fibre(d,delta))
    def read(q,segment=None):
        if segment is not None:
            assert segment == used[q]+1
        assert used[q] < LENGTHS[q]
        pos = OFFSETS[q]+used[q]; used[q] += 1
        assert pos not in PREFIX and pos not in trace
        trace.append(pos)
        a = word[pos]%d
        for c in list(live):
            live[c] += c[q] != a
            if live[c] > 4:
                del live[c]
        assert live
        return a
    a = read(20)
    long_case = False
    if a not in (0,delta):
        read(21)
    elif a == 0:
        if read(0) == delta and read(1) == 0:
            vb = read(21); long_case = vb in (0,-delta%d)
    else:
        if read(2) == 0 and read(3) == 0:
            vb = read(21); long_case = vb in (0,-delta%d)
    if long_case:
        tree = TREES[2*int(a == delta)+int(vb == -delta%d)]
        idx = 0
        while 'answer' not in tree['nodes'][idx]:
            n = tree['nodes'][idx]
            reply = read(n['q'],n['segment'])
            # A third actual residue maps to branch zero. This only undercounts
            # its discrepancies; every genuine candidate remains represented.
            symbol = int(reply == n['values'][1]*delta%d)
            idx = n['children'][symbol]
        answer = tree['nodes'][idx]['answer']*delta%d
        assert {gain(c)%d for c in live} == {answer}
    else:
        assert len(trace)+sum(5-c for c in live.values())-1 <= 9
        while len(live)>1:
            q = next(q for q in range(24) if used[q]<LENGTHS[q] and
                     len({c[q] for c in live})>1)
            old = sum(5-c for c in live.values())
            read(q)
            assert sum(5-c for c in live.values()) < old
        answer = gain(next(iter(live)))%d
    assert len(trace) <= 10
    return answer,trace


class NeedRead(Exception):
    def __init__(self,pos): self.pos = pos


class PartialWord:
    def __init__(self,assigned): self.assigned = assigned
    def __getitem__(self,pos):
        if pos not in self.assigned: raise NeedRead(pos)
        return self.assigned[pos]


def exhaust_observable(policy,c,cost,d,delta):
    """Every observable legal adaptive transcript, completed to a static word.

    Unqueried errors can be removed (or padded outside the trace). At the next
    fresh read branch over the honest value and all actual other R values.
    This enumerates full-residue replies, not only mod-p corruption symbols.
    """
    honest = physical(c)
    count,maximum = 0,0
    assigned = {}
    def visit(left):
        nonlocal count,maximum
        try:
            answer,trace = policy(PartialWord(assigned))
        except NeedRead as need:
            pos = need.pos
            assert pos not in assigned and pos not in PREFIX
            assigned[pos] = honest[pos]
            visit(left)
            if left:
                for value in range(d):
                    if value != honest[pos]:
                        assigned[pos] = value
                        visit(left-1)
            del assigned[pos]
            return
        assert answer == gain(c)%policy.modulus
        count += 1; maximum = max(maximum,len(trace))
    visit(4-cost)
    return count,maximum


def lower_small_modulus(modulus):
    # The four-query lower pairs retain full R values, not just reductions.
    checked = 0
    for d,delta in ((8,4),(16,4),(27,9)):
        if d%modulus or delta%modulus: continue
        h0 = [0]*20; h1 = [0]*20
        h1[0],h1[1] = 1,-1
        g0 = [0]*20; g1 = [0]*20
        g0[0],g0[2] = delta,-delta
        g1[0],g1[2],g1[3] = delta,-1,1-delta
        pairs = [(current(h0,d),current(h1,d)),(current(g0,d),current(g1,d))]
        supports = [set(i for i,(a,b) in enumerate(zip(physical(x),physical(y))) if a!=b)
                    for x,y in pairs]
        assert not supports[0]&supports[1]
        for x,y in pairs:
            assert gain(x)%modulus == 0 and gain(y)%modulus == 1
            assert dict(fibre(d,delta))[x] == 2 and dict(fibre(d,delta))[y] == 4
        checked += 1
    return checked


def static_witness():
    d,delta = 4,2
    seen = {}
    fresh = tuple(i for i in range(94) if i not in PREFIX)
    maximum = 0
    for w in shapes():
        c = tuple(delta*x%d for x in w)
        cost = dict(fibre(d,delta))[c]
        honest = physical(c)
        base = complete_word(c,delta)
        for number in range(5-cost):
            for positions in combinations(fresh,number):
                word = base.copy()
                for pos in positions: word[pos] = (honest[pos]+delta)%d
                answer,trace = ten_policy(word,d,delta)
                assert answer == gain(c)%d
                maximum = max(maximum,len(trace))
                if len(trace)<10: continue
                key = tuple((pos,word[pos]) for pos in trace[:9])
                if key in seen and seen[key][0] != answer:
                    previous = seen[key]
                    worlds = []
                    for a,oldc,oldword,oldtrace in (previous,(answer,c,word,trace)):
                        padded = list(oldword)
                        actual = physical(oldc)
                        while sum(x!=y for x,y in zip(actual,padded)) < 4:
                            pos = next(i for i in fresh if i not in oldtrace and padded[i]==actual[i])
                            padded[pos] = (actual[pos]+1)%d
                        got,newtrace = ten_policy(padded,d,delta)
                        assert got == a and newtrace == oldtrace
                        worlds.append(dict(current=list(actual),word=padded,label=a,
                                           trace=oldtrace,substitutions=4))
                    assert [worlds[0]['word'][p] for p in PREFIX] == [worlds[1]['word'][p] for p in PREFIX]
                    assert [worlds[0]['word'][p] for p in trace[:9]] == [worlds[1]['word'][p] for p in trace[:9]]
                    return dict(d=d,delta=delta,j=2,common_first_nine=key,worlds=worlds)
                seen[key] = (answer,c,word,trace)
    raise AssertionError(('No tight static witness',maximum))


def main():
    started = time.monotonic()
    lower = verify_lower()
    trees = verify_upper_trees()
    print(json.dumps(dict(lower_dag=lower,upper_trees=trees)),flush=True)
    cases = []
    # All suffix replies on every queried original coordinate are enumerated.
    for p,k,delta in ((2,2,2),(2,3,2),(2,3,4),(2,4,4),
                      (2,4,8),(3,2,3),(3,2,6),(3,3,9),(5,2,5)):
        d = p**k
        t,value = 0,delta
        while value%p == 0: t += 1; value //= p
        record = dict(p=p,k=k,delta=delta,v=t,currents=6*d,tests=[])
        policy = lambda word: ten_policy(word,d,delta)
        policy.modulus = d
        n,mx = 0,0
        for c,cost in fibre(d,delta):
            count,maximum = exhaust_observable(policy,c,cost,d,delta)
            n += count; mx = max(mx,maximum)
        assert mx == 10
        record['tests'].append(dict(target_modulus=d,cap=10,observable_static_transcripts=n,maximum=mx))
        for j in range(1,t+1):
            q = p**j
            policy = lambda word,q=q: four_policy(word,q)
            policy.modulus = q
            n,mx = 0,0
            for c,cost in fibre(d,delta):
                count,maximum = exhaust_observable(policy,c,cost,d,delta)
                n += count; mx = max(mx,maximum)
            assert mx == 4
            record['tests'].append(dict(target_modulus=q,cap=4,observable_static_transcripts=n,maximum=mx))
        cases.append(record)
        print(json.dumps(record),flush=True)
    small_lower = sum(lower_small_modulus(q) for q in (2,3,4,8,9))
    witness = static_witness()
    (HERE/'static-witnesses.json').write_text(json.dumps(witness,indent=2)+'\n')
    files = ('upper-ten-trees.json','lower-nine-certificate.json.gz')
    result = dict(status='PASS',theory_pin=PIN,physical_edges=94,vertices=78,prefix_reads=48,
                  exact_caps={'1<=j<=v_p(delta)':4,'v_p(delta)<j<=k':10},
                  lower_certificate=lower,upper_finishes=trees,cases=cases,
                  small_regime_lower_pair_cases=small_lower,
                  static_exactly_four_witness=True,
                  hashes={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in files},
                  seconds=round(time.monotonic()-started,3),
                  limits='Finite replay corroborates the quantified proof; no Lean/kernel or official acceptance. Actual Bockstein map uses retained integral F, not a numerical reconstruction of ambient B2.')
    (HERE/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',seconds=result['seconds'],exact_caps=result['exact_caps'])),flush=True)


if __name__ == '__main__':
    main()
