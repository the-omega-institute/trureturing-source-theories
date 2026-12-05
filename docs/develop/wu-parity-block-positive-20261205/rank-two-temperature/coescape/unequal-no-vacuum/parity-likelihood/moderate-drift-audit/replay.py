#!/usr/bin/env python3
"""Independent numerical checks; no proof, builds, or external writes."""
import hashlib
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.stats import binom

mp.mp.dps = 70
P = mp.mpf(16) / 21
V = P * (1 - P)
LAM = mp.log(4)
TAU = mp.log(3) - P * LAM
M = mp.mpf(7) / 9


def pmf_log(n, t, p):
    return (mp.loggamma(n + 1) - mp.loggamma(t + 1)
            - mp.loggamma(n - t + 1) + t * mp.log(p)
            + (n - t) * mp.log1p(-p))


def weighted_binomial(n, p, cutoff, slope):
    """E min(1, exp(slope*(cutoff-Z))); both sums start at the cutoff.

    For the lower tail, all terms beyond J are bounded by r0^(J+1)/(1-r0).
    J is chosen to make this at most 1e-20 times the cutoff mass.
    This avoids subtracting near-equal CDFs or underflowing tilted tails.
    """
    t = int(mp.floor(cutoff))
    if t < 0:
        val = mp.exp(slope * cutoff + n * mp.log(1 - p + p * mp.exp(-slope)))
        return float(val), None
    if t >= n:
        return 1.0, None
    f = float(mp.exp(pmf_log(n, t, p)))
    p_float = float(p)
    r0 = float(mp.mpf(t) * (1 - p) / ((n - t + 1) * p))
    if r0 < 1 - 1e-8:
        if r0 == 0:
            count = 0
        else:
            count = min(t, int(math.ceil((math.log(1e-20 * (1-r0))) / math.log(r0))))
        index = np.arange(count, dtype=np.float64)
        ratios = (t-index) * ((1-p_float)/p_float) / (n-t+index+1)
        relative_left = 1 + float(np.cumprod(ratios).sum())
        left = f * relative_left
    else:
        left = float(binom.cdf(t, n, p_float))
        relative_left = left/f if f else math.inf
    relative_right = 0.0
    term = 1.0
    first_damped_ratio = (n-t)/(t+1) * p_float/(1-p_float) * math.exp(-float(slope))
    if first_damped_ratio > 0.5:
        raise ValueError('Replay requires a cutoff at which geometric damping is at most 1/2.')
    for h in range(1, min(100, n-t)+1):
        term *= (n-t-h+1)/(t+h) * p_float/(1-p_float) * math.exp(-float(slope))
        relative_right += term
    relative_right *= float(mp.exp(slope * (cutoff-t)))
    return left + f * relative_right, {
        'cutoff': t,
        'relative_left': relative_left,
        'relative_right': relative_right,
        'cutoff_mass': f,
    }


def parameters(ncopy, k, aa, phase=False):
    sigma = TAU/((2 if phase else 1)*k) + LAM*mp.sqrt(V)*aa/((2 if phase else 1)*k*mp.sqrt(ncopy))
    if phase:
        delta = mp.exp(-sigma*ncopy)
        rare = mp.mpf(2)/3 * mp.sin(delta/6)**2
        overlap = (2*mp.cos(delta/3)-1)**2/9
        av, bv, cv, dv = mp.mpf(2)/3, mp.mpf(1)/6, (1-rare)/2, rare
    else:
        epsilon = mp.exp(-sigma*ncopy)
        overlap = mp.mpf(1)/9
        av, bv, cv, dv = (2-epsilon)/3, (1+epsilon)/6, (3-epsilon)/6, epsilon/3
    mass_common = av*(1-overlap) + bv*(1+overlap)
    mass_rare = av*overlap + bv*(1-overlap)
    pp = av*(1-overlap)/mass_common
    qq = av*overlap/mass_rare
    return av, bv, cv, dv, mass_common, mass_rare, pp, qq


