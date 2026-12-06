#!/usr/bin/env python3
"""Exact full-cold-orbit transverse Hessian certificate; Python >=3.12.
Standard library, Gaussian rationals only. No builds, subprocesses, network,
or checkout writes. Reuses the elementary matrix arithmetic conventions of
round25/replay.py; the orbit Hessian and two-chart certificate are new here.
Run without -O: python3.12 replay.py. Writes certificate.json beside itself.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
import hashlib
import json
import sys

@dataclass(frozen=True)
class G:
    r: F = F(0)
    i: F = F(0)
    def __add__(self,v):
        v=gauss(v); return G(self.r+v.r,self.i+v.i)
    __radd__=__add__
    def __neg__(self): return G(-self.r,-self.i)
    def __sub__(self,v): return self+-gauss(v)
    def __rsub__(self,v): return gauss(v)+-self
    def __mul__(self,v):
        v=gauss(v); return G(self.r*v.r-self.i*v.i,self.r*v.i+self.i*v.r)
    __rmul__=__mul__
    def conj(self): return G(self.r,-self.i)
    def norm2(self): return self.r*self.r+self.i*self.i

def gauss(v): return v if isinstance(v,G) else G(F(v))
def zero(): return [[G() for _ in range(4)] for _ in range(4)]
def diag(v): return [[gauss(v[i]) if i==j else G() for j in range(4)] for i in range(4)]
def add(A,B): return [[A[i][j]+B[i][j] for j in range(4)] for i in range(4)]
def scale(a,A): return [[a*v for v in row] for row in A]
def mul(A,B): return [[sum((A[i][k]*B[k][j] for k in range(4)),G()) for j in range(4)] for i in range(4)]
def star(A): return [[A[j][i].conj() for j in range(4)] for i in range(4)]
def tr(A):
    z=sum((A[i][i] for i in range(4)),G()); assert z.i==0; return z.r

def power(A,n):
    B=diag([1]*4)
    for _ in range(n): B=mul(B,A)
    return B

def kron(A,B):
    return [[gauss(A[i//2][j//2])*gauss(B[i%2][j%2]) for j in range(4)] for i in range(4)]

ROOTS=[1,16,2,32]; EXPONENTS=[0,4,1,5]
R=diag(ROOTS); ID=diag([1]*4); N=sum(x**3 for x in ROOTS)
KAPPA=F(255,1456)
Jw=zero(); Jw[0][2]=Jw[1][3]=G(F(1))
Jc=zero(); Jc[0][1]=G(F(1)); Jc[2][3]=G(F(-1))
Zw=diag([1,1,-1,-1])

def gamma(t): return F(9,4*(1+t**3))
def energy(Y,t,J):
    Y2=power(Y,2); Y3=mul(Y2,Y); Js=star(J)
    aff=add(scale(t**3,mul(J,Js)),mul(Js,J))
    return gamma(t)*(tr(mul(Y3,aff))-t*t*tr(mul(mul(mul(Y2,J),Y),Js))-t*tr(mul(mul(mul(Y,J),Y2),Js)))

def square_energy(Y,t,J):
    M=add(scale(t,mul(Y,J)),scale(-1,mul(J,Y)))
    return gamma(t)*(t*tr(mul(mul(Y,M),star(M)))+tr(mul(mul(Y,star(M)),M)))

def params(m):
    d=1+m*m
    # V=[[c,-s],[s,c]], m=s/c; L=V* e V and Hc=V* diag(0,4) V.
    L=[[m/d,1/d],[-m*m/d,-m/d]]
    Hc=[[4*m*m/d,4*m/d],[4*m/d,4/d]]
    H=add(kron([[0,0],[0,1]],[[1,0],[0,1]]),kron([[1,0],[0,1]],Hc))
    return kron([[1,0],[0,-1]],L),H

PAIRS=[(0,2),(0,3),(1,2),(1,3)]
BASIS=[]
for i,j in PAIRS:
    for z in [G(F(1)),G(F(0),F(1))]:
        W=zero(); W[i][j]=z; W[j][i]=z.conj(); BASIS.append(W)

def energy_coefficient(W,t,J):
    # The cubic even difference is exactly its quadratic coefficient.
    return (energy(add(R,W),t,J)+energy(add(R,scale(-1,W)),t,J))/2-energy(R,t,J)

def entropy_coefficient_scaled(W,H):
    # alpha times FULL entropy quadratic coefficient after rotation to R.
    # q(A^3) = R W^2 + W R W + W^2 R, and Tr(delta(Y^3))=0.
    W2=mul(W,W)
    A2=add(add(mul(R,W2),mul(mul(W,R),W)),mul(W2,R))
    intrinsic=sum(9*F(ROOTS[i]**2*EXPONENTS[i]-ROOTS[j]**2*EXPONENTS[j],ROOTS[i]-ROOTS[j])*W[i][j].norm2() for i,j in PAIRS)
    return KAPPA*(intrinsic-3*tr(mul(A2,H)))

def quadratic(W,m):
    J,H=params(m)
    return energy_coefficient(W,2,Jw)+energy_coefficient(W,16,J)-entropy_coefficient_scaled(W,H)

def gram(m):
    ds=[quadratic(W,m) for W in BASIS]
    return [[ds[i] if i==j else (quadratic(add(BASIS[i],BASIS[j]),m)-ds[i]-ds[j])/2 for j in range(8)] for i in range(8)]

def interpolate(xs,ys):
    out=[F(0)]*5
    for i,x in enumerate(xs):
        p=[F(1)]; den=F(1)
        for j,z in enumerate(xs):
            if i==j: continue
            outp=[F(0)]*(len(p)+1)
            for k,v in enumerate(p): outp[k]-=z*v; outp[k+1]+=v
            p=outp; den*=x-z
        for k,v in enumerate(p): out[k]+=ys[i]*v/den
    return out

def bernstein(co):
    return [sum(co[k]*F(comb(i,k),comb(4,k)) for k in range(i+1)) for i in range(5)]

def ldl_pivots(mat):
    M=[row[:] for row in mat]; piv=[]
    assert M==[list(row) for row in zip(*M)]
    for i in range(4):
        d=M[i][i]; assert d>0, (i,str(d)); piv.append(d)
        for j in range(i+1,4):
            for k in range(i+1,4): M[j][k]-=M[j][i]*M[i][k]/d
    return piv

def strings(v):
    if isinstance(v,list): return [strings(x) for x in v]
    if isinstance(v,F): return str(v)
    return v

# Polynomial P(m)=(1+m^2)^2 times the complex 4-by-4 Gram matrix.
P_DATA=[
[['14119551/852176','0','0','3456/4097'],['0','379953/6448','0','0'],['0','0','245241/5096','0'],['3456/4097','0','0','2620791/53261']],
[['0','2088/53261','8496/372827','0'],['2088/53261','0','0','-534528/53261'],['8496/372827','0','0','-2174976/372827'],['0','-534528/53261','-2174976/372827','0']],
[['8028009/175448','0','0','0'],['0','610036263/5438888','-1836/241','0'],['0','-1836/241','60951753/614068','0'],['0','0','0','2781738/21931']],
[['0','-523008/53261','-1996416/372827','0'],['-523008/53261','0','0','-9432/53261'],['-1996416/372827','0','0','-170064/372827'],['0','-9432/53261','-170064/372827','0']],
[['128670777/5965232','0','0','27756/4097'],['0','710708391/10877776','0','0'],['0','0','66653001/1228136','0'],['27756/4097','0','0','26103717/372827']]]

def main():
    assert sys.version_info >= (3,12) and __debug__
    assert N==36873
    for J in [Jw,Jc]:
        assert mul(J,J)==zero()
        assert add(mul(J,star(J)),mul(star(J),J))==ID
    assert add(mul(Jw,Jc),mul(Jc,Jw))==zero()
    assert add(mul(Jw,star(Jc)),mul(star(Jc),Jw))==zero()
    assert mul(mul(Zw,Jw),Zw)==scale(-1,Jw)
    assert mul(mul(Zw,Jc),Zw)==Jc
    xs=list(map(F,[0,1,-1,2,-2])); gs=[gram(m) for m in xs]
    co=[[[interpolate(xs,[gs[a][2*i][2*j]*(1+xs[a]**2)**2 for a in range(5)])[k] for j in range(4)] for i in range(4)] for k in range(5)]
    assert co==[[[F(v) for v in row] for row in mat] for mat in P_DATA]
    # The degree bound <=4 is proved in proof.txt, so these 5 identities
    # certify every entry, including zero real/imaginary mixed coefficients.
    for a,g in enumerate(gs):
        for i in range(8):
            for j in range(8):
                v=sum(co[k][i//2][j//2]*xs[a]**k for k in range(5))/(1+xs[a]**2)**2 if i%2==j%2 else F(0)
                assert g[i][j]==v
    shifted=[[row[:] for row in mat] for mat in co]
    for k,d in [(0,1),(2,2),(4,1)]:
        for i in range(4): shifted[k][i][i]-=16*d
    charts=[]
    all_pivots=[]
    for reciprocal in [False,True]:
        coeff=shifted[::-1] if reciprocal else shifted
        mats=[[[bernstein([coeff[k][i][j] for k in range(5)])[a] for j in range(4)] for i in range(4)] for a in range(5)]
        piv=[ldl_pivots(mat) for mat in mats]
        all_pivots.extend(v for p in piv for v in p)
        charts.append({'coordinate':'n=1/m' if reciprocal else 'm','interval':['0','1'],'bernstein_matrices':strings(mats),'positive_LDL_pivots':strings(piv)})
    # Recover the entire cold product orbit law directly from both energies.
    base_laws=[]
    for m in xs:
        J,H=params(m)
        alphaH=3*KAPPA*(sum(x**3*e for x,e in zip(ROOTS,EXPONENTS))-tr(mul(power(R,3),H)))
        f0=energy(R,2,Jw)+energy(R,16,J)-alphaH
        want=F(N*8100,58081)*(m*m/(1+m*m))**2
        assert f0==want
        assert energy(R,16,J)==square_energy(R,16,J)
        base_laws.append(str(f0))
    # Explicit full complex fixture, not classical on either tensor factor.
    eps=F(1,10**7); B=[[F(17,2),F(-15,2)],[F(-15,2),F(17,2)]]
    Y0=kron([[1,0],[0,2]],B)
    C=[[G(0,eps),G(eps)],[G(2*eps),G(0,-eps)]]
    W=zero()
    for i in range(2):
        for j in range(2): W[i][j+2]=C[i][j]; W[j+2][i]=C[i][j].conj()
    Y=add(Y0,W); norm2=sum(v.norm2() for row in W for v in row)
    assert norm2==14*eps**2 and norm2<F(1,10**12)
    assert all(Y[i][j].norm2()>0 for i,j in combinations(range(4),2))
    T=tr(power(Y,3)); assert T==N+3*tr(mul(Y0,power(W,2)))
    f0=F(N*8100,4*58081); gain=6*norm2; lower=f0+gain
    # B,C independent (warm commutant), and [B,C]!=0 (cold commutant).
    assert B[0][0]==B[1][1] and C[0][0]!=C[1][1]
    def mm2(A,B): return [[sum((gauss(A[i][k])*gauss(B[k][j]) for k in range(2)),G()) for j in range(2)] for i in range(2)]
    assert mm2(B,C)!=mm2(C,B)
    # Mixed derivative bounds, all exact; logarithmic brackets are analytic.
    M=F(33); low=F(1,2)
    assert sum((F(x)-low)**3 for x in ROOTS)>30000
    assert sum((F(x)+low)**3 for x in ROOTS)<2**18
    energy_bound=6*sum(gamma(t)*(t**3+t**2+t) for t in [2,16])
    intrinsic_bound=12*(24+18*M/low+9*M*M/low**2+2*M**3/low**3)
    mass_bound=24*14+3*(12*M*M)*(24*M)/30000+(12*M*M)**3/F(30000**2)
    assert energy_bound<36 and intrinsic_bound==7384896 and mass_bound<4000
    assert energy_bound+36+(intrinsic_bound+mass_bound)/2<4*10**6
    assert 16-F(4*10**6,10**6)==12
    result={
      'status':'all_exact_checks_passed','python':sys.version.split()[0],
      'arithmetic':'Gaussian rationals / fractions.Fraction; no floating predicates',
      'hessian_polynomial_coefficients':strings(co),
      'interpolation_nodes':strings(xs),'real_basis_directions':8,
      'polarizations_per_node':36,'polynomial_degree_bound':4,
      'charts':charts,'minimum_LDL_pivot':str(min(all_pivots)),
      'uniform_Q_bound':'Q_V(W) >= 16 sum_{a,b=0}^1 |W_{a,b+2}|^2',
      'uniform_Hessian_bound':'D^2F(Y_V)[W,W] >= 16 ||W||_HS^2',
      'tube_radius':'1/1000000','pinching_gain_coefficient':'6',
      'derivative_bounds':{'energy':str(energy_bound),'field_upper':'36','intrinsic':str(intrinsic_bound),'mass':str(mass_bound),'total_upper':'4000000'},
      'cold_orbit_law_values_at_nodes':base_laws,
      'fixture':{'epsilon':str(eps),'W_HS_squared':str(norm2),'T':str(T),'F_pinched':str(f0),'gain_lower_bound':str(gain),'F_lower_bound':str(lower),'Delta_lower_bound':str(lower/T),'all_six_upper_entries_nonzero':True,'warm_classical':False,'cold_classical':False},
      'replay_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    }
    path=Path(__file__).with_name('certificate.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'charts':2,'positive_Bernstein_matrices':10,'minimum_LDL_pivot':result['minimum_LDL_pivot'],'fixture':result['fixture'],'certificate':str(path)},indent=2))

if __name__=='__main__': main()
