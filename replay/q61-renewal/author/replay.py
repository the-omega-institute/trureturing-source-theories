#!/usr/bin/env python3
"""Exact independent renewal-graph replay; Python standard library only."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering,lru_cache
from collections import deque
import json,sys

@lru_cache(maxsize=None)
def sg(a,b):
 if not b:return (a>0)-(a<0)
 if not a:return (b>0)-(b<0)
 if (a>0)==(b>0):return 1 if a>0 else -1
 d=a*a-2*b*b
 return ((d>0)-(d<0))*(1 if a>0 else -1)

@total_ordering
@dataclass(frozen=True)
class K:
 a:F=F(0)
 b:F=F(0)
 def __post_init__(self):object.__setattr__(self,'a',F(self.a));object.__setattr__(self,'b',F(self.b))
 @staticmethod
 def co(o):return o if isinstance(o,K) else K(o)
 def __add__(self,o):o=K.co(o);return K(self.a+o.a,self.b+o.b)
 __radd__=__add__
 def __neg__(self):return K(-self.a,-self.b)
 def __sub__(self,o):return self+-K.co(o)
 def __rsub__(self,o):return K.co(o)+-self
 def __mul__(self,o):o=K.co(o);return K(self.a*o.a+2*self.b*o.b,self.a*o.b+self.b*o.a)
 __rmul__=__mul__
 def __truediv__(self,o):
  o=K.co(o);d=o.a*o.a-2*o.b*o.b
  assert d
  return K((self.a*o.a-2*self.b*o.b)/d,(self.b*o.a-self.a*o.b)/d)
 def __eq__(self,o):
  try:o=K.co(o)
  except (ValueError,TypeError):return False
  return self.a==o.a and self.b==o.b
 def __lt__(self,o):o=K.co(o);return sg(self.a-o.a,self.b-o.b)<0
 def __hash__(self):return hash((self.a,self.b))
 def __str__(self):return f'{self.a}+({self.b})sqrt(2)'
 def record(self):return [str(self.a),str(self.b)]

Z=K();O=K(1);th=K(-1,1)
mode=sys.argv[1] if len(sys.argv)>1 else 'seam'
assert mode in ('seam','positive')
t,r,b,a=th,3*th/4,th/4,(th/100 if mode=='positive' else Z)
q=O-t;qb=O-b

# Native full square pair maps, including normalization losses and all ties.
def step(s,axis,minus):
 x,y=s if axis==0 else s[::-1]
 angle,toll=(t,r) if axis==0 else (b,b+a)
 qq=O-angle
 if not minus:
  z=min(x+angle,O,y+angle-toll);al=max(Z,-z)
  g=-angle/3-al;xx=max(Z,z);yy=min(O,y+al)
 else:
  u=min(x,y-toll);be=max(Z,qq-u)
  g=qq/3-be;xx=max(Z,u-qq);yy=min(O,y+be)
 return ((xx,yy) if axis==0 else (yy,xx)),g

# Independently evaluate all physical matrices and their pair products.
R=((Z,O,O),(Z,Z,O),(Z,O,Z));L=tuple((K(-1),)*3 for _ in range(3))
def matrix(axis,minus,prep=False):
 angle,toll=(t,r) if axis==0 else (b,b+a)
 h=angle-(1 if minus else 0)
 coupling=O if prep else -toll
 C=((Z,min(O,O-h),O),(-max(Z,-h),Z,O),(Z,coupling,Z));sh=(-h/3,2*h/3,-h/3)
 M=tuple(tuple(C[i][j]+sh[j]-(10 if prep else 0) for j in range(3)) for i in range(3))
 if axis:M=tuple(tuple(M[i][j] for j in (0,2,1)) for i in (0,2,1))
 return M
M={(i,j):matrix(i,j) for i in (0,1) for j in (False,True)}
def apply(S,A):return tuple(min(S[i]+A[i][j] for i in range(3)) for j in range(3))
def literal(s,axis,minus):
 T=apply(apply((Z,)+s,M[axis,minus]),R);g=min(T)
 return (T[1]-g,T[2]-g),g

# An exact pure-X upper slope at old toll theta/2, checked below.
# Raising the actual toll to 3theta/4 only lowers X payoffs; the same
# monotone boundary bias proves the upper bound for the actual X.
# The Y slope is the actual exact pure-Y value.
px=(2-5*th)/15
py=(2-5*th)/60-a/10
p=max(px,py)
c=p+b/3;D=qb/3-a-p
assert px<py<Z and c==K(F(1,30))-a/10 and D==9*c
J=9
assert J*c<=D<(J+1)*c

# Finite pure-X boundary graph at the old toll, plus an actual eigenperiod.
rold=th/2
oldstates=[Z];oldindex={Z:0};oldedges=[];kk=0
while kk<len(oldstates):
 x=oldstates[kk]
 for minus in (False,True):
  if minus:f=max(Z,min(x,O-rold)-q);g=q/3-max(Z,q-x)
  else:f=min(x+t,O);g=-t/3
  if f not in oldindex:oldindex[f]=len(oldstates);oldstates.append(f)
  oldedges.append((kk,oldindex[f],g))
 kk+=1
oldh=[Z]*len(oldstates)
for oldrounds in range(len(oldstates)+1):
 hh=oldh[:]
 for u,v,g in oldedges:hh[v]=max(hh[v],oldh[u]+g-px)
 if hh==oldh:break
 oldh=hh
else:raise AssertionError('pure-X upper certificate did not close')
assert all(oldh[v]>=oldh[u]+g-px for u,v,g in oldedges)
x=rold;GG=Z
for minus in (False,True,False,False,True):
 if minus:f=max(Z,min(x,O-rold)-q);g=q/3-max(Z,q-x)
 else:f=min(x+t,O);g=-t/3
 x=f;GG+=g
assert x==rold and GG==5*px
# Closed dense-seam condition of Theorem208.3: d=b is irrational.
assert t-r==b and b.b!=0
if mode=='positive':
 e=t-r-a
 assert Z<a<t-r and Z<e<q and b>=e and e/q==K(0,F(3,25))

# Whole pure-Y renewal candidates, with ceiling computed by exact tests.
N=0
while N*b<O-a:N+=1
cand=[]
for j in range(N+1):
 s=min(j*b,O-a);dd=O/3-max(qb-s,a)
 val=-b/3+dd/(j+1);cand.append(val)
assert max([-b/3]+cand)==py and cand[9]==py

# Build COMPLETE closures at each bounded Y+ count. No length cutoff.
C=(O,Z)
levels=[];all_edges=[];nodes=[];index={}
seeds={C}
for j in range(J+1):
 states=list(seeds);seen=set(states);kk=0
 while kk<len(states):
  s=states[kk]
  for minus in (False,True):
   z,g=step(s,0,minus)
   if z not in seen:seen.add(z);states.append(z)
  kk+=1
 states.sort(key=lambda z:(z[0].a,z[0].b,z[1].a,z[1].b))
 levels.append(states)
 for s in states:index[j,s]=len(nodes);nodes.append((j,s))
 seeds={step(s,1,False)[0] for s in states}
 print(json.dumps({'completed_layer':j,'states':len(states),'cumulative':len(nodes)}),flush=True)

edges=[];literal_checks=0
for u,(j,s) in enumerate(nodes):
 for axis,minus in [(0,False),(0,True),(1,True)]+([(1,False)] if j<J else []):
  ss,g=step(s,axis,minus)
  assert literal(s,axis,minus)==(ss,g);literal_checks+=1
  jj=0 if axis==1 and minus else j+1 if axis==1 else j
  if axis==1 and minus:assert ss==C
  v=index[jj,ss];edges.append((u,v,g,axis,minus))

# Build and VERIFY a finite exact Bellman certificate for all graph cycles.
# Stabilization, rather than any numerical tolerance or sampled trajectory,
# is the stopping criterion. At most |vertices|-1 rounds are needed for a
# graph with no positive centered cycle; the verified potential is decisive.
h=[Z]*len(nodes)
for rounds in range(len(nodes)+1):
 hh=h[:]
 for u,v,g,axis,minus in edges:hh[v]=max(hh[v],h[u]+g-p)
 if hh==h:break
 h=hh
else:raise AssertionError('no feasible certificate at claimed exact slope')
assert all(h[v]>=h[u]+g-p for u,v,g,axis,minus in edges)

# Literal attaining pure-Y renewal cycle, all competitors retained.
s=C;G=Z
for _ in range(9):s,g=literal(s,1,False);G+=g
s,g=literal(s,1,True);G+=g
assert s==C and G==10*py
# Complete product endpoint inequalities follow from an actual row identity.
P=[M[1,False],R]*9+[M[1,True],R]
S=(Z,)+C
for A in P:S=apply(S,A)
assert S==tuple(v+10*py for v in (Z,)+C)

# For every source and destination, evaluate the WHOLE 20-edge Bob product.
# This dynamic endpoint evaluation sums all 3^19 internal alternatives.
inf=None
for src in range(3):
 T=[None]*3;T[src]=Z
 for A in P:
  T=[min(T[i]+A[i][j] for i in range(3) if T[i] is not None) for j in range(3)]
 for dst in range(3):assert T[dst]>=10*py+((Z,)+C)[dst]-((Z,)+C)[src]

result={'parameters':{'t':t.record(),'r':r.record(),'b':b.record(),'a':a.record()},
 'pure_pair_slopes':{'X_upper_at_smaller_toll':px.record(),'Y_exact':py.record()},
 'pure_X_upper_graph_vertices':len(oldstates),'pure_X_upper_graph_edges':len(oldedges),
 'mode':mode,
 'dense_hypotheses':('d=b irrational, a=0; closed angular contact of208.3' if mode=='seam' else '0<a<d,0<e<q,b>e,e/q=3sqrt(2)/25 irrational; strict208.4'),
 'cutoff':J,
 'cutoff_D':D.record(),'cutoff_c':c.record(),
 'layer_sizes':[len(s) for s in levels], 'vertices':len(nodes),'edges':len(edges),
 'literal_pair_checks':literal_checks,'bellman_rounds':rounds,
 'bellman_coordinate_inequalities':len(edges),'whole_period_endpoint_inequalities':9,
 'optimal_physical_value':(py/2).record(),
 'attaining_physical_period':'(Y_+ R)^9 Y_- R', 'physical_period_length':20,
 'meaning':'Complete analytic renewal cutoff plus finite exact graph certificate; no sampled-word inference.'}
print(json.dumps(result,indent=2),flush=True)
