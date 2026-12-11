"""Independent physical-edge certificate checker. No author-code imports.

Uses residual budgets rather than clipped costs, exact third-reply propagation,
and direct sparse prefix-fibre enumeration rather than the classified fibre.
"""
from collections import Counter, deque
from itertools import combinations, product
from pathlib import Path
import gzip
import hashlib
import json
import resource
import signal
import subprocess
import time

HERE = Path(__file__).resolve().parent
SRC = HERE.with_name('smith-higher-bockstein')
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = 'd35d051981b80385436547aebbb13f3040d42715'
resource.setrlimit(resource.RLIMIT_CPU, (120, resource.getrlimit(resource.RLIMIT_CPU)[1]))
def guard(signum, frame):
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 256*1024**2:
        raise MemoryError('256 MiB sampled RSS guard')
signal.signal(signal.SIGALRM, guard)
signal.setitimer(signal.ITIMER_REAL, .5, .5)
START = time.monotonic()

rows = ('ab', 'ac', 'cb', 'ad', 'db')
edges, paths, vertices = [], [], set()
for row in rows:
    for kind, size in zip('UPLQ', (4, 5, 4, 5)):
        layer = '+' if kind in 'UP' else '-'
        chain = [row[0]+layer] + [(row, kind, i) for i in range(1, size)] + [row[1]+layer]
        positions = []
        for tail, head in zip(chain, chain[1:]):
            positions.append(len(edges))
            edges.append((tail, head))
            vertices.update((tail, head))
        paths.append(tuple(positions))
for v in 'abcd':
    paths.append((len(edges),))
    edges.append((v+'-', v+'+'))
assert len(edges) == 94 and len(vertices) == 78

prefix = [path[0] for path in paths[:20]]
for row in range(5):
    occurrence = dict.fromkeys('UPLQ', 1)
    for kind in 'ULQUPQ':
        occurrence[kind] += 1
        if row == 0 and kind in 'UQ' and occurrence[kind] == 3:
            continue
        prefix.append(paths[4*row+'UPLQ'.index(kind)][occurrence[kind]-1])
assert len(prefix) == len(set(prefix)) == 48
used = [sum(e in prefix for e in path) for path in paths]
assert used == [2]*4+[3,2,2,3]*4+[0]*4
fresh = [e for e in range(94) if e not in prefix]

def boundary(word):
    b = dict.fromkeys(vertices, 0)
    for (tail, head), value in zip(edges, word):
        b[tail] -= value
        b[head] += value
    return b

def from_horizontal(horizontal, modulus=None):
    word = [0]*94
    for path, value in zip(paths, horizontal):
        for edge in path:
            word[edge] = value
    b = boundary(word)
    for i,v in enumerate('abcd'):
        word[90+i] = -b[v+'+']
    b = boundary(word)
    assert all(x == 0 if modulus is None else x%modulus == 0 for x in b.values())
    return tuple(word if modulus is None else (x%modulus for x in word))

def gain(word):
    return sum(word[paths[q][0]] for q in range(20) if q%4 in (0,3))

def shape(terms):
    h = [0]*20
    for q,value in terms:
        h[q] += value
    return from_horizontal(h)

basic = [shape(())]+[shape(((0,1),(q,-1))) for q in (1,2,3)]
detours = {}
for left,right in ((1,2),(3,4)):
    for first,second in product((1,2), repeat=2):
        detours[left,first,second] = shape(((0,1),(4*left+first,-1),(4*right+second,-1)))
lower_words = basic + [detours[left,i,j] for left in (1,3) for i,j in ((1,1),(1,2),(2,2))]
all_words = basic + list(detours.values())
labels = tuple(map(gain, lower_words))
assert labels == (0,1,1,0,1,1,1,1,1,1)
reports = [0]*94
for e in prefix:
    reports[e] = int(e in paths[0])
prefix_costs = [sum(w[e] != reports[e] for e in prefix) for w in lower_words]
assert prefix_costs == [2]*4+[4]*6