def layer(ncopy, layer_index, par, details=False):
    av, bv, cv, dv, mc, mr, pp, qq = par
    n = ncopy-layer_index
    slope = mp.log(av/bv)
    log_mu = n*mp.log(cv) + layer_index*mp.log(dv)
    unconditioned_cutoff = (log_mu - ncopy*mp.log(bv))/slope
    expectation = 0.0
    conditional = []
    for rare_successes in range(layer_index+1):
        value, data = weighted_binomial(n, pp, unconditioned_cutoff-rare_successes, slope)
        weight = float(mp.binomial(layer_index, rare_successes)*qq**rare_successes*(1-qq)**(layer_index-rare_successes))
        expectation += weight*value
        if details:
            conditional.append({'rare_successes': rare_successes, 'expectation': value, **(data or {})})
    log_prefactor_over_mn = (mp.loggamma(ncopy+1)-mp.loggamma(layer_index+1)
                              -mp.loggamma(n+1)+n*mp.log(mc)+layer_index*mp.log(mr)-ncopy*mp.log(M))
    return expectation, float(log_prefactor_over_mn), conditional


def moderate_checks():
    result = []
    for phase in [False, True]:
        for k in [1, 3]:
            for multiple in [0.5, 2.0, 5.0]:
                for ncopy in [10000, 1000000, 100000000]:
                    aa = mp.sqrt(multiple*mp.log(ncopy))
                    par = parameters(ncopy, k, aa, phase)
                    expectation, log_pref, conditional = layer(ncopy, k, par, True)
                    reference = float(mp.exp(-aa**2/2)/(mp.sqrt(2*mp.pi)*aa))
                    n = ncopy-k
                    bb = float(aa/mp.sqrt(n*V))
                    ref_f = float(mp.exp(-aa**2/2)/mp.sqrt(2*mp.pi*n*V))
                    center = n*P-aa*mp.sqrt(n*V)
                    row = {
                        'path': 'phase_flattened' if phase else 'mixing',
                        'k': k, 'a_squared_over_log_N': multiple, 'N': ncopy,
                        'expectation_over_Mills': expectation/reference,
                        'layer_over_claim': math.exp(log_pref-k*math.log(ncopy)-k*math.log(2/7)+math.lgamma(k+1))*expectation/reference,
                        'conditional_over_Mills': [r['expectation']/reference for r in conditional],
                        'stirling_ratios': [r['cutoff_mass']/ref_f for r in conditional],
                        'left_sum_times_b_over_f': [r['relative_left']*bb for r in conditional],
                        'right_over_f': [r['relative_right'] for r in conditional],
                        'cutoff_shifts': [float(mp.mpf(r['cutoff'])-center) for r in conditional],
                    }
                    assert all(math.isfinite(x) and x > 0 for x in row['conditional_over_Mills'])
                    assert max(row['right_over_f']) < 4
                    if ncopy == 100000000:
                        assert max(abs(x-1) for x in row['stirling_ratios']) < 0.04
                        assert abs(row['layer_over_claim']-1) < 0.15
                    result.append(row)
    return result


def crossover_checks():
    result = []
    for phase in [False, True]:
        for k in [1, 2, 3]:
            for cc in [0.0, -2*math.log(7*k*math.sqrt(math.pi))]:
                for ncopy in [10000, 1000000, 100000000]:
                    aa = mp.sqrt(2*mp.log(ncopy)-mp.log(mp.log(ncopy))+cc)
                    par = parameters(ncopy, k, aa, phase)
                    normalized_layers = []
                    for j in range(k+1):
                        expectation, log_pref, _ = layer(ncopy, j, par)
                        normalized_layers.append(math.exp(log_pref-(k-1)*math.log(ncopy))*expectation)
                    lower = (2/7)**(k-1)/math.factorial(k-1)
                    upper = (2/7)**k/math.factorial(k)*math.exp(-cc/2)/math.sqrt(4*math.pi)
                    row = {'path': 'phase_flattened' if phase else 'mixing', 'k': k, 'c': cc, 'N': ncopy,
                           'normalized_retained_0_to_k': sum(normalized_layers), 'claimed_limit': lower+upper,
                           'kth_over_previous': normalized_layers[k]/normalized_layers[k-1],
                           'limit_kth_over_previous': upper/lower}
                    if ncopy == 100000000:
                        assert abs(sum(normalized_layers)/(lower+upper)-1) < 0.1
                    result.append(row)
    return result


