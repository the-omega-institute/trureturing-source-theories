"""Independent finite replay; no repository build or external mutations."""
import hashlib
import itertools
import json
import math
from pathlib import Path

import numpy as np
import sympy as s
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import logsumexp, ndtr
from scipy.stats import binom

HERE = Path(__file__).resolve().parent
R = s.Rational
out = {"checks": {}, "input_sha256": {}}
for name in ("joint-support-testing.txt", "support-opening-chernoff.txt",
             "marginal-collective-testing.txt", "marginal-readout.txt"):
    out["input_sha256"][name] = hashlib.sha256((HERE.parent / name).read_bytes()).hexdigest()


def equal(x, y):
    if isinstance(x, s.MatrixBase):
        assert (x - y).applyfunc(s.simplify) == s.zeros(*x.shape)
    else:
        assert s.simplify(x - y) == 0, (x, y)


e = s.Symbol("epsilon", real=True)
E = s.ones(3) / 3
v = s.Matrix([1, 1, -1])
C = v * v.T / 3
H, P = s.eye(3) - E, s.eye(3) - C
A0 = s.eye(3) / 6 + E / 2
B0 = P / 2
A = (1 - e) * A0 + e * s.eye(3) / 3
B = (1 - e) * B0 + e * s.eye(3) / 3
a, b, c, d = (2 - e) / 3, (1 + e) / 6, (3 - e) / 6, e / 3
equal(A, a * E + b * H)
equal(B, c * P + d * C)
equal(s.trace(E * C), R(1, 9))


def embed(M):
    F = s.zeros(4)
    F[1:4, 1:4] = M
    return F


def partial(F, first):
    if first:
        return s.Matrix(2, 2, lambda i, j: sum(F[2*i+k, 2*j+k] for k in range(2)))
    return s.Matrix(2, 2, lambda i, j: sum(F[2*k+i, 2*k+j] for k in range(2)))


for first in (True, False):
    equal(partial(embed(A), first), partial(embed(B), first))
    equal(partial(embed(A), first), s.Matrix([[R(1, 3), (1-e)/6], [(1-e)/6, R(2, 3)]]))
J1, J2 = s.zeros(4), s.zeros(4)
J1[0, 2] = J1[1, 3] = J2[0, 1] = 1
J2[2, 3] = -1
for J in (J1, J2):
    for O in (J, J.T, J*J.T, J.T*J):
        equal(s.trace((embed(A)-embed(B))*O), 0)
equal(s.trace(A*A), s.trace(B*B))
equal(s.trace(A*A), R(1, 2)-e/3+e*e/6)
m, n = s.trace(A*P), s.trace(A*C)
pe, qe = s.factor(R(8, 9)*a/m), s.factor(R(1, 9)*a/n)
equal(m, (7-e)/9)
equal(n, (2+e)/9)
equal(pe.subs(e, 0), R(16, 21))
equal(qe.subs(e, 0), R(1, 3))
W = [[s.trace(X*Y) for Y in (P, C)] for X in (E, H)]
assert W == [[R(8, 9), R(1, 9)], [R(10, 9), R(8, 9)]]
out["checks"]["symbolic_pair"] = {
    "passed": True, "m_e": str(m), "n_e": str(n),
    "p_e": str(pe), "q_e": str(qe), "overlap_weights": [[str(z) for z in row] for row in W],
    "purity": str(s.factor(s.trace(A*A)))
}

# An exact cutoff tie: J=2, delta=1/32, one rank-one compression
# has eigenvalue exactly delta and must be retained by the <= convention.
delta = R(1,32)
q1 = s.Matrix([s.sqrt(delta),s.sqrt(1-delta)])
q2 = s.Matrix([s.sqrt(1-delta),-s.sqrt(delta)])
F = s.diag(1,0)
equal((q1.T*F*q1)[0],delta)
equal((q2.T*F*q2)[0],1-delta)
assert 1-delta > delta
U = (s.eye(2)-F)*q1
T = s.diag(0,1)
equal((U.T*U)[0],R(31,32))
assert ((R(16,9)*U*U.T-T)[1,1]) >= 0
for q in (q1,q2):
    assert (q.T*(s.eye(2)-T)*q)[0] <= 33*(q.T*F*q)[0]
