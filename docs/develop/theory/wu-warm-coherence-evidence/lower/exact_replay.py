"""Independent exact replay for the supplied certificate and a lower-slab extension.
Only stdlib on the verification path. scipy proposes bases in --generate only.
All outputs are confined to this file's directory. No repository/build writes.
"""
import sys
sys.dont_write_bytecode=True
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from functools import lru_cache
import json, hashlib, sys, time
HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'dual'/'coupled-dual-certificate.json'
ZERO=(0,0,0)

def plus(*ps):
 d={}
 for p in ps:
  for k,v in p.items():d[k]=d.get(k,F(0))+v
 return {k:v for k,v in d.items() if v}
def times(p,a):return {k:v*a for k,v in p.items() if v*a}
def prod(p,q):
 d={}
 for i,v in p.items():
  for j,w in q.items():
   k=tuple(x+y for x,y in zip(i,j));d[k]=d.get(k,F(0))+v*w
 return {k:v for k,v in d.items() if v}
def powp(p,n):
 d={ZERO:F(1)}
 for _ in range(n):d=prod(d,p)
 return d
ONE={ZERO:F(1)}
ROOT=[{(1,0,0):F(1)},ONE,{(0,1,0):F(1)},{(0,1,1):F(1)}]
M=[powp(x,3) for x in ROOT];TOTAL=plus(*M)
# Expanded cubic, derived directly from the four physical trace terms.
COST=[]
for t,g,f in [(2,F(1,4),F(765,1456)),(16,F(9,16388),F(765,364))]:
 for i,x in enumerate(ROOT):
  for j,y in enumerate(ROOT):
   COST.append(plus(times(M[i],g*t**3-f),times(M[j],g),times(prod(powp(x,2),y),-g*t*t),times(prod(x,powp(y,2)),-g*t)))
A=[]
for m in range(2):
 for i in range(4):
  a=[0]*32
  for j in range(4):a[16*m+4*i+j]+=1;a[16*m+4*j+i]+=1
  A.append(a)
B=[];BETA=[]
for i in range(4):
 a=[0]*32;a[4*i+i]=a[16+4*i+i]=1;B.append(a);BETA.append(F(1,4))
 for j in range(i):
  a=[0]*32
  for m in range(2):a[16*m+4*i+j]=a[16*m+4*j+i]=1
  B.append(a);BETA.append(F(1))
# Projection-commutator coupling: R=span(psi_1,psi_3), P=Jw Jw*.
COUPLED=[0]*32
COUPLED[4]=COUPLED[14]=4
for i in (1,3):
 for j in (0,2):COUPLED[16+4*i+j]=COUPLED[16+4*j+i]=1

