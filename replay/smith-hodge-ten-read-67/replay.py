#!/usr/bin/env python3
"""Portable exact ten-read replay, with source hashes retained as receipts.

No full source preimages are loaded. Mathematical checker code is unchanged.
"""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def main():
    assert not sys.argv[1:]
    raw = (HERE / 'ten-read-original.py').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '9ca7d4cea43ca28b255070648e81145855a79d81aca31754e785ee589786d28e'
    old = """    for name,record in pins['files'].items():
        data=(HERE/name).read_bytes()
        assert len(data)==record['bytes'] and hashlib.sha256(data).hexdigest()==record['sha256']
"""
    text = raw.decode('utf-8')
    assert text.count(old) == 1
    namespace = {'__name__': 'portable_ten_read_checker',
                 '__file__': str(HERE / 'ten-read-original.py')}
    exec(compile(text.replace(old, ''), str(HERE / 'ten-read-original.py'), 'exec'), namespace)
    actual = json.loads(json.dumps(namespace['verify']()))
    expected_raw = (HERE / 'verification.json').read_bytes()
    receipt = json.loads((HERE / 'source-receipt.json').read_text())
    assert hashlib.sha256(expected_raw).hexdigest() == receipt['corrected_verification_sha256']
    expected = json.loads(expected_raw)
    assert actual.pop('source_files_verified') == expected.pop('source_files_verified') == 4
    assert actual == expected
    print(json.dumps({'status': 'PASS',
                      'mathematical_results_match_frozen_verification': True,
                      'source_preimages_loaded': 0,
                      'reference_source_receipts_retained': 4,
                      'source_dependency_scope': receipt['source_dependencies'],
                      'source_verification': 'reference hashes only; full preimages not authenticated by this replay',
                      'mathematical_result': actual}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
