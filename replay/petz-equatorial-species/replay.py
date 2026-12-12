#!/usr/bin/env python3
"""Exact algebra/physical fixture plus labeled high-precision checks; no writes."""
import json
import math
import random
import sys
import sympy as s
import mpmath as mp

assert sys.version_info >= (3, 12), sys.version
mp.mp.dps = 90
I = s.I
F = s.Rational
checks = {"exact": 0, "high_precision": 0}

def exact(ok, label):
    assert bool(ok), label
    checks["exact"] += 1

def zm(M, label):
    exact(all(s.simplify(x) == 0 for x in M), label)

def near(a, b, label, tol=mp.mpf("1e-70")):
    assert abs(a-b) < tol, (label, mp.nstr(a-b, 20))
    checks["high_precision"] += 1

def le(a, b, label):
    assert a <= b + mp.mpf("1e-65"), (label, mp.nstr(a-b, 20))
    checks["high_precision"] += 1

def eqstate(w):
    return s.Matrix([[1, w], [s.conjugate(w), 1]]) / 2

def root2(B):
    return (B + s.sqrt(B.det()) * s.eye(2)) / s.sqrt(s.trace(B) + 2*s.sqrt(B.det()))

def asmp(M):
    return mp.matrix([[mp.mpc(str(s.N(s.re(x), 95)), str(s.N(s.im(x), 95)))
                       for x in list(M.row(i))] for i in range(M.rows)])

def rootmp(B):
    vals, U = mp.eighe(B)
    assert min(vals) > -mp.mpf("1e-80")
    return U * mp.diag([mp.sqrt(max(x, 0)) for x in vals]) * U.H

def tr(M):
    return sum(M[i, i] for i in range(M.rows))

def entropy(A, B):
    av, au = mp.eighe(A)
    bv, bu = mp.eighe(B)
    assert min(bv) > 0
    logB = bu * mp.diag([mp.log(x) for x in bv]) * bu.H
    return mp.re(sum(x*mp.log(x) for x in av if x > mp.mpf("1e-80")) - tr(A*logB))

def norm1(H):
    vals, _ = mp.eighe(H)
    return sum(abs(x) for x in vals)

def A_mp(a):
    return mp.matrix([[1, a], [mp.conj(a), 1]])/2

def v_mp(a, b, lo, hi):
    B = A_mp(b)
    G = rootmp(B)
    return norm1(A_mp(a) - G*mp.diag([lo, hi])*G)

def vf(a, b, lo, hi):
    alpha, beta = 1-lo, hi-1
    c, z, k = alpha-beta, (alpha+beta)/2, alpha*beta
    d = a-b
    rad = z*z + abs(d)**2 + c*mp.re(d*mp.conj(b)) - k*abs(b)**2
    assert rad >= -mp.mpf("1e-75")
    return max(abs(c)/2, mp.sqrt(max(rad, 0)))

def tensor(A, B):
    return s.kronecker_product(A, B)

# Exact polynomial identity and the Jensen quadratic defect.
alpha, beta, dx, dy, bx, by = s.symbols("alpha beta dx dy bx by", real=True)
c, z, k = alpha-beta, (alpha+beta)/2, alpha*beta
f = z*z+dx*dx+dy*dy+c*(dx*bx+dy*by)-k*(bx*bx+by*by)
vector = (dx+c*bx/2)**2+(dy+c*by/2)**2+z*z*(1-bx*bx-by*by)
exact(s.expand(f-vector) == 0, "actual residual polynomial")
t, b1x, b1y, b2x, b2y = s.symbols("t b1x b1y b2x b2y", real=True)
fb = lambda x, y: f.subs({bx: x, by: y}, simultaneous=True)
defect = fb(t*b1x+(1-t)*b2x, t*b1y+(1-t)*b2y) - t*fb(b1x,b1y) - (1-t)*fb(b2x,b2y)
exact(s.expand(defect-k*t*(1-t)*((b1x-b2x)**2+(b1y-b2y)**2)) == 0,
      "signed concavity Jensen defect")

# Exact rational physical fixture. Retained-first order; one kept head label.
G = s.Matrix([[2, 1], [1, 3]])
Q = G*G/15
L = s.diag(F(1,2), F(5,4))
P = G*L*G/15
theta = F(1,10)
Ah, Bh = P-theta*s.eye(2)/2, Q-theta*s.eye(2)/2
exact(Ah.det() == F(79,3600), "head source positive determinant")
exact(Bh.det() == F(229,3600), "head reference positive determinant")
exact(Ah[0,0] > 0 and Bh[0,0] > 0, "head positive pivots")
exact(s.trace(P) == 1 and s.trace(Q) == 1, "retained traces")
zm(G*G/15-Q, "known positive square root of Q")
zm((s.sqrt(15)*G.inv())*P*(s.sqrt(15)*G.inv())-L, "actual retained L")
exact(P*Q != Q*P, "actual retained marginals do not commute")

