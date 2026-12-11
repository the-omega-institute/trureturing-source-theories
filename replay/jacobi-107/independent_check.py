#!/usr/bin/env python3
"""Independent audit replay. No author imports, builds, network or repository writes."""
from fractions import Fraction as F
from math import comb, factorial, log, log1p, exp, sin, cos, sqrt
from pathlib import Path
import hashlib
import json
import os
import subprocess
import mpmath as mp

OUT = Path(__file__).resolve().parent
REPO = Path(os.environ.get("JACOBI_THEORY_REPO", str(OUT.parents[1])))
PIN = '307658b0a57b45aeb397a3619837766bea533645'
PROOF = OUT / 'proof.txt'
mp.mp.dps = 65
counts = {'exact_rational': 0, 'high_precision': 0, 'asymptotic_numeric': 0, 'source': 0}

def check(ok, kind, label):
    if not ok:
        raise AssertionError(label)
    counts[kind] += 1

def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out

def power(a, n):
    out = [F(1)]
    for _ in range(n):
        out = mul(out, a)
    return out

def spin_diagonal(d, k, M):
    # Homogeneous-polynomial substitution, independently of the swap-sum formula.
    b, a, x = M
    return mul(power([x, b], d-k), power([a, x], k))[d-k]

def rotated(B, A, c, s):
    assert c*c+s*s == 1
    return B*c*c+A*s*s, B*s*s+A*c*c, (B-A)*c*s

