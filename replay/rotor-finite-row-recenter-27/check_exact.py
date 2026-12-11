#!/usr/bin/env python3
"""Compact replay of unchanged supplied author and independent audit programs.

Requires Python >=3.9 and mpmath. No network, Git mutation or implicit writes.
In the published repository run python3 -B replay/rotor-finite-row-recenter-27/check_exact.py.
During preparation pass --repository /path/to/the/existing/Theory/checkout.
Results are diagnostics and finite identities; analytic proofs remain necessary.
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import time

HERE = Path(__file__).resolve().parent
PIN = 'd5ef7edc52fdf894dd1efe387d4a63070d76acb4'
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0',
           PYTHONDONTWRITEBYTECODE='1')


def git(repository, *args):
    return subprocess.check_output(['git', *args], cwd=repository, env=ENV)


def unchanged_module(relative, name):
    path = HERE / relative
    namespace = {'__name__': name, '__file__': str(path)}
    exec(compile(path.read_bytes(), str(path), 'exec'), namespace)
    return namespace


def main():
    assert __debug__, 'Run with assertions enabled, without -O or -OO.'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', type=Path, default=HERE.parents[1])
    args = parser.parse_args()
    repository = args.repository.resolve()
    started = time.monotonic()
    manifest = json.loads((HERE / 'provenance.json').read_text())
    assert manifest['theory_pin'] == PIN
    assert git(repository, 'cat-file', '-t', PIN).strip() == b'commit'
    checked = {}
    for path, expected in manifest['source_inputs'].items():
        data = git(repository, 'cat-file', 'blob', PIN + ':' + path)
        digest = sha256(data).hexdigest()
        assert digest == expected['sha256'], path
        oid = git(repository, 'rev-parse', PIN + ':' + path).decode().strip()
        assert oid == expected['blob_oid'], path
        checked[path] = {'sha256': digest, 'blob_oid': oid}
    payload = {}
    for path, expected in manifest['preserved_payload'].items():
        digest = sha256((HERE / path).read_bytes()).hexdigest()
        assert digest == expected['sha256'], path
        payload[path] = digest
    # These critical identities are also explicitly stated by the supplied audit.
    assert payload['author/proof.txt'] == '472f0974672bbf05cb099e2f0e0f2c243057a178aadb1c8a84725edac6a08311'
    assert payload['attributed/localization-audit.txt'] == '67dcf215543e569d55bbae7b76bec23dddc023e0a249e909069e2a242cddbfc5'
    review = (HERE / 'audit/review.txt').read_text()
    assert 'Review recommendation: APPROVE, within the explicit scope below.' in review

    author = unchanged_module('author/check.py', 'preserved_author_replay')
    # Source transport only: every original mathematical function runs unchanged.
    author.update(ROOT=repository, PIN=PIN, ENV=ENV)
    assert author['source_checks']() == {
        path: item['sha256'] for path, item in checked.items()
        if path in (
            'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md',
            'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md',
            'replay/rotor-growing-depth-26/author/proof.txt',
            'replay/rotor-growing-depth-26/audit/review.txt')}
    author_functions = {
        'exact_kernel_checks': 'exact_kernel_checks',
        'rare_mass_checks': 'rare_mass_checks',
        'original_integer_basis': 'integer_basis_checks',
        'finite_row_detuning': 'detuning_checks',
        'signed_odd_moment_parity': 'parity_checks',
        'optimizer_counterexample': 'optimizer_counterexample',
        'risk_correction_checks': 'gaussian_correction_checks',
    }
    author_result = {key: author[fn]() for key, fn in author_functions.items()}
    original_author = json.loads((HERE / 'author/original-verification.json').read_text())
    # JSON round-trip accounts for integer object keys in the original Python return.
    for key, value in author_result.items():
        assert json.loads(json.dumps(value)) == original_author[key], key

    independent = unchanged_module('audit/independent_check.py', 'preserved_independent_replay')
    independent_functions = {
        'integer_detuning': 'integer_and_detuning',
        'exact_shell_algebra': 'rational_fourier_algebra',
        'physical_mass': 'physical_mass_diagnostics',
        'risk_correction': 'edgeworth_normalization',
    }
    independent_result = {
        key: independent[fn]() for key, fn in independent_functions.items()}
    original_independent = json.loads((HERE / 'audit/original-verification.json').read_text())
    for key, value in independent_result.items():
        assert json.loads(json.dumps(value)) == original_independent[key], key

    result = {
        'PASS': True,
        'theory_pin': PIN,
        'source_inputs': checked,
        'preserved_payload_sha256': payload,
        'author_finite_checks': author_result,
        'independent_finite_checks': independent_result,
        'all_math_outputs_match_original_receipts': True,
        'transport': {
            'modules': 'Original bytes executed under non-main names.',
            'author': 'ROOT/PIN/ENV overridden for explicit pinned source checks only.',
            'provenance': 'Local absolute-path/HEAD/status provenance functions are not called; manifest checks verify the exact portable payload and pinned sources.',
            'independent': 'All four original mathematical functions run without modifications.',
        },
        'limitations': [
            'Finite algebra and labeled quadrature diagnostics do not certify analytic uniformity or an exact physical argmin.',
            'No physical full-horizon simulation, policy enumeration, adaptive tail vanishing or local full-feedback limit.',
            'No new mathematical review vote, ingestion, Lean, coverage, settlement or external write.',
        ],
        'elapsed_seconds': round(time.monotonic() - started, 3),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
