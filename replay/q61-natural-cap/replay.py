#!/usr/bin/env python3
"""Exact arithmetic replay. No imports from precursor code; no file writes."""
from fractions import Fraction as F
from dataclasses import dataclass
from functools import total_ordering
from itertools import permutations, product
from collections import deque
from math import gcd
import sys
import json

@total_ordering
@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)
    def __init__(self,a=0,b=0):
        if isinstance(a,K):
            assert not b
            object.__setattr__(self,'a',a.a);object.__setattr__(self,'b',a.b)
        else:
            object.__setattr__(self,'a',F(a));object.__setattr__(self,'b',F(b))
    def __add__(self,o):
        o=K(o);return K(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return K(-self.a,-self.b)
    def __sub__(self,o):return self+-K(o)
    def __rsub__(self,o):return K(o)+-self
    def __mul__(self,o):
        o=K(o);return K(self.a*o.a+2*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=K(o);norm=o.a*o.a-2*o.b*o.b
        assert norm
        return self*K(o.a/norm,-o.b/norm)
    def sign(self):
        a,b=self.a,self.b
        if not b:return (a>0)-(a<0)
        if not a:return (b>0)-(b<0)
        if (a>0)==(b>0):return 1 if a>0 else -1
        z=a*a-2*b*b
        assert z!=0
        return ((a>0)-(a<0))*((z>0)-(z<0))
    def __eq__(self,o):
        if not isinstance(o,(K,int,F)):return NotImplemented
        o=K(o);return self.a==o.a and self.b==o.b
    def __lt__(self,o):return (self-K(o)).sign()<0
    def floor(self):
        # Exact doubling/bisection, including signed irrational coefficients.
        lo,hi=-1,1
        while self<lo:lo*=2
        while self>=hi:hi*=2
        while hi-lo>1:
            m=(lo+hi)//2
            if self<m:hi=m
            else:lo=m
        return lo
    def frac(self):return self-self.floor()
    def record(self):return [str(self.a),str(self.b)]
    def __hash__(self):return hash((self.a,self.b))

Z=K(0);ONE=K(1);s=K(0,1)
R=[[K(z) for z in row] for row in [[0,1,1],[0,0,1],[0,1,0]]]
L=[[K(-1)]*3 for _ in range(3)]

def critical(theta,toll,sign,axis=0,prep=False):
    delta=theta if sign=='+' else theta-1
    A=max(Z,-delta);B=min(ONE,1-delta)
    c=[[Z,B,ONE],[-A,Z,ONE],[Z,ONE if prep else -toll,Z]]
    d=[-delta/3,2*delta/3,-delta/3]
    m=[[c[i][j]+d[j]-(10 if prep else 0) for j in range(3)] for i in range(3)]
    p=[0,1,2] if axis==0 else [0,2,1]
    return [[m[p[i]][p[j]] for j in range(3)] for i in range(3)]

def rowmul(row,m):
    return [min(row[i]+m[i][j] for i in range(3) if row[i] is not None) for j in range(3)]
def mmul(m,n):return [[min(m[i][k]+n[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def wordmat(word):
    m=word[0]
    for n in word[1:]:m=mmul(m,n)
    return m

def covers(theta,gap,H):
    pts=sorted((j*theta).frac() for j in range(H))
    assert len(set(pts))==H
    gaps=[pts[j+1]-pts[j] for j in range(H-1)]+[1+pts[0]-pts[-1]]
    assert sum(gaps,Z)==1 and all(x>0 for x in gaps)
    assert max(gaps)<gap
    return dict(H=H,points=[x.record() for x in pts],gaps=[x.record() for x in gaps],largest_gap=max(gaps).record(),forbidden_arc=gap.record())

def chamber(t,r,b,v,ell=K(F(1,3))):
    d=t-r;e=b-v;c=3*b-2;h=1-d-e;W=c+h
    slacks=[r,t-r,1-t,v,d-v,b-d,1-b,c,h,
            ell,ell-(1-b),ell-(1-2*t+r),ell-(2-2*b-d),
            2-2*b-v-ell-h,3-3*b-d-ell-h,1-d-ell-W,
            1-b-d+v, b-d-t,1-b+d+t-b-v,
            2*b-1-t,2*t-c,2*b-1-ell,ell+W-2*b+1]
    assert all(x>0 for x in slacks)
    return [x.record() for x in slacks]


def make_cover(theta,gap):
    """Terminates when gap exceeds 0 (irrational) or 1/q (rational)."""
    H=1
    while True:
        pts=sorted((j*theta).frac() for j in range(H))
        assert len(set(pts))==H
        gaps=[pts[j+1]-pts[j] for j in range(H-1)]+[1+pts[0]-pts[-1]]
        if max(gaps)<gap:return covers(theta,gap,H)
        H+=1

def zero_cap_certificate(t,r,b,v):
    for angle in [t,b]:assert 0<angle<1
    pars=[(t,r),(b,v)]
    rho=[K(F(1,angle.a.denominator)) if angle.b==0 else Z for angle,_ in pars]
    for i,((angle,toll),cut) in enumerate(zip(pars,rho)):
        if toll<=cut:
            return dict(closed_comparison='V >= 0',answer=True,value=Z.record(),
                        selected_axis='X' if i==0 else 'Y',cutoff=cut.record(),
                        rational_angle=(angle.b==0),
                        attaining_word='L (or RL), then the signs of {n*angle}, each followed by R',
                        rational_pair_period=angle.a.denominator if angle.b==0 else None)
    a=min(K(F(1,12)),*((toll-cut)/6 for (_,toll),cut in zip(pars,rho)))
    cs=[make_cover(angle,toll-3*a) for angle,toll in pars]
    Rmax=1+((1+2*a)/(min(r,v)-a)).floor()
    B=Rmax*(max(c['H'] for c in cs)-1);N=B+1;T=2*N+2
    return dict(closed_comparison='V >= 0',answer=False,
                a=a.record(),covers=cs,max_runs=Rmax,max_near_tight_pairs=B,
                forbidden_pair_block=N,physical_block=T,mean_loss_floor=(a/3).record(),
                value_upper_bound=(-a/(3*T)).record())

def bob_path(word,start,end):
    row=[None]*3;row[start]=Z;paths=[None]*3;paths[start]=[start]
    for m in word:
        nr=[];np=[]
        for j in range(3):
            c,i=min((row[i]+m[i][j],i) for i in range(3) if row[i] is not None)
            nr.append(c);np.append(paths[i]+[j])
        row,paths=nr,np
    return row[end],paths[end]


def finite_grid_check():
    # Independent integral physical recurrence, in units 1/(3D).
    # Uses every real Bob edge; cycle detection only after exact zero-loss filtering.
    D=6;states=list(product(range(D+1),repeat=2));ids={p:i for i,p in enumerate(states)}
    RR=[[3*D*z for z in row] for row in [[0,1,1],[0,0,1],[0,1,0]]]
    def cm(angle,toll,sign,axis):
        d=angle if sign==1 else angle-D
        C=[[0,min(D,D-d),D],[-max(0,-d),0,D],[0,-toll,0]]
        sh=[-d,2*d,-d];m=[[3*C[i][j]+sh[j] for j in range(3)] for i in range(3)]
        p=[0,1,2] if axis==0 else [0,2,1]
        return [[m[p[i]][p[j]] for j in range(3)] for i in range(3)]
    def mul(row,m):return [min(row[i]+m[i][j] for i in range(3)) for j in range(3)]
    checked=equal=0
    for tx,ty,rx,ry in product(range(1,D),range(1,D),[-1,0,1,2,4,8],[-1,0,1,2,4,8]):
        mats=[cm(t,u,sg,ax) for ax,(t,u) in enumerate([(tx,rx),(ty,ry)]) for sg in [1,-1]]
        adj=[[] for _ in states];ind=[0]*len(states)
        for i,(x,y) in enumerate(states):
            S=[0,3*x,3*y]
            for m in mats:
                T=mul(mul(S,m),RR)
                assert sum(T)<=sum(S)
                if sum(T)==sum(S):
                    assert T[1]-T[0]>=0 and T[2]-T[0]>=0
                    assert (T[1]-T[0])%3==0 and (T[2]-T[0])%3==0
                    j=ids[((T[1]-T[0])//3,(T[2]-T[0])//3)]
                    adj[i].append(j);ind[j]+=1
        q=deque(i for i,x in enumerate(ind) if x==0);removed=0
        while q:
            i=q.popleft();removed+=1
            for j in adj[i]:
                ind[j]-=1
                if ind[j]==0:q.append(j)
        cycle=removed<len(states)
        criterion=(rx<=gcd(tx,D) or ry<=gcd(ty,D))
        assert cycle==criterion
        checked+=1;equal+=cycle
    return dict(cases=checked,zero_cycle_cases=equal,negative_cases=checked-equal,
                grid_denominator=D,method='integer literal pair minima, zero-mean edges, directed-cycle detection')


def main():
    t=K(F(1,4),F(2,15));r=K(F(1,5));b=K(F(18,23))
    low=K(F(1,23));high=K(F(1,20));v0=K(F(1,25))
    chambers={str(v.a):chamber(t,r,b,v) for v in [v0,low,high]}
    # Tight positive case: actual 23-pair word from comparison row (0,1,0).
    active=Z;E=[Z,ONE,Z];row=E[:];spelling='';word=[];orbit=[]
    for j in range(23):
        orbit.append(active)
        assert active<=1-low
        sign='+' if active<1-b else '-'
        delta=b if sign=='+' else b-1
        spelling+=sign
        m=critical(b,low,sign,1);word.extend([m,R])
        expected=[row[0]-delta/3,row[1]-delta/3,row[2]+2*delta/3]
        raw=rowmul(row,m)
        assert raw==expected # All nine Bob edges compete with exact ties retained.
        assert rowmul(raw,R)==raw
        row=raw;active+=delta
        assert row[2]-row[0]==active and row[1]-row[0]==1
    assert row==E and max(orbit)==K(F(22,23))
    assert spelling=='+---+----+---+----+----'
    Q=wordmat(word);assert rowmul(E,Q)==E
    # Actual entry from every Bob root (None means free), no fictitious entry into E.
    starts={}
    for root in [None,0,1,2]:
        initial=[Z]*3 if root is None else [Z if i==root else None for i in range(3)]
        reset=rowmul(initial,L)
        assert reset==[K(-1)]*3
        assert rowmul(rowmul(initial,R),L)==reset
        for i in range(3):assert reset[i]>=E[i]-2
        current=reset
        for m in word*2:current=rowmul(current,m)
        assert min(current)>=-2
        starts[str(root)]=[x.record() for x in current]
    # Same 46 physical letters beyond the toll contact: all endpoint product.
    high_word=[]
    for sign in spelling:high_word.extend([critical(b,high,sign,1),R])
    Qhigh=wordmat(high_word)
    cycles=[]
    for length in [1,2,3]:
        for p in permutations(range(3),length):
            if p[0]!=min(p):continue
            total=sum((Qhigh[p[i]][p[(i+1)%length]] for i in range(length)),Z)
            cycles.append((p,total/length))
    qmean=min(v for p,v in cycles)
    assert qmean==K(F(-3,460))
    path_cost,path=bob_path(high_word,0,0)
    assert path_cost==qmean and len(path)==47
    assert rowmul(E,Qhigh)==[x+qmean for x in E]
    tau=K(F(-3,2),1)
    shifted=wordmat([[[x+tau for x in row] for row in m] for m in high_word])
    assert shifted==[[x+46*tau for x in row] for row in Qhigh]
    # All-word near-tight certificate. a is total column-deficit budget, not mean loss.
    a=K(F(1,920));rho=[Z,K(F(1,23))]
    assert 6*a<=r-rho[0] and 6*a<=high-rho[1]
    Hx=1
    while True:
        try:cx=covers(t,r-3*a,Hx);break
        except AssertionError:Hx+=1
        assert Hx<100
    cy=covers(b,high-3*a,23)
    rmin=min(r,high);nrun=1+((1+2*a)/(rmin-a)).floor()
    B=nrun*(max(Hx,23)-1);N=B+1;physical_block=2*N+2
    gap=(a/3)/physical_block
    assert nrun==21 and N==463 and physical_block==928
    assert gap==K(F(1,2561280))
    # Diagonal mean caps and retaining all 99 payoffs, at arbitrary positive/high/negative X tolls.
    for rt in [K(-2),Z,r,K(7)]:
        mats=[critical(t,rt,sg,0) for sg in ['+','-']]+[critical(b,high,sg,1) for sg in ['+','-']]
        preps=[critical(t,rt,sg,0,True) for sg in ['+','-']]+[critical(b,high,sg,1,True) for sg in ['+','-']]
        allm=mats+[R,L]+preps+[[[x-10 for x in row] for row in R]]
        assert len(allm)==11 and sum(len(row) for m in allm for row in m)==99
        for m in mats+[R]:assert sum((m[i][i] for i in range(3)),Z)==0
        for m in preps+[allm[-1]]:assert sum((m[i][i] for i in range(3)),Z)==-30
        assert sum((L[i][i] for i in range(3)),Z)==-3
    result={
      'status':'PASS',
      'claim':'All-toll zero-cap criterion and a strict native contact separation',
      'arithmetic':'fractions and exact signs in Q(sqrt(2)); no floats',
      'independent_integer_grid':finite_grid_check(),
      'chamber_slacks':chambers,
      'positive_case':{'v':low.record(),'pairs':23,'physical_edges':46,'spelling':spelling,'comparison_row':[x.record() for x in E],'period_matrix':[[x.record() for x in row] for row in Q],'actual_two_period_rows_after_L':starts},
      'negative_case':{'v':high.record(),'a':a.record(),'X_cover':cx,'Y_cover':cy,'max_runs':nrun,'max_near_tight_pairs':B,'forbidden_pair_block':N,'physical_block':physical_block,'mean_loss_floor':(a/3).record(),'strict_value_upper_bound':(-gap).record(),'same_spelling_period_matrix':[[x.record() for x in row] for row in Qhigh],'eight_cycle_means':[[list(p),v.record()] for p,v in cycles],'same_spelling_minimum_cycle_mean':qmean.record(),'same_spelling_physical_rate':(qmean/46).record(),'literal_closed_Bob_response':path,'literal_closed_Bob_response_cost':path_cost.record()},
      'general_decision_negative_example':zero_cap_certificate(t,r,b,high),
      'general_decision_boundary_example':zero_cap_certificate(t,r,b,low),
      'scope':'Finite replay supports the universal proof; it does not compute the negative optimized value.'}
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    if len(sys.argv)==3 and sys.argv[1]=='--decide':
        p=json.loads(sys.argv[2]);assert set(p)=={'t','r','b','v'}
        print(json.dumps(zero_cap_certificate(*(K(*p[k]) for k in ['t','r','b','v'])),indent=2))
    else:
        assert len(sys.argv)==1
        main()
