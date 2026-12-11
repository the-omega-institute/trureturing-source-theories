#!/usr/bin/env python3
"""Exact rational and Arb replay for proof.txt; writes only beside this file."""
import sys
sys.dont_write_bytecode = True
import hashlib
import json
import math
import os
from fractions import Fraction as Q
from pathlib import Path
import re
import subprocess

import flint
from flint import arb, ctx

ROOT = Path(__file__).resolve().parent
RESEARCH = ROOT.parent.parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '334b046c5e1e16858903e8624921d4f1c949d094'
P = Q(1, 100)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def frac(q):
    q = Q(q)
    return {'numerator': str(q.numerator), 'denominator': str(q.denominator)}


def ball(q):
    q = Q(q)
    return arb(q.numerator) / q.denominator


def provenance():
    expected = [
        ('', 'b12ee8e95bb276fce600b453f83b969bd26cba49f227ff32440dc4d0eaea67d9'),
        ('_CONTINUATION_I', '76e3a6dbb3b46133c8eb25fc9a849a78c541cbe96c16915f0e7fb0af0602fd5d'),
        ('_CONTINUATION_II', 'fa4e531432f5f39348abda2c4e65f856f19e4a57c485ba328d0270745949ee72'),
    ]
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    volumes = {}
    for suffix, wanted in expected:
        name = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS' + suffix + '.md'
        data = subprocess.check_output(['git', '-C', str(REPO), 'show', PIN + ':' + name], env=env)
        assert digest(data) == wanted
        numbered = re.findall(rb'^## ([0-9]+)\.', data, re.M)
        volumes[name] = dict(sha256=wanted, bytes=len(data), last_section=int(numbered[-1]))
        if suffix == '_CONTINUATION_II':
            assert int(numbered[-1]) == 111
            assert b'(111.23)' in data and b'### 111.4.' in data
    inputs = {}
    for relative, wanted in [
        ('next-frontiers-dec10/mps-source-weighted-band/proof.txt',
         '401d85ea4a93cbfc12add170d0d7cc09150b418caf82b0de369ebf73dbfb53b6'),
        ('petz-correlation-and-mps-band-dec10/mps-independent-audit/source-weighted-checkpoint.txt',
         'b0046b48f23f62b9a18396b8538cec7a94045f74f050f43121f4e2c179c060ac'),
    ]:
        data = (RESEARCH / relative).read_bytes()
        assert digest(data) == wanted
        inputs[relative] = wanted
    goal = json.loads((RESEARCH / 'goal.json').read_text())
    entry = goal['mps_fourier_wu_charged_cut_petz_hybrid_and_decision_dec10']['delivered'][
        'mps_source_bearing_seam_and_finite_wiener']
    assert entry['merge'] == '932f45733072b5bcb6d5e967d68369e893883c43'
    assert entry['pr'].endswith('/1146')
    assert set(entry['claims']) == {'Theorem 111.1', 'Corollary 111.2', 'Theorem 111.3'}
    receipt = json.loads(Path(entry['receipt']).read_text())
    assert receipt['published_manuscript_sha256'] == expected[-1][1]
    return dict(pin=PIN, volumes=volumes, local_inputs=inputs,
                published_pr=entry['pr'], published_merge=entry['merge'], claims=entry['claims'])


def coefficients(zero, side, n):
    """Integer Laurent DP; each actual coefficient is output/denominator."""
    den = math.lcm(Q(zero).denominator, Q(side).denominator)
    aa, bb = int(Q(zero) * den), int(Q(side) * den)
    row = [1]
    for _ in range(n):
        nxt = [0] * (len(row) + 2)
        for i, value in enumerate(row):
            nxt[i] += bb * value
            nxt[i + 1] += aa * value
            nxt[i + 2] += bb * value
        row = nxt
    return {m: row[m + n] for m in range(-n, n + 1)}, den ** n


