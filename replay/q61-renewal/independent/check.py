"""Independent exact physical-matrix audit of the Q6.1 renewal certificates.

Python standard library; imports neither author replay nor prior checker.
All graph successors are literal min-plus products, not normalized map code.
"""
from fractions import Fraction as F
from functools import total_ordering
from dataclasses import dataclass
from collections import deque
import json

@total_ordering
@dataclass(frozen=True)
class Q:
    u: F = F(0)
    v: F = F(0)
    def __post_init__(self):
        object.__setattr__(self, 'u', F(self.u))
        object.__setattr__(self, 'v', F(self.v))
    @staticmethod
    def lift(x): return x if isinstance(x, Q) else Q(x)
    def __add__(self, x):
        x = Q.lift(x); return Q(self.u+x.u, self.v+x.v)
    __radd__ = __add__
    def __neg__(self): return Q(-self.u, -self.v)
    def __sub__(self, x): return self + -Q.lift(x)
    def __rsub__(self, x): return Q.lift(x) + -self
    def __mul__(self, x):
        x = Q.lift(x)
        return Q(self.u*x.u+2*self.v*x.v, self.u*x.v+self.v*x.u)
    __rmul__ = __mul__
    def __truediv__(self, x):
        x = Q.lift(x); d = x.u*x.u-2*x.v*x.v
        return Q((self.u*x.u-2*self.v*x.v)/d, (self.v*x.u-self.u*x.v)/d)
    def __eq__(self, x):
        x = Q.lift(x); return (self.u,self.v)==(x.u,x.v)
    def __lt__(self, x):
        x = self-Q.lift(x); u,v=x.u,x.v
        if u == 0: return v < 0
        if v == 0: return u < 0
        if (u<0)==(v<0): return u < 0
        return u*u < 2*v*v if u > 0 else u*u > 2*v*v
    def record(self): return [str(self.u),str(self.v)]

Z=Q(); O=Q(1); theta=Q(-1,1)
R=((Z,O,O),(Z,Z,O),(Z,O,Z))
L=tuple((Q(-1),)*3 for _ in range(3))
def row(S,A):
    return tuple(min(S[i]+A[i][j] for i in range(3) if S[i] is not None) for j in range(3))
def product(A,B): return tuple(row(s,B) for s in A)
def mat(t,r,minus,exchange=False,prep=False):
    # Expanded +/- physical matrices in local Bob indices.
    q=1-t; c=O if prep else -r
    if minus:
        A=((q/3,1-2*q/3,1+q/3),(-2*q/3,-2*q/3,1+q/3),(q/3,c-2*q/3,q/3))
    else:
        A=((-t/3,1-t/3,1-t/3),(-t/3,2*t/3,1-t/3),(-t/3,c+2*t/3,-t/3))
    if exchange: A=tuple(tuple(A[i][j] for j in (0,2,1)) for i in (0,2,1))
    if prep: A=tuple(tuple(z-10 for z in s) for s in A)
    return A
def pair(S,A):
    T=row(S,A); g=min(T)
    return tuple(x-g for x in T),g
def feasible(nodes,edges,p):
    # Exact longest centered path potential, checked on every graph arc.
    h=[Z]*len(nodes)
    for rounds in range(len(nodes)+1):
        nxt=h[:]
        for i,j,g in edges: nxt[j]=max(nxt[j],h[i]+g-p)
        if nxt==h: break
        h=nxt
    else: raise AssertionError('positive centered cycle')
    assert all(g+h[i]-h[j]<=p for i,j,g in edges)
    return h,rounds
