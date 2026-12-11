#!/usr/bin/env python3
"""Portable §117 replay, using the existing §116 carrier without copying it.

Requires Python 3 and python-flint==0.6.0. From a Theory checkout:
  python3 -B /path/to/this/bundle/run.py --repo . --output /new/output

Preserved author/audit snapshots remain byte-exact. Only location, output
and source-identity plumbing is adapted in memory; numerical routines,
precision, grids, interval radii and assertions are unchanged. Source byte
prefixes, rather than a historical checkout HEAD, permit later pure appends.
"""
import os
for key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[key] = '1'
import argparse
import ast
import contextlib
import hashlib
import json
from pathlib import Path
import resource
import subprocess
import sys
import time
import types

sys.dont_write_bytecode = True
BUNDLE = Path(__file__).resolve().parent


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return json.loads(path.read_text())


class Locations(ast.NodeTransformer):
    """Replace named path assignments only, leaving all mathematical AST intact."""
    def __init__(self, values):
        self.values, self.seen = values, set()

    def visit_Assign(self, node):
        if len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in self.values:
                self.seen.add(name)
                node.value = ast.Call(func=ast.Name(id='Path', ctx=ast.Load()),
                                      args=[ast.Constant(str(self.values[name]))], keywords=[])
        return node


def load(name, relative, locations=None, prefix_check=False):
    path = BUNDLE/relative
    tree = ast.parse(path.read_text(), filename=str(path))
    if locations:
        adapter = Locations(locations)
        tree = adapter.visit(tree)
        assert adapter.seen == set(locations), (relative, adapter.seen)
    if prefix_check:
        matches = 0
        for node in ast.walk(tree):
            if isinstance(node, ast.Assert) and any(
                isinstance(call, ast.Call) and isinstance(call.func, ast.Attribute)
                and isinstance(call.func.value, ast.Name)
                and call.func.value.id == 'subprocess' and call.func.attr == 'check_output'
                for call in ast.walk(node.test)):
                # Replace only the historical Git HEAD equality assertion.
                # The original mathematical/source assertions remain intact.
                node.test = ast.Name(id='_SOURCE_PREFIXES_VERIFIED', ctx=ast.Load())
                matches += 1
        assert matches == 1
    ast.fix_missing_locations(tree)
    module = types.ModuleType(name)
    module.__file__ = str(path)  # Preserves the original script self-hash.
    module._SOURCE_PREFIXES_VERIFIED = prefix_check
    exec(compile(tree, str(path), 'exec'), module.__dict__)
    return module


class PrefixRepository:
    """Read-only view: only audited manuscript reads return verified prefixes."""
    def __init__(self, root, prefixes):
        self.root, self.prefixes = root, prefixes

    def __truediv__(self, name):
        name = str(name)
        if name in self.prefixes:
            return PrefixFile(self.root/name, self.prefixes[name])
        return self.root/name


class PrefixFile:
    def __init__(self, path, record):
        self.path, self.record = path, record

    def read_bytes(self):
        data = self.path.read_bytes()[:self.record['bytes']]
        assert len(data) == self.record['bytes'] and sha(data) == self.record['sha256']
        return data


