#!/usr/bin/env python3
"""Portable §25 replay: immutable arithmetic, adapted source locations only."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import types

if not __debug__ or sys.flags.optimize:
    raise SystemExit('Assertions required; remove -O/-OO and PYTHONOPTIMIZE.')

BASE = Path(__file__).resolve().parent
ANTECEDENT = BASE.parent / 'rotor-physical-gap-24'
PROVENANCE = json.loads((BASE / 'provenance.json').read_text())
assert PROVENANCE['theory_sha'] == '013b719c03379627d4afb6152c666f40ed6ed67f'
for rel, digest in PROVENANCE['payload_sha256'].items():
    assert hashlib.sha256((BASE / rel).read_bytes()).hexdigest() == digest, rel

# This runs the unchanged portable antecedent, including every decoder cell,
# before accepting its output as evidence for the extension's scalar replay.
native = subprocess.run([sys.executable, '-B', str(ANTECEDENT / 'check_exact.py')],
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
assert native.returncode == 0, native.stderr.decode()
assert not native.stderr, native.stderr.decode()
assert native.stdout == (ANTECEDENT / 'author/check-output.txt').read_bytes()
assert native.stdout == (ANTECEDENT / 'evidence/portable-stdout.txt').read_bytes()
print('PASS unchanged native Section 24 replay: all 4194304 decoder cells')


class PortableInputs:
    """Resolve only the exact named inputs of the preserved extension."""
    paths = {
        'inputs/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.txt':
            ANTECEDENT / 'inputs/rotor-main.txt',
        'inputs/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.txt':
            BASE / 'inputs/continuation-through-24.txt',
        'antecedent-24/author/check_exact.py':
            ANTECEDENT / 'author/check_exact.py',
        'antecedent-24/author/check-output.txt':
            ANTECEDENT / 'author/check-output.txt',
        'antecedent-executed.txt':
            ANTECEDENT / 'evidence/portable-stdout.txt',
    }

    def __truediv__(self, path):
        return self.paths[path]


module = types.ModuleType('preserved_extension_checker')
module.__file__ = str(BASE / 'author/check_extension.py')
module._PORTABLE_BASE = PortableInputs()
source = (BASE / 'author/check_extension.py').read_text()
original = 'BASE=Path(__file__).resolve().parent'
assert source.count(original) == 1
# Only source acquisition changes. The author file and all arithmetic recipes
# remain byte-identical to the audited input.
source = source.replace(original, 'BASE=_PORTABLE_BASE')
exec(compile(source, module.__file__, 'exec', optimize=0), module.__dict__)
print('PASS portable Section 25 extension; endpoint display correction is (25.15)')