t = s.Symbol("t",real=True)
A_boundary = R(16,27)*(R(3,4))**t + R(5,27)*3**t
aa = s.expand_log(s.diff(A_boundary,t).subs(t,0),force=True)
equal(aa, R(7,9)*(s.log(3)-R(16,21)*s.log(4)))
out["checks"]["exact_cutoff_and_Chernoff_constants"] = {
    "passed":True,"delta":"1/32","retained_compression":"1/32",
    "removed_compression":"31/32","nonzero_Gram_eigenvalue":"31/32",
    "a_over_m_identity":True
}


def tensor_layer(N, k, left, right):
    result = s.zeros(3**N)
    for indices in itertools.combinations(range(N), k):
        factors = [left if t in indices else right for t in range(N)]
        result += s.kronecker_product(*factors)
    return result


exact_count = 0
exact_samples = []
for N in (1, 2, 3):
    Aspec = [tensor_layer(N, k, E, H) for k in range(N+1)]
    Bspec = [tensor_layer(N, j, C, P) for j in range(N+1)]
    overlaps = [[sum(X[t,u]*Y[u,t] for t in range(3**N) for u in range(3**N))
                 for Y in Bspec] for X in Aspec]
    for ee in (R(1, 5), R(1, 100)):
        aa, bb, cc, dd, mm, nn, pp, qq = [z.subs(e, ee) for z in (a,b,c,d,m,n,pe,qe)]
        for j in range(N+1):
            mu = cc**(N-j)*dd**j
            direct = sum(min(aa**k*bb**(N-k), mu)*overlaps[k][j] for k in range(N+1))
            expectation = 0
            for x in range(N-j+1):
                for y in range(j+1):
                    probability = (s.binomial(N-j,x)*pp**x*(1-pp)**(N-j-x)
                                   *s.binomial(j,y)*qq**y*(1-qq)**(j-y))
                    expectation += probability*min(1,mu/(aa**(x+y)*bb**(N-x-y)))
            formula = s.binomial(N,j)*mm**(N-j)*nn**j*expectation
            equal(direct, formula)
            exact_count += 1
            if N == 3 and ee == R(1, 5):
                exact_samples.append({"N": N, "epsilon": str(ee), "j":j, "L_Nj":str(direct)})
out["checks"]["exact_tensor_layer_identity"] = {"passed":True,"cases":exact_count,"samples":exact_samples}


def projection_check(av, bvalues, multiplicities, frame, retained):
    dim = len(av)
    Aj = np.diag(av).astype(complex)
    start, layers = 0, []
    for val, mult in zip(bvalues, multiplicities):
        Wj = frame[:,start:start+mult]
        layers.append((val,Wj,Wj@Wj.conj().T))
        start += mult
    Bj = sum(val*Qj for val,_,Qj in layers)
    J = len(retained)
    delta = 1/(16*J)
    columns, Llow, Lhigh, tail = [], 0., 0., 0.
    Bslack = []
    compression = []
    for index, (val,Wj,Qj) in enumerate(layers):
        if index not in retained:
            tail += val*Wj.shape[1]
            continue
        f = (av > val).astype(float)
        ew, ev = np.linalg.eigh(Wj.conj().T@(f[:,None]*Wj))
        Kj = Wj@ev[:,ew <= delta]
        columns.append((1-f)[:,None]*Kj)
        compression.append((val,Qj,f))
        Llow += np.dot(av*(1-f),np.real(np.diag(Qj)))
        Lhigh += val*np.dot(f,np.real(np.diag(Qj)))
    U = np.concatenate(columns,axis=1)
    if U.shape[1]:
        gram_min = float(np.linalg.eigvalsh(U.conj().T@U).min())
        assert gram_min >= 9/16-1e-9
        basis = np.linalg.qr(U,mode="reduced")[0]
        T = basis@basis.conj().T
    else:
        gram_min = None
        T = np.zeros((dim,dim),complex)
    operator_min = float(np.linalg.eigvalsh((16/9)*(U@U.conj().T)-T).min())
    assert operator_min >= -1e-9
    typeA = float(np.trace(Aj@T).real)
    assert typeA <= (16/9)*Llow+1e-9
    for _,Qj,f in compression:
        slack = ((1+16*J)*np.dot(f,np.real(np.diag(Qj)))
                 -np.trace(Qj@(np.eye(dim)-T)).real)
        assert slack >= -1e-9
        Bslack.append(float(slack))
    Lfull = sum(float(np.dot(np.minimum(av,val),np.real(np.diag(Qj)))) for val,_,Qj in layers)
    actual = float((np.trace(Aj@T)+np.trace(Bj@(np.eye(dim)-T))).real/2)
    optimal = float((2-np.abs(np.linalg.eigvalsh(Aj-Bj)).sum())/4)
    assert optimal+1e-9 >= Lfull/4
    assert actual+1e-9 >= optimal
    assert actual <= ((16/9)*Llow+(1+16*J)*Lhigh+tail)/2+1e-9
    assert actual <= ((1+16*J)*(Llow+Lhigh)+tail)/2+1e-9
    return {"dimension":dim,"J":J,"domain_rank":U.shape[1],"gram_min":gram_min,
            "operator_min":operator_min,"B_slack_min":min(Bslack),
            "risk":actual,"optimal_risk":optimal,"L":Lfull}


