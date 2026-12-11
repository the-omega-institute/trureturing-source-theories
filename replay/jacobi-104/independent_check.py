#!/usr/bin/env python3
"""Independent finite checks; does not import or execute the author's code.

Analytic uniformity and global optimization are proved in manuscript-append.txt.
Finite samples below are counterchecks, not certificates of continuum limits.
"""
from pathlib import Path
from collections import Counter
import hashlib
import json
import platform

import mpmath as mp
import numpy as np
import scipy
from scipy.special import expit
import sympy as sp

mp.mp.dps = 85
counts = Counter()
observations = {}


def check(group, condition):
    if not bool(condition):
        raise AssertionError(group)
    counts[group] += 1


def s(x):
    return mp.nstr(x, 28)


def mf(A, f):
    ev, U = mp.eigsy(A)
    return U * mp.diag([f(e) for e in ev]) * U.T


def trace(A):
    return sum(A[i, i] for i in range(A.rows))


def rotation(t):
    return mp.matrix([[mp.cos(t), -mp.sin(t)], [mp.sin(t), mp.cos(t)]])


def geomean(A, B, w):
    ah = mf(A, mp.sqrt)
    ai = mf(A, lambda x: 1 / mp.sqrt(x))
    return ah * mf(ai * B * ai, lambda x: x**w) * ah


def density2(L):
    # Odds/exterior-power construction, rather than the author's middle formula.
    odds = L * (mp.eye(2) - L)**-1
    Z = mp.det(mp.eye(2) - L)
    out = mp.zeros(4)
    out[0, 0], out[3, 3] = Z, Z * mp.det(odds)
    out[1:3, 1:3] = Z * odds
    return out


def entropy(r, S):
    return trace(r * (mf(r, mp.log) - mf(S, mp.log)))


def jensenP(u, v, w):
    f = lambda x: x / mp.tanh(x)
    return (4 * mp.sinh(u) * mp.sinh(v) / mp.sinh(v-u)
            * ((1-w)*f(u) + w*f(v) - f((1-w)*u+w*v)))


def invariant_defect(u, v, w, zeta, omega):
    # Exact determinant-one logarithm from its trace and traceless component.
    length = mp.acosh(mp.cosh(u)*mp.cosh(v)
                      - mp.sinh(u)*mp.sinh(v)*mp.cos(2*omega))
    aa = mp.sinh((1-w)*length) / mp.sinh(length)
    bb = mp.sinh(w*length) / mp.sinh(length)
    q = aa*mp.cosh(u) + bb*mp.cosh(v)
    hh = mp.acosh(q)
    expectation = hh / mp.sinh(hh) * (
        aa*mp.sinh(u)*mp.cos(2*zeta)
        + bb*mp.sinh(v)*mp.cos(2*(zeta-omega)))
    return (expectation - (1-w)*u*mp.cos(2*zeta)
            - w*v*mp.cos(2*(zeta-omega)))


def independentQ(u, v, w):
    return mp.diff(lambda h: invariant_defect(u, v, w, 0, h), 0, 2) / 2


# Exact differentiation and the sign certificate used by the global proof.
x = sp.symbols('x', positive=True)
f = x * sp.coth(x)
f2 = 2 / sp.sinh(x)**2 * (x*sp.coth(x)-1)
f3 = 2 / sp.sinh(x)**2 * (3*sp.coth(x)-x*(2+3/sp.sinh(x)**2))
check('symbolic differentiation', sp.simplify(sp.diff(f, x, 2)-f2) == 0)
check('symbolic differentiation', sp.simplify(sp.diff(f, x, 3)-f3) == 0)
G = x*(sp.cosh(2*x)+2)-sp.Rational(3, 2)*sp.sinh(2*x)
check('symbolic differentiation', sp.simplify(sp.expand_trig(sp.diff(G, x)
      -4*sp.sinh(x)*(x*sp.cosh(x)-sp.sinh(x)))) == 0)
check('symbolic differentiation', sp.limit(G, x, 0) == 0)

# Recover P from a different exact invariant, including weights near endpoints.
for u, v in [(mp.mpf('.3'), mp.mpf('.8')), (mp.mpf('.02'), mp.mpf('.021')),
             (mp.mpf('1.1'), mp.mpf('2.4'))]:
    for w in [mp.mpf('1e-8'), mp.mpf('.13'), mp.mpf('.5'),
              mp.mpf('.91'), 1-mp.mpf('1e-8')]:
        q = independentQ(u, v, w)
        both = mp.diff(lambda h: invariant_defect(u,v,w,h,h), 0, 2) / 2
        check('invariant coefficient vs Jensen', abs(both-q-jensenP(u,v,w)) < mp.mpf('1e-65'))
        check('positive coefficient', jensenP(u,v,w) > 0)