# Compute graph girth from the actual 94 undirected physical edges.
adj = {v:[] for v in vertices}
for a,b in edges:
    adj[a].append(b); adj[b].append(a)
girth = 95
for source in vertices:
    distance, parent, queue = {source:0}, {source:None}, deque([source])
    while queue:
        v = queue.popleft()
        for w in adj[v]:
            if w not in distance:
                distance[w], parent[w] = distance[v]+1,v
                queue.append(w)
            elif parent[v] != w:
                girth = min(girth, distance[v]+distance[w]+1)
assert girth == 9

# Read the compressed DAG once, bounded, without creating an expanded file.
with gzip.open(SRC/'lower-nine-certificate.json.gz', 'rb') as stream:
    packed = stream.read(2*1024**2+1)
assert len(packed) <= 2*1024**2
dag = json.loads(packed)
del packed
for compressed,physical in zip(dag['word_shapes'],lower_words):
    assert tuple(x for x,path in zip(compressed,paths) for _ in path) == physical
assert len(dag['word_shapes']) == 10

predictions, groups, group_positions = [], [], []
for q,path in enumerate(paths):
    unused = [e for e in path if e in fresh]
    if not unused: continue
    column = tuple(w[unused[0]] for w in lower_words)
    assert all(tuple(w[e] for w in lower_words) == column for e in unused)
    values = sorted(set(column))
    if len(values) == 1: continue
    assert len(values) == 2 and values[1]-values[0] == 1 and 0 in values
    bits = tuple(values.index(v) for v in column)
    if bits not in predictions:
        predictions.append(bits); groups.append([]); group_positions.append([])
    i = predictions.index(bits)
    groups[i].append([q,len(unused),values])
    group_positions[i].extend(unused)
assert dag['predictions'] == list(map(list,predictions))
assert dag['groups'] == groups
assert dag['labels'] == list(labels) and dag['limits'] == [2]*4+[0]*6
assert len(predictions) == 16 and sum(map(len,group_positions)) == 34
initial = [len(g) for g in group_positions]

def residual(node):
    assert len(node['costs']) == 10
    assert all(type(c) is int and 0 <= c <= (3 if i<4 else 1)
               for i,c in enumerate(node['costs']))
    return tuple((2 if i<4 else 0)-c for i,c in enumerate(node['costs']))

def normalize(capacities, budgets, horizon):
    live = [i for i,b in enumerate(budgets) if b >= 0]
    return [min(n,horizon) if len({predictions[g][i] for i in live}) > 1 else 0
            for g,n in enumerate(capacities)]

nodes = dag['nodes']
root = dag['root']
assert nodes[root]['h'] == 9 and residual(nodes[root]) == (2,)*4+(0,)*6
assert nodes[root]['caps'] == normalize(initial,residual(nodes[root]),9)
losing, histogram, leaf_count, edge_count = set(),Counter(),0,0
for index in sorted(range(len(nodes)),key=lambda i:nodes[i]['h']):
    node = nodes[index]
    h, caps, budgets = node['h'],node['caps'],residual(node)
    assert type(h) is int and 0 <= h <= 9
    assert len(caps) == 16 and all(type(n) is int and 0<=n<=initial[g] for g,n in enumerate(caps))
    assert caps == normalize(caps,budgets,h)
    live = [i for i,b in enumerate(budgets) if b>=0]
    assert {labels[i] for i in live} == {0,1}
    histogram[h] += 1
    if 'pair_leaf' in node:
        i,j = node['pair_leaf']
        assert i in live and j in live and labels[i] != labels[j]
        assert budgets[i]+budgets[j] >= h and 'branches' not in node
        leaf_count += 1
    else:
        assert h>0
        branches = node['branches']
        assert sorted(g for g,a,ch in branches) == [g for g,n in enumerate(caps) if n]
        for g,a,child in branches:
            assert a in (0,1) and child in losing
            next_budgets = tuple(max(-1,b-int(predictions[g][i] != a)) for i,b in enumerate(budgets))
            next_caps = caps.copy(); next_caps[g] -= 1
            assert nodes[child]['h'] == h-1 and residual(nodes[child]) == next_budgets
            assert nodes[child]['caps'] == normalize(next_caps,next_budgets,h-1)
            edge_count += 1
    losing.add(index)
