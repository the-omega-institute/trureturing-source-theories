#!/usr/bin/env python3
"""Reusable exact Q6.1 reset-family solver and reader replay launcher.

Python 3.12+, standard library. Field pairs mean a+b*sqrt(2).
No expanded huge word, external process, network call or Lean is used.
"""
import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


class RationalArgumentParser(argparse.ArgumentParser):
    def _parse_optional(self, arg_string):
        # argparse's numeric exception normally recognizes decimals, not -1/8.
        if re.fullmatch(r'-[0-9]+/[0-9]+', arg_string):
            return None
        return super()._parse_optional(arg_string)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def check_bundle(antecedent=None):
    manifest = json.loads((HERE/'provenance.json').read_text())
    for row in manifest['local_inputs']:
        path = (HERE/row['path']).resolve()
        assert path.is_relative_to(HERE), row['path']
        assert digest(path) == row['sha256'], row['path']
    if antecedent is not None:
        for row in manifest['antecedent_dependencies']:
            assert digest(antecedent/row['path']) == row['sha256'], row['path']
    return manifest


def uniform():
    return load('q61_uniform_reader', HERE/'varying/replay.py')


def stored_witnesses(module):
    data = json.loads((HERE/'varying/compressed-witnesses.json').read_text())
    for case in data['cases']:
        module.verify_serialized(case)
    return len(data['cases'])


def replay(antecedent):
    """Reproduce original checks, compare retained evidence, discard duplicates."""
    check_bundle(antecedent)
    records = {}
    with tempfile.TemporaryDirectory(prefix='q61-reader-') as scratch:
        root = Path(scratch)
        previous = {k: os.environ.get(k) for k in ('Q61_REPLAY_OUT', 'Q61_ANTECEDENT_DIR')}
        try:
            os.environ['Q61_ANTECEDENT_DIR'] = str(antecedent)
            for family in ('varying', 'alternating'):
                output = root/family
                output.mkdir()
                os.environ['Q61_REPLAY_OUT'] = str(output)
                stream = io.StringIO()
                with contextlib.redirect_stdout(stream):
                    module = load('q61_'+family+'_reproduction', HERE/family/'replay.py')
                    module.main()
                receipt_name = 'receipt.json' if family == 'varying' else 'replay-result.json'
                generated = json.loads((output/receipt_name).read_text())
                original = json.loads((HERE/family/'original-receipt.json').read_text())
                assert generated['status'] == original['status'] == 'PASS'
                assert generated['counts'] == original['counts']
                assert (output/'compressed-witnesses.json').read_bytes() == (HERE/family/'compressed-witnesses.json').read_bytes()
                if family == 'varying':
                    for key in ('small_scans', 'shortening', 'certificates', 'maximum_bruteforce_duration'):
                        assert generated[key] == original[key], key
                    stored = stored_witnesses(module)
                else:
                    for key in ('exact_ties', 'finite_physical_scans', 'expanded_original_products', 'compressed_original_products', 'cluster'):
                        assert generated[key] == original[key], key
                    assert (output/'fixture-replay.json').read_bytes() == (HERE/family/'fixture-replay.json').read_bytes()
                    stored = len(generated['compressed_original_products'])
                records[family] = {
                    'status': 'PASS', 'counts': generated['counts'],
                    'retained_witness_bytes_reproduced': True,
                    'retained_witness_sha256': digest(HERE/family/'compressed-witnesses.json'),
                    'case_count': stored, 'stdout': stream.getvalue(),
                }
        finally:
            for key, value in previous.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value
    check_bundle(antecedent)
    return {'status': 'PASS', 'replays': records, 'temporary_outputs_cleaned': True,
            'scope': 'fresh exact finite reproduction; existing independent audits retain their own scope; no ingestion or Lean'}


def solve(args):
    check_bundle()
    m = uniform()
    alpha, bonus = m.unpack(args.alpha), m.unpack(args.epsilon)
    # Validate the promised representation and ranges before the audited solver.
    if not (alpha.b and m.ONE/4 < alpha < m.ONE/2 and m.ZERO <= bonus <= m.ONE/8):
        raise ValueError('requires irrational alpha in (1/4,1/2), bonus in [0,1/8], both in Q(sqrt(2))')
    result = m.solve(alpha, bonus)
    response = {'value': result['value'].pair(),
                'winning_durations': [str(result['rows'][i]['q']) for i in result['winners']],
                'cutoff': str(result['cap']) if result['cap'] is not None else None}
    if args.theta is not None:
        response['value_le_threshold'] = m.closed(result, m.unpack(args.theta))
    if args.witness is not None:
        if bonus == m.ZERO:
            raise ValueError('zero bonus has value zero; positive-return witness is inapplicable')
        data, record = m.certify(result, 'user_input')
        m.verify_serialized(data)
        args.witness.write_text(json.dumps({'cases': [data]}, separators=(',', ':'))+'\n')
        response['certificate'] = record
        response['witness_sha256'] = digest(args.witness)
    return response


def main():
    if sys.version_info < (3, 12):
        raise RuntimeError('Python 3.12 or newer required')
    parser = RationalArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    s = sub.add_parser('solve', help='exact solve, optional closed comparison and real SLP')
    s.add_argument('--alpha', nargs=2, required=True, metavar=('RATIONAL', 'SQRT2_COEFF'))
    s.add_argument('--epsilon', nargs=2, required=True, metavar=('RATIONAL', 'SQRT2_COEFF'))
    s.add_argument('--theta', nargs=2, metavar=('RATIONAL', 'SQRT2_COEFF'))
    s.add_argument('--witness', type=Path)
    v = sub.add_parser('verify', help='read actual stored grammar and recompute original products')
    v.add_argument('witness', type=Path, nargs='?', default=HERE/'varying/compressed-witnesses.json')
    r = sub.add_parser('replay', help='reproduce both independent replays and original fixture')
    r.add_argument('--antecedent', type=Path, default=HERE.parent/'q61-reset-cutoff-pell-20261204')
    args = parser.parse_args()
    if args.command == 'solve':
        result = solve(args)
    elif args.command == 'verify':
        check_bundle()
        m = uniform()
        data = json.loads(args.witness.read_text())
        for case in data['cases']:
            m.verify_serialized(case)
        result = {'status': 'PASS', 'cases': len(data['cases']), 'sha256': digest(args.witness)}
    else:
        result = replay(args.antecedent.resolve())
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
