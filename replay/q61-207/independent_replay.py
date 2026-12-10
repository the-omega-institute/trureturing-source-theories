#!/usr/bin/env python3
"""Independent literal-edge audit of IV 207; exact Q(sqrt(2)), standard library.
Run beside the supplied replay.py: python3 -B independent_replay.py.
Only its exact scalar type is shared; matrices, reachability, horizon DP,
closed formula and cycle certificates below are independently implemented.
"""
from collections import deque
from fractions import Fraction as F
from itertools import product
import json
from replay import K

Z, O = K(), K(1)
R = tuple(tuple(K(x) for x in row) for row in ((0,1,1),(0,0,1),(0,1,0)))
ZERO = (Z,Z,Z)
STARTS = [(a,s) for a in 'AB' for s in [ZERO]+[
    tuple(Z if i==h else None for i in range(3)) for h in range(3)]]


def matrix(t,a,axis,minus=False,prep=False):
    # Expanded physical entries; no pair map or author's matrix constructor.
    if minus:
        q=O-t
        m=[[q/3,O-2*q/3,O+q/3],[-2*q/3,-2*q/3,O+q/3],
           [q/3,-K(F(2,3))-t/3-a,q/3]]
        if prep: m[2][1]=O-2*q/3
    else:
        m=[[-t/3,O-t/3,O-t/3],[-t/3,2*t/3,O-t/3],
           [-t/3,-a-t/3,-t/3]]
        if prep: m[2][1]=O+2*t/3
    p=(0,1,2) if axis==0 else (0,2,1)
    return tuple(tuple(m[p[i]][p[j]]-10*int(prep) for j in range(3)) for i in range(3))


def model(labels):
    e={'L':('A',((K(-1),)*3,)*3),'R':('A',R)}
    for n,(axis,t,a) in enumerate(labels):
        assert axis in (0,1) and Z<t<O and a>=Z
        for minus in (False,True):
            e[str(n)+('-' if minus else '+')]=('B',matrix(t,a,axis,minus))
    return e


def apply(s,m):
    return tuple(min(x+m[i][j] for i,x in enumerate(s) if x is not None) for j in range(3))


def norm(s):
    g=min(s)
    return tuple(x-g for x in s),g


def choices(e,at):
    return ['R'] if at=='B' else [k for k in e if k!='R']


def graph(e):
    nodes=list(STARTS); ids={s:i for i,s in enumerate(nodes)}; edges=[]
    for at,s in nodes:
        u=ids[at,s]
        for label in choices(e,at):
            dst,m=e[label]; out,g=norm(apply(s,m))
            state=(dst,out)
            if state not in ids:
                ids[state]=len(nodes);nodes.append(state)
            edges.append((u,ids[state],g,label))
        assert len(nodes)<10000, 'fixture guard, not a finiteness argument'
    return nodes,edges


def closed(t,a):
    if a>=O: return O-a-t/3
    n=0
    while n*t<O-a: n+=1
    excess=[(K(F(1,3))-max(O-t-min(k*t,O-a),a))/(k+1) for k in range(n+1)]
    return -t/3+max([Z]+excess)


def certify(nodes,edges,value):
    # Feasible potential certifies ALL cycles <= value. A cycle of tight
    # edges certifies equality. This does not compute a mean by Karp's DP.
    h=[Z]*len(nodes)
    for _ in range(len(nodes)):
        new=h.copy()
        for u,v,g,_ in edges: new[v]=max(new[v],h[u]+g-value)
        if new==h: break
        h=new
    assert all(h[u]+g-value<=h[v] for u,v,g,_ in edges)
    tight=[[] for _ in nodes]; degree=[0]*len(nodes)
    for u,v,g,label in edges:
        if h[u]+g-value==h[v]: tight[u].append(v);degree[v]+=1
    q=deque(i for i,d in enumerate(degree) if not d); removed=0
    while q:
        u=q.popleft();removed+=1
        for v in tight[u]:
            degree[v]-=1
            if degree[v]==0:q.append(v)
    assert removed<len(nodes), 'no attaining tight cycle'
    adjacency=[[] for _ in nodes]
    for u,v,_,_ in edges:adjacency[u].append(v)
    for root in range(len(STARTS)):
        reachable={root};todo=[root]
        for u in todo:
            for v in adjacency[u]:
                if v not in reachable:reachable.add(v);todo.append(v)
        deg={v:0 for v in reachable}
        for u in reachable:
            for v in tight[u]:deg[v]+=1
        todo=deque(v for v,d in deg.items() if d==0);removed=0
        while todo:
            u=todo.popleft();removed+=1
            for v in tight[u]:
                deg[v]-=1
                if deg[v]==0:todo.append(v)
        assert removed<len(reachable), 'start cannot attain the mean'
    return len(nodes),len(edges)


