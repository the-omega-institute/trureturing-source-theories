#!/usr/bin/env python3
"""Independent numerical replay. No repository access or writes."""
import itertools
import json
import math
from pathlib import Path
import mpmath as mp
import numpy as np

mp.mp.dps = 100
m = mp.mpf(7)/9
b0 = mp.mpf(2)/9
a0 = (5*mp.log(3)-16*mp.log(mp.mpf(4)/3))/27
C0 = -mp.log(m)

def solve(L):
    L = mp.mpf(L)
    e = 3*mp.exp(-L)
    a, b, c = (2-e)/3, (1+e)/6, (3-e)/6
    def terms(t):
        aa = [mp.mpf(8)/9*a*mp.exp(t*mp.log(c/a)),
              mp.mpf(10)/9*b*mp.exp(t*mp.log(c/b))]
        bb = [a/9*mp.exp(-t*mp.log(a)),
              mp.mpf(8)/9*b*mp.exp(-t*mp.log(b))]
        la, lb = [mp.log(c/a), mp.log(c/b)], [-mp.log(a), -mp.log(b)]
        A = sum(aa); B = sum(bb)
        Ap = sum(x*y for x,y in zip(aa,la))
        App = sum(x*y*y for x,y in zip(aa,la))
        Bp = sum(x*y for x,y in zip(bb,lb))
        Bpp = sum(x*y*y for x,y in zip(bb,lb))
        z = mp.exp(-L*t)
        return A+z*B, Ap+z*(Bp-L*B), App+z*(Bpp-2*L*Bp+L*L*B)
    lo,hi=mp.mpf(0),mp.mpf(1)
    for _ in range(360):
        t=(lo+hi)/2
        if terms(t)[1]<0: lo=t
        else: hi=t
    t=(lo+hi)/2
    q, derivative, dd=terms(t)
    V=dd/q
    approximation=m+a0/L*(mp.log(L)+mp.log(b0/a0)+1)
    rate_approx=C0-a0/(m*L)*(mp.log(L)+mp.log(b0/a0)+1)
    assert abs(derivative) < mp.mpf('1e-85')
    return dict(L=float(L), epsilon=mp.nstr(e,12), t=float(t), Q=float(q),
                C=float(-mp.log(q)),
                Lt_remainder=float(L*t-mp.log(L)-mp.log(b0/a0)),
                L_Q_remainder=float(L*(q-approximation)),
                L_C_remainder=float(L*(-mp.log(q)-rate_approx)),
                V_over_L=float(V/L),
                _t=t,_q=q,_V=V)

vplus=np.array([1,1,1],dtype=complex)/np.sqrt(3)
vminus=np.array([1,1,-1],dtype=complex)/np.sqrt(3)
P=np.outer(vplus,vplus.conj()); Q=np.outer(vminus,vminus.conj())
rplus=np.eye(3)/6+P/2
rminus=(np.eye(3)-Q)/2
weights=[np.trace(P@(np.eye(3)-Q)).real,
         np.trace((np.eye(3)-P)@(np.eye(3)-Q)).real,
         np.trace(P@Q).real,np.trace((np.eye(3)-P)@Q).real]
assert np.max(np.abs(np.array(weights)-np.array([8,10,1,8])/9))<1e-14

def matrix_power(x,s):
    vals,vecs=np.linalg.eigh(x)
    return (vecs*np.maximum(vals,0)**s)@vecs.conj().T

def marginals(x):
    y=np.zeros((4,4),dtype=complex);y[1:,1:]=x
    z=y.reshape(2,2,2,2)
    return np.einsum('abcb->ac',z), np.einsum('abad->bd',z)

spectral=[]
for e in [0.001,0.1,0.7]:
    rp=(1-e)*rplus+e*np.eye(3)/3
    rm=(1-e)*rminus+e*np.eye(3)/3
    a,b,c,d=(2-e)/3,(1+e)/6,(3-e)/6,e/3
    np.testing.assert_allclose(np.linalg.eigvalsh(rp),[b,b,a],atol=2e-15)
    np.testing.assert_allclose(np.linalg.eigvalsh(rm),[d,c,c],atol=2e-15)
    for x,y in zip(marginals(rp),marginals(rm)):
        np.testing.assert_allclose(x,y,atol=2e-15)
    assert abs(np.trace(rp@rp)-np.trace(rm@rm))<2e-15
    errs=[]
    for s in [0,0.13,0.5,0.87,1]:
        direct=np.trace(matrix_power(rp,s)@matrix_power(rm,1-s)).real
        formula=c**(1-s)*(8*a**s+10*b**s)/9+d**(1-s)*(a**s+8*b**s)/9
        errs.append(abs(direct-formula))
    assert max(errs)<2e-14
    spectral.append(dict(epsilon=e,max_moment_error=max(errs)))