Ha = s.Matrix([[4, 2-I], [2+I, 4]])
Hb = s.Matrix([[3, 1+I], [1-I, 3]])
Abase, Bbase = Ha*Ha/42, Hb*Hb/22
a, b = 2*Abase[0,1], 2*Bbase[0,1]
zm(Abase-eqstate(a), "equatorial source")
zm(Bbase-eqstate(b), "equatorial reference")
exact(Abase*Bbase != Bbase*Abase, "base pair noncommuting")
exact(Ha.det() > 0 and Hb.det() > 0, "faithful base pair")

J = s.ones(4)
Htau = s.eye(4)+J
tau = Htau*Htau/28
V = s.diag(1, I, -1, -I)
W = s.diag(s.eye(4), V)
exact(s.trace(tau) == 1 and s.trace(tau*V) == 0, "balanced coherent tail")
exact(tau*V != V*tau, "spectral measurement does not reduce spectator")
zm(Htau*Htau/28-tau, "known spectator positive root")
Ut = W*tensor(Abase,tau)*W.H
St = W*tensor(Bbase,tau)*W.H
Stroot = W*tensor(Hb/s.sqrt(22),Htau/s.sqrt(28))*W.H
zm(Stroot*Stroot-St, "exact original coherent reference square root")
Ytail = Stroot*tensor(L,s.eye(4))*Stroot
zm(Ytail-W*tensor((Hb/s.sqrt(22))*L*(Hb/s.sqrt(22)),tau)*W.H,
   "controlled unitary commutes with actual likelihood")

def embed(head, tail):
    M = s.zeros(10)
    for r in range(2):
        for u in range(2):
            M[5*r,5*u] = head[r,u]
            for j in range(4):
                for ell in range(4):
                    M[5*r+1+j,5*u+1+ell] = theta*tail[4*r+j,4*u+ell]
    return M

rho, sigma = embed(Ah,Ut), embed(Bh,St)
partial = lambda X,n: s.Matrix(2,2,lambda i,j:sum(X[n*i+ell,n*j+ell] for ell in range(n)))
zm(partial(rho,5)-P, "original source marginal")
zm(partial(sigma,5)-Q, "original reference marginal")
exact(s.simplify(s.trace(rho)-1) == 0 and s.simplify(s.trace(sigma)-1) == 0, "original joint traces")

# One actual environment CPTP map: head kept; merge phase labels {1,i}, {-1,-i}.
groups = [0,0,1,1]
Ks = []
Khead = s.zeros(3,5)
Khead[0,0] = 1
Ks.append(Khead)
for j, group in enumerate(groups):
    K = s.zeros(3,5)
    K[1+group,1+j] = 1
    Ks.append(K)
zm(sum((K.H*K for K in Ks),s.zeros(5))-s.eye(5), "one environment CPTP encoder")
channel = lambda X: sum((tensor(s.eye(2),K)*X*tensor(s.eye(2),K).H for K in Ks),s.zeros(6))
rhoT, sigmaT = channel(rho), channel(sigma)
zm(partial(rhoT,3)-P, "compressed source marginal")
zm(partial(sigmaT,3)-Q, "compressed reference marginal")

sigrootT = s.zeros(6)
Yout = s.zeros(6)
for j in range(3):
    inds = [j,3+j]
    block = sigmaT.extract(inds,inds)
    Rb = root2(block)
    zm(Rb*Rb-block, "recomputed output root %d" % j)
    Yb = Rb*L*Rb
    for q in range(2):
        for r in range(2):
            sigrootT[inds[q],inds[r]] = Rb[q,r]
            Yout[inds[q],inds[r]] = Yb[q,r]
zm(sigrootT*tensor(L,s.eye(3))*sigrootT-Yout, "genuine compressed ordinary return")
exact(s.simplify(s.trace(Yout)-1) == 0, "actual output return normalized")

