"""Standalone certificate audit; standard library, no author checker imports.
Uses the expanded cubic energy and an explicit power-basis conversion.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb
from pathlib import Path
import hashlib,json,time

def padd(a,b):
 out=a.copy()
 for e,v in b.items():out[e]=out.get(e,Q(0))+v
 return {e:v for e,v in out.items() if v}
def pscale(a,c):return {e:v*c for e,v in a.items() if v*c}
def msum(*es):return tuple(sum(x) for x in zip(*es))
def mono(e,v=Q(1)):return {e:v}
zero=(0,0,0)
xs=[(1,0,0),zero,(0,1,0),(0,1,1)]
ms=[msum(e,e,e) for e in xs]
total={}
for e in ms:total=padd(total,mono(e))
cost=[]
for t,g,b in [(2,Q(1,4),Q(765,1456)),(16,Q(9,16388),Q(765,364))]:
 for x in xs:
  for y in xs:
   p=mono(msum(x,x,x),g*t**3-b)
   p=padd(p,mono(msum(y,y,y),g))
   p=padd(p,mono(msum(x,x,y),-g*t*t))
   p=padd(p,mono(msum(x,y,y),-g*t))
   cost.append(p)

def bern(p,box):
 # First substitute x_j = lo_j + width_j v_j in the ordinary power basis.
 expanded={}
 for exp,val in p.items():
  for j in product(*(range(n+1) for n in exp)):
   c=val
   for n,k,(lo,hi) in zip(exp,j,box):c*=comb(n,k)*lo**(n-k)*(hi-lo)**k
   expanded[j]=expanded.get(j,Q(0))+c
 # Then convert each power v^j to Bernstein degree (3,3,3).
 out=[]
 for k in product(range(4),repeat=3):
  v=Q(0)
  for j,c in expanded.items():
   if all(a<=b for a,b in zip(j,k)):
    for a,b in zip(j,k):c*=Q(comb(b,a),comb(3,a))
    v+=c
  out.append(v)
 return min(out),max(out)

LC={}
def logs(x):
 if x in LC:return LC[x]
 if x<1:
  a,b=logs(1/x);out=(-b,-a)
 else:
  n=0;y=x
  while y>=2:y/=2;n+=1
  v=(y-1)/(y+1);w=v;ss=Q(0)
  for j in range(40):ss+=2*w/(2*j+1);w*=v*v
  err=2*w/(81*(1-v*v))
  if n:
   a,b=logs(Q(2)) if x!=2 else (None,None)
   if x==2:
    v=Q(1,3);w=v;ss=Q(0)
    for j in range(40):ss+=2*w/(2*j+1);w*=v*v
    err=2*w/(81*(1-v*v));n=0
   else:ss+=n*a;err+=n*(b-a)
  den=10**36
  out=(Q((ss.numerator*den)//ss.denominator,den),Q(-((-(ss+err).numerator*den)//(ss+err).denominator),den))
 LC[x]=out;return out
alpha=Q(255,1456)/logs(Q(2))[1]
A=[]
for m in range(2):
 for i in range(4):
  row=[Q(0)]*32
  for j in range(4):row[16*m+4*i+j]+=1;row[16*m+4*j+i]+=1
  A.append(row)
B=[];b=[]
for i in range(4):
 row=[Q(0)]*32;row[4*i+i]=row[16+4*i+i]=Q(1);B.append(row);b.append(Q(1,4))
 for j in range(i):
  row=[Q(0)]*32
  for m in range(2):row[16*m+4*i+j]=row[16*m+4*j+i]=Q(1)
  B.append(row);b.append(Q(1))
DOMAIN=((Q(49,25),Q(51,25)),(Q(3,20),Q(1,5)),(Q(4,25),Q(41,50)))
def boxpath(path):
 box=list(DOMAIN)
 for bit in path:
  j=max(range(3),key=lambda k:(box[k][1]-box[k][0])/(DOMAIN[k][1]-DOMAIN[k][0]))
  lo,hi=box[j];mid=(lo+hi)/2;box[j]=(lo,mid) if bit=='0' else (mid,hi)
 return box

def entropy(box):
 (r,R),(c,C),(u,U)=box
 ranges=[(r**3,R**3),(Q(1),Q(1)),(c**3,C**3),((c*u)**3,(C*U)**3)]
 center=sum((a+b for a,b in ranges),Q(0))/2
 const=logs(center)[0]+1-logs(Q(9,8))[1]-logs(Q(4097,4096))[1]
 p=padd(pscale(total,const),mono(zero,-center))
 for e,(lo,hi) in zip(ms,ranges):
  if lo==hi:p=padd(p,mono(zero,-lo*logs(lo)[1]))
  else:
   v=-lo*logs(lo)[1];V=-hi*logs(hi)[1];slope=(V-v)/(hi-lo)
   p=padd(p,mono(e,slope));p=padd(p,mono(zero,v-lo*slope))
 assert bern(p,box)[0]>0
 return p

def parse(rows):return {tuple(row[:3]):Q(row[3]) for row in rows}

def main():
 start=time.time();raw=Path('coupled-dual-certificate.json').read_bytes();data=json.loads(raw)
 assert data['domain']==[[str(x) for x in a] for a in DOMAIN]
 families=[([parse(p) for p in f['eq']],[parse(p) for p in f['ub']]) for f in data['families']]
 paths={leaf['path'] for leaf in data['leaves']};assert len(paths)==len(data['leaves'])
 prefixes=set()
 for p in paths:
  assert set(p)<=set('01')
  for j in range(len(p)):assert p[:j] not in paths;prefixes.add(p[:j])
 # Every internal node must have both children, a distinct explicit completeness check.
 for p in prefixes:assert p+'0' in prefixes|paths and p+'1' in prefixes|paths
 assert '' in prefixes|paths
 minimum=None
 for leaf in data['leaves']:
  box=boxpath(leaf['path']);eq,ub=families[leaf['family']]
  assert len(eq)==8 and len(ub)==10
  obj={};correction=Q(0)
  for p in eq:obj=padd(obj,p)
  for p,rhs in zip(ub,b):
   obj=padd(obj,pscale(p,rhs))
   if p:correction+=max(Q(0),bern(p,box)[1])*rhs
  for m in range(2):
   eps=Q(0)
   for j in range(16):
    k=16*m+j;slack=cost[k]
    for row,p in zip(A,eq):
     if row[k]:slack=padd(slack,pscale(p,-row[k]))
    for row,p in zip(B,ub):
     if row[k]:slack=padd(slack,pscale(p,-row[k]))
    if slack:eps=max(eps,-bern(slack,box)[0])
   correction+=2*eps
  assert correction==Q(leaf['correction'])
  p=padd(obj,pscale(entropy(box),alpha));p=padd(p,mono(zero,-correction))
  p=padd(p,pscale(total,-Q(1,100000)))
  lo=bern(p,box)[0];assert lo>0
  minimum=lo if minimum is None else min(minimum,lo)
 print(json.dumps({'verdict':'PASS','audit':'standalone stdlib checker, expanded energy, power-to-Bernstein conversion, 40-term atanh bounds, explicit complete binary tree','leaves':len(paths),'families':len(families),'normalized_margin':'1/100000','minimum_excess_unnormalized':str(minimum),'sha256':hashlib.sha256(raw).hexdigest(),'seconds':round(time.time()-start,3)},indent=2))
if __name__=='__main__':main()
