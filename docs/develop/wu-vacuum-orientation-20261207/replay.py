#!/usr/bin/env python3
"""Exact orientation certificate for the Wu (2,16) vacuum/singles class.
Python >=3.12, standard library only. Run: python3.12 -B replay.py
Writes certificate.json and replay-output.json beside this file.
"""
from fractions import Fraction as F
from itertools import permutations
from math import comb
from pathlib import Path
import hashlib,json,sys
assert sys.version_info >= (3,12)
assert __debug__, 'Run without -O: assertions are certificate checks'

class P:
    def __init__(self,a=0):
        a=list(a) if isinstance(a,(list,tuple)) else [a]
        self.a=tuple(F(x) for x in a)
        while len(self.a)>1 and self.a[-1]==0:self.a=self.a[:-1]
    def __add__(self,b):
        b=p(b);return P([self[k]+b[k] for k in range(max(len(self.a),len(b.a)))])
    __radd__=__add__
    def __neg__(self):return P([-c for c in self.a])
    def __sub__(self,b):return self+-p(b)
    def __rsub__(self,b):return p(b)+-self
    def __mul__(self,b):
        b=p(b);a=[F(0)]*(len(self.a)+len(b.a)-1)
        for i,c in enumerate(self.a):
            for j,d in enumerate(b.a):a[i+j]+=c*d
        return P(a)
    __rmul__=__mul__
    def __truediv__(self,b):return self*F(1,b)
    def __pow__(self,n):
        r=P(1)
        for _ in range(n):r=r*self
        return r
    def __getitem__(self,k):return self.a[k] if k<len(self.a) else F(0)
    def at(self,x):return sum(c*x**i for i,c in enumerate(self.a))
    def __eq__(self,b):return self.a==p(b).a

def p(a):return a if isinstance(a,P) else P(a)
x=P([0,1]);roots=[x,P(16),P(2)]
perms=list(permutations(range(3)))
verts=[[[roots[q[k]]**j for k in range(3)] for j in (1,2,3)] for q in perms]
T=x**3+36872
gw=F(1,4);gc=F(9,16388);fw=F(765,1456);fc=4*fw

def transition(v):
    a,b,c=v;w=c[0]+c[1];q=c[0]+c[2]
    return (gw*(T+7*w-4*(b[0]*a[2]+b[1]*32)-2*(a[0]*b[2]+a[1]*1024))
          +gc*(T+4095*q-256*(b[0]*a[1]+b[2]*32)-16*(a[0]*b[1]+a[2]*1024))
          -fw*w-fc*q)
base=transition(verts[0])
def excess(v):return transition(v)-base
coeff={}
for i in range(6):
    for j in range(i,6):
        if i==j:c=excess(verts[i])
        else:
            mid=[[(a+b)/2 for a,b in zip(u,v)] for u,v in zip(verts[i],verts[j])]
            c=2*excess(mid)-(excess(verts[i])+excess(verts[j]))/2
        assert len(c.a)<=4
        coeff[i,j]=c

# Q(z,a)=sum_i c_ii(a)z_i^2+2 sum_{i<j}c_ij(a)z_i z_j.
# Reconstruct its homogeneous degree-two form from its values, not sampling.
# For the affine part substitute sum(z)=1. Check every linear/quadratic term
# by polarization against the independent transition moments.
def bilinear(v,w):
    a,b,_=v;d,e,_=w
    return (-gw*(4*(b[0]*d[2])+2*(a[0]*e[2]))
            -gc*(256*(b[0]*d[1])+16*(a[0]*e[1])))
def linear(v):return transition(v)-bilinear(v,v)
for i in range(6):
    for j in range(6):
        expected=(linear(verts[i])+linear(verts[j]))/2+(bilinear(verts[i],verts[j])+bilinear(verts[j],verts[i]))/2-base
        assert expected==coeff[min(i,j),max(i,j)]

cert=[]
for (i,j),c in coeff.items():
    # a=2t, and t^k=sum_{l>=k} C(l,k)/C(3,k) B_l^3(t).
    b=[sum(c[k]*2**k*F(comb(l,k),comb(3,k)) for k in range(l+1)) for l in range(4)]
    assert all(v>=0 for v in b)
    reconstructed=P(0)
    for l in range(4):
        reconstructed+=b[l]*comb(3,l)*(x/2)**l*(1-x/2)**(3-l)
    assert reconstructed==c
    if (i,j)!=(0,0):assert c.at(F(1))>0
    cert.append({'pair':[i,j],'power':[str(c[k]) for k in range(4)],'bernstein':[str(v) for v in b]})