def tensor(a, ncopy):
    val = np.array([[1.0]])
    for _ in range(ncopy):
        val = np.kron(val, a)
    return val


def overlap(a, b):
    av, au = np.linalg.eigh(a)
    bv, bu = np.linalg.eigh(b)
    weights = np.abs(au.conj().T@bu)**2
    return float((np.minimum(av[:, None], bv[None, :])*weights).sum())


def risk(a, b):
    return float((np.trace(a).real+np.trace(b).real-np.abs(np.linalg.eigvalsh(a-b)).sum())/4)


def phase_checks():
    vplus = np.ones(3)/math.sqrt(3)
    null = np.eye(3)/6 + np.outer(vplus,vplus)/2
    result = []
    for delta in [0.2, 0.05, 0.01, 0.001]:
        alternative = np.array([[2,-np.exp(1j*delta),1],[-np.exp(-1j*delta),2,1],[1,1,2]], dtype=complex)/6
        rare_vector = np.array([np.exp(1j*delta/3),np.exp(-1j*delta/3),-1])/math.sqrt(3)
        dv = 2/3*math.sin(delta/6)**2
        cv = (1-dv)/2
        flattened = cv*np.eye(3)+(dv-cv)*np.outer(rare_vector,rare_vector.conj())
        residual = np.linalg.norm(alternative@rare_vector-dv*rare_vector)
        assert residual < 1e-14
        assert abs(np.trace(alternative@alternative).real-0.5) < 1e-14
        eigs = np.linalg.eigvalsh(alternative)
        eta = max(abs(eigs[1:]/cv-1))
        assert eta < 0.21*delta
        s = abs(np.vdot(vplus,rare_vector))**2
        assert abs(s-(2*math.cos(delta/3)-1)**2/9) < 1e-14
        for ncopy in [1,2,3]:
            aa = tensor(null,ncopy)
            bb = tensor(alternative,ncopy)
            ff = tensor(flattened,ncopy)
            ll, lu = (1-eta)**ncopy, (1+eta)**ncopy
            overlap_ratio = overlap(aa,bb)/overlap(aa,ff)
            risk_ratio = risk(aa,bb)/risk(aa,ff)
            assert ll-1e-12 <= overlap_ratio <= lu+1e-12
            assert ll-1e-12 <= risk_ratio <= lu+1e-12
            result.append({'delta':delta,'N':ncopy,'rare_eigenvector_residual':residual,
                           'rare_over_delta_squared':dv/delta**2,'eta_over_delta':eta/delta,
                           'lower_factor':ll,'upper_factor':lu,
                           'overlap_true_over_flat':overlap_ratio,'risk_true_over_flat':risk_ratio})
    return result


def shifted_tail_checks():
    result = []
    for n in [10000, 1000000, 100000000]:
        aa = mp.sqrt(2*mp.log(n))
        bb = float(aa/mp.sqrt(n*V))
        center = n*P-aa*mp.sqrt(n*V)
        reference = float(mp.exp(-aa**2/2)/(mp.sqrt(2*mp.pi)*aa))
        for shift in [-30, 0, 30]:
            value, data = weighted_binomial(n,P,center+shift,LAM)
            t = data['cutoff']
            for multiple in [0.5, 2.0, 5.0]:
                jump = int(multiple/bb)
                log_ratio = pmf_log(n,t-jump,P)-pmf_log(n,t,P)
                error = float(log_ratio)+bb*jump
                result.append({'N':n,'shift':shift,'multiple':multiple,'ratio_log_error':error,
                               'weighted_tail_over_Mills':value/reference})
    return result


if __name__ == '__main__':
    output = {
        'status':'PASS',
        'scope':'Numerical support for the analytic audit; arbitrary-N limits are proved in review.txt.',
        'target_sha256':hashlib.sha256(Path('../joint-moderate-drift.txt').read_bytes()).hexdigest(),
        'moderate':moderate_checks(),
        'crossover':crossover_checks(),
        'phase_matrix':phase_checks(),
        'uniform_bounded_shifts':shifted_tail_checks(),
    }
    Path('replay-output.json').write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')
    print(json.dumps({'status':output['status'], 'cases':{key:len(output[key]) for key in ['moderate','crossover','phase_matrix','uniform_bounded_shifts']}},indent=2))