@lru_cache(None)
def logs(x):
 """40 atanh terms after exact reduction to [1,2], outward grid 10^-36."""
 x=F(x);assert x>0
 if x<1:
  a,b=logs(1/x);return -b,-a
 k=0
 while x>2:x/=2;k+=1
 z=(x-1)/(x+1);s=F(0);v=z
 for j in range(40):s+=2*v/F(2*j+1);v*=z*z
 rem=2*v/(81*(1-z*z))
 lo=hi=s
 hi+=rem
 if k:
  a,b=logs(F(2));lo+=k*a;hi+=k*b
 D=10**36
 return F(lo.numerator*D//lo.denominator,D),-F((-hi).numerator*D//hi.denominator,D)
AL=F(255,1456)/logs(F(2))[1]
AU=F(255,1456)/logs(F(2))[0]
LK=tuple(sum(x) for x in zip(logs(F(9,8)),logs(F(4097,4096))))

def unpack(p):
 out={}
 for a,b,c,v in p:
  assert all(type(i) is int and 0<=i<=3 for i in (a,b,c))
  assert (a,b,c) not in out
  out[a,b,c]=F(v)
 return out
def pack(p):return [[*k,str(v)] for k,v in sorted(p.items())]
def evaluate(p,pt):return sum((v*pt[0]**k[0]*pt[1]**k[1]*pt[2]**k[2] for k,v in p.items()),F(0))

def bvalues(p,box):
 """Independent two-step power-basis substitution, then Bernstein conversion."""
 if not p:return (F(0),)
 degrees=tuple(max(k[j] for k in p) for j in range(3))
 # First expand p(lo+(hi-lo)*t) in ordinary t powers.
 power={}
 for n,v in p.items():
  for k in product(*(range(a+1) for a in n)):
   a=v
   for j in range(3):
    lo,hi=box[j];a*=comb(n[j],k[j])*lo**(n[j]-k[j])*(hi-lo)**k[j]
   power[k]=power.get(k,F(0))+a
 ans=[]
 for k in product(*(range(d+1) for d in degrees)):
  ans.append(sum((v*F(comb(k[0],n[0]),comb(degrees[0],n[0]))*F(comb(k[1],n[1]),comb(degrees[1],n[1]))*F(comb(k[2],n[2]),comb(degrees[2],n[2])) for n,v in power.items() if all(n[j]<=k[j] for j in range(3))),F(0)))
 return tuple(ans)
def bounds(p,box):
 vals=bvalues(p,box);return min(vals),max(vals)

def entropy(box):
 (a,b),(c,d),(e,f)=box
 ranges=((a**3,b**3),(F(1),F(1)),(c**3,d**3),((c*e)**3,(d*f)**3))
 center=sum((a+b for a,b in ranges),F(0))/2
 out=plus(times(TOTAL,logs(center)[0]+1-LK[1]),times(ONE,-center))
 for mass,(a,b) in zip(M,ranges):
  fa=-a*logs(a)[1]
  if a==b:out=plus(out,times(ONE,fa))
  else:
   fb=-b*logs(b)[1];slope=(fb-fa)/(b-a)
   out=plus(out,times(mass,slope),times(ONE,fa-slope*a))
 return out

@lru_cache(maxsize=None)
def prepare(family_text,extended):
 f=json.loads(family_text);ys=[unpack(p) for p in f['eq']];zs=[unpack(p) for p in f['ub']]
 rows=B+[COUPLED] if extended else B;rhs=BETA+[F(8)] if extended else BETA
 assert len(ys)==8 and len(zs)==len(rows)
 slack=[]
 for k in range(32):
  slack.append(plus(COST[k],*(times(p,-a[k]) for p,a in zip(ys,A) if a[k]),*(times(p,-b[k]) for p,b in zip(zs,rows) if b[k])))
 objective=plus(*ys,*(times(p,b) for p,b in zip(zs,rhs)))
 return ys,zs,slack,objective

def certify(family,box,extended,margin):
 ys,zs,slack,obj=prepare(json.dumps(family,sort_keys=True),extended)
 rhs=BETA+[F(8)] if extended else BETA
 repair=sum((max(F(0),bounds(z,box)[1])*b for z,b in zip(zs,rhs) if z),F(0))
 for group in (slack[:16],slack[16:]):
  repair+=2*max([F(0)]+[-bounds(p,box)[0] for p in group if p])
 en=entropy(box)
 # Use alpha lower only after checking the entire entropy polynomial positive.
 assert bounds(en,box)[0]>0
 p=plus(obj,times(ONE,-repair),times(en,AL),times(TOTAL,-margin))
 return bounds(p,box)[0],repair

def split(box,domain):
 j=max(range(3),key=lambda j:(box[j][1]-box[j][0])/(domain[j][1]-domain[j][0]))
 a,b=box[j];m=(a+b)/2
 l=list(box);r=list(box);l[j]=(a,m);r[j]=(m,b)
 return tuple(l),tuple(r)
def getbox(path,domain):
 box=domain
 for bit in path:box=split(box,domain)[int(bit)]
 return box

def verify(path,extended,expected_domain,expected_margin):
 start=time.monotonic();raw=Path(path).read_bytes();d=json.loads(raw)
 assert d['version']==1
 domain=tuple(tuple(F(x) for x in row) for row in d['domain']);assert domain==expected_domain
 margin=F(d['margin']);assert margin==expected_margin
 leaves=d['leaves'];paths=set();worst=None
 for leaf in leaves:
  s=leaf['path'];assert set(s)<=set('01') and s not in paths;paths.add(s)
  v,repair=certify(d['families'][leaf['family']],getbox(s,domain),extended,margin)
  assert v>0,(s,float(v))
  # Different logarithm precision and Bernstein degree may strengthen the bounds.
  worst=v if worst is None else min(worst,v)
 assert all(s[:j] not in paths for s in paths for j in range(len(s)))
 assert sum((F(1,2**len(s)) for s in paths),F(0))==1
 return dict(verdict='PASS',sha256=hashlib.sha256(raw).hexdigest(),domain=d['domain'],margin=str(margin),leaves=len(paths),families=len(d['families']),maxdepth=max(map(len,paths)),minimum_unnormalized_excess=str(worst),seconds=round(time.monotonic()-start,3))

# Rational Gaussian elimination for proposer bases; all certificate replay is exact.
def inverse(a):
 n=len(a);a=[[F(v) for v in row]+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
 for j in range(n):
  i=next(i for i in range(j,n) if a[i][j]);a[i],a[j]=a[j],a[i]
  c=a[j][j];a[j]=[v/c for v in a[j]]
  for i in range(n):
   if i!=j:
    c=a[i][j];a[i]=[v-c*w for v,w in zip(a[i],a[j])]
 return [row[n:] for row in a]

def independent(a):
 piv={};sel=[]
 for i,row in enumerate(a):
  v=[F(x) for x in row]
  for j,r in sorted(piv.items()):
   c=v[j];v=[x-c*y for x,y in zip(v,r)]
  j=next((j for j,x in enumerate(v) if x),None)
  if j is not None:
   c=v[j];piv[j]=[x/c for x in v];sel.append(i)
 return sel
FAMILIES={}
def propose(box,extended=True):
 import numpy as np
 from scipy.optimize import linprog
 pt=tuple((a+b)/2 for a,b in box);cost=np.array([float(evaluate(p,pt)) for p in COST])
 rows=B+[COUPLED] if extended else B;rhs=BETA+[F(8)] if extended else BETA
 lp=linprog(cost,A_eq=np.array(A,dtype=float),b_eq=np.ones(8),A_ub=np.array(rows,dtype=float),b_ub=np.array(rhs,dtype=float),bounds=(0,None),method='highs');assert lp.success
 support=[(0,i) for i,x in enumerate(lp.eqlin.marginals) if abs(x)>1e-9]+[(1,i) for i,x in enumerate(lp.ineqlin.marginals) if abs(x)>1e-9]
 tight=[j for j,x in enumerate(lp.lower.marginals) if abs(x)<1e-8]
 system=[[(A if m==0 else rows)[i][j] for m,i in support] for j in tight]
 sel=independent(system);assert len(sel)==len(support)
 key=extended,tuple(support),tuple(tight[j] for j in sel)
 if key in FAMILIES:return FAMILIES[key]
 inv=inverse([system[j] for j in sel]);columns=[tight[j] for j in sel]
 y=[{} for _ in A];z=[{} for _ in rows]
 for (m,i),coeffs in zip(support,inv):
  (y if m==0 else z)[i]=plus(*(times(COST[k],c) for k,c in zip(columns,coeffs)))
 f={'eq':[pack(p) for p in y],'ub':[pack(p) for p in z]};FAMILIES[key]=f
 return f
DOMAIN=((F(49,25),F(51,25)),(F(73,500),F(3,20)),(F(4,25),F(41,50)))
MARGIN=F(1,10000000)
OLD_DOMAIN=((F(49,25),F(51,25)),(F(3,20),F(1,5)),(F(4,25),F(41,50)))
NEW=HERE/'lower-certificate.json'
def generate():
 start=time.monotonic();stack=[('',DOMAIN)];leaves=[];families=[];ids={};visited=0
 while stack:
  path,box=stack.pop();f=propose(box);v,repair=certify(f,box,True,MARGIN);visited+=1
  if v>0:
   text=json.dumps(f,sort_keys=True)
   if text not in ids:ids[text]=len(families);families.append(f)
   leaves.append(dict(path=path,family=ids[text],discovery_lower=str(v),discovery_repair=str(repair)))
  else:
   assert len(path)<36,(path,box,float(v))
   lo,hi=split(box,DOMAIN);stack.extend([(path+'1',hi),(path+'0',lo)])
  if visited%100==0:print(json.dumps(dict(visited=visited,leaves=len(leaves),pending=len(stack),families=len(families),seconds=round(time.monotonic()-start,1))),flush=True)
 data=dict(version=1,domain=[[str(x) for x in row] for row in DOMAIN],margin=str(MARGIN),families=families,leaves=leaves)
 NEW.write_text(json.dumps(data,separators=(',',':'))+'\n')
 print(json.dumps(dict(generation='complete',leaves=len(leaves),families=len(families),seconds=round(time.monotonic()-start,1))),flush=True)

if __name__=='__main__':
 if '--generate' in sys.argv:generate()
 elif '--old' in sys.argv:print(json.dumps(verify(OLD,False,OLD_DOMAIN,F(1,100000)),indent=2))
 else:print(json.dumps(verify(NEW,True,DOMAIN,MARGIN),indent=2))
