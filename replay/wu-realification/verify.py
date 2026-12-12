#!/usr/bin/env python3
"""Run the mathematical fixtures without writing generated repository products."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import hashlib
import json
import os
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def main():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OPENBLAS_NUM_THREADS='1',
               OMP_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1', MKL_NUM_THREADS='1')
    manifest = json.loads((HERE / 'provenance.json').read_text())
    for entry in manifest['programs']:
        assert hashlib.sha256((HERE / entry['path']).read_bytes()).hexdigest() == entry['sha256']
    reports = {}
    for name in ['exact_flag.py', 'independent_exact.py', 'tensor_diagnostics.py', 'car_norm_diagnostics.py']:
        p = subprocess.run([sys.executable, '-B', str(HERE / name)], capture_output=True, env=env, check=True)
        assert not p.stderr, (name, p.stderr.decode())
        report = json.loads(p.stdout)
        assert report['status'] == 'PASS', name
        if name == 'exact_flag.py':
            assert report['exact_checks'] == 195
            assert hashlib.sha256(p.stdout).hexdigest() == '1e33f6e66118a81414be187457a5fcdfe9767c8b2fb8d02e25158cbcfb6f25e3'
        elif name == 'independent_exact.py':
            assert report['independent_exact_checks'] == 1239
        elif name == 'tensor_diagnostics.py':
            assert report['faithful_cases'] == 36
            assert len(report['singular_boundary_cases']) == 9
        else:
            assert len(report['fixtures']) == 4
            assert sum(report['exact_pauli'][str(n) + '_flag_modes']['strings_checked'] for n in range(1, 5)) == 340
        reports[name] = {'status': report['status'], 'stdout_sha256': hashlib.sha256(p.stdout).hexdigest(),
                         'summary': {k: v for k, v in report.items() if k in [
                             'exact_checks', 'independent_exact_checks', 'faithful_cases',
                             'max_absolute_errors', 'exact_pauli', 'fixtures', 'singular_boundary_cases']}}
    # rho=(I+(3/5)Y)/2 and its conjugate commute, with swapped probabilities
    # (4/5,1/5). Their Chernoff midpoint is sqrt(1-(3/5)^2)=4/5.
    q = F(4, 5)
    assert q*q == 1-F(3, 5)**2
    testing = []
    for n in range(1, 9):
        error = sum((F(comb(n, k), 2) * min(F(4, 5)**k * F(1, 5)**(n-k),
                                               F(1, 5)**k * F(4, 5)**(n-k))
                     for k in range(n+1)), F(0))
        gap = q**n / 2
        assert error <= gap
        testing.append({'N': n, 'exact_error': str(error), 'exact_gap': str(gap)})
    assert testing[0]['exact_error'] == '1/5' and testing[0]['exact_gap'] == '2/5'
    # Real identical states have error/gap 1/2; orthogonal conjugates have 0.
    for q0, error in [(F(1), F(1, 2)), (F(0), F(0))]:
        assert all(q0**n / 2 == error for n in range(1, 9))
    print(json.dumps({'status': 'PASS', 'scope': 'exact finite identities and numerical physical diagnostics; no universal proof by sampling',
                      'reports': reports, 'exact_binary_testing': testing}, indent=2))


if __name__ == '__main__':
    main()
