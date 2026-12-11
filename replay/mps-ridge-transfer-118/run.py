#!/usr/bin/env python3
"""Offline replay of byte-preserved MPS author and independent exact checks.

Only source identity / local input reads are redirected. No mathematical code
is edited. No checker main is called. All output goes to --output.
"""
import argparse
import contextlib
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import runpy
import subprocess
import time
from unittest.mock import patch

os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
ROOT = Path(__file__).resolve().parent
ORIGINAL_REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
ORIGINAL_AUTHOR = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/dec11-original-frontiers/continuation-dec12/mps-physical-ridge-continuation')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path,
                        help='new output directory, separate from packet snapshots')
    parser.add_argument('--repo', type=Path,
                        help='optional Theory repository for extra immutable Git verification')
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists():
        raise SystemExit('--output must be a new directory')
    if output == ROOT or ROOT in output.parents:
        raise SystemExit('--output must be outside the immutable packet')
    manifest = json.loads((ROOT/'manifest.json').read_text())
    for name, rec in manifest['files'].items():
        data = (ROOT/name).read_bytes()
        assert len(data) == rec['bytes'] and digest(data) == rec['sha256'], name
    sources = {}
    routes = {}
    for rec in manifest['sources']:
        data = gzip.decompress((ROOT/rec['snapshot']).read_bytes())
        assert len(data) == rec['bytes'] and digest(data) == rec['sha256']
        assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == rec['git_blob']
        sources[rec['path']] = data
        for pin in rec['pins']:
            routes[pin+':'+rec['path']] = data
    live_reads = []
    if args.repo:
        env = {**os.environ, 'GIT_NO_LAZY_FETCH':'1', 'GIT_OPTIONAL_LOCKS':'0'}
        for ref, expected in routes.items():
            actual = subprocess.check_output(['git','show',ref],cwd=args.repo,env=env)
            assert actual == expected, ref
            live_reads.append(ref)
    output.mkdir(parents=True)
    original_read_bytes = Path.read_bytes
    original_read_text = Path.read_text
    source_reads = []
    input_reads = []

    def source_command(command, *a, **kw):
        assert not a and command[:2] == ['git','show'] and len(command) == 3, command
        ref = command[2]
        assert ref in routes, ref
        source_reads.append(ref)
        return routes[ref]

    def input_route(path):
        if path.parent == ORIGINAL_AUTHOR:
            candidate = ROOT/'author'/path.name
            assert candidate.is_file(), str(path)
            input_reads.append('author/'+path.name)
            return candidate
        return None

    def byte_reader(path, *a, **kw):
        try:
            relative = str(path.relative_to(ORIGINAL_REPO))
        except ValueError:
            relative = None
        if relative is not None:
            assert relative in sources, relative
            input_reads.append('pinned-source/'+relative)
            return sources[relative]
        routed = input_route(path)
        return original_read_bytes(routed if routed is not None else path, *a, **kw)

    def text_reader(path, *a, **kw):
        routed = input_route(path)
        return original_read_text(routed if routed is not None else path, *a, **kw)

    started = time.monotonic()
    author_results = {}
    timings = {}
    print('Packet hashes and immutable source snapshots verified.', flush=True)
    with patch.object(subprocess,'check_output',source_command), \
         patch.object(Path,'read_bytes',byte_reader), \
         patch.object(Path,'read_text',text_reader):
        author = runpy.run_path(str(ROOT/'author'/'checks.py'),run_name='__packet_author__')
        expected = json.loads((ROOT/'author'/'verification.json').read_text())
        for name in ['source','rates','deletion','physical']:
            print('Running exact author '+name+' checks.', flush=True)
            t0 = time.monotonic()
            callback = {'source':'source_checks','rates':'rate_checks','deletion':'deletion_checks','physical':'physical_checks'}[name]
            author_results[name] = author[callback]()
            # No numerical tolerance: hashes, exact rationals, machine floats,
            # and every recorded Arb interval string must all reproduce.
            assert author_results[name] == expected[name], name+' receipt mismatch'
            timings['author_'+name] = time.monotonic()-t0
            print('PASS author '+name+'; all mathematical fields equal.', flush=True)
        print('Running exact independent implementation.', flush=True)
        t0 = time.monotonic()
        captured = io.StringIO()
        with contextlib.redirect_stdout(captured):
            runpy.run_path(str(ROOT/'independent'/'independent_recheck.py'),run_name='__packet_independent__')
        independent_text = captured.getvalue()
        independent = json.loads(independent_text)
        expected_independent = json.loads((ROOT/'independent'/'independent-recheck.json').read_text())
        assert {k:v for k,v in independent.items() if k != 'elapsed_seconds'} == {
            k:v for k,v in expected_independent.items() if k != 'elapsed_seconds'}
        timings['independent'] = time.monotonic()-t0
        print('PASS independent implementation; all mathematical fields equal.', flush=True)
    (output/'author-replay.json').write_text(json.dumps(author_results,indent=2)+'\n')
    (output/'independent-replay.json').write_text(independent_text)
    receipt = {
        'status':'passed', 'packet_manifest_sha256':digest((ROOT/'manifest.json').read_bytes()),
        'fixed_theory_pin':manifest['theory_pin'],
        'author_fields_equal':{k:True for k in author_results},
        'independent_fields_equal_except_elapsed_seconds':True,
        'byte_exact_checkers':True, 'mathematical_code_changes':0,
        'author_callbacks':['source_checks','rate_checks','deletion_checks','physical_checks'],
        'author_main_writer_bypassed':True,
        'source_adapter':'hash-verified pinned snapshots; not mutable working-tree reads',
        'snapshot_git_reads':source_reads, 'adapted_input_reads':input_reads,
        'extra_live_immutable_git_reads':live_reads,
        'timings_seconds':timings, 'elapsed_seconds':time.monotonic()-started,
        'limits':'Diagnostic finite identities and inequalities; no original low-band existence, asymptotic auxiliary rate, all-sector W5, Lean/kernel or official acceptance.'
    }
    (output/'validation.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print('MPS_RIDGE_TRANSFER_118_ALL_EXACT_CHECKS_PASSED',flush=True)


if __name__ == '__main__':
    main()
