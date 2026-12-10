"""Independent finite audit for Theory X.487; Python standard library only.

Run python3 -B docs/develop/wu-shared-car-sector-487/audit_replay.py.
It reads the existing SHA-pinned cut rows, imports no author code, and uses
no floating point, network, Git, or search,
and prints a deterministic JSON receipt. Assertions must remain enabled.
"""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from functools import reduce
from math import gcd
from pathlib import Path
import hashlib
import json
import sys
assert not sys.flags.optimize
BASE = Path(__file__).resolve().parent
PIN = 'cbe2a04d7d6b62ec9aeb1501d934044c3a275fe6'
HASHES = {
'../theory/wu-warm-coherence-evidence/sharp/bloch-cuts.json': '3b6eb250d8972f6434221b9c7bf94b28658d1bc52a143ef339fb583e5eaf91f6',
}
for path, digest in HASHES.items():
    assert hashlib.sha256((BASE/path).read_bytes()).hexdigest() == digest, path
fac = json.loads((BASE/next(iter(HASHES))).read_text())
assert len(fac) == 51
I = range(4)
EDGES = list(combinations(I,2))
K = 195468722176
Y = 359556036
Z = [44635062768,2987516103,3493910373,358695666,14493528,22158234,316685028]
RHS = [2,4,0,0,4,8,8]
XROOT = [F(2),F(1),F(1,8),F(1,16)]
MASS = [x**3 for x in XROOT]
T = sum(MASS)
# Wu (2.4), (3.55), p=3, p'=3/2, cap=12 log 2.
alpha_log2 = F(9,2)*F(15,8)*F(255,32)/(12*F(4095,128))
assert alpha_log2 == F(255,1456)
entropy_log2 = 3*T-sum(m*k for m,k in zip(MASS,[3,0,-9,-12]))
assert entropy_log2 == F(12399,4096)
OFFSET = alpha_log2*entropy_log2
assert OFFSET == F(3161745,5963776) and T == F(36873,4096)
FIELD = [3*alpha_log2,12*alpha_log2]

def shape(v): return [[v[a*16+4*i:a*16+4*i+4] for i in I] for a in range(2)]
def flatten(v): return [x for a in v for r in a for x in r]
def occ(v,a,i): return sum(v[a][i])
def crossing(v,a,A): return sum(v[a][i][j]+v[a][j][i] for i in A for j in I if j not in A)
def forms(v):
    r = [v[1][0][1]+v[1][1][0]-2*(occ(v,0,0)-occ(v,0,1))]
    specs = [(1,(0,1),(1,-1)),(-1,(0,1),(1,-1)),(1,(0,3),(-1,-1)),
             (1,(1,3),(1,-1)),(1,(1,3),(1,1)),(1,(2,3),(1,1))]
    for sign,A,e in specs:
        r.append(sign*sum(crossing(v,a,A) for a in (0,1))
                 +2*sum(e[a]*occ(v,a,i) for a in (0,1) for i in A))
    return r

def linear_score(v):
    out = F(0)
    for a,t in enumerate((2,16)):
        for i,j in product(I,repeat=2):
            # Reconstruct from both generator rates and both mixed powers.
            energy = F(9,8)*(F(2,1+t**3)*(MASS[j]-t*XROOT[i]*XROOT[j]**2)
                            +F(2*t**3,1+t**3)*(MASS[i]-XROOT[i]**2*XROOT[j]/t))
            assert energy == F(9,4*(1+t**3))*(t*XROOT[i]-XROOT[j])**2*(t*XROOT[i]+XROOT[j])
            out += (energy-FIELD[a]*MASS[i])*v[a][i][j]
    return out

residual = []
for cell in range(32):
    v = shape([F(k==cell) for k in range(32)])
    bal = sum(v[0][2][j]+v[0][j][2] for j in I)
    residual.append(K*linear_score(v)-Y*bal+sum(z*b for z,b in zip(Z,forms(v))))
