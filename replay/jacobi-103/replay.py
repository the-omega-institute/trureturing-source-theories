#!/usr/bin/env python3
"""One exact rational/symbolic replay. No floating-point acceptance tests."""
from pathlib import Path
import hashlib
import itertools
import json
import sys
import sympy as s

OUT = Path(__file__).resolve().parent
Q = s.Rational
checks = []


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)


def zero(M):
    return all(s.cancel(x) == 0 for x in M)


def pd(M):
    # Exact LDL criterion; all callers use rational symmetric matrices.
    if M != M.T:
        return False
    _, d = M.LDLdecomposition(hermitian=False)
    return all(d[i, i] > 0 for i in range(M.rows))


def dens(K):
    d = K.det()
    return s.diag((s.eye(2) - K).det(), K - d*s.eye(2), d)


# 1. Symbolic whole-interval endpoint problem. These identities use
# abstract positive slopes; physical slopes are specified in proof.txt.
A, A2, B, D = s.symbols('A A2 B D', positive=True)
yA = (A*D-B)/(A+B)
yB = (A2*(D-1)-B)/(A2+B)
LA = A*B*(D+1)/(A+B)
LB = A2*B*D/(A2+B)
Dc = A*(A2+B)/(B*(A2-A))
check('intersection A height', s.cancel(B*(1+yA)-LA) == 0)
check('intersection A balance', s.cancel(A*(D-yA)-LA) == 0)
check('intersection B height', s.cancel(B*(1+yB)-LB) == 0)
check('intersection B balance', s.cancel(A2*(D-1-yB)-LB) == 0)
check('switch factorization', s.cancel(
    (LA-LB) - B**2*(A2-A)*(Dc-D)/((A+B)*(A2+B))) == 0)
check('two-node normalization D=0', s.cancel(LA.subs(D,0)-A*B/(A+B)) == 0)
check('two-node minimizing axis D=0', s.cancel(yA.subs(D,0)+B/(A+B)) == 0)

# Exact minimax certificates: the active pair gives a lower bound by
# positive convex weights, and the selected y attains that bound.
# A2>A and B>0; these rational slopes test both sides and exact equality.
aa, aa2, bb = Q(4), Q(6), Q(2)
dc = Dc.subs({A:aa,A2:aa2,B:bb})
for width in [Q(0), Q(1), dc, Q(10)]:
    ya, yb = [v.subs({A:aa,A2:aa2,B:bb,D:width}) for v in [yA,yB]]
    yy = max(ya,yb)
    lines = [bb*(1+yy), aa*(width-yy), aa2*(width-1-yy)]
    opt = max(
        LA.subs({A:aa,A2:aa2,B:bb,D:width}),
        LB.subs({A:aa,A2:aa2,B:bb,D:width}))
    check('endpoint attainment width='+str(width), max(lines) == opt)
    check('axis lies between extreme endpoints width='+str(width), -1 <= yy <= width)
    active = aa if ya >= yb else aa2
    intercept = width if ya >= yb else width-1
    # weights active/(active+B), B/(active+B) cancel the y slopes.
    lower = active/(active+bb)*bb*(1+s.Symbol('y')) + bb/(active+bb)*active*(intercept-s.Symbol('y'))
    check('global two-line lower certificate width='+str(width), s.cancel(lower-opt)==0)
check('three leading labels bind at critical width',
      s.cancel(yA.subs({A:aa,A2:aa2,B:bb,D:dc})-yB.subs({A:aa,A2:aa2,B:bb,D:dc})) == 0)

# 2. Genuine finite two-site connected Jacobi reference, beta=1.
# Its covariance D0 has H0=log((I-D0) D0^-1)=[[0,t],[t,0]],
# t=log((1/2+r)/(1/2-r))>0. g(D0)=g0 I exactly.
r = Q(200,40001)
g0 = Q(39999,80002)
D0 = s.Matrix([[Q(1,2),-r],[-r,Q(1,2)]])
check('reference rational square root identity', g0*g0 == Q(1,4)-r*r)
reference = dens(D0)
root_ref = s.diag(g0,D0,g0)
check('full Fock reference square root', root_ref*root_ref == reference)
check('reference trace one', s.trace(reference)==1)

C1 = s.Matrix([[Q(1,2)+Q(1,1300),-Q(1,250)],[-Q(1,250),Q(1,2)+Q(1,1000)]])
C2 = s.Matrix([[Q(1,2)-Q(1,1400),-Q(1,240)],[-Q(1,240),Q(1,2)-Q(1,900)]])
nulls, returns = [], []
for j, C in enumerate([C1,C2],1):
    check(f'input symbol {j} faithful', pd(C) and pd(s.eye(2)-C))
    check(f'input physical hopping correlation {j}', C[0,1] != 0)
    # Every real 2x2 C has H=log((I-C)C^-1), a two-site Jacobi H.
    # logit is strictly increasing, so C12<0 implies H12>0.
    check(f'positive input Gibbs hopping sign {j}', C[0,1] < 0)
    pop = C[1,1]
    retained_lift = s.diag(1-pop,1-pop,pop,pop)
    tau = 2*root_ref*retained_lift*root_ref
    # Actual covariance formula with E=e2, B0=1/2.
    R = D0+s.diag(0,4*g0*g0*(pop-Q(1,2)))
    check(f'ordinary Petz sandwich equals full Fock covariance {j}', zero(tau-dens(R)))
    check(f'actual return trace one {j}', s.trace(tau)==1)
    check(f'actual return faithful {j}', pd(tau))
    check(f'actual return physical hopping correlation {j}', R[0,1] == -r)
    check(f'actual null-return noncommutator {j}', not zero(dens(C)*tau-tau*dens(C)))
    nulls.append(dens(C))
    returns.append(tau)