assert coeff[0,0]==0
kappa=F(15130223,2982616)
assert coeff[0,5]==(2-x)*(16252799*x**2+22063166*x+60520892)/11930464
assert coeff[5,5]==(2-x)*(7304951*x**2+22063166*x+96312284)/5965232
other=[F(v) for r in cert if r['pair'] not in [[0,0],[0,5],[5,5]] for v in r['bernstein']]
assert len(other)==72 and min(other)==F(987721545,213044)
assert min(other)>2*kappa
assert min(c.at(F(1)) for ij,c in coeff.items() if ij!=(0,0))==F(14119551,1704352)

# Gaussian-rational matrix replay of literal signed CAR and a complex fixture.
class C:
    def __init__(self,r=0,i=0):self.r=F(r);self.i=F(i)
    def __add__(self,b):b=cplx(b);return C(self.r+b.r,self.i+b.i)
    __radd__=__add__
    def __neg__(self):return C(-self.r,-self.i)
    def __sub__(self,b):return self+-cplx(b)
    def __rsub__(self,b):return cplx(b)+-self
    def __mul__(self,b):b=cplx(b);return C(self.r*b.r-self.i*b.i,self.r*b.i+self.i*b.r)
    __rmul__=__mul__
    def __truediv__(self,b):return self*F(1,b)
    def conj(self):return C(self.r,-self.i)
    def abs2(self):return self.r**2+self.i**2
    def __eq__(self,b):b=cplx(b);return self.r==b.r and self.i==b.i
    def encode(self):return [str(self.r),str(self.i)]
def cplx(a):return a if isinstance(a,C) else C(a)
def zero(n=4):return [[C() for _ in range(n)] for _ in range(n)]
def eye(n=4):return [[C(int(i==j)) for j in range(n)] for i in range(n)]
def adj(a):return [[a[j][i].conj() for j in range(len(a))] for i in range(len(a[0]))]
def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def add(a,b):return [[u+v for u,v in zip(r,s)] for r,s in zip(a,b)]
def scale(a,t):return [[u*t for u in r] for r in a]
def tr(a):return sum(a[i][i] for i in range(len(a)))
def diag(a):return [[C(v if i==j else 0) for j in range(len(a))] for i,v in enumerate(a)]
def sub(a,b):return add(a,scale(b,-1))
def norm2(a):return sum(v.abs2() for r in a for v in r)
def rot(i,j,co,si,phase=C(1)):
    a=eye();a[i][i]=a[j][j]=C(co);a[i][j]=-si*phase.conj();a[j][i]=si*phase;return a
Jw=zero();Jw[0][2]=Jw[1][3]=C(1)
Jc=zero();Jc[0][1]=C(1);Jc[2][3]=C(-1)
assert mm(Jw,Jw)==zero() and mm(Jc,Jc)==zero()
assert add(mm(Jw,Jc),mm(Jc,Jw))==zero()
assert add(mm(Jw,adj(Jc)),mm(adj(Jc),Jw))==zero()
for J in [Jw,Jc]:assert add(mm(J,adj(J)),mm(adj(J),J))==eye()
small=(F(39999,40001),F(400,40001));medium=(F(15,17),F(8,17))
U=mm(mm(rot(0,1,*small),rot(0,2,*medium)),rot(1,2,*small,phase=C(0,1)))
assert mm(U,adj(U))==eye()

def mode(Y,J,t):
    Y2=mm(Y,Y);Y3=mm(Y2,Y);mass=tr(Y3).r
    occupation=tr(mm(Y3,mm(J,adj(J)))).r
    m23=tr(mm(mm(mm(Y2,J),Y),adj(J)))
    m13=tr(mm(mm(mm(Y,J),Y2),adj(J)))
    assert m23.i==m13.i==0
    return F(9,4*(1+t**3))*(mass+(t**3-1)*occupation-t**2*m23.r-t*m13.r)

for a in [F(0),F(1,3),F(1),F(2)]:
    Y=mm(mm(U,diag([a,16,2,32])),adj(U));Y2=mm(Y,Y);Y3=mm(Y2,Y)
    mass=a**3+36872
    assert tr(Y3)==mass
    moments=[[M[i][i].r for i in range(3)] for M in [Y,Y2,Y3]]
    # Compare original two signed mixed-power energies with the qutrit formula.
    a1,a2,a3=moments;w=a3[0]+a3[1];q=a3[0]+a3[2]
    raw=(gw*(mass+7*w-4*(a2[0]*a1[2]+a2[1]*32)-2*(a1[0]*a2[2]+a1[1]*1024))
        +gc*(mass+4095*q-256*(a2[0]*a1[1]+a2[2]*32)-16*(a1[0]*a2[1]+a1[2]*1024)))
    assert raw==mode(Y,Jw,2)+mode(Y,Jc,16)