# High precision full physical checks, independently diagonalizing the full matrices.
rm, sm, rt, st = map(asmp,[rho,sigma,rhoT,sigmaT])
Lm, Pm, Qm = map(asmp,[L,P,Q])
Gin = rootmp(sm)
Yin = Gin*asmp(tensor(L,s.eye(5)))*Gin
Gout = rootmp(st)
YT = Gout*asmp(tensor(L,s.eye(3)))*Gout
near(norm1(YT-asmp(Yout)),0,"exact versus recomputed full return")
near(mp.re(tr(Yin)),1,"input return trace")
near(mp.re(tr(YT)),1,"output return trace")
Dh = entropy(asmp(Ah),asmp(Bh))
Dbase = entropy(asmp(Abase),asmp(Bbase))
Delta0 = Dh-entropy(Pm,Qm)
Delta = entropy(rm,sm)-entropy(Pm,Qm)
DeltaT = entropy(rt,st)-entropy(Pm,Qm)
near(Delta,Delta0+mp.mpf("0.1")*Dbase,"actual erased entropy cancellation")
assert Delta0 > 0 and DeltaT > 0
checks["high_precision"] += 2
le(DeltaT,Delta,"actual output DPI")
eh = norm1(asmp(Ah)-rootmp(asmp(Bh))*Lm*rootmp(asmp(Bh)))
am = mp.mpc(str(s.N(s.re(a),95)),str(s.N(s.im(a),95)))
bm = mp.mpc(str(s.N(s.re(b),95)),str(s.N(s.im(b),95)))
ein = norm1(rm-Yin)
eout = norm1(rt-YT)
near(ein,eh+mp.mpf("0.1")*vf(am,bm,mp.mpf(".5"),mp.mpf("1.25")),"original scalar residual")
near(eout,eh+mp.mpf("0.1")*vf(am/mp.sqrt(2),bm/mp.sqrt(2),mp.mpf(".5"),mp.mpf("1.25")),"compressed scalar residual")
le(ein-eout,mp.mpf("0.05")*abs(am-bm),"actual phase-variance residual bound")
le(ein*ein/Delta,6,"fixture is below six")

# Separately verify the constant branch with exact rational vector lengths.
lo0, hi0 = F(9,10), F(5)
c0 = 2-lo0-hi0
m0, z0 = (lo0+hi0)/2, (hi0-lo0)/2
floor_sq = (1-m0)**2
for aa,bb in [(F(1),F(3,5)),(F(99,100),F(7,10))]:
    vector_sq = (aa-m0*bb)**2+z0*z0*(1-bb*bb)
    exact(vector_sq < floor_sq, "strict constant-branch fixture")

# High precision all-formula/concavity/phase tests; finite diagnostics only.
rng = random.Random(20261212)
branch_counts = {"constant":0,"indefinite":0}
for case in range(120):
    lo = mp.mpf(rng.randint(0,99))/100
    hi = 1+mp.mpf(rng.randint(1,500))/100
    pairs=[]
    for j in range(9):
        aa = mp.mpc(rng.randint(-65,65),rng.randint(-65,65))/100
        bb = mp.mpc(rng.randint(-65,65),rng.randint(-65,65))/100
        pairs.append((aa,bb))
        near(v_mp(aa,bb,lo,hi),vf(aa,bb,lo,hi),"actual generic qubit formula")
        coeff=abs(2-lo-hi)/2
        if abs(vf(aa,bb,lo,hi)-coeff) < mp.mpf("1e-70"):
            branch_counts["constant"]+=1
        else:
            branch_counts["indefinite"]+=1
        rr=mp.mpf(rng.randint(0,100))/100
        le(vf(aa,bb,lo,hi)-vf(rr*aa,rr*bb,lo,hi),(1-rr*rr)*abs(aa-bb),"phase signed bound")
    C=abs(2-lo-hi)/2
    active=[p for p in pairs if vf(*p,lo,hi)>C+mp.mpf("1e-60")]
    if active:
        aa=sum(x[0] for x in active)/len(active)
        bb=sum(x[1] for x in active)/len(active)
        loss=sum(vf(*x,lo,hi) for x in active)/len(active)-vf(aa,bb,lo,hi)
        charge=sum(abs(x[0]-x[1]-(aa-bb)) for x in active)/len(active)
        le(loss,charge,"signed coherent grouping lemma")

# Reference boundary, tiny likelihood gap, and zero difference remain regular.
for lo,hi in [(mp.mpf(".5"),mp.mpf("1.25")),(mp.mpf("1e-40"),mp.mpf("1e30")),
              (1-mp.mpf("1e-40"),1+mp.mpf("1e-40")),(mp.mpf(1),mp.mpf(1))]:
    for bm0 in [mp.mpc("0.7","0.2"),mp.mpc(1-mp.mpf("1e-40"),0)]:
        for aa in [bm0,bm0*(1-mp.mpf("1e-30")),mp.mpc("0.2","0.1")]:
            for rr in [mp.mpf(0),mp.mpf(".5"),1-mp.mpf("1e-20")]:
                # Scale tolerance only for diagnostics with huge likelihood.
                left=vf(aa,bm0,lo,hi)-vf(rr*aa,rr*bm0,lo,hi)
                le(left,(1-rr*rr)*abs(aa-bm0)+mp.mpf("1e-45"),"boundary phase bound")

