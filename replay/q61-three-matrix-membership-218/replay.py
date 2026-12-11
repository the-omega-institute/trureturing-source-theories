#!/usr/bin/env python3
"""Rerun the two preserved exact checkers and compare approved output bytes.

This is a preparation wrapper, not an additional independent review.
Run from any directory: python3 -I -B /path/to/this/replay.py
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError('Assertions must remain enabled')
    manifest = json.loads((ROOT / 'manifest.json').read_text())

    def verify_bytes():
        for record in manifest['files']:
            content = (ROOT / record['path']).read_bytes()
            assert len(content) == record['bytes'], record['path']
            assert hashlib.sha256(content).hexdigest() == record['sha256'], record['path']

    verify_bytes()
    runs = []
    for directory, script, output in (
        ('q61-three-matrix-membership', 'replay.py', 'replay-output.json'),
        ('q61-three-matrix-membership-audit', 'independent_replay.py',
         'independent-replay-output.json'),
    ):
        folder = ROOT / directory
        result = subprocess.run(
            [sys.executable, '-I', '-B', str(folder / script)],
            cwd=folder, capture_output=True, text=True, check=True,
        )
        assert not result.stderr, result.stderr
        runs.append({'program': directory + '/' + script, 'exit_code': result.returncode,
                     'stderr_empty': True, 'stdout': json.loads(result.stdout),
                     'output_sha256': hashlib.sha256((folder / output).read_bytes()).hexdigest()})
    verify_bytes()
    independent = json.loads((ROOT / 'q61-three-matrix-membership-audit' /
                              'independent-replay-output.json').read_text())
    assert independent['checks_passed'] is True
    print(json.dumps({'PASS': True, 'approved_output_bytes_match': True,
                      'arithmetic': independent['arithmetic'],
                      'theory_pin': manifest['theory_pin'],
                      'claims': manifest['claims'], 'runs': runs}, indent=2))


if __name__ == '__main__':
    main()