def compare(reference, actual, omitted=()):
    left, right = read_json(reference), read_json(actual)
    changed = {k for k in left.keys() | right.keys() if left.get(k) != right.get(k)}
    assert changed <= set(omitted), (actual.name, sorted(changed))
    return {'all_mathematical_fields_identical': True,
            'changed_location_or_timing_fields': sorted(changed)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    repo, output = args.repo.resolve(), args.output.resolve()
    manifest = read_json(BUNDLE/'manifest.json')
    for name, record in manifest['files'].items():
        data = (BUNDLE/name).read_bytes()
        assert len(data) == record['bytes'] and sha(data) == record['sha256'], name
    source_digests = {}
    for name, record in manifest['source_prefixes'].items():
        source_digests[name] = sha(PrefixFile(repo/name, record).read_bytes())
    for name, record in manifest['reused_carrier'].items():
        data = (repo/name).read_bytes()
        assert len(data) == record['bytes'] and sha(data) == record['sha256'], name
    import flint
    assert flint.__version__ == '0.6.0', flint.__version__
    output.mkdir(parents=True, exist_ok=False)
    stages, comparisons = {}, {}

    def stage(name, operation):
        directory = output/name
        directory.mkdir()
        started = time.monotonic()
        with (directory/'stdout.log').open('w') as out, (directory/'stderr.log').open('w') as err:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                operation(directory)
        stages[name] = {'exit_code': 0, 'elapsed_seconds': time.monotonic()-started}
        print('PASS:', name, flush=True)

    def author_replay(directory):
        author = load('mps117_author', 'author/low_band_certificate.py', {'REPO': repo})
        author.ROOT = directory
        author.main()
        comparisons['author'] = compare(BUNDLE/'author/low-band-certificate.json',
            directory/'low-band-certificate.json', ('elapsed_seconds', 'credited_kernel_code', 'source_hashes'))
        actual = read_json(directory/'low-band-certificate.json')
        # The unchanged author records whole current files. Later appends may
        # extend those files; the audited prefix is checked independently.
        assert actual['source_hashes'] == {
            name: sha((repo/name).read_bytes()) for name in source_digests}
        assert actual['script_sha256'] == manifest['files']['author/low_band_certificate.py']['sha256']

    def independent_replay(directory):
        independent = load('mps117_independent', 'independent/independent_check.py', prefix_check=True)
        # argparse's path type must remain pathlib.Path; parse the supplied
        # arguments first, then substitute only args.repo, not other path uses.
        original_parse = independent.argparse.ArgumentParser.parse_args

        def parse_with_prefix(parser, *args, **kwargs):
            parsed = original_parse(parser, *args, **kwargs)
            parsed.repo = PrefixRepository(repo, manifest['source_prefixes'])
            return parsed

        independent.argparse = types.SimpleNamespace(ArgumentParser=type(
            'PrefixParser', (argparse.ArgumentParser,), {'parse_args': parse_with_prefix}))
        independent.main()
        comparisons['independent'] = compare(BUNDLE/'independent/independent-result.json',
                                              directory/'independent-result.json', ('elapsed_seconds',))

    def scalar_replay(directory):
        scalar = load('mps117_scalar', 'independent/scalar_check.py', {'ROOT': directory, 'REPO': repo})
        scalar.main()
        comparisons['scalar'] = compare(BUNDLE/'independent/scalar-result.json', directory/'scalar-result.json')

    def structural_replay(directory):
        structural = load('mps117_structural', 'independent/structural_check.py')
        # That script uses __file__ only for its output location; no self-hash.
        structural.__file__ = str(directory/'structural_check.py')
        structural.main()
        comparisons['structural'] = compare(BUNDLE/'independent/structural-result.json',
                                            directory/'structural-result.json')

    before_argv = sys.argv
    try:
        stage('author', author_replay)
        sys.argv = ['independent_check.py', '--repo', str(repo),
                    '--author-evidence', str(BUNDLE/'author'), '--output', str(output/'independent')]
        stage('independent', independent_replay)
        stage('scalar', scalar_replay)
        stage('structural', structural_replay)
    finally:
        sys.argv = before_argv
    env = {**os.environ, 'GIT_NO_LAZY_FETCH': '1', 'GIT_OPTIONAL_LOCKS': '0'}
    head = subprocess.run(['git', '-C', str(repo), 'rev-parse', 'HEAD'],
                          env=env, capture_output=True, text=True)
    receipt = {
        'status': 'PASS', 'assigned_theory_revision': manifest['assigned_theory_revision'],
        'observed_checkout_head': head.stdout.strip() if head.returncode == 0 else None,
        'identity_basis': 'Exact audited manuscript prefixes and exact existing section-116 carrier hashes.',
        'preserved_evidence_files_verified': len(manifest['files']),
        'source_prefixes_verified': source_digests, 'stages': stages, 'comparisons': comparisons,
        'python_flint': flint.__version__, 'precision_bits': 512, 'threads': 1,
        'maximum_rss_native_units': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'rss_units': 'bytes on macOS; KiB on Linux',
        'scope': 'Full new author and independent matrix replays, plus scalar and structural checks; older section-116 inverse scales are reused, not recomputed.',
        'duplicate_kernel_or_scratch_sources_created': False,
    }
    (output/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')


if __name__ == '__main__':
    main()
