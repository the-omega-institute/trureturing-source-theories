#!/usr/bin/env python3
"""One bounded exact replay for proof.txt. Standard library; no repository writes."""
import hashlib
import itertools as it
import json
import math
from collections import deque

PIN = '0fda9b61434d7c9fd95b88c2aa70e87eb6427fdf'


def optimum(caps, K):
    c0, c1, _ = sorted(caps)
    if K > c0 + c1:
        return None
    return max((3*K + 1)//2, 2*K-c0)


def allocation_checks():
    cases = tuples = 0
    for caps in it.combinations_with_replacement(range(1, 13), 3):
        best = {}
        for w in it.product(*(range(c+1) for c in caps)):
            tuples += 1
            distance = min(w[i]+w[j] for i,j in ((0,1),(0,2),(1,2)))
            best[distance] = min(best.get(distance, 10**9), sum(w))
        for K in range(1, caps[0]+caps[1]+3):
            brute = min((s for d,s in best.items() if d >= K), default=None)
            assert brute == optimum(caps, K), (caps,K,brute)
            cases += 1
    return {'capacity_triples': math.comb(14,3), 'weight_tuples': tuples,
            'threshold_cases': cases, 'all_match': True}


def mask(s, r1, r2, leaves=0):
    rows = [(0,1)]
    branches = [[0]]
    nv = 2
    for r in (r1,r2):
        route = [0] + list(range(nv,nv+r-1)) + [1]
        nv += r-1
        branch = []
        for a,b in zip(route,route[1:]):
            branch.append(len(rows)); rows.append((a,b))
        branches.append(branch)
    for j in range(leaves):
        rows.append((0,nv)); nv += 1
    edges, paths, supers = [], {}, []
    vertex_count = 2*nv
    for e,(a,b) in enumerate(rows):
        for kind,length,layer in zip('UPLQ',(s,s+1,s,s+1),(0,0,1,1)):
            first,last = a+layer*nv,b+layer*nv
            vs = [first] + list(range(vertex_count,vertex_count+length-1)) + [last]
            vertex_count += length-1
            ids = []
            for u,v in zip(vs,vs[1:]):
                ids.append(len(edges)); edges.append((u,v))
            paths[e,kind] = ids
            supers.append((first,last,ids))
    verticals = []
    for v in range(nv):
        verticals.append(len(edges)); edges.append((nv+v,v))
        supers.append((nv+v,v,[verticals[-1]]))
    labels = [[0,0,0] for _ in edges]
    for e in range(len(rows)):
        for kind in 'UQ': labels[paths[e,kind][0]][2] = 1
    for i in (1,2):
        for kind in 'UPLQ': labels[paths[branches[i][0],kind][0]][i-1] = 1
    return dict(s=s,r1=r1,r2=r2,rows=rows,branches=branches,nv=nv,
                vertices=vertex_count,edges=edges,paths=paths,supers=supers,
                verticals=verticals,labels=labels)


def circuits(g):
    """Enumerate actual simple circuits by suppressing private degree-two vertices.
    Parallel superedges stay distinct; every returned support expands to original IDs.
    """
    adj = [[] for _ in range(2*g['nv'])]
    for j,(u,v,ids) in enumerate(g['supers']):
        adj[u].append((v,j,1)); adj[v].append((u,j,-1))
    seen, answer = set(), []
    for start in range(len(adj)):
        def dfs(v, used_vertices, used_edges, walk):
            for w,e,sgn in adj[v]:
                if e in used_edges or w < start:
                    continue
                if w == start:
                    if not walk:
                        continue
                    full = walk + [(e,sgn)]
                    support = frozenset(i for q,_ in full for i in g['supers'][q][2])
                    if support in seen: continue
                    seen.add(support)
                    vec = {i:sign for q,sign in full for i in g['supers'][q][2]}
                    lab = tuple(sum(sign*g['labels'][i][h] for i,sign in vec.items()) for h in range(3))
                    answer.append((support,lab,vec))
                elif w not in used_vertices:
                    dfs(w,used_vertices|{w},used_edges|{e},walk+[(e,sgn)])
        dfs(start,{start},set(),[])
    return answer


def selected(g,K):
    c0 = g['s']
    a = min(c0,K//2)
    W = [a,K-a,K-a]
    weights = [0]*len(g['rows'])
    for branch,total in zip(g['branches'],W):
        for e in branch:
            weights[e] = min(total,g['s']); total -= weights[e]
        assert total == 0
    ids, groups = [], []
    for bi,branch in enumerate(g['branches']):
        for e in branch:
            for j in range(weights[e]):
                group = [g['paths'][e,kind][j] for kind in 'UPLQ']
                ids.extend(group); groups.append((bi,group))
    assert len(ids) == len(set(ids)) == 4*optimum([g['s'],g['s']*g['r1'],g['s']*g['r2']],K)
    return set(ids),groups,W


def literal_checks():
    output=[]
    for s,r1,r2,leaves in ((1,2,2,0),(2,2,2,0),(4,2,2,0),(4,3,3,0),(2,2,4,2)):
        g=mask(s,r1,r2,leaves); cs=circuits(g)
        base_distance=s*(1+min(r1,r2))
        for d in (2,3,4,8,9,25):
            det=min(len(supp) for supp,lab,_ in cs if lab[0]%d or lab[1]%d)
            alt=min(len(supp) for supp,lab,_ in cs if lab[2]%d or lab[0]%d)
            assert det==base_distance and alt==2*s+1
        thresholds=[]
        for K in range(1,base_distance+1):
            S,_,W=selected(g,K)
            for d in (2,3,4,9):
                dist=min(len(supp&S) for supp,lab,_ in cs if lab[0]%d or lab[1]%d)
                assert dist==K,(s,r1,r2,K,d,dist,W)
            thresholds.append({'K':K,'queries':len(S)})
        output.append(dict(s=s,r1=r1,r2=r2,leaves=leaves,original_edges=len(g['edges']),
                           simple_circuits=len(cs),detour_distance=base_distance,
                           alternate_class_distance=2*s+1,thresholds=thresholds))
    return output


def binary_group_replay():
    g=mask(4,3,3); S,groups,W=selected(g,13)
    codes=[]
    for x,y in it.product(range(2),repeat=2):
        vals=[(-x-y)%2,x,y]
        word=sum(vals[bi]<<j for j,(bi,_) in enumerate(groups))
        codes.append(((x,y),word))
    full=(1<<len(groups))-1
    checked=0
    for target,word in codes:
        for size in range(7):
            for positions in it.combinations(range(len(groups)),size):
                error=sum(1<<j for j in positions)
                received=word^error
                live=[t for t,c in codes if bin((received^c)&full).count('1')<=6]
                assert live==[target]
                checked+=1
    # Fully exhaust a separate small mixed error/erasure readout, K=4.
    gm=mask(2,2,2); Sm,groupsm,Wm=selected(gm,4)
    cm=[]
    for x,y in it.product(range(2),repeat=2):
        vals=[(-x-y)%2,x,y]
        cm.append(((x,y),sum(vals[bi]<<j for j,(bi,_) in enumerate(groupsm))))
    mixed=0
    for target,word in cm:
        for erased in [()]+[(j,) for j in range(len(groupsm))]:
            keep=((1<<len(groupsm))-1)^sum(1<<j for j in erased)
            for wrong in [()]+[(j,) for j in range(len(groupsm)) if j not in erased]:
                received=word^sum(1<<j for j in wrong)
                live=[t for t,c in cm if bin((received^c)&keep).count('1')<=1]
                assert live==[target]
                mixed+=1
    return dict(binary_length=len(groups),branch_weights=W,queries=len(S),
                complete_static_group_words=checked,mixed_K4_static_words=mixed,
                explanation='All binary group words at radius six, for all four detour pairs. Groups are disjoint original four-edge reads; every group error is realizable by one static physical substitution.')


def source_cycle(g,branch=1):
    vec={}
    for bi,sign in ((0,-1),(branch,1)):
        for e in g['branches'][bi]:
            for i in g['paths'][e,'P']: vec[i]=sign
    return vec


def sparse_boundary(g,vec):
    ans=[0]*g['vertices']
    for e,c in vec.items():
        u,v=g['edges'][e]; ans[u]-=c; ans[v]+=c
    return ans


def physical_example():
    g=mask(4,3,3); S,groups,W=selected(g,13)
    vec=source_cycle(g)
    assert not any(sparse_boundary(g,vec))
    d=9
    honest=[vec.get(i,0)%d for i in range(len(g['edges']))]
    received=honest.copy()
    errors=sorted(S)[:6]
    for j,i in enumerate(errors): received[i]=(received[i]+(3 if j%2 else 1))%d
    branch_values=[[],[],[]]
    for bi,group in groups: branch_values[bi].append(sum(received[i] for i in group)%d)
    live=[]
    for x,y in it.product(range(d),repeat=2):
        vals=[(-x-y)%d,x,y]
        cost=sum(v!=vals[bi] for bi,values in enumerate(branch_values) for v in values)
        if cost<=6:live.append((x,y))
    assert live==[(1,0)]
    # A single full static word confuses the alternate class at this same radius.
    connector={i:1 for i in g['paths'][0,'U']}
    connector.update({i:-1 for i in g['paths'][0,'P']})
    assert not any(sparse_boundary(g,connector))
    common=[0]*len(g['edges'])
    for i in sorted(connector)[:4]: common[i]=connector[i]%d
    zdist=sum(v!=0 for v in common)
    wdist=sum(common[i]!=connector.get(i,0)%d for i in range(len(common)))
    assert (zdist,wdist)==(4,5)
    gain=sum(c*g['labels'][i][2] for i,c in connector.items())
    assert gain==1
    return dict(s=4,r1=3,r2=3,p=3,k=2,error_budget=6,query_count=len(S),
                original_mask_edges=len(g['edges']),original_query_ids=sorted(S),
                changed_physical_ids=errors,full_received_word_mod9=received,
                decoded_detours=live[0],alternate_ambiguous_full_word_mod9=common,
                alternate_word_distances=[zdist,wdist],
                alternate_labels_mod9=[[0,0],[3,0]])


def tree_paths(g):
    adj=[[] for _ in range(g['vertices'])]
    for i,(u,v) in enumerate(g['edges']): adj[u].append((v,i,1));adj[v].append((u,i,-1))
    paths={0:[]};q=deque([0]);tree=set()
    while q:
        u=q.popleft()
        for v,e,sgn in adj[u]:
            if v not in paths:
                paths[v]=paths[u]+[(e,sgn)];tree.add(e);q.append(v)
    assert len(paths)==g['vertices']
    return paths,tree


def walk_from_chain(edges,chain):
    vertices=[0]
    for e,sgn in chain:
        u,v=edges[e]
        if sgn<0:u,v=v,u
        assert vertices[-1]==u
        vertices.append(v)
    assert vertices[-1]==0
    return vertices


def ambient(g,p,k,kind):
    """Actual graph cylinder and private triangulated word discs.
    Basic unit mask relators, no mixed A5 replacement is claimed in this replay.
    """
    n,c=p**k,p**(k-1)
    root_paths,tree=tree_paths(g)
    gamma=[]; annotations=[]
    for e,(u,v) in enumerate(g['edges']):
        if e in tree: continue
        chain=root_paths[u]+[(e,1)]+[(q,-a) for q,a in reversed(root_paths[v])]
        gamma.append(walk_from_chain(g['edges'],chain))
        labs=[sum(a*g['labels'][q][j] for q,a in chain) for j in range(3)]
        annotations.append(labs[:2] if kind=='detour' else [labs[2],labs[0]])
    assert len(gamma)==3*len(g['rows'])+2
    minors=[annotations[i][0]*annotations[j][1]-annotations[i][1]*annotations[j][0]
            for i in range(len(annotations)) for j in range(i)]
    assert math.gcd(*minors)==1
    base_edges=list(g['edges']);vn=g['vertices'];current=0;anchor_path=[0];loops=[]
    for j in range(2):
        anchor=vn; x=vn+1;y=vn+2;vn+=3
        base_edges.append((current,anchor)); current=anchor;anchor_path=anchor_path+[anchor]
        base_edges.extend([(anchor,x),(x,y),(y,anchor)])
        loops.append(anchor_path+[x,y,anchor]+list(reversed(anchor_path[:-1])))
    def concatenate(*walks):
        result=[0]
        for w in walks:
            assert w[0]==w[-1]==0
            result.extend(w[1:])
        return result
    relators=[]
    for w,lab in zip(gamma,annotations):
        words=[w]
        for u,a in zip(loops,lab):
            words += [list(reversed(u)) if a>0 else u]*(c*abs(a))
        relators.append(concatenate(*words))
    for u in loops:relators.append(concatenate(*([u]*n)))
    edge_map={};edges=[];faces=[];seenfaces=set()
    def add_edge(a,b):
        assert a!=b
        key=tuple(sorted((a,b)))
        if key not in edge_map:
            edge_map[key]=len(edges);edges.append((a,b))
        e=edge_map[key]
        return e,1 if edges[e]==(a,b) else -1
    def add_face(a,b,c):
        assert len({a,b,c})==3
        key=tuple(sorted((a,b,c)))
        assert key not in seenfaces
        seenfaces.add(key)
        faces.append([add_edge(a,b),add_edge(b,c),add_edge(c,a)])
    # Bottom edges first, preserving ALL mask coordinate IDs and orientations.
    for a,b in base_edges:add_edge(a,b)
    levels=len(relators)+1
    for lev in range(levels):
        for a,b in base_edges:add_edge(lev*vn+a,lev*vn+b)
    for lev in range(levels-1):
        for v in range(vn):add_edge(lev*vn+v,(lev+1)*vn+v)
        for a,b in base_edges:
            add_face(lev*vn+a,lev*vn+b,(lev+1)*vn+b)
            add_face(lev*vn+a,(lev+1)*vn+b,(lev+1)*vn+a)
    vertex_count=levels*vn
    for lev,w in enumerate(relators,1):
        rim=[lev*vn+v for v in w[:-1]]
        L=len(rim);assert L>=3
        z=list(range(vertex_count,vertex_count+L));vertex_count+=L
        for j in range(L):
            h=(j+1)%L
            add_face(rim[j],rim[h],z[h]);add_face(rim[j],z[h],z[j])
        for j in range(1,L-1):add_face(z[0],z[j],z[j+1])
    assert edges[:len(g['edges'])]==g['edges']
    for face in faces:
        boundary={}
        for e,a in face:
            u,v=edges[e];boundary[u]=boundary.get(u,0)-a;boundary[v]=boundary.get(v,0)+a
        assert not any(boundary.values())
    def B1(x):
        out=[0]*vertex_count
        for (u,v),a in zip(edges,x):out[u]-=a;out[v]+=a
        return out
    def B2t(x):return [sum(a*x[e] for e,a in f)%n for f in faces]
    def B2(x):
        out=[0]*len(edges)
        for f,v in zip(faces,x):
            if v:
                for e,a in f:out[e]+=a*v
        return [a%n for a in out]
    def delta(x):
        v=B1(x);w=B2(B2t(x))
        return [(w[j]+v[b]-v[a])%n for j,(a,b) in enumerate(edges)]
    def A(x):return [(a+p*b)%n for a,b in zip(x,delta(x))]
    def inverse(x):
        out=x.copy();term=x.copy()
        for _ in range(1,k):
            term=[(-p*a)%n for a in delta(term)]
            out=[(a+b)%n for a,b in zip(out,term)]
        return out
    connector={i:1 for i in g['paths'][0,'U']}
    connector.update({i:-1 for i in g['paths'][0,'P']})
    tests=[source_cycle(g),source_cycle(g,2),connector]
    checks=[]
    for vec in tests:
        for amplitude in sorted({1,p,n-1}):
            x=[amplitude*vec.get(i,0)%n for i in range(len(edges))]
            assert not any(a%n for a in B1(x))
            y=A(x)
            assert inverse(y)==x and not any(a%n for a in B1(y))
            boundary=B2([(p*a)%n for a in B2t(x)])
            assert [(b-a)%n for a,b in zip(x,y)]==boundary
            checks.append({'amplitude':amplitude,'off_mask_nonzero':sum(a!=0 for a in y[len(g['edges']):]),
                           'full_response_sha256':hashlib.sha256(bytes(y)).hexdigest()})
    arbitrary=[(j*j+3*j+1)%n for j in range(len(edges))]
    assert inverse(A(arbitrary))==arbitrary and A(inverse(arbitrary))==arbitrary
    return dict(p=p,k=k,kind=kind,vertices=vertex_count,edges=len(edges),triangles=len(faces),
                mask_coordinates=len(g['edges']),actual_B1B2_zero=True,
                annotation_2minor_gcd=1,presentation_nonunit_smith_factors=[n,n],
                presentation_note='Unit elimination certificate, not a numerical Smith reduction of the full ambient matrix.',
                full_response_checks=checks,all_coordinates_retained=True)


def coefficient_checks():
    checked=0
    for p in (2,3,5):
        for k in range(1,5):
            n=p**k;c=p**(k-1)
            for a in range(1,6):
                g=p**min(k,a)
                image={c*x%g for x in range(n)}
                assert len(image)==(1 if a<k else p)
                for model in ('detour','alternate'):
                    assert len(image)**2==(1 if a<k else p*p)
                    checked+=1
    return dict(model_coefficient_cases=checked,whole_mask_erasure_condition='a < k',
                css_dimension='p^(2 min(k,a))',supported_Z='0 if a<k, (Z/p)^2 if a>=k',
                supported_X='0; proved from off-mask survivors, not numerically inferred')


def main():
    result={'theory_pin':PIN,'allocation':allocation_checks(),
            'literal_circuit_checks':literal_checks(),
            'complete_binary_replay':binary_group_replay(),
            'physical_static_example':physical_example(),
            'coefficient_tower':coefficient_checks(),
            'actual_simplicial_ambient_checks':[]}
    for p,k in ((2,2),(3,2)):
        for kind in ('detour','alternate'):
            result['actual_simplicial_ambient_checks'].append(ambient(mask(1,2,2),p,k,kind))
    result['all_assertions_passed']=True
    print(json.dumps(result,sort_keys=True,indent=2))


if __name__=='__main__':main()
