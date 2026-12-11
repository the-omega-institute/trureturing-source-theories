#!/usr/bin/env python3
"""Reproduce the cross-endpoint obstruction and an actual fixed-reference chart.

The finite-prefix chart fixture is a genuine numerical Gibbs/Petz experiment,
not a certificate for the inherited infinite-half-line inverse-chart radius.
All computations are local; Shared Theory is only read at the specified pin.
"""
from pathlib import Path
import hashlib
import json
import os
import subprocess

import mpmath as mp

mp.mp.dps = 110
OUT = Path(__file__).resolve().parent
PIN = '128731aaafb1d3cf8100a0767498d4d5475dc534'
REPO = OUT.parents[1]
checks = []


def check(name, condition, detail=None):
    checks.append({'name': name, 'passed': bool(condition), 'detail': detail})
    if not condition:
        raise AssertionError(name + ': ' + str(detail))


def fmt(x, digits=35):
    return mp.nstr(x, digits)


def norm(A):
    return max(abs(A[i, j]) for i in range(A.rows) for j in range(A.cols))


def fun(A, f):
    ev, U = mp.eigsy(A)
    return U * mp.diag([f(x) for x in ev]) * U.T


def rot(x):
    return mp.matrix([[mp.cos(x), -mp.sin(x)], [mp.sin(x), mp.cos(x)]])


def mean(A, B, w):
    sq = fun(A, mp.sqrt)
    inv = fun(A, lambda x: 1 / mp.sqrt(x))
    return sq * fun(inv * B * inv, lambda x: x ** w) * sq


def coeff(u, v, w):
    d = v - u
    H = (1 - w) * u + w * v
    if not d:
        return mp.mpf(0), 2 * w * (1 - w) * (u - mp.sinh(u)*mp.cosh(u))
    aa = mp.sinh((1-w)*d) / mp.sinh(d)
    bb = mp.sinh(w*d) / mp.sinh(d)
    ap = ((1-w)*mp.cosh((1-w)*d) - aa*mp.cosh(d)) / mp.sinh(d)
    bp = (w*mp.cosh(w*d) - bb*mp.cosh(d)) / mp.sinh(d)
    R = mp.sinh(u)*mp.sinh(v)/mp.sinh(d)
    T = -2*R*(ap*mp.cosh(u)+bp*mp.cosh(v))/mp.sinh(H)
    z = bb*mp.sinh(v)/mp.sinh(H)
    return 4*(H*z-w*v), 2*w*v-2*H*z*z-T


def jensen_P(u, v, w):
    f = lambda x: x*mp.coth(x)
    return (4*mp.sinh(u)*mp.sinh(v)/mp.sinh(v-u)
            *((1-w)*f(u)+w*f(v)-f((1-w)*u+w*v)))


def star(u, v):
    f = lambda x: x*mp.coth(x)
    slope = (f(v)-f(u))/(v-u)
    # Monotone bisection independently uses the proven strictly increasing f'.
    lo, hi = u, v
    for _ in range(300):
        h = (lo+hi)/2
        if mp.coth(h)-h/mp.sinh(h)**2 < slope:
            lo = h
        else:
            hi = h
    return ((lo+hi)/2-u)/(v-u)


def relative(rho, S):
    return mp.trace(rho*(fun(rho, mp.log)-fun(S, mp.log)))


def dens(L):
    a, b = mp.det(mp.eye(2)-L), mp.det(L)
    A = mp.zeros(4)
    A[0, 0], A[3, 3] = a, b
    for i in range(2):
        for j in range(2):
            A[1+i, 1+j] = L[i, j] - (b if i == j else 0)
    return A


def tr(A):
    return sum(A[i, i] for i in range(A.rows))


# mpmath has no public trace helper in some installations.
mp.trace = tr

