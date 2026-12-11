#!/usr/bin/env python3
"""Portable exact replay for Theory §§59–60; standard library, no writes."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_json(path):
    return json.loads((HERE / path).read_text())


def check_fixture_result(actual):
    expected = read_json('author/forest-verification.json')
    actual = json.loads(json.dumps(actual))
    actual.pop('seconds')
    expected.pop('seconds')
    assert actual == expected, 'Exact fixture result changed beyond elapsed time'


def check_witnesses(actual):
    raw = (json.dumps(actual, indent=2) + '\n').encode()
    assert raw == (HERE / 'author/forest-witnesses.json').read_bytes()


def check_independent_result(actual):
    assert actual == read_json('independent/result.json')


def execute_exact(relative, replacements, extra):
    source = (HERE / relative).read_text()
    for old, new in replacements:
        assert source.count(old) == 1, (relative, old)
        source = source.replace(old, new)
    scope = dict(__name__='preserved_exact_check', __file__=str(HERE / relative), **extra)
    exec(compile(source, str(HERE / relative), 'exec'), scope)
    scope['run' if relative.startswith('author/') else 'main']()


def main():
    manifest = read_json('provenance.json')
    for entry in manifest['evidence']:
        raw = (HERE / entry['path']).read_bytes()
        assert len(raw) == entry['bytes']
        assert hashlib.sha256(raw).hexdigest() == entry['sha256'], entry['path']
    # Existing manuscript bytes are an immutable prefix after this append.
    root = HERE.parents[1]
    for entry in manifest['inputs']:
        path = root / entry['path']
        if path.is_file():
            assert hashlib.sha256(path.read_bytes()[:entry['bytes']]).hexdigest() == entry['sha256']
    execute_exact('author/forest-verify.py', [
        ("AUTHORIZED = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/crossdomain-next-dec11/smith')", 'AUTHORIZED = HERE'),
        ("(HERE/'forest-verification.json').write_text(json.dumps(result, indent=2)+'\\n')", 'check_fixture_result(result)'),
        ("(HERE/'forest-witnesses.json').write_text(json.dumps(WITNESSES, indent=2)+'\\n')", 'check_witnesses(WITNESSES)'),
    ], dict(check_fixture_result=check_fixture_result, check_witnesses=check_witnesses))
    execute_exact('independent/check.py', [
        ("Path(__file__).with_name('independent-result.json').write_text(json.dumps(result, indent=2)+'\\n')", 'check_independent_result(result)'),
    ], dict(check_independent_result=check_independent_result))
    print('PASS: exact preserved inputs, both replays, result comparisons and static-witness bytes')


if __name__ == '__main__':
    main()
