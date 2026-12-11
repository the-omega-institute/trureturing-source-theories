#!/usr/bin/env python3
"""Exact Q(sqrt(2)) arithmetic; no numerical comparisons or dependencies."""
from fractions import Fraction as F
from dataclasses import dataclass
from functools import total_ordering
from itertools import product
import json

@total_ordering
@dataclass(frozen=True)
class K:
    a: F=F(0)
    b: F=F(0)
    def __post_init__(self):
        object.__setattr__(self,'a',F(self.a)); object.__setattr__(self,'b',F(self.b))
    @staticmethod
    def cast(v): return v if isinstance(v,K) else K(v)
    def __add__(self,v):
        v=K.cast(v); return K(self.a+v.a,self.b+v.b)
    __radd__=__add__
    def __neg__(self): return K(-self.a,-self.b)
    def __sub__(self,v): return self+-K.cast(v)
    def __rsub__(self,v): return K.cast(v)+-self
    def __mul__(self,v):
        v=K.cast(v); return K(self.a*v.a+2*self.b*v.b,self.a*v.b+self.b*v.a)
    __rmul__=__mul__
    def __truediv__(self,v):
        v=K.cast(v); z=v.a*v.a-2*v.b*v.b
        return self*K(v.a/z,-v.b/z)
    def __eq__(self,v):
        v=K.cast(v); return self.a==v.a and self.b==v.b
    def sign(self):
        if self.b==0: return (self.a>0)-(self.a<0)
        if self.a==0: return (self.b>0)-(self.b<0)
        if self.a>0 and self.b>0:return 1
        if self.a<0 and self.b<0:return -1
        z=self.a*self.a-2*self.b*self.b
        return ((z>0)-(z<0))*(1 if self.a>0 else -1)
    def __lt__(self,v): return (self-K.cast(v)).sign()<0
    def __abs__(self): return self if self>=0 else -self
    def enc(self): return [str(self.a),str(self.b)]

Z=K(); S=K(0,1); R=K(F(3,4)); reward=K(F(4,5))

def trans(d,t=K(1),radius=R):
    return ((t+d/2,t+d/2+radius),(t-d/2+radius,t-d/2))
def refl(t=reward,radius=R): return ((t+radius,t),(t,t+radius))
M={'P':trans(K(1)),'N':trans(-S),'J':refl()}
D={'P':K(1),'N':-S}
T={'P':K(1),'N':K(1),'J':reward}
def raw(a,Q): return tuple(min(a[i]+Q[i][j] for i in range(2)) for j in range(2))
def phase(x,c):
    y=-x if c=='J' else x+D[c]
    z=max(-R,min(R,y))
    return z,T[c]-abs(y-z)/2,(y!=z)
def graph(letters):
    states=[Z]; idx={Z:0}; edges=[]
    for x in states:
        row=[]
        for c in letters:
            y,g,cut=phase(x,c)
            if y not in idx: idx[y]=len(states); states.append(y)
            row.append((idx[y],c,g,cut))
        edges.append(row)
        assert len(states)<1000
    return states,edges

def cycles(edges):
    result=[]
    for root in range(len(edges)):
        def go(v,seen,es):
            for e in edges[v]:
                w=e[0]
                if w==root: result.append(es+[(v,e)])
                elif w>root and w not in seen: go(w,seen|{w},es+[(v,e)])
        go(root,{root},[])
    return result

def solve(letters):
    states,edges=graph(letters); cs=cycles(edges)
    mean=lambda c:sum((e[2] for _,e in c),Z)/len(c)
    best=max(cs,key=mean); value=mean(best)
    # Finite upper potential H(source) >= g-value+H(target).
    H=[Z for _ in states]
    for _ in range(len(states)-1):
        H=[max([Z]+[g-value+H[w] for w,c,g,cut in row]) for row in edges]
    slacks=[]
    for v,row in enumerate(edges):
        for w,c,g,cut in row:
            slack=value+H[v]-g-H[w]
            assert slack>=0
            slacks.append({'source':v,'letter':c,'target':w,'gain':g.enc(),'strict_reset':cut,'upper_slack':slack.enc()})
    uncut=[c for c in cs if not any(e[3] for _,e in c)]
    resetting=[c for c in cs if any(e[3] for _,e in c)]
    return {'letters':letters,'states':[x.enc() for x in states], 'value':value.enc(),
      'period':''.join(e[1] for _,e in best),'period_start':best[0][0],
      'period_gain':sum((e[2] for _,e in best),Z).enc(),
      'potential':[h.enc() for h in H], 'edges':slacks,
      'simple_cycle_count':len(cs),
      'best_uncut_cycle_rate':max(map(mean,uncut)).enc() if uncut else None,
      'best_resetting_simple_cycle_rate':max(map(mean,resetting)).enc() if resetting else None}

