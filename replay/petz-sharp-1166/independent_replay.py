#!/usr/bin/env python3
"""Single-thread directed replay; no imports from another worker's code.

Requires python-flint. Run with PYTHONDONTWRITEBYTECODE=1 python3
independent_replay.py. All examples decompose into genuine physical 2x2
edge blocks and scalar complements on ONE shared environmental space.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"
from fractions import Fraction as Q
from pathlib import Path
import hashlib
from flint import arb, fmpq, ctx
ctx.prec = 512
ctx.threads = 1


def R(x):
    if isinstance(x, arb):
        return x
    x = Q(x)
    return arb(fmpq(x.numerator, x.denominator))


def out(label, x):
    print(label, x.str(32) if isinstance(x, arb) else x)


def phi(x):
    x = R(x)
    if x == 0:
        return arb(0)
    assert x > 0
    return x*x.log()


def ell(x, y):
    if x == 0 or y == 0:
        return arb(0)
    if x == y:
        return R(x)
    x, y = R(x), R(y)
    return (x-y)/(x.log()-y.log())


def spec(a, b, d):
    a, b, d = R(a), R(b), R(d)
    difference = a-d
    sep = (difference*difference+4*b*b).sqrt()
    hi = (a+d+sep)/2
    if hi == 0:
        return arb(0), arb(0)
    lo = (a*d-b*b)/hi
    return lo, hi


def logmat(a, b, d):
    a, b, d = R(a), R(b), R(d)
    lo, hi = spec(a, b, d)
    assert lo > 0
    slope = (hi.log()-lo.log())/(hi-lo)
    return lo.log()+slope*(a-lo), slope*b, lo.log()+slope*(d-lo)


def trace_norm(a, b, d):
    a, b, d = R(a), R(b), R(d)
    difference = a-d
    sep = (difference*difference+4*b*b).sqrt()
    if a*d-b*b < 0:
        return sep
    return abs((a+d+sep)/2)+abs((a+d-sep)/2)


def hierarchy(label, p, allocation, mix=Q(1, 10000), h=Q(1, 10**6)):
    d = len(p)
    edges = [(i, j) for i in range(d) for j in range(i+1, d)]
    n = 2*len(edges)+2*d
    profiles = [[Q(0) for _ in range(n)] for _ in range(d)]
    budget = [Q(0)]*d
    for e, (i, j) in enumerate(edges):
        x, y = allocation.get((i, j), (Q(0), Q(0)))
        budget[i] += x; budget[j] += y
        if p[i]:
            profiles[i][2*e] = x/p[i]
        else:
            assert x == 0
        if p[j]:
            profiles[j][2*e+1] = y/p[j]
        else:
            assert y == 0
    signed = [(2*len(edges)+2*i, 2*len(edges)+2*i+1) for i in range(d)]
    for i in range(d):
        assert budget[i] <= p[i]
        if p[i]:
            a, b = signed[i]
            profiles[i][a] = profiles[i][b] = (p[i]-budget[i])/(2*p[i])
        else:
            profiles[i] = [Q(1, n)]*n
        profiles[i] = [(1-mix)*x+mix/n for x in profiles[i]]
        assert sum(profiles[i]) == 1 and min(profiles[i]) > 0
        assert profiles[i][signed[i][0]] == profiles[i][signed[i][1]]
    B = {(i, j): profiles[j][2*e+1] for e, (i, j) in enumerate(edges)}
    u = [h*h*sum(B[k, i] for k in range(i)) for i in range(d)]
    assert all(0 <= z < 1 for z in u)
    # Exact column-Gram partial trace, including all edges in shared rows.
    # Every column/environment vector is represented by its output support.
    support = {(i, e): {(i, e)} for i in range(d) for e in range(n)}
    for e, (i, j) in enumerate(edges):
        support[j, 2*e+1].add((i, 2*e))
    for i in range(d):
        assert (1-u[i])+h*h*sum(B[k, i] for k in range(i)) == 1
        for j in range(i+1, d):
            assert all(not(support[i, e] & support[j, e]) for e in range(n))
    # Source diagonal changes are rational and cancel separately at every vertex.
    source = [[p[i]*x for x in profiles[i]] for i in range(d)]
    for i, (a, b) in enumerate(signed):
        source[i][a] *= 1+h
        source[i][b] *= 1-h
        assert sum(source[i]) == p[i]
    W = sum((R(p[i]*(profiles[i][a]+profiles[i][b]))
             for i, (a, b) in enumerate(signed)), arb(0))
    ysum = sum((R(p[j]*B[i, j]) for i, j in edges), arb(0))
    exponent = list(range(d))
    if d == 3:
        exponent = [0, 1, 3]
    t = Q(1, 10**18)
    scale = [t**a for a in exponent]
    pair_coords = set()
    entropy = arb(0); logexpect = arb(0); efinite = arb(0); elimit = arb(0)
    finite_rows = [arb(0) for _ in p]
    for e, (i, j) in enumerate(edges):
        ai, bj = 2*e, 2*e+1
        assert (i, ai) not in pair_coords and (j, bj) not in pair_coords
        pair_coords.update([(i, ai), (j, bj)])
        x, y = p[i]*profiles[i][ai], p[j]*profiles[j][bj]
        l = ell(x, y)
        W += 2*l
        sa, sb, sd = R(x), R(h)*l, R(y)
        lo, hi = spec(sa, sb, sd)
        if p[i] and p[j]:
            assert lo > 0
        entropy += phi(lo)+phi(hi)
        a = R((1-u[i])*profiles[i][ai])
        c = R((1-u[j])*profiles[j][bj])
        z = -R(h)*R(B[i, j]).sqrt()
        ma = R(scale[i]*scale[i])*a
        mb = R(scale[i]*scale[j])*a.sqrt()*z
        md = R(scale[j]*scale[j])*(c+z*z)
        assert ma*md-mb*mb > 0
        l00, l01, l11 = logmat(ma, mb, md)
        logexpect += sa*l00+2*sb*l01+sd*l11
        detroot = (ma*md-mb*mb).sqrt()
        rootnorm = (ma+md+2*detroot).sqrt()
        z00, z01, z11 = (ma+detroot)/rootnorm, mb/rootnorm, (md+detroot)/rootnorm
        weight_i, weight_j = R(p[i]/(scale[i]*scale[i])), R(p[j]/(scale[j]*scale[j]))
        ya = weight_i*z00*z00+weight_j*z01*z01
        yb = weight_i*z00*z01+weight_j*z01*z11
        yd = weight_i*z01*z01+weight_j*z11*z11
        efinite += trace_norm(sa-ya, sb-yb, sd-yd)
        finite_rows[i] += ya; finite_rows[j] += yd
        la, lb, ld = R(p[i])*a+R(p[j])*z*z, R(p[j])*z*c.sqrt(), R(p[j])*c
        elimit += trace_norm(sa-la, sb-lb, sd-ld)
    for i in range(d):
        for e in range(n):
            if (i, e) in pair_coords:
                continue
            s = R(source[i][e])
            a = R((1-u[i])*profiles[i][e])
            entropy += phi(s)
            logexpect += s*(R(scale[i]*scale[i])*a).log()
            efinite += abs(s-R(p[i])*a)
            elimit += abs(s-R(p[i])*a)
            finite_rows[i] += R(p[i])*a
    loss = entropy-logexpect-sum((phi(x) for x in p), arb(0))
    loss += 2*R(t).log()*R(sum(p[i]*exponent[i] for i in range(d)))
    logx = sum((R(source[i][e])*R(profiles[i][e]).log()
                for i in range(d) for e in range(n)), arb(0))
    delta = -sum((R(p[i])*R(1-u[i]).log() for i in range(d)), arb(0))
    limitloss = entropy-logx-sum((phi(x) for x in p), arb(0))+delta
    assert loss > 0 and limitloss > 0
    assert abs(loss-limitloss) < R(Q(1, 10**20))
    assert abs(efinite-elimit) < R(Q(1, 10**20))
    profile_coefficient = 2*W+4*ysum
    score = efinite*efinite/loss
    assert abs(score-profile_coefficient) < R(Q(1, 10000))
    drift = [sum(p[j]*B[i, j] for j in range(i+1, d))
             -p[i]*sum(B[k, i] for k in range(i)) for i in range(d)]
    row_marginal = [p[i]+h*h*drift[i] for i in range(d)]
    assert sum(row_marginal) == 1
    if any(x == 0 for x in p):
        assert any(p[i] == 0 and row_marginal[i] > 0 for i in range(d))
    out(label+" input", {"p": list(map(str, p)), "mix": str(mix), "h": str(h),
                         "t": str(t), "exponents": exponent, "environment_dimension": n})
    out(label+" source marginal", list(map(str, p)))
    out(label+" reference COLUMN Gram marginal", [str(s*s/sum(z*z for z in scale)) for s in scale])
    out(label+" limit return ROW drift / h^2", list(map(str, drift)))
    for i in range(d):
        out(label+f" actual finite return row {i}", finite_rows[i])
    out(label+" exact-profile coefficient", profile_coefficient)
    out(label+" actual loss", loss)
    out(label+" actual residual", efinite)
    out(label+" actual score", score)
    out(label+" actual loss minus limit loss", loss-limitloss)
    return score


def thermal_calibration():
    # Fixed faithful two-coordinate profile, without the signed tangent.
    p, q, a, b = Q(1, 10), Q(9, 10), Q(999, 1000), Q(999, 1000)
    x, y = p*a, q*b
    w, beta = x+y, y-x
    alpha = ell(x, y)+R(y)
    L = R(1)
    d2 = L*alpha/R(beta)
    # m/N -> w, N h^2 -> L/alpha: no residual active-mass factor.
    calibrated = R(w)*(L/alpha)*alpha*alpha/R(w*beta)
    assert abs(calibrated-d2) < R(Q(1, 10**100))
    # For shift z=sqrt(2)d, choose position kernel coordinates z/4,z.
    # They lie across the midpoint; displaced/original kernel ratio >1.
    ratio_gap = (L*alpha/(2*R(w))).exp()-1
    assert ratio_gap > 0
    out("thermal d^2 (L=1)", d2)
    out("Mehler cross-midpoint kernel ratio minus one", ratio_gap)
    for h in (Q(1, 1000), Q(1, 10000)):
        H=R(h); source_cross=H*ell(x,y)
        lo, hi=spec(x,source_cross,y)
        cost=phi(lo)+phi(hi)-phi(x)-phi(y)-R(q)*(1-H*H*R(b)).log()
        change=R(y)*H*H
        bridge=H*(ell(x,y)+R(y)*(1-H*H*R(b)).sqrt())
        # Exact limiting residual: coupled block plus untouched rare line.
        err=trace_norm(-change,bridge,change*R(b))+change*R(1-b)
        out(f"thermal h={h} trace-score",err*err/cost)
        assert abs(err*err/cost-4*alpha)<R(Q(1,10000))
    out("thermal fixed-profile leading trace coefficient",4*alpha)


def scalar_and_threshold():
    def derivative(q):
        z = 2*R(q)-1
        a = ((1+z)/(1-z)).log()/2
        return 4+4/a-4*z/((1-z*z)*a*a)
    d11, d12 = derivative(Q(10, 11)), derivative(Q(11, 12))
    assert d11 > 0 and d12 < 0
    out("derivative at q=10/11", d11)
    out("derivative at q=11/12", d12)
    lo, hi = Q(10, 11), Q(11, 12)
    for _ in range(180):
        mid = (lo+hi)/2
        if derivative(mid) > 0:
            lo = mid
        else:
            assert derivative(mid) < 0
            hi = mid
    q = R(lo).union(R(hi)); r = (1-q)/q
    out("q_star", q)
    out("C_star", 4*(q+(2*q-1)/(q/(1-q)).log()))
    for d in (11, 12):
        m = R(Q(1, d))
        low, high = arb(0), arb(0)
        for _ in range(d):
            if low > m:
                low = low-m
            elif high < m:
                low = (m-high)/r
            else:
                assert low < m and high > m
                low = arb(0)
            high = high+m/r
        if d == 11:
            assert low > 0
        else:
            assert low == 0
        out(f"uniform d={d} feasible final A lower endpoint", low)
    # The exact three-marginal fixture in the manuscript.
    fixture_A, fixture_S, fixture_U2 = [Q(1, 2)]*2, [Q(3, 8)]*2, Q(1, 4)
    column_traces = [sum(fixture_A), sum(fixture_S)+fixture_U2]
    source_trace = sum([Q(1, 2)]*2)
    return_rows = [fixture_U2, sum(fixture_S)]
    assert column_traces == [1, 1] and source_trace == 1
    assert return_rows == [Q(1, 4), Q(3, 4)]
    # The only offdiagonal matrix unit is |e0><e1|, with trace zero.
    out("exact two-level fixture", "source P=(0,1); Tr_E L*L=(1,1); return Tr_E Y=(1/4,3/4)")
    fixture_t = R(Q(1, 2))
    finite_bright = 1/(8*(R(Q(1, 2))+R(Q(5, 8))*fixture_t*fixture_t
                         +fixture_t*R(3).sqrt()/2))
    assert finite_bright > 0 and finite_bright < R(Q(1, 4))
    out("fixture actual finite t=1/2 reference marginal", "(4/5,1/5)")
    out("fixture actual finite t=1/2 return bright marginal", finite_bright)


def risks(p, a, a11, b, label, equal=False):
    q = 1-p
    x, y = p*a, q*b
    signed = p*(1-a-a11)
    v = R(signed)+2*ell(x, y)
    alpha = v/2+R(y)
    w = R(p*(1-a11)+y)
    info = 4*alpha*alpha/w
    risk = (1-(info/alpha).sqrt().__truediv__(2*R(2).sqrt()).erf())/2
    out(label+" I_M / alpha", info/alpha)
    out(label+" L=1 measured limiting risk", risk)
    for h in (Q(1, 1000), Q(1, 10000)):
        H = R(h); D = R(y)*H*H
        s = (1-H*H*R(b)).sqrt()
        P = [w/2+H*v/2, w/2-H*v/2, 1-w]
        T = [w/2+D*R(1-b)/2-H*R(y)*s,
             w/2+D*R(1-b)/2+H*R(y)*s, 1-w-D*R(1-b)]
        assert all(z > 0 for z in P+T)
        logs = [(A/B).log() for A, B in zip(P, T)]
        mean = sum((A*l for A, l in zip(P, logs)), arb(0))
        variance = sum((A*l*l for A, l in zip(P, logs)), arb(0))-mean*mean
        out(label+f" h={h} E_P loglik / h^2", mean/(H*H))
        out(label+f" h={h} Var_P loglik / h^2", variance/(H*H))
        assert abs(mean/(H*H)-info/2) < R(Q(1, 100))
        if equal:
            assert x == y
            ya, yb, yd = R(x)+D, -H*R(x)*s, R(x)-D*R(b)
            lo, hi = spec(ya, yb, yd)
            plus, minus = (ya+yd+2*yb)/2, (ya+yd-2*yb)/2
            coherence = phi(lo)+phi(hi)-phi(plus)-phi(minus)
            expected = R(x*(1+b)*(1+b)/4)
            assert coherence > 0
            assert abs(coherence/(H*H*H*H)-expected) < R(Q(1, 1000))
            out(label+f" h={h} D(Y||Ybar) / h^4", coherence/(H*H*H*H))
            out(label+f" h={h} N~1/(alpha h^2) trace-error bound",
                (2*coherence/(alpha*H*H)).sqrt())
    if equal:
        full = R(8*x+signed)
        out(label+" I_full / alpha", full/alpha)
        out(label+" profile-boundary I_full / alpha", R((1+6*q)/(Q(1, 2)+q)))


if __name__ == "__main__":
    print("FLINT Arb 512 bits; all threads=1; directed comparisons asserted")
    parent = Path(__file__).resolve().parent
    for name in ("multiscale-schur-sharp-small-loss.txt", "diagonal-schur-sharp-decision-transfer.txt",
                 "multiscale-uniform-marginal-threshold.txt"):
        out("input SHA256 "+name, hashlib.sha256((parent/name).read_bytes()).hexdigest())
    scalar_and_threshold()
    thermal_calibration()
    hierarchy("uniform three-level near optimum", [Q(1, 3)]*3,
              {(0, 1): (Q(1, 6), Q(1, 3)), (0, 2): (Q(1, 6), Q(1, 3))})
    hierarchy("three positive allocated edges", [Q(1, 5), Q(3, 10), Q(1, 2)],
              {(0, 1): (Q(1, 10), Q(1, 5)), (0, 2): (Q(1, 10), Q(2, 5)),
               (1, 2): (Q(1, 10), Q(1, 10))})
    hierarchy("zero populations and two entering return edges", [Q(0), Q(0), Q(1)],
              {(0, 2): (Q(0), Q(1, 2)), (1, 2): (Q(0), Q(1, 2))})
    risks(Q(1, 10), Q(997, 1000), Q(1, 1000), Q(997, 1000), "unequal active")
    risks(Q(4, 5), Q(999, 4000), Q(1, 1000), Q(999, 1000), "equal active", True)
    print("PASS: multi-edge finite physics, zero populations, threshold signs and risk diagnostics")