# Full 4x4 densities, exact entropy roots, both h signs and same-branch pairs.
p = mp.mpf('.37')
V, delta = p*(1-p), 1-2*p
xi, theta = 2*mp.log((1-p)/p), mp.log(p/(1-p))
a = mp.mpf('.23')
I1 = lambda t: mp.log((1-p)+p*mp.exp(t))-p*t
I2 = lambda t: mp.log(1+2*V*(mp.cosh(t)-1))
I = I1(a)
b = mp.findroot(lambda t: I2(t)-I, (a/2, a))
u, v = (xi-a)/2, xi/2
r = mp.diag([V,(1-p)**2,p**2,V])


def target(branch, angle_multiplier, h):
    if branch == 1:
        t = mp.findroot(lambda t: I1(t)+delta*(xi-t)*mp.sin(angle_multiplier*h)**2-I, a)
        q = [1-p, 1/(1+mp.exp(-theta-t))]
    else:
        t = mp.findroot(lambda t: I2(t)+delta*xi*mp.sin(angle_multiplier*h)**2-I, b)
        q = [1/(1+mp.exp(theta-t)), 1/(1+mp.exp(-theta-t))]
    U = rotation(-angle_multiplier*h)
    return density2(U*mp.diag(q)*U.T)


remainders = []
for w in [mp.mpf('.03'), mp.mpf('.41'), mp.mpf('.97')]:
    for ss, tt in [(mp.mpf(11),mp.mpf(7)), (mp.mpf(4),mp.mpf(6))]:
        predicted = delta*(jensenP(u,v,w)*ss*(ss-tt)+independentQ(u,v,w)*(ss-tt)**2)
        errors = []
        for h in [mp.mpf('1e-4'),mp.mpf('5e-5'),mp.mpf('2.5e-5')]:
            A, B = target(1,ss,h), target(2,tt,h)
            check('exact full-density calibration', abs(entropy(r,A)-I) < mp.mpf('1e-75'))
            check('exact full-density calibration', abs(entropy(r,B)-I) < mp.mpf('1e-75'))
            defect = (I-entropy(r,geomean(A,B,w)))/h**2
            errors.append(abs(defect-predicted))
            negative = (I-entropy(r,geomean(target(1,ss,-h),target(2,tt,-h),w)))/h**2
            check('evenness in h', abs(defect-negative) < mp.mpf('1e-70'))
        check('fourth-order remainder', errors[1] < mp.mpf('.251')*errors[0])
        check('fourth-order remainder', errors[2] < mp.mpf('.251')*errors[1])
        remainders.append({'w':s(w),'s':s(ss),'t':s(tt),
                           'coefficient_errors':list(map(s,errors))})
    for branch in [1,2]:
        h = mp.mpf('1e-6'); ss,tt=mp.mpf(11),mp.mpf(7)
        gap = u if branch == 1 else v
        expected = delta*2*w*(1-w)*(gap-mp.sinh(gap)*mp.cosh(gap))*(ss-tt)**2
        got = (I-entropy(r,geomean(target(branch,ss,h),target(branch,tt,h),w)))/h**2
        check('same-branch calibrated coefficient', got < 0 and abs(got-expected) < mp.mpf('1e-7'))
observations['full_density_remainders'] = remainders

# Four-outcome variance, retaining covariance of the original scores.
weights = [V,(1-p)**2,p**2,V]
score1 = [mp.log((1-p)+p*mp.exp(a))-a*k for k in [0,0,1,1]]
score2 = [mp.log((p+(1-p)*mp.exp(b))*((1-p)+p*mp.exp(b)))-b*k
          for k in [0,1,1,2]]
for w in [mp.mpf(0),mp.mpf('.2'),mp.mpf('.7'),mp.mpf(1)]:
    score = [(1-w)*x+w*y for x,y in zip(score1,score2)]
    center = sum(t*x for t,x in zip(weights,score))
    variance = sum(t*(x-center)**2 for t,x in zip(weights,score))
    formula = V*((1-w)**2*a*a+2*w*(1-w)*a*b+2*w*w*b*b)
    check('full Fock variance', abs(variance-formula) < mp.mpf('1e-80') and variance > 0)

