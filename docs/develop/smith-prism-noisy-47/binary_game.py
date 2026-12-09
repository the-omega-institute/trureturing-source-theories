"""Exact binary continuation search for the noisy physical prism."""
from functools import lru_cache
# Native prism circulation over F2 plus one controlled terminal demand.
vertices=[(v,h) for h in [0,1] for v in 'abcd']
rows=[('a','b'),('a','c'),('c','b'),('a','d'),('d','b')]
edges=[((v,1),(w,1),'P'+v+w) for v,w in rows]+[((v,0),(w,0),'L'+v+w) for v,w in rows]+[((v,0),(v,1),'V'+v) for v in 'abcd']
# Enumerate 2^14 nuisance assignments and keep divergence only at the two terminals.
codes=[];labels=[]
for word in range(1<<14):
    bd={v:0 for v in vertices}
    for i,(v,w,_) in enumerate(edges):
        if word>>i&1: bd[v]^=1; bd[w]^=1
    if any(bd[v] for v in vertices if v not in [('a',1),('b',1)]):continue
    if bd[('a',1)] != bd[('b',1)]:continue
    codes.append(word);labels.append(bd[('a',1)])
assert len(codes)==256
allmask=(1<<len(codes))-1
ones=[sum(1<<j for j,c in enumerate(codes) if c>>i&1) for i in range(14)]
target1=sum(1<<j for j,c in enumerate(labels) if c)
# b=1: a horizontal functional may need a third fresh segment after a flag;
# once all live candidates agree on a type, further probes there cannot help.
visits=0
@lru_cache(None)
def win(A,B,used,depth):
    global visits
    visits+=1
    union=A|B
    if not(union&target1) or not(union&(allmask^target1)):return True
    if depth==0:return False
    # Cardinality bound on distinguishable one-error binary suffixes.
    # This is only a query-order heuristic, not a pruning assertion.
    opts=[]
    for i in range(14):
        count=(used>>(2*i))&3
        if count >= (1 if i>=10 else 3): continue
        m=ones[i]; n=allmask^m
        A0=A&n; B0=(B&n)|(A&m)
        A1=A&m; B1=(B&m)|(A&n)
        # A constant prediction for all live states cannot help.
        if not(union&m) or not(union&n):continue
        score=max(bin(A0|B0).count('1'),bin(A1|B1).count('1'))
        opts.append((score,i,A0,B0,A1,B1))
    opts.sort()
    for _,i,A0,B0,A1,B1 in opts:
        u=used+(1<<(2*i))
        # harder branch first
        branches=[(A0,B0),(A1,B1)]
        branches.sort(key=lambda t:bin(t[0]|t[1]).count('1'),reverse=True)
        if all(win(a,b,u,depth-1) for a,b in branches):return True
    return False

def children(A,B,i):
    m=ones[i]; n=allmask^m
    return ((A&n,(B&n)|(A&m)),(A&m,(B&m)|(A&n)))

def winning_tree(A,B,used,depth):
    union=A|B
    if not(union&target1):return {"answer":0}
    if not(union&(allmask^target1)):return {"answer":1}
    assert depth>0
    opts=[]
    for i in range(14):
        count=(used>>(2*i))&3
        if count >= (1 if i>=10 else 3):continue
        m=ones[i];n=allmask^m
        if not(union&m) or not(union&n):continue
        ch=children(A,B,i)
        opts.append((max(bin(a|b).count('1') for a,b in ch),i,ch))
    opts.sort()
    for _,i,ch in opts:
        u=used+(1<<(2*i))
        if all(win(a,b,u,depth-1) for a,b in ch):
            return {"type":i,"copy":(used>>(2*i))&3,
                    "zero":winning_tree(*ch[0],u,depth-1),
                    "one":winning_tree(*ch[1],u,depth-1)}
    raise AssertionError("Winning node had no winning physical query")

def verify_tree(tree):
    # All 256 honest nuisance words and every zero/one physical error.
    capacities=[5]*5+[4]*5+[1]*4
    coordinates=[(i,c) for i,cap in enumerate(capacities) for c in range(cap)]
    max_depth=0;worlds=0
    for word,label in zip(codes,labels):
        for error in [None]+coordinates:
            node=tree;seen=set();depth=0
            while "answer" not in node:
                i,c=node["type"],node["copy"]
                assert 0<=c<capacities[i] and (i,c) not in seen
                seen.add((i,c));depth+=1
                reply=((word>>i)&1)^int(error==(i,c))
                node=node["one"] if reply else node["zero"]
            assert node["answer"]==label,(word,error,node)
            max_depth=max(max_depth,depth);worlds+=1
    assert max_depth==11
    return {"worlds":worlds,"max_additional_queries":max_depth,
            "nuisance_coordinates":len(coordinates),"honest_words":len(codes)}

if __name__=='__main__':
    import time,json,hashlib
    start=time.monotonic()
    lower=win(allmask,0,0,10)
    upper=win(allmask,0,0,11)
    assert lower is False and upper is True
    tree=winning_tree(allmask,0,0,11)
    verification=verify_tree(tree)
    raw=json.dumps(tree,sort_keys=True,separators=(',',':'))+'\n'
    result={"ten_queries_suffice":lower,"eleven_queries_suffice":upper,
            "cache_states":win.cache_info().currsize,"evaluated_states":visits,
            "strategy_sha256":hashlib.sha256(raw.encode()).hexdigest(),
            "elapsed_seconds":time.monotonic()-start,**verification}
    print(json.dumps(result,indent=2))
