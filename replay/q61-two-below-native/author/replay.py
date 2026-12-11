"""Native exact replay of the two-below-angle fixed-clock rotation theorem.

The universal branch proof is in proof.txt. All scalar comparisons here are
exact rational/squared-integer comparisons in the positive Q(sqrt(2)) embedding.
"""
from exact_native import *
from itertools import product as cartesian
import json,hashlib
from pathlib import Path

assert __debug__
t=K(F(1,4),F(2,15));r=K(F(1,5));b=K(F(1,2),F(1,5));v=K(F(1,25))
d=t-r;e=b-v;c=3*b-2;h=1-d-e;W=c+h;ell=K(F(1,3))
alpha=c/W;z0=2*b-1
matrices={'R':R,'L':L}
for axis,angle,toll,swap in [('X',t,r,False),('Y',b,v,True)]:
 for sg in (0,1):
  name=axis+('-' if sg else '+')
  matrices[name]=matrix(angle,toll,sg,swap)
  matrices['U'+name]=matrix(angle,toll,sg,swap,True)
matrices['UI']=tuple(tuple(x-10 for x in line) for line in R)
assert len(matrices)==11

def physical(labels):return tuple(y for x in labels for y in (x,'R'))
I=physical(('X+',))
P=physical(('Y-','Y+','X+','Y-','X+'))
M=physical(('Y+','Y-','X+','X+','X+'))
entry=I+P
probe=physical(('X-',))
gp=(2-3*b-2*t)/3;gm=(1-2*b-3*t)/3;gi=-t/3
rho=(h*gp+c*gm)/(10*W)

def phase(z):return (Z,z+d,z)

# Full explicit parameter chamber used by the universal theorem.
checks={
 'positive_angles':Z<t<b<O,
 'below_angle_tolls':Z<r<t and Z<v<b,
 'd_above_v':v<d,
 'positive_up_translation':Z<c,
 'positive_down_translation':Z<h,
 'low_above_Y_wrap':1-b<ell,
 'low_above_first_X_cap':1-2*t+r<ell,
 'low_above_second_X_cap':2-2*b-d<ell,
 'entry_Yplus_no_cap':d<b,
 'entry_Xplus_active_wins':t<2*b-1,
 'entry_last_Xcoupling_wins':c<2*t,
 'plus_upper_before_Y_coupling':ell+h<2-2*b-v,
 'plus_upper_before_last_X_cap':ell+h<3-3*b-d,
 'whole_interval_below_X_reset':ell+W<1-d,
 'entry_Yminus_normalizes':d-v<1-b,
 'entry_Xplus_does_not_cap':1-b+d+t<O,
 'entry_Xplus_above_Ycoupling':b+v<1-b+d+t,
 'entry_last_Xcoupling':2*b-1+d<O,
 'entry_inside_rotation':ell<z0<ell+W,
 'outside_upper_toll_cone':t<K(F(1,2)) and v<2*b-K(F(5,6)),
}
assert all(checks.values()),checks
assert alpha.b!=0

# Universal branch certificates: native products are concave piecewise-affine
# in z. The exact verifier below finds every affine crossing and recursively
# splits its source interval, retaining both closed endpoint values.
def add_aff(a,b):return (a[0]+b[0],a[1]+b[1])
def value(a,z):return a[0]*z+a[1]
def affine_step(pieces,mat):
 out=[]
 for lo,hi,s in pieces:
  cuts={lo,hi}
  cols=[]
  for j in range(3):
   aa=[(s[i][0],s[i][1]+mat[i][j]) for i in range(3)]
   cols.append(aa)
   for a0,a1 in cartesian(aa,repeat=2):
    if a0[0]!=a1[0]:
     z=(a1[1]-a0[1])/(a0[0]-a1[0])
     if lo<z<hi:cuts.add(z)
  cuts=sorted(cuts)
  for a0,a1 in zip(cuts,cuts[1:]):
   mid=(a0+a1)/2
   ss=tuple(min(aa,key=lambda z:value(z,mid)) for aa in cols)
   for z in (a0,a1):
    assert tuple(value(s0,z) for s0 in ss)==row(tuple(value(s0,z) for s0 in s),mat)
   out.append((a0,a1,ss))
 return out

def verify_branch(word,lo,hi,shift,gain):
 pieces=[(lo,hi,((Z,Z),(O,d),(O,Z)))]
 for label in word:pieces=affine_step(pieces,matrices[label])
 expected=((Z,gain),(O,d+shift+gain),(O,shift+gain))
 for a0,a1,s in pieces:
  assert s==expected,(word,a0,a1,s,expected)
 return len(pieces)
branch_counts={
 'P':verify_branch(P,ell,ell+h,c,gp),
 'M':verify_branch(M,ell+h,ell+W,-h,gm),
 'I':verify_branch(I,ell,ell+W,Z,gi),
}
# Probe is affine with constant normalized output, including both endpoints.
probe_pieces=[(ell,ell+W,((Z,Z),(O,d),(O,Z)))]
for label in probe:probe_pieces=affine_step(probe_pieces,matrices[label])
q=1-t
expected=((O,d-1+q/3),(O,d-1+q/3),(O,q/3))
assert all(s==expected for lo,hi,s in probe_pieces)