# Unique weight and its first correction, independent invariant Q derivatives.
u,v=mp.mpf('.3'),mp.mpf('.8')
P = lambda w: jensenP(u,v,w)
Q = lambda w: independentQ(u,v,w)
wstar = mp.findroot(lambda w: mp.diff(P,w), (.45,.5))
check('strict nonmidpoint maximum', 0 < wstar < mp.mpf('.5') and P(wstar) > P(mp.mpf('.5')))
corrections=[]
for D in [mp.mpf(0),mp.mpf(3)]:
    residuals=[]
    for C in [mp.mpf(1000),mp.mpf(10000)]:
        A, B=(C+D)*(D+1),(D+1)**2
        objective=lambda w:A*P(w)+B*Q(w)
        wc=mp.findroot(lambda w:mp.diff(objective,w), (wstar-mp.mpf('.002'),wstar+mp.mpf('.002')))
        approx=wstar-B/A*mp.diff(Q,wstar)/mp.diff(P,wstar,2)
        residuals.append(abs(wc-approx))
        check('strict maximum and concavity specimen', objective(wc)>objective(mp.mpf('.5')) and mp.diff(objective,wc,2)<0)
        K=objective(wc)
        constant=D*(D+1)*P(wstar)+(D+1)**2*Q(wstar)
        check('constant term specimen', abs(K-C*(D+1)*P(wstar)-constant)<1/C)
        # Both label coordinates, including negative cross-label separations.
        for w in [mp.mpf('.00001'),mp.mpf('.23'),wc,mp.mpf('.99999')]:
            pp,qq=P(w),Q(w)
            for ss in [C,C+D/2,C+D]:
                for tt in [C-1,C+D/2-1,C+D-1]:
                    val=pp*ss*(ss-tt)+qq*(ss-tt)**2
                    check('two-coordinate endpoint specimen', val <= K+mp.mpf('1e-70'))
                    check('label derivative specimen', pp*(2*ss-tt)+2*qq*(ss-tt)>0)
                    check('label derivative specimen', -pp*ss-2*qq*(ss-tt)<0)
        corrections.append({'C':s(C),'D':s(D),'w':s(wc),'K_pair':s(K),
                            'weight_correction_error':s(abs(wc-approx))})
    check('weight correction order', residuals[1]<mp.mpf('.011')*residuals[0])
observations['weight_optimization']={'w_star':s(wstar),'P_star':s(P(wstar)),
                                    'P_midpoint':s(P(mp.mpf('.5'))),'specimens':corrections}

# Independent complex matrix cost, tensor, and spectral-converse calculations.
rng=np.random.default_rng(1126)


def nf(A, f):
    ev,U=np.linalg.eigh((A+A.conj().T)/2)
    return (U*f(ev))@U.conj().T


def ng(A,B,w):
    ah,ai=nf(A,np.sqrt),nf(A,lambda x:1/np.sqrt(x))
    return ah@nf(ai@B@ai,lambda x:x**w)@ah


def random_density(n):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    A=X@X.conj().T+np.eye(n)
    return A/np.trace(A).real


def realtrace(A):
    return np.trace(A).real


max_tensor_error=0.
for sample in range(8):
    A,B=random_density(3),random_density(3)
    T=random_density(9)*.8  # Positivity and trace .8 guarantee 0 <= T <= I.
    A2,B2=np.kron(A,A),np.kron(B,B)
    ca,cb=realtrace(A2@T),realtrace(B2@T)
    for w in [0.,.0001,.19,.51,.93,1.]:
        G=ng(A,B,w);G2=np.kron(G,G)
        cg=realtrace(G2@T)
        check('complex coherent separate-budget comparison',cg <= ca**(1-w)*cb**w+1e-13)
        err=np.linalg.norm(ng(A2,B2,w)-G2,ord=2)
        max_tensor_error=max(max_tensor_error,err)
        check('complex tensor multiplicativity',err<2e-13)
        # The rescaled arithmetic inequality explicitly handles unequal budgets.
        upper=(1-w)*A2/ca+w*B2/cb
        lower=G2/(ca**(1-w)*cb**w)
        check('rescaled weighted arithmetic inequality',np.linalg.eigvalsh(upper-lower).min()>-2e-12)
    r0,S0=random_density(3),.63*ng(A,B,.31)
    r2,S2=np.kron(r0,r0),np.kron(S0,S0)
    er,Ur=np.linalg.eigh(r2);es,Us=np.linalg.eigh(S2)
    law=er[:,None]*np.abs(Ur.conj().T@Us)**2
    L=np.log(er[:,None])-np.log(es[None,:])
    center=np.sum(law*L);var=np.sum(law*(L-center)**2)
    logdiff=nf(r2,np.log)-nf(S2,np.log)
    check('unnormalized spectral law',abs(law.sum()-1)<1e-13 and realtrace(S2)<1)
    check('spectral mean and variance',abs(center-realtrace(r2@logdiff))<1e-12)
    check('spectral mean and variance',abs(var-realtrace(r2@(logdiff-center*np.eye(9))@(logdiff-center*np.eye(9))))<1e-12)
    R=-np.log(realtrace(S2@T));alpha=realtrace(r2@(np.eye(9)-T))
    for g in [.05,.3,1.,3.]:
        probability=np.sum(law[L<=R-g])
        check('all-effect spectral triangle',np.sqrt(probability)<=np.sqrt(alpha)+np.exp(-g/2)+1e-13)
