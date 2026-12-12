"""Standalone exact verifier: Python standard library only, no solver imports."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import isqrt
from pathlib import Path
import json
ROOT=Path(__file__).parent
C=json.loads((ROOT/'certificate.json').read_text())
checks=0;minors=0

def check(cond,msg):
 global checks
 checks+=1
 if not cond:raise AssertionError(msg)
def mat(x):
 check(len(x)==3 and all(len(row)==3 for row in x),'3 by 3 matrix shape')
 return [[F(a) for a in row] for row in x]
def add(A,B):return [[A[i][j]+B[i][j] for j in range(3)] for i in range(3)]
def scale(x,A):return [[x*a for a in row] for row in A]
def sub(A,B):return add(A,scale(-1,B))
def tr(A):return sum(A[i][i] for i in range(3))
def dot(A,B):return sum(A[i][j]*B[j][i] for i in range(3) for j in range(3))
I=[[F(i==j) for j in range(3)] for i in range(3)]
Z=scale(F(0),I)
def det(A):
 n=len(A);s=F(0)
 for p in permutations(range(n)):
  term=F((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
  for i in range(n):term*=A[i][p[i]]
  s+=term
 return s
def psd(A,name):
 global minors
 check(all(A[i][j]==A[j][i] for i in range(3) for j in range(3)),name+' symmetry')
 for n in range(1,4):
  for J in combinations(range(3),n):
   minors+=1;check(det([[A[i][j] for j in J] for i in J])>=0,name+' minor '+str(J))

def interval(x):return (F(x),F(x))
def ia(a,b):return (a[0]+b[0],a[1]+b[1])
def ins(a):return (-a[1],-a[0])
def isu(a,b):return ia(a,ins(b))
def im(a,b):
 w=[x*y for x in a for y in b];return(min(w),max(w))
def ic(x,a):return im(interval(x),a)
def maxerr(a,x):return max(abs(a[0]-x),abs(a[1]-x))
N=80
loglo=2*sum((F(1,3)**(2*n+1)/F(2*n+1) for n in range(N)),F(0))
loghi=loglo+2*F(1,3)**(2*N+1)/(F(2*N+1)*(1-F(1,9)))
ll=(loglo,loghi);lhat=(loglo+loghi)/2
D=10**60;a=isqrt(15*D*D);sl=F(a,D);su=F(a+1,D);ss=(sl,su)
check(sl*sl<=15<su*su,'sqrt15 bracket')
check(0<loglo<loghi<1,'positive log2 bracket')
S=[[F(4,5),F(2,5),F(0)],[F(2,5),F(1,5),F(0)],[F(0),F(0),F(0)]]
Q=[[F(5,8),F(0),sl/8],[F(0),F(0),F(0)],[sl/8,F(0),F(3,8)]]
log2sq=im(ll,ll)
pi=[interval(F(1,2)),ic(F(1,2),ll),ic(F(1,4),log2sq)]
ri=[interval(F(1,4)),ic(F(1,2),ll),ic(F(1,2),log2sq)]
pi.append(isu(interval(1),ia(ia(pi[0],pi[1]),pi[2])))
ri.append(isu(interval(1),ia(ia(ri[0],ri[1]),ri[2])))
ph=[F(1,2),lhat/2,lhat*lhat/4];ph.append(1-sum(ph))
rh=[F(1,4),lhat/2,lhat*lhat/2];rh.append(1-sum(rh))
eps=F(1,10**30)
results={}
for name,d in C['sections'].items():
 A=[mat(x) for x in d['preparations']];X=mat(d['X']);Y=mat(d['Y']);s=F(d['s'])
 merged=name=='merged';n=2 if merged else 4
 check(len(A)==n,name+' outcomes')
 for k,M in enumerate(A):
  psd(M,name+' preparation '+str(k));check(tr(M)==1,name+' trace one')
  check(M[0][2]==M[1][2]==M[2][0]==M[2][1]==0,name+' parity')
 if not merged:check(A[3]==[[F(int(i==j==2)) for j in range(3)] for i in range(3)],'tail O')
 pp=[F(1,2),F(1,2)] if merged else ph
 rr=[F(1,4),F(3,4)] if merged else rh
 R0=Z;R1=Z
 for k in range(n):R0=add(R0,scale(pp[k],A[k]));R1=add(R1,scale(rr[k],A[k]))
 psd(sub(add(R0,scale(s,I)),S),name+' source upper')
 psd(sub(add(R1,scale(s,I)),Q),name+' recovery upper')
 ep=F(0) if merged else sum(maxerr(pi[k],ph[k]) for k in range(4))
 er=(F(0) if merged else sum(maxerr(ri[k],rh[k]) for k in range(4)))+(su-sl)/8
 check(ep<=eps and er<=eps,name+' true input/target uncertainty')
 U=2*(s+eps)
 psd(X,name+' dual X');psd(Y,name+' dual Y');check(tr(X)+tr(Y)==2,name+' dual normalization')
 check(X[2][2]==X[0][2]==X[1][2]==X[2][0]==X[2][1]==0,name+' X even')
 B=[[Y[i][j] if (i<2)==(j<2) else F(0) for j in range(3)] for i in range(3)]
 ratios=[F(2),F(2,3)] if merged else [F(2),F(1),F(1,2)]
 caps=[F(x) for x in d['caps']];check(len(caps)==len(ratios),name+' cap cardinality')
 for k,z in enumerate(ratios):psd(sub(scale(caps[k],I),add(scale(z,X),B)),name+' cap '+str(k))
 target=ia(interval(dot(X,S)+Y[0][0]*F(5,8)+Y[2][2]*F(3,8)),ic(Y[0][2]/4,ss))
 cost=interval(0)
 if merged:
  for w,z in zip(rr,caps):cost=ia(cost,interval(w*z))
 else:
  tail=F(d['tail_cap']);check(tail==B[2][2] and F(d['tail_max_ratio'])==F(1,4),'tail identities')
  psd(sub(scale(tail,I),add(scale(F(1,4),X),B)),'uniform infinite tail cap')
  for w,z in zip(ri[:3],caps):cost=ia(cost,ic(z,w))
  cost=ia(cost,ic(tail,ri[3]))
 L=isu(target,cost)[0]
 # Outward decimal rational lower and upper for compact statements.
 den=10**10
 Lshort=F((L*den).numerator//(L*den).denominator,den)
 Ushort=F(-((-U*den).numerator//(-U*den).denominator),den)
 check(L<=U,name+' lower below upper')
 check(Lshort<=L and U<=Ushort,name+' outward rounding')
 results[name]={'lower_exact':str(L),'upper_exact':str(U),'lower':str(Lshort),'upper':str(Ushort),'lower_decimal':float(Lshort),'upper_decimal':float(Ushort),'width':str(Ushort-Lshort)}
lf=F(results['full']['lower']);uf=F(results['full']['upper']);lm=F(results['merged']['lower'])
check(lf*lf>F(15,16),'strictly above largest pairwise floor')
dint=ic(F(1,4),ss)
num=im(dint,isu(interval(2),dint))
den=isu(ic(2,dint),interval(F(4,5)))
check(den[0]>0,'floor-root denominator positive')
xstar=im(num,(1/den[1],1/den[0]))
xnp=ia(interval(F(11,16)),ic(F(1,4),ll))
check(ia(ri[0],ri[1])[1]<F(5,8)<ia(ia(ri[0],ri[1]),ri[2])[0],'Neyman Pearson cutoff count two')
check(xnp[1]<xstar[0],'analytical full floor criterion fails strictly')
check(F(3,4)<xnp[0],'full floor test strictly improves merged test')
check(lm-uf>F(2996,10**6),'strict coarsening gap > .002996')
check(F(results['full']['width'])<F(1,10**8),'full interval width')
check(F(results['merged']['width'])<F(1,10**8),'merged interval width')
R={'status':'passed','arithmetic':'standard-library Fraction, integer sqrt, exhaustive principal minors','checks':checks,'principal_minors':minors,'fixture':C['fixture'],'bounds':results,'coarsening_gap_lower':str(lm-uf),'above_floor_gap_lower':str(lf-su/4),'log2_interval':[str(loglo),str(loghi)],'sqrt15_interval':[str(sl),str(su)],'full_floor_testing_value':'11/16 + log(2)/4','merged_floor_testing_value':'3/4','full_floor_criterion':'strictly fails'}
(ROOT/'verification.json').write_text(json.dumps(R,indent=2)+'\n')
print(json.dumps({k:v for k,v in R.items() if k not in ['log2_interval','sqrt15_interval','bounds']},indent=2))
for name,v in results.items():print(name,v['lower_decimal'],v['upper_decimal'],'width',v['width'])
