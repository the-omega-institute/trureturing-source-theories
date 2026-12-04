#!/usr/bin/env python3
"""Finite exact corroboration; all-T claims are analytic in the append/proofs.

Run with Python 3. No dependencies, network, Git mutation, or Lean.
Optional --source-repo reads only the exact pinned local Git object.
The archived verifier's arithmetic/operator fixture is executed byte-for-byte;
its original machine-specific source lookup and output writes are not executed.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from pathlib import Path
from math import comb, isqrt
import hashlib
import json
import os
import subprocess

ROOT = Path(__file__).resolve().parent
REVISION = 'b223ffd66948b78d89859f41b36f941ae2ca4885'
SOURCE = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md'
SOURCE_SHA = '3de16b14b37a8bcf5d15268e5b7bc70723694d1cc9e40c95969dc16acd4454a7'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--source-repo', type=Path)
    parser.add_argument('--append', type=Path)
    parser.add_argument('--output', type=Path, default=ROOT / 'check-results.json')
    args = parser.parse_args()
    pins = json.loads((ROOT / 'source-pins.json').read_text())
    before = {name: sha((ROOT / name).read_bytes()) for name in pins['files']}
    assert before == pins['files'], 'Archived evidence differs from its pin'

    original = (ROOT / 'verify-original.py').read_text()
    start = original.index('m, L = F(8, 25), F(77, 75)')
    stop = original.index('\npaths = [repo/relative,', start)
    exact_fixture = original[start:stop]
    ns = {'F': F}
    exec(compile(exact_fixture, str(ROOT / 'verify-original.py'), 'exec'), ns)
    expected = json.loads((ROOT / 'verification-original.json').read_text())
    assert str(ns['p']) == '2099675017496/48944091796875'
    assert ns['angles'] == expected['plane_cosine_squared']
    for key, value in [('floor_Q', ns['fq']), ('upper_bound', ns['bound'])]:
        assert str(value) == expected['operator_example'][key]

    mul, tr, floor = ns['multiply'], ns['trace'], ns['floor']
    zero, transpose = ns['zeros'], ns['transpose']
    A, C, Q, q = (ns[k] for k in ('A', 'C', 'Q', 'q'))
    c, s = ns['c'], ns['s']
    assert mul(A, C) != mul(C, A)
    L0, Lh = zero(5), zero(5)
    L0[0][0] = L0[1][1] = F(1)
    for i, j in [(0, 2), (1, 3)]:
        Lh[i][i], Lh[i][j] = c*c, c*s
        Lh[j][i], Lh[j][j] = c*s, s*s
    assert mul(L0, L0) == L0 and transpose(L0) == L0
    assert mul(Lh, Lh) == Lh and transpose(Lh) == Lh
    assert mul(L0, mul(Q, A)) == mul(Q, A)
    assert mul(Lh, mul(Q, C)) == mul(Q, C)
    assert mul(L0, mul(Lh, L0)) == [[c*c*x for x in row] for row in L0]
    ar, cr = tr(mul(A, Q)), tr(mul(C, Q))
    individual = {
        'rank': c*c*q*q*2/4,
        'one_trace': c*c*q*min(ar, cr)/4,
        'two_trace': c*c*ar*cr,
    }
    assert all(ns['fq'] <= bound for bound in individual.values())

    def direct_sum(blocks):
        size = sum(len(block) for block in blocks)
        result, offset = zero(size), 0
        for block in blocks:
            for i, row in enumerate(block):
                for j, x in enumerate(row):
                    result[offset+i][offset+j] = x
            offset += len(block)
        return result

    def scale(matrix, weight):
        return [[weight*x for x in row] for row in matrix]

    # Original, unequal endpoint masses and one shared q; no renormalization.
    Am = direct_sum([scale(A, F(1, 5)), scale(A, F(4, 5))])
    Cm = direct_sum([scale(C, F(2, 3)), scale(C, F(1, 3))])
    Qm = direct_sum([Q, Q])
    fm = floor(Am, Cm, Qm, q)
    arm, crm = tr(mul(Am, Qm)), tr(mul(Cm, Qm))
    mass_bounds = {
        'rank': c*c*q*q*4/4,
        'one_trace': c*c*q*min(arm, crm)/4,
        'two_trace': c*c*arm*crm,
    }
    assert all(fm <= bound for bound in mass_bounds.values())

    # Why an original-support overlap estimate is not a projected-space angle.
    # A=C=|u><u|, u=(3/5,4/5), R=diag(1,0): projected images coincide.
    weak_epsilon = F(9, 25)
    compressed_trace_product = F(9, 25)**2
    incorrect_angle_weighted_product = weak_epsilon**2 * compressed_trace_product
    assert compressed_trace_product > incorrect_angle_weighted_product

    result = {
        'status': 'passed',
        'arithmetic': 'exact rational arithmetic; no floating point',
        'source_revision': REVISION,
        'scope': 'Finite corroboration only; uniform physical results have analytic proofs.',
        'original_fixture': {
            'executed_segment_sha256': sha(exact_fixture.encode()),
            'all_original_assertions_passed': True,
            'agrees_with_original_verification': True,
            'plane_cosine_squared': ns['angles'],
            'floor_Q': str(ns['fq']),
            'upper_bound': str(ns['bound']),
        },
        'supplemental': {
            'projected_support_containments': True,
            'projected_angle_squared': str(c*c),
            'A_C_noncommuting': True,
            'all_three_bounds_separately': {k: str(v) for k, v in individual.items()},
            'unequal_endpoint_masses': {
                'null': ['1/5', '4/5'], 'alternative': ['2/3', '1/3'],
                'common_q': str(q), 'floor': str(fm),
                'bounds': {k: str(v) for k, v in mass_bounds.items()},
            },
            'weaker_original_support_overlap_does_not_imply_projected_angle': True,
        },
    }

    if 'count-audit.txt' in pins['files']:
        audit = (ROOT / 'count-audit.txt').read_text()
        assert 'APPROVE' in audit.upper(), 'Count result has no approval receipt'
        p, kap = ns['p'], F(3, 5)  # kap is an abstract fixture, not physical kappa(h).
        count_cases = 0
        for n in (1, 2, 7, 29, 64):
            for j in range(n+1):
                if F(j, n) > p:
                    continue
                v = F(j, n)
                cumulative = sum((F(comb(n, k))*p**k*(1-p)**(n-k)
                                  for k in range(j+1)), F(0))
                tilt_bound = ((1-p)**n if j == 0 else
                              (p/v)**j * ((1-p)/(1-v))**(n-j))
                assert cumulative <= tilt_bound
                count_cases += 1
        tilts = []
        for power in (1, 2):
            z = 1-p+p*kap**power
            v = p*kap**power/z
            assert v/(1-v) == (p/(1-p))*kap**power
            assert v/p == kap**power/z and (1-v)/(1-p) == 1/z
            tilts.append({'power': power, 'partition': str(z), 'minimizer': str(v)})
        assert p*kap**2/(1-p+p*kap**2) < p*kap/(1-p+p*kap) < p
        # Exact integral: split min(D*q^2/4,tau^2)/q^2 at 2*tau/sqrt(D).
        integral_cases = 0
        for rank in (1, 4, 16, 81):
            square_root = F(isqrt(rank))
            for tau in (F(1), F(3, 7), F(1, 101)):
                split = 2*tau/square_root
                actual = F(rank)*split/4 + tau*tau/split
                assert actual == square_root*tau
                integral_cases += 1
        result['count_fixtures'] = {
            'separate_audit_approval_retained': True,
            'inclusive_integer_bernoulli_tail_cases': count_cases,
            'tilted_entropy_ratio_identities': tilts,
            'exact_positive_axis_integral_cases': integral_cases,
            'scope': 'Abstract finite fixtures; no numerical identification of physical E or kappa.',
        }

    if args.source_repo:
        env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_LAZY_FETCH='1')
        pinned = subprocess.run(
            ['git', '-C', str(args.source_repo), 'show', REVISION+':'+SOURCE],
            env=env, capture_output=True, check=True).stdout
        assert sha(pinned) == SOURCE_SHA
        current = (args.source_repo / SOURCE).read_bytes()
        result['canonical_read_only'] = {
            'pinned_sha256': sha(pinned), 'pinned_bytes': len(pinned),
            'current_source_sha256': sha(current), 'current_equals_pin': current == pinned,
        }
        if args.append:
            append = args.append.read_bytes()
            anchor = '## 追加锚（本行以下为增补区）'.encode()
            assert pinned.rstrip().endswith(anchor)
            assert append.lstrip().startswith(b'## 37. ')
            assert append.rstrip().endswith(anchor)
            combined = pinned + append
            assert combined[:len(pinned)] == pinned
            assert len(combined.splitlines()) <= 5000
            result['append_preservation'] = {
                'append_sha256': sha(append), 'append_bytes': len(append),
                'original_prefix_bytes_preserved': len(pinned),
                'combined_sha256': sha(combined),
                'combined_lines': len(combined.splitlines()),
                'old_anchor_and_new_anchor_present': True,
                'method': 'Exact byte-prefix preservation; no native atomizer or ledger execution.',
            }
        assert (args.source_repo / SOURCE).read_bytes() == current

    after = {name: sha((ROOT / name).read_bytes()) for name in pins['files']}
    assert after == before
    result['archived_inputs_unchanged'] = True
    result['checker_sha256'] = sha(Path(__file__).read_bytes())
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print('PASS: exact original fixture, all three angle bounds, unequal endpoint masses'
          + (', inclusive-count and integral fixtures' if 'count_fixtures' in result else '')
          + (', pinned-source prefix preservation' if 'append_preservation' in result else ''))


if __name__ == '__main__':
    main()