def enumerate_bob(word,start=None):
    costs=[]
    for path in product(range(2),repeat=len(word)+1):
        if start is not None and path[0]!=start:continue
        costs.append(sum((M[c][path[t]][path[t+1]] for t,c in enumerate(word)),Z))
    return min(costs)

# Uniform affine certificates: checking both parameter endpoints proves every
# inequality on the entire real interval, since every expression is affine.
def interval_certificate():
    lo=K(F(7,2))-2*S; hi=K(1)
    records=[]
    for rho in (lo,hi):
        a=(1-rho)/4; value=(3+rho)/4
        states,edges=graph(list('PNJ'))
        H=[-K(F(1,8))+3*a,2*a,a,a,Z,Z,2*a,3*a,3*a]
        assert len(states)==len(H)
        endpoint_slacks=[]
        for v,row in enumerate(edges):
            assert H[v]+abs(states[v])/2>=H[0]
            for w,c,g,cut in row:
                if c=='J':g=rho
                slack=value+H[v]-g-H[w]
                assert slack>=0
                endpoint_slacks.append({'source':v,'letter':c,'target':w,'slack':slack.enc()})
        # Prefix P, then the native eight-edge cycle, from physical zero.
        x=Z;m=Z
        Qrho=dict(M);Qrho['J']=refl(rho)
        rawrow=(Z,Z)
        word='P'+'NPJPNPJP'*3
        for n,c in enumerate(word,1):
            rawrow=raw(rawrow,Qrho[c]);x,g,_=phase(x,c)
            if c=='J':g=rho
            m+=g
            assert rawrow==(m+x/2,m-x/2)
            assert min(rawrow)>=n*value-K(F(1,2))
        # Both reflected pairs, including the true initial transient.
        pairvalue=(1+rho)/2;b=(1-rho)/2
        for letters,H0 in [('PJ',K(F(7,8))-pairvalue),('NJ',K(F(11,8))-S/2-pairvalue)]:
            xs,es=graph(list(letters)); HH=[H0,Z,b,Z,b]
            assert len(xs)==5
            for v,row in enumerate(es):
                for w,c,g,cut in row:
                    if c=='J':g=rho
                    assert pairvalue+HH[v]-g-HH[w]>=0
        assert value> (6-S)/5
        assert value>=pairvalue
        records.append({'reflection_reward':rho.enc(),'value':value.enc(),'pair_reflection_value':pairvalue.enc(),
                        'full_potential':[h.enc() for h in H],
                        'full_edge_inequalities':27,'full_terminal_inequalities':9,
                        'reflected_pair_edge_inequalities':20,'full_slacks':endpoint_slacks})
    # Exact positivity used to compare the pair at the left endpoint.
    assert K(17)-12*S>0
    return records

if __name__=='__main__':
    solutions=[solve(list(s)) for s in ['PNJ','PN','PJ','NJ']]
    checks=0; walks=0
    for n in range(7):
        for letters in product('PNJ',repeat=n):
            w=''.join(letters);a=(Z,Z);x=Z;gain=Z
            for c in w:
                a=raw(a,M[c]);x,g,_=phase(x,c);gain+=g
                assert a[0]-a[1]==x and (a[0]+a[1])/2==gain
            assert min(a)==gain-abs(x)/2
            assert min(a)==enumerate_bob(w)
            walks+=2**(n+1);checks+=1
            if n>0 and n<=4:
                for start in [0,1]:
                    Q=M[w[0]]; b=Q[start]
                    for c in w[1:]:b=raw(b,M[c])
                    assert min(b)==enumerate_bob(w,start)
                    checks+=1;walks+=2**n
    result={'arithmetic':'rational pairs a+b*sqrt(2); exact sign by rational squares',
      'parameters':{'p':K(1).enc(),'q':S.enc(),'radius':R.enc(),'translation_rewards':K(1).enc(),'reflection_reward':reward.enc()},
      'matrices':{c:[[z.enc() for z in row] for row in Q] for c,Q in M.items()},
      'solutions':solutions,'raw_bob_checks':checks,'bob_walks_enumerated':walks}
    result['closed_interval_certificate']=interval_certificate()
    states,edges=graph(list('PNJ'))
    reset_cycles=[c for c in cycles(edges) if any(e[3] for _,e in c)]
    mean=lambda c:sum((e[2] for _,e in c),Z)/len(c)
    c=max(reset_cycles,key=mean)
    result['max_resetting_simple_cycle']={'period':''.join(e[1] for _,e in c),'start':states[c[0][0]].enc(),
      'duration':len(c),'gain':sum((e[2] for _,e in c),Z).enc(),'rate':mean(c).enc()}
    with open('replay-output.json','w') as f:json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps({'solutions':[{k:s[k] for k in ['letters','value','period','simple_cycle_count','best_uncut_cycle_rate','best_resetting_simple_cycle_rate']} for s in solutions], 'raw_bob_checks':checks,'bob_walks_enumerated':walks},indent=2))