reachable, stack = set(),[root]
while stack:
    i = stack.pop()
    if i in reachable: continue
    reachable.add(i)
    stack.extend(ch for g,a,ch in nodes[i].get('branches',()))
assert reachable == losing == set(range(len(nodes)))
lower_result = dict(nodes=len(nodes),edges=edge_count,pair_leaves=leaf_count,
                    horizons=dict(sorted(histogram.items())),physical_nonconstant_edges=34)
del dag,nodes,losing,reachable

# Verify the four physical finishing trees, including exact costs for OTHER.
trees = json.loads((SRC/'upper-ten-trees.json').read_text())
tree_results = []
for tree in trees:
    prelude_used = set(prefix)
    observations = []
    for q,answer in tree['prelude']:
        e = next(e for e in paths[q] if e not in prelude_used)
        prelude_used.add(e); observations.append((e,answer))
    survivors, budgets = [],[]
    for i,w in enumerate(all_words):
        remaining = (2 if i<4 else 0)-sum(w[e]!=a for e,a in observations)
        if remaining>=0: survivors.append(w); budgets.append(remaining)
    assert len(survivors) == 6 and tree['limits'] == budgets
    assert tree['labels'] == list(map(gain,survivors))
    assert [tuple(x for x,path in zip(w,paths) for _ in path) for w in tree['word_shapes']] == survivors
    visits, maximum, reached_nodes = [0],[0],set()
    def walk(index, already, remaining, depth):
        visits[0] += 1; maximum[0] = max(maximum[0],depth); reached_nodes.add(index)
        node = tree['nodes'][index]
        live = [i for i,r in enumerate(remaining) if r>=0]
        if 'answer' in node:
            assert all(gain(survivors[i]) == node['answer'] for i in live)
            return
        q,segment = node['q'],node['segment']
        assert 1<=segment<=len(paths[q])
        e = paths[q][segment-1]
        assert e not in already
        values = node['values']
        assert len(set(values)) == 2 and abs(values[1]-values[0]) == 1
        assert all(w[e] in values for w in survivors)
        for a,ch in zip(values+[None],node['children']+[node['children'][0]]):
            after = [r-int(a is None or w[e]!=a) for r,w in zip(remaining,survivors)]
            walk(ch,already|{e},after,depth+1)
    walk(0,prelude_used,budgets,0)
    assert len(reached_nodes) == len(tree['nodes']) and maximum[0]<=6
    tree_results.append(dict(nodes=len(reached_nodes),depth=maximum[0],ternary_visits=visits[0]))
assert [r['depth'] for r in tree_results] == [6,6,6,5]