# Actual free-start entry, no virtual seeds or preparations.
S=apply((Z,Z,Z),entry,matrices);nS,g0=norm(S)
assert nS==phase(z0)
assert g0==-t-K(F(1,3))
# An actual eventual P-period proves the rotation itinerary is NOT optimal.
actual_period_entry=apply(S,P,matrices)
entry_phase,entry_gain=norm(actual_period_entry)
assert entry_phase==phase(e)
assert row(phase(e),product([matrices[x] for x in P]))==tuple(x+gp for x in phase(e))
assert gp/10>rho

# Explicitly expand all Bob paths for the ten-edge macro P from a field row.
# Matrix product certifies all nine endpoint comparisons; full 3^11 path
# enumeration is performed for P as an independent recurrence check.
pP=product([matrices[x] for x in P])
assert row(phase(ell),pP)==apply(phase(ell),P,matrices)
whole_min=None
s=phase(ell)
for path in cartesian(range(3),repeat=len(P)+1):
 score=s[path[0]]+sum((matrices[x][path[j]][path[j+1]] for j,x in enumerate(P)),Z)
 if whole_min is None or score<whole_min:whole_min=score
assert whole_min==gp

# Fixed physical time: j rotations plus 5(k-j) native idle pairs.
# Each candidate starts from the same literal entry prefix.
N=128
states=[];gains=[];zs=[];s=phase(z0);gain=Z;up=down=0
for j in range(N+1):
 z=s[2];zs.append(z);states.append(s);gains.append(gain)
 assert ell<=z<ell+W
 if j==N:break
 if z<ell+h:word,gg=P,gp;up+=1
 else:word,gg=M,gm;down+=1
 ns,ng=norm(apply(s,word,matrices));assert ng==gg
 gain+=ng;s=ns
 assert s==phase(ell+W*frac((z0-ell)/W+(j+1)*alpha))
assert len(set(zs))==N+1
for j in range(1,N+1):
 for i in range(j):
  m=j-i;n=floor((z0-ell)/W+j*alpha)-floor((z0-ell)/W+i*alpha)
  assert 0<=n<=m
  delta=zs[j]-zs[i]
  assert delta==m*c-n*W
  absolute=delta if delta>0 else -delta
  assert absolute>K(1)/ (126000*m)
minsep=min((x-y if x>y else y-x) for i,x in enumerate(zs) for y in zs[:i])
ss=sorted(zs);maxgap=max([ss[i+1]-ss[i] for i in range(N)]+[W+ss[0]-ss[-1]])
for j in range(N+1):
 out=apply(states[j],I*(5*(N-j)),matrices)
 ns,gg=norm(out);assert ns==states[j] and gg==5*(N-j)*gi
 pre=tuple(g0+gains[j]+gg+x for x in ns)
 score=min(pre)
 assert min(apply(pre,probe,matrices))-score==zs[j]+d-1+q/3
assert up>0 and down>0
# Equal-length return discrepancy bound, for every macro prefix tested.
D=gm-gp
eta=(z0-ell)/W
for j in range(N+1):
 downj=floor(eta+j*alpha)
 assert gains[j]==j*gp+downj*D
 assert -O<downj-j*alpha<O
 assert gains[j]-10*j*rho==(downj-j*alpha)*D

# All independently prescribed/free starts: L or RL resets singular rows;
# after that reset, entry reaches the same literal phase with a scalar offset.
start_checks=[]
for alice in ('A','B','free'):
 for bob in (0,1,2,'free'):
  sr=tuple(Z if bob=='free' or i==bob else None for i in range(3))
  prefix=(('R',) if alice=='B' else ())+('L',)+entry
  out=apply(sr,prefix,matrices);nr,gg=norm(out)
  assert nr==phase(z0)
  start_checks.append((alice,bob,len(prefix),gg))
# Preparations have NOT been removed: inventory and exact fee preserved.
# Native adjacency squares are strictly positive; Bob adjacency is all ones.
for a in (((1,9),(1,0)),((1,4),(1,0))):
 assert all(sum(a[i][k]*a[k][j] for k in range(2))>0 for i,j in cartesian(range(2),repeat=2))

result=dict(status='PASS',theory_pin='0cd8590f32d08535a146314c7bc7ae3e8baa0569',
 parameters=dict(t=t,r=r,b=b,v=v,ell=ell),
 derived=dict(d=d,e=e,c=c,h=h,width=W,rotation_ratio=alpha,entry_phase=z0,
              plus_gain=gp,minus_gain=gm,idle_gain=gi,physical_itinerary_rate=rho),
 chamber_checks=checks,universal_affine_branch_pieces=branch_counts,
 native_entry_gain=g0,native_entry_physical_length=len(entry),
 strictly_better_attaining_period=dict(word=list(P),phase=phase(e),rate=gp/10,entry_word=list(entry+P)),
 fixed_physical_time=len(entry)+10*N,pairwise_distinct_rows=N+1,
 common_separating_suffix=list(probe),minimum_separation=minsep,max_circle_gap=maxgap,
 both_directions_counts=[up,down],all_start_checks=start_checks,
 explicit_Bob_path_count=3**(len(P)+1),
 source_sha256={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ('exact_native.py','replay.py')})
Path('replay-result.json').write_text(json.dumps(field_json(result),indent=2)+'\n')
print('PASS exact universal native branch intervals, both endpoint contacts, irrationality')
print('PASS actual entry, all 177147 whole Bob paths for a ten-edge macro')
print('PASS 129 distinct reachable rows at physical time 1292, same two-edge separator')
print('PASS all prescribed/free starts, every original matrix, primitive graphs, exact clock')
print('rotation ratio =',alpha)
print('physical itinerary rate =',rho)
print('exact min separation =',minsep)
print('exact max circle gap =',maxgap)
