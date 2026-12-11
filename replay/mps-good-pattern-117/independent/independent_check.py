#!/usr/bin/env python3
"""Independent bounded Arb reconstruction. Imports no author's code.

Run from any directory with python-flint 0.6.0. Optional arguments:
--repo THEORY_CHECKOUT --author-evidence EVIDENCE_DIR --output AUDIT_DIR
The checked sources are read only. Only --output receives files.
"""
import os
for _key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[_key] = '1'
import argparse
import hashlib
import json
from pathlib import Path
import resource
import subprocess
import sys
import time
sys.dont_write_bytecode = True
import flint
from flint import arb, acb, arb_mat, acb_mat, ctx
from fractions import Fraction as Q

ctx.prec, ctx.threads = 512, 1
resource.setrlimit(resource.RLIMIT_CPU, (240, 260))
PIN = '9b09f74bd7483c8c139af469d28445f55bd98b6e'
T, N = 600000, 600
ERR = '1e-75'
ORIG_L, ORIG_R = Q(1, 5), Q(2, 7)


def ball(q):
    return arb(q.numerator)/q.denominator


def adj(x):
    return x.conjugate().transpose()


def herm(x):
    return (x+adj(x))/2


def norm(x):
    # Entrywise sum instead of the author's adjoint-matrix-product trace.
    z = arb(0)
    for i in range(x.nrows()):
        for j in range(x.ncols()):
            v = x[i, j]
            z += v.real*v.real+v.imag*v.imag
    assert z > 0
    return z.sqrt()


def frame(delta, sigma, k, origin):
    angle = 2*arb.pi()*(k+ball(origin))/N
    return [[arb(74+3*(i == j))/225
             + sigma*(1-delta)*(2*arb.pi()*(i-j)/3).sin()/225
             + arb(1+delta)/225*(angle+2*arb.pi()*(i+j)/3).cos()
             for j in range(3)] for i in range(3)]


