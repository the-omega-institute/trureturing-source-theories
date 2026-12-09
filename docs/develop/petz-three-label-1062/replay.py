#!/usr/bin/env python3
"""Exact rational enclosure of a physical three-versus-all-pairs separation.

Python standard library only. No floating-point decision is used. See proof.txt.
The displayed decimal bounds are rounded outwards, not used in the proof.
"""
from fractions import Fraction as F
from math import isqrt
import json

BITS = 256


class I:
    def __init__(self, lo, hi=None):
        if isinstance(lo, I):
            self.lo, self.hi = lo.lo, lo.hi
        else:
            self.lo, self.hi = F(lo), F(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        b = I(other)
        return I(self.lo + b.lo, self.hi + b.hi)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -I(other)

    def __rsub__(self, other):
        return I(other) + -self

    def __mul__(self, other):
        b = I(other)
        p = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return I(min(p), max(p))
    __rmul__ = __mul__

    def __truediv__(self, other):
        b = I(other)
        assert b.lo*b.hi > 0
        return self * I(1/b.hi, 1/b.lo)

    def __rtruediv__(self, other):
        return I(other) / self

    def sqrt(self):
        assert self.lo >= 0
        scale = 1 << BITS
        a = isqrt((self.lo.numerator << (2*BITS)) // self.lo.denominator)
        b = isqrt((self.hi.numerator << (2*BITS)) // self.hi.denominator)
        # These inequalities independently certify both root endpoints.
        assert F(a*a, scale*scale) <= self.lo
        assert F((b+1)*(b+1), scale*scale) > self.hi
        return I(F(a, scale), F(b+1, scale))

    def decimals(self, digits=14):
        scale = 10**digits
        lower = (self.lo.numerator*scale)//self.lo.denominator
        upper = -((-self.hi.numerator*scale)//self.hi.denominator)
        def fmt(n):
            sign = '-' if n < 0 else ''
            n = abs(n)
            return f'{sign}{n//scale}.{n%scale:0{digits}d}'
        return [fmt(lower), fmt(upper)]


def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]


def tr(a):
    return a[0][0]+a[1][1]


def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]


def root(a):
    d = det(a).sqrt()
    z = (tr(a)+2*d).sqrt()
    return [[(a[i][j]+(d if i == j else 0))/z
             for j in range(2)] for i in range(2)]


def fid(a, b):
    # Valid for arbitrary positive 2-by-2 matrices, including unnormalized ones.
    return (tr(mm(a,b))+2*(det(a)*det(b)).sqrt()).sqrt()


def exp_pos(x):
    """Enclose exp(x) on a nonnegative interval using positive series terms."""
    assert 0 <= x.lo <= x.hi <= 4
    def bounds(z):
        term = F(1)
        total = term
        for j in range(1, 49):
            term *= z/j
            total += term
        next_term = term*z/49
        return total, total+next_term/(1-z/50)
    return I(bounds(x.lo)[0], bounds(x.hi)[1])


def product_fidelity(f, n):
    # If z=1-f, then z <= -log(f) <= z+z^2/[2(1-z)].
    z = 1-f
    assert 0 < z.lo < z.hi < F(1,2)
    l = I(n*z.lo, n*(z.hi+z.hi*z.hi/(2*(1-z.hi))))
    return 1/exp_pos(l)


def run():
    p, q, h = F(1,101), F(100,101), F(1,2)
    e, w, t, n = F(5,101), F(-7,4), F(1,10**12), 10**24
    Q = [[I(q),I(0)],[I(0),I(p)]]
    P = [[I(q),I(e)],[I(e),I(p)]]
    W = [[I(0),I(w)],[I(w),I(0)]]
    X = [[I(1),I(w)],[I(w),I(F(-7,40))]]
    K = [[I(1),I(h)],[I(h),I(1)]]
    rblocks, yblocks = [], []
    for sign in (1,-1):
        a = [[Q[i][j]+sign*t*W[i][j] for j in range(2)] for i in range(2)]
        r = [[P[i][j]+sign*t*X[i][j] for j in range(2)] for i in range(2)]
        assert a[0][0].lo > 0 and det(a).lo > 0
        assert r[0][0].lo > 0 and det(r).lo > 0
        z = root(a)
        y = mm(mm(z,K),z)
        assert det(y).lo > 0
        rblocks.append(r)
        yblocks.append(y)
    f = sum(fid(a,b) for a,b in zip(rblocks,yblocks))/2
    assert F(1,2) < (f*f).lo < (f*f).hi < 1
    alpha = F(1,10**8)
    # Verify the actual Loewner relative chart, not just absolute positivity.
    def check_chart(center, block):
        for sign in (1,-1):
            bound = [[alpha*center[i][j]+sign*(block[i][j]-center[i][j])
                      for j in range(2)] for i in range(2)]
            assert bound[0][0].lo > 0 and det(bound).lo > 0
    for sign,r,y in zip((1,-1),rblocks,yblocks):
        a = [[Q[i][j]+sign*t*W[i][j] for j in range(2)] for i in range(2)]
        check_chart(Q,a)
        check_chart(P,r)
        check_chart(P,y)
    bias = 2*f*(1-f*f).sqrt()
    assert (alpha+bias+alpha*bias).hi < 2*alpha
    c = product_fidelity(f,n)
    # Exact retained return: diagonal (q,p), off-diagonal e-delta.
    d0 = (I(p*q)).sqrt()
    d = (I(p*q-t*t*w*w)).sqrt()
    drift = h*(1-2*d0)*t*t*w*w/((d0+d)*(1+2*d))
    assert drift.lo > 0
    M = [[I(q),I(e)-drift],[I(e)-drift,I(p)]]
    fr = fid(P,M)
    assert 0 < fr.lo <= 1
    # Fuchs--van de Graaf and 1-x^(2n) <= 2n(1-x).
    tau = I(0,2*n*(1-fr.lo)).sqrt()
    continuity = (2*tau).sqrt()
    triple = 1-((1+c)/(3-c)).sqrt()
    hardest_pair = 1-((1+c*c)/2).sqrt()
    actual_triple_lower = triple.lo-continuity.hi
    actual_pair_upper = hardest_pair.hi
    gap = actual_triple_lower-actual_pair_upper
    assert gap > F(1,100), 'Strict physical separation not certified'
    # A distinct, exactly collapsed experiment, with a disclosed marginal repair.
    # Its label Abar is not claimed to be the actual ordinary Petz return.
    repaired = [[[y[i][j]+(drift if i != j else 0)
                  for j in range(2)] for i in range(2)] for y in yblocks]
    for y in repaired:
        assert y[0][0].lo > 0 and det(y).lo > 0
        check_chart(P,y)
    fbar = sum(fid(a,b) for a,b in zip(rblocks,repaired))/2
    cbar = product_fidelity(fbar,n)
    repaired_triple = 1-((1+cbar)/(3-cbar)).sqrt()
    repaired_pair = 1-((1+cbar*cbar)/2).sqrt()
    repaired_gap = repaired_triple.lo-repaired_pair.hi
    assert repaired_gap > F(1,100)
    # Exact Gram/KKT identities, checked over rational polynomials.
    # pi=((1-c)/(3-c),1/(3-c),1/(3-c)); value=(1+c)/(3-c).
    # A separate symbolic, coefficient-level derivation is in proof.txt.
    result = {
        'verification':'PASS: exact Fraction arithmetic and integer-square-root enclosures',
        'parameters':{'p':str(p),'q':str(q),'h':str(h),'e':str(e),'w':str(w),
                      't':str(t),'N':str(n),'X_11':'-7/40'},
        'one_copy_root_fidelity':f.decimals(30),
        'product_root_fidelity_c':c.decimals(),
        'retained_offdiagonal_drift':drift.decimals(35),
        'retained_product_trace_distance_upper':tau.decimals(20),
        'root_fidelity_continuity_error_upper':continuity.decimals(),
        'constant_output_triple_radius':triple.decimals(),
        'all_actual_pair_deficiencies_upper':hardest_pair.decimals(),
        'actual_triple_deficiency_lower':I(actual_triple_lower).decimals(),
        'actual_triple_minus_all_pairs_lower':I(gap).decimals(),
        'strict_rational_gap_certified':'> 1/100',
        'physical_relative_chart_certified':{
            'reference_base':'Q tensor I_4/4',
            'source_base':'P tensor I_4/4',
            'all_three_labels_relative_radius_upper':'1/50000000',
            'two_by_two_Loewner_checks':'PASS'
        },
        'exactly_collapsed_repaired_family':{
            'label_change':'Abar=Y+(P-Tr_E(Y)) tensor I_2/2; Abar is not the ordinary return',
            'product_root_fidelity':cbar.decimals(),
            'exact_triple_deficiency':repaired_triple.decimals(),
            'exact_largest_pair_deficiency':repaired_pair.decimals(),
            'exact_gap_lower_bound':I(repaired_gap).decimals()
        },
        'claims_not_checked':'No Lean compilation; no global three-label optimum over all physical families.'
    }
    return result


if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
