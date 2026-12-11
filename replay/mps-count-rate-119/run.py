#!/usr/bin/env python3
"""Replay preserved small checks; never edit packet inputs or read a checkout."""
import argparse
from fractions import Fraction as F
import hashlib
from itertools import product
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    packet = Path(__file__).resolve().parent
    out = args.output.resolve()
    if out == packet or packet in out.parents:
        parser.error('output must be outside the immutable packet')
    out.mkdir(parents=True, exist_ok=False)
    manifest = json.loads((packet / 'manifest.json').read_text())
    for name, record in manifest['files'].items():
        p = packet / name
        assert p.stat().st_size == record['bytes'], name
        assert digest(p) == record['sha256'], name

    # The exact historical script writes beside __file__. Copy it, unchanged,
    # into a short-lived directory under the requested output, then remove it.
    with tempfile.TemporaryDirectory(prefix='checker-', dir=out) as stage:
        checker = Path(stage) / 'independent_checks.py'
        shutil.copyfile(packet / 'independent/independent_checks.py', checker)
        proc = subprocess.run([sys.executable, '-B', str(checker)],
                              capture_output=True, text=True, check=False)
        (out / 'earlier-checker.stdout.log').write_text(proc.stdout)
        (out / 'earlier-checker.stderr.log').write_text(proc.stderr)
        if proc.returncode:
            raise RuntimeError('historical checker exit ' + str(proc.returncode))
        actual = json.loads(checker.with_name('independent-checks.json').read_text())
    expected = json.loads((packet / 'independent/expected.json').read_text())
    diagnostic = 'bad_source_actual_2D_over_7_approx'
    exact_actual = {k: v for k, v in actual.items() if k != diagnostic}
    exact_expected = {k: v for k, v in expected.items() if k != diagnostic}
    assert exact_actual == exact_expected
    assert math.isclose(actual[diagnostic], expected[diagnostic], rel_tol=1e-13, abs_tol=1e-16)
    (out / 'earlier-checker.json').write_text(json.dumps(actual, indent=2) + '\n')

    # Separate exact scalar controls for the final audit's all-t refinement.
    # These are finite examples; the general proof is in the approved prose.
    weight_cases = 0
    for p, factor_t, factor_l, factor_m in product(
            (F(1, 100), F(1, 3), F(1)),
            (F(1, 1000), F(1, 7), F(1), F(3), F(1000)),
            (F(1), F(2), F(11)), (F(1), F(3), F(13))):
        t, lam, mu = p * factor_t, p * factor_l, p * factor_m
        assert (p + t) ** 2 - 4 * p * t == (p - t) ** 2
        assert t / ((lam + t) * (mu + t)) <= t / (p + t) ** 2 <= 1 / (4 * p)
        weight_cases += 1
    px = F(3098986675611904, 77883695068359375)
    threshold = F(1, 100)
    assert 0 < threshold < px < F(1, 2)
    margin = (px - threshold) ** 2 / (7 * px * (1 - px))
    assert margin == F(86129515937358619480152030724081,
                       25956763263048367845010123431415808)
    assert margin > F(331819, 100000000) > F(158, 3110321)
    # All endpoints must be summed as energies: |{closed z}| 3^(-B)=1.
    for blocks in range(1, 13):
        assert 3 ** blocks * F(1, 3 ** blocks) == 1
    for path in packet.rglob('*'):
        assert path.name != '__pycache__'

    result = {
        'passed': True,
        'manifest_files_verified': len(manifest['files']),
        'historical_checker_exit': proc.returncode,
        'historical_exact_fields_equal': True,
        'historical_diagnostic_float_matches_tolerance': True,
        'historical_stderr_bytes': len(proc.stderr.encode()),
        'all_t_weight_exact_cases': weight_cases,
        'all_t_cases_include_t_below_p': True,
        'bad_exponent_curvature_lower_2Delta_over_7': str(margin),
        'bad_exponent_exceeds_0_00331819_and_pair_upper_exact': True,
        'endpoint_cancellation_exact_cases': 12,
        'temporary_checker_removed': not Path(stage).exists(),
        'scope': 'finite identity and scalar corroboration; no asymptotic filtered rate or kernel verification',
    }
    (out / 'validation.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