def horizons(e,nmax):
    nodes,edges=graph(e)
    for root,start in enumerate(STARTS):
        dp={root:Z}; literal=[start]
        for n in range(nmax+1):
            assert max(dp.values())==max(min(v for v in s if v is not None) for _,s in literal)
            if n==nmax:break
            nxt={}
            for u,v,g,_ in edges:
                if u in dp:nxt[v]=max(nxt.get(v,dp[u]+g),dp[u]+g)
            dp=nxt
            literal=[(e[k][0],apply(s,e[k][1])) for at,s in literal for k in choices(e,at)]
    return nodes,edges


def preparation_checks(labels):
    # Same-horizon entrywise elimination, including unmatched last prep.
    for axis,t,a in labels:
        for minus in (False,True):
            m=matrix(t,a,axis,minus,True)
            assert all(x<=-O for r in m for x in r)
            assert all(x<=-2*O for r in m for x in apply(r,R))
    ui=tuple(tuple(x-10 for x in r) for r in R)
    assert all(x<=-O for r in ui for x in r)
    assert all(x<=-2*O for r in ui for x in apply(r,R))


def cycle_mean(nodes,edges):
    # Candidate only; certify() separately verifies upper and lower bounds.
    n=len(nodes); history=[[Z]*n]
    for length in range(1,n+1):
        current=[None]*n
        for u,v,g,_ in edges:
            old=history[-1][u]
            if old is not None:
                candidate=old+g
                if current[v] is None or current[v]<candidate:current[v]=candidate
        history.append(current)
    return max(min((history[n][v]-history[k][v])/(n-k)
                   for k in range(n) if history[k][v] is not None)
               for v in range(n) if history[n][v] is not None)


def alphabet_maps(labels):
    # Independently compare the finite-alphabet (y,b) rules to TWO literal
    # edges on all reachable ordered A phases, including b=0 and floor ties.
    e=model(labels);nodes,edges=graph(e);count=0
    for at,s in nodes:
        if at!='A' or any(x is None for x in s) or s[0]!=Z:continue
        for oldaxis in (0,1):
            x,y=s[1+oldaxis],s[2-oldaxis]
            if x>y:continue
            b=y-x
            for n,(axis,t,a) in enumerate(labels):
                if a>=O:continue
                out,g=norm(apply(apply(s,e[str(n)+'+'][1]),R))
                if axis==oldaxis:
                    yp,bp=(y,max(b-t,a)) if y>=a else (a,a)
                else:yp,bp=max(y-b,a),a
                assert (out[1+axis],out[2-axis])==(yp-bp,yp)
                assert g==-t/3-max(Z,a-s[2-axis])
                count+=1
    return count,len(nodes),len(edges)


def main():
    ts=[K(F(1,2)),K(0,F(1,5)),K(0,F(1,2)),K(F(1,2),F(1,5))]
    aa=[Z,K(F(1,9)),K(F(1,4)),O,K(2),K(3)]
    results=[]
    for n in range(32):
        tx,ty=ts[n%4],ts[(n//4+1)%4]
        ax,ay=aa[n%6],aa[(n//6+n%3)%6]
        labels=[(0,tx,ax),(1,ty,ay)]
        e=model(labels);nodes,edges=horizons(e,4 if n<4 else 3)
        value=max(K(-1),closed(tx,ax)/2,closed(ty,ay)/2)
        certify(nodes,edges,value);preparation_checks(labels)
        results.append({'fixture':n,'states':len(nodes),'edges':len(edges),'value':str(value)})
    alphabets=[
        [(0,ts[1],Z),(0,ts[2],K(F(1,4))),(1,ts[3],Z),(1,ts[0],K(F(1,3)))],
        [(0,ts[1],K(F(1,7))),(0,ts[2],K(2)),(1,ts[2],K(F(1,9))),(1,ts[3],O)],
        [(0,ts[1],Z),(0,ts[2],Z),(1,ts[3],Z)],
    ]
    finite=[]
    for labels in alphabets:
        nodes,edges=horizons(model(labels),3);preparation_checks(labels)
        value=cycle_mean(nodes,edges);certify(nodes,edges,value)
        finite.append({'map_checks_states_edges':alphabet_maps(labels),'value':str(value),'all_start_cycle_certificates':True})
    print(json.dumps({'status':'PASS','two_axis_exact_cycle_certificates':results,
        'finite_alphabet_literal_map_checks_states_edges':finite,
        'all_eight_starts':True,'physical_time_and_free_terminals':True,
        'scope':'above-angle two orientations; no finite-alphabet no-mixing claim'},indent=2))

if __name__=='__main__':main()