check('two actual Petz returns do not commute', not zero(returns[0]*returns[1]-returns[1]*returns[0]))

# 3. Verify actual spin diagonal formula by direct tensor matrix entries.
M = returns[0][1:3,1:3]
for degree in range(1,5):
    tens = M
    for _ in range(degree-1):
        tens = s.kronecker_product(tens,M)
    for k in range(degree+1):
        words = [i for i in range(2**degree) if bin(i).count('1')==k]
        direct = sum(tens[i,j] for i in words for j in words)/s.binomial(degree,k)
        b,a,x = M[0,0],M[1,1],M[0,1]
        formula = sum(s.binomial(degree-k,i)*s.binomial(k,i)*b**(degree-k-i)*a**(k-i)*x**(2*i)
                      for i in range(min(k,degree-k)+1))
        check(f'full symmetric tensor diagonal d={degree}, k={k}', direct==formula)

# 4. Complete two-copy Fock carrier: a universal central Schur envelope.
# This independent exact check uses Hayashi's d=4, m=2 state rather than
# the sharper source-specific Z_m. Symmetric/antisymmetric dimensions 10,6.
I = s.eye(16)
swap = s.zeros(16)
for i,j in itertools.product(range(4),repeat=2):
    swap[4*j+i,4*i+j]=1
Ps,Pa = (I+swap)/2,(I-swap)/2
Z = Ps/20+Pa/12
Omega = sum((s.kronecker_product(t,t) for t in returns), s.zeros(16))/2
check('central Schur envelope trace one', s.trace(Z)==1)
check('whole-power mixture normalized', s.trace(Omega)==1)
check('central envelope commutes with true whole-power mixture', Z*Omega==Omega*Z)
check('whole powers differ from power of one-copy mixture',
      Omega != s.kronecker_product((returns[0]+returns[1])/2,(returns[0]+returns[1])/2))
for j,n in enumerate(nulls,1):
    RR = s.kronecker_product(n,n)
    check(f'polynomial null envelope order {j}',pd(20*Z-RR))

# Exact LDL signs identify G=Z^-1 Omega relative to threshold 1,
# without computing algebraic eigenvalues or using a numerical tolerance.
check('G above 1 on symmetric carrier', pd(Ps*(Omega-Z)*Ps+Pa))
check('G below 1 on antisymmetric carrier', pd(Pa*(Z-Omega)*Pa+Ps))
G = Z.inv()*Omega
check('identified spectral projection commutes with G',Ps*G==G*Ps)
check('spectral low projection is genuine effect',Pa*Pa==Pa and Pa==Pa.T)
check('spectral mixture low-cost compression',pd(Pa*(Z-Omega)*Pa+Ps))
for j,t in enumerate(returns,1):
    TT=s.kronecker_product(t,t)
    check(f'individual whole-power dominated by unweighted sum {j}',pd(2*Omega-TT))
    check(f'low spectral actual cost at most twice mixture cost {j}',s.trace(TT*Pa)<=2*s.trace(Omega*Pa))

# Noncommuting trial effect crossing both central spectral subspaces.
T=s.zeros(16); T[1,1]=1
check('trial effect is not diagonal in the spectral decomposition',T*Ps!=Ps*T)
for j,n in enumerate(nulls,1):
    RR=s.kronecker_product(n,n)
    compressed=s.trace(RR*Ps*T*Ps)
    budget=s.trace(Omega*T)
    check(f'spectral compressed-mass bound for arbitrary effect {j}',compressed<=20*budget)

report={
  'status':'PASS',
  'arithmetic':'SymPy exact Rational and symbolic identities; no float tolerances',
  'python':sys.version.split()[0], 'sympy':s.__version__,
  'initial_attempt':'Python runtime lacked int.bit_count; replaced by bin(i).count(1). The initial attempt stopped before the spin checks; this is the completed replay.',
  'checks_passed':len(checks), 'checks':checks,
  'physical_finite_example':{
    'reference_covariance':str(D0),
    'positive_reference_hopping':'log((1/2+r)/(1/2-r)), r='+str(r),
    'return_commutator_nonzero':True,
    'finite_model_scope':'actual two-site Jacobi Gibbs/Petz algebra check; not the calibrated half-line inverse realization',
    'low_spectral_actual_costs':[str(s.trace(s.kronecker_product(t,t)*Pa)) for t in returns],
  },
  'scope':'finite exact algebra supports the proof; does not computationally prove continuum/asymptotic quantifiers or unrestricted optimum',
  'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(OUT/'replay.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['status','checks_passed','arithmetic','script_sha256']}))