assert all(t.denominator==1 for t in residual)
assert residual == [274174633620, 1300780772472, 2127978169608, 2179089998124, 0, 146206194204, 364164237456, 378124443828, 336967627260, 34279903740, 0, 1005443208, 364883349528, 42223872024, 0, 0, -15284565564, 149224133016, 203820811260, 210409109340, 0, -13148063700, 12328415844, 14387971524, 0, 0, 632978376, 1057495308, 0, 0, 318822828, -68740824]
assert K*OFFSET+Y-sum(z*b for z,b in zip(Z,RHS)) == 0
assert all(z>0 for z in Z)
assert [i for i,r in enumerate(residual) if r<0] == [16,21,31]
assert [(i,r) for i,r in enumerate(residual) if i%5==0 and i<16] == [(0,274174633620),(5,146206194204),(10,0),(15,0)]
assert residual[26] == 632978376
assert min(-residual[i] for i in (16,21,31))>0
assert max(-residual[i] for i in (16,21,31)) == 15284565564
assert 146206194204-9*15284565564 == 8645104128 > 0
# Equality support, followed by balance and two positive-multiplier slack tests.
w_support = [(i,j) for i,j in product(I,repeat=2) if residual[4*i+j]==0]
c_support = [(i,j) for i,j in product(I,repeat=2) if residual[16+4*i+j]==0]
assert w_support == [(1,0),(2,2),(3,2),(3,3)]
assert c_support == [(1,0),(2,0),(2,1),(3,0),(3,1)]
for b,r in [(F(0),F(0)),(F(1),F(0)),(F(0),F(1))]:
    v = shape([F(0)]*32)
    v[0][1][0]=1; v[0][2][2]=v[0][3][3]=b; v[0][3][2]=1-2*b
    v[1][2][0]=v[1][3][1]=1-r; v[1][2][1]=v[1][3][0]=r
    assert all(sum(v[a][i][j]+v[a][j][i] for j in I)==1 for a,i in product((0,1),I))
    slack = [b0-f for b0,f in zip(RHS,forms(v))]
    assert slack[3] == 2*r and slack[5] == 4*b-2*r
    if b==r==0: assert OFFSET+linear_score(v)==0

# Independent graph-combinatorial derivation of all eleven normals.
# Any three distinct edges form either a spanning tree or triangle+singleton.
normals = set()
for edges in combinations(EDGES,3):
    deg = [sum(i in e for e in edges) for i in I]
    if 0 in deg:
        n = tuple(int(deg[i]==0) for i in I)
    else:
        vals = {0:1}
        while len(vals)<4:
            changed=False
            for i,j in edges:
                if i in vals and j not in vals: vals[j]=-vals[i];changed=True
                if j in vals and i not in vals: vals[i]=-vals[j];changed=True
            assert changed
        n = tuple(vals[i] for i in I)
    assert all(n[i]+n[j]==0 for i,j in edges)
    normals.add(n)
expected = {tuple(int(i==j) for i in I) for j in I}
expected |= {y for y in product((-1,1),repeat=4) if y[0]==1 and y!=(1,1,1,1)}
assert normals == expected and len(normals)==11
assert sorted(map(list,normals)) == [[0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 0], [1, -1, -1, -1], [1, -1, -1, 1], [1, -1, 1, -1], [1, -1, 1, 1], [1, 0, 0, 0], [1, 1, -1, -1], [1, 1, -1, 1], [1, 1, 1, -1]]
# Incidence parametrization as an exact right inverse on formal coefficients.
def va(*v): return [sum(t) for t in zip(*v)]
def scale(c,v): return [c*x for x in v]
eye6 = [[F(i==j) for j in range(6)] for i in range(6)]
c0,c1,c2,c3,a,b = eye6
p = scale(F(1,2),va(c0,c1,c2,scale(-1,c3)))
u = [a,b,va(c0,scale(-1,a),scale(-1,b)),va(p,scale(-1,a),scale(-1,b)),
     va(c1,scale(-1,p),b),va(c2,scale(-1,p),a)]