observations['complex_matrix_checks']={'seed':1126,'max_tensor_error':max_tensor_error}

# Actual ordinary Petz: compare the covariance formula to a direct FULL Fock
# sandwich, with retained modes ordered before the erased mode. No invocation
# of the covariance recovery formula enters construction of that sandwich.
def fock_density(C):
    n=C.shape[0];odds=C@np.linalg.inv(np.eye(n)-C)
    Z=np.linalg.det(np.eye(n)-C)
    states=[[i for i in range(n) if k & (1 << (n-1-i))] for k in range(2**n)]
    out=np.zeros((2**n,2**n),dtype=complex)
    for i,ii in enumerate(states):
        for j,jj in enumerate(states):
            if len(ii)==len(jj):
                out[i,j]=Z*(np.linalg.det(odds[np.ix_(ii,jj)]) if ii else 1)
    return out


def cov_petz(H0,H):
    D=nf(H0,lambda x:expit(-x))
    C=nf(H,lambda x:expit(-x))
    B=D[1:,1:]
    A=nf(D,lambda x:np.sqrt(x*(1-x)))[:,1:]@nf(B,lambda x:1/np.sqrt(x*(1-x)))
    return D,C,D+A@(C[1:,1:]-B)@A.conj().T


petz_cases=[]
n=5;H0=np.zeros((n,n))
for i in range(n-1):H0[i,i+1]=H0[i+1,i]=.19 if i!=3 else .007
for case in range(2):
    H=H0.copy()
    H[np.arange(4),np.arange(4)]=[.011,-.017,.006,.008] if case==0 else [-.007,.009,.013,-.01]
    H[0,1]=H[1,0]=.203;H[1,2]=H[2,1]=.182
    for cut in [False,True]:
        reference,prep=H0.copy(),H.copy()
        if cut:reference[3,4]=reference[4,3]=prep[3,4]=prep[4,3]=0
        D,C,R=cov_petz(reference,prep)
        order=list(range(1,n))+[0]
        sr=fock_density(D[np.ix_(order,order)])
        sb=fock_density(D[1:,1:]);tb=fock_density(C[1:,1:])
        rh=nf(sr,np.sqrt);bi=nf(sb,lambda x:1/np.sqrt(x))
        direct=rh@np.kron(bi@tb@bi,np.eye(2))@rh
        predicted=fock_density(R[np.ix_(order,order)])
        err=np.linalg.norm(direct-predicted,ord=2)
        check('full Fock ordinary Petz sandwich',err<2e-13)
        check('full Fock ordinary Petz trace',abs(realtrace(direct)-1)<2e-13)
        check('faithful physical Petz state',np.linalg.eigvalsh(direct).min()>0)
        petz_cases.append({'preparation':case,'same_cut':cut,'sites':n,'carrier_dimension':2**n,'operator_error':float(err)})
observations['full_fock_petz']=petz_cases

result={'status':'PASS','checks_passed':sum(counts.values()),'groups':dict(counts),
        'pin':'128731aaafb1d3cf8100a0767498d4d5475dc534','request':1126,
        'method':'Independent script; no author imports, no shared writes, no Lean or worktree.',
        'limitations':'Finite computations support the analytic proof; do not certify an infinite-half-line chart radius or the sharp unrestricted coefficient.',
        'versions':{'python':platform.python_version(),'mpmath':mp.__version__,'numpy':np.__version__,'scipy':scipy.__version__,'sympy':sp.__version__},
        'observations':observations,
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_name('independent-check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','checks_passed','groups','script_sha256']}))
