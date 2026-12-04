"""Replay the unchanged independent mathematical checks; Python + numpy/sympy/mpmath.

Run: python3 -B docs/develop/petz-chart-free-equal-retained-20261204/check.py
Original author evidence stays read-only. All diagnostics must still pass.
The adapter replaces only the original main's filesystem-relative hash lookup.
"""
from pathlib import Path
import hashlib
import json
import math
import runpy

HERE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compare(actual, expected):
    if isinstance(expected, dict):
        assert actual.keys() == expected.keys()
        for key in expected:
            compare(actual[key], expected[key])
    elif isinstance(expected, list):
        assert len(actual) == len(expected)
        for left, right in zip(actual, expected):
            compare(left, right)
    elif isinstance(expected, float):
        # Cross-version numpy/BLAS rounding; every original assertion also runs.
        assert math.isclose(actual, expected, rel_tol=1e-10, abs_tol=1e-12)
    else:
        assert actual == expected, (actual, expected)


def main():
    manifest = json.loads((HERE/'input-manifest.json').read_text())
    for rel, identity in manifest['files'].items():
        path = HERE/rel
        assert path.stat().st_size == identity['bytes']
        assert sha(path) == identity['sha256'], rel
    for name, rel in manifest['source_map'].items():
        assert sha(HERE/rel) == manifest['source_sha256'][name], name
    original = json.loads((HERE/'independent/checks.json').read_text())
    assert original['source_sha256'] == manifest['source_sha256']
    assert original['status'] == 'PASS'
    audit = runpy.run_path(str(HERE/'independent/audit_checks.py'))
    checks = [
        ('local_entropy', 'local_entropy_checks'),
        ('exact_algebra', 'exact_symbolic_checks'),
        ('regular_root_conjugation', 'root_conjugation_checks'),
        ('physical_partitions', 'actual_partition_checks'),
        ('signed_partition', 'signed_refinement_checks'),
        ('near_cells', 'near_cell_checks'),
        ('high_precision_near_grouping', 'high_precision_near_grouping'),
        ('zero_and_small_loss', 'zero_and_small_loss_checks'),
    ]
    for name, function in checks:
        result = audit[function]()
        compare(result, original[name])
        print(name, 'PASS (original checks and preserved result)', flush=True)
    print(json.dumps({'status': 'PASS', 'unchanged_mathematical_functions': 8,
                      'pinned_sources': len(manifest['source_map']),
                      'formal_verification': False}))


if __name__ == '__main__':
    main()