assert [va(*(u[e] for e,edge in enumerate(EDGES) if i in edge)) for i in I] == eye6[:4]
# Completeness: first two edge coordinates determine a,b; elimination above
# gives the remaining four. The first two coordinates of the two free columns
# are an identity matrix, so both complex kernel directions are retained.
assert [[u[e][j] for j in (4,5)] for e in (0,1)] == [[1,0],[0,1]]
charges = [1,1,-1,-1]; radii=[F(1,3)]*6
assert all(abs(charges[i])==sum(r for e,r in zip(EDGES,radii) if i in e) for i in I)
gap = sum(t*t for t in charges)-sum(r*abs(charges[i]+charges[j]) for (i,j),r in zip(EDGES,radii))
assert gap == F(8,3)
# Zero charge: opposite edges coincide. Unit triangle with other radii zero
# forces a=b=a+b=0, contradicting all three prescribed unit moduli.
assert u[0][4:]==u[5][4:] and u[1][4:]==u[4][4:] and u[2][4:]==u[3][4:]
triangle = [[1,1,0],[1,0,1],[0,1,1]]
assert (triangle[0][0]*(triangle[1][1]*triangle[2][2]-triangle[1][2]*triangle[2][1])
        -triangle[0][1]*(triangle[1][0]*triangle[2][2]-triangle[1][2]*triangle[2][0])) == -2
# Sparse polynomial expansion of the interference identity, conjugates formal.
def poly(terms): return {tuple(sorted(k)):F(v) for k,v in terms}
def psum(*parts):
    out={}
    for c,A in parts:
        for k,v in A.items():out[k]=out.get(k,F(0))+c*v
    return {k:v for k,v in out.items() if v}
def pmul(A,B):
    out={}
    for a,c in A.items():
        for b,d in B.items():
            k=tuple(sorted(a+b));out[k]=out.get(k,F(0))+c*d
    return {k:v for k,v in out.items() if v}
pu=poly([(('a','C'),1),(('b','D'),1)]);puc=poly([(('A','c'),1),(('B','d'),1)])
pv=poly([(('a','d'),1),(('b','c'),1)]);pvc=poly([(('A','D'),1),(('B','C'),1)])
prod=pmul(poly([(('a','A'),1),(('b','B'),-1)]),poly([(('d','D'),1),(('c','C'),-1)]))
assert not psum((1,pmul(pv,pvc)),(-1,pmul(pu,puc)),(-1,prod))
# Gaussian rationals represented as pairs, independently of author.G.
def g(r=0,i=0):return (F(r),F(i))
def ga(a,b):return (a[0]+b[0],a[1]+b[1])
def gn(a):return (-a[0],-a[1])
def gc(a):return (a[0],-a[1])
def gm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gs(v):return reduce(ga,v,g())
def gnorm(a):return a[0]**2+a[1]**2
for sign in (-1,1):
    a=b=g(1);c=g(F(sign*3,5),F(4,5));d=gc(c)
    assert all(gnorm(t)==1 for t in (a,b,c,d))
    assert gm(a,b)==gm(c,d)==g(1)
    assert ga(gm(a,gc(c)),gm(b,gc(d)))==ga(gm(a,d),gm(b,c))==g(F(sign*6,5))
# With ab=cd=1 and unit moduli, b=conj(a),d=conj(c) forces u=v.
sub={'a':'a','b':'A','c':'c','d':'C','A':'A','B':'a','C':'C','D':'c'}
def subst(A):
    out={}
    for k,v in A.items():
        kk=tuple(sorted(sub[x] for x in k));out[kk]=out.get(kk,0)+v
    return {k:v for k,v in out.items() if v}
assert subst(pu)==subst(pv)
# The annuli [0,2] allow both (0,2) and (6/5,-6/5) separately;
# the first violates the interference identity, the second its stronger phases.
assert 0<=F(6,5)<=2 and F(6,5)!=-F(6,5)

def unit():return [[g(i==j) for j in I] for i in I]
def mm(A,B):return [[gs(gm(A[i][k],B[k][j]) for k in I) for j in I] for i in I]
def star(A):return [[gc(A[j][i]) for j in I] for i in I]
def madd(A,B):return [[ga(A[i][j],B[i][j]) for j in I] for i in I]
U=unit()
for i,j in [(0,2),(1,3)]:
    U[i][i]=U[j][j]=g(F(4,5));U[i][j]=g(F(-3,5));U[j][i]=g(F(3,5))
for i,j,w in [(0,1,g(0,1)),(1,2,g(1)),(2,3,g(0,1))]:
    H=unit();H[i][i]=H[j][j]=g(F(99,101))
    H[i][j]=gm(g(F(-20,101)),gc(w));H[j][i]=gm(g(F(20,101)),w)
    assert mm(star(H),H)==unit()
    U=mm(U,H)
