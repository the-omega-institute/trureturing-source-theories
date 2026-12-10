#!/usr/bin/env python3
"""Exact portable replay of §73. Python 3 standard library; no numerical eigensolver.
Run: python3 check_exact.py. Finite checks corroborate the manuscript's all-m proof.
"""
from collections import Counter
from itertools import product, combinations
from fractions import Fraction
from math import gcd
import json


def tr(a): return [list(x) for x in zip(*a)]
def mm(a,b):
    bt=tr(b)
    return [[sum(x*y for x,y in zip(row,col)) for col in bt] for row in a]
def gram(a): return mm(a,tr(a))
def det(a):
    a=[list(map(Fraction,row)) for row in a]; out=Fraction(1)
    for j in range(len(a)):
        k=next((k for k in range(j,len(a)) if a[k][j]),None)
        if k is None:return 0
        if k!=j:a[j],a[k]=a[k],a[j];out=-out
        v=a[j][j];out*=v
        for k in range(j+1,len(a)):
            ratio=a[k][j]/v
            a[k]=[x-ratio*y for x,y in zip(a[k],a[j])]
    assert out.denominator==1
    return int(out)
def rankp(a,p):
    a=[[x%p for x in row] for row in a];r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r];v=pow(a[r][j],-1,p)
        a[r]=[(x*v)%p for x in a[r]]
        for i in range(len(a)):
            if i!=r:
                v=a[i][j];a[i]=[(x-v*y)%p for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def graph(D):
    edges=[]
    for i in range(D):
        edges.extend([(i,D+1+2*i),(D+1+2*i,i+1),
                      (i,D+2+2*i),(D+2+2*i,i+1)])
    edges.append((D,0));V=3*D+1
    b1=[[0]*len(edges) for _ in range(V)]
    for j,(u,v) in enumerate(edges):b1[u][j]=-1;b1[v][j]=1
    c=[int(j==4*D or j%4<2) for j in range(4*D+1)]
    bs=[[(-1 if j//4==i and j%4<2 else
            1 if j//4==i and j%4>=2 else 0) if j<4*D else 0
         for j in range(4*D+1)] for i in range(D)]
    T=tr([c]+bs)
    chords=[4*D]+[4*i+2 for i in range(D)]
    assert [T[j] for j in chords]==[[int(i==j) for j in range(D+1)] for i in range(D+1)]
    tree=[e for j,e in enumerate(edges) if j not in chords]
    reached={0}
    while True:
        nxt=reached|{v for u,v in tree if u in reached}|{u for u,v in tree if v in reached}
        if nxt==reached:break
        reached=nxt
    assert len(tree)==V-1 and len(reached)==V
    assert not any(any(row) for row in mm(b1,T))
    assert len(set(tuple(sorted(e)) for e in edges))==len(edges)
    assert max(Counter(v for e in edges for v in e).values())<=4
    return edges,b1,T

def patterns(m):
    d=m+1;zero=(0,)*d;one=(1,)*d
    a=[zero]*m+[tuple(int(i!=j) for i in range(d)) for j in range(d)]
    b=[zero]+[tuple(int(i==j) for i in range(d)) for j in range(d)]+[one]*(m-1)
    return a,b

def feature(xs):return tr([[1]+list(x) for x in xs])
def face_check(edges,b2,L):
    for col in tr(b2):
        support=[edges[i] for i,x in enumerate(col) if x]
        assert len(support)==L and all(x in (-1,0,1) for x in col)
        degrees=Counter(v for e in support for v in e)
        assert len(degrees)==L and set(degrees.values())=={2}
        # The selected path at every stage and return edge are connected.
        reached={support[0][0]}
        while True:
            nxt=reached|{v for u,v in support if u in reached}|{u for u,v in support if v in reached}
            if nxt==reached:break
            reached=nxt
        assert len(reached)==L

def supported_logical(checks,stabilizers,E,p):
    """dim((ker checks intersect F_p^E)/(row stabilizers intersect F_p^E))."""
    n=len(checks[0]);outside=[j for j in range(n) if j not in E]
    rank_out=rankp([[row[j] for j in outside] for row in stabilizers],p) if outside else 0
    return len(E)-rankp([[row[j] for j in E] for row in checks],p)-rankp(stabilizers,p)+rank_out

def base(m):
    d=m+1;edges,b1,T=graph(d);a,b=patterns(m);ca,cb=feature(a),feature(b)
    G=[[2*m+1]+[m]*d]+[[m]+[m if i==j else m-1 for j in range(d)] for i in range(d)]
    assert gram(ca)==gram(cb)==G and det(G)==m**3
    ba,bb=mm(T,ca),mm(T,cb)
    face_check(edges,ba,2*d+1);face_check(edges,bb,2*d+1)
    assert gram(ba)==gram(bb)
    assert len(edges)==4*d+1 and len(b1)==3*d+1 and len(a)==2*m+1
    K=[[int(i!=j) for j in range(d)] for i in range(d)]
    assert abs(det(K))==m
    assert abs(det([[K[i][j] for j in range(d) if j!=1] for i in range(d) if i!=0]))==1
    assert abs(det([row[:d+1] for row in cb]))==1
    # Newton power sums determine each actual face Laplacian characteristic polynomial.
    la,lb=mm(tr(ba),ba),mm(tr(bb),bb);pa,pb=la,lb
    for _ in range(len(a)):
        assert sum(pa[i][i] for i in range(len(a)))==sum(pb[i][i] for i in range(len(b)))
        pa,pb=mm(pa,la),mm(pb,lb)
    modular=[]
    for p in (2,3,5):
        for k in (1,2,3):
            R=p**k
            assert gcd(m,R)==p**min(k,next((v for v in range(k+1) if m%p**(v+1)),k))
            # All residue charges have an explicit preimage iff sum(b) lies in (m).
            for v in product(range(R),repeat=2):
                z=list(v)+[0]*(d-2);s=sum(z)%R
                for t in range(R):
                    if m*t%R==s:
                        w=[(t-x)%R for x in z]
                        assert [sum(w[j] for j in range(d) if i!=j)%R for i in range(d)]==z
            modular.append([p,k,gcd(m,R)])
    css=[]
    for p in (2,3,5):
        logical=len(edges)-rankp(b1,p)-rankp(tr(ba),p)
        assert logical==int(m%p==0)
        assert len(edges)-rankp(b1,p)-rankp(tr(bb),p)==0
        if logical:
            z=[T[i][1] for i in range(len(edges))]
            x=[int(j<4*d and j%4==2) for j in range(len(edges))]
            assert sum(t!=0 for t in z)==4 and sum(x)==d
            assert all(sum(x[i]*v for i,v in enumerate(col))%p==0 for col in tr(ba))
            assert [sum(x[j]*T[j][i] for j in range(len(edges)))%p for i in range(d+1)]==[0]+[1]*d
            # Exhaust all supports below both claimed distances in the two smallest prime cases.
            exhaustive= m in (2,3)
            if exhaustive:
                for kind,checks,stab,distance in [('Z',b1,tr(ba),4),('X',tr(ba),b1,d)]:
                    for size in range(1,distance):
                        for E in combinations(range(len(edges)),size):
                            assert supported_logical(checks,stab,E,p)==0,(m,p,kind,E)
                assert supported_logical(b1,tr(ba),[j for j,v in enumerate(z) if v],p)==1
                assert supported_logical(tr(ba),b1,[j for j,v in enumerate(x) if v],p)==1
            css.append({'p':p,'d_Z':4,'d_X':d,'exhaustive_below_distance':exhaustive})
    return {'m':m,'vertices':len(b1),'edges':len(edges),'faces':len(a),'smith_last':m,
            'feature_gram_determinant':det(G),'prime_power_orders':modular,'css':css}

def lift(m):
    a,b=patterns(m);d=m+1;q=(4*m-1).bit_length();t=3*q
    assert q+1<=4*(m-1)
    syndromes=list(product((0,1),repeat=q));required=[(0,)*q]+[tuple(int(i==j) for i in range(q)) for j in range(q)]
    ordered=required+[s for s in syndromes if s not in required]
    tags={s:[] for s in syndromes}
    # Enumeration of each distinct tag once; syndrome fibres are disjoint.
    for z in product((0,1),repeat=t):tags[tuple(sum(z[3*j:3*j+3])%2 for j in range(q))].append(z)
    for zs in tags.values():
        assert len(zs)==4**q
        for i in range(t):assert sum(z[i] for z in zs)==4**q//2
        for i in range(t):
            for j in range(i):assert sum(z[i]*z[j] for z in zs)==4**q//4
    family=[];grams=[];N=4*(2*m+1)*4**q
    for xs,special in [(a,(0,)*d),(b,(1,)*d)]:
        counts=Counter(xs);rows=[]
        for x,n in counts.items():
            chosen=ordered[:4*n] if x==special else syndromes[:4*n]
            assert len(chosen)==4*n
            rows.extend(x+z for s in chosen for z in tags[s])
        assert len(rows)==N and len(set(rows))==N
        assert {row[:d] for row in rows}==set(xs)
        rowset=set(rows)
        assert special+(0,)*t in rowset
        for i in range(t):assert special+tuple(int(i==j) for j in range(t)) in rowset
        family.append(rows);grams.append(gram(feature(rows)))
    assert grams[0]==grams[1]
    # The actual edge Gram is reconstructed after feature comparison.
    edges,b1,T=graph(d+t)
    assert mm(mm(T,grams[0]),tr(T))==mm(mm(T,grams[1]),tr(T))
    # Old X witness ignores all tags and annihilates all lifted faces for p|m.
    for p in (2,3,5):
        if m%p==0:assert all(sum(row[:d])%p==0 for row in family[0])
    return {'m':m,'q':q,'tag_bits':t,'distinct_faces_per_model':N,
            'edges':len(edges),'face_length':2*(d+t)+1,'tag_kernel_basis_witnesses':t,
            'feature_gram_equal':True,'actual_edge_gram_equal':True}

def bridge():
    # Prescribed G=Z/2+Z/4 versus H=Z/3+Z/2, on the same bridged graph.
    orders=[2,4,3,2];typesA=[0,0,1,1];typesB=[1,1,0,0]
    vertices=len(orders);edges=[(i,i+1) for i in range(vertices-1)];blocks=[]
    for m in orders:
        e,b1,T=graph(m+1);offset=vertices;vertices+=len(b1)
        edges.append((len(blocks),offset));start=len(edges)
        edges.extend((u+offset,v+offset) for u,v in e);blocks.append((m,T,start))
    assert max(Counter(v for e in edges for v in e).values())<=4
    def global_boundary(types):
        cols=[]
        for typ,(m,T,start) in zip(types,blocks):
            local=mm(T,feature(patterns(m)[typ]))
            for col in tr(local):cols.append([0]*start+col+[0]*(len(edges)-start-len(col)))
        return tr(cols)
    A,B=global_boundary(typesA),global_boundary(typesB)
    assert gram(A)==gram(B)
    assert len(edges)-vertices+1==sum(m+2 for m in orders)
    return {'G_cyclic_orders':[2,4],'H_cyclic_orders':[3,2],
            'vertices':vertices,'edges':len(edges),'max_degree':4,'actual_edge_gram_equal':True}

def symbolic():
    # Coefficients in Z[m], low degree first. These are the ALL-m moment identities.
    def add(a,b):return tuple((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b))))
    def mul(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]+=x*y
        return tuple(c)
    m=(0,1);d=(1,1);one=(1,);minus=(-1,)
    assert add(m,d)==(1,2)                 # 2m+1 faces
    assert add(d,minus)==m               # each bit appears m times
    assert add(d,(-2,))==(-1,1)          # each distinct bit pair m-1 times
    assert add(one,mul((-1,1),d))==(0,0,1) # 1+(m-1)d = m^2
    assert add(mul((1,2),m),mul((-1,),mul(m,d)))==(0,0,1) # Schur complement after /m is m
    # Three-bit parity fibres: no fixed syndrome affects a one- or two-bit moment.
    for parity in (0,1):
        z=[x for x in product((0,1),repeat=3) if sum(x)%2==parity]
        assert len(z)==4 and all(sum(x[i] for x in z)==2 for i in range(3))
        assert all(sum(x[i]*x[j] for x in z)==1 for i in range(3) for j in range(i))
    return {'ring':'Z[m]','common_gram':'[[2m+1,m1^T],[m1,I+(m-1)J]]',
            'lower_right_diagonal':'m','lower_right_off_diagonal':'m-1',
            'determinant':'m^3','three_bit_parity_moments':True}

if __name__=='__main__':
    print(json.dumps({'status':'PASS','symbolic':symbolic(),'base':[base(m) for m in (2,3,4,5)],
                      'distinct_boundary_lift':[lift(m) for m in (2,3)],'bridge':bridge(),
                      'scope':'Exact finite arithmetic plus polynomial identities; arbitrary parameters are proved in the manuscript, not inferred from samples.'},indent=2))
