#!/usr/bin/env python3
"""Independent finite common-cut Petz algebra; no inverse-radius assertion."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import json
from itertools import permutations
import mpmath as mp
mp.mp.dps=65
HERE=Path(__file__).resolve().parent
def fun(A,f):
    ev,U=mp.eigh((A+A.H)/2)
    return U*mp.diag([f(x) for x in ev])*U.H
def norm(A):
    return max(abs(x) for x in A)
def tr(A):
    return sum(A[i,i] for i in range(A.rows))
perms={n:[(p,(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
          for p in permutations(range(n))] for n in range(6)}
def minor(J,S,T):
    return sum(sign*mp.fprod(J[S[i],T[p[i]]] for i in range(len(S)))
               for p,sign in perms[len(S)])
def fock(K):
    n=K.rows
    J=K*(mp.eye(n)-K)**-1
    prefactor=mp.det(mp.eye(n)-K)
    inds=[[i for i in range(n) if mask>>i&1] for mask in range(2**n)]
    A=mp.zeros(2**n)
    for i,S in enumerate(inds):
      for j,T in enumerate(inds):
        if len(S)==len(T):
            A[i,j]=prefactor*minor(J,S,T)
    return A
def matrices(n,cut=None):
    H=mp.zeros(n)
    W=mp.zeros(n)
    for i in range(n-1):
        H[i,i+1]=H[i+1,i]=mp.mpf('.05') if i==3 else mp.mpf('.12')
    for i,z in enumerate(['.013','-.009','.007','-.005'][:n]):
        W[i,i]=mp.mpf(z)
    W[0,1]=W[1,0]=mp.mpf('.003')
    W[1,2]=W[2,1]=mp.mpf('-.002')
    if cut is not None:
        H[cut-1,cut]=H[cut,cut-1]=0
    return H,W
def symbols(H,W):
    D=fun(H,lambda x:1/(1+mp.exp(x)))
    C=fun(H+W,lambda x:1/(1+mp.exp(x)))
    E=mp.eye(H.rows)[:,1:]
    B=E.T*D*E
    A=fun(D,lambda x:mp.sqrt(x*(1-x)))*E*fun(B,lambda x:1/mp.sqrt(x*(1-x)))
    R=D+A*(E.T*C*E-B)*A.T
    return D,C,R,A,B
checks=[]
def ck(name,test):
    checks.append(dict(name=name,passed=bool(test)))
    if not test:
        raise AssertionError(name)
rows=[]
for cut in [None,4]:
    H,W=matrices(5,cut)
    D,C,R,A,B=symbols(H,W)
    # Retained modes first, then erased site 1; this is the ordering in
    # which the Petz lifting is ordinary tensoring with erased identity.
    perm=[1,2,3,4,0]
    permute=lambda X:mp.matrix([[X[i,j] for j in perm] for i in perm])
    Dr,Cr,Rr=map(permute,[D,C,R])
    B,T=Dr[:4,:4],Cr[:4,:4]
    rhoD,rhoB,tau=fock(Dr),fock(B),fock(T)
    inv=fun(rhoB,lambda x:1/mp.sqrt(x))
    middle=inv*tau*inv
    lifted=mp.zeros(32)
    lifted[:16,:16]=middle
    lifted[16:,16:]=middle
    sq=fun(rhoD,mp.sqrt)
    sandwich=sq*lifted*sq
    gaussian=fock(Rr)
    discrepancy=norm(sandwich-gaussian)
    ck('32-dimensional ordinary Petz sandwich '+str(cut),discrepancy<mp.mpf('1e-57'))
    ck('Petz trace normalization '+str(cut),abs(tr(sandwich)-1)<mp.mpf('1e-58'))
    ck('faithful input and return '+str(cut),min(mp.eigh(C,eigvals_only=True))>0 and max(mp.eigh(R,eigvals_only=True))<1)
    rows.append(dict(cut_bond=None if cut is None else [cut,cut+1],
                     sandwich_error=mp.nstr(discrepancy,35)))
    if cut is None:
        saved_uncut=(D,C,R,A,B)
    else:
        H4,W4=matrices(4)
        _,C4,R4,_,_=symbols(H4,W4)
        ck('common decoupled tail drops out',norm(C[:2,:2]-C4[:2,:2])<mp.mpf('1e-58') and norm(R[:2,:2]-R4[:2,:2])<mp.mpf('1e-58'))
        D0,C0,R0,A0,B0=saved_uncut
        E=mp.eye(5)[:,1:]
        wrong_reference=D0+A0*(E.T*C*E-B0)*A0.T
        wrong_error=norm(wrong_reference[:2,:2]-R[:2,:2])
        ck('reusing uncut reference changes actual return',wrong_error>mp.mpf('1e-18'))

H,W=matrices(16)
D0,C0,R0,_,_=symbols(H,W)
cut_rows=[]
for cut in [6,8,10,12]:
    Hc,Wc=matrices(16,cut)
    Dc,Cc,Rc,_,_=symbols(Hc,Wc)
    error=max(norm(Cc[:2,:2]-C0[:2,:2]),norm(Rc[:2,:2]-R0[:2,:2]))
    ck('positive finite cut error '+str(cut),error>0)
    cut_rows.append(dict(cut_bond=[cut,cut+1],observed_symbol_error=mp.nstr(error,35)))
ck('observed cutoff decay',all(mp.mpf(b['observed_symbol_error'])<mp.mpf(a['observed_symbol_error']) for a,b in zip(cut_rows,cut_rows[1:])))
result=dict(status='PASS',precision_digits=mp.mp.dps,check_count=len(checks),checks=checks,
            full_fock_rows=rows,wrong_uncut_reference_error=mp.nstr(wrong_error,35),cutoff_rows=cut_rows,
            scope='Finite algebra and common-reference/cut verification. These arbitrary small perturbations are not the exact entropy-tied 104.2 family. They do not certify a half-line inverse radius or an asymptotic contour constant.')
(HERE/'finite-petz-verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
