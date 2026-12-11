#!/usr/bin/env python3
"""Independent exact audit; stdlib only; no author replay imported or executed."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path('/Users/macstudio/omega/trureturing-source-theories')
HERE = Path(__file__).resolve().parent
checks = []
def check(name, truth):
    if not truth:
        raise AssertionError(name)
    checks.append(name)

# Multiquadratic field Q(sqrt(2),sqrt(43),sqrt(143),i). No rounding.
rad = [2, 43, 143, -1]
class Q:
    def __init__(self, v=0):
        self.c = v if isinstance(v, tuple) else (F(v),)+(F(0),)*15
    def __add__(self, b):
        b = asq(b); return Q(tuple(x+y for x,y in zip(self.c,b.c)))
    __radd__ = __add__
    def __neg__(self): return Q(tuple(-x for x in self.c))
    def __sub__(self,b): return self+-asq(b)
    def __rsub__(self,b): return asq(b)+-self
    def __mul__(self,b):
        b=asq(b); out=[F(0)]*16
        for i,a in enumerate(self.c):
            for j,c in enumerate(b.c):
                if a and c:
                    factor=1
                    for k,r in enumerate(rad):
                        if (i&j)&(1<<k): factor*=r
                    out[i^j]+=a*c*factor
        return Q(tuple(out))
    __rmul__=__mul__
    def __truediv__(self,b): return self*F(1,b)
    def __eq__(self,b): return self.c==asq(b).c
    def conj(self): return Q(tuple(-v if k&8 else v for k,v in enumerate(self.c)))
    def rational(self):
        assert not any(self.c[1:]); return self.c[0]
def asq(v): return v if isinstance(v,Q) else Q(v)
def sq(k):
    a=[F(0)]*16; a[1<<k]=F(1); return Q(tuple(a))
def zero(): return [[Q() for _ in range(4)] for _ in range(4)]
def tr(A): return sum(A[i][i] for i in range(4))
def trans(A): return [list(r) for r in zip(*A)]
def adj(A): return [[v.conj() for v in row] for row in trans(A)]
def mul(A,B):
    return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def add(A,B): return [[A[i][j]+B[i][j] for j in range(4)] for i in range(4)]
def scale(a,A): return [[a*x for x in row] for row in A]
def diag(v): return [[asq(v[i]) if i==j else Q() for j in range(4)] for i in range(4)]
def comm(A,B): return add(mul(A,B),scale(-1,mul(B,A)))
def norm2(A): return sum(x.conj()*x for row in A for x in row).rational()
I=diag([1]*4)
Jw=zero(); Jw[0][2]=Q(1); Jw[1][3]=Q(1)
Jc=zero(); Jc[0][1]=Q(1); Jc[2][3]=Q(-1)
jumps=[Jw,Jc]; odds=[8,4096]; roots=[2,16]
for j,J in enumerate(jumps):
    check('literal CAR '+str(j),add(mul(J,trans(J)),mul(trans(J),J))==I and mul(J,J)==zero())
check('cross CAR',add(mul(Jw,Jc),mul(Jc,Jw))==zero() and add(mul(trans(Jw),Jc),mul(Jc,trans(Jw)))==zero())

r2,r43,r143=sq(0),sq(1),sq(2)
UR=[
 [5*r2*r143/143,5*r2*r143/143,r43*r143/143,Q()],
 [r2*r43*r143/286,r2*r43*r143/286,-10*r143/143,Q()],
 [r2/2,-r2/2,Q(),Q()],
 [Q(),Q(),Q(),Q(1)]
]
UB=[[r2/2,r2/2,Q(),Q()],[Q(),Q(),r2/2,r2/2],
    [Q(),Q(),r2/2,-r2/2],[r2/2,-r2/2,Q(),Q()]]
V=diag([1,sq(3),1,sq(3)])
check('physical phase warm',mul(adj(V),mul(Jw,V))==Jw)
check('physical phase cold',mul(adj(V),mul(Jc,V))==scale(sq(3),Jc))
frames={'multilevel':mul(V,UR),'Bell':mul(V,UB)}
tables={}
for name,U in frames.items():
    check(name+' unitary',mul(U,adj(U))==I and mul(adj(U),U)==I)
    tables[name]=[[[(x.conj()*x).rational() for x in row] for row in mul(adj(U),mul(J,U))] for J in jumps]

# Full Bell gradient coefficient matrices, not only one selected entry.
B=[mul(trans(UB),mul(J,UB)) for J in jumps]
for j,A in enumerate(B):
    N=mul(trans(A),A)
    check('Bell occupation 01 '+str(j),N[0][1]==F(-1,2))
    check('Bell occupation 23 '+str(j),N[2][3]==(F(-1,2) if j==0 else F(1,2)))
    for k in range(4):
        # J diag(v) J* and J* diag(v) J coefficients for each v_k.
        E=diag([int(i==k) for i in range(4)])
        L=mul(A,mul(E,trans(A))); R=mul(trans(A),mul(E,A))
        check('Bell full power coeff '+str((j,k)),
              all(L[i][i]==F(int((i<2)!=(k<2)),4) and R[i][i]==L[i][i] for i in range(4))
              and L[0][1]==F(int(k>=2),4) and R[0][1]==-L[0][1]
              and L[2][3]==F((1 if j==0 else -1)*int(k<2),4) and R[2][3]==-L[2][3]
              and all(L[i][l]==0 and R[i][l]==0 for i in (0,1) for l in (2,3)))
bell_lower=F(9,4)*(F(19,72)-F(87,80)*(F(47,270)+F(252,4097)))
check('A exact lower margin',bell_lower==F(226929,13110400) and bell_lower>F(1,100))
check('A power bounds',(F(29,20)**3>3 and F(6,5)**4>2 and F(5,3)**4<8))

# Compression identity, all six rank-two cuts in each actual fixture.
cut_checks=[]
for name,U in frames.items():
    for pair in combinations(range(4),2):
        P=mul(U,mul(diag([int(k in pair) for k in range(4)]),adj(U)))
        for j,J in enumerate(jumps):
            w=norm2(comm(P,J)); compressed=norm2(mul(P,mul(J,P)))
            check('compression '+str((name,pair,j)),w==2-2*compressed and w<=2)
        cut_checks.append([name,list(pair),str(norm2(comm(P,Jw)))])
Bmargin=F(1,4)-F(5,3)*(F(136,375)/16+F(520,4097))
check('B exact Hessian margin',Bmargin==F(2527,3687300) and Bmargin*F(2,9)==F(2527,16592850) and Bmargin*F(2,9)>F(1,7000))
check('polar ratio improvement',F(1,4)-F(55,28)*F(520,4097)==F(79,114716))

# Complex attained enlargement. Work with Gaussian rationals as pairs.
c,z=F(143,145),F(24,145)
check('new Bloch norm',c*c+z*z==1)
# For block projections diag(q+,q-), Frobenius overlap gives w^2=1-v+ dot v-.
new_w2=[2*z*z,F(2),2-2*z*z]
qplus=[[Q((1+z)/2),-sq(3)*c/2],[sq(3)*c/2,Q((1-z)/2)]]
qminus=[[Q((1-z)/2),-sq(3)*c/2],[sq(3)*c/2,Q((1+z)/2)]]
Pplus=zero(); Pminus=zero(); Pwarm=zero()
for i in range(2):
    for l in range(2):
        Pplus[i][l]=qplus[i][l]; Pplus[i+2][l+2]=qminus[i][l]
        Pminus[i][l]=qplus[i][l]; Pminus[i+2][l+2]=Q(int(i==l))-qminus[i][l]
    Pwarm[i][i]=Q(1)
check('new complex actual projections',all(mul(P,P)==P and adj(P)==P and tr(P)==2 for P in [Pplus,Pminus,Pwarm]))
check('new actual warm commutators',[norm2(comm(P,Jw)) for P in [Pplus,Pwarm,Pminus]]==new_w2)
check('new exact cuts',new_w2==[F(1152,21025),F(2),2-F(1152,21025)])
check('new strict existential coverage',min(new_w2)<F(1,16) and min(new_w2)>F(1,625))
check('new equatorial separation',2*(1-c)==F(4,145) and 2*(1-c)>F(1,10000))

eps=F(1,10**6); x=[1+i*eps for i in range(4)]
T=sum(v**3 for v in x); p=[v**3/T for v in x]
lam=(1+3*eps)**3; lam2=lam**2
check('actual masses',sum(p)==1 and len(set(p))==4 and min(p)/max(p)>F(1,3))
check('all-real comparison constants',all(1/(4*lam)<=v<=lam/4 for v in p) and lam2<F(50001,50000))
def var(f):
    mean=sum(v*t for v,t in zip(p,f)); return sum(v*(t-mean)**2 for v,t in zip(p,f))
def energy(name,f):
    W=tables[name]
    return sum(F(t*t*x[i]**2*x[l]+t*x[i]*x[l]**2,2*(1+zz)*T)*W[j][i][l]*(f[i]-f[l])**2
               for j,(t,zz) in enumerate(zip(roots,odds)) for i in range(4) for l in range(4))
hw,hc=F(1,3),F(136,4097)
edges={}
for name in frames:
    W=tables[name]
    edges[name]={(i,l):sum(h*(W[j][i][l]+W[j][l][i]) for j,h in enumerate([hw,hc])) for i,l in combinations(range(4),2)}
f=[F(1),F(1),F(-26,25),F(-24,25)]
Rf=sum(b*(f[i]-f[l])**2 for (i,l),b in edges['multilevel'].items())/sum(v*v for v in f)
check('C six actual edges',list(edges['multilevel'].values())==[F(1774750,14784627),F(1766285,29569254),F(13795,206778),F(1766285,29569254),F(13795,206778),F(100,429)])
check('C exact nonbinary quotient',Rf==F(4672154585,18495568377))
uniform_cuts=[]; actual_cuts=[]
for mask in range(1,8): # complement chosen to omit index 3
    fcut=[F((mask>>i)&1) for i in range(4)]
    vu=sum(t*t for t in fcut)/4-(sum(fcut)/4)**2
    R=sum(b*(fcut[i]-fcut[l])**2 for (i,l),b in edges['multilevel'].items())/(4*vu)
    uniform_cuts.append(R); actual_cuts.append(energy('multilevel',fcut)/var(fcut))
Rcut=min(uniform_cuts)
check('C exhaust all binary cuts',Rcut==F(3738970,14784627) and uniform_cuts.index(Rcut)==2)
check('C real-band negative margin',F(252669,10**6)-lam2*(Rf+F(4,10**6))>F(1,20000))
check('C real-band all-cut margin',Rcut/lam2-(F(252670,10**6)+eps)>F(1,5000))
check('C variance magnitude',sum(v*v for v in f)/4==F(1251,1250) and F(1251,1250)/lam>1 and var(f)>1)
check('D Bell K22 graph',all(b==(hw+hc)/2 if ((i<2)!=(l<2)) else b==0 for (i,l),b in edges['Bell'].items()))
check('D uniform-band Hessian margin',1/(3*lam2)-F(3,10)>F(3,100))

# Rational logarithm intervals: binary scaling plus a finite atanh sum.
def series(v, n=40):
    assert 1<=v<=2
    y=(v-1)/(v+1)
    lo=2*sum(y**(2*k+1)/F(2*k+1) for k in range(n))
    tail=2*y**(2*n+1)/(F(2*n+1)*(1-y*y))
    return lo,lo+tail
def iadd(a,b): return a[0]+b[0],a[1]+b[1]
def isc(a,b): return (a*b[0],a*b[1]) if a>=0 else (a*b[1],a*b[0])
def imul(a,b):
    v=[x*y for x in a for y in b]; return min(v),max(v)
ln2=series(F(2))
def ilog(v):
    k=0
    while v<1: v*=2; k-=1
    while v>2: v/=2; k+=1
    return iadd(series(v),isc(k,ln2))
alpha=(F(255,1456)/ln2[1],F(255,1456)/ln2[0])
check('alpha3 exact enclosure',F(252669,10**6)<alpha[0]<alpha[1]<F(252670,10**6))
alpha4=(F(1022,5265)/ln2[1],F(1022,5265)/ln2[0])
check('alpha4 exact enclosure',alpha4[1]<F(511,1755)<F(3,10))
def outward(interval, digits=12):
    d=10**digits
    return [str(F(interval[0]*d//1,d)),str(F(-((-interval[1]*d)//1),d))]
entropy=iadd(sum_intervals := (F(0),F(0)),ilog(F(36873)))
for v in p: entropy=iadd(entropy,isc(v,ilog(v)))
results={}
for name,U in frames.items():
    W=tables[name]
    n=[sum(p[l]*sum(W[j][i][l] for i in range(4)) for l in range(4)) for j in range(2)]
    Drel=iadd(entropy,isc(-(3*n[0]+12*n[1]),ln2))
    E=sum(F(9,4*(1+zz))*(zz*x[i]**3+x[l]**3-t*t*x[i]**2*x[l]-t*x[i]*x[l]**2)*W[j][i][l]/T
          for j,(t,zz) in enumerate(zip(roots,odds)) for i in range(4) for l in range(4))
    # Independently assemble physical M and the sandwiched generator.
    M=mul(U,mul(diag(x),adj(U))); BM=zero()
    rho=mul(U,mul(diag(p),adj(U)))
    check(name+' actually nonreal',any(v.c[8:]!= (F(0),)*8 for row in rho for v in row))
    for J,t,zz in zip(jumps,roots,odds):
        N=mul(trans(J),J); Qempty=add(I,scale(-1,N))
        v=add(add(mul(N,M),mul(M,N)),scale(zz,add(mul(Qempty,M),mul(M,Qempty))))
        v=add(v,scale(-2*t,mul(trans(J),mul(M,J))))
        v=add(v,scale(-2*t*t,mul(J,mul(M,trans(J)))))
        BM=add(BM,scale(F(1,1+zz),v))
    physical=F(9,8)*tr(mul(mul(M,M),BM)).rational()/T
    check(name+' physical energy vs directed cells',physical==E)
    Ph=iadd((E,E),isc(-1,imul(alpha,Drel)))
    check(name+' native positive deficit',F(43,100)<Ph[0]<=Ph[1]<F(9,20))
    H=iadd((energy(name,f),)*2,isc(-var(f),alpha))
    if name=='multilevel':
        check('C actual s3 negative curvature',H[1]<F(-1,20000))
        check('C actual s3 all binary cuts positive',min(actual_cuts)-alpha[1]>F(1,5000))
    results[name]={'native_energy':str(E),'native_deficit_enclosure':outward(Ph),
        'relative_entropy_enclosure':outward(Drel),'selected_f_hessian_enclosure':outward(H)}

qb=[F(9,4*(1+zz))*(zz-1)-F(255,1456)*b for zz,b in zip(odds,[3,12])]
def bell_entry(i,l,others,coldsign):
    bracket=((x[i]+x[l])*sum(x[k] for k in others)-sum(x[k]**2 for k in others))/(x[i]**2+x[i]*x[l]+x[l]**2)
    uv=[F(9,4*(1+zz))*(t*t-t) for t,zz in zip(roots,odds)]
    return (qb[0]+coldsign*qb[1])/2-(uv[0]+coldsign*uv[1])*bracket/4
g01=bell_entry(0,1,[2,3],1); g23=bell_entry(2,3,[0,1],-1)
check('D actual Bell first derivative',g01>bell_lower and -2*g01<F(-1,50))

source_files=[ROOT/'docs/develop/theory/ContextualSpacetimeQuantum'/v for v in [
 'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md',
 'WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md',
 'WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md']]
source_files += [ROOT/'replay/wu-real-exponent-491/wu-v1.html',HERE.parent/'wu-faithful-cut-optimization/proof.txt']
out={'independent':True,'author_replay_imported_or_run':False,
 'theory_sha':'1cfb207a24cbc172890aef5009f46c164ccecaff','checks_passed':len(checks),
 'checks':checks,'sources':{str(v):sha256(v.read_bytes()).hexdigest() for v in source_files},
 'A_uniform_gradient_lower':str(bell_lower),'B_curvature_margin':str(Bmargin*F(2,9)),
 'new_all_cut_warm_norms_squared':list(map(str,new_w2)),
 'C_uniform_Rf':str(Rf),'C_all_uniform_binary_quotients':list(map(str,uniform_cuts)),
 'C_all_distinct_mass_binary_quotient_enclosures':[outward((v,v)) for v in actual_cuts],
 'alpha3_enclosure':outward(alpha),'alpha4_enclosure':outward(alpha4),
 'C_band_quotient_negative_margin_lower':outward((F(252669,10**6)-lam2*(Rf+4*eps),)*2),
 'C_band_all_cut_margin_lower':outward((Rcut/lam2-(F(252670,10**6)+eps),)*2),
 'D_full_spectral_Hessian_over_variance_lower':outward((1/(3*lam2)-F(3,10),)*2),
 'D_Bell_actual_gradient_01':str(g01),'D_Bell_actual_gradient_23':str(g23),
 'D_Bell_actual_first_derivative':str(-2*g01),'fixtures':results,'rank_two_cut_checks':cut_checks}
print(json.dumps(out,indent=2))