U=[[r[j] for j in (3,1,2,0)] for r in U]
assert mm(star(U),U)==unit()
J=[[[g() for j in I] for i in I] for a in (0,1)]
J[0][0][2]=J[0][1][3]=g(1);J[1][0][1]=g(1);J[1][2][3]=g(-1)
A=[mm(mm(star(U),j),U) for j in J]
ZERO=[[g() for j in I] for i in I]
assert all(mm(a,a)==ZERO and madd(mm(a,star(a)),mm(star(a),a))==unit() for a in A)
assert madd(mm(A[0],A[1]),mm(A[1],A[0]))==ZERO
assert madd(mm(A[0],star(A[1])),mm(star(A[1]),A[0]))==ZERO
V=[[[gnorm(t) for t in r] for r in a] for a in A]
z=[[a[i][i] for i in I] for a in A]
assert all(gs(zz)==g() for zz in z)
values=flatten(V)
assert 0<min(values)<=max(values)<1
q=[[occ(V,a,i) for i in I] for a in (0,1)]
assert all(sum(V[a][i][j]+V[a][j][i] for j in I)==1 for a,i in product((0,1),I))
assert all(sum(V[a][i][i] for a in (0,1))<=F(1,4) for i in I)
assert all(sum(V[a][i][j]+V[a][j][i] for a in (0,1))<=1 for i,j in EDGES)
assert all(V[a][i][i]<=q[a][i]*(1-q[a][i]) for a,i in product((0,1),I))
GR=[];minor_witness=[];cap_res=[]
for b in (0,1):
    w=[ga(z[b][0],z[b][j]) for j in (1,2,3)]
    gram=[[gm(t,gc(s))[0] for s in w] for t in w]
    # Exact PSD follows also from construction as a real Gram.
    det=(gram[0][0]*(gram[1][1]*gram[2][2]-gram[1][2]**2)
        -gram[0][1]*(gram[0][1]*gram[2][2]-gram[1][2]*gram[0][2])
        +gram[0][2]*(gram[0][1]*gram[1][2]-gram[1][1]*gram[0][2]))
    minors=[gram[i][i]*gram[j][j]-gram[i][j]**2 for i,j in combinations(range(3),2)]
    assert det==0 and min(minors)>=0 and max(minors)>0
    assert sum(gram[i][i] for i in range(3))==sum(V[b][i][i] for i in I)
    ell=[V[b][i][i] for i in I]
    assert [gram[0][1],gram[0][2],gram[1][2]] == [(ell[0]-ell[1]-ell[2]+ell[3])/2,
        (ell[0]-ell[1]+ell[2]-ell[3])/2,(ell[0]+ell[1]-ell[2]-ell[3])/2]
    signs=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    assert [gm(g(F(1,2)),gs(gm(g(s),v) for s,v in zip(ss,w))) for ss in signs]==z[b]
    for i,j in EDGES:
        r=1-V[1-b][i][j]-V[1-b][j][i]-(q[b][i]-q[b][j])**2-gnorm(ga(z[b][i],z[b][j]))
        assert r>=0 and r*r>=4*V[1-b][i][j]*V[1-b][j][i]
        cap_res.append((r,r*r-4*V[1-b][i][j]*V[1-b][j][i]))
    GR.append(gram);minor_witness.append(max(minors))
# Full weighted family: exhibit one simultaneous perspective point per cut.
Xs=[F(23,1024),F(75,1024),F(367,512),F(367,512),F(75,1024),F(23,1024)]
weighted=[]
for cut,X in zip(EDGES,Xs):
    h=[sum(q[a][i] for i in cut)-1 for a in (0,1)]
    ds=[crossing(V,a,cut) for a in (0,1)]
    qp=sum(map(abs,h));assert qp<=1
    assert sum(ds)>=1+qp**2
    if qp**2>=F(1,3):assert sum(ds)<=3-qp**2
    else:
        r=4+2*qp**2-sum(ds);assert r>=0 and r*r>=12*qp**2
    plus=[sum(V[a][i][j] for i in cut for j in I if j not in cut) for a in (0,1)]
    assert all(2*plus[a]-ds[a]==2*h[a] for a in (0,1))
    assert all(2*plus[a]+ds[1-a]<=4 for a in (0,1))
    for e in product((-1,1),repeat=2):
        mixed=sum(plus[a] if e[a]==1 else ds[a]-plus[a] for a in (0,1))
        assert mixed==sum(ds)/2+sum(e[a]*h[a] for a in (0,1))
    assert 0<X<1
    sl=[ds[0]*X-X*X-h[0]**2,ds[1]*(1-X)-(1-X)**2-h[1]**2,
        (1+h[0]**2-h[1]**2)*X-X*X-h[0]**2]
    assert min(sl)>0
    weighted.append({'cut':cut,'X':X,'residuals':sl})