rng = np.random.default_rng(20261205)
matrix_results = []
for dim in (1,2,3,5,8,16,32):
    for mode in ("commuting","near","haar"):
        for trial in range(5):
            av = np.exp(rng.uniform(-8,0,dim))
            if trial == 0 and dim > 1:
                av[0] = 0
            av /= av.sum()
            r = min(dim,1+trial)
            multiplicities = np.ones(r,dtype=int)
            for z in range(dim-r):
                multiplicities[z%r] += 1
            bvalues = np.exp(rng.uniform(-8,0,r))
            bvalues /= np.dot(bvalues,multiplicities)
            if mode == "commuting":
                frame = np.eye(dim,dtype=complex)[:,rng.permutation(dim)]
            elif mode == "near":
                Z = rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
                frame = expm(.01*(Z-Z.conj().T)/math.sqrt(dim))
            else:
                Z = rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
                frame = np.linalg.qr(Z)[0]
            retained = list(range(r)) if trial%2 == 0 else list(range(0,r,2))
            matrix_results.append(projection_check(av,bvalues,multiplicities,frame,retained))
# Exact-eigenvalue ties, fully mixed state, and zero A eigenvalues.
matrix_results.append(projection_check(np.array([.5,.3,.2]),np.array([.5,.3,.2]),[1,1,1],np.eye(3),[0,1,2]))
matrix_results.append(projection_check(np.array([1.,0.,0.]),np.array([1/3]),[3],np.eye(3),[0]))
matrix_results.append(projection_check(np.ones(8)/8,np.array([1/8]),[8],np.eye(8),[0]))
out["checks"]["projection_matrix_replay"] = {
    "passed":True,"cases":len(matrix_results),"maximum_dimension":max(z["dimension"] for z in matrix_results),
    "maximum_retained_layers":max(z["J"] for z in matrix_results),
    "empty_domains":sum(z["domain_rank"]==0 for z in matrix_results),
    "minimum_operator_eigenvalue":min(z["operator_min"] for z in matrix_results),
    "minimum_B_bound_slack":min(z["B_slack_min"] for z in matrix_results),
    "minimum_nonempty_gram_eigenvalue":min(z["gram_min"] for z in matrix_results if z["gram_min"] is not None)
}

p0, m0 = 16/21, 7/9
tau = math.log(3)-p0*math.log(4)
alpha = m0*tau
denom = math.log(4)*math.sqrt(p0*(1-p0))
assert 3**21 > 4**16
out["checks"]["constants"] = {"passed":True,"tau":tau,"a":alpha,"a_over_m":tau,
                                "critical_denominator":denom,"integer_sign_gap":3**21-4**16}


