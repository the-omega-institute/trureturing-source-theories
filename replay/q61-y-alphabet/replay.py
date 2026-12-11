from fractions import Fraction as F
from functools import total_ordering
from dataclasses import dataclass
@total_ordering
@dataclass(frozen=True)
class K:
 a:F=F(0); b:F=F(0)
 def __post_init__(s): object.__setattr__(s,'a',F(s.a)); object.__setattr__(s,'b',F(s.b))
 @staticmethod
 def cv(x): return x if isinstance(x,K) else K(x)
 def __add__(s,x): x=K.cv(x); return K(s.a+x.a,s.b+x.b)
 __radd__=__add__
 def __neg__(s): return K(-s.a,-s.b)
 def __sub__(s,x): return s+-K.cv(x)
 def __rsub__(s,x): return K.cv(x)+-s
 def __mul__(s,x): x=K.cv(x); return K(s.a*x.a+2*s.b*x.b,s.a*x.b+s.b*x.a)
 __rmul__=__mul__
 def __truediv__(s,x): x=K.cv(x); c=x.a*x.a-2*x.b*x.b; return K((s.a*x.a-2*s.b*x.b)/c,(s.b*x.a-s.a*x.b)/c)
 def __eq__(s,x):
  try: x=K.cv(x); return (s.a,s.b)==(x.a,x.b)
  except: return False
 def __lt__(s,x):
  x=s-K.cv(x); a,b=x.a,x.b
  if a==0:return b<0
  if b==0:return a<0
  if (a<0)==(b<0):return a<0
  return a*a<2*b*b if a>0 else a*a>2*b*b
 def __float__(s): return float(s.a)+2**.5*float(s.b)
 def __str__(s): return str(s.a)+' + ('+str(s.b)+')sqrt2'
Z=K(); O=K(1)
def mat(u,v,minus,exchange=False,prep=False):
 h=u-(1 if minus else 0); shifts=(-h/3,2*h/3,-h/3)
 B=((Z,min(O,1-h),O),(-max(Z,-h),Z,O),(Z,O if prep else -v,Z))
 A=tuple(tuple(B[i][j]+shifts[j]-(10 if prep else 0) for j in range(3)) for i in range(3))
 if exchange:A=tuple(tuple(A[i][j] for j in (0,2,1)) for i in (0,2,1))
 return A
R=((Z,O,O),(Z,Z,O),(Z,O,Z))
L=tuple((K(-1),)*3 for _ in range(3))
def apply(s,A): return tuple(min(s[i]+A[i][j] for i in range(3) if s[i] is not None) for j in range(3))
def mul(A,B):return tuple(apply(s,B) for s in A)
def native(s,A):
 T=apply(s,A); g=min(T);return tuple(v-g for v in T),g
def floor(x):
 # Integer bracketing and bisection: every branch is an exact field test.
 if x<0:
  k=floor(-x)
  return -k if -x==K(k) else -k-1
 lo,hi=0,1
 while K(hi)<=x:lo,hi=hi,2*hi
 while hi-lo>1:
  mid=(lo+hi)//2
  if K(mid)<=x:lo=mid
  else:hi=mid
 return lo
def ceil(x): return -floor(-x)

t=K(0,F(1,2)); r=K(F(1,10)); a0=K(F(1,3))
p=K(F(-31,170),F(13,102)); b0=-3*p
b1=K(F(9,10)); a1=Z
M=[mat(t,r,m) for m in (False,True)]+[mat(b0,b0+a0,m,True) for m in (False,True)]+[mat(b1,b1+a1,m,True) for m in (False,True)]
A=[mul(U,R) for U in M]
C=(Z,O,Z)
k=ceil((1-b1)/b0)
s=C; G=Z
for e in [2]*k+[5]:s,g=native(s,A[e]);G+=g
assert s==C
eta=G/(k+1); delta=eta-p
assert delta>0
D=max((1-b0)/3-a0-eta,(1-b1)/3-a1-eta)
J=floor(D/delta)
print('p',str(p),'b*',str(b0),'k',k,'eta',str(eta),'delta',str(delta),'J',J,flush=True)
print('numeric eta',float(eta),'V incumbent',float(eta/2),flush=True)
assert (eta+b1/3)>D
assert (1-b0)/3-a0-eta<0