source = {}
env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
for name in ['JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md',
             'JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_I.md']:
    raw = subprocess.check_output(['git', 'show', PIN+':docs/develop/theory/'+name],
                                  cwd=REPO, env=env)
    source[name] = {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
    if 'CONTINUATION' in name:
        check('pinned sections 102 and 103', all(x in raw for x in
              [b'## 102.', b'## 103.', b'103.2', b'103.15']))
provenance = json.loads((OUT/'provenance.json').read_text())
for name, expected in provenance['pinned_sources'].items():
    assert source[name] == expected, ('pinned source mismatch', name)
source['antecedent'] = provenance['antecedent']

# Independent matrix-functional-calculus check of the coefficient, retaining
# full 4x4 scalar sectors and solving the exact entropy equations each time.
algebra = []
p = mp.mpf('0.4')
V, delta = p*(1-p), 1-2*p
xi, theta = 2*mp.log((1-p)/p), mp.log(p/(1-p))
a = mp.mpf('0.2')
I1 = lambda t: mp.log1p(p*mp.expm1(t))-p*t
I2 = lambda t: mp.log1p(4*V*mp.sinh(t/2)**2)
target = I1(a)
b = mp.findroot(lambda t: I2(t)-target, (a/2, a))
rho = mp.diag([V, (1-p)**2, p*p, V])
u, v = (xi-a)/2, xi/2
for w in [mp.mpf('0.2'), mp.mpf('0.5'), mp.mpf('0.8')]:
    P, Q = coeff(u, v, w)
    check('Jensen identity '+fmt(w), abs(P-jensen_P(u,v,w)) < mp.mpf('1e-100'))
    s1, s2 = mp.mpf(12), mp.mpf(8)
    predicted = delta*(P*s1*(s1-s2)+Q*(s1-s2)**2)
    errors = []
    for h in [mp.mpf('0.0001'), mp.mpf('0.00005')]:
        t1 = mp.findroot(lambda t: I1(t)+delta*(xi-t)*mp.sin(s1*h)**2-target, a)
        t2 = mp.findroot(lambda t: I2(t)+delta*xi*mp.sin(s2*h)**2-target, b)
        ell = lambda x: 1/(1+mp.exp(-x))
        A = dens(rot(-s1*h)*mp.diag([1-p,ell(theta+t1)])*rot(-s1*h).T)
        B = dens(rot(-s2*h)*mp.diag([ell(-theta+t2),ell(theta+t2)])*rot(-s2*h).T)
        check('exact entropy A '+fmt(w)+' '+fmt(h), abs(relative(rho,A)-target) < mp.mpf('1e-100'))
        check('exact entropy B '+fmt(w)+' '+fmt(h), abs(relative(rho,B)-target) < mp.mpf('1e-100'))
        G = mean(A, B, w)
        measured = (target-relative(rho,G))/h**2
        errors.append(abs(measured-predicted))
    check('fourth-order matrix remainder '+fmt(w), errors[1] < errors[0]*mp.mpf('.251'))
    algebra.append({'weight':fmt(w), 'predicted':fmt(predicted),
                    'coefficient_errors':list(map(fmt, errors))})

examples = []
for u, v in [(mp.mpf('.25'),mp.mpf('.5')),
             (mp.mpf('.04'),mp.mpf('.05')),
             (mp.mpf('.7'),mp.mpf('1.2'))]:
    w0 = star(u,v)
    P0, Q0 = coeff(u,v,w0)
    Pmid = coeff(u,v,mp.mpf('.5'))[0]
    check('unique weight below midpoint '+fmt(u), 0 < w0 < mp.mpf('.5'))
    check('strict midpoint improvement '+fmt(u), P0 > Pmid)
    pm,qm=coeff(u,v,mp.mpf('.5'))
    hm=(u+v)/2
    zm=mp.sinh(v)/(mp.sinh(u)+mp.sinh(v))
    check('inherited midpoint Q '+fmt(u),abs(qm-(v-2*hm*zm**2
          -2*zm*(1-zm)*mp.sinh(hm)*mp.cosh(hm)))<mp.mpf('1e-100'))
    A1=2*(2*u+2*mp.sinh(u)); B2=2*(2*mp.sinh(v)-2*v)
    check('operational bracket consistency '+fmt(u),P0<=A1*B2/(A1+B2))
    for w in [mp.mpf(i)/20 for i in range(1,20)]:
        P, Q = coeff(u,v,w)
        check('positive P '+fmt(u)+' '+fmt(w), P > 0)
        check('Jensen P grid '+fmt(u)+' '+fmt(w), abs(P-jensen_P(u,v,w)) < mp.mpf('1e-98'))
    C, D = mp.mpf(100000), mp.mpf(3)
    endpoint = lambda w: coeff(u,v,w)[0]*(C+D)*(D+1)+coeff(u,v,w)[1]*(D+1)**2
    wc = mp.findroot(lambda w: mp.diff(endpoint,w), (w0-mp.mpf('.001'),w0+mp.mpf('.001')))
    maximum = endpoint(wc)
    for i in range(7):
        for j in range(7):
            s1, s2 = C+D*i/6, C-1+D*j/6
            for w in [mp.mpf('.1'), w0, mp.mpf('.5'), mp.mpf('.9')]:
                P,Q=coeff(u,v,w)
                val=P*s1*(s1-s2)+Q*(s1-s2)**2
                check('endpoint grid '+fmt(u)+f' {i} {j} '+fmt(w), val <= maximum+mp.mpf('1e-80'))
    constant = P0*D*(D+1)+Q0*(D+1)**2
    check('constant-term asymptotic '+fmt(u),
          abs(maximum-C*(D+1)*P0-constant) < mp.mpf('.001'))
    examples.append({'u1':fmt(u),'u2':fmt(v),'lambda_star':fmt(w0),
                     'P_star':fmt(P0),'Q_star':fmt(Q0),'P_mid':fmt(Pmid),
                     'C':fmt(C),'D':fmt(D),'lambda_CD':fmt(wc),
                     'pair_loss_divided_by_delta':fmt(maximum)})

# Equal-gap pairs have a negative coefficient, independently from (7).
for x in [mp.mpf('.25'),mp.mpf('.8')]:
    w=mp.mpf('.3'); h=mp.mpf('1e-6'); s,t=mp.mpf(12),mp.mpf(8)
    X=rot(-s*h)*mp.diag([mp.exp(x),mp.exp(-x)])*rot(-s*h).T
    Y=rot(-t*h)*mp.diag([mp.exp(x),mp.exp(-x)])*rot(-t*h).T
    defect=(fun(mean(X,Y,w),mp.log)-(1-w)*fun(X,mp.log)-w*fun(Y,mp.log))[0,0]/h**2
    predicted=coeff(x,x,w)[1]*(s-t)**2
    check('equal-gap negative defect '+fmt(x),defect<0 and abs(defect-predicted)<mp.mpf('1e-7'))

# Actual common inverse chart on a finite eight-site Jacobi prefix. Reference,
# erasure and six preparation coordinates remain fixed for all four labels.
# This supplements (and does not replace) the inherited half-line theorem.
mp.mp.dps = 110
n = 8
Href = mp.zeros(n)
for i in range(n-1):
    Href[i,i+1] = Href[i+1,i] = mp.mpf('.00001') if i == 3 else mp.mpf('.2')


def reference(H):
    n = H.rows
    D0 = fun(H, lambda x: 1/(1+mp.exp(x)))
    B0 = D0[1:n,1:n]
    A = fun(D0, lambda x: mp.sqrt(x*(1-x)))[:,1:n] * fun(B0,lambda x:1/mp.sqrt(x*(1-x)))
    return D0, B0, A[:2,:]


D0, B0, Ao = reference(Href)
bases = []
for i in range(4):
    E=mp.zeros(n); E[i,i]=1; bases.append(E)
for i in range(2):
    E=mp.zeros(n); E[i,i+1]=E[i+1,i]=1; bases.append(E)


def coords(K,L):
    return mp.matrix([K[0,0],K[1,1],K[0,1],L[0,0],L[1,1],L[0,1]])


def chart(w, jac=False):
    H=Href.copy()
    for k in range(6): H += w[k]*bases[k]
    ev,U=mp.eigsy(H)
    fv=[1/(1+mp.exp(x)) for x in ev]
    C=U*mp.diag(fv)*U.T
    L=D0[:2,:2]+Ao*(C[1:n,1:n]-B0)*Ao.T
    out=coords(C[:2,:2],L)
    if not jac: return out,H,C,L
    div=mp.matrix(n)
    for i in range(n):
        for j in range(n):
            div[i,j]=-fv[i]*(1-fv[i]) if i==j else (fv[i]-fv[j])/(ev[i]-ev[j])
    J=mp.matrix(6)
    for k,E in enumerate(bases):
        Ehat=U.T*E*U
        dc=U*mp.matrix([[div[i,j]*Ehat[i,j] for j in range(n)] for i in range(n)])*U.T
        dl=Ao*dc[1:n,1:n]*Ao.T
        row=coords(dc[:2,:2],dl)
        for i in range(6): J[i,k]=row[i]
    return out,J


T=mp.matrix([[1,1],[-1,1]])/mp.sqrt(2)
p0=mp.mpf('.5')+D0[0,1]
p=p0+mp.mpf('1e-24')
V,delta=p*(1-p),1-2*p
xi,theta=2*mp.log((1-p)/p),mp.log(p/(1-p))
a=mp.mpf('1e-18')
I1=lambda t:mp.log1p(p*mp.expm1(t))-p*t
I2=lambda t:mp.log1p(4*V*mp.sinh(t/2)**2)
I=I1(a)
b=mp.findroot(lambda t:I2(t)-I,(a/2,a))
h,C,D=mp.mpf('1e-25'),mp.mpf(32),mp.mpf(2)
K=T*mp.diag([1-p,p])*T.T
rho=dens(K)
Dc,Bc,Ac=reference(Href[:6,:6])
physical=[]
physical_matrices=[]
w=mp.zeros(6,1)
for branch,c in [(1,C),(1,C+D),(2,C),(2,C+D)]:
    s=c if branch==1 else c-1
    if branch==1:
        t=mp.findroot(lambda x:I1(x)+delta*(xi-x)*mp.sin(s*h)**2-I,a)
        q=[1-p,1/(1+mp.exp(-theta-t))]
    else:
        t=mp.findroot(lambda x:I2(x)+delta*xi*mp.sin(s*h)**2-I,b)
        q=[1/(1+mp.exp(theta-t)),1/(1+mp.exp(-theta-t))]
    L=T*rot(-s*h)*mp.diag(q)*rot(-s*h).T*T.T
    target=coords(K,L)
    residuals=[]
    for step in range(9):
        out,J=chart(w,True)
        err=out-target
        residuals.append(norm(err))
        if norm(err)<mp.mpf('1e-95'): break
        w-=mp.lu_solve(J,err)
    out,H,Cov,Lactual=chart(w)
    check(f'actual chart residual {branch} {c}',norm(out-target)<mp.mpf('1e-95'))
    tau=dens(Lactual)
    check(f'actual chart entropy {branch} {c}',abs(relative(rho,tau)-I)<mp.mpf('1e-94'))
    check(f'positive preparation bonds {branch} {c}',all(H[i,i+1]>0 for i in range(n-1)))
    check(f'nonproduct physical input {branch} {c}',abs(Cov[0,1])>mp.mpf('.01'))
    check(f'nonproduct physical return {branch} {c}',abs(Lactual[0,1])>mp.mpf('.01'))
    check(f'coherent uncut {branch} {c}',norm(rho*tau-tau*rho)>mp.mpf('1e-30'))
    # Same cut in this preparation AND the one fixed reference.
    Ccut=fun(H[:6,:6],lambda x:1/(1+mp.exp(x)))
    Lcut=Dc[:2,:2]+Ac*(Ccut[1:6,1:6]-Bc)*Ac.T
    rhoc,tauc=dens(Ccut[:2,:2]),dens(Lcut)
    check(f'cut normalization {branch} {c}',abs(tr(rhoc)-1)+abs(tr(tauc)-1)<mp.mpf('1e-100'))
    check(f'actual cut coherence {branch} {c}',norm(rhoc*tauc-tauc*rhoc)>mp.mpf('1e-30'))
    physical_matrices.append((rhoc,tauc))
    physical.append({'branch':branch,'c':fmt(c),'tilt':fmt(t),
                     'W':list(map(fmt,w)),'residual':fmt(norm(out-target)),
                     'newton_residuals':list(map(fmt,residuals)),
                     'null_cut_change':fmt(norm(rhoc-rho)),
                     'return_cut_change':fmt(norm(tauc-tau)),
                     'uncut_commutator':fmt(norm(rho*tau-tau*rho)),
                     'cut_commutator':fmt(norm(rhoc*tauc-tauc*rhoc))})

# A coherent, particle-conserving effect on TWO actual cut physical copies.
# This checks the separate-budget witness directly, with no commuting effect.
def kron(A,B):
    return mp.matrix([[A[i//B.rows,j//B.cols]*B[i%B.rows,j%B.cols]
                       for j in range(A.cols*B.cols)] for i in range(A.rows*B.rows)])

AA=physical_matrices[1][1]  # branch 1, right endpoint
BB=physical_matrices[2][1]  # branch 2, left endpoint
w=mp.mpf('.37')
psi=mp.zeros(16,1)
psi[5],psi[6],psi[9],psi[10]=[1/mp.sqrt(10),2/mp.sqrt(10),-1/mp.sqrt(10),2/mp.sqrt(10)]
E=psi*psi.T
A2,B2=kron(AA,AA),kron(BB,BB)
G2=kron(mean(AA,BB,w),mean(AA,BB,w))
ca,cb,cg=tr(A2*E),tr(B2*E),tr(G2*E)
check('coherent tensor effect is projection',norm(E*E-E)<mp.mpf('1e-100'))
check('coherent effect fails to commute',norm(E*A2-A2*E)>mp.mpf('1e-4'))
check('actual cut tensor witness cost',cg<=ca**(1-w)*cb**w+mp.mpf('1e-100'))
check('actual mean tensor multiplicativity',norm(mean(A2,B2,w)-G2)<mp.mpf('1e-95'))
coherent={'weight':fmt(w),'A_cost':fmt(ca),'B_cost':fmt(cb),'mean_cost':fmt(cg),
          'geometric_cost_bound':fmt(ca**(1-w)*cb**w),
          'effect_commutator':fmt(norm(E*A2-A2*E))}

report={'status':'PASS','checks_passed':len(checks),'pin':PIN,'source':source,
        'algebraic_full_density_checks':algebra,'optimized_pair_examples':examples,
        'actual_finite_prefix_fixture':{'sites':8,'cut_keeps_sites':6,
            't_ref':'.2','s_ref':'.00001','p':fmt(p),'a':fmt(a),'b':fmt(b),
            'h':fmt(h),'entropy':fmt(I),'labels':physical,
            'coherent_two_copy_effect':coherent,
            'scope':'Actual finite-prefix inverse chart and same-reference Petz; not an infinite-chart radius or asymptotic certificate.'},
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(OUT/'author-output.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':report['status'],'checks_passed':len(checks),
                  'outputs':['author-output.json'],'script_sha256':report['script_sha256']}))
