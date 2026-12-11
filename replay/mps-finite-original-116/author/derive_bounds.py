#!/usr/bin/env python3
"""Exact physical symmetries and POVM consequences of check-result.json.

This does not repeat the kernel computation or import author/replay code.
The kernel enclosures are inputs, not an independent second certificate.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['VECLIB_MAXIMUM_THREADS'] = '1'
import sys
sys.dont_write_bytecode = True
import hashlib
import json
from pathlib import Path
from flint import arb, ctx
from sympy import QQ, I, sqrt, Rational, sin, pi, expand

ROOT = Path(__file__).resolve().parent
PIN = 'f7793740bb84fe42c7b0242c5f57b55d00445f38'


def exact_physical_symmetries():
    field = QQ.algebraic_field(sqrt(3), I)
    omega = (-1+I*sqrt(3))/2
    def elt(a):
        return field.from_sympy(expand(a))
    def chart(delta, sigma, i, j):
        amp = Rational(1+delta, 450)
        return {-1: elt(amp*omega**(-(i+j))),
                0: elt(Rational(77 if i == j else 74, 225)
                       + sigma*(1-delta)*sin(2*pi*(i-j)/3)/225),
                1: elt(amp*omega**(i+j))}
    count = 0
    for delta in (0, 1):
        for sigma in (-1, 1):
            for i in range(3):
                for j in range(3):
                    assert chart(delta, -sigma, i, j) == chart(delta, sigma, j, i)
                    count += 3
                    if delta == 1:
                        assert chart(delta, sigma, i, j) == chart(delta, sigma, j, i)
                        count += 3
            for sign in (-1, 1):
                for shift in range(3):
                    # pi(i)=sign*i+shift; theta'=sign*theta+4*pi*sign*shift/3.
                    phase = elt(omega**(2*sign*shift))
                    for i in range(3):
                        for j in range(3):
                            lhs = chart(delta, sigma, (sign*i+shift) % 3,
                                        (sign*j+shift) % 3)
                            q = chart(delta, sigma*sign, i, j)
                            rhs = {sign*k: value*phase**k for k, value in q.items()}
                            assert lhs == rhs
                            count += 3
            for k in (-1, 0, 1):
                for fixed in range(3):
                    assert sum((chart(delta, sigma, i, fixed)[k] for i in range(3)),
                               field.zero) == (field.one if k == 0 else field.zero)
                    assert sum((chart(delta, sigma, fixed, j)[k] for j in range(3)),
                               field.zero) == (field.one if k == 0 else field.zero)
                    count += 2
    return count


def run():
    ctx.prec, ctx.threads = 256, 1
    data = (ROOT/'check-result.json').read_bytes()
    r = json.loads(data)
    assert r['pin'] == PIN and r['true_supply'] == [600000]
    assert r['h'] == 1 and r['threads'] == 1
    assert r['unpinched_fourier_cutoffs'] == [50, 90]
    assert r['check_sha256'] == hashlib.sha256((ROOT/'check.py').read_bytes()).hexdigest()
    exact_count = exact_physical_symmetries()
    k = arb(r['all_sector_K_of_truncated_states_upper'])
    tau0, tau1 = map(arb, r['physical_positive_deletion_trace_upper'])
    y0, y1 = arb(4)/5, arb(2)/5
    # Pointwise tail squared <= 2*the saved trace-tail majorant/(1-exp(-2Y)).
    point_tail0 = 2*tau0/(1-(-2*y0).exp())
    point_tail1 = 2*tau1/(1-(-2*y1).exp())
    null_error = 32*101*k+2*point_tail0
    alt_error = 16*181*k+2*point_tail1
    assert null_error < arb('4.1e-8')
    assert alt_error < arb('4.1e-8')
    common = arb('4.1e-8')
    p_lo = (-arb(158)*600000/3110321).exp()
    assert common < 710000*p_lo
    assert common/2 < 400000*p_lo
    # Exact scalar identity underlying F(q) <= q K /4:
    # (x+q)^2 - 4xq = (x-q)^2 >= 0 for all x,q>0.
    for x in (Rational(1, 13), Rational(2, 7), Rational(19, 2)):
        for q in (Rational(1, 97), Rational(3, 11), Rational(23, 3)):
            assert (x+q)**2-4*x*q == (x-q)**2
    result = {
        'status': 'PASS: exact symmetry and finite same-source POVM/floor consequences',
        'pin': PIN, 'exact_physical_scalar_assertions': exact_count,
        'input_certificate_sha256': hashlib.sha256(data).hexdigest(),
        'null_worst_conditional_error_upper': str(null_error.upper()),
        'alt_worst_conditional_error_upper': str(alt_error.upper()),
        'common_strict_bound': '4.1e-8',
        'same_physical_POVM': 'sectorwise supported square-root effect for original unpinched Fourier substates',
        'all_prior_floor_bound': 'F_pi(q) < 2.05e-8*q for every q>0 and every independent original Borel prior pair',
        'sharp_pair_comparison': 'F_pi(exp(-s*T)) < 400000*exp(-(E_pair(1)+s)*T), T=600000, every s>=0',
        'scope': 'one true stationary block, h=1, literal r=1/75, both null orientations, all nine original endpoints; no asymptotic inference',
        'asymptotic_frontier': 'The low/low uniform rate in (111.23)/(115.12) remains unproved.',
        'derive_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (ROOT/'bounds-result.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    run()