def phase(phi):
    return np.array([[2,np.exp(1j*phi),1],[np.exp(-1j*phi),2,1],[1,1,2]],complex)/6
phase_checks=[]
for delta in [0.3,0.1,0.01,0.001]:
    z=phase(math.pi+delta)
    eig=np.array(sorted([(1+math.cos((math.pi+delta+2*k*math.pi)/3))/3 for k in range(3)]))
    np.testing.assert_allclose(np.linalg.eigvalsh(z),eig,atol=2e-15)
    assert abs(np.trace(z@z).real-0.5)<2e-15
    assert abs(np.linalg.det(z).real-(1+math.cos(math.pi+delta))/108)<2e-15
    for x,y in zip(marginals(z),marginals(rplus)):np.testing.assert_allclose(x,y,atol=2e-15)
    kappa=(1-math.cos(delta/3))/3
    R1=0.5-0.25*np.abs(np.linalg.eigvalsh(rplus-z)).sum()
    assert abs(R1-(0.5-abs(math.sin((math.pi+delta)/2))/6))<1e-14
    phase_checks.append(dict(delta=delta,kappa=kappa,kappa_over_delta_squared=kappa/delta**2))

def tensor(x,N):
    y=np.ones((1,1),dtype=complex)
    for _ in range(N):y=np.kron(y,x)
    return y

def four_cell_overlap(p,q,N):
    ans=0.0
    for i,j,k in itertools.product(range(N+1),repeat=3):
        l=N-i-j-k
        if l<0:continue
        counts=[i,j,k,l]
        mult=math.factorial(N)
        pp=qq=1.0
        for n,x,y in zip(counts,p,q):
            mult/=math.factorial(n);pp*=x**n;qq*=y**n
        ans+=mult*min(pp,qq)
    return ans

finite=[]
for e in [0.001,0.1,0.5]:
    rp=(1-e)*rplus+e*np.eye(3)/3;rm=(1-e)*rminus+e*np.eye(3)/3
    a,b,c,d=(2-e)/3,(1+e)/6,(3-e)/6,e/3
    p=np.array([8*a,10*b,a,8*b])/9
    q=np.array([8*c,10*c,d,8*d])/9
    np.testing.assert_allclose([sum(p),sum(q)],[1,1],atol=2e-15)
    sol=solve(mp.log(3/mp.mpf(str(e))))
    for N in range(1,5):
        delta=tensor(rp,N)-tensor(rm,N)
        R=0.5-0.25*np.abs(np.linalg.eigvalsh(delta)).sum()
        signs=np.array([1])
        for _ in range(N):signs=np.kron(signs,[-1,-1,1])
        twirled=(delta+signs[:,None]*delta*signs[None,:])/2
        Rpar=0.5-0.25*np.abs(np.linalg.eigvalsh(twirled)).sum()
        overlap=four_cell_overlap(p,q,N)
        lower=float(sol['_q']**N*mp.exp(-mp.sqrt(2*N*sol['_V']))/8)
        upper=float(sol['_q']**N/2)
        assert R>=overlap/4-2e-14
        assert overlap/4>=lower-2e-14
        assert R<=upper+2e-14
        assert Rpar>=R-2e-14
        R0=0.5-0.25*np.abs(np.linalg.eigvalsh(tensor(rplus,N)-tensor(rminus,N))).sum()
        assert R>=R0-2e-14
        assert R-R0<=N*e/3+2e-14
        finite.append(dict(epsilon=e,N=N,unrestricted=R,total_parity=Rpar,
                           NS_lower=overlap/4,chebyshev_lower=lower,chernoff_upper=upper))

asymptotics=[]
for L in [10,30,100,300,1000,3000,10000,100000,1000000]:
    sol=solve(L)
    asymptotics.append({k:v for k,v in sol.items() if not k.startswith('_')})
report=dict(status='all assertions passed',
            constants=dict(m=float(m),b=float(b0),a=float(a0),a_over_m=float(a0/m),
                           b_over_a=float(b0/a0),log_b_over_a=float(mp.log(b0/a0)),C0=float(C0)),
            exact_integer_gap=3**21-4**16,
            spectral_factors=weights,spectral_checks=spectral,phase_checks=phase_checks,
            asymptotics=asymptotics,finite_copy_checks=finite)
print(json.dumps(report,indent=2,allow_nan=False))