def layer_expectation(N,j,sigma):
    ee = math.exp(-sigma*N) if sigma*N < 745 else 0.
    aa,bb,cc = (2-ee)/3,(1+ee)/6,(3-ee)/6
    pp,qq = 8*(2-ee)/(3*(7-ee)),(2-ee)/(3*(2+ee))
    x = np.arange(N-j+1)
    lp = binom.logpmf(x,N-j,pp)
    logmu = (N-j)*math.log(cc)+j*(-sigma*N-math.log(3))
    total = 0.
    for y in range(j+1):
        logratio = logmu-(x+y)*math.log(aa)-(N-x-y)*math.log(bb)
        total += binom.pmf(y,j,qq)*math.exp(logsumexp(lp+np.minimum(0,logratio)))
    return float(total)


fixed = []
for ratio in (.5,1.,1.5,2.,2.5):
    sigma = tau/ratio
    k = math.floor(ratio)
    target = .5 if ratio == k else 1.
    vals = [{"N":N,"expectation":layer_expectation(N,k,sigma)} for N in (1000,10000,100000)]
    assert abs(vals[-1]["expectation"]-target) < .01
    fixed.append({"tau_over_sigma":ratio,"k":k,"target":target,"replay":vals})
out["checks"]["fixed_thresholds"] = {"passed":True,"cases":fixed}
drift = []
for k in (1,2,3):
    for drift_d in (-.2,0.,.2):
        target = float(ndtr(-k*drift_d/denom))
        vals = []
        for N in (10000,100000):
            sigma = tau/k+drift_d/math.sqrt(N)
            vals.append({"N":N,"expectation":layer_expectation(N,k,sigma)})
        assert abs(vals[-1]["expectation"]-target) < .01
        drift.append({"k":k,"d":drift_d,"Phi_target":target,"replay":vals})
out["checks"]["critical_drift"] = {"passed":True,"cases":drift}


def chernoff_log(N,sigma):
    ee = math.exp(-sigma*N) if sigma*N < 745 else 0.
    la,lb,lc,ld = math.log((2-ee)/3),math.log((1+ee)/6),math.log((3-ee)/6),-sigma*N-math.log(3)
    intercept = np.array([math.log(8/9)+la,math.log(10/9)+lb,math.log(1/9)+la,math.log(8/9)+lb])
    slope = np.array([lc-la,lc-lb,ld-la,ld-lb])
    def derivative(t):
        terms = intercept+t*slope
        return np.dot(np.exp(terms-logsumexp(terms)),slope)
    tt = brentq(derivative,0.,1.,xtol=1e-15)
    return float(logsumexp(intercept+tt*slope)),tt


comparison = []
for ratio in (.5,1.,1.5,2.,2.5):
    sigma = tau/ratio
    expected = ratio*(math.log(sigma)+math.log((2/9)/alpha)+1)
    vals = []
    for N in (100000,10000000):
        lm,tt = chernoff_log(N,sigma)
        centered = N*(lm-math.log(m0))-ratio*math.log(N)
        vals.append({"N":N,"centered_log_value":centered,"minimizer_t":tt})
    assert abs(vals[-1]["centered_log_value"]-expected) < .02
    comparison.append({"tau_over_sigma":ratio,"predicted_log_prefactor":expected,"replay":vals})
out["checks"]["fixed_epsilon_comparison"] = {"passed":True,"cases":comparison}

# Rational trace-tail replay includes the multiplicity of the rank-two P space.
tails = 0
for N in range(1,11):
    for M in range(N):
        for ee in (R(1,5),R(1,100)):
            dd,cc = ee/3,(3-ee)/6
            trace_tail = sum(s.binomial(N,j)*2**(N-j)*cc**(N-j)*dd**j for j in range(M+1,N+1))
            assert trace_tail <= s.binomial(N,M+1)*dd**(M+1)
            tails += 1
out["checks"]["exact_B_tail"] = {"passed":True,"cases":tails}
out["all_passed"] = all(z["passed"] for z in out["checks"].values())
(HERE/"replay-output.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
print(json.dumps({"all_passed":out["all_passed"],"checks":list(out["checks"]),
                  "projection":out["checks"]["projection_matrix_replay"],
                  "exact_layer_cases":exact_count,"exact_tail_cases":tails},indent=2))
