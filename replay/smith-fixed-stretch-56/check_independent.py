"""Independent bounded audit. Python standard library; no author-code imports.

The universal arguments are in the published manuscript. This checker also
reduces ACTUAL triangle boundaries integrally after contracting a graph tree.
"""
from collections import defaultdict, deque
from itertools import product, combinations, combinations_with_replacement
from math import gcd, ceil
import heapq
import json


def optimization():
    cases = 0
    for caps in combinations_with_replacement(range(1, 9), 3):
        feasible = list(product(*(range(c+1) for c in caps)))
        for threshold in range(1, caps[0]+caps[1]+3):
            costs = [sum(w) for w in feasible
                     if all(w[i]+w[j] >= threshold for i,j in combinations(range(3),2))]
            expected = (max(ceil(3*threshold/2), 2*threshold-caps[0])
                        if threshold <= caps[0]+caps[1] else None)
            assert min(costs, default=None) == expected
            cases += 1
    # Hyperplane row distance: no division, including nonunits over composite rings.
    hyperplanes = 0
    for d in (2,3,4,6):
        for counts in product(range(3), repeat=4):
            costs = [10**6]*d
            for values in product(range(d), repeat=4):
                total = sum(values)%d
                costs[total] = min(costs[total], sum(n for n,v in zip(counts,values) if v))
            assert costs[0] == 0 and all(v == min(counts) for v in costs[1:])
            # The same result descends to each nontrivial divisor target.
            for r in range(2,d+1):
                if d%r == 0:
                    assert min(costs[v] for v in range(d) if v%r) == min(counts)
            hyperplanes += 1
    branch_cases=0
    for d in (2,3,4,6):
        for weights in product(range(5),repeat=3):
            for r in range(2,d+1):
                if d%r:continue
                actual=min(sum(w for w,v in zip(weights,((-x-y)%d,x,y)) if v)
                           for x,y in product(range(d),repeat=2) if x%r or y%r)
                assert actual==min(weights[i]+weights[j] for i,j in combinations(range(3),2))
                branch_cases+=1
    return dict(capped_cases=cases, hyperplane_cases=hyperplanes,
                branch_quotient_hyperplane_cases=branch_cases)


def mask(s=1, lengths=(1,2,2)):
    source = []; branches = []; vertex = 2
    for length in lengths:
        route = [0]+list(range(vertex,vertex+length-1))+[1]
        vertex += length-1
        branch = []
        for a,b in zip(route,route[1:]):
            branch.append(len(source)); source.append((a,b))
        branches.append(branch)
    edges = []; paths = {}; nextv = 2*vertex
    for row,(a,b) in enumerate(source):
        for h,(length,layer) in enumerate(((s,0),(s+1,0),(s,1),(s+1,1))):
            route = [a+layer*vertex]+list(range(nextv,nextv+length-1))+[b+layer*vertex]
            nextv += length-1
            paths[row,h] = []
            for u,v in zip(route,route[1:]):
                paths[row,h].append(len(edges)); edges.append((u,v))
    for v in range(vertex): edges.append((vertex+v,v))
    labels = [[0,0,0] for _ in edges]
    for row in range(len(source)):
        for h in (0,3): labels[paths[row,h][0]][2] = 1
    for bi in (1,2):
        for h in range(4): labels[paths[branches[bi][0],h][0]][bi-1] = 1
    return edges, paths, labels, nextv, branches


