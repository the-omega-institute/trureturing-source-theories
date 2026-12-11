#!/usr/bin/env python3
"""Replay unchanged author/audit mathematics offline; write only to --output."""
import argparse
from contextlib import redirect_stdout
from fractions import Fraction as F
import gzip
import hashlib
from io import StringIO
from itertools import product
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import types

sys.dont_write_bytecode = True
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('OMP_NUM_THREADS', '1')
PINS = {'432baf5b31db3e2966de0128c4427d8cc401b53a',
        'aca843a789e4e279346b38c349f39ba24a06f3fd',
        '108d29641ac1d238cd89029acfcb62ea00e6d085'}
PREFIX = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS'


def normalized(value):
    return json.loads(json.dumps(value))


def save(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    packet = Path(__file__).resolve().parent
    out = args.output.resolve()
    if out == packet or packet in out.parents:
        parser.error('output must be outside the immutable packet')
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    manifest = json.loads((packet/'manifest.json').read_text())

    def check_bytes():
        for name, record in manifest['files'].items():
            data = (packet/name).read_bytes()
            assert len(data) == record['bytes'], name
            assert hashlib.sha256(data).hexdigest() == record['sha256'], name

    check_bytes()
    sources = {}
    for suffix, name in [('', 'base'), ('_CONTINUATION_I', 'continuation-i'),
                         ('_CONTINUATION_II', 'continuation-ii')]:
        path = PREFIX+suffix+'.md'
        data = gzip.decompress((packet/'sources'/(name+'.txt.gz')).read_bytes())
        source_record = manifest['source_volumes'][path]
        assert len(data) == source_record['bytes']
        assert hashlib.sha256(data).hexdigest() == source_record['sha256']
        sources[path] = data

    def source_read(command, **kwargs):
        # No command is executed. Only the recorded immutable Git reads exist.
        assert isinstance(command, list) and command[0] == 'git', command
        assert command[:-1] in (['git', 'show'], ['git', '-c', 'core.fsmonitor=false', 'show'])
        pin, path = command[-1].split(':', 1)
        assert pin in PINS and path in sources, command
        return sources[path]

    with tempfile.TemporaryDirectory(prefix='offline-sources-', dir=out) as staging:
        checkout = Path(staging)
        for path, data in sources.items():
            target = checkout/path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)

        def load(name, filename):
            path = packet/name/filename
            module = types.ModuleType('packet_' + name.replace('-', '_'))
            module.__file__ = str(path)
            exec(compile(path.read_bytes(), str(path), 'exec'), module.__dict__)
            # All remapping is in memory; the preserved files remain unchanged.
            module.subprocess = types.SimpleNamespace(check_output=source_read)
            module.REPO = checkout
            return module

        author = load('mps-balanced-filtered-rate', 'checks.py')
        actual = {}
        functions = [('source', 'sources'), ('constants', 'constants'),
                     ('cost_certificate', 'costs'), ('tilted_transfer', 'tilted_transfer_constants'),
                     ('classical_comparison', 'classical_comparison'),
                     ('parity', 'parity_rounding'), ('finite_fixture', 'finite_fixture')]
        for key, function in functions:
            actual[key] = getattr(author, function)()
            print('author ' + key + ': pass', flush=True)
        actual = normalized(actual)
        save(out/'author-replay.json', actual)
        assert actual == json.loads((packet/'mps-balanced-filtered-rate/verification.json').read_text()), 'author receipt'
        audit_author = json.loads((packet/'mps-balanced-filtered-rate-audit/author-replay.json').read_text())
        assert audit_author['status'] == 'pass' and audit_author['different_sections'] == []
        assert actual == audit_author['function_results'], 'audit author replay receipt'

        audit = load('mps-balanced-filtered-rate-audit', 'independent_check.py')
        audit.AUTHOR = packet/'mps-balanced-filtered-rate'
        independent = {}
        for key, function in [('sources', 'sources'), ('constants', 'constants'),
                              ('rounding', 'rounding'), ('chart_identities', 'chart_identities'),
                              ('exact_fixture', 'exact_fixture'), ('angular_and_classical', 'certified_angular_and_classical')]:
            independent[key] = getattr(audit, function)()
            print('base audit ' + key + ': pass', flush=True)
        independent['status'] = 'pass'
        independent = normalized(independent)
        save(out/'base-audit-replay.json', independent)
        expected = json.loads((packet/'mps-balanced-filtered-rate-audit/independent-verification.json').read_text())
        expected.pop('elapsed_seconds')
        assert independent == expected, 'base independent receipt (only elapsed_seconds excluded)'

        segmented = load('mps-subblinear-block-fibre-audit', 'independent_replay.py')
        segmented.OUT = out
        segmented.AUTHOR = packet/'mps-subblinear-block-fibre/proof.txt'
        segmented.BASE = packet/'mps-balanced-filtered-rate/proof.txt'
        captured = StringIO()
        with redirect_stdout(captured):
            segmented.main()
        (out/'segmented-audit.stdout.log').write_text(captured.getvalue())
        segmented_actual = json.loads((out/'replay.json').read_text())
        assert segmented_actual == json.loads((packet/'mps-subblinear-block-fibre-audit/replay.json').read_text()), 'segmented independent receipt'
        print('segmented audit: pass (65 allocations; 597 exact two-resolvent checks)', flush=True)

    beta = F(1, 40000)
    delta = F(740096396017, 29550937500000000)
    assert delta-beta == F(1322958517, 29550937500000000) > 0
    cmin_upper = F(1141, 50000000)
    assert beta-cmin_upper > F(1, 500000)
    assert beta < F(2, 49375)
    px = F(3098986675611904, 77883695068359375)
    bad_margin = (px-F(1, 100))**2/(7*px*(1-px))
    assert bad_margin > F('0.00331819') > F(158, 3110321)
    scalar_cases = 0
    for p, tf, lf, mf in product((F(1,100), F(1,3), F(1)),
                                 (F(1,1000), F(1,7), F(1), F(3), F(1000)),
                                 (F(1), F(2), F(11)), (F(1), F(3), F(13))):
        t, lam, mu = p*tf, p*lf, p*mf
        assert t/((lam+t)*(mu+t)) <= t/(p+t)**2 <= 1/(4*p)
        scalar_cases += 1
    for blocks in range(1, 13):
        assert 3**blocks * F(1, 3**blocks) == 1
    check_bytes()
    result = {
        'passed': True,
        'manifest_files_verified': len(manifest['files']),
        'unchanged_author_full_receipt_equal': True,
        'unchanged_base_audit_receipt_equal_except_elapsed_seconds': True,
        'unchanged_segmented_audit_full_receipt_equal': True,
        'proof_and_audit_bytes_unchanged': True,
        'source_pin': manifest['theory_pin'],
        'historical_source_volume_bytes_identical': True,
        'beta': str(beta), 'schur_deficit': str(delta), 'Cmin_upper': str(cmin_upper),
        'bad_exponent_curvature_lower': str(bad_margin),
        'all_t_weight_exact_cases': scalar_cases, 'endpoint_cancellation_exact_cases': 12,
        'base_exact_phase_identities': 486, 'base_exact_two_resolvent_checks': 162,
        'segmented_allocation_cases': segmented_actual['allocation_case_count'],
        'segmented_exact_two_resolvent_checks': segmented_actual['exact_two_resolvent_checks'],
        'temporary_sources_removed': not Path(staging).exists(),
        'repository_network_or_external_service_access': False,
        'evidence_scope': {
            'exact_finite': 'algebraic Fourier/fibre/full inverse checks, integral allocations and queues',
            'rigorous_intervals': 'Arb global angular minima with derivative remainder; Collatz and whole-interval concavity',
            'diagnostics_only': 'author NumPy inverses, floating transfer/character reconstruction, sampled radii and grid minima',
            'analytic': 'all-length/all-ridge/true-cut and B=o(T) bounds are in the proofs, not inferred from finite checks',
        },
        'elapsed_seconds': time.monotonic()-started,
    }
    save(out/'validation.json', result)
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
