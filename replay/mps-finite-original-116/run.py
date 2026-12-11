#!/usr/bin/env python3
"""Replay §116 without editing the byte-preserved author or audit snapshots.

Requires python-flint==0.6.0 and sympy==1.14.0. From any working directory:
  python3 -B /checkout/replay/mps-finite-original-116/run.py --output /new/output

Only ROOT, SOURCE and the author's source_hashes callback are rebound in
memory. The callback verifies the exact pinned source prefixes in this
checkout, allowing subsequent append-only manuscript versions and shallow
clones without historical Git objects or network access. No numeric code,
precision, grid, scale, source convention or assertion is changed. All
generated results go to the requested new output directory.
"""
import os
for variable in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[variable] = '1'
import sys
sys.dont_write_bytecode = True
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil

BUNDLE = Path(__file__).resolve().parent
REPOSITORY = BUNDLE.parents[1]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    manifest = json.loads((BUNDLE/'manifest.json').read_text())
    for name, expected in manifest['files'].items():
        data = (BUNDLE/name).read_bytes()
        assert len(data) == expected['bytes'] and digest(data) == expected['sha256'], name

    def source_hashes():
        result = {}
        for name, expected in manifest['source_prefixes'].items():
            data = (REPOSITORY/name).read_bytes()[:expected['bytes']]
            assert len(data) == expected['bytes'] and digest(data) == expected['sha256'], name
            result[name] = digest(data)
        return result

    source_hashes()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    author_dir, independent_dir = output/'author', output/'independent'
    author_dir.mkdir()
    independent_dir.mkdir()
    # The exact script bytes are needed by the unchanged in-program hash checks.
    for name in ('proof.txt', 'check.py', 'derive_bounds.py'):
        shutil.copyfile(BUNDLE/'author'/name, author_dir/name)
    author = load('mps116_author', BUNDLE/'author/check.py')
    author.ROOT = author_dir
    author.source_hashes = source_hashes
    author.run()
    bounds = load('mps116_bounds', BUNDLE/'author/derive_bounds.py')
    bounds.ROOT = author_dir
    bounds.run()
    independent = load('mps116_independent', BUNDLE/'independent/independent_recheck.py')
    independent.ROOT, independent.SOURCE = independent_dir, author_dir
    independent.main()

    comparisons = {}
    for relative, omitted in (
        ('author/check-result.json', {'elapsed_seconds'}),
        ('author/bounds-result.json', {'input_certificate_sha256'}),
        ('independent/independent-result.json', {'seconds', 'max_rss_bytes', 'input_sha256'}),
    ):
        frozen = json.loads((BUNDLE/relative).read_text())
        actual = json.loads((output/relative).read_text())
        changed = {key for key in frozen.keys() | actual.keys() if frozen.get(key) != actual.get(key)}
        assert changed <= omitted, (relative, changed)
        comparisons[relative] = {'mathematical_fields_identical': True, 'changed_fields': sorted(changed)}
    # Retain computed evidence, remove redundant scratch source copies.
    for name in ('proof.txt', 'check.py', 'derive_bounds.py'):
        (author_dir/name).unlink()
    receipt = {'status': 'PASS', 'theory_pin': manifest['theory_pin'],
               'source_prefixes_verified': source_hashes(),
               'snapshot_files_verified': len(manifest['files']),
               'comparisons': comparisons,
               'author_full_scale_replay': True,
               'independent_selected_matrix_scales': 9,
               'independent_scalar_reconstruction': 'all author scale enclosures',
               'duplicate_scratch_sources_removed': True}
    (output/'receipt.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(json.dumps(receipt, indent=2), flush=True)


if __name__ == '__main__':
    main()
