#!/usr/bin/env python3
"""Independent signed-CAR replay; exact fixtures plus numeric diagnostics."""
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as s

PIN = "32617536d6231a24a8eb72298d11c45b2fd46d2c"
ROOT = Path(__file__).resolve().parent


def exact_replay():
    e = s.Matrix([[0, 1], [0, 0]])
    Z = s.diag(1, -1)
    jumps = [s.kronecker_product(e, s.eye(2)), s.kronecker_product(Z, e)]
    zero = s.zeros(4)
    # A rational complex unitary acting on (01,10,11).
    A = s.Matrix([[s.Rational(3, 5), 0, s.Rational(4, 5)],
                  [0, 1, 0], [-s.Rational(4, 5), 0, s.Rational(3, 5)]])
    B = s.Matrix([[1, 0, 0], [0, s.Rational(5, 13), s.I*s.Rational(12, 13)],
                  [0, s.I*s.Rational(12, 13), s.Rational(5, 13)]])
    V = A*B
    assert V.H*V == s.eye(3)
    fixture_count = 0
    trace_checks = 0
    for p in [2, 3, 4]:
        for roots in [(1, 2, 3), (1, 1, 1), (1, 2, 0), (1, 0, 0)]:
            total = sum(k**p for k in roots)
            lam = [s.Rational(k**p, total) for k in roots]
            # Unnormalized power matrices avoid radical roundoff and simplify
            # products: rho^r rho^b contributes precisely 1/total.
            R = zero.copy()
            R[1:4, 1:4] = V*s.diag(*lam)*V.H
            Ar = zero.copy()
            Ab = zero.copy()
            Ar[1:4, 1:4] = V*s.diag(*roots)*V.H
            Ab[1:4, 1:4] = V*s.diag(*(k**(p-1) for k in roots))*V.H
            a, c = Ar[3, 3], Ab[3, 3]
            Sr, Sb = sum(roots), sum(k**(p-1) for k in roots)
            T = sum((s.trace(Ab*J*Ar*J.H) for J in jumps), s.S.Zero)/total
            Vtrace = sum((s.trace(Ar*J*Ab*J.H) for J in jumps), s.S.Zero)/total
            assert s.simplify(T - a*(Sb-c)/total) == 0
            assert s.simplify(Vtrace - c*(Sr-a)/total) == 0
            zsum = sum((s.trace(R*J*J.H) for J in jumps), s.S.Zero)
            assert s.simplify(zsum - (1-R[3, 3])) == 0
            trace_checks += 3
            for t in [1, 2]:
                X = t**p
                P = s.Rational(p*p, p-1)
                gamma = P/(2*(1+X))
                beta = p*s.log(t)
                alpha = s.Rational(1, 2) if t == 1 else P*(t-1)*(t**(p-1)-1)/(2*beta*(X-1))
                entropy = -sum((l*s.log(l) for l in lam if l), s.S.Zero)
                D = -entropy + beta*zsum + 2*s.log(1+s.Rational(1, X))
                direct = sum((gamma*(s.trace(R*(X*J*J.H+J.H*J))
                                   -t**(p-1)*s.trace(Ab*J*Ar*J.H)/total
                                   -t*s.trace(Ar*J*Ab*J.H)/total) for J in jumps), s.S.Zero) - alpha*D
                C = 2*gamma-2*alpha*s.log(1+s.Rational(1, X))+alpha*entropy
                H = gamma*(X-1)-alpha*beta
                row = C+H*(1-R[3,3])-gamma*(t**(p-1)*a*Sb+t*c*Sr)/total+gamma*(t**(p-1)+t)*a*c/total
                assert s.simplify(direct-row) == 0
                fixture_count += 1
    # A cold-occupation block fixture with two different, noncommuting complex
    # conditional densities. Verify actual signed traces and entropy splitting.
    q = s.Rational(2, 5)
    U0 = s.Matrix([[s.Rational(3,5), s.Rational(4,5)], [-s.Rational(4,5), s.Rational(3,5)]])
    U1 = s.Matrix([[s.Rational(5,13), s.I*s.Rational(12,13)], [s.I*s.Rational(12,13), s.Rational(5,13)]])
    vals = [[s.Rational(1,9),s.Rational(8,9)], [s.Rational(27,91),s.Rational(64,91)]]
    us = [U0, U1]
    powers = {k: [s.simplify(U*s.diag(*(l**k for l in ls))*U.H) for U,ls in zip(us,vals)]
              for k in [s.S.One, s.Rational(1,3),s.Rational(2,3)]}
    def lift(k):
        out = s.zeros(4)
        for z,prob in enumerate([q,1-q]):
            for i in range(2):
                for j in range(2):
                    out[2*i+z,2*j+z] = prob**k*powers[k][z][i,j]
        return out
    R, Ar, Ab = lift(1),lift(s.Rational(1,3)),lift(s.Rational(2,3))
    for left,right,L,Rp in [(Ab,Ar,s.Rational(2,3),s.Rational(1,3)),(Ar,Ab,s.Rational(1,3),s.Rational(2,3))]:
        actual = s.trace(left*jumps[1]*right*jumps[1].H)
        cond = q**L*(1-q)**Rp*s.trace(powers[L][0]*Z*powers[Rp][1]*Z)
        assert s.simplify(actual-cond) == 0
        # The warm trace is an exact weighted average.
        warm = sum((prob*s.trace(powers[L][i]*e*powers[Rp][i]*e.H)
                    for i,prob in enumerate([q,1-q])),s.S.Zero)
        assert s.simplify(s.trace(left*jumps[0]*right*jumps[0].H)-warm) == 0
    # Exact chain identity in logarithms of rational eigenvalues (no marginal
    # entropy substitution). Temperatures are deliberately unequal here.
    logd0, logd1 = [s.log(s.Rational(1,9)),s.log(s.Rational(8,9))], [s.log(s.Rational(1,17)),s.log(s.Rational(16,17))]
    joint_eigs = [prob*l for prob,ls in zip([q,1-q],vals) for l in ls]
    Dactual = sum((l*s.log(l) for l in joint_eigs),s.S.Zero)-sum((R[i,i]*(logd0[i//2]+logd1[i%2]) for i in range(4)),s.S.Zero)
    Dconditional = sum((prob*(sum((l*s.log(l) for l in ls),s.S.Zero)-sum((powers[1][k][i,i]*logd0[i] for i in range(2)),s.S.Zero)) for k,(prob,ls) in enumerate(zip([q,1-q],vals))),s.S.Zero)
    Dcold = q*s.log(q)+(1-q)*s.log(1-q)-q*logd1[0]-(1-q)*logd1[1]
    assert s.simplify(s.expand_log(Dactual-Dconditional-Dcold,force=True)) == 0
    # The Hessian determinant on x1+x2+x3=1 is always the negative
    # square of the determinant of the two tangent linear forms.
    A1,A2,C1,C2,U = s.symbols('A1 A2 C1 C2 U',real=True)
    Hess = U*s.Matrix([[2*A1*C1,A1*C2+A2*C1],[A1*C2+A2*C1,2*A2*C2]])
    assert s.factor(Hess.det()) == -U**2*(A1*C2-A2*C1)**2
    # Dependent tangent forms with p=2 and three distinct eigenvalues:
    # along v=(1,-2,1), a and c are fixed but q changes by h/7.
    h,H = s.symbols('h H',real=True)
    v = s.Matrix([1,-2,1])
    assert sum(v) == 0
    assert (s.Matrix([1,2,3]).dot(v)) == 0
    assert s.Matrix([s.Rational(1,14),s.Rational(4,14),s.Rational(9,14)]).dot(v) == s.Rational(1,7)
    # Starting at (1/3,1/3,1/3), both ends of this null-direction
    # chord are on the simplex boundary; the deficit is affine on it.
    for endpoint in [-s.Rational(1,3),s.Rational(1,6)]:
        x=s.ones(3,1)/3+endpoint*v
        assert min(x) == 0 and sum(x) == 1
    return {'full_objective_exact_fixtures':fixture_count,
            'exact_occupation_and_directed_trace_checks':trace_checks,
            'conditional_exact_trace_checks':4,
            'actual_joint_entropy_chain_exact':True,
            'tangent_hessian_determinant_exact':True,
            'dependent_tangent_forms_boundary_chord_exact':True}


e = np.array([[0.,1.],[0.,0.]],dtype=complex)
Z = np.diag([1.,-1.])
jumps = [np.kron(e,np.eye(2)),np.kron(Z,e)]
rng = np.random.default_rng(20261205)


def unitary(n):
    Q,R = np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return Q @ np.diag(np.diag(R)/np.abs(np.diag(R)))


def coeff(p,beta):
    r,b = 1/p,1-1/p
    P = 1/(r*b)
    gamma = P/(2*(1+np.exp(beta)))
    alpha = .5 if beta == 0 else P*(-np.expm1(-r*beta))*(-np.expm1(-b*beta))/(2*beta*(-np.expm1(-beta)))
    return gamma,alpha


def entropy(lam):
    a = lam[lam>0]
    return float(-np.dot(a,np.log(a)))


def matrix_data(lam,V,p):
    return tuple((V*lam**k) @ V.conj().T for k in [1,1/p,1-1/p])


def energy(data,p,beta,J):
    R,Ar,Ab = data
    gamma,_ = coeff(p,beta)
    return float((gamma*(np.trace(R@(np.exp(beta)*(J@J.conj().T)+J.conj().T@J))
                   -np.exp(beta*(1-1/p))*np.trace(Ab@J@Ar@J.conj().T)
                   -np.exp(beta/p)*np.trace(Ar@J@Ab@J.conj().T))).real)


def objective(data,S,p,beta):
    _,alpha = coeff(p,beta)
    z = sum(np.trace(data[0]@J@J.conj().T).real for J in jumps)
    D = -S+beta*z+2*np.log1p(np.exp(-beta))
    return sum(energy(data,p,beta,J) for J in jumps)-alpha*D


def row_formula(lam,x,p,beta):
    r,b=1/p,1-1/p
    gamma,alpha=coeff(p,beta)
    a,c,q=np.dot(lam**r,x),np.dot(lam**b,x),np.dot(lam,x)
    C=2*gamma-2*alpha*np.log1p(np.exp(-beta))+alpha*entropy(lam)
    H=gamma*np.expm1(beta)-alpha*beta
    W1,W2=np.exp(beta*b),np.exp(beta*r)
    return C+H*(1-q)-gamma*(W1*a*sum(lam**b)+W2*c*sum(lam**r))+gamma*(W1+W2)*a*c


def numeric_replay():
    err = {k:0. for k in ['row','phase_invariance','boundary_realization','warm_conditioning','entropy_chain']}
    min_def = float('inf')
    min_cold_margin = float('inf')
    min_cond_margin = float('inf')
    max_extra_trace = 0.
    count = 0
    for p in [1.01,1.2,1.5,2.,3.,4.7,10.,100.]:
        for beta in [0.,1e-5,.3,2.,12.]:
            for lam in [np.array([1.,0.,0.]), np.array([.73,.27,0.]),
                        np.array([.4,.4,.2]), np.ones(3)/3,
                        rng.dirichlet([.4,.4,.4]),rng.dirichlet([2.,2.,2.])]:
                V=unitary(3)
                W=np.zeros((4,3),complex);W[1:]=V
                data=matrix_data(lam,W,p)
                val=objective(data,entropy(lam),p,beta)
                err['row']=max(err['row'],abs(val-row_formula(lam,np.abs(V[2])**2,p,beta)))
                min_def=min(min_def,val)
                L=np.eye(3,dtype=complex);L[:2,:2]=unitary(2);L[2,2]=np.exp(1j*rng.uniform(-np.pi,np.pi))
                W2=np.zeros((4,3),complex);W2[1:]=L@V
                val2=objective(matrix_data(lam,W2,p),entropy(lam),p,beta)
                err['phase_invariance']=max(err['phase_invariance'],abs(val-val2))
                # Three edges, with arbitrary phase, including both vertices.
                for inactive in range(3):
                    active=[i for i in range(3) if i!=inactive]
                    for x0 in [0.,.17,.5,1.]:
                        ph=np.exp(1j*rng.uniform(-np.pi,np.pi))
                        Wb=np.zeros((4,3),complex)
                        Wb[3,active[0]]=np.sqrt(x0); Wb[1,active[0]]=ph*np.sqrt(1-x0)
                        Wb[3,active[1]]=np.sqrt(1-x0); Wb[1,active[1]]=-ph*np.sqrt(x0)
                        Wb[2,inactive]=1
                        xb=np.zeros(3);xb[active]=[x0,1-x0]
                        vb=objective(matrix_data(lam,Wb,p),entropy(lam),p,beta)
                        err['boundary_realization']=max(err['boundary_realization'],abs(vb-row_formula(lam,xb,p,beta)))
                        min_def=min(min_def,vb)
                count+=1
            # Cold conditional comparison for general complex, noncommuting
            # warm blocks. q=0,1 are covered without inventing a zero block.
            for q in [0.,.23,.8,1.]:
                ls=[rng.dirichlet([1.,1.]),rng.dirichlet([1.,1.])]
                us=[unitary(2),unitary(2)]
                ds=[matrix_data(l,u,p) for l,u in zip(ls,us)]
                data=[]
                for k,idx in zip([1.,1/p,1-1/p],range(3)):
                    R=np.zeros((4,4),complex)
                    for cold,prob in enumerate([q,1-q]):
                        R[np.ix_([cold,cold+2],[cold,cold+2])]=prob**k*ds[cold][idx]
                    data.append(R)
                eigs=np.r_[q*ls[0],(1-q)*ls[1]]
                warm=sum(prob*energy(d,p,beta,e) for prob,d in zip([q,1-q],ds))
                err['warm_conditioning']=max(err['warm_conditioning'],abs(energy(data,p,beta,jumps[0])-warm))
                cold_data=matrix_data(np.array([q,1-q]),np.eye(2),p)
                cold_margin=energy(data,p,beta,jumps[1])-energy(cold_data,p,beta,e)
                min_cold_margin=min(min_cold_margin,cold_margin)
                _,alpha=coeff(p,beta)
                hq=entropy(np.array([q,1-q]))
                def D1(d,l):
                    return -entropy(l)+beta*d[0][0,0].real+np.log1p(np.exp(-beta))
                Djoint=-entropy(eigs)+beta*sum(np.trace(data[0]@J@J.conj().T).real for J in jumps)+2*np.log1p(np.exp(-beta))
                chain=sum(prob*D1(d,l) for prob,d,l in zip([q,1-q],ds,ls))-hq+beta*q+np.log1p(np.exp(-beta))
                err['entropy_chain']=max(err['entropy_chain'],abs(Djoint-chain))
                lower=warm+energy(cold_data,p,beta,e)-alpha*chain
                min_cond_margin=min(min_cond_margin,objective(data,entropy(eigs),p,beta)-lower)
                for i,j in [(2,1),(1,2)]:
                    extra=np.trace(ds[0][i]@Z@ds[1][j]@Z)
                    assert abs(extra.imag)<1e-10 and extra.real>=-1e-10
                    max_extra_trace=max(max_extra_trace,float(extra.real))
    assert max(err.values()) < 1e-10, err
    assert min_def > -1e-10
    assert min_cold_margin > -1e-10 and min_cond_margin > -1e-10
    assert max_extra_trace <= 1+1e-10
    return {'interior_spectral_cases':count,'boundary_spectral_cases':12*count,
            'conditional_cases':8*5*4,'p_grid':[1.01,1.2,1.5,2,3,4.7,10,100],
            'beta_grid':[0,1e-5,.3,2,12],'max_absolute_residuals':err,
            'smallest_sampled_deficit':min_def,
            'smallest_cold_energy_comparison_margin':min_cold_margin,
            'smallest_conditional_deficit_comparison_margin':min_cond_margin,
            'largest_conditional_extra_trace':max_extra_trace,
            'role':'Diagnostics supplement the analytic proof; not a universal numerical certificate.'}


if __name__ == '__main__':
    result={'theory_pin':PIN,'proof_sha256':hashlib.sha256((ROOT.parent/'equal-temperature-no-vacuum.txt').read_bytes()).hexdigest(),
            'exact':exact_replay(),'diagnostic':numeric_replay()}
    print(json.dumps(result,indent=2,allow_nan=False))