# Variable species, balanced opposite-phase flags: test the actual partition.
tail=[]
for j in range(40):
    aa=mp.mpc(rng.randint(-60,60),rng.randint(-60,60))/100
    bb=mp.mpc(rng.randint(-60,60),rng.randint(-60,60))/100
    for phase in [1,-1]:
        tail.append((aa*phase,bb*phase,mp.mpf(".1")/80))
charge=sum(p*entropy(A_mp(aa),A_mp(bb)) for aa,bb,p in tail)
Dt=Delta0+charge
orig=eh+sum(p*vf(aa,bb,mp.mpf(".5"),mp.mpf("1.25")) for aa,bb,p in tail)
partition_results=[]
for accuracy in [mp.mpf(".7"),mp.mpf(8)]:
    RR,eps=8/accuracy,accuracy/2
    scale=mp.sqrt(Dt)
    step=eps*scale/mp.sqrt(2)
    grouped={}
    C=mp.mpf(".125")
    for aa,bb,p in tail:
        dd=aa-bb
        if vf(aa,bb,mp.mpf(".5"),mp.mpf("1.25")) <= C+mp.mpf("1e-70"):
            key=("constant",)
        elif abs(dd)>RR*scale:
            key=("outlier",)
        else:
            key=("grid",int(mp.floor((mp.re(dd)+RR*scale)/step)),int(mp.floor((mp.im(dd)+RR*scale)/step)))
        grouped.setdefault(key,[]).append((aa,bb,p))
    result=eh
    newD=Dh-entropy(Pm,Qm)
    for members in grouped.values():
        pp=sum(x[2] for x in members)
        aa=sum(x[0]*x[2] for x in members)/pp
        bb=sum(x[1]*x[2] for x in members)/pp
        result+=pp*vf(aa,bb,mp.mpf(".5"),mp.mpf("1.25"))
        newD+=pp*entropy(A_mp(aa),A_mp(bb))
    le(orig-result,accuracy*scale,"full actual uniform partition bound")
    le(newD,Dt,"full partition true entropy DPI")
    cap=2+(int(mp.ceil(32*mp.sqrt(2)/(accuracy**2)))+1)**2
    assert len(grouped)<=cap
    checks["high_precision"]+=1
    partition_results.append({"accuracy":str(accuracy),"tail_flags":len(grouped),"cap":cap,
        "signed_residual_loss":mp.nstr(orig-result,24),"budget":mp.nstr(accuracy*scale,24),
        "original_gap":mp.nstr(Dt,24),"compressed_gap":mp.nstr(newD,24),
        "has_outlier":("outlier",) in grouped})

print(json.dumps({
    "status":"PASS",
    "python":sys.version.split()[0],"sympy":s.__version__,"mpmath":mp.__version__,
    "precision_decimal_digits":mp.mp.dps,
    "checks":checks,
    "exact_fixture":{
        "P":str(P),"Q":str(Q),"L":str(L),
        "head_determinants":["79/3600","229/3600"],
        "source_coherence":str(a),"reference_coherence":str(b),
        "spectator_does_not_commute_with_measured_unitary":True,
        "retained_and_base_pairs_noncommuting":True,
        "environment_dimensions":[5,3]},
    "high_precision_fixture":{
        "original_gap":mp.nstr(Delta,35),"compressed_gap":mp.nstr(DeltaT,35),
        "erased_gap":mp.nstr(Delta0,35),"tail_entropy":mp.nstr(Dbase,35),
        "original_residual":mp.nstr(ein,35),"compressed_residual":mp.nstr(eout,35),
        "original_score":mp.nstr(ein*ein/Delta,35),"compressed_score":mp.nstr(eout*eout/DeltaT,35),
        "above_six_seed":False},
    "generic_branch_counts":branch_counts,
    "partition_checks":partition_results,
    "limitations":["Finite replay is not a proof of universal quantifiers.",
        "High-precision inequalities are diagnostic, not outward interval certificates.",
        "No arbitrary-head cap or bidirectional experiment theorem is claimed.",
        "No Lean/kernel verification or independent audit was performed."]
},indent=2,sort_keys=True))
