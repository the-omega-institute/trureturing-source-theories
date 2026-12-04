#!/usr/bin/env python3
"""Standalone audit: exact rational algebra and certified square-root intervals.

Run Python >= 3.12 with -B. Only stdout is written. No Lean, imports from the
shared repository, numerical dependencies, network calls, or random sampling.
Decimal logarithms check finite instances; the audit supplies the limit proof.
"""
import hashlib
import json
import math
import sys
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from pathlib import Path


def mat(a, b, c):
    return [[Q(a), Q(b)], [Q(b), Q(c)]]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(2)] for i in range(2)]


def scale(c, a):
    return [[c * v for v in row] for row in a]


def mul(a, b):
    return [[sum(a[i][t] * b[t][j] for t in range(2))
             for j in range(2)] for i in range(2)]


def tr(a):
    return a[0][0] + a[1][1]


def trace_product(a, b):
    return tr(mul(a, b))


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def psd(a):
    return a[0][0] >= 0 and a[1][1] >= 0 and det(a) >= 0


def sqrti(q, bits=256):
    """Certified rational interval for sqrt(q), using integer arithmetic."""
    assert q >= 0
    den = 1 << bits
    num = math.isqrt(q.numerator * den * den // q.denominator)
    lo = Q(num, den)
    hi = lo if lo * lo == q else Q(num + 1, den)
    assert lo * lo <= q <= hi * hi
    return lo, hi


def root_fidelity_interval(a, b):
    # For trace-one PSD 2x2 matrices: F(a,b)^2=Tr(ab)+2sqrt(det(a)det(b)).
    assert psd(a) and psd(b) and tr(a) == tr(b) == 1
    lo, hi = sqrti(det(a) * det(b))
    c = trace_product(a, b)
    return sqrti(c + 2 * lo)[0], sqrti(c + 2 * hi)[1]


def affinity_interval(p, q):
    roots = [sqrti(a * b) for a, b in zip(p, q)]
    return sum(a for a, _ in roots), sum(b for _, b in roots)


def solve(a, b):
    """Rational Gaussian elimination, nonsingular systems only."""
    n = len(b)
    rows = [list(row) + [rhs] for row, rhs in zip(a, b)]
    for j in range(n):
        p = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[p] = rows[p], rows[j]
        pivot = rows[j][j]
        rows[j] = [v / pivot for v in rows[j]]
        for i in range(n):
            if i != j:
                c = rows[i][j]
                rows[i] = [v - c * w for v, w in zip(rows[i], rows[j])]
    return [row[-1] for row in rows]


def matrix_case():
    # These are six rational pure-state density matrices. Embed in C^3 by
    # padding a zero last row/column: ambient dimension 3, common support rank 2.
    taus = [mat(1, 0, 0), mat(0, 0, 1),
            mat(Q(1, 2), Q(1, 2), Q(1, 2)),
            mat(Q(1, 2), Q(-1, 2), Q(1, 2)),
            mat(Q(4, 5), Q(2, 5), Q(1, 5)),
            mat(Q(9, 25), Q(-12, 25), Q(16, 25))]
    identity = mat(1, 0, 1)
    zero = mat(0, 0, 0)
    m, S = 3, 84
    weights = [Q(4**i, 2 * S) for i in range(1, m + 1) for _ in range(2)]
    scores = [s * Q(1, 2**i) for i in range(1, m + 1) for s in [-1, 1]]
    omega, x = zero, zero
    for w, f, tau in zip(weights, scores, taus):
        assert psd(tau) and tr(tau) == 1 and det(tau) == 0
        assert psd(add(identity, scale(-1, tau)))
        omega = add(omega, scale(w, tau))
        x = add(x, scale(w * f, tau))
    assert tr(omega) == 1 and tr(x) == 0 and det(omega) > 0
    assert psd(add(scale(Q(1, 2), omega), x))
    assert psd(add(scale(Q(1, 2), omega), scale(-1, x)))
    commutator = add(mul(omega, x), scale(-1, mul(x, omega)))
    assert commutator[0][1] != 0
    # Solve omega L + L omega = 2X, as three independent rational equations.
    a, c, b = omega[0][0], omega[0][1], omega[1][1]
    d, e = x[0][0], x[0][1]
    l00, l01, l11 = solve([[a, c, 0], [c, a+b, c], [0, c, b]],
                           [d, 2*e, -d])
    sld = mat(l00, l01, l11)
    assert add(mul(omega, sld), mul(sld, omega)) == scale(2, x)
    fisher = trace_product(x, sld)
    assert fisher == trace_product(omega, mul(sld, sld))
    assert 0 < fisher <= Q(m, S) and fisher <= Q(8 * 2, S)

    # Exact effects, including nonorthogonal rank-one POVMs and a zero effect.
    z0, z1 = mat(1, 0, 0), mat(0, 0, 1)
    p0 = mat(Q(9,25), Q(12,25), Q(16,25))
    p1 = add(identity, scale(-1,p0))
    povms = [[identity], [z0,z1], [p0,p1],
             [scale(Q(1,2), z0), scale(Q(1,2), z1),
              scale(Q(1,2), p0), scale(Q(1,2), p1), zero]]
    measured = []
    for effects in povms:
        summed = zero
        probs, signals = [], []
        for effect in effects:
            assert psd(effect)
            summed = add(summed, effect)
            p, s, bb = trace_product(effect,omega), trace_product(effect,x), tr(effect)
            assert s*s <= Q(8,S)*p*bb
            assert p or s == 0
            probs.append(p)
            signals.append(s)
        assert summed == identity
        info = sum((s*s/p if p else 0) for p,s in zip(probs,signals))
        assert info <= fisher and info <= Q(8*2,S)
        measured.append(info)
        for sign in [-1,1]:
            qs = [p+sign*s for p,s in zip(probs,signals)]
            afflo, affhi = affinity_interval(probs,qs)
            assert 1-afflo <= info/2  # certified, stronger than floating comparison
            f_lo, f_hi = root_fidelity_interval(add(omega,scale(sign,x)),omega)
            # A chosen measurement gives affinity >= quantum root fidelity.
            assert affhi >= f_lo
    fps = [root_fidelity_interval(add(omega,scale(sign,x)),omega)
           for sign in [-1,1]]
    ffull = (sum(v[0] for v in fps)/2, sum(v[1] for v in fps)/2)
    gap = (1-ffull[1], 1-ffull[0])
    assert 0 < gap[0] <= gap[1] <= Q(4*2,S)
    # The uninformative POVM has affinity 1 despite a strictly positive gap.
    # The computational POVM also strictly overestimates F for the plus block.
    probs = [trace_product(z,omega) for z in [z0,z1]]
    qs = [trace_product(z,add(omega,x)) for z in [z0,z1]]
    chosen = affinity_interval(probs,qs)
    assert chosen[0] > fps[1][1]
    return {"m":m,"S":S,"ambient_dimension":3,"common_support_rank":2,
            "omega":omega,"X":x,"commutator":commutator,"SLD":sld,
            "SLD_information":fisher,"measured_information":measured,
            "physical_root_fidelity_gap_certified_interval":gap,
            "root_interval_bits":256,
            "plus_block_chosen_affinity_strictly_exceeds_fidelity":True}


def exact_tensor_tv(m, N):
    S=sum(4**i for i in range(1,m+1))
    one=[(1+s*Q(1,2**i),Q(4**i,2*S))
         for i in range(1,m+1) for s in [-1,1]]
    # Dictionary stores exact likelihood ratio -> exact probability under sigma.
    law={Q(1):Q(1)}
    for _ in range(N):
        nxt={}
        for lr,prob in law.items():
            for fac,mass in one:
                key=lr*fac
                nxt[key]=nxt.get(key,Q(0))+prob*mass
        law=nxt
    assert sum(law.values()) == 1
    assert sum(lr*p for lr,p in law.items()) == 1
    tv=sum(p*abs(lr-1) for lr,p in law.items())/2
    threshold=sum(p*(lr-1) for lr,p in law.items() if lr>1)
    assert tv == threshold
    affinity_hi=sum((Q(4**i,S)*sum(sqrti(1+s*Q(1,2**i))[1]
                    for s in [-1,1])/2) for i in range(1,m+1))
    # Check even the stronger RHS using a certified UPPER affinity bound.
    # This certifies TV^2 <= 1-F^(2N) for the actual, unrounded fidelity.
    assert tv*tv <= 1-affinity_hi**(2*N)
    # Constant output forward, midpoint reverse: both errors exactly TV/2.
    mid_error=sum(p*abs((1+lr)/2-1) for lr,p in law.items())/2
    assert mid_error == tv/2
    return {"m":m,"N":N,"likelihood_values":len(law),
            "TV_exact":tv,"midpoint_reverse_error_exact":mid_error}


def scalar_cases():
    rows=[]
    with localcontext() as ctx:
        ctx.prec=240
        for m in [1,2,3,4,8,16,32,64,128]:
            S=sum(4**i for i in range(1,m+1))
            ss=D(S)
            delta=D(0)
            raw={u:[D(0),D(0)] for u in [0,1]}
            entries=[]
            gap=D(0)
            for i in range(1,m+1):
                a=D(2)**(-i)
                weight=D(4)**i/ss
                h=((1+a)*(1+a).ln()+(1-a)*(1-a).ln())/2
                f=((1+a).sqrt()+(1-a).sqrt())/2
                delta+=weight*h
                gap+=weight*(1-f)
                assert a*a/2 <= h <= 2*a*a/3
                assert a*a/8 <= 1-f <= a*a/2
                for sign in [-1,1]:
                    ell=(1+sign*a).ln()
                    entries.append((weight/2,a,sign,ell))
                    for u in [0,1]:
                        p=weight*(1+u*sign*a)/2
                        raw[u][0]+=p*ell
                        raw[u][1]+=p*ell*ell
            assert D(m)/(2*ss) <= delta <= 2*D(m)/(3*ss)
            assert gap >= D(m)/(8*ss) and gap >= 3*delta/16
            residual=Q(sum(2**i for i in range(1,m+1)),S)
            assert residual*residual < Q(4,S)
            assert D(residual.numerator)**2/D(residual.denominator)**2/delta <= D(8)/m
            assert sum(Q(4**i,1)*Q(1,2**i)**2 for i in range(1,m+1)) == m
            assert sum(Q(4**i,1)*Q(1,2**i)**3 for i in range(1,m+1)) == 1-Q(1,2**m)
            # Match with the first L complete sign pairs plus the hidden cell.
            L=max(0,(m-1)//2)
            if L:
                kept_gap=sum((D(4)**i/ss*(1-((1+D(2)**(-i)).sqrt()+
                          (1-D(2)**(-i)).sqrt())/2)) for i in range(1,L+1))
                assert D(L)/(8*ss) <= kept_gap <= D(L)/(2*ss)
            N=int(D(1)/delta)
            moments={}
            for u in [0,1]:
                mu,second=raw[u]
                var=second-mu*mu
                third=sum(p*(1+u*s*a)*abs(ell-mu)**3 for p,a,s,ell in entries)
                assert var>0
                moments[str(u)]={"N_mean":N*mu,"N_variance":N*var,
                    "N_third_absolute_central_moment":N*third,
                    "Lyapunov_ratio":N*third/(N*var)**D('1.5'),
                    "S_mean_remainder":ss*(mu-(2*u-1)*D(m)/(2*ss)),
                    "S_variance_remainder":ss*(var-D(m)/ss)}
            assert abs(raw[1][0]-delta)<D('1e-135')
            rows.append({"m":m,"S":S,"lambda":1,"N_floor_lambda_over_Delta":N,
                "Delta":delta,"N_Delta":N*delta,"full_root_fidelity_gap":gap,
                "N_fidelity_gap":N*gap,"SLD_information_exact":Q(m,S),
                "moments":moments})
    return rows


def encode(v):
    if isinstance(v,Q):
        return str(v)
    if isinstance(v,D):
        return str(v)
    raise TypeError(type(v).__name__)


def main():
    assert sys.version_info >= (3,12)
    proof=Path(__file__).resolve().with_name('proof.audited.txt')
    proof_bytes=proof.read_bytes()
    assert hashlib.sha256(proof_bytes).hexdigest() == 'c3a87b509725a98ad6b70b7df782b1a341ad1e8b077170998926d825c30a906f'
    result={"status":"pass","arithmetic":"Fraction exact; certified rational square-root intervals; Decimal(240) logarithms",
        "python":sys.version,"proof_sha256":hashlib.sha256(proof_bytes).hexdigest(),
        "pinned_repository_sha":"f33e28accaff8e5603bfbe140d982c63e9a2e7eb",
        "matrix_case":matrix_case(),
        "exact_finite_tensor_cases":[exact_tensor_tv(1,7),exact_tensor_tv(2,19),exact_tensor_tv(3,6)],
        "scalar_moment_cases":scalar_cases(),
        "limitations":"Finite checks do not prove the universal inequality or CLT. See audit.txt for proofs. No Lean execution."}
    print(json.dumps(result,default=encode,indent=2,allow_nan=False))


if __name__ == '__main__':
    main()
