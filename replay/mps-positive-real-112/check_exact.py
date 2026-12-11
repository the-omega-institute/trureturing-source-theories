#!/usr/bin/env python3
"""Portable core replay of MPS section 112; provenance bytes are preserved."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys

assert __debug__, 'Run with assertions enabled'
assert sys.version_info >= (3, 12), sys.version
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
ROOT = Path(__file__).resolve().parent
saved = json.loads((ROOT/'author-replay.json').read_text())
for name, key in [('proof.txt', 'proof_sha256'), ('replay.py', 'replay_sha256')]:
    assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == saved[key]
spec = importlib.util.spec_from_file_location('mps_author_replay', ROOT/'replay.py')
author = importlib.util.module_from_spec(spec)
spec.loader.exec_module(author)
author.ctx.prec = 224
author.ctx.threads = 1
assert author.circle_and_parent_checks() == saved['tensor_checks']
assert author.exact_coefficient_checks() == saved['charge_checks']
assert json.loads(json.dumps(author.finite_actual_pair_ridge_certificate())) == saved['finite_actual_source_certificate']
for a in [author.Q(1, 20), author.Q(12, 25), author.Q(7, 10)]:
    result = author.analytic_constants(a)
    wanted = next(c for c in saved['constants'] if c['a'] == result['a'])
    assert all(result[k] == wanted[k] for k in ['a', 'F', 'f'])
for k in range(3, 8):
    result = author.analytic_constants(author.Q(49, 100)-author.Q(1, 10**k))
    wanted = next(c for c in saved['small_s_limit'] if c['a'] == result['a'])
    assert all(result[x] == wanted[x] for x in ['a', 'F', 'f'])
subprocess.run([sys.executable, '-B', str(ROOT/'independent_audit.py')], check=True,
               env=dict(os.environ, PYTHONINTMAXSTRDIGITS='0'))
print('PASS: all author core checks, exact saved certificate, independent audit')
print('Historical input hashes are recorded in author-replay.json; the original')
print('full provenance reader was separately run in the delivery workspace.')
