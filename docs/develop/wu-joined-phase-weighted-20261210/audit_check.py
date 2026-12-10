"""Portable exact replay of Wu IX.486, derived from the independent audit.

The integer witness and loops are sealed below. Only the Python standard
library is needed. Run from a repository checkout with assertions enabled:
  python3 -B docs/develop/wu-joined-phase-weighted-20261210/audit_check.py
Or pass --bloch-cuts PATH; its exact SHA-256 is always checked.
Literal source formulas are pinned at e77b3f7c6c94457c4fe55bd680b4f72e15970b98.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import argparse
import hashlib
import json
import sys

assert not sys.flags.optimize
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--bloch-cuts', type=Path, default=Path(__file__).resolve().parents[1] /
                    'theory/wu-warm-coherence-evidence/sharp/bloch-cuts.json')
BLOCH_CUTS = parser.parse_args().bloch_cuts
N = 524288000000000000
INTEGER = [
    [[125000,0,0,1], [524287999999749999,125000,0,0],
     [0,1,512000000,0], [0,0,524287998975999999,512000000]],
    [[131072000000,65536,0,0], [0,130816125000,131072,0],
     [524287737855934464,511243928,130432781250,65536],
     [0,524287737856309464,767062500,130688281250]],
]
V = [[[F(x,N) for x in row] for row in mat] for mat in INTEGER]
Z = [[F(x,4096000) for x in row] for row in
     [[2,-2,128,-128], [2048,-2046,2043,-2045]]]
Q = [[sum(row) for row in mat] for mat in V]
PAIRS = list(combinations(range(4),2))
FLAT = [v for mat in V for row in mat for v in row]
MINIMA = {}
def nonnegative(name, values):
    values = list(values)
    assert values and min(values) >= 0, (name,min(values))
    MINIMA[name] = dict(count=len(values),minimum=min(values))
    return values

nonnegative('entries',FLAT)
assert max(FLAT) < 1
assert all(Q[a][i]+sum(V[a][j][i] for j in range(4))==1
           for a in range(2) for i in range(4))
assert all(sum(q)==2 and all(0<=u<=1 for u in q) for q in Q)
shared = [F(1,4)-V[0][i][i]-V[1][i][i] for i in range(4)]
shared += [1-sum(V[a][i][j]+V[a][j][i] for a in range(2)) for i,j in PAIRS]
nonnegative('shared_budgets',shared)
nonnegative('individual_loop_bounds',
            (Q[a][i]*(1-Q[a][i])-V[a][i][i] for a in range(2) for i in range(4)))

# Exact simultaneous real phases imply every separate trace-zero polygon.
grams=[]
for b in range(2):
    assert sum(Z[b])==0 and all(Z[b][i]**2==V[b][i][i] for i in range(4))
    nonnegative('polygons_mode_'+str(b),
                (sum(abs(Z[b][j]) for j in range(4) if j!=i)-abs(Z[b][i])
                 for i in range(4)))
    u=[Z[b][0]+Z[b][j] for j in (1,2,3)]
    G=[[r*s for s in u] for r in u]
    ell=[V[b][i][i] for i in range(4)]
    assert G[0][1]==(ell[0]-ell[1]-ell[2]+ell[3])/2
    assert G[0][2]==(ell[0]-ell[1]+ell[2]-ell[3])/2
    assert G[1][2]==(ell[0]+ell[1]-ell[2]-ell[3])/2
    assert sum(G[i][i] for i in range(3))==sum(ell)
    # Nonzero outer product is PSD of rank exactly one.
    assert any(u)
    assert [sum(u)/2,(u[0]-u[1]-u[2])/2,
            (-u[0]+u[1]-u[2])/2,(-u[0]-u[1]+u[2])/2]==Z[b]
    grams.append(dict(factor=u,matrix=G,rank=1))

caps=[]
for b in range(2):
    for i,j in PAIRS:
        a=1-b
        cross=4*V[a][i][j]*V[a][j][i]
        R=1-V[a][i][j]-V[a][j][i]-(Q[b][i]-Q[b][j])**2-(Z[b][i]+Z[b][j])**2
        # Equivalent to R >= 2 sqrt(V_ij V_ji) + margin.
        r=R-F(1,10**14)
        assert r>=0 and r*r>=cross
        strong=R-F(1,10**11)
        blindR=1-V[a][i][j]-V[a][j][i]-(Q[b][i]-Q[b][j])**2-(abs(Z[b][i])-abs(Z[b][j]))**2
        blindstrong=blindR-F(1,10**11)
        caps.append(dict(loop_mode=b,pair=[i,j],R=R,root_square=cross,
                         remainder_at_margin=r,squared_slack=r*r-cross,
                         margin_1e11_holds=(strong>=0 and strong*strong>=cross),
                         phase_blind_margin_1e11_holds=(blindstrong>=0 and blindstrong*blindstrong>=cross)))
assert len(caps)==12
assert min(c['remainder_at_margin'] for c in caps)>F(1,5*10**12)
assert min(c['squared_slack'] for c in caps)>F(1,2*10**25)

# Full directed capacities imply IV.275.1 by the reverse triangle inequality,
# and imply every rational (271.1) row by Young/tangent inequalities.
# Thus this proves the continuous families, independently of finite fixtures.
occ=[]
for size in (1,2,3):
    for A in combinations(range(4),size):
        B=set(range(4))-set(A)
        occ.extend([size+1-sum(Q[a][i] for a in range(2) for i in A),
                    sum(Q[0][i] for i in A)+sum(Q[1][i] for i in B)-1])
nonnegative('projected_common_occupations',occ)

cuts=[]; oldrank=[]; equalweight=[]
uppertests=[]; mixed=[]
X_VALUES=[F(0),F(999999999,1000000000),F(1,2),F(1,2),F(999999999,1000000000),F(0)]
for A,x in zip(PAIRS,X_VALUES):
    B=set(range(4))-set(A)
    plus=[sum(V[a][i][j] for i in A for j in B) for a in range(2)]
    minus=[sum(V[a][j][i] for i in A for j in B) for a in range(2)]
    D=[plus[a]+minus[a] for a in range(2)]
    h=[sum(Q[a][i] for i in A)-1 for a in range(2)]
    assert all(plus[a]-minus[a]==2*h[a] for a in range(2))
    oldrank += [4-2*plus[a]-D[1-a] for a in range(2)]
    q=sum(map(abs,h));assert q<=1
    total=sum(D)
    equalweight.append(total-1-q*q)
    if q*q>=F(1,3):
        ut=3-q*q-total;assert ut>=0
        branch='3-q^2'
    else:
        r=4+2*q*q-total
        assert r>=0 and r*r>=12*q*q
        ut=r*r-12*q*q
        branch='4+2q^2-2sqrt(3)q'
    uppertests.append(ut)
    for eps in product((-1,1),repeat=2):
        s=sum(plus[a] if eps[a]==1 else minus[a] for a in range(2))
        shift=sum(eps[a]*h[a] for a in range(2))
        assert s==total/2+shift
        # F(q)/2 + shift - s = (F(q)-total)/2 >= 0 above.
        mixed.append(2-s)
    X=[x,1-x];Y=[]
    for a in range(2):
        assert X[a]>=0
        if X[a]==0:
            assert h[a]==0
            Y.append(F(0))
        else:Y.append(h[a]**2/X[a])
    ps=[D[a]-X[a]-Y[a] for a in range(2)]
    ds=1-sum(Y)
    poly=[D[0]*x-x*x-h[0]**2,
          D[1]*(1-x)-(1-x)**2-h[1]**2,
          (1+h[0]**2-h[1]**2)*x-x*x-h[0]**2]
    assert min(ps+[ds]+poly)>=0
    # Compact complete manuscript certificate: nonzero residual bounds.
    bounds=([F(0),F(1,5*10**12),F(0)] if A in ((0,1),(2,3))
            else [F(7,10**18),F(1,10**18),F(8,10**19)] if A in ((0,2),(1,3))
            else [F(7,10),F(7,10),F(6,25)])
    assert all(v>=b for v,b in zip(poly,bounds))
    assert poly==[X[0]*ps[0],X[1]*ps[1],X[0]*X[1]*ds]
    cuts.append(dict(A=A,D=D,h=h,q=q,x=x,polynomial_slacks=poly,
                     perspective_slacks=ps,domain_slack=ds,
                     upper_branch=branch,upper_test=ut))
nonnegative('old_rank_two_rows',oldrank)
nonnegative('equal_weight_lower_profiles',equalweight)
nonnegative('sharp_upper_profile_tests',uppertests)
nonnegative('mixed_directions_at_bound_2',mixed)

# All relabelled IV.277: swapping the two unused labels permutes/signs these
# four gaps, so fixing their increasing order gives the full family (96).
stability=[]
for a in range(2):
    C=V[1-a]
    for i,j in permutations(range(4),2):
        k,l=sorted(set(range(4))-{i,j})
        gaps=[C[k][j]-C[l][i],C[k][i]-C[l][j],
              C[j][k]-C[i][l],C[i][k]-C[j][l]]
        stability += [288*(1-V[a][j][i])-d*d for d in gaps]
nonnegative('literal_288_stability',stability)
assert min(stability)>F(1,10**10)
assert min(oldrank)>F(1,10**9)
assert min(occ)>F(7,10**10)
assert min(uppertests)>F(1,10**12)

# Rebuild the finite rows from literal formulas and pinned JSON, never from
# neighboring author code. Include every balance shift, (272.1).
rows=[]
def addrow(coeff,rhs):
    coeff=list(map(F,coeff));rhs=F(rhs)
    val=rhs-sum(c*v for c,v in zip(coeff,FLAT))
    offsets=[max(F(0),-min(coeff[16*a:16*a+16])) for a in range(2)]
    shifted=[c+offsets[n//16] for n,c in enumerate(coeff)]
    srhs=rhs+2*sum(offsets)
    assert min(shifted)>=0 and srhs>=0
    assert val==srhs-sum(c*v for c,v in zip(shifted,FLAT))
    rows.append(val)
for i in range(4):
    c=[F(0)]*32;c[5*i]=c[16+5*i]=1;addrow(c,F(1,4))
for i,j in PAIRS:
    c=[F(0)]*32
    for a in range(2):c[16*a+4*i+j]=c[16*a+4*j+i]=1
    addrow(c,1)
for a in range(2):
    for A in PAIRS:
        c=[F(0)]*32
        for i in A:
            for j in set(range(4))-set(A):
                c[16*a+4*i+j]=2
                c[16*(1-a)+4*i+j]=c[16*(1-a)+4*j+i]=1
        addrow(c,4)
def bloch(a,i,j,t,s):
    t,s=F(t),F(s);assert s>0
    c=[F(0)]*32;c[16*a+4*i+j]=c[16*a+4*j+i]=1
    for k in range(4):
        c[16*(1-a)+4*i+k]+=2*t;c[16*(1-a)+4*j+k]-=2*t
    c[16*(1-a)+5*i]+=1-s;c[16*(1-a)+5*j]+=1-1/s
    addrow(c,1+t*t)
for a in range(2):
    for i,j in PAIRS:
        for t in ['-1','-3/4','-1/2','-1/4','-1/8','1/8','1/4','1/2','3/4','1']:
            bloch(a,i,j,t,1)
for size in (1,2,3):
    for A in combinations(range(4),size):
        c=[F(int(i in A)) for a in range(2) for i in range(4) for j in range(4)]
        addrow(c,size+1)
        c=[F(-int(i in A if a==0 else i not in A))
           for a in range(2) for i in range(4) for j in range(4)]
        addrow(c,-1)
assert len(rows)==170
bb=BLOCH_CUTS.read_bytes()
assert hashlib.sha256(bb).hexdigest()=='3b6eb250d8972f6434221b9c7bf94b28658d1bc52a143ef339fb583e5eaf91f6'
keys=json.loads(bb);assert len(keys)==51
for row in keys:bloch(*row)
nonnegative('finite_rows_raw_and_shifted',rows)

# Normalize directly from Wu (2.4), (3.55) and both generator rates.
# alpha*log(2): sinh(log(4))=15/8, sinh(log(16))=255/32,
# sinh(log(64))=4095/128. No rounded logarithms occur.
alpha_log2=F(9,2)*F(15,8)*F(255,32)/(12*F(4095,128))
assert alpha_log2==F(255,1456)
x=[F(2),F(1),F(1,8),F(1,16)];m=[u**3 for u in x];T=sum(m)
f=[3*alpha_log2,12*alpha_log2]
energies=[];cost=[]
for a,t in enumerate([F(2),F(16)]):
    down,up=F(2)/(1+t**3),2*t**3/(1+t**3)
    assert F(9,8)*down==F(9,4)/(1+t**3)
    coefficients=[]
    for i,j in product(range(4),repeat=2):
        literal=F(9,8)*(down*(m[j]-t*x[i]*x[j]**2)
                         +up*(m[i]-x[i]**2*x[j]/t))
        factored=F(9,4)/(1+t**3)*(t*x[i]-x[j])**2*(t*x[i]+x[j])
        assert literal==factored
        coefficients.append(literal)
        cost.append(literal-f[a]*m[i])
    energies.append(sum(c*v for c,v in zip(coefficients,FLAT[16*a:16*a+16])))
assert T==F(36873,4096)
gibbs=[[0,1,0,1],[0,0,1,1]]
H_log2=3*T-sum(m[i]*k for i,k in enumerate([3,0,-9,-12]))
assert T/(F(9,8)*F(4097,4096))==8
constant=alpha_log2*H_log2
assert H_log2==F(12399,4096)
assert constant==sum(f[a]*m[i]*gibbs[a][i] for a in range(2) for i in range(4))==F(3161745,5963776)
phi=sum(c*v for c,v in zip(cost,FLAT))+constant
score=phi/T
assert phi==-F(692379586024137,1830034025218048000000000000)
assert score==-F(76931065113793,1830480810868736000000000000)<-F(1,25000000000000)

# Independent coefficient expansion of the inherited IX.484 lower certificate.
def ve(v,a,i,j):return v[16*a+4*i+j]
def qv(v,a,i):return sum(ve(v,a,i,j) for j in range(4))
def gram(v,a):
    l=[ve(v,a,i,i) for i in range(4)]
    A,B,C=(l[0]-l[1]-l[2]+l[3])/2,(l[0]-l[1]+l[2]-l[3])/2,(l[0]+l[1]-l[2]-l[3])/2
    d=v[32+3*a:35+3*a]
    return [[d[0],A,B],[A,d[1],C],[B,C,d[2]]]
eq=[]
for a,i in product(range(2),range(4)):
    eq.append(lambda v,a=a,i=i:qv(v,a,i)+sum(ve(v,a,j,i) for j in range(4)))
for a in range(2):
    eq.append(lambda v,a=a:sum(v[32+3*a:35+3*a])-sum(ve(v,a,i,i) for i in range(4)))
def pairmass(v,i,j):return sum(ve(v,a,i,j)+ve(v,a,j,i) for a in range(2))
def tangent(v,b,i,j,p,t):
    return v[32+3*b+p]+ve(v,1-b,i,j)+ve(v,1-b,j,i)+2*t*(qv(v,b,i)-qv(v,b,j))
def psd(v,a,u):
    G=gram(v,a)
    return -sum(u[i]*G[i][j]*u[j] for i,j in product(range(3),repeat=2))
uw=list(map(F,[0,F(-475187,524288),-1]))
uc=[[F(1),F(-4865,1048576),F(-11325,1048576)],
    [F(1),F(-1309,262144),F(1629,1048576)],
    [F(1),F(-229,65536),F(113015,524288)]]
s=F(37,1048576)
upper=[lambda v:pairmass(v,0,1),lambda v:pairmass(v,2,3),
       lambda v:tangent(v,0,1,2,2,F(1)),lambda v:psd(v,0,uw),
       lambda v:ve(v,1,0,0)+(2*s-1)*qv(v,1,0),
       lambda v:tangent(v,1,0,1,0,F(1,1048576))]
upper += [lambda v,u=u:psd(v,1,u) for u in uc]
rhs=[F(1),F(1),F(2),F(0),s*s,1+F(1,1048576)**2,F(0),F(0),F(0)]
y=[F(n,10**18) for n in [0,0,-278489186849631,182659093186266,-3455428172957467,-1154824291036293,-649353763855720,641726548934644,-3004815764300355,-6354995546807]]
z=[-F(n,10**18) for n in [159523539505484480,32444341862046,653056896321955,3657872660622309,360199773539445212,364582434613959505,32813012946265437,226519634988985558,42627812522671]]
residual=[]
for n in range(38):
    unit=[F(0)]*38;unit[n]=1
    residual.append((cost[n] if n<32 else 0)-sum(c*g(unit) for c,g in zip(y,eq))-sum(c*g(unit) for c,g in zip(z,upper)))
eta=max([F(0)]+[-r for r in residual])
beta=constant+sum(y[:8])+sum(c*r for c,r in zip(z,rhs))
assert eta==F(5570488584079,39093744435200000000000000000)
assert beta==-F(1796260114171642670007,4002222325104640000000000000000)
floor=(beta-5*eta)/T
assert floor==-F(7359289369922495097461687,147609972588454871040000000000000000)>-F(1,20000000000)
assert floor<score

# Literal matrix identities. They hold in every common frame; the resulting
# triangle constraints need not belong to the specified relaxation.
Jw=[[F(0)]*4 for _ in range(4)];Jc=[[F(0)]*4 for _ in range(4)]
Jw[0][2]=Jw[1][3]=1;Jc[0][1]=1;Jc[2][3]=-1
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def tr(A):return [list(r) for r in zip(*A)]
def anti(A,B):
    AB,BA=mm(A,B),mm(B,A)
    return [[AB[i][j]+BA[i][j] for j in range(4)] for i in range(4)]
zero=[[0]*4 for _ in range(4)]
assert mm(Jw,Jw)==mm(Jc,Jc)==anti(Jw,Jc)==anti(Jw,tr(Jc))==zero
for a in range(2):assert all(V[a][0][j]*V[a][j][0]==0 for j in (1,2,3))
nil_gaps=[V[a][0][0] for a in range(2)]
assert min(nil_gaps)>0
assert all(V[0][0][j]*V[1][0][j]==V[0][j][0]*V[1][j][0]==0 for j in (1,2,3))
adjoint_gap=2*abs(Z[0][0]*Z[1][0])
assert adjoint_gap==F(1,2048000000)>0

report=dict(verdict='PASS',theory_pin='e77b3f7c6c94457c4fe55bd680b4f72e15970b98',
            independent_method='Sealed constants; pinned literal formulas; no author code imports',
            checks=MINIMA,occupations=Q,grams=grams,full_directed_capacities=caps,
            full_capacity_margin=F(1,10**14),weighted_cuts=cuts,
            alpha_times_log2=alpha_log2,T=T,entropy_log2=H_log2,entropy_constant=constant,
            mode_energies=energies,numerator=phi,normalized_deficit=score,
            inherited_floor=dict(eta=eta,beta=beta,bound=floor),
            separators=dict(nilpotency_gaps_at_zero=nil_gaps,adjoint_CAR_gap_at_zero=adjoint_gap),
            physical_sign='open; this nonphysical transition table only decides precisely R_G^wt')
print(json.dumps(report,indent=2,default=str))
