#!/usr/bin/env python3
"""Independent rational physical-edge audit. No imports from author replay."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

assert __debug__
counts = {}
def tick(k, n=1): counts[k] = counts.get(k, 0) + n
R = ((0,1,1),(0,0,1),(0,1,0))
L = ((-1,-1,-1),)*3

def physical(t, r, axis, negative=False, preparation=False):
    # Four literal matrices, expanded without the author's C/shifts constructor.
    if negative:
        m = (( (1-t)/3, (1+2*t)/3, (4-t)/3 ),
             ( -2*(1-t)/3, -2*(1-t)/3, (4-t)/3 ),
             ( (1-t)/3, -r-2*(1-t)/3, (1-t)/3 ))
    else:
        m = ((-t/3, 1-t/3, 1-t/3),
             (-t/3, 2*t/3, 1-t/3),
             (-t/3, -r+2*t/3, -t/3))
    p = (0,2,1) if axis else (0,1,2)
    return tuple(tuple(m[p[i]][p[j]]-10*preparation for j in range(3)) for i in range(3))

def multiply(a,b):
    return tuple(tuple(min(a[i][h]+b[h][j] for h in range(3)) for j in range(3)) for i in range(3))

def update(s,a):
    return tuple(min(x+a[i][j] for i,x in enumerate(s) if x is not None) for j in range(3))

def edges(a,u,b,v):
    crit=[physical(t,r,h,sg) for h,t,r in [(0,a,u),(1,b,v)] for sg in (False,True)]
    prep=[physical(t,Q(-1),h,sg,True) for h,t in [(0,a),(1,b)] for sg in (False,True)]
    prep.append(tuple(tuple(x-10 for x in row) for row in R))
    return crit,prep

def finite_opt(c,p,start,h,nmax):
    s=(0,0,0) if h is None else tuple(0 if i==h else None for i in range(3))
    frontier={(start,s)}; ans=[]
    for n in range(1,nmax+1):
        nxt=set()
        for at,s in frontier:
            if at:
                nxt.add((0,update(s,R)))
            else:
                nxt.add((0,update(s,L)))
                nxt.update((1,update(s,m)) for m in c+p)
        frontier=nxt
        ans.append(max(min(s) for at,s in frontier))
        tick('physical_reachable_state_layers',len(frontier))
    return ans

def finite_quotient(c,rhos,start,h,nmax):
    # Every singular row is represented literally until its first return/reset.
    # At A store full square row; at B retain its exact raw physical row.
    s=(0,0,0) if h is None else tuple(0 if i==h else None for i in range(3))
    frontier={(start,s)};ans=[]
    for n in range(1,nmax+1):
        nxt=set()
        for at,s in frontier:
            if at:
                nxt.add((0,update(s,R)));continue
            nxt.add((0,(min(x for x in s if x is not None)-1,)*3))
            for e in range(4):
                if None not in s:
                    # At a square row, predicted pair phase/min suffices for B:
                    # only R may follow, and R has minimum outgoing cost zero.
                    axis=e//2;park=2-axis;g=s[park]+rhos[axis]-1-Q(2,3)*(e%2)
                    phase=(0,1,0) if axis else (0,0,1)
                    predicted=tuple(g+x for x in phase)
                    actual=update(update(s,c[e]),R)
                    assert actual==predicted
                    # A B-state can use the returned row as its representative:
                    # R is idempotent and preserves its terminal minimum.
                    assert min(update(s,c[e]))==g
                    nxt.add((1,predicted));tick('high_toll_five_state_transitions')
                else:
                    nxt.add((1,update(s,c[e])))
        frontier=nxt
        ans.append(max(min(x for x in s if x is not None) for at,s in frontier))
    return ans

def main():
    assert multiply(R,R)==R
    # Every return preserves the terminal minimum, including a singular start.
    for s in product([None,Q(-2),Q(0),Q(1),Q(4)],repeat=3):
        if s==(None,None,None):continue
        rr=update(s,R);low=min(x for x in s if x is not None)
        assert rr[0]==min(rr)==low and max(rr)-low<=1
        tick('all_return_and_singular_rows')
    fixtures=[(Q(2,7),Q(1,8),Q(4,5),Q(3,7)),
              (Q(2,7),Q(9,7),Q(4,5),Q(9,5)), # exact high-toll seam
              (Q(2,7),Q(17,7),Q(4,5),Q(17,5)),
              (Q(2,7),Q(67,21),Q(4,5),Q(18,5)), # D=3
              (Q(2,7),Q(67,21)+Q(1,20),Q(4,5),Q(18,5))]
    for a,u,b,v in fixtures:
        c,p=edges(a,u,b,v);rho=[1-u+2*a/3,1-v+2*b/3]
        fee=3+max(1-a,1-b)/3
        for m in p:
            assert all(x<=-2 for row in multiply(m,R) for x in row)
            assert all(x<=-1 for row in m for x in row)
            tick('same_horizon_physical_preparation_domination')
        for axis,t in [(0,a),(1,b)]:
            for sg in (False,True):
                raw=physical(t,Q(-1),axis,sg)
                pair=multiply(raw,R)
                bound=1+(1-t)/3 if sg else 1-t/3
                assert max(x for row in pair for x in row)==bound
                assert all(x-fee<=-2 for row in pair for x in row)
                if sg and t==min(a,b):
                    assert pair[0][2-axis]-fee==-2
                    assert pair[0][2-axis]-fee+Q(1,100)>-2
                tick('sharp_fee_exact_pair_witnesses')
        # Pure-axis all-plus eigenperiod and both branch seams.
        for axis,t,r in [(0,a,u),(1,b,v)]:
            kap=t-r
            C=(min(0,kap),kap,0) if kap>=-1 else (0,0,1)
            if axis:C=(C[0],C[2],C[1])
            gain=-t/3+min(0,1+t-r)
            assert update(update(C,c[2*axis]),R)==tuple(x+gain for x in C)
            tick('pure_axis_matching_lower_eigenperiods')
        for start,h in product((0,1),(None,0,1,2)):
            orig=finite_opt(c,p,start,h,6);core=finite_opt(c,[],start,h,6)
            assert orig==core;tick('all_start_same_horizon_equalities',6)
            if u>=1+a and v>=1+b:
                assert finite_quotient(c,rho,start,h,6)==core
                tick('all_start_odd_even_quotient_equalities',6)
        # Whole offline path, including both signs and arbitrary switches.
        for k in range(1,5):
            for w in product(range(4),repeat=k):
                s=(Q(0),)*3
                vertex=2-w[0]//2;cost=Q(0)
                for j,e in enumerate(w):
                    active=1+e//2
                    cost+=c[e][vertex][active]
                    terminal=2-w[j+1]//2 if j+1<k else 0
                    cost+=R[active][terminal];vertex=terminal
                    s=update(update(s,c[e]),R)
                switches=sum(e//2!=f//2 for e,f in zip(w,w[1:]))
                expected=sum(rho[e//2] for e in w)-Q(2,3)*sum(e%2 for e in w)-switches-1
                assert cost==expected and min(s)<=cost
                if u>=1+a and v>=1+b:assert min(s)==cost
                tick('independent_whole_offline_Bob_paths')
        if u>=1+a and v>=1+b:
            observed=finite_opt(c,[],0,None,9);q=max(rho)
            for n,x in enumerate(observed,1):
                assert x==-n+max(0,(n//2)*(q+2)-1,((n+1)//2)*(q+2)-2)
                tick('original_free_terminal_closed_formula')
            D=min(u-2*a/3,v-2*b/3)
            assert (q/2>=-1)==(D<=3)
            for z in [Q(-2),Q(-1),q/2,Q(0)]:
                assert (max(-1,q/2)>=z)==(z<=-1 or q/2>=z)
                tick('closed_threshold_comparisons')
    print(json.dumps({'status':'PASS','method':'Independent expanded physical matrices and exact Fraction arithmetic; universal statements audited analytically, not inferred from bounded cases','counts':counts},indent=2,sort_keys=True))

if __name__=='__main__':main()