# Exhaust all one/two changed-path prefix possibilities, then filter incidence.
# This does not use the author's three-family enumeration to construct the set.
def sparse_fibre(d,delta):
    found = {}
    target = [-delta,delta,0,0]
    incidence = [tuple((-1 if v==row[0] else 1 if v==row[1] else 0) for v in 'abcd') for row in rows]
    def add(changes):
        boundary_error = [sum(a*incidence[q//4][v] for q,a in changes)%d for v in range(4)]
        if boundary_error != [x%d for x in target]: return
        h = [delta]+[0]*19
        for q,a in changes: h[q] = (h[q]-a)%d
        w = from_horizontal(h,d)
        cost = sum(used[q] for q,a in changes)
        assert sum(w[e] != (delta if e in paths[0] else 0) for e in prefix) == cost
        # Independently construct an exact integral lift with actual vertex checks.
        x,y = sum(h[4:8]),sum(h[12:16])
        lifted_h = list(h)
        for row,total in enumerate((-x-y,x,x,y,y)):
            lifted_h[4*row+3] = total-sum(h[4*row:4*row+3])
        lift = from_horizontal(lifted_h)
        assert tuple(a%d for a in lift) == w
        found[w] = cost
    for q in range(20):
        for a in range(1,d): add(((q,a),))
    for i,j in combinations(range(20),2):
        if used[i]+used[j]>4: continue
        for a,b in product(range(1,d),repeat=2): add(((i,a),(j,b)))
    assert len(found) == 6*d and Counter(found.values()) == {2:4,4:6*d-4}
    return found

fibre_results = []
prelude_results = []
for d,delta in ((4,2),(8,2),(8,4),(9,6),(16,4),(27,9),(32,12),(49,7)):
    fibre = sparse_fibre(d,delta)
    for tree in trees:
        expected = {}
        for shape24,budget in zip(tree['word_shapes'],tree['limits']):
            w = tuple(delta*a%d for a,path in zip(shape24,paths) for _ in path)
            expected[w] = budget
        actual = {}
        for w,cost in fibre.items():
            r = 4-cost-sum(w[paths[q][used[q]]] != delta*a%d for q,a in tree['prelude'])
            if r>=0: actual[w] = r
        assert actual == expected
    fibre_results.append(dict(modulus=d,delta=delta,currents=len(fibre)))
    # All full-R observable prelude replies, with independently maintained
    # residual budgets. Short branches must have depth+W-1 <= 9.
    prelude_counts = Counter()
    def prelude_action(history,d=d,delta=delta):
        if not history: return 20
        a = history[0]
        if a not in (0,delta): return 21 if len(history)==1 else None
        if len(history)==1: return 0 if a==0 else 2
        if history[1] != (delta if a==0 else 0): return None
        if len(history)==2: return 1 if a==0 else 3
        if history[2] != 0: return None
        return 21 if len(history)==3 else None
    def check_prelude(history,candidates):
        q = prelude_action(history)
        if q is None:
            long = len(history)==4 and history[3] in (0,(-delta)%d)
            if long:
                tree = trees[2*int(history[0]==delta)+int(history[3]==(-delta)%d)]
                expected = {tuple(delta*a%d for a,path in zip(w,paths) for _ in path):r
                            for w,r in zip(tree['word_shapes'],tree['limits'])}
                assert candidates == expected
            else:
                assert len(history)+sum(r+1 for r in candidates.values())-1 <= 9
            prelude_counts['long' if long else 'short'] += 1
            return
        e = paths[q][used[q]]
        for reply in range(d):
            after = {w:r-int(w[e]!=reply) for w,r in candidates.items() if r-int(w[e]!=reply)>=0}
            if after: check_prelude(history+[reply],after)
    check_prelude([],{w:4-c for w,c in fibre.items()})
    prelude_results.append(dict(modulus=d,delta=delta,**prelude_counts))

# Independent reduced small-regime policy: every honest connector, all beta,
# and every observable zero-current corruption transcript with budget two.
small_results = []
def small_action(replies,q):
    if not replies: return (0,3),None
    x = replies[0]
    if x==0:
        if len(replies)==1: return (3,3),None
        y = replies[1]
        if y==0: return None,0
        if len(replies)==2: return (3,4),None
        if replies[2]!=y: return None,0
        if len(replies)==3: return (3,5),None
        return None,y if replies[3]==y else 0
    if len(replies)==1: return (1,3),None
    s = replies[1]
    if s==(-x)%q:
        if len(replies)==2: return (0,4),None
        return None,x if replies[2]==x else 0
    if s!=0: return None,0
    if len(replies)==2: return (2,3),None
    if replies[2]!=(-x)%q: return None,0
    if len(replies)==3: return (2,4),None
    return None,x if replies[3]==(-x)%q else 0

for q in (2,4,8,9,16,25,27):
    leaves,depths,connectors = [0],[],0
    def zero_transcripts(replies,budget,queried):
        query,answer = small_action(replies,q)
        if query is None:
            assert answer==0 and len(replies)<=4
            leaves[0] += 1; depths.append(len(replies)); return
        kind,segment = query
        e = paths[kind][segment-1]
        assert e not in prefix and e not in queried
        for reply in range(q) if budget else (0,):
            zero_transcripts(replies+[reply],budget-int(reply!=0),queried|{e})
    zero_transcripts([],2,set())
    for i,j in combinations(range(4),2):
        for beta in range(1,q):
            w = shape(((i,beta),(j,-beta)))
            replies,queried = [],set()
            while True:
                query,answer = small_action(replies,q)
                if query is None:
                    assert answer==gain(w)%q and len(replies)<=4
                    connectors += 1; break
                kind,segment = query
                e = paths[kind][segment-1]
                assert e not in prefix and e not in queried
                queried.add(e); replies.append(w[e]%q)
    small_results.append(dict(modulus=q,zero_transcripts=leaves[0],honest_connectors=connectors,max_zero_depth=max(depths)))

saved = json.loads((SRC/'verification.json').read_text())
rerun = json.loads((HERE/'rerun-verification.json').read_text())
saved.pop('seconds'); rerun.pop('seconds')
assert saved == rerun
assert (SRC/'static-witnesses.json').read_bytes() == (HERE/'rerun-static-witnesses.json').read_bytes()
witness = json.loads((SRC/'static-witnesses.json').read_text())
for world in witness['worlds']:
    current, word, trace = world['current'],world['word'],world['trace']
    assert all(x%4==0 for x in boundary(current).values())
    assert len(trace)==len(set(trace))==10 and not set(trace)&set(prefix)
    assert sum(x!=y for x,y in zip(current,word)) == 4
    assert gain(current)%4 == world['label']
    assert all(word[e] == (2 if e in paths[0] else 0) for e in prefix)
    assert [(e,word[e]) for e in trace[:9]] == [tuple(pair) for pair in witness['common_first_nine']]
    # Execute the independent long-branch policy on this fixed full word.
    own_trace, own_history = [],[]
    while (q := prelude_action(own_history,4,2)) is not None:
        e = paths[q][used[q]]
        own_trace.append(e); own_history.append(word[e])
    assert len(own_history)==4 and own_history[3] in (0,2)
    tree = trees[2*int(own_history[0]==2)+int(own_history[3]==2)]
    index = 0
    while 'answer' not in tree['nodes'][index]:
        node = tree['nodes'][index]
        e = paths[node['q']][node['segment']-1]
        assert e not in prefix and e not in own_trace
        own_trace.append(e)
        index = node['children'][int(word[e]==(2*node['values'][1])%4)]
    assert own_trace==trace and 2*tree['nodes'][index]['answer']%4==world['label']
assert len({w['label'] for w in witness['worlds']}) == 2

source_hashes = {}
manifest = json.loads((SRC/'artifacts.json').read_text())
artifact_hashes = {}
for name,record in manifest['files'].items():
    data = (SRC/name).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert len(data)==record['bytes'] and digest==record['sha256']
    artifact_hashes[name] = digest
for name in ('SHARED_EDGE_THETA_SMITH_READOUTS.md','SHARED_EDGE_THETA_SMITH_READOUTS_CONTINUATION_I.md'):
    relative = 'docs/develop/theory/'+name
    data = subprocess.check_output(['git','-C',str(REPO),'show',PIN+':'+relative],
                                   env={'PATH':'/usr/bin:/bin','GIT_NO_LAZY_FETCH':'1','GIT_OPTIONAL_LOCKS':'0'})
    assert data == (REPO/relative).read_bytes()
    source_hashes[relative] = hashlib.sha256(data).hexdigest()
signal.setitimer(signal.ITIMER_REAL,0)
result = dict(status='PASS',theory_pin=PIN,source_hashes=source_hashes,
              artifact_hashes=artifact_hashes,
              geometry=dict(vertices=78,edges=94,girth=girth,prefix=prefix),
              lower_dag=lower_result,upper_trees=tree_results,sparse_fibres=fibre_results,
              full_residue_preludes=prelude_results,small_regime=small_results,
              author_results_match=True,static_witness_match=True,
              max_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              rss_abort_budget_bytes=256*1024**2,rss_guard_seconds=.5,os_memory_rlimit=False,
              seconds=time.monotonic()-START)
(HERE/'independent-result.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result),flush=True)