def decoder():
    checked = 0
    edges, paths, _, _, branches = mask(2)
    for t,e in ((0,0),(0,1),(0,2),(1,0),(1,1)):
        K = 2*t+e+1
        a = min(2,K//2); weights = [a,K-a,K-a]
        groups = []
        for bi,rows in enumerate(branches):
            left = weights[bi]
            for row in rows:
                count = min(2,left); left -= count
                groups.extend((bi,[paths[row,h][j] for h in range(4)]) for j in range(count))
            assert left == 0
        ids = [i for _,g in groups for i in g]
        assert len(ids) == len(set(ids)) == 4*max(ceil(3*K/2),2*K-2)
        for d in (2,3,4):
            codes = [(x,y,[((-x-y)%d,x,y)[bi] for bi,_ in groups])
                     for x,y in product(range(d),repeat=2)]
            for x,y,honest in codes:
                # Exhaust each legal grouped erasure/error word, realizing it on
                # disjoint actual U coordinates and performing four charged reads.
                for ne in range(e+1):
                    for erased in combinations(range(len(groups)),ne):
                        keep = [i for i in range(len(groups)) if i not in erased]
                        for nt in range(t+1):
                            for wrong in combinations(keep,nt):
                                for increments in product(range(1,d),repeat=nt):
                                    physical = {edge:0 for edge in ids}
                                    for j,(_,g) in enumerate(groups):physical[g[0]]=honest[j]
                                    for j,v in zip(wrong,increments):
                                        edge = groups[j][1][0];physical[edge]=(physical[edge]+v)%d
                                    for j in erased:physical[groups[j][1][0]]=None
                                    reported = [None if any(physical[i] is None for i in g)
                                                else sum(physical[i] for i in g)%d for _,g in groups]
                                    assert [j for j,v in enumerate(reported) if v is not None]==keep
                                    live = [(u,v) for u,v,c in codes
                                            if sum(reported[j]!=c[j] for j in keep)<=t]
                                    assert live == [(x,y)]
                                    checked += 1
    return dict(physical_decoder_words=checked, moduli=[2,3,4], mixed_K4=True)


def actual_complex(p,k,alternate):
    edges, paths, labels, vertices, _ = mask()
    original = edges[:]
    adjacency = defaultdict(list)
    for i,(a,b) in enumerate(edges):
        adjacency[a].append((b,i,1));adjacency[b].append((a,i,-1))
    routes = {0:[]}; tree = set(); queue = deque([0])
    while queue:
        a = queue.popleft()
        for b,i,sgn in adjacency[a]:
            if b not in routes:
                routes[b] = routes[a]+[(i,sgn)]; tree.add(i);queue.append(b)
    words = []; annotations = []
    for i,(a,b) in enumerate(edges):
        if i in tree: continue
        cycle = routes[a]+[(i,1)]+[(j,-v) for j,v in routes[b][::-1]]
        word = [0]
        for j,v in cycle:word.append(edges[j][1 if v==1 else 0])
        assert word[-1] == 0
        lab = [sum(v*labels[j][h] for j,v in cycle) for h in range(3)]
        words.append(word);annotations.append([lab[2],lab[0]] if alternate else lab[:2])
    # One private anchor tree and two edge-disjoint survivor circles.
    loops = []; anchor_route = [0]
    for _ in range(2):
        a,b,c = range(vertices,vertices+3);vertices += 3
        edges.extend([(anchor_route[-1],a),(a,b),(b,c),(c,a)])
        anchor_route.append(a)
        loops.append(anchor_route+[b,c,a]+anchor_route[-2::-1])
    n = p**k; scale = p**(k-1)
    relators = []
    for word,annotation in zip(words,annotations):
        result = word[:]
        for loop,value in zip(loops,annotation):
            oriented = loop[::-1] if value>0 else loop
            for _ in range(scale*abs(value)): result.extend(oriented[1:])
        relators.append(result)
    relators.extend([loop[:1]+loop[1:]*n for loop in loops])
    base = edges[:]; width = vertices; levels = len(relators)+1
    edges = []; edge_ids = {}; triangles = []; simplex_ids = set()
    def edge(a,b):
        assert a != b
        key = frozenset((a,b))
        if key not in edge_ids: edge_ids[key]=len(edges);edges.append((a,b))
        j = edge_ids[key]
        return j,1 if edges[j]==(a,b) else -1
    def triangle(a,b,c):
        key = frozenset((a,b,c));assert len(key)==3 and key not in simplex_ids
        simplex_ids.add(key);triangles.append(dict(edge(u,v) for u,v in ((a,b),(b,c),(c,a))))
    for level in range(levels):
        for a,b in base:edge(level*width+a,level*width+b)
    for level in range(levels-1):
        for a in range(width):edge(level*width+a,(level+1)*width+a)
        for a,b in base:
            triangle(level*width+a,level*width+b,(level+1)*width+b)
            triangle(level*width+a,(level+1)*width+b,(level+1)*width+a)
    vertices = levels*width
    for level,word in enumerate(relators,1):
        rim = [level*width+a for a in word[:-1]];L=len(rim)
        new = list(range(vertices,vertices+L));vertices += L
        for j in range(L):
            h=(j+1)%L
            triangle(rim[j],rim[h],new[h]);triangle(rim[j],new[h],new[j])
        for j in range(1,L-1):triangle(new[0],new[j],new[j+1])
    assert edges[:len(original)] == original
    for column in triangles:
        boundary = defaultdict(int)
        for j,value in column.items():
            a,b=edges[j];boundary[a]-=value;boundary[b]+=value
        assert not any(boundary.values())
    return edges,triangles,vertices,len(original),paths


def integer_boundary_certificate(edges,triangles,vertices,witnesses):
    # Restriction to non-tree edges is an integral coordinate isomorphism
    # ker B1 -> Z^(E-V+1). Thus these are actual H1 presentation columns.
    parent = list(range(vertices))
    def root(a):
        while parent[a]!=a:a=parent[a]
        return a
    chords = set()
    for j,(a,b) in enumerate(edges):
        ra,rb=root(a),root(b)
        if ra==rb:chords.add(j)
        else:parent[ra]=rb
    columns = [{i:v for i,v in col.items() if i in chords} for col in triangles]
    images = [{i:v for i,v in col.items() if i in chords} for col in witnesses]
    rows = defaultdict(set)
    for j,col in enumerate(columns):
        for i in col: rows[i].add(j)
    pending = [(len(col),j) for j,col in enumerate(columns) if col]
    heapq.heapify(pending);pivots=0
    euclidean_row_operations=0
    while True:
        if not pending:
            primitive = next((col for col in columns if len(col)>1
                              and gcd(*col.values())==1),None)
            if primitive is None: break
            # Fill-in can hide a unit behind a primitive column such as (3,-2,-3).
            # Euclidean integral row operations expose it; transform witnesses too.
            first=next(iter(primitive))
            for other in list(primitive):
                if other==first:continue
                i,j=first,other
                while primitive.get(j,0):
                    quotient=primitive.get(i,0)//primitive[j]
                    for dest in columns+images:
                        value=dest.get(i,0)-quotient*dest.get(j,0)
                        if value:dest[i]=value
                        else:dest.pop(i,None)
                    i,j=j,i;euclidean_row_operations+=1
                first=i
            rows=defaultdict(set)
            for j,col in enumerate(columns):
                for i in col:rows[i].add(j)
            pending=[(len(col),j) for j,col in enumerate(columns) if col]
            heapq.heapify(pending)
        size,j=heapq.heappop(pending);col=columns[j]
        if not col or size!=len(col):continue
        unit = next((i for i,v in col.items() if abs(v)==1),None)
        if unit is None: continue
        pivot = col[unit]; affected=list(rows[unit])
        for dest in [columns[h] for h in affected if h!=j]+images:
            if unit not in dest:continue
            factor=dest[unit]//pivot
            # Track row supports only for presentation columns, below.
            for i,v in col.items():
                dest[i]=dest.get(i,0)-factor*v
                if not dest[i]:dest.pop(i)
        for h in affected:
            if h==j:continue
            for i in col:
                if i in columns[h]:rows[i].add(h)
                else:rows[i].discard(h)
            if columns[h]:heapq.heappush(pending,(len(columns[h]),h))
        for i in col:rows[i].discard(j)
        columns[j]={};chords.remove(unit);pivots+=1
    nonzero = [col for col in columns if col]
    remaining=sorted(chords)
    assert len(remaining)==2 and len(nonzero)==2,(len(remaining),len(nonzero))
    matrix = [[col.get(i,0) for col in nonzero] for i in remaining]
    divisor=gcd(*(abs(v) for row in matrix for v in row))
    determinant=abs(matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0])
    assert determinant and divisor
    return [divisor,determinant//divisor],matrix,images,pivots,euclidean_row_operations


def ambient_checks():
    output=[]
    for p,k in ((2,1),(2,2),(3,2)):
        for alternate in (False,True):
            edges,faces,nv,mask_size,paths=actual_complex(p,k,alternate)
            connector={i:1 for i in paths[0,0]}
            connector.update({i:-1 for i in paths[0,1]})
            source_cycles=[]
            for rows in ((1,2),(3,4)):
                cycle={i:-1 for i in paths[0,1]}
                cycle.update({i:1 for row in rows for i in paths[row,1]})
                source_cycles.append(cycle)
            factors,matrix,images,pivots,rowops=integer_boundary_certificate(edges,faces,nv,[connector]+source_cycles)
            assert factors==[p**k,p**k]
            # Remaining lattice is nZ^2 (two columns with gcd n and det n^2).
            n=p**k
            assert all(v%n==0 for row in matrix for v in row)
            orders=[]
            for image in images:
                order=1
                for value in image.values():order=max(order,n//gcd(n,value))
                orders.append(order)
            assert orders==([p,p,1] if alternate else [1,p,p])
            # Direct actual CSS check: cocycles supported on the original mask
            # modulo coboundaries supported there, over the characteristic field.
            piv={}
            for face in faces:
                row={i:v%p for i,v in face.items() if i<mask_size and v%p}
                while row:
                    j=min(row)
                    if j not in piv:
                        inverse=pow(row[j],-1,p)
                        piv[j]={i:v*inverse%p for i,v in row.items()};break
                    multiple=row[j]
                    for i,v in piv[j].items():
                        value=(row.get(i,0)-multiple*v)%p
                        if value:row[i]=value
                        else:row.pop(i,None)
            parent=list(range(nv))
            def root(i):
                while parent[i]!=i:i=parent[i]
                return i
            for a,b in edges[mask_size:]:parent[root(a)]=root(b)
            components=len({root(i) for i in range(nv)})
            supported_x=mask_size-len(piv)-(components-1)
            assert supported_x==0
            def delta(x):
                boundary=[0]*nv
                for (a,b),v in zip(edges,x):boundary[a]-=v;boundary[b]+=v
                out=[boundary[b]-boundary[a] for a,b in edges]
                for face in faces:
                    v=sum(s*x[i] for i,s in face.items())
                    for i,s in face.items():out[i]+=s*v
                return [v%n for v in out]
            x=[connector.get(i,0)%n for i in range(len(edges))]
            response=[(a+p*b)%n for a,b in zip(x,delta(x))]
            inverse=response[:];term=response[:]
            for _ in range(k-1):
                term=[-p*v%n for v in delta(term)]
                inverse=[(a+b)%n for a,b in zip(inverse,term)]
            assert inverse==x
            output.append(dict(p=p,k=k,model='A' if alternate else 'D',
                               vertices=nv,edges=len(edges),triangles=len(faces),
                               actual_integer_smith_factors=factors,unit_pivots=pivots,
                               euclidean_row_operations=rowops,
                               connector_integral_order=orders[0],
                               source_circuit_integral_orders=orders[1:],
                               actual_mask_supported_X_field_dimension=supported_x,
                               full_response_off_mask=sum(bool(v) for v in response[mask_size:])))
    return output


def tower():
    count=0
    for p in (2,3,5):
        for k in range(1,5):
            n=p**k;c=p**(k-1)
            for a in range(1,6):
                q=p**a;g=gcd(n,q)
                # Characters of Z/n into Z/q are multiples of q/g, not 1.
                characters=[v for v in range(q) if n*v%q==0]
                assert len(characters)==g
                image={c*v%g for v in range(g)}
                assert len(image)==(p if a>=k else 1)
                for z in image:
                    if z:assert any(z*v%q for v in characters)
                count+=1
    return dict(prime_power_cases=count,character_normalization_checked=True)


if __name__=='__main__':
    print(json.dumps(dict(status='PASS',optimization=optimization(),decoder=decoder(),
                          actual_ambient=ambient_checks(),coefficient_tower=tower(),
                          scope='Independent bounded exact checks; arbitrary parameters follow from manuscript proofs.'),indent=2,sort_keys=True))
