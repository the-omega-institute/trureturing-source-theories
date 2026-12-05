"""Independent rational Gaussian-complex check of the complete cold orbit."""
from fractions import Fraction as Q
from dataclasses import dataclass
from pathlib import Path
import runpy, json

@dataclass(frozen=True)
class C:
    r: Q = Q(0)
    i: Q = Q(0)
    def __add__(x,y):
        y=cc(y);return C(x.r+y.r,x.i+y.i)
    __radd__=__add__
    def __neg__(x):return C(-x.r,-x.i)
    def __sub__(x,y):return x+-cc(y)
    def __mul__(x,y):
        y=cc(y);return C(x.r*y.r-x.i*y.i,x.r*y.i+x.i*y.r)
    __rmul__=__mul__
    def star(x):return C(x.r,-x.i)
    def norm2(x):return x.r*x.r+x.i*x.i

def cc(y):return y if isinstance(y,C) else C(Q(y))
def mat(a):return [[cc(x) for x in row] for row in a]
def adj(a):return [[x.star() for x in row] for row in zip(*a)]
def mul(a,b):return [[sum((x*y for x,y in zip(row,col)),C()) for col in zip(*b)] for row in a]
def eye(n):return mat([[int(i==j) for j in range(n)] for i in range(n)])
def diag(v):return mat([[v[i] if i==j else 0 for j in range(len(v))] for i in range(len(v))])
def kron(a,b):return [[x*y for x in rowa for y in rowb] for rowa in a for rowb in b]
def conj(a,b):return mul(mul(a,b),adj(a))

e=mat([[0,1],[0,0]]); z=diag([1,-1]); I=eye(2)
R=eye(4);R[0][0]=R[3][3]=cc(Q(9999,10001));R[3][0]=cc(Q(200,10001));R[0][3]=-R[3][0]
r=list(map(Q,['3/40','1','1/8','2']));T=sum(x**3 for x in r);lam=[x**3/T for x in r]

def energy(U,t,jump):
    J=mul(mul(adj(U),jump),U)
    cells=sum(( (t**3*lam[i]+lam[j]-t**2*r[i]**2*r[j]/T-t*r[i]*r[j]**2/T)*J[i][j].norm2()
               for i in range(4) for j in range(4)),Q(0))
    return Q(9,4*(1+t**3))*cells

def cold(c,s):return mul(kron(I,mat([[c,s],[-s,c]])),R)
# U is the eigenframe, not the state matrix.
E0=energy(R,16,kron(z,e));E1=energy(cold(0,1),16,kron(z,e))
v=Q(9,25);Eint=energy(cold(Q(4,5),Q(3,5)),16,kron(z,e))
D2=(Eint-E0-v*(E1-E0))/(v*v-v);Elinear=E1-E0-D2
rho0=conj(R,diag(lam));s=rho0[0][0].r+rho0[2][2].r
D1=Elinear-12*Q(255,1456)*(1-2*s)
assert Q(18,10**6)<D1<Q(19,10**6)
assert Q(139,1000)<D2<Q(140,1000)
ew=energy(R,2,kron(e,I));checked=0
phases=[C(Q(3,5),Q(4,5)),C(Q(5,13),Q(-12,13)),C(Q(-7,25),Q(24,25))]
for co,si in [(Q(60,61),Q(11,61)),(Q(437,445),Q(84,445)),(Q(4,5),Q(3,5))]:
    for left in phases:
        for right in phases:
            O=mul(mul(diag([left,1]),mat([[co,si],[-si,co]])),diag([right,1]))
            assert mul(adj(O),O)==I
            B=mul(mul(adj(O),e),O);assert B[1][1]==-B[0][0]
            rotated=mul(mul(adj(R),kron(z,B)),R)
            assert rotated[0][0]==rotated[3][3]==B[0][0]
            assert rotated[0][3]==rotated[3][0]==C()
            assert rotated[1][2]==rotated[2][1]==C()
            vv=O[0][1].norm2()
            assert B[0][0].norm2()==vv*(1-vv)
            assert B[0][1].norm2()==(1-vv)**2 and B[1][0].norm2()==vv**2
            U=mul(kron(I,O),R);rho=conj(U,diag(lam))
            q=rho[0][0].r+rho[2][2].r
            assert q==s+(1-2*s)*vv
            assert energy(U,2,kron(e,I))==ew
            assert energy(U,16,kron(z,e))==E0+Elinear*vv+D2*vv*vv
            checked+=1
# Independent direct cell formula agrees exactly with author's root-power code.
root=Path(__file__).resolve().parent
worker=root/'wu-discord-worker-20261205/replay.py'
if not worker.exists():worker=root/'draft-archive/wu-discord-worker-20261205/replay.py'
wu=runpy.run_path(str(worker))
rr=[[x.r for x in row] for row in R]
p1=wu['conjugate'](rr,wu['diag'](r));p2=wu['conjugate'](rr,wu['diag']([x*x for x in r]))
rh=[[x.r for x in row] for row in rho0]
assert E0==wu['exact_energy'](rh,p1,p2,T,16,wu['kron']([[1,0],[0,-1]],[[0,1],[0,0]]))
print(json.dumps({'status':'PASS','exact_complex_frames':checked,'signed_active_plane_scalar':True,'D1':str(D1),'D2':str(D2),'independent_spectral_cell_matches_author':True},indent=2))