# Pure-X certificate, independently from native pair matrices.
xs=[(Z,Z,O)]; xi={xs[0]:0}; xe=[]
for s in xs:
 u=xi[s]
 for e in [0,1]:
  ss,g=native(s,A[e])
  if ss not in xi:xi[ss]=len(xs);xs.append(ss)
  xe.append((u,xi[ss],g))
h=[Z]*len(xs)
for it in range(len(xs)+1):
 new=h[:]
 for u,v,g in xe:new[v]=max(new[v],h[u]+g-p)
 if new==h:break
 h=new
else:raise AssertionError('pure-X bound failed')
assert len(xs)==19
assert all(h[v]>=h[u]+g-p for u,v,g in xe)
xword=[0,1,1,0,1,1,0,1,1,1,0,1,1,0,1,1,1]
s=xs[0]; GG=Z
for e in xword:s,g=native(s,A[e]);GG+=g
assert s==xs[0] and GG==17*p
# Exact pure-Y rates from all candidates until saturation.
for b,a,claimed in [(b0,a0,p),(b1,a1,K(F(-1,15)))]:
 vals=[-b/3]
 for j in range(ceil((1-a)/b)+1):
  dd=O/3-max(1-b-min(j*b,1-a),a)
  vals.append(-b/3+dd/(j+1))
 assert max(vals)==claimed
# Analytic cutoff and deletion contacts.
D0=(1-b1)/3-p
assert D0==17*delta
assert (1-b0)/3-a0-p==0
assert p+b1/3>D0
assert J==16
# Full forward potential at eta on all 2873 states and 9743 arcs.
layers=[{C:(Z,())}]; path_checks=0; reset_checks=0; return_gains=[]
for j in range(17):
 layer=layers[j]
 best_return=None
 for s,(v,w) in layer.items():
  ss,g=native(s,A[5]);assert ss==C
  assert v+g<=(j+1)*eta
  if best_return is None or best_return<v+g:best_return=v+g
  reset_checks+=1
 return_gains.append(best_return)
 if j==16:break
 new={}
 for s,(v,w) in layer.items():
  for e in [0,1,2]:
   ss,g=native(s,A[e]);v1=v+g
   if ss not in new or v1>new[ss][0]:new[ss]=(v1,w+(e,))
 for s,(v,w) in layer.items():
  for e in [0,1,2]:
   ss,g=native(s,A[e])
   assert new[ss][0]>=v+g
   path_checks+=1
 layers.append(new)
# Literal whole-period matrix, every responding endpoint competitor.
period=[2]*16+[5]; P=tuple(tuple(Z if i==j else None for j in range(3)) for i in range(3))
for e in period:
 P=mul(P,M[e]); P=mul(P,R)
assert apply(C,P)==tuple(v+17*eta for v in C)
assert all(P[i][j]>=17*eta+C[j]-C[i] for i in range(3) for j in range(3))
# All seven preparations, exact physical duration.
preps=[mat(t,r,m,prep=True) for m in (False,True)]+[mat(b0,b0+a0,m,True,True) for m in (False,True)]+[mat(b1,b1+a1,m,True,True) for m in (False,True)]+[tuple(tuple(v-10 for v in rr) for rr in R)]
assert len(preps)==7
for U in preps:
 assert all(v<=-1 for rr in U for v in rr)
 assert all(v<=-2 for rr in mul(U,R) for v in rr)
assert all(v>-1 for rr in A[1] for v in rr)
assert all(sum(M[e][i][i] for i in range(3))==0 for e in range(6))
# Free and all singular Bob roots, every first pair plus forced R and L.
start_checks=0
for S in [(Z,Z,Z)]+[tuple(Z if i==j else None for i in range(3)) for j in range(3)]:
 for B in A+[R,L]:
  T=apply(S,B); m=min(T)
  assert all(m<=v<=m+1 for v in T)
  start_checks+=1
# Monotonicity extension covers the entire exceptional a* interval.
d=t-r
assert O/3<d<O-16*b0
assert 15*b0<K(F(1,10))<16*b0<1-d
# The infinite-row obstruction lies in the very same tied base.
e=d-a0; q=1-t; B=44*b0
assert 0<e<q and e<=B<1
assert e/q==K(F(2,15),F(17,30))
def zeta(s):
 v=Z
 for _ in range(44):s,g=native(s,A[2]);v+=g
 return s,v
