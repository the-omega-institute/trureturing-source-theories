#!/usr/bin/env python3
"""Source-bearing original low/low band; no eigensolver or changed ridge.

Reuses the explicitly credited original section-116 interval kernel routine.
Adds a rational spectral-window witness and rigorous outside-window leakage.
This is one finite physical obstruction certificate, not an exponent sample.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['VECLIB_MAXIMUM_THREADS'] = '1'
import sys
sys.dont_write_bytecode = True
import hashlib
import importlib.util
import json
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
AUTHOR = REPO/'replay/mps-finite-original-116/author/check.py'
s = importlib.util.spec_from_file_location('credited_original_116', AUTHOR)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
arb, acb, acb_mat, ctx = m.arb, m.acb, m.acb_mat, m.ctx
m.GRID, m.N0, m.N1, m.ENTRY_ERROR = 576, 34, 67, '1e-75'
assert m.GRID % 3 == 0  # Required by the credited exact cyclic symmetry fill.
ctx.prec, ctx.threads = 512, 1


def norm(a):
    v = (m.adj(a)*a).trace()
    assert v.imag.contains(0)
    assert v.real >= 0
    return v.real.sqrt()


def identity(n):
    return acb_mat([[int(i == j) for j in range(n)] for i in range(n)])


def window(a, lo, hi, power):
    # h(x) = x*hi / ((x+lo)*(x+hi)), then h(x)^power.
    q = a*m.shifted_inverse(a, lo)*hi*m.shifted_inverse(a, hi)
    return q**power


def main():
    start = perf_counter()
    errors = {name: m.coefficient_error(dl, dr, nl, nr)
              for name, dl, dr, nl, nr in
              [('H',0,0,34,34),('C',1,1,67,67),('D',0,1,34,67)]}
    plus = [m.chart(0,1,k) for k in range(m.GRID)]
    minus = [m.chart(0,-1,k) for k in range(m.GRID)]
    alt = [m.chart(1,1,k) for k in range(m.GRID)]
    h = m.coefficients(plus,plus,34,34,'closed H')[0]
    b = m.coefficients(plus,minus,34,34,'closed B')[0]
    c = m.coefficients(alt,alt,67,67,'closed C')[0]
    d = m.coefficients(plus,alt,34,67,'closed D')[0]
    # The one global even-mask kernel is unsigned/64 plus a rigorous real-torus error.
    parity_error = arb(79)/216*(arb(125)/128)**((m.T-3)//4)
    # Use the real exponent (T-3)/4; the integer floor above is a larger bound.
    assert parity_error < arb('1e-1545')
    ep = acb(arb(0,parity_error.upper()),arb(0,parity_error.upper()))
    def even(a):
        return acb_mat([[a[i,j]/64+ep for j in range(a.ncols())]
                        for i in range(a.nrows())])
    a = m.hermitian((even(h)+m.hermitian(even(b)))/2)
    c, d = m.hermitian(even(c)), even(d)
    bare = norm(d)
    p_lo = (-arb(158)*m.T/3110321).exp()
    p_hi = (-arb(2)*m.T/49375).exp()
    u = arb(m.T)**(-arb(3)/2)
    # A rational certified subwindow, wholly above the *actual* p and below u.
    lo, hi = arb('3e-11'), arb('2e-9')
    assert p_hi < lo < hi < u
    qmax = hi/(lo.sqrt()+hi.sqrt())**2
    # h increases until sqrt(lo*hi), then decreases. On x<=lo or x>=hi:
    # h(x)<=alpha=hi/(2*(lo+hi)). No eigenvalues are approximated.
    alpha = hi/(2*(lo+hi))
    assert 0 < alpha < qmax < 1
    # A H_u e_0 is strictly positive on the entire real angle circle:
    # A e_0 has the triangle-inequality lower bound below, while
    # ||A(1-H_u)e_0||_infty <= sqrt(number of labels)*u.
    positive_complements = []
    for name, gram in [('null even orientation',a),('alternative',c)]:
        zero = gram.nrows()//2
        column_bound = gram[zero,zero].real
        for i in range(gram.nrows()):
            if i != zero:
                column_bound -= abs(gram[i,zero])
        loss = arb(gram.nrows()).sqrt()*u
        margin = column_bound-loss
        assert margin > 0
        positive_complements.append({'class':name,
            'constant_column_positive_lower':str(column_bound.lower()),
            'low_spectral_loss_upper':str(loss.upper()),
            'high_spectral_polynomial_positive_lower':str(margin.lower())})
    pc = arb(3098986675611904)/77883695068359375
    tau = arb(1)/100
    entropy = tau*(tau/pc).log()+(1-tau)*((1-tau)/(1-pc)).log()
    cx = arb(13814)/13819
    bad_source_upper = (-arb(m.T)/49375-(m.T//7)*entropy).exp()/cx
    records = []
    for k in (64,128,192):
        fa, fc = window(a,lo,hi,k), window(c,lo,hi,k)
        witness = norm(fa*d*fc)
        # Split D into its (lo,hi)^2 spectral rectangle and its complement.
        # Each of the two complementary rectangles has one factor <=alpha^k.
        leakage = 2*alpha**k*qmax**k*bare
        lower = (witness-leakage)/qmax**(2*k)
        assert lower < bare  # Any positive claimed lower bound must be physical.
        assert norm(fa) < arb(a.nrows()).sqrt()*qmax**k
        assert norm(fc) < arb(c.nrows()).sqrt()*qmax**k
        good_lower = lower-bad_source_upper
        records.append({'power':k,'witness_norm':str(witness),
                        'outside_window_leakage_upper':str(leakage.upper()),
                        'band_source_norm_lower':str(lower.lower()),
                        'good_pattern_band_source_norm_lower':str(good_lower.lower()),
                        'positive_margin':bool(witness>leakage),
                        'good_pattern_positive_margin':bool(good_lower>0)})
        print('Window power',k,'source lower',lower,flush=True)
    result = {
        'theory_pin':'9b09f74bd7483c8c139af469d28445f55bd98b6e',
        'T':m.T,'true_supply':[m.T],'endpoint':[0,0],
        'mask':'one global even directed-count mask',
        'central_labels':[[-34,34],[-67,67]],
        'actual_ridge_bracket':[str(p_lo),str(p_hi)],
        'polynomial_cutoff_u':str(u),'certified_subwindow':[str(lo),str(hi)],
        'qmax':str(qmax),'outside_alpha':str(alpha),
        'bare_source_norm':str(bare),'records':records,
        'positive_complementary_high_polynomials':positive_complements,
        'good_pattern_threshold':'1/100',
        'bad_source_frobenius_upper':str(bad_source_upper.upper()),
        'grid':m.GRID,'precision_bits':ctx.prec,'threads':ctx.threads,
        'entry_error':m.ENTRY_ERROR,'analytic_alias_errors':errors,
        'parity_error_upper':str(parity_error.upper()),
        'credited_kernel_code':str(AUTHOR),
        'credited_kernel_sha256':hashlib.sha256(AUTHOR.read_bytes()).hexdigest(),
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'source_hashes':{str(p.relative_to(REPO)):hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in (REPO/'docs/develop/theory').glob('STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS*.md')},
        'elapsed_seconds':perf_counter()-start,
        'scope':'Finite source-bearing low/low band only; no growing-T exponent claim.'}
    (ROOT/'low-band-certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    assert any(r['good_pattern_positive_margin'] for r in records)


if __name__ == '__main__':
    main()