def run(a):
    t=theta; r=3*theta/4; b=theta/4
    M=[mat(t,r,m) for m in (False,True)]+[mat(b,b+a,m,True) for m in (False,True)]
    A=[product(m,R) for m in M]
    preparations=[mat(t,r,m,prep=True) for m in (False,True)]+[mat(b,b+a,m,True,True) for m in (False,True)]
    preparations.append(tuple(tuple(z-10 for z in s) for s in R))
    for U in preparations:
        assert all(z<=-1 for s in U for z in s)
        assert all(z<=-2 for s in product(U,R) for z in s)
    assert all(z>-1 for s in A[1] for z in s)
    assert all(sum(M[e][i][i] for i in range(3))==0 for e in range(4))
    # Singular/free first rows, all literal first pairs and the forced R.
    starts=[(Z,Z,Z)]+[tuple(Z if i==j else None for i in range(3)) for j in range(3)]
    first_checks=0
    for S in starts:
        for B in A+[R,L]:
            T=row(S,B); low=min(T)
            assert all(low<=x<=low+1 for x in T)
            first_checks+=1
        assert row(S,L)==(Q(-1),)*3
    C=(Z,O,Z)
    # Compute ACTUAL pure-X closure and certify its upper bound, rather
    # than trusting the author's smaller-toll comparison as input.
    xs=[(Z,Z,O)]; xi={xs[0]:0}; xe=[]
    for S in xs:
        u=xi[S]
        for B in A[:2]:
            T,g=pair(S,B)
            if T not in xi: xi[T]=len(xs); xs.append(T)
            xe.append((u,xi[T],g))
    old=(2-5*theta)/15
    feasible(xs,xe,old)
    # Every pure-Y renewal length through saturation, including contact.
    N=0
    while N*b<1-a: N+=1
    yc=[]; S=C; G=Z
    for k in range(N+1):
        T,g=pair(S,A[3]); assert T==C
        d=O/3-max(1-b-min(k*b,1-a),a)
        assert G+g==-(k+1)*b/3+d
        yc.append((G+g)/(k+1))
        S,g=pair(S,A[2]); G+=g
    p=(7-5*Q(0,1))/60-a/10
    assert max([-b/3]+yc)==p and yc[9]==p and old<p
    c=p+b/3; D=(1-b)/3-a-p
    assert c>0 and D==9*c and 9<=N
    nodes=[]; index={}; sizes=[]; seeds={C}
    for j in range(10):
        layer=sorted(seeds,key=lambda S:tuple((x.u,x.v) for x in S)); seen=set(layer)
        for S in layer:
            for B in A[:2]:
                T,g=pair(S,B)
                if T not in seen: seen.add(T); layer.append(T)
        sizes.append(len(layer))
        for S in layer: index[j,S]=len(nodes); nodes.append((j,S))
        seeds={pair(S,A[2])[0] for S in layer}
    edges=[]
    for u,(j,S) in enumerate(nodes):
        for e in ([0,1,3,2] if j<9 else [0,1,3]):
            T,g=pair(S,A[e]); k=j
            if e==2: k=j+1
            if e==3: k=0; assert T==C
            edges.append((u,index[k,T],g))
    h,rounds=feasible(nodes,edges,p)
    # Exact attaining product with all nine source/destination inequalities.
    P=R
    # Identity matrix uses None for infinity; build rows independently.
    endpoint=[]
    for src in range(3):
        S=tuple(Z if i==src else None for i in range(3))
        for e in [2]*9+[3]: S=row(row(S,M[e]),R)
        endpoint.append(S)
    assert row(C,endpoint)==tuple(x+10*p for x in C)
    assert all(endpoint[i][j]>=10*p+C[j]-C[i] for i in range(3) for j in range(3))
    # Closed a=1/3 and a=1 Y contacts on an exact rational square grid.
    contact_checks=0
    for excess in [O/3,O]:
        for x in [Z,O/3,O]:
            for y in [Z,O/3,O]:
                S=(Z,x,y)
                for minus in [False,True]:
                    B=product(mat(b,b+excess,minus,True),R); T,g=pair(S,B)
                    if minus or excess==1: assert T==C
                    if excess==1: assert g==x-excess-b/3-(O*2/3 if minus else 0)
                    contact_checks+=1
    return {'a':a.record(),'layer_sizes':sizes,'vertices':len(nodes),'edges':len(edges),
            'potential_rounds':rounds,'all_arc_inequalities_verified':True,
            'actual_X_boundary_vertices':len(xs),'actual_X_upper':old.record(),
            'Y_saturation_length':N,'J':9,'physical_value':(p/2).record(),
            'first_row_checks':first_checks,'closed_contact_checks':contact_checks,
            'whole_20_edge_endpoint_inequalities':9}

if __name__=='__main__':
    print(json.dumps([run(Z),run(theta/100)],indent=2))