Y=mm(mm(U,diag([1,16,2,32])),adj(U));Y3=mm(mm(Y,Y),Y);mass=36873
rho=scale(Y3,F(1,mass))
w=rho[0][0].r+rho[1][1].r;q=rho[0][0].r+rho[2][2].r
Ew=mode(Y,Jw,2)/mass;Ec=mode(Y,Jc,16)/mass
entropy_cost=fw*(w-F(1,9))+fc*(q-F(1,4097))
delta=Ew+Ec-entropy_cost
assert delta>0
assert 2*rho[0][0].r>F(1654,10000000)
assert q<F(1,25) and Ew<F(9477,1136000)
# Cold marginal eigenvalue s exceeds the old parabolic sufficient strip.
sigma=[[rho[0][0]+rho[2][2],rho[0][1]+rho[2][3]],
       [rho[1][0]+rho[3][2],rho[1][1]+rho[3][3]]]
det=(sigma[0][0]*sigma[1][1]-sigma[0][1]*sigma[1][0]).r
L=F(1,4097);z=L+(q-L)**2/100
assert z<F(1,2) and det>z*(1-z)
# Strong noncommutation of vacuum coupling with its nonvacuum block.
v=[[rho[i][0]] for i in range(1,4)];B=[[rho[i][j] for j in range(1,4)] for i in range(1,4)]
V=mm(v,adj(v));comm=sub(mm(B,V),mm(V,B))
assert norm2(comm)>0
loop=(rho[0][1]*rho[1][2]*rho[2][0]).i
assert loop!=0 and rho[0][1]!=0 and rho[0][2]!=0 and rho[1][2]!=0
# Simplicity of the |11> top eigenline plus both vacuum edges proves
# absence of a nondisturbing local rank-one projective measurement.
assert all(rho[3][i]==0 for i in range(3))

outdir=Path(__file__).resolve().parent
certificate={'domain':'0 <= a <= 2','permutations':[list(q) for q in perms],
 'simplex_degree':2,'root_bernstein_degree':3,'coefficients':cert}
cert_bytes=(json.dumps(certificate,indent=2)+'\n').encode()
(outdir/'certificate.json').write_bytes(cert_bytes)
result={'status':'PASS','arithmetic':'integers and fractions; Gaussian-rational matrix fixtures',
 'polynomials':21,'bernstein_coefficients':84,
 'strictly_positive_bernstein_coefficients':sum(F(v)>0 for r in cert for v in r['bernstein']),
 'other_72_coefficients_minimum':str(min(other)),
 'orientation_floor_coefficient':str(kappa/3),
 'at_a_1_minimum_nonzero_simplex_coefficient':'14119551/1704352',
 'zero_coefficient_locations':[[*r['pair'],k] for r in cert for k,v in enumerate(r['bernstein']) if F(v)==0],
 'polarization_reconstruction':True,'backward_bernstein_reconstruction':True,
 'signed_CAR':True,'literal_signed_energy_fixtures':4,
 'certificate_sha256':hashlib.sha256(cert_bytes).hexdigest(),
 'fixture':{'a':'1','root_ratios':['2','1','1/8','1/16'],
 'U':[[v.encode() for v in r] for r in U],
 'rho':[[v.encode() for v in r] for r in rho],
 'vacuum_mass':str(rho[0][0].r),'warm_empty':str(w),'cold_empty':str(q),
 'warm_energy':str(Ew),'cold_energy':str(Ec),'alpha_relative_entropy':str(entropy_cost),
 'deficit':str(delta),'deficit_decimal_for_reading_only':float(delta),
 'vacuum_nonvacuum_commutator_HS_squared':str(norm2(comm)),
 'imaginary_triangle_loop':str(loop),
 'cold_marginal_determinant':str(det),'outside_old_parabolic_strip':True,
 'trace_distance_from_every_no_vacuum_state_lower_bound':str(2*rho[0][0].r),
 'positive_discord_both_subsystems':True}}
(outdir/'replay-output.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='fixture'},indent=2))
print('fixture deficit =',delta)
print('fixture deficit decimal (display only) =',float(delta))
print('distance from every no-vacuum density >=',2*rho[0][0].r)
