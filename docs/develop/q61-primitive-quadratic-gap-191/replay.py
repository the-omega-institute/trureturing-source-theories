#!/usr/bin/env python3
"""Exact physical replay for the q61 bounded-macro obstruction; stdlib only.
Run: python3 replay.py
All comparisons use rational pairs in Q(sqrt(2)); no floating point.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from itertools import product, permutations
from collections import Counter
import json

@total_ordering
@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)
    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))
    def __add__(self, x):
        x = cv(x); return K(self.a+x.a, self.b+x.b)
    __radd__ = __add__
    def __neg__(self): return K(-self.a,-self.b)
    def __sub__(self,x): return self+-cv(x)
    def __rsub__(self,x): return cv(x)+-self
    def __mul__(self,x):
        x=cv(x); return K(self.a*x.a+2*self.b*x.b,self.a*x.b+self.b*x.a)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=cv(x); n=x.a*x.a-2*x.b*x.b
        assert n; return self*K(x.a/n,-x.b/n)
    def __eq__(self,x):
        if not isinstance(x,(K,int,F)): return False
        x=cv(x); return (self.a,self.b)==(x.a,x.b)
    def sign(self):
        s=lambda t:(t>0)-(t<0)
        a,b=self.a,self.b
        if not a: return s(b)
        if not b or s(a)==s(b): return s(a)
        return s(a)*s(a*a-2*b*b)
    def __lt__(self,x): return (self-x).sign()<0
    def __abs__(self): return self if self>=0 else -self
    def out(self): return [str(self.a),str(self.b)]

def cv(x): return x if isinstance(x,K) else K(x)
Z=K(); O=K(1); TH=K(-1,1); C=K(F(2,3),F(-1,3))
DELTAS={'+':TH,'-':TH-1}
M={}
for tag,d in DELTAS.items():
    a=max(Z,-d); b=min(O,O-d)
    base=((Z,b,O),(-a,Z,K(2)),(Z,K(2),Z))
    col=(-d/3,2*d/3,-d/3)
    mat=tuple(tuple(base[i][j]+col[j] for j in range(3)) for i in range(3))
    M['X'+tag]=mat
    s=(0,2,1)
    M['Y'+tag]=tuple(tuple(mat[s[i]][s[j]] for j in range(3)) for i in range(3))
# Actual Alice vertices: P=0,Q=1,R=2. Parallel signs are distinct edges.
EDGES=tuple((u,v,ax+tag) for u,v,ax in [(0,1,'X'),(1,0,'Y'),(1,2,'Y'),(2,0,'Y')] for tag in '+-')
OUT={u:[e for e in EDGES if e[0]==u] for u in range(3)}

def step(row,l):
    return tuple(min(row[i]+M[l][i][j] for i in range(3) if row[i] is not None) for j in range(3))
def run(word,row=(Z,Z,Z)):
    for l in word: row=step(row,l)
    return row

def mean(row): return sum(row,Z)/3

def phase(row): return row[1]-row[0],row[2]-row[0]

def words(start,n):
    if n==0:
        yield (),start
    else:
        for _,v,l in OUT[start]:
            for tail,end in words(v,n-1): yield (l,)+tail,end

def matprod(a,b):
    return tuple(tuple(min(a[i][k]+b[k][j] for k in range(3)) for j in range(3)) for i in range(3))

def wordmat(w):
    assert w
    out=M[w[0]]
    for l in w[1:]: out=matprod(out,M[l])
    return out

def cycle_rate(w):
    b=wordmat(w)
    vals=[b[i][i] for i in range(3)]
    vals.extend((b[i][j]+b[j][i])/2 for i in range(3) for j in range(i+1,3))
    vals.extend((b[i][j]+b[j][k]+b[k][i])/3 for i,j,k in [(0,1,2),(0,2,1)])
    return min(vals)/len(w)

def rotate(axis,x):
    tag='+' if x+TH<1 else '-'
    xp=x+DELTAS[tag]
    assert 0<=xp<1
    return axis+tag,xp

def tight_counts(k,l):
    assert 0<=k<=l<=2*k
    # First l-k rounds have two Y edges. All remaining rounds have one.
    row=(Z,Z,Z); x=y=Z; word=[]
    for r in range(k):
        for axis in ('X','Y','Y') if r<l-k else ('X','Y'):
            lab,xp=rotate(axis,x if axis=='X' else y)
            if axis=='X': x=xp
            else: y=xp
            word.append(lab); row=step(row,lab)
            assert mean(row)==0 and phase(row)==(x,y)
    assert row==(-(x+y)/3,(2*x-y)/3,(2*y-x)/3)
    assert len(word)==k+l
    return tuple(word),row

def main():
    checks=Counter(); assignment={}
    # Integer support primitivity: A^5 has all entries positive.
    a=[[int(any(e[0]==i and e[1]==j for e in EDGES)) for j in range(3)] for i in range(3)]
    ap=a
    for _ in range(4): ap=[[sum(ap[i][k]*a[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    assert all(t>0 for row in ap for t in row)
    for lab,mat in M.items():
        vals=[sum((mat[i][p[i]] for i in range(3)),Z) for p in permutations(range(3))]
        assert len(set(vals))==6
        assignment[lab]=[v.out() for v in sorted(vals)]
        assert all(-1<v<3 for row in mat for v in row)
        assert sum((mat[i][i] for i in range(3)),Z)==0
        checks['move_assignment_sums']+=len(vals)
    # Closed guard on all rational mesh points including endpoint contacts.
    mesh=[K(F(i,8)) for i in range(-8,17)]
    for lab in M:
        axis=0 if lab[0]=='X' else 1; d=DELTAS[lab[1]]
        a0=max(Z,-d); b0=min(O,O-d)
        for x,y in product(mesh,repeat=2):
            row=(Z,x,y); out=step(row,lab)
            inside=(0<=x<=1 and 0<=y<=1 and a0<=((x,y)[axis])<=b0)
            assert (mean(out)==mean(row))==inside
            if inside:
                expected=(x+d,y) if axis==0 else (x,y+d)
                assert phase(out)==expected
            checks['closed_guard_points']+=1
        # Irrational exact contacts that the rational mesh cannot include.
        for t in (a0,b0):
            x,y=(t,K(F(1,2))) if axis==0 else (K(F(1,2)),t)
            row=(Z,x,y); out=step(row,lab)
            assert mean(out)==mean(row)
            checks['irrational_guard_contacts']+=1
    # Physical offline DP versus direct enumeration of all Bob responses.
    # Each actual Alice word of length <=4, every Alice initial vertex;
    # free Bob start and each of the three prescribed starts, always free end.
    for start in range(3):
        for n in range(1,5):
            for word,end in words(start,n):
                rows=[run(word),*(run(word,tuple(Z if i==s else None for i in range(3))) for s in range(3))]
                scores=[None]*4
                for path in product(range(3),repeat=n+1):
                    val=sum((M[lab][path[t]][path[t+1]] for t,lab in enumerate(word)),Z)
                    for mode in (0,path[0]+1):
                        scores[mode]=val if scores[mode] is None else min(scores[mode],val)
                    checks['bob_walks']+=1
                assert scores==[min(r) for r in rows]
                assert mean(rows[0])<=0
                checks['alice_words_short']+=1
    # Reachable count cone at Alice vertex P: k=1..10, k<=l<=2k.
    for k in range(1,11):
        for l in range(k,2*k+1):
            word,row=tight_counts(k,l)
            assert min(row)>=K(F(-2,3))
            checks['tight_count_witnesses']+=1
    small_phases={phase(tight_counts(k,l)[1]) for k in range(4) for l in range(k,2*k+1)}
    assert len(small_phases)==10>6  # q!=6 in Theorem 190.2.
    w1,r1=tight_counts(2,4)
    w2,r2=tight_counts(4,4)
    assert r1!=r2 and phase(step(r1,'X+'))==phase(step(r2,'X+'))
    collision={'prefix_1':list(w1),'prefix_2':list(w2),
               'input_phase_1':[v.out() for v in phase(r1)],
               'input_phase_2':[v.out() for v in phase(r2)],
               'appended_edge':'X+',
               'common_output_phase':[v.out() for v in phase(step(r1,'X+'))]}
    # Literal finite-horizon upper and tight-word lower bounds, all starts.
    horizons=[]
    for n in range(1,9):
        row=[]
        for s in range(3):
            val=max(min(run(w)) for w,_ in words(s,n))
            assert K(F(-2,3))<=val<=0
            row.append(val.out())
        horizons.append({'n':n,'maxima_by_alice_start':row})
    # Every short closed period: exact periodic min-cycle rate and uniform gap.
    period_best={}
    for n in range(1,9):
        rates=[]
        for s in range(3):
            for w,end in words(s,n):
                if end!=s: continue
                r=cycle_rate(w)
                assert r<=-C/(n*n)
                dx=sum((DELTAS[l[1]] for l in w if l[0]=='X'),Z)
                dy=sum((DELTAS[l[1]] for l in w if l[0]=='Y'),Z)
                d=(-(dx+dy)/3,(2*dx-dy)/3,(2*dy-dx)/3)
                assert r<=min(d)/n<0
                rates.append((r,w))
                checks['closed_periods']+=1
        if rates:
            r,w=max(rates,key=lambda x:x[0])
            period_best[str(n)]={'rate':r.out(),'word':list(w)}
    pell=[]
    pp,qq=0,1
    pn,qn=1,2
    convergents=[(pp,qq),(pn,qn)]
    for _ in range(5):
        pp,pn=pn,2*pn+pp
        qq,qn=qn,2*qn+qq
        convergents.append((pn,qn))
    for index in (0,2,4,6):
        numerator,q=convergents[index]
        eps=q*TH-numerator
        assert eps>0
        w,row=tight_counts(q,q)
        expected=-eps/(3*q)
        assert min(row)==-2*eps/3
        assert cycle_rate(w)==expected
        assert q*eps==(1+eps*eps)/K(0,2)
        assert expected<=-C/(4*q*q)
        pell.append({'convergent_index':index,'q':q,'physical_period':2*q,
                     'residual':eps.out(),'exact_periodic_rate':expected.out()})
        checks['exact_pell_periods']+=1
    # A small physical witness: two XYY/XY rounds; exact row and period.
    w,row=tight_counts(2,3)
    witness={'word':list(w),'row':[v.out() for v in row],
             'phase':[v.out() for v in phase(row)],'mean':mean(row).out(),
             'free_payoff':min(row).out(),'periodic_rate':cycle_rate(w).out()}
    out={'status':'pass','field_encoding':'[a,b] means a+b*sqrt(2)',
         'alice_boolean_adjacency_power_5':ap,'checks':dict(checks),
         'assignment_sums':assignment,'gap_constant':C.out(),
         'small_witness':witness,'physical_noninjectivity_witness':collision,
         'distinct_base_phases_through_three_rounds':len(small_phases),
         'finite_horizons':horizons,
         'best_short_periods':period_best,'exact_pell_approximants':pell,
         'scope':'Finite replay corroborates the construction. Density and all-period bounds are proved in proof.txt.'}
    print(json.dumps(out,indent=2))
if __name__=='__main__': main()
