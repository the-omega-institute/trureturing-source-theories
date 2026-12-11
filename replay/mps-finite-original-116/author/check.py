#!/usr/bin/env python3
"""Bounded Arb certificate for the literal ORIGINAL one-block MPS.

All outputs stay beside this file. No asymptotic conclusion is inferred.
Run with OMP_NUM_THREADS=1 python3 -B check.py.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['VECLIB_MAXIMUM_THREADS'] = '1'
import sys
sys.dont_write_bytecode = True
import hashlib
import json
import subprocess
from pathlib import Path
from time import perf_counter
import flint
from flint import arb, acb, arb_mat, acb_mat, ctx

ROOT = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = 'f7793740bb84fe42c7b0242c5f57b55d00445f38'
T, GRID = 600000, 384
N0, N1 = 50, 90
BITS = 256
ENTRY_ERROR = '1e-39'
SCALES = list(range(0, 49, 4))


def adj(a):
    return a.conjugate().transpose()


def hermitian(a):
    return (a+adj(a))/2


def sub(a, ii, jj):
    return acb_mat([[a[i, j] for j in jj] for i in ii])


def chart(delta, sigma, k):
    theta = 2*arb.pi()*k/GRID
    return [[arb(77 if i == j else 74)/225
             + sigma*(1-delta)*(2*arb.pi()*(i-j)/3).sin()/225
             + (1+delta)*(theta+2*arb.pi()*(i+j)/3).cos()/225
             for j in range(3)] for i in range(3)]


def growth(delta, y):
    # Sum of three equally spaced sine squares is exactly 3/2.
    amp = arb(1+delta)/225
    lower = arb(8)/25-amp*(y.cosh()-1)
    assert lower > 0
    return 1+3*amp**2*y.sinh()**2/(4*lower)


def coefficient_error(dl, dr, nl, nr):
    yl = arb(4)/5 if dl == 0 else arb(2)/5
    yr = arb(4)/5 if dr == 0 else arb(2)/5
    bound = (growth(dl, yl)*growth(dr, yr))**(T//2)/3
    def alias(n, y):
        return 2*(-(GRID-n)*y).exp()/(1-(-GRID*y).exp())
    al, ar = alias(nl, yl), alias(nr, yr)
    error = bound*(al+ar+al*ar)
    assert error < arb(ENTRY_ERROR)
    return str(error.upper())


def coefficients(left, right, nl, nr, name):
    # Simultaneous shift by 2*pi/3 permutes physical indices by +2.
    endpoints = [(0, 0), (0, 1), (1, 0)]
    vals = [[[None]*GRID for _ in range(GRID)] for _ in endpoints]
    for a in range(GRID//3):
        for b in range(GRID):
            h = arb_mat([[(left[a][i][j]*right[b][i][j]).sqrt()
                          for j in range(3)] for i in range(3)])
            power = h**T/3
            for s in range(3):
                aa, bb = a+s*(GRID//3), (b+s*(GRID//3)) % GRID
                for e, (i, j) in enumerate(endpoints):
                    vals[e][aa][bb] = acb(power[(i+2*s) % 3, (j+2*s) % 3])
    out = []
    err = acb(arb(0, ENTRY_ERROR), arb(0, ENTRY_ERROR))
    for e in range(3):
        rows = [acb.dft(row) for row in vals[e]]
        vals[e] = None
        mat = acb_mat(2*nl+1, 2*nr+1)
        for j, l in enumerate(range(-nr, nr+1)):
            col = acb.dft([rows[a][l % GRID]/GRID for a in range(GRID)], inverse=True)
            for i, k in enumerate(range(-nl, nl+1)):
                # Original negative first, positive second Fourier index.
                mat[i, j] = col[k % GRID]+err
        out.append(mat)
    print('Enclosed literal physical kernels:', name, flush=True)
    return out


def shifted_inverse(a, t):
    b = acb_mat(a)
    for i in range(b.nrows()):
        b[i, i] += t
    return b.inv()


def wiener_scores(a, c, d, scales, tag):
    result = []
    for m in scales:
        t = arb(2)**(-m)
        x = shifted_inverse(a, t)*d
        score = t*(adj(d)*x*shifted_inverse(c, t)).trace()
        assert score.imag.contains(0)
        assert score.real > 0
        result.append({'m': m, 'enclosure': str(score.real),
                       'upper': str(score.real.upper())})
    print('Certified all sampled Wiener inverses:', tag, flush=True)
    return result


def integrate_upper(scores):
    # |d log Phi / d log t| <= 1, termwise and then for a positive sum.
    total = arb(0)
    for left, right in zip(scores, scores[1:]):
        gap = right['m']-left['m']
        a, b = arb(left['upper']), arb(right['upper'])
        bounds = [(arb(2)**gap-1)*a, (arb(2)**gap-1)*b,
                  2*(arb(2)**gap*a*b).sqrt()]
        total += arb(min(x.upper() for x in bounds))
    return total


def continuous_max(scores):
    bound = arb(0)
    for left, right in zip(scores, scores[1:]):
        gap = right['m']-left['m']
        a, b = arb(left['upper']), arb(right['upper'])
        up = (arb(2)**gap*a*b).sqrt()
        if up > bound:
            bound = up
    return bound


def source_hashes():
    env = {**os.environ, 'GIT_NO_LAZY_FETCH': '1', 'GIT_OPTIONAL_LOCKS': '0'}
    head = subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', 'HEAD'], env=env).decode().strip()
    result = {}
    for suffix in ('', '_CONTINUATION_I', '_CONTINUATION_II'):
        name = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS'+suffix+'.md'
        data = (REPO/name).read_bytes() if head == PIN else subprocess.check_output(
            ['git', '-C', str(REPO), 'show', PIN+':'+name], env=env)
        result[name] = hashlib.sha256(data).hexdigest()
    return result


def run():
    ctx.prec, ctx.threads = BITS, 1
    start = perf_counter()
    hashes = source_hashes()
    errors = {
        'H_and_B': coefficient_error(0, 0, N0, N0),
        'C': coefficient_error(1, 1, N1, N1),
        'F': coefficient_error(0, 1, N0, N1)}
    plus = [chart(0, 1, k) for k in range(GRID)]
    minus = [chart(0, -1, k) for k in range(GRID)]
    alt = [chart(1, 1, k) for k in range(GRID)]
    hh = coefficients(plus, plus, N0, N0, 'H++')
    bb = coefficients(plus, minus, N0, N0, 'H+-')
    cc = coefficients(alt, alt, N1, N1, 'C')
    ff = coefficients(plus, alt, N0, N1, 'D+')

    # Closed endpoints: exact orientation reduction. Odd source is zero.
    ac = hermitian((hh[0]+hermitian(bb[0]))/2)
    cclosed = hermitian(cc[0])
    dclosed = ff[0]
    closed_scores = wiener_scores(ac, cclosed, dclosed, SCALES, 'closed endpoints')
    # Ordered open endpoints. Both null circles remain in the SAME sector.
    n = 2*N0+1
    ao = acb_mat(2*n, 2*n)
    for i in range(n):
        for j in range(n):
            ao[i, j] = hh[1][i, j]/2
            ao[n+i, n+j] = hh[2][i, j]/2
            ao[i, n+j] = bb[1][i, j]/2
            ao[n+j, i] = bb[1][i, j].conjugate()/2
    ao = hermitian(ao)
    co = hermitian(cc[1])
    do = acb_mat([[ff[1 if i < n else 2][i % n, j]/arb(2).sqrt()
                   for j in range(2*N1+1)] for i in range(2*n)])
    open_scores = wiener_scores(ao, co, do, SCALES, 'open endpoints, both orientations')

    # All 3 closed and all 6 ordered open sectors, transported by S_3.
    last = SCALES[-1]
    low_tail = arb(9*(2*N1+1))*arb(2)**(-last)
    k_upper = 3*integrate_upper(closed_scores)+6*integrate_upper(open_scores)+low_tail
    tail0 = 2*growth(0, arb(4)/5)**T*(-2*(N0+1)*arb(4)/5).exp()
    tail1 = 2*growth(1, arb(2)/5)**T*(-2*(N1+1)*arb(2)/5).exp()
    bayes_upper = 4*k_upper+(tail0+tail1)/2
    assert bayes_upper < arb('1e-10')
    p_lo = (-arb(158)*T/3110321).exp()
    p_hi = (-arb(2)*T/49375).exp()
    assert arb(2)**(-44) < p_lo
    assert bayes_upper < 2000*p_lo

    # The requested ORIGINAL even/closed central coefficient source, not the
    # enlarged unpinched Fourier truncation above. One global parity mask.
    n0, n1 = (T+17999)//18000, (T+8999)//9000
    ii, jj = list(range(N0-n0, N0+n0+1)), list(range(N1-n1, N1+n1+1))
    parity_error = arb(79)/216*(arb(125)/128)**(arb(T-3)/4)
    perr = acb(arb(0, str(parity_error.upper())), arb(0, str(parity_error.upper())))
    def even_matrix(a, rows, cols):
        b = sub(a, rows, cols)/64
        for i in range(b.nrows()):
            for j in range(b.ncols()):
                b[i, j] += perr
        return b
    ae = hermitian((even_matrix(hh[0], ii, ii)+hermitian(even_matrix(bb[0], ii, ii)))/2)
    ce = hermitian(even_matrix(cc[0], jj, jj))
    de = even_matrix(ff[0], ii, jj)
    even_scores = wiener_scores(ae, ce, de, list(range(0, 45, 4)), 'original even/closed central source')
    even_max = continuous_max(even_scores)
    assert even_max < arb('1e-14')
    assert even_max < p_lo/5
    star = adj(de)
    t00, t10, t01, t11 = [(star*x).trace().real for x in
                         (de, ae*de, de*ce, ae*de*ce)]
    margin = t11-p_hi*(t10+t01)
    assert margin > 0
    source_lower = margin/(ae.trace().real*ce.trace().real)
    assert source_lower > 0
    result = {
        'status': 'PASS: finite original physical theorem only; asymptotic W5 remains open',
        'pin': PIN, 'source_sha256': hashes,
        'python': sys.version.split()[0], 'python_flint': flint.__version__,
        'arb_bits': BITS, 'threads': 1, 'T': T, 'true_supply': [T],
        'h': 1, 'r': '1/75', 'stationary_squared_factor_per_endpoint': '1/3',
        'null_orientation_masses': ['1/2', '1/2'], 'alternative_merged_mass': '1',
        'independent_priors': 'probability Haar on the original physical circles',
        'full_physical_endpoint_multiplicities': {'closed': 3, 'ordered_open': 6},
        'unpinched_fourier_cutoffs': [N0, N1], 'grid': GRID,
        'entry_error': ENTRY_ERROR, 'analytic_alias_bounds': errors,
        'closed_wiener_samples': closed_scores, 'open_wiener_samples': open_scores,
        'all_sector_unintegrated_low_tail_upper': str(low_tail.upper()),
        'all_sector_K_of_truncated_states_upper': str(k_upper.upper()),
        'physical_positive_deletion_trace_upper': [str(tail0.upper()), str(tail1.upper())],
        'actual_unpinched_Haar_Bayes_error_upper': str(bayes_upper.upper()),
        'actual_unpinched_Haar_Bayes_error_strict_bound': '1e-10',
        'comparison_to_original_pair_rate': 'Bayes upper < 2000*exp(-E_pair(1)*600000)',
        'original_p_enclosure': [str(p_lo), str(p_hi)],
        'original_even_closed': {
            'endpoints': 'all (v,v), v=0,1,2', 'global_mask': [0]*9,
            'original_cutoffs': [n0, n1], 'parity_kernel_error': str(parity_error.upper()),
            'wiener_samples': even_scores, 'continuous_wiener_upper': str(even_max.upper()),
            'continuous_range': 'original exp(-E_pair(1)*T) <= t <= 1',
            'bound_relative_to_original_p': '< p/5',
            'both_original_spectral_projections': 'Phi_projected <= Phi_unprojected; no substituted ridge',
            'deep_low_low': 'same upper applies to the actual p<lambda,mu<T^(-3/2) subsum',
            'positive_source_moments': list(map(str, [t00, t10, t01, t11])),
            'above_ridge_source_moment_margin': str(margin),
            'above_ridge_squared_source_lower': str(source_lower)},
        'unproved': 'uniform asymptotic low/low energy over sectors and scales; no new full-floor interval',
        'elapsed_seconds': round(perf_counter()-start, 3),
        'check_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (ROOT/'check-result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(result['status'], flush=True)
    print('Original full physical Haar Bayes error upper:', bayes_upper.upper(), flush=True)
    print('Original even/closed continuous Wiener upper:', even_max.upper(), flush=True)
    return result


if __name__ == '__main__':
    run()