def rows(m, masses, M):
    u, B, A, w = masses
    for n0 in range(m+1):
        for n2 in range(m-n0+1):
            l = m-n0-n2
            multiplicity = factorial(m)//(factorial(n0)*factorial(n2)*factorial(l))
            for r in range(l//2+1):
                d = l-2*r
                v = comb(l, r) - (comb(l, r-1) if r else 0)
                for k in range(d+1):
                    yield (n0,n2,l,r,d,k), (multiplicity*v*u**n0*w**n2*(B*A)**r
                                          *spin_diagonal(d,k,M))

receipts = []
for name in ['JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md',
             'JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_I.md',
             'JACOBI_KMS_ACTIVE_LABEL_CUTOFF_CONTINUATION_II.md',
             'JACOBI_KMS_ADAPTIVE_SPIN_SHELLS.md']:
    rel = 'docs/develop/theory/'+name
    data = subprocess.check_output(['git','--no-optional-locks','show',PIN+':'+rel],
             cwd=REPO, env=os.environ|{'GIT_NO_LAZY_FETCH':'1','GIT_OPTIONAL_LOCKS':'0'})
    check(bool(data), 'source', name)
    receipts.append({'commit':PIN,'path':rel,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
proof_bytes = PROOF.read_bytes()
check(hashlib.sha256(proof_bytes).hexdigest() == '5e758bb0768adc276271f530feba0b6f59e391b0c467ed2674a9362789b1cccb',
      'source', 'completed sibling proof identity')
receipts.append({'path':str(PROOF),'bytes':len(proof_bytes),'sha256':hashlib.sha256(proof_bytes).hexdigest()})

p = F(2,5)
V, beta, alpha = p*(1-p), (1-p)**2, p*p
P = (V,beta,alpha,V)
e1,e2 = F(6,5),F(11,10)
z1 = 1-p+p*e1
z2 = V/e2+beta+alpha+V*e2
states = [P,(V/z1,beta/z1,alpha*e1/z1,V*e1/z1),
          (V/e2/z2,beta/z2,alpha/z2,V*e2/z2)]
rotations = [(F(1),F(0)),(F(4,5),F(3,5)),(F(12,13),F(-5,13))]

# Exact character/total-occupation polynomial identity, full Fock marginals.
for masses in states:
    u,B,A,w = masses
    check(u+B+A+w == 1 and B*A == u*w, 'exact_rational', 'physical Fock masses')
    for c,s in rotations:
        M = rotated(B,A,c,s)
        b0,a0,x0 = M
        for l in range(9):
            coefficients = [F(0)]*(l+1)
            for r in range(l//2+1):
                d = l-2*r
                v = comb(l,r)-(comb(l,r-1) if r else 0)
                for k in range(d+1):
                    coefficients[r+k] += v*(B*A)**r*spin_diagonal(d,k,M)
            expected = power([b0,a0],l)
            check(coefficients == expected, 'exact_rational', 'Schur character occupation polynomial')
        for m in range(1,7):
            marginal = {}
            for y,py in rows(m,masses,M):
                n0,n2,l,r,d,k = y
                key = (n0,r+d-k,r+k,n2)
                marginal[key] = marginal.get(key,F(0))+py
            check(sum(marginal.values()) == 1, 'exact_rational', 'full PVM normalization')
            for ns,prob in marginal.items():
                expected = F(factorial(m))
                for n,mass in zip(ns,(u,b0,a0,w)):
                    expected *= mass**n/factorial(n)
                check(prob == expected, 'exact_rational', 'rotated full multinomial')

# Conditional thermal-spin moments, checked directly from the polynomial diagonal.
for d in range(13):
    thermal = [beta**(d-k)*alpha**k for k in range(d+1)]
    tr = sum(thermal)
    mu0 = sum(k*t for k,t in enumerate(thermal))/tr
    second0 = sum(k*k*t for k,t in enumerate(thermal))/tr
    for c,s in rotations:
        weights = [spin_diagonal(d,k,rotated(beta,alpha,c,s)) for k in range(d+1)]
        check(sum(weights) == tr, 'exact_rational', 'axis-invariant Schur marginal')
        mu = sum(k*t for k,t in enumerate(weights))/tr
        var = sum((k-mu)**2*t for k,t in enumerate(weights))/tr
        jx2 = (F(d,2)+d*mu0-second0)/2
        check(mu == d*s*s+(c*c-s*s)*mu0, 'exact_rational', 'conditional rotated mean')
        check(var == (c*c-s*s)**2*(second0-mu0**2)+4*c*c*s*s*jx2,
              'exact_rational', 'conditional rotated variance')

# Full probability ratio: scalars, determinants and multiplicities cannot disappear incorrectly.
MP = rotated(beta,alpha,*rotations[1])
Q = states[1]
MQ = rotated(Q[1],Q[2],*rotations[2])
ps = dict(rows(6,P,MP))
qs = dict(rows(6,Q,MQ))
for y,py in ps.items():
    n0,n2,l,r,d,k = y
    ns = (n0,r+d-k,r+k,n2)
    baseline = F(1)
    for n,pv,qv in zip(ns,P,Q):
        baseline *= (pv/qv)**n
    cp = spin_diagonal(d,k,MP)/(beta**(d-k)*alpha**k)
    cq = spin_diagonal(d,k,MQ)/(Q[1]**(d-k)*Q[2]**k)
    check(py/qs[y] == baseline*cp/cq, 'exact_rational', 'unconditioned likelihood baseline')

# Exact finite simultaneous change of measure, independently retaining two whole powers.
qs2 = dict(rows(6,states[2],rotated(states[2][1],states[2][2],*rotations[0])))
for t1,t2 in [(F(9,10),F(11,10)),(F(5,4),F(6,5)),(F(2),F(3))]:
    accept = [y for y,py in ps.items() if py >= t1*qs[y] and py >= t2*qs2[y]]
    for threshold,qdist in [(t1,qs),(t2,qs2)]:
        cost = sum(qdist[y] for y in accept)
        check(cost <= 1/threshold, 'exact_rational', 'separate exact finite cost')

def phi(A,z):
    A,z = mp.mpf(A),mp.mpf(z)
    if A == 0 or z == 0:
        return mp.mpf(0)
    # Parameterize by t=x/A; use the quadratic for 1-t to avoid root subtraction.
    v = 2*A/(2*A+z+mp.sqrt(z*z+4*A*z))
    return A*(1-v-mp.log(v))

def loss(g,q,s):
    return g*(s*s-q*q)-(1-mp.exp(-g))*(s-q)**2+phi(q*q,4*mp.sinh(g/2)**2*(s-q)**2)

def logspin(d,k,B,A,angle):
    # Stable log recurrence for positive summands, no author numerical code.
    B,A,angle = float(B),float(A),float(angle)
    b0 = B*cos(angle)**2+A*sin(angle)**2
    a0 = B*sin(angle)**2+A*cos(angle)**2
    x0 = (B-A)*sin(angle)*cos(angle)
    z = x0*x0/(b0*a0)
    logS = term = 0.0
    if z:
        for i in range(min(k,d-k)):
            term += log(d-k-i)+log(k-i)-2*log(i+1)+log(z)
            hi,lo = max(logS,term),min(logS,term)
            logS = hi+log1p(exp(lo-hi))
    return (d-k)*log(b0)+k*log(a0)+logS

for g in map(mp.mpf,['0.2','0.8','1.4']):
    for q in map(mp.mpf,['-2','-0.1','0','0.7','3']):
        check(abs(phi(q*q,4*mp.sinh(g/2)**2*q*q)-(g+1-mp.exp(-g))*q*q)<mp.mpf('1e-58'),
              'high_precision', 'ordered numerator +xi q^2, beta^d zero')

saddle = []
for q in [0.0,-0.25,1.25]:
    for g in [0.3,0.8,1.3]:
        for w in [0.0,1e-6,0.1,1.0,3.0]:
            limit = float(-(1-mp.exp(-g))*w*w+phi(q*q,4*mp.sinh(g/2)**2*w*w))
            errors = []
            for d in [10000,1000000,100000000]:
                h = d**(-0.25)
                T = sqrt(d)
                k = round(q*q*T)
                value = (logspin(d,k,1,exp(-g),w*h)+g*k)/T
                errors.append(abs(value-limit))
            check(errors[-1]<0.015, 'asymptotic_numeric', 'saddle including near/exact alignment')
            saddle.append({'q':q,'g':g,'w':w,'errors':errors})

p = mp.mpf('0.4')
V,beta,alpha = p*(1-p),(1-p)**2,p*p
delta,xi = beta-alpha,mp.log(beta/alpha)
a = mp.mpf('0.02')
I1 = lambda t: mp.log(1-p+p*mp.exp(t))-p*t
I2 = lambda t: mp.log(1+2*V*(mp.cosh(t)-1))
I = I1(a)
b = mp.findroot(lambda t:I2(t)-I,(a/2,a))
gaps = [xi-a,xi]

# Exact root/entropy and scalar-log signs, using complete four Fock masses.
root_checks = []
for h in map(mp.mpf,['0.001','0.0003','0.0001']):
    for j in [1,2]:
        for s in map(mp.mpf,['2','3','4']):
            t0 = a if j == 1 else b
            ent = I1 if j == 1 else I2
            gap = lambda t:xi-t if j == 1 else xi
            t = mp.findroot(lambda t:ent(t)+delta*gap(t)*mp.sin(s*h)**2-I,(t0*mp.mpf('.9'),t0))
            z = mp.exp(I1(t)+p*t) if j == 1 else mp.exp(I2(t))
            Q = (V/z,beta/z,alpha*mp.exp(t)/z,V*mp.exp(t)/z) if j == 1 else (V*mp.exp(-t)/z,beta/z,alpha/z,V*mp.exp(t)/z)
            eig_entropy = sum(pv*mp.log(pv/qv) for pv,qv in zip((V,beta,alpha,V),Q))
            check(abs(eig_entropy-ent(t))<mp.mpf('1e-58'),'high_precision','all-sector aligned entropy')
            check(abs(eig_entropy+delta*gap(t)*mp.sin(s*h)**2-I)<mp.mpf('1e-58'),
                  'high_precision','exact true entropy root')
            for q in map(mp.mpf,['-0.07','0','3']):
                shift = delta*mp.sin(q*h)**2
                Pq = (V,beta-shift,alpha+shift,V)
                baseline = sum(pv*mp.log(base/qv) for pv,base,qv in zip(Pq,(V,beta,alpha,V),Q))
                expected = ent(t)-delta*(xi-gap(t))*mp.sin(q*h)**2
                check(abs(baseline-expected)<mp.mpf('1e-58'),'high_precision','rotated baseline scalar log sign')
            root_checks.append({'branch':j,'h':str(h),'s':str(s),'root':str(t)})

# Independently retain a nonzero Gaussian count fluctuation in a large-row exact score.
full_score_errors = []
for m in [10**10,10**12,10**14]:
    lam,q = mp.mpf('0.3'),mp.mpf('-0.4')
    h = mp.sqrt(lam/mp.sqrt(m))
    shift = delta*mp.sin(q*h)**2
    Pq = [V,beta-shift,alpha+shift,V]
    offsets = [mp.mpf('.05'),mp.mpf('.15'),mp.mpf('-.1')]
    ns = [int(mp.nint(m*Pq[i]+mp.sqrt(m)*offsets[i])) for i in range(3)]
    ns.append(m-sum(ns))
    k = int(mp.nint(m*delta*h*h*q*q+mp.sqrt(m*delta*h*h)/2))
    d = ns[1]-ns[2]+2*k
    r = ns[2]-k
    fp = logspin(d,k,beta,alpha,q*h)
    maxerr = 0
    for j in [1,2]:
        ent = I1 if j==1 else I2
        t0 = a if j==1 else b
        fstar = [mp.log(v/z) for v,z in zip((V,beta,alpha,V),
                  (V/mp.exp(I1(a)+p*a),beta/mp.exp(I1(a)+p*a),alpha*mp.exp(a)/mp.exp(I1(a)+p*a),V*mp.exp(a)/mp.exp(I1(a)+p*a)) if j==1 else
                  (V*mp.exp(-b)/mp.exp(I2(b)),beta/mp.exp(I2(b)),alpha/mp.exp(I2(b)),V*mp.exp(b)/mp.exp(I2(b))))]
        W = sum((ns[i]-m*Pq[i])*fstar[i] for i in range(4))/mp.sqrt(m)
        for s in map(mp.mpf,['2','3','4']):
            gap = lambda t:xi-t if j==1 else xi
            t = mp.findroot(lambda t:ent(t)+delta*gap(t)*mp.sin(s*h)**2-I,(t0*mp.mpf('.8'),t0))
            z = mp.exp(I1(t)+p*t) if j==1 else mp.exp(I2(t))
            Q = (V/z,beta/z,alpha*mp.exp(t)/z,V*mp.exp(t)/z) if j==1 else (V*mp.exp(-t)/z,beta/z,alpha/z,V*mp.exp(t)/z)
            fq = logspin(d,k,Q[1],Q[2],(s-q)*h)
            L = ns[0]*mp.log(V/Q[0])+ns[3]*mp.log(V/Q[3])+r*mp.log(alpha*beta/(Q[1]*Q[2]))+fp-fq
            err = abs((L-m*I)/mp.sqrt(m)-W+delta*lam*loss(gaps[j-1],q,s))
            maxerr = max(maxerr,float(err))
    full_score_errors.append({'m':m,'max_error':maxerr})
check(full_score_errors[-1]['max_error'] < full_score_errors[0]['max_error']/10,
      'asymptotic_numeric','complete critical score with retained fluctuation converges')

# Small negative axis, analytic uniform estimate plus an independent Gaussian integral.
q = mp.mpf('-.05')
C,D = mp.mpf('5'),mp.mpf('.75')
H0,Hq = [],[]
for j,g in enumerate(gaps):
    smin,smax = C-j,C+D-j
    check(2*(g-1+mp.exp(-g))*smin+2*(1-mp.exp(-g))*q > 0,
          'high_precision','uniform endpoint derivative lower bound')
    H0.append(loss(g,0,smax)); Hq.append(loss(g,q,smax))
    check(Hq[-1]<H0[-1],'high_precision','strict branch supremum gain')
    for s in [smin,(smin+smax)/2,smax]:
        for eps in map(mp.mpf,['.001','.0001','.00001']):
            derivative = (loss(g,-eps,s)-loss(g,0,s))/(-eps)
            target = 2*(1-mp.exp(-g))*s
            check(abs(derivative-target)<mp.mpf('.2'),'high_precision','negative-axis first derivative sign')

sigma1,sigma2 = a*mp.sqrt(V),b*mp.sqrt(2*V)
normal = lambda z:mp.erfc(-z/mp.sqrt(2))/2
density = lambda z:mp.exp(-z*z/2)/mp.sqrt(2*mp.pi)
def gamma(y1,y2):
    u,v = y1/sigma1,y2/sigma2
    # Integrate the disjoint event Z1>y1, Z2<=y2; correlation is 1/sqrt(2).
    return normal(u)+mp.quad(lambda t:density(t)*normal(mp.sqrt(2)*v-t),[u,max(u,mp.mpf(0)),mp.inf])
x1,x2 = -mp.mpf('.2')*sigma1,-mp.mpf('.1')*sigma2
lam = mp.mpf('.003')
risk0 = gamma(x1+lam*delta*H0[0],x2+lam*delta*H0[1])
riskq = gamma(x1+lam*delta*Hq[0],x2+lam*delta*Hq[1])
check(riskq<risk0,'high_precision','strict Gaussian rejection gain')

result = {'status':'passed','counts':counts,'total_checks':sum(counts.values()),
          'sources':receipts,'method':'Independent polynomial substitution and exact character identity; no author imports.',
          'saddle_samples':saddle,'complete_score_errors':full_score_errors,
          'gaussian_fixture':{'H0':list(map(str,H0)),'Hq':list(map(str,Hq)),
                              'risk0':str(risk0),'riskq':str(riskq),'gap':str(risk0-riskq)},
          'limitations':'Exact finite algebra plus rounded high-precision/numerical checks. Uniform asymptotics and physical chart are audited analytically, not certified by numerical samples.'}
temp = OUT/'independent-verification.json.tmp'
temp.write_text(json.dumps(result,indent=2)+'\n')
os.replace(temp,OUT/'independent-verification.json')
print(json.dumps({'status':result['status'],'counts':counts,'total_checks':result['total_checks'],
                  'complete_score_errors':full_score_errors,'gaussian_fixture':result['gaussian_fixture']},indent=2))