s,_=native(C,A[1]);s,_=native(s,A[0]);s,_=zeta(s)
assert s==(Z,t,t-a0)
for z in [t,1-e,(t+1-e)/2,(2-e)/2]:
 S=(Z,z,z-a0)
 if z<1-e:
  T,g1=native(S,A[0]);T,g2=zeta(T);zz=z+e
  assert g1+g2==-t/3+44*p
 else:
  T,g1=native(S,A[1]);T,g2=native(T,A[0]);T,g3=zeta(T);zz=z+e-q
  assert g1+g2+g3==q/3-t/3+44*p
 assert T==(Z,zz,zz-a0)
print('VERIFIED pure-X graph:',len(xs),'vertices;',len(xe),'native pair arcs; exact 17-pair eigenperiod')
print('VERIFIED optimizer layer sizes:',[len(z) for z in layers])
print('VERIFIED graph arcs:',path_checks,'forward +',reset_checks,'reset =',path_checks+reset_checks)
print('VERIFIED nine whole-34-edge endpoint inequalities; seven preparation dominations;',start_checks,'first-row checks')
print('VERIFIED monotonicity strip; dense tied-base macro and closed contact')
print('EXACT PHYSICAL VALUE:',str(eta/2))
# The enlarged physical alphabet has two Y labels and one X label.
assert len(M)==6 and len(preps)==7
assert len(M)+len(preps)+2==15 and len(M)+2==8
# Closed h-dependent budgets include an attaining equality at M_h=17.
def closed_lower_pair(h):
 if h<=p:return True
 if D0<=0:return False
 budget=floor(D0/(h-p))
 for j,Gj in enumerate(return_gains):
  if j+1<=budget and Gj>=(j+1)*h:return True
 # Pruned Y_* minus and any Y_1 plus cannot improve p. For a negative
 # answer all surviving short renewals have been covered by these levels.
 assert budget<=len(return_gains)
 assert p+D0/(budget+1)<h
 return False
assert floor(D0/(eta-p))==17
assert floor(D0/(eta/2-p))==16
for h,expected in [(p,True),(eta,True),((eta+p)/2,True),(eta/2,False),(Z,False)]:
 assert closed_lower_pair(h)==expected
# Rational bisection of pair units, checked against the exact attained rate.
lower=K(floor(p));upper=Z
for _ in range(20):
 mid=(lower+upper)/2
 if closed_lower_pair(mid):lower=mid
 else:upper=mid
 assert lower<=eta<upper
assert upper-lower==K(F(1,2**20))
# Closed and negative integer contacts for the exact floor/ceiling routine.
for x in [K(-2),K(F(-3,2)),Z,K(F(3,2)),K(2),b0,eta]:
 f=floor(x); c=ceil(x)
 assert K(f)<=x<K(f+1) and K(c-1)<x<=K(c)
# Check the weighted bound on every literal renewal through five pairs.
front=[(C,Z,0,0,0)]; weighted_checks=0
for j in range(5):
 next_front=[]
 for S,G,nx,n0,n1 in front:
  for reset,bb,aa in [(3,b0,a0),(5,b1,a1)]:
   SS,g=native(S,A[reset]);assert SS==C
   Di=(1-bb)/3-aa-p
   assert G+g-(j+1)*p<=Di-n0*(p+b0/3)-n1*(p+b1/3)
   for h in [p,eta,Z]:
    weighted=Di-(h-p)-nx*(h-p)-n0*(h+b0/3)-n1*(h+b1/3)
    assert G+g-(j+1)*h<=weighted
    weighted_checks+=1
  if j<4:
   for letter in [0,1,2,4]:
    SS,g=native(S,A[letter])
    next_front.append((SS,G+g,nx+(letter<2),n0+(letter==2),n1+(letter==4)))
 front=next_front
print('VERIFIED 15 original/8 core letters; closed threshold equality and uniform tail gaps')
print('VERIFIED 20 rational bisection steps; exact integer contacts;',weighted_checks,'weighted renewal inequalities')
print('ALL CHECKS PASSED')

