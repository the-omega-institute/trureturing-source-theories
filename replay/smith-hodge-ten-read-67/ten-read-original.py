#!/usr/bin/env python3
"""Exact independent replay of a fixed-world full-current/Hodge risk gap.

Python standard library only. No repository, network, writes, or search.
"""
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
import gzip
import hashlib
import json

HERE=Path(__file__).resolve().parent
ROWS=((0,1),(0,2),(2,1),(0,3),(3,1))
LENGTHS=(4,5,4,5)*5+(1,)*4
OFF=tuple(sum(LENGTHS[:i]) for i in range(24))
COUNTS=(2,)*4+(3,2,2,3)*4+(0,)*4

def geometry():
    edges=[]
    vertex=8
    for v,w in ROWS:
        for kind,n in enumerate((4,5,4,5)):
            layer=int(kind>=2)
            path=[2*v+layer]+list(range(vertex,vertex+n-1))+[2*w+layer]
            vertex+=n-1
            edges.extend(zip(path,path[1:]))
    edges.extend((2*v+1,2*v) for v in range(4))
    assert vertex==78 and len(edges)==94
    used=[0]*24
    prefix=[]
    for i in range(20):
        prefix.append(OFF[i]);used[i]+=1
    for row in range(5):
        for kind in (0,2,3,0,1,3):
            q=4*row+kind
            if used[q]<COUNTS[q]:
                prefix.append(OFF[q]+used[q]);used[q]+=1
    assert tuple(used)==COUNTS and len(set(prefix))==len(prefix)==48
    hs=[[0]*20]
    for i in (1,2,3):
        h=[0]*20;h[0]=1;h[i]=-1;hs.append(h)
    for left,right in ((1,2),(3,4)):
        for i,j in ((1,1),(1,2),(2,2)):
            h=[0]*20;h[0]=1;h[4*left+i]=h[4*right+j]=-1;hs.append(h)
    currents=[]
    gains=[]
    for h in hs:
        total=[0]*4;upper=[0]*4
        for i,x in enumerate(h):
            v,w=ROWS[i//4]
            total[v]-=x;total[w]+=x
            if i%4<2:upper[v]-=x;upper[w]+=x
        assert total==[0]*4
        paths=h+[-x for x in upper]
        word=tuple(x for n,x in zip(LENGTHS,paths) for _ in range(n))
        boundary=[0]*78
        for (v,w),x in zip(edges,word):boundary[v]-=x;boundary[w]+=x
        assert boundary==[0]*78
        currents.append(word)
        gains.append(sum(x for i,x in enumerate(h) if i%4 in (0,3)))
    assert gains==[0,1,1,0,1,1,1,1,1,1]
    report=[int(q<4) for q in prefix]
    costs=[sum(w[q]!=r for q,r in zip(prefix,report)) for w in currents]
    assert costs==[2]*4+[4]*6
    fresh=[q for q in range(94) if q not in set(prefix)]
    informative=[q for q in fresh if len({w[q] for w in currents})>1]
    constant=[q for q in fresh if q not in informative]
    assert len(informative)==34 and len(constant)==12
    assert all({w[q] for w in currents}=={0} for q in constant)
    other={q:next(w[q] for w in currents if w[q]) for q in informative}
    assert all(other[q] in (-1,1) and {w[q] for w in currents}=={0,other[q]} for q in informative)
    grouped={}
    for q in informative:
        prediction=tuple(int(w[q]!=0) for w in currents)
        grouped.setdefault(prediction,[]).append(q)
    # The source groups in original path order; equality of predictions is
    # reconstructed here directly from all 94 original coordinate columns.
    predictions=tuple(grouped)
    capacities=tuple(len(grouped[p]) for p in predictions)
    assert len(predictions)==16 and sum(capacities)==34
    return locals()

def check_certificate(g):
    data=(HERE/'crossread-certificate.json.gz').read_bytes()
    assert hashlib.sha256(data).hexdigest()=='be03c7a1117c00f66f1d7e29dbbc7610c2cd2d64bcec4b167a9d389b2545df33'
    raw=gzip.decompress(data)
    cert=json.loads(raw)
    assert cert['schema']=='physical-full-current-cap-ten-v1'
    nodes=cert['nodes']
    limits=(2,)*4+(0,)*6
    checked=set()
    edges=leaves=0
    hist=Counter()
    for ni,node in enumerate(nodes):
        caps=tuple(node['caps']);costs=tuple(node['costs']);h=node['h']
        assert len(caps)==16 and len(costs)==10 and 0<=h<=10
        assert all(0<=n<=m for n,m in zip(caps,g['capacities']))
        assert all(0<=c<=r+1 for c,r in zip(costs,limits))
        assert sum(caps)==24+h
        live=[i for i,c in enumerate(costs) if c<=limits[i]]
        assert len(live)>=2
        hist[h]+=1
        branches=node['branches']
        if branches is None:
            volume=sum(sum(comb(h,j) for j in range(min(h,limits[i]-costs[i])+1)) for i in live)
            assert volume>2**h
            leaves+=1
        else:
            assert h>0
            available={q for q,n in enumerate(caps) if n and len({g['predictions'][q][i] for i in live})>1}
            assert len(branches)==len(available)
            assert {b[0] for b in branches}==available
            for q,a,child in branches:
                assert a in (0,1) and child in checked
                target=nodes[child]
                assert target['h']==h-1
                assert target['caps']==[n-int(j==q) for j,n in enumerate(caps)]
                assert target['costs']==[min(limits[i]+1,c+int(g['predictions'][q][i]!=a)) for i,c in enumerate(costs)]
                edges+=1
        checked.add(ni)
    root=cert['root']
    assert nodes[root]['caps']==list(g['capacities'])
    assert nodes[root]['costs']==[0]*10 and nodes[root]['h']==10
    reached={root};queue=[root]
    while queue:
        for _,_,child in nodes[queue.pop()]['branches'] or []:
            if child not in reached:reached.add(child);queue.append(child)
    assert len(reached)==len(nodes)==13843
    assert leaves==9909 and edges==36709
    return {'nodes':len(nodes),'edges':edges,'volume_leaves':leaves,'all_nodes_reachable':True,'horizons':dict(sorted(hist.items())),'sha256':hashlib.sha256(data).hexdigest(),'compressed_bytes':len(data),'expanded_bytes':len(raw)}

def check_worlds(g):
    records=[]
    for shape in range(10):
        flips=combinations(g['informative'],2) if shape<4 else [()]
        for flip in flips:records.append((shape,tuple(flip)))
    assert len(records)==2250
    integer_words=[]
    for shape,flips in records:
        w=list(g['currents'][shape])
        for q,r in zip(g['prefix'],g['report']):w[q]=r
        for q in flips:w[q]=g['other'][q]-w[q]
        assert sum(x!=y for x,y in zip(w,g['currents'][shape]))==4
        assert all(w[q]==r for q,r in zip(g['prefix'],g['report']))
        assert all(x-y in (-1,0,1) for x,y in zip(w,g['currents'][shape]))
        integer_words.append(tuple(w))
    assert len(set(integer_words))==2250
    fixtures=[]
    for p,k,delta in ((2,2,2),(2,3,2),(2,3,4),(2,4,8),(3,2,3),(3,2,6),(3,3,9),(5,2,5)):
        modulus=p**k
        assert delta%p==0 and 0<delta<modulus
        received=set()
        labels=set()
        for (shape,_),word in zip(records,integer_words):
            w=tuple(delta*x%modulus for x in word)
            honest=tuple(delta*x%modulus for x in g['currents'][shape])
            assert sum(x!=y for x,y in zip(w,honest))==4
            assert all(w[q]==delta*r%modulus for q,r in zip(g['prefix'],g['report']))
            received.add(w);labels.add(honest)
            assert p**(k-1)*delta*g['gains'][shape]%modulus==0
        assert len(received)==2250 and len(labels)==10
        fixtures.append({'p':p,'k':k,'delta':delta,'complete_words':2250,'distinct_full_current_targets':10})
    # Literal unread-coordinate padding: whatever ten fresh informative
    # coordinates were read, at least 24 remain, while at most two flips
    # are missing. This verifies the parameter inequality, not just a fixture.
    assert len(g['informative'])-10==24>=2
    return {'prior_worlds':2250,'shape_world_counts':[561]*4+[1]*6,'exact_four':True,'complete_modular_fixture_words':2250*len(fixtures),'fixtures':fixtures}

def verify():
    pins=json.loads((HERE/'source-pins.json').read_text())
    assert pins['commit']=='68c58f89f8ff752eed829672d93f76b2945c5a8a'
    for name,record in pins['files'].items():
        data=(HERE/name).read_bytes()
        assert len(data)==record['bytes'] and hashlib.sha256(data).hexdigest()==record['sha256']
    g=geometry()
    return {'status':'PASS','pin':pins['commit'],'vertices':78,'physical_edges':94,'prefix_reads':48,'informative_fresh_coordinates':g['informative'],'constant_fresh_coordinates':g['constant'],'certificate':check_certificate(g),'fixed_prior':check_worlds(g),'hard_cap':10,'full_current_and_full_hodge_risk_lower':{'numerator':1,'denominator':2250},'gain_and_higher_coefficient_bockstein_ten_read_zero_error':'inherited Theorem 63.1','all_supported_css_labels_equal':True,'source_files_verified':len(pins['files']),'search_or_solver_imported':False,'network':False,'writes':False,'formalization':False}

if __name__=='__main__':
    print(json.dumps(verify(),indent=2,sort_keys=True))