assert [str(x) for x in Xs] == ['23/1024', '75/1024', '367/512', '367/512', '75/1024', '23/1024']
# All retained finite rows, raw and balance-shifted.
finite=[]
def idx(a,i,j):return 16*a+4*i+j
def row():return [F(0)]*32
def check(r,rhs):
    slack=rhs-sum(t*v for t,v in zip(r,values));assert slack>=0
    shift=[max(F(0),-min(r[16*a:16*a+16])) for a in (0,1)]
    assert slack==rhs+2*sum(shift)-sum((t+shift[k//16])*values[k] for k,t in enumerate(r))
    finite.append(slack)
def bloch(a,i,j,t,s):
    t,s=F(t),F(s);r=row();r[idx(a,i,j)]=r[idx(a,j,i)]=1
    for k in I:r[idx(1-a,i,k)]+=2*t;r[idx(1-a,j,k)]-=2*t
    r[idx(1-a,i,i)]+=1-s;r[idx(1-a,j,j)]+=1-1/s
    check(r,1+t*t)
for i in I:
    r=row();r[idx(0,i,i)]=r[idx(1,i,i)]=1;check(r,F(1,4))
for i,j in EDGES:
    r=row()
    for a in (0,1):r[idx(a,i,j)]=r[idx(a,j,i)]=1
    check(r,F(1))
for a,cut in product((0,1),EDGES):
    r=row()
    for i in cut:
        for j in I:
            if j not in cut:
                r[idx(a,i,j)]=2;r[idx(1-a,i,j)]=r[idx(1-a,j,i)]=1
    check(r,F(4))
for a,(i,j),t in product((0,1),EDGES,('-1','-3/4','-1/2','-1/4','-1/8','1/8','1/4','1/2','3/4','1')):bloch(a,i,j,t,1)
for n in (1,2,3):
    for cut in combinations(I,n):
        check([F(i in cut) for a in (0,1) for i in I for j in I],F(n+1))
        check([F(-(i in cut if a==0 else i not in cut)) for a in (0,1) for i in I for j in I],F(-1))
assert len(finite)==170
for args in fac:bloch(*args)
assert len(finite)==221
stability=[]
for a,i,j in product((0,1),I,I):
    if i==j:continue
    k,l=[t for t in I if t not in (i,j)];B=V[1-a]
    for d in (B[k][j]-B[l][i],B[k][i]-B[l][j],B[j][k]-B[i][l],B[i][k]-B[j][l]):
        stability.append(288*(1-V[a][j][i])-d*d)
assert len(stability)==96 and min(stability)>0
# Four simultaneous incidence systems from the one shared amplitude pair.
edge=[]
for i,j in EDGES:
    a,b,c,d=A[0][i][j],A[0][j][i],A[1][i][j],A[1][j][i]
    pw,pc,v,u=gm(a,b),gm(c,d),ga(gm(a,d),gm(b,c)),ga(gm(a,gc(c)),gm(b,gc(d)))
    assert gnorm(v)-gnorm(u)==(gnorm(a)-gnorm(b))*(gnorm(d)-gnorm(c))
    for val,r2,s2 in [(u,gnorm(a)*gnorm(c),gnorm(b)*gnorm(d)),(v,gnorm(a)*gnorm(d),gnorm(b)*gnorm(c))]:
        assert (gnorm(val)-r2-s2)**2<=4*r2*s2
    assert gnorm(pw)==V[0][i][j]*V[0][j][i] and gnorm(pc)==V[1][i][j]*V[1][j][i]
    edge.append((pw,pc,v,u))
for i in I:
    assert [gs(edge[e][k] for e,ij in enumerate(EDGES) if i in ij) for k in range(4)]==[
        gn(gm(z[0][i],z[0][i])),gn(gm(z[1][i],z[1][i])),
        gm(g(-2),gm(z[0][i],z[1][i])),gm(g(-2),gm(z[0][i],gc(z[1][i])))]
sector=9*(V[0][0][0]+V[0][1][1])-sum(V[1][i][i] for i in (0,1,3))
phi=OFFSET+linear_score(V)
diag=sum(residual[idx(a,i,i)]*V[a][i][i] for a,i in product((0,1),I))/K
bound=(8645104128*(V[0][0][0]+V[0][1][1])+632978376*V[1][2][2])/K
slacks=[b-f for b,f in zip(RHS,forms(V))]
assert sector>0 and min(slacks)>=0 and phi>=diag>=bound>0
assert K*phi==sum(r*v for r,v in zip(residual,values))+sum(z*s for z,s in zip(Z,slacks))
assert sector == F('2681297547663585239112030192/704265643832481075413250625')
assert phi == F('4475912410144994345626000287529092087/2458248312007018057405899835842560000')
assert phi/T == F('497323601127221593958444476392121343/2458848470286316645798821198107170000')
# Prior negative table, independent source transcriptions, correct score/scope.
N=524288000000000000
old=shape([F(v,N) for mat in [
[[125000,0,0,1],[524287999999749999,125000,0,0],[0,1,512000000,0],[0,0,524287998975999999,512000000]],
[[131072000000,65536,0,0],[0,130816125000,131072,0],[524287737855934464,511243928,130432781250,65536],[0,524287737856309464,767062500,130688281250]]]
 for r in mat for v in r])
oldscore=(OFFSET+linear_score(old))/T
assert oldscore == -F(76931065113793,1830480810868736000000000000)
assert -F(1,20000000000)<oldscore<-F(1,25000000000000)<0
floor=-F(7359289369922495097461687,147609972588454871040000000000000000)
assert -F(1,20000000000)<floor<oldscore
assert sum(old[1][i][i] for i in (0,1,3))>9*(old[0][0][0]+old[0][1][1])
assert all(old[a][0][j]*old[a][j][0]==0 for a in (0,1) for j in (1,2,3))
assert all(old[0][0][j]*old[1][0][j]==old[0][j][0]*old[1][j][0]==0 for j in (1,2,3))
assert 4*old[0][0][0]*old[1][0][0]==F(1,2048000000)**2
# Exact source thresholds relevant to interpreting the extension.
assert F(1,8)<F(73,500)<F(3,20)  # outside IV.259 and IV.256 slabs
assert F(1,2)!=1 and F(2)!=16   # four distinct roots, unequal actual odds
report={
'verdict':'PASS','theory_pin':PIN,'sealed_input_sha256':HASHES,
'dual':{'denominator':K,'balance_multiplier':Y,'positive_upper_multipliers':Z,
        'residual_matrices':shape(residual),'sector_coefficient':9,'positive_sector_residual':8645104128,
        'equality':'Exactly W10=W32=C20=C31=1; other entries zero.'},
'incidence':{'real_normals':sorted(normals),'enumerated_triples':20,'complex_free_variables':2,
             'disk_separation_gap':gap,'odd_cycle_determinant':-2,'phase_identity':True,'stronger_phase_obstruction':True},
'physical':{'sector_slack':sector,'Phi':phi,'Delta_rel':phi/T,'H':diag,'sector_lower_Phi':bound,
            'minimum_entry':min(values),'maximum_entry':max(values),'loop_gram_ranks':[2,2],
            'loop_grams':GR,'positive_two_minors':minor_witness,'full_caps':12,
            'weighted_points':weighted,'raw_and_shifted_rows':221,'minimum_finite_slack':min(finite),
            'stability_count':96,'stability_constant':288,'minimum_stability_slack':min(stability),
            'full_CAR':True,'four_shared_incidence_systems':True},
'prior':{'joined_negative_score':oldscore,'floor':floor,'adjoint_exclusion':F(1,2048000000)},
'scope':'Sector theorem plus exact one-relation incidence/annulus criteria. No global physical sign or conjecture closure.'}
print(json.dumps(report,default=str,sort_keys=True,indent=2))
