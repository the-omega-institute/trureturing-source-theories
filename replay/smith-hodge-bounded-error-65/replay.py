#!/usr/bin/env python3
"""Portable replay of the supplied independent checker; standard library only.

The sole source adaptation binds its input directory to this packet.
All original mathematical checks and output fields are retained.
"""
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def main():
    assert not sys.argv[1:]
    raw = (HERE / 'independent-original.py').read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '05bcdf07c436b08632d4eb18394d939cc4ddbdcd656550ad6337b9d68d31d199'
    old = "SOURCE = AUDIT.parent / 'smith-hodge-bounded-error'"
    text = raw.decode('utf-8')
    assert text.count(old) == 1
    namespace = {'__name__': 'portable_independent_checker',
                 '__file__': str(HERE / 'independent-original.py')}
    exec(compile(text.replace(old, 'SOURCE = AUDIT'),
                 str(HERE / 'independent-original.py'), 'exec'), namespace)
    actual = json.loads(json.dumps(namespace['check']()))
    expected = json.loads((HERE / 'expected-independent.json').read_text())
    runtime_fields = {'elapsed_seconds', 'maxrss_bytes_macos'}
    assert {k: v for k, v in actual.items() if k not in runtime_fields} == {
        k: v for k, v in expected.items() if k not in runtime_fields}
    print(json.dumps({'status': 'PASS',
                      'adapter': 'one input-directory binding; mathematical code unchanged',
                      'expected_mathematical_results_match': True,
                      'preparation_theory_pin': '432baf5b31db3e2966de0128c4427d8cc401b53a',
                      'independent_result': actual}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
