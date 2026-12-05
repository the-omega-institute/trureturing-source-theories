"""Direct finite checks of the n-mode lift and common-axis physical product.

Run with Python 3 and SymPy. Universal quantifiers are proved in the manuscript;
these exact Gaussian-rational calculations are independent finite checks.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
import runpy
import sympy as sp

e = sp.Matrix([[0, 1], [0, 0]])
Z = sp.diag(1, -1)

def tensor(xs):
    out = sp.ones(1)
    for x in xs:
        out = sp.kronecker_product(out, x)
    return out

def jump(n, j):
    return tensor([Z if k < j else e if k == j else sp.eye(2) for k in range(n)])

def zero(x):
    assert all(sp.expand(v) == 0 for v in x)

def tr(x):
    return sp.expand(sp.trace(x))

def energy(rho, M, M2, mass, J, t):
    return sp.Rational(9, 4*(1+t**3))*(tr(rho*(t**3*J*J.H+J.H*J))
        -t*t*tr(M2*J*M*J.H)/mass-t*tr(M*J*M2*J.H)/mass)

def multimode():
    count = 0
    for n in [1, 2, 3]:
        d = 2**n
        P = tensor([Z]*n)
        V = sp.eye(d)
        groups = [[i for i in range(d) if bin(i).count('1')%2 == a] for a in [0, 1]]
        for group in groups:
            for i,j in zip(group[::2],group[1::2]):
                z=sp.Rational(3,5)+4*sp.I/5
                V[i,i]=V[j,j]=sp.Rational(5,13)
                V[i,j]=-12*sp.conjugate(z)/13
                V[j,i]=12*z/13
        zero(V.H*V-sp.eye(d))
        for singular in [False,True]:
            roots=[sp.Rational(i+1) if not singular or i%3 else sp.Rational(0) for i in range(d)]
            if not any(roots): roots[-1]=sp.Rational(1)
            mass=sum(v**3 for v in roots)
            M=V*sp.diag(*roots)*V.H
            M2=V*sp.diag(*[v*v for v in roots])*V.H
            rho=V*sp.diag(*[v**3/mass for v in roots])*V.H
            zero(rho*P-P*rho)
            J=jump(n,n-1)
            B,C,K=tr(M*J*M2*J.H)/mass,tr(M2*J*M*J.H)/mass,tr(M*J*M2*J)/mass
            assert sp.simplify(1-B-C-2*sp.Abs(K))>=0
            s=tr(rho*tensor([sp.eye(2)]*(n-1)+[sp.diag(1,0)]))
            for z in [sp.Rational(1),sp.I,sp.Rational(3,5)+4*sp.I/5]:
                c,h=sp.Rational(3,5),sp.Rational(4,5)
                O=sp.Matrix([[c,-sp.conjugate(z)*h],[z*h,c]])
                U=tensor([sp.eye(2)]*(n-1)+[O])
                v=h*h
                X=O.H*e*O
                zero(U.H*J*U-(X[0,0]*P+X[0,1]*J+X[1,0]*J.H))
                R, A, A2 = U*rho*U.H,U*M*U.H,U*M2*U.H
                q=tr(R*tensor([sp.eye(2)]*(n-1)+[sp.diag(1,0)]))
                assert sp.expand(q-s-(1-2*s)*v)==0
                cross=sp.re(sp.expand(X[0,1]*sp.conjugate(X[1,0])*K))
                mixed=v*(1-v)+(1-v)**2*B+v*v*C+2*cross
                assert sp.expand(tr(A*J*A2*J.H)/mass-mixed)==0
                for j in range(n-1):
                    Jj=jump(n,j)
                    zero(U*Jj-Jj*U)
                    assert sp.expand(energy(R,A,A2,mass,Jj,2)-energy(rho,M,M2,mass,Jj,2))==0
                # Literal cold energy and the true Gibbs field, cubic cap 16.
                gamma=sp.Rational(9,4*4097)
                field=sp.Rational(765,364) # alpha beta_C=12*(255/1456)
                kap=sp.simplify(1+2*cross/(v*(1-v)))
                F=(gamma*4095-field)*(1-2*s)
                d1=F-gamma*(256*(kap-2*C)+16*(kap-2*B))
                d2=gamma*272*(kap-B-C)
                actual=energy(R,A,A2,mass,J,16)-energy(rho,M,M2,mass,J,16)-field*(q-s)
                assert sp.expand(actual-d1*v-d2*v*v)==0
                count+=1
    return dict(exact_orbit_cases=count, modes=[1,2,3], singular_and_faithful=True,
        earlier_physical_jump_invariance=True, actual_cold_Gibbs_field=True)

def strict_axis():
    Aw,L,T=sp.Rational(49,152),sp.Rational(4605,7904),sp.Rational(294,4579)
    count=0
    for n in [2,3]:
        roots=[sp.Rational(8) if ((i>>1)&1)==0 else sp.Rational(1) for i in range(2**n)]
        mass=sum(x**3 for x in roots)
        M0=sp.diag(*roots); M20=M0*M0; rho0=M20*M0/mass
        Jw,Jc=jump(n,n-2),jump(n,n-1)
        ew0=energy(rho0,M0,M20,mass,Jw,2)
        ec0=energy(rho0,M0,M20,mass,Jc,16)
        q0=sp.Rational(512,513)
        for c,h in [(sp.Rational(1),sp.Rational(0)),(sp.Rational(0),sp.Rational(1)),
                    (sp.Rational(3,5),sp.Rational(4,5))]:
            U=tensor([sp.eye(2)]*(n-2)+[sp.Matrix([[c,-h],[h,c]]),sp.eye(2)])
            x=c*c-h*h
            rho,M,M2=U*rho0*U.H,U*M0*U.H,U*M20*U.H
            q=(1+sp.Rational(511,513)*x)/2
            ew=energy(rho,M,M2,mass,Jw,2)
            ec=energy(rho,M,M2,mass,Jc,16)
            assert sp.expand(ew-ew0-sp.Rational(765,1456)*(q-q0)-L*(x-1)-Aw*(x*x-1))==0
            assert sp.expand(ec-ec0+T*(x*x-1))==0
            for j in range(n-2):
                assert energy(rho,M,M2,mass,jump(n,j),1)==0
            count+=1
    vertex=-L/(2*Aw); joint=-L/(2*(Aw-T))
    assert vertex == -sp.Rational(4605,5096) and -1<vertex<1
    assert joint == -sp.Rational(1109805,983528) and joint < -1
    gap=Aw*(1+vertex)**2
    assert gap==sp.Rational(241081,80557568)>0
    return dict(exact_physical_product_cases=count, spectator_lift=True,
        warm_vertex=str(vertex), joint_unconstrained_vertex=str(joint), strict_gap=str(gap))

if __name__=='__main__':
    print(json.dumps(dict(status='PASS',multimode=multimode(),strict_common_axis=strict_axis()),indent=2))
