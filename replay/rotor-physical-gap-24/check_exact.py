#!/usr/bin/env python3
"""Portable source adapter; runs the preserved author's exact arithmetic.

Only sources() is replaced. No Git checkout, network, or absolute path is used.
Run with assertions enabled: python3 -B replay/rotor-physical-gap-24/check_exact.py
"""
from pathlib import Path
import hashlib
import json
import sys
import types

if not __debug__ or sys.flags.optimize:
    raise SystemExit('Assertions are required; remove -O/-OO and PYTHONOPTIMIZE.')

BASE = Path(__file__).resolve().parent
PROVENANCE = json.loads((BASE / 'provenance.json').read_text())
PIN = '128731aaafb1d3cf8100a0767498d4d5475dc534'
SOURCE_DIGESTS = {
    'inputs/rotor-main.txt':
        '7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91',
    'inputs/rotor-continuation.txt':
        'abfa621b8919cefa5ce445710aa7382d9baa58539d4bceb2d75870ae9e2fa857',
    'inputs/antecedent-23-proof.txt':
        '9965f2cdb03024fc6ab0f6298737c0b036e28ee68d93992203fad35c20fde262',
    'inputs/antecedent-23-provenance.json':
        'd534b9d16f52785105c5bafc2435cfd172b49f769d5d84407eba42b60abd7300',
}
AUTHOR_DIGESTS = {
    'author/proof.txt':
        '58b879814730ab993557f23a0e9e4553f9e8a812550c78828911a79c7a4f64b0',
    'author/check_exact.py':
        'cb22e8956a9a5ba44cb21875b401f6a5e35ae27dc85c88d0dcab48a41a7adc3c',
    'author/check-output.txt':
        '9335629a5bfc302825cd87f0bed94b33dc886a0953e5402b4d0113df1d191210',
}


def sources():
    assert PROVENANCE['source_revision'] == PIN
    for rel, digest in PROVENANCE['payload_sha256'].items():
        assert hashlib.sha256((BASE / rel).read_bytes()).hexdigest() == digest, rel
    assert {x['path'] for x in PROVENANCE['source_inputs']} == set(SOURCE_DIGESTS)
    for source in PROVENANCE['source_inputs']:
        data = (BASE / source['path']).read_bytes()
        assert source['revision'] == PIN
        assert len(data) == source['bytes']
        assert hashlib.sha256(data).hexdigest() == source['sha256'] == SOURCE_DIGESTS[source['path']]
        if source['repository_path'].startswith('docs/develop/theory/'):
            print('SOURCE', PIN, Path(source['repository_path']).name,
                  len(data), source['sha256'])
    prior = (BASE / 'inputs/antecedent-23-proof.txt').read_bytes()
    digest = hashlib.sha256(prior).hexdigest()
    assert digest == '9965f2cdb03024fc6ab0f6298737c0b036e28ee68d93992203fad35c20fde262'
    old = json.loads((BASE / 'inputs/antecedent-23-provenance.json').read_text())
    assert old['files_sha256']['author/proof.txt'] == digest
    assert old['section'] == 23
    manuscript = (BASE / 'inputs/rotor-continuation.txt').read_text()
    assert '\n## 23. ' in manuscript and '\n## 24. ' not in manuscript
    assert manuscript.rstrip().endswith('## 追加锚（本行以下为增补区）')
    assert (BASE / 'evidence/original-stdout.txt').read_bytes() == (
        BASE / 'author/check-output.txt').read_bytes()
    assert PROVENANCE['original_execution']['assertions_enabled'] is True
    print('ANTECEDENT proof.txt SHA256', digest)
    print('PASS exact read-only source identity')


def main():
    for rel, digest in AUTHOR_DIGESTS.items():
        assert hashlib.sha256((BASE / rel).read_bytes()).hexdigest() == digest, rel
    module = types.ModuleType('preserved_author_checker')
    module.__file__ = str(BASE / 'author/check_exact.py')
    code = compile((BASE / 'author/check_exact.py').read_bytes(), module.__file__,
                   'exec', optimize=0)
    exec(code, module.__dict__)
    assert module.PIN == PIN
    module.sources = sources
    module.main()


if __name__ == '__main__':
    main()
