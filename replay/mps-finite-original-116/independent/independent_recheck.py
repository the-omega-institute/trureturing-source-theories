#!/usr/bin/env python3
"""Independent, bounded review: physical-frame construction and shifted-grid Arb.

No author code is imported. Only author result balls are read for comparison.
All files produced by this script stay in the assigned audit directory.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['VECLIB_MAXIMUM_THREADS'] = '1'
import sys
sys.dont_write_bytecode = True
import json
import hashlib
import resource
from pathlib import Path
from time import monotonic
from flint import arb, acb, arb_mat, acb_mat, ctx

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent/'mps'
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
T, G, N0, N1 = 600000, 400, 50, 90
ctx.prec, ctx.threads = 256, 1
ALPHA, BETA = arb(1)/7, arb(2)/11
RADIUS = '1e-41'


def star(a):
    return a.conjugate().transpose()


def sym(a):
    return (a+star(a))/2


def frame_matrix(theta, delta, sigma):
    # Original real O(2) frame, not the submitted Laurent implementation.
    u = [(arb(2)/3).sqrt()*(2*arb.pi()*i/3).cos() for i in range(3)]
    v = [-(arb(2)/3).sqrt()*(2*arb.pi()*i/3).sin() for i in range(3)]
    beta = theta/2-sigma*arb.pi()/4
    x = [beta.cos()*u[i]+beta.sin()*v[i] for i in range(3)]
    y = [sigma*(-beta.sin()*u[i]+beta.cos()*v[i]) for i in range(3)]
    return [[arb(1)/3+(arb(int(i == j))-arb(1)/3)/75
             +(x[i]*y[j]+delta*y[i]*x[j])/75
             for j in range(3)] for i in range(3)]


def growth(delta):
    y = arb(4)/5 if delta == 0 else arb(2)/5
    b = arb(delta+1)/225
    m = arb(8)/25-b*(y.cosh()-1)
    assert m > 0
    return y, 1+3*b*b*y.sinh()**2/(4*m)


def alias_bound(dl, dr, nl, nr):
    yl, ll = growth(dl)
    yr, lr = growth(dr)
    # Two sums over nonzero integer grid translates; shifted origins have
    # phases of modulus one and hence do not increase either alias sum.
    left = 2*(-(G-nl)*yl).exp()/(1-(-G*yl).exp())
    right = 2*(-(G-nr)*yr).exp()/(1-(-G*yr).exp())
    value = (ll*lr)**(T//2)/3*(left+right+left*right)
    assert value < arb(RADIUS)
    return value


def kernels(left, right, nl, nr, tag):
    # Evaluate EVERY shifted torus point: no C3 grid copying or zeroing.
    endpoints = [(0, 0), (0, 1), (1, 0)]
    values = [[[None]*G for _ in range(G)] for _ in endpoints]
    for a in range(G):
        for b in range(G):
            transfer = arb_mat([[(left[a][i][j]*right[b][i][j]).sqrt()
                                 for j in range(3)] for i in range(3)])
            p = transfer**T
            for e, (i, j) in enumerate(endpoints):
                values[e][a][b] = acb(p[i, j]/3)
    output = []
    error = acb(arb(0, RADIUS), arb(0, RADIUS))
    for e in range(len(endpoints)):
        # Reverse the submitted transform order. Inverse first (normalized),
        # forward second (explicitly divided by G), then remove grid origins.
        first = [acb.dft([values[e][a][b] for a in range(G)], inverse=True)
                 for b in range(G)]
        values[e] = None
        result = acb_mat(2*nl+1, 2*nr+1)
        for i, k in enumerate(range(-nl, nl+1)):
            row = acb.dft([first[b][k % G] for b in range(G)])
            for j, l in enumerate(range(-nr, nr+1)):
                phase = acb(0, 2*arb.pi()*(k*ALPHA-l*BETA)/G).exp()
                result[i, j] = row[l % G]*phase/G+error
        output.append(result)
    print('independent direct shifted-grid kernel', tag, flush=True)
    return output


def restrict(a, n, m):
    ni, nj = (a.nrows()-1)//2, (a.ncols()-1)//2
    return acb_mat([[a[i+ni, j+nj] for j in range(-m, m+1)]
                    for i in range(-n, n+1)])


def score(a, c, d, m):
    t = arb(2)**(-m)
    at, ct = acb_mat(a), acb_mat(c)
    for i in range(at.nrows()):
        at[i, i] += t
    for j in range(ct.nrows()):
        ct[j, j] += t
    # Solve rather than explicitly form both submitted inverses.
    left = at.solve(d)
    right = ct.solve(star(d))
    value = t*(left*right).trace()
    assert value.imag.contains(0) and value.real > 0
    return value.real


def independent_scalar_bounds(author):
    # Independent interval reconstruction from every saved endpoint ball,
    # using its *upper endpoint*, not a rounded decimal midpoint.
    def integration(samples):
        total = arb(0)
        for i in range(1, len(samples)):
            x, y = samples[i-1], samples[i]
            u, v = arb(x['enclosure']).upper(), arb(y['enclosure']).upper()
            ratio = arb(2)**(y['m']-x['m'])
            options = [(ratio-1)*u, (ratio-1)*v, 2*(ratio*u*v).sqrt()]
            total += min(z.upper() for z in options)
        return total
    closed_integral = integration(author['closed_wiener_samples'])
    open_integral = integration(author['open_wiener_samples'])
    low = arb(9*181)/arb(2)**48
    k = 3*closed_integral+6*open_integral+low
    maxima = []
    samples = author['original_even_closed']['wiener_samples']
    for x, y in zip(samples[:-1], samples[1:]):
        u, v = arb(x['enclosure']).upper(), arb(y['enclosure']).upper()
        maxima.append((arb(2)**(y['m']-x['m'])*u*v).sqrt())
    continuous = max(x.upper() for x in maxima)
    tau, pointwise = [], []
    for delta, n in ((0, N0), (1, N1)):
        y, ell = growth(delta)
        tau.append(2*ell**T*(-2*(n+1)*y).exp())
        pointwise.append(4*ell**T*(-2*(n+1)*y).exp()/(1-(-2*y).exp()))
    p_low = (-arb(158)*T/3110321).exp()
    p_high = (-arb(2)*T/49375).exp()
    assert arb(2)**(-44) < p_low
    assert continuous < p_low/5
    assert k < arb('1.250661e-11')
    assert 4*k+(tau[0]+tau[1])/2 < arb('5.003e-11')
    r0, r1 = 32*101*k+2*pointwise[0], 16*181*k+2*pointwise[1]
    assert r0 < arb('4.043e-8') and r1 < arb('3.622e-8')
    assert arb('2.05e-8') < 400000*p_low
    return dict(closed_integral=str(closed_integral), open_integral=str(open_integral),
                rank_tail=str(low), k_upper=str(k.upper()),
                even_continuous_upper=str(continuous),
                trace_tails=list(map(str, tau)), pointwise_tails=list(map(str, pointwise)),
                frame_bounds=list(map(str, (r0, r1))),
                p_enclosure=list(map(str, (p_low, p_high))))


def main():
    start = monotonic()
    author = json.loads((SOURCE/'check-result.json').read_text())
    scalar = independent_scalar_bounds(author)
    origins = [ALPHA, BETA]
    grids = []
    for origin in origins:
        grid = {}
        for delta, sigma in ((0, 1), (0, -1), (1, 1)):
            grid[delta, sigma] = [frame_matrix(2*arb.pi()*(j+origin)/G, delta, sigma)
                                 for j in range(G)]
        grids.append(grid)
    errors = {}
    computed = []
    for dl, sl, dr, sr, nl, nr, tag in (
        (0, 1, 0, 1, N0, N0, 'H'), (0, 1, 0, -1, N0, N0, 'B'),
        (1, 1, 1, 1, N1, N1, 'C'), (0, 1, 1, 1, N0, N1, 'F')):
        errors[tag] = str(alias_bound(dl, dr, nl, nr))
        computed.append(kernels(grids[0][dl, sl], grids[1][dr, sr], nl, nr, tag))
    h, b, c, f = computed
    closed_a, closed_c, closed_d = sym((h[0]+sym(b[0]))/2), sym(c[0]), f[0]
    n = 2*N0+1
    open_a = acb_mat(2*n, 2*n)
    open_d = acb_mat(2*n, 2*N1+1)
    for i in range(n):
        for j in range(n):
            open_a[i, j] = h[1][i, j]/2
            open_a[n+i, n+j] = h[2][i, j]/2
            open_a[i, n+j] = b[1][i, j]/2
            open_a[n+j, i] = b[1][i, j].conjugate()/2
        for j in range(2*N1+1):
            open_d[i, j] = f[1][i, j]/arb(2).sqrt()
            open_d[n+i, j] = f[2][i, j]/arb(2).sqrt()
    open_a, open_c = sym(open_a), sym(c[1])
    comparisons = []
    for label, a, cc, d in (('closed', closed_a, closed_c, closed_d),
                             ('open', open_a, open_c, open_d)):
        for m in (0, 8, 48):
            value = score(a, cc, d, m)
            target = next(s for s in author[label+'_wiener_samples'] if s['m'] == m)
            assert value.overlaps(arb(target['enclosure']))
            comparisons.append(dict(sector=label, m=m, independent=str(value), overlap=True))
    # A single global even-count mask, no local parity reset. Apply its real
    # kernel error after obtaining independent unsigned Fourier coefficients.
    parity = arb(79)/216*(arb(125)/128)**(arb(T-3)/4)
    eps = acb(arb(0, str(parity.upper())), arb(0, str(parity.upper())))
    def even(a, nl, nr):
        out = restrict(a, nl, nr)/64
        for i in range(out.nrows()):
            for j in range(out.ncols()):
                out[i, j] += eps
        return out
    ae = sym((even(h[0], 34, 34)+sym(even(b[0], 34, 34)))/2)
    ce, de = sym(even(c[0], 67, 67)), even(f[0], 34, 67)
    for m in (12, 16, 44):
        value = score(ae, ce, de, m)
        target = next(s for s in author['original_even_closed']['wiener_samples'] if s['m'] == m)
        assert value.overlaps(arb(target['enclosure']))
        comparisons.append(dict(sector='original_even_closed', m=m,
                                independent=str(value), overlap=True))
    moments = [(star(de)*x).trace().real for x in (de, ae*de, de*ce, ae*de*ce)]
    for actual, target in zip(moments, author['original_even_closed']['positive_source_moments']):
        assert actual.overlaps(arb(target))
    margin = moments[3]-(-arb(2)*T/49375).exp()*(moments[1]+moments[2])
    lower = margin/(ae.trace().real*ce.trace().real)
    assert margin > arb('2.17163485262027e-27')
    assert lower > arb('1.44099e-21')
    result = dict(status='PASS', bits=ctx.prec, threads=ctx.threads,
                  grid=G, left_origin='2*pi/(7*400)', right_origin='4*pi/(11*400)',
                  physical_construction='Original real frames in 1-perp; direct full torus, no symmetry copying',
                  scalar_reconstruction=scalar, independent_alias_bounds=errors,
                  comparisons=comparisons, positive_source_moments=list(map(str, moments)),
                  source_margin=str(margin), above_ridge_source_lower=str(lower),
                  seconds=monotonic()-start,
                  max_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  input_sha256={name:hashlib.sha256((SOURCE/name).read_bytes()).hexdigest()
                                for name in ('proof.txt','check.py','derive_bounds.py','check-result.json')},
                  checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (ROOT/'independent-result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