def coefficient_multinomial(zero, side, n, m):
    """Independent factorial/type expansion, with no recurrence."""
    m = abs(m)
    return sum((Q(math.factorial(n), math.factorial(k) * math.factorial(k + m)
                  * math.factorial(n - 2*k - m))
                * Q(zero) ** (n - 2*k - m) * Q(side) ** (2*k + m)
                for k in range((n - m)//2 + 1)), Q(0))


def exact_coefficient_checks():
    checked = 0
    for a in [Q(1, 20), Q(12, 25), Q(7, 10)]:
        for n in range(1, 8):
            ps, pd = coefficients(1-P, P/2, n)
            rs, rd = coefficients(a, P/2, n)
            assert sum(ps.values()) == pd
            assert Q(sum(rs.values()), rd) == (a+P)**n
            for m in range(-n, n+1):
                pp, rr = Q(ps[m], pd), Q(rs[m], rd)
                assert pp == coefficient_multinomial(1-P, P/2, n, m)
                assert rr == coefficient_multinomial(a, P/2, n, m)
                assert 0 < rr <= pp
                assert (rr < pp) == (abs(m) < n)
                # Exact 2-by-2 joint Gram determinant, including the extremes.
                assert pp*pp-rr*rr >= 0
                assert ps[m] == ps[-m] and rs[m] == rs[-m]
                checked += 1
            # Fourier convolution over genuine blocks uses ONE total charge.
            for n1 in range(1, n):
                left, ld = coefficients(a, P/2, n1)
                right, dd = coefficients(a, P/2, n-n1)
                assert ld*dd == rd
                for m in range(-n, n+1):
                    assert sum(v*right.get(m-k, 0) for k, v in left.items()) == rs[m]
    return dict(exact_charge_pairs=checked, extremes_retained=True,
                strict_joint_positivity_on_every_interior_charge=True,
                independent_multinomial_and_segmented_convolution=True)


def circle_and_parent_checks():
    # Exact constants from the actual five-coordinate construction.
    for a in [Q(1, 20), Q(12, 25), Q(7, 10)]:
        plus_squared, minus_squared = a+Q(91, 100), Q(99, 100)-a
        assert (plus_squared+minus_squared)/2 == Q(19, 20)
        assert (plus_squared-minus_squared)/2 == a-Q(1, 25)
        assert Q(1, 25)+Q(19, 20) == 1-P
        assert Q(1, 25)+(a-Q(1, 25)) == a
        assert plus_squared > minus_squared > 0
        assert Q(1, 75) > Q(1, 150)  # squares of the two terms in (4)
        aa = ball(a)
        xx = ((aa+arb(91)/100).sqrt()+(arb(99)/100-aa).sqrt())/2
        yy = ((aa+arb(91)/100).sqrt()-(arb(99)/100-aa).sqrt())/2
        e = [arb(1)/arb(3).sqrt()]*3
        u = [arb(1)/arb(2).sqrt(), -arb(1)/arb(2).sqrt(), arb(0)]
        v = [arb(1)/arb(6).sqrt(), arb(1)/arb(6).sqrt(), -arb(2)/arb(6).sqrt()]
        angles = [(Q(1), Q(0)), (Q(3, 5), Q(4, 5)), (Q(-1), Q(0))]
        for co, si in angles:
            shared = [e[i]/5+(ball(co)*u[i]+ball(si)*v[i])/10 for i in range(3)]
            vectors = [shared+[xx, yy], shared+[yy, xx]]
            assert all(x > 0 for vv in vectors for x in vv)
            for vv in vectors:
                assert (sum(x*x for x in vv)-1).contains(0)
            for co2, si2 in angles:
                shared2 = [e[i]/5+(ball(co2)*u[i]+ball(si2)*v[i])/10 for i in range(3)]
                actual = sum(x*y for x, y in zip(vectors[0], shared2+[yy, xx]))
                expected = aa+ball(P*(co*co2+si*si2))
                assert (actual-expected).contains(0)
    # Bell seam projector and exact matrix-unit transfer on every basis matrix.
    bell = [[Q(1, 3)]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            assert sum(bell[i][k]*bell[k][j] for k in range(3)) == bell[i][j]
    assert sum(bell[i][i] for i in range(3)) == 1
    for i in range(3):
        for j in range(3):
            actual = [[sum(Q(int(o == k and t == k and i == z and j == z), 3)
                           for k in range(3) for z in range(3))
                       for t in range(3)] for o in range(3)]
            expected = [[Q(int(i == j and o == t), 3) for t in range(3)] for o in range(3)]
            assert actual == expected
    return dict(physical_site_dimension=45, bond_dimension=3,
                physical_amplitudes='strictly positive real on all legal paths',
                transfer='X -> Tr(X) I_3/3, identical for all tensors',
                exact_matrix_unit_transfer_basis_checks=9,
                parent_gap='exactly 1 for open or periodic chains of length >=2',
                parent_verification='structural projector-sector proof in proof.txt section 6')


def analytic_constants(a):
    b = 1-2*P
    F = a+P
    f = P/2+a*a/b
    assert f-F*F == P*(2*a-b)**2/(2*b)
    ap, aa, bb = ball(P), ball(a), ball(b)
    E_pair = -2*ball(F).log()
    if F < Q(1, 2):
        y = (bb/(2*aa)).acosh()
        x = ap*y.sinh()/(aa+ap*y.cosh())
        s = 2*x*y-(1-ap+ap*(2*y).cosh()).log()
        E_coll = -ball(f).log()
        assert x > 0 and x < 1 and s > 0
        assert E_pair > E_coll
        assert ((aa+ap*y.cosh())**2/(1-ap+ap*(2*y).cosh())-ball(f)).contains(0)
        # Check the exact saddle/Legendre identity behind the source-band rate.
        c = ap/ball(F)
        Ic = x*y-(1-c+c*y.cosh()).log()
        assert (E_pair+2*Ic-s-E_coll).contains(0)
        out = dict(a=frac(a), F=frac(F), f=frac(f),
                   E_pair=str(E_pair), E_coll=str(E_coll),
                   strict_exponent_gap=str(E_pair-E_coll),
                   x_star=str(x), y_star=str(y), s_star=str(s))
        if a == Q(12, 25):
            assert f == Q(2353, 9800)
            assert f/F**2 == Q(117650, 117649)
            assert (x-arb(97).sqrt()/2353).contains(0)
            assert s > arb('0.00086417') and s < arb('0.00086418')
            assert E_pair-E_coll > arb('0.0000084998')
            assert E_pair-E_coll < arb('0.0000084999')
        assert s < E_pair
        return out
    assert F >= Q(1, 2)
    return dict(a=frac(a), F=frac(F), f=frac(F*F), E_pair=str(E_pair),
                E_coll=str(E_pair), branch='matching pair exponent')


def dyadic_band(value):
    j = max(0, value.denominator.bit_length()-value.numerator.bit_length())
    while value > Q(1, 2**j):
        j -= 1
    while value <= Q(1, 2**(j+1)):
        j += 1
    assert Q(1, 2**(j+1)) < value <= Q(1, 2**j)
    return j


def global_parity_counts(supply, endpoints):
    """Literal legal edge paths: one nine-bit memory through ALL true blocks."""
    memory = {0: 1}
    for length, (end, start) in zip(supply, endpoints):
        states = {(start, mask): count for mask, count in memory.items()}
        for _ in range(length):
            nxt = {}
            for (vertex, mask), count in states.items():
                for dest in range(3):
                    key = (dest, mask ^ (1 << (3*dest+vertex)))
                    nxt[key] = nxt.get(key, 0) + count
            states = nxt
        memory = {mask: count for (vertex, mask), count in states.items() if vertex == end}
    assert sum(memory.values()) == 3**(sum(supply)-len(supply))
    return memory


def finite_actual_pair_ridge_certificate():
    a, n = Q(1, 20), 40
    supply = [7, 1, 12, 20]
    assert sum(supply) == n
    B = len(supply)
    rb = Q(1, 9**B)
    ps, pd = coefficients(1-P, P/2, n)
    rs, rd = coefficients(a, P/2, n)
    pp = {m: Q(v, pd) for m, v in ps.items()}
    rr = {m: Q(v, rd) for m, v in rs.items()}
    assert sum(pp.values()) == 1
    ridge = (a+P)**(2*n)  # EXACT exp(-E_pair*T), not a diagnostic ridge.
    m = math.isqrt(594*n*n)//37
    if (2*m+1)**2*37**2 < 4*594*n*n:
        m += 1
    assert 0 < m < n-2
    lam, source = rb*pp[m], rb*rr[m]
    assert lam > ridge and 0 < source < lam
    j = dyadic_band(lam)
    t = Q(1, 2**j)
    assert ridge <= t <= 1
    members = [k for k in pp if ridge < rb*pp[k] and t/2 < rb*pp[k] <= t]
    assert m in members and -m in members
    # These are the FULL actual same-band masses, not a vector's Rayleigh value.
    Z_one = sum((rb*rr[k])**2 for k in members)
    Z_all = (9**B)*Z_one
    weighted_band = Z_all/t
    phi_all_band = (9**B)*sum(t*(rb*rr[k])**2/(rb*pp[k]+t)**2 for k in members)
    # Exact homogeneous Sylvester energy and exact lifted physical floor.
    K = sum((rr[k]**2/(2*pp[k]) for k in pp), Q(0))
    Kp = sum((rr[k]**2/(2*pp[k]+ridge/rb) for k in pp), Q(0))
    floor = rb*sum((rr[k]**2*(t/(2*rb*pp[k]+t))**2 for k in pp), Q(0))
    assert 0 < phi_all_band <= Kp <= K
    assert weighted_band >= rr[m]**2/(2*pp[m])
    assert phi_all_band >= rr[m]**2/(8*pp[m])
    assert weighted_band > ridge
    assert phi_all_band > ridge
    assert floor > ridge*t
    # A genuine GLOBAL-even, unnormalized edge-count sector of the bond-3 lift.
    endpoints = [(0, 0), (1, 1), (2, 2), (0, 0)]
    counts = global_parity_counts(supply, endpoints)
    assert counts[0] > 0
    physical_den = 3**(n+B)
    assert Q(sum(counts.values()), physical_den) == rb
    w = Q(counts[0], physical_den)
    parity_lam = w*pp[m]
    parity_source = w*rr[m]
    assert parity_lam > ridge and parity_source > 0
    parity_j = dyadic_band(parity_lam)
    parity_t = Q(1, 2**parity_j)
    parity_members = [k for k in pp if ridge < w*pp[k] and parity_t/2 < w*pp[k] <= parity_t]
    parity_Z = sum((w*rr[k])**2 for k in parity_members)
    parity_phi = sum(parity_t*(w*rr[k])**2/(w*pp[k]+parity_t)**2 for k in parity_members)
    parity_floor = sum(((w*rr[k])**2*(parity_t/(2*w*pp[k]+parity_t))**2
                        for k in pp), Q(0))
    assert parity_Z/parity_t > ridge
    assert parity_phi > ridge
    assert parity_floor > ridge*parity_t
    return dict(a=frac(a), T=n, supply=supply, B=B,
                all_true_endpoint_sectors=9**B, endpoint_mass=frac(rb),
                global_charge=m, selected_charge_is_strictly_interior=True,
                actual_pair_ridge=frac(ridge), actual_two_sided_eigenvalue=frac(lam),
                actual_cross_source_one_endpoint=frac(source),
                dyadic_j=j, dyadic_t=frac(t), complete_band_members=members,
                Z_one_endpoint=frac(Z_one), Z_all_endpoints=frac(Z_all),
                weighted_band_over_pair_ridge=frac(weighted_band/ridge),
                wiener_band_over_pair_ridge=frac(phi_all_band/ridge),
                exact_K=frac(K), exact_K_at_pair_ridge=frac(Kp),
                physical_floor_over_pair_ridge_times_q=frac(floor/(ridge*t)),
                global_even_edge_parity=dict(
                    endpoints=endpoints, one_memory_across_true_blocks=True,
                    all_realizable_masks_and_path_counts={str(k): str(v) for k, v in sorted(counts.items())},
                    exact_stationary_squared_denominator=str(physical_den),
                    actual_unnormalized_even_mass=frac(w),
                    actual_two_sided_eigenvalue=frac(parity_lam),
                    actual_signed_cross_source=frac(parity_source),
                    j=parity_j, complete_band_members=parity_members,
                    weighted_band_over_pair_ridge=frac(parity_Z/parity_t/ridge),
                    wiener_band_over_pair_ridge=frac(parity_phi/ridge),
                    floor_over_pair_ridge_times_q=frac(parity_floor/(ridge*parity_t))),
                scope='finite identities and strict finite ratios; asymptotic proof is analytic')


def main():
    ctx.prec = 224
    ctx.threads = 1
    result = dict(status='PASS: strict positive-real same-transfer/same-parent-gap obstruction',
                  original_three_state_M_W_delta_W5='still open; no counterexample in that family claimed',
                  sources=provenance(), tensor_checks=circle_and_parent_checks(),
                  charge_checks=exact_coefficient_checks(),
                  constants=[analytic_constants(a) for a in [Q(1, 20), Q(12, 25), Q(7, 10)]],
                  small_s_limit=[analytic_constants(Q(49, 100)-Q(1, 10**k)) for k in range(3, 8)],
                  finite_actual_source_certificate=finite_actual_pair_ridge_certificate(),
                  software=dict(python=sys.version.split()[0], python_flint=flint.__version__,
                                arb_bits=ctx.prec, threads=ctx.threads),
                  proof_sha256=digest((ROOT/'proof.txt').read_bytes()),
                  replay_sha256=digest(Path(__file__).read_bytes()))
    (ROOT/'replay.json').write_text(json.dumps(result, indent=2)+'\n')
    print(result['status'])
    print('Exact collective exponent: -log(p/2+a^2/(1-2p)) when a+p<1/2.')
    print('a=12/25: strict gap log(117650/117649), 0.00086417<s_*<0.00086418.')
    print('All charge, segmentation, literal pair-ridge and retained-source checks passed.')
    print('Original three-state M(W,delta) W5 remains open.')


if __name__ == '__main__':
    main()