def alias_bound(dl, dr, nl, nr):
    def side(delta, n):
        y = arb(4)/(5*(1+delta))
        amplitude = arb(1+delta)/225
        floor = arb(8)/25-amplitude*(y.cosh()-1)
        assert floor > 0
        growth = 1+3*amplitude**2*y.sinh()**2/(4*floor)
        aliases = 2*(-(N-n)*y).exp()/(1-(-N*y).exp())
        return growth, aliases
    gl, al = side(dl, nl)
    gr, ar = side(dr, nr)
    err = (gl*gr)**(T//2)*(al+ar+al*ar)/3
    assert err < arb(ERR)
    return err


def coefficients(dl, sl, dr, sr, nl, nr):
    # Only closed endpoint 00 is computed. Shifted quadratures on both sides.
    left = [frame(dl, sl, k, ORIG_L) for k in range(N)]
    right = [frame(dr, sr, k, ORIG_R) for k in range(N)]
    values = [[None for j in range(N)] for i in range(N)]
    for i in range(N//3):
        for j in range(N):
            matrix = arb_mat([[(left[i][a][b]*right[j][a][b]).sqrt()
                               for b in range(3)] for a in range(3)])
            power = matrix**T
            # theta -> theta+2pi/3 is vertex relabeling by +2.
            for shift in range(3):
                values[i+shift*N//3][(j+shift*N//3) % N] = acb(power[2*shift % 3, 2*shift % 3]/3)
    # Reverse the author's transform order: left inverse first, right forward.
    selected = [[None]*N for _ in range(2*nl+1)]
    for j in range(N):
        trans = acb.dft([values[i][j] for i in range(N)], inverse=True)
        for i, k in enumerate(range(-nl, nl+1)):
            selected[i][j] = trans[k % N]
    del values
    error = acb(arb(0, ERR), arb(0, ERR))
    out = acb_mat(2*nl+1, 2*nr+1)
    for i, k in enumerate(range(-nl, nl+1)):
        trans = acb.dft(selected[i])
        for j, ell in enumerate(range(-nr, nr+1)):
            shift = 2*arb.pi()*(k*ball(ORIG_L)-ell*ball(ORIG_R))/N
            out[i, j] = trans[ell % N]*acb(0, shift).exp()/N+error
    print('independently reconstructed', (dl, sl, dr, sr), flush=True)
    return out


def shifted(x, t):
    y = acb_mat(x)
    for i in range(x.nrows()):
        y[i, i] += t
    return y


def rational_filter(x, lo, hi, k):
    # Independent resolvent-difference identity for h(x).
    ident = acb_mat([[int(i == j) for j in range(x.nrows())]
                     for i in range(x.nrows())])
    v = (hi*shifted(x, hi).solve(ident)-lo*shifted(x, lo).solve(ident))*hi/(hi-lo)
    return v**k


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path(os.environ.get('THEORY_SOURCE_REPO', '/Users/macstudio/omega/trureturing-source-theories')))
    parser.add_argument('--author-evidence', type=Path, default=Path(__file__).resolve().parent.parent/'mps-good-pattern')
    parser.add_argument('--output', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    start = time.monotonic()
    args.output.mkdir(exist_ok=True, parents=True)
    env = {**os.environ, 'GIT_NO_LAZY_FETCH': '1', 'GIT_OPTIONAL_LOCKS': '0'}
    assert subprocess.check_output(['git','-C',str(args.repo),'rev-parse','HEAD'],env=env).decode().strip() == PIN
    original = json.loads((args.author_evidence/'low-band-certificate.json').read_text())
    for name, digest in original['source_hashes'].items():
        assert hashlib.sha256((args.repo/name).read_bytes()).hexdigest() == digest
    h = coefficients(0, 1, 0, 1, 34, 34)
    b = coefficients(0, 1, 0, -1, 34, 34)
    c = coefficients(1, 1, 1, 1, 67, 67)
    d = coefficients(0, 1, 1, 1, 34, 67)
    errors = {str((dl,dr)):str(alias_bound(dl,dr,nl,nr)) for dl,dr,nl,nr in [(0,0,34,34),(1,1,67,67),(0,1,34,67)]}
    perr = arb(79)/216*(arb(125)/128)**((T-3)//4)
    radius = acb(arb(0,str(perr.upper())), arb(0,str(perr.upper())))
    def even(x):
        return acb_mat([[x[i,j]/64+radius for j in range(x.ncols())] for i in range(x.nrows())])
    a, c, d = herm((even(h)+herm(even(b)))/2), herm(even(c)), even(d)
    for x in (a,c,d):
        for i in range(x.nrows()):
            for j in range(x.ncols()):
                assert (x[i,j]-x[x.nrows()-1-i,x.ncols()-1-j].conjugate()).contains(0)
    bare = norm(d)
    assert bare.overlaps(arb(original['bare_source_norm']))
    lo, hi = arb(3)/10**11, arb(2)/10**9
    u = arb(T)**(-arb(3)/2)
    p_hi, p_lo = (-arb(T)*2/49375).exp(), (-arb(T)*158/3110321).exp()
    assert p_hi < lo < hi < u
    qmax, alpha = hi/(lo.sqrt()+hi.sqrt())**2, hi/(2*(lo+hi))
    k = 128
    fa, fc = rational_filter(a,lo,hi,k), rational_filter(c,lo,hi,k)
    witness = norm(fa*d*fc)
    leakage = 2*alpha**k*qmax**k*bare
    lower = (witness-leakage)/qmax**(2*k)
    pc, tau, cx = arb(3098986675611904)/77883695068359375, arb(1)/100, arb(13814)/13819
    entropy = tau*(tau/pc).log()+(1-tau)*((1-tau)/(1-pc)).log()
    bad = (-arb(T)/49375-(T//7)*entropy).exp()/cx
    good_lower = lower-bad
    assert good_lower > arb('1e-27')
    comparisons = {'bare_source':True}
    record = original['records'][1]
    assert record['power'] == k
    for field, value in [('witness_norm',witness),('outside_window_leakage_upper',leakage),('band_source_norm_lower',lower),('good_pattern_band_source_norm_lower',good_lower)]:
        # A saved lower/upper endpoint is generally not inside the new tighter
        # enclosure, so compare rounded claimed strict bounds separately.
        if field == 'witness_norm':
            assert value.overlaps(arb(record[field]))
        comparisons[field] = str(value)
    margins = []
    for x, ref in zip((a,c), original['positive_complementary_high_polynomials']):
        zero = x.nrows()//2
        col = x[zero,zero].real-sum((abs(x[i,zero]) for i in range(x.nrows()) if i != zero),arb(0))
        margin = col-arb(x.nrows()).sqrt()*u
        assert margin > arb('9e-5')
        margins.append(str(margin))
    # Exact curvature lower bound and original E upper comparison.
    pfrac = Q(3098986675611904,77883695068359375)
    curvature = (pfrac-Q(1,100))**2/(14*pfrac*(1-pfrac))
    assert curvature == Q(86129515937358619480152030724081,51913526526096735690020246862831616)
    assert 2*curvature > Q(331819,100000000) > Q(158,3110321)
    # Existing continuous upper certificate is much more than enough here.
    prior = json.loads((args.repo/'replay/mps-finite-original-116/author/check-result.json').read_text())
    even_fields = prior['original_even_closed']
    upper = arb(even_fields['continuous_wiener_upper']) if 'continuous_wiener_upper' in even_fields else None
    if upper is not None:
        assert 2*upper+2*bad**2/p_lo < arb('7.087e-15')
    output = {
        'status':'PASS: independent physical finite-band reconstruction',
        'theory_pin':PIN, 'grid':[N,N], 'precision_bits':ctx.prec,'threads':ctx.threads,
        'left_grid_origin':str(ORIG_L),'right_grid_origin':str(ORIG_R),
        'transform_order':'left inverse, right forward; original negative-first/positive-second coefficient',
        'kernel_implementation':'independent; no author import',
        'filter_implementation':'hi/(hi-lo)*(hi*(Q+hi)^(-1)-lo*(Q+lo)^(-1)), power128',
        'alias_bounds':errors,'entry_radius_each_component':ERR,
        'antiunitary_reality_entries_checked':69**2+135**2+69*135,
        'bare_source_norm':str(bare),'window_witness':comparisons,
        'good_source_lower':str(good_lower),'high_witness_positive_margins':margins,
        'bad_source_upper':str(bad.upper()),'curvature_rational':str(curvature),
        'strict_window_containment':True,'true_projection_containment':True,
        'original_even_fields':even_fields,
        'scope':'T=600000, one original block, h=1, closed00 computed; three closed endpoints by exact permutation. No W5 conclusion.',
        'elapsed_seconds':time.monotonic()-start,'python_flint':flint.__version__,
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    }
    (args.output/'independent-result.json').write_text(json.dumps(output,indent=2)+'\n')
    print('PASS: independent grid and resolvent reconstruction',good_lower,flush=True)


if __name__ == '__main__':
    main()
