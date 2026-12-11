#!/usr/bin/env python3
"""Independent exact audit of the delivered positive-real MPS construction."""
import hashlib
import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import sympy as s
from flint import arb, ctx

assert __debug__
ROOT = Path(__file__).resolve().parent
P = Q(1, 100)
ctx.prec = 256
ctx.threads = 1


def coeff(zero, side, n, charge):
    m = abs(charge)
    return sum((Q(math.comb(n, j) * math.comb(n-j, j+m)) *
                side**(2*j+m) * zero**(n-2*j-m)
                for j in range((n-m)//2+1)), Q())


def matmul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(3))
             for j in range(3)] for i in range(3)]


def matpow(a, n):
    out = [[int(i == j) for j in range(3)] for i in range(3)]
    while n:
        if n & 1:
            out = matmul(out, a)
        a = matmul(a, a)
        n //= 2
    return out


def walsh_counts(supply, endpoints):
    # Walsh inversion of signed adjacency powers; independent of path-memory DP.
    transforms = []
    for character in range(512):
        a = [[(-1)**((character >> (3*i+j)) & 1) for j in range(3)]
             for i in range(3)]
        value = 1
        for length, (end, start) in zip(supply, endpoints):
            value *= matpow(a, length)[end][start]
        transforms.append(value)
    out = {}
    for mask in range(512):
        total = sum((-1)**((mask & k).bit_count()) * transforms[k]
                    for k in range(512))
        assert total % 512 == 0 and total >= 0
        if total:
            out[str(mask)] = str(total//512)
    return out


def main():
    author = json.loads((ROOT/'author-replay.json').read_text())
    rerun = json.loads((ROOT/'replay.json').read_text())
    for name, key in [('proof.txt', 'proof_sha256'), ('replay.py', 'replay_sha256')]:
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == author[key] == rerun[key]
    assert author['finite_actual_source_certificate'] == rerun['finite_actual_source_certificate']
    assert author['sources'] == rerun['sources']

    p, a, c = s.symbols('p a c', positive=True)
    mu_difference = 2*c/(1-2*p+2*p*c*c)-1/(a+p*c)
    assert s.factor(mu_difference-(2*a*c-(1-2*p))/
                    ((a+p*c)*(1-2*p+2*p*c*c))) == 0
    f = p/2+a*a/(1-2*p)
    ratio = (a+p*c)**2/(1-2*p+2*p*c*c)
    assert s.factor(ratio.subs(c, (1-2*p)/(2*a))-f) == 0
    assert s.factor(f-(a+p)**2-p*(2*a-(1-2*p))**2/(2*(1-2*p))) == 0

    # Exact transfer matrix on vectorized 3x3 matrices, including its poles.
    E = s.Matrix(9, 9, lambda i, j: Q(int(i//3 == i%3 and j//3 == j%3), 3))
    z = s.symbols('z')
    assert E*E == E and E.rank() == 1
    assert s.factor(E.charpoly(z).as_expr()-z**8*(z-1)) == 0
    resolvent = (s.eye(9)-E)/z + E/(z-1)
    assert ((z*s.eye(9)-E)*resolvent-s.eye(9)).applyfunc(s.factor) == s.zeros(9)

    # Full parent spectral multiplicity polynomial, from simultaneous statuses.
    # 4 orthogonal onsite directions, 1 Bell direction and 8 Bell excitations.
    spectra = {}
    for periodic in [False, True]:
        for n in range(2, 7):
            Z = 0
            bonds = [(i, i+1) for i in range(n-1)]
            if periodic:
                bonds.append((n-1, 0))
            for status in itertools.product([0, 1], repeat=n):
                active = sum(status[i]*status[j] for i, j in bonds)
                inactive = len(bonds)-active
                Z += 4**(n-sum(status))*(9*z)**inactive*(1+8*z)**active
            Z = s.Poly(s.expand(Z*(1 if periodic else 9)), z)
            assert Z.eval(1) == 45**n
            assert Z.nth(0) == (1 if periodic else 9)
            assert Z.nth(1) > 0 and all(x >= 0 for x in Z.all_coeffs())
            spectra[f'{"periodic" if periodic else "open"}-{n}'] = [str(Z.nth(k)) for k in range(Z.degree()+1)]

    cert = author['finite_actual_source_certificate']
    n = cert['T']; aa = Q(1, 20); B = cert['B']; rb = Q(1, 9**B)
    ps = {m: coeff(1-P, P/2, n, m) for m in range(-n, n+1)}
    rs = {m: coeff(aa, P/2, n, m) for m in ps}
    ridge = (aa+P)**(2*n)
    assert sum(ps.values()) == 1 and sum(rs.values()) == (aa+P)**n
    j = cert['dyadic_j']; t = Q(1, 2**j)
    band = [m for m in ps if ridge < rb*ps[m] and t/2 < rb*ps[m] <= t]
    assert band == cert['complete_band_members']
    def decode(q):
        return Q(int(q['numerator']), int(q['denominator']))
    def encode(q):
        return {'numerator': str(q.numerator), 'denominator': str(q.denominator)}
    Z = sum((rb*rs[m])**2 for m in band)
    score = sum(t*(rb*rs[m])**2/(rb*ps[m]+t)**2 for m in band)/rb
    floor = rb*sum(rs[m]**2*(t/(2*rb*ps[m]+t))**2 for m in ps)
    assert Z == decode(cert['Z_one_endpoint'])
    assert Z/(rb*t*ridge) == decode(cert['weighted_band_over_pair_ridge']) > 1
    assert score/ridge == decode(cert['wiener_band_over_pair_ridge']) > 1
    assert floor/(ridge*t) == decode(cert['physical_floor_over_pair_ridge_times_q']) > 1
    parity = cert['global_even_edge_parity']
    counts = walsh_counts(cert['supply'], parity['endpoints'])
    assert counts == parity['all_realizable_masks_and_path_counts']
    assert sum(int(v) for v in counts.values()) == 3**(n-B)
    w = Q(int(counts['0']), 3**(n+B))
    assert w == decode(parity['actual_unnormalized_even_mass'])
    assert w*ps[cert['global_charge']] == decode(parity['actual_two_sided_eigenvalue']) > ridge
    assert w*rs[cert['global_charge']] == decode(parity['actual_signed_cross_source']) > 0

    # Independently evaluate the explicit small-s radicals, not acosh saddles.
    root97 = arb(97).sqrt()
    yy = ((49+root97)/48).log()
    ss = 2*root97*yy/2353-(arb(115297)/115200).log()
    gap = (arb(117650)/117649).log()
    assert arb('0.00086417') < ss < arb('0.00086418')
    assert arb('0.0000084998') < gap < arb('0.0000084999')
    assert ss < -2*(arb(49)/100).log()
    output = {
        'status': 'PASS', 'fixed_pin': author['sources']['pin'],
        'author_proof_sha256': author['proof_sha256'],
        'author_replay_sha256': author['replay_sha256'],
        'audit_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'symbolic_saddle_and_transition': 'exact identities; global sign proof in manuscript',
        'transfer_characteristic_polynomial': 'z^8 (z-1)',
        'transfer_resolvent_poles': 'E/(z-1)+(I-E)/z; exact identity',
        'parent_spectral_multiplicities': spectra,
        'parent_gap': '1, by commuting statuses for every N>=2',
        'finite_band': {'T': n, 'supply': cert['supply'], 'charge': cert['global_charge'],
                        'j': j, 'members': band, 'ridge': encode(ridge),
                        'wiener_ratio': encode(score/ridge), 'floor_ratio': encode(floor/(ridge*t))},
        'global_parity_independent_Walsh_inversion': '512 characters; all nonzero counts match',
        'small_s_radical_enclosure': str(ss), 'strict_exponent_gap': str(gap),
        'scope': 'New physical dimension 45, bond 3 family. Original M(W,delta) W5 remains open.'}
    (ROOT/'independent-audit.json').write_text(json.dumps(output, indent=2)+'\n')
    print('PASS: independent symbolic, multinomial, Walsh, spectral and small-s audit')


if __name__ == '__main__':
    main()
