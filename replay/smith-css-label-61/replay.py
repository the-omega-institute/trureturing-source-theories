#!/usr/bin/env python3
"""Portable read-only replay: Python 3.9+, standard library, no network.

Execute exact preserved source bytes; adapt only source-path bindings and final
artifact writes. The old §55 program supplies the inherited eleven certificate.
"""
from contextlib import redirect_stdout
from pathlib import Path
import hashlib
import io
import json

HERE = Path(__file__).resolve().parent


class Sink:
    def __init__(self):
        self.files = {}

    def __truediv__(self, name):
        sink = self

        class Target:
            def write_text(self, value):
                sink.files[name] = value
                return len(value)

        return Target()


class SourceTree:
    """Read-only relocation for the author's two source references."""
    def __init__(self, text, path):
        self.text, self.path = text, path

    def __truediv__(self, name):
        return self

    def read_text(self):
        return self.text

    def read_bytes(self):
        return self.text.encode()

    def __str__(self):
        return str(self.path)


def load(name):
    path = HERE / name
    ns = {'__name__': 'preserved_non_main', '__file__': str(path)}
    exec(compile(path.read_bytes(), str(path), 'exec'), ns)
    return ns


def compare(got, expected, author=False):
    got, expected = json.loads(got), json.loads(expected)
    got.pop('seconds', None)
    expected.pop('seconds', None)
    if author:
        key = 'inherited_clean_baseline_label_certificate'
        got[key].pop('original_source')
        expected[key].pop('original_source')
    assert got == expected, 'Replay differs from its saved result'
    return got


def main():
    manifest = json.loads((HERE / 'provenance.json').read_text())
    for record in manifest['files']:
        data = (HERE / record['file']).read_bytes()
        assert len(data) == record['bytes']
        assert hashlib.sha256(data).hexdigest() == record['sha256']
    old = (HERE / 'nonconserved_replay.py').read_text()
    author = load('author-replay.py')
    author['REPO'] = SourceTree('### 55.5.\n```python\n' + old + '```\n', HERE)
    author['RESEARCH'] = SourceTree(old, HERE / 'nonconserved_replay.py')
    aout = Sink()
    author['HERE'] = aout
    with redirect_stdout(io.StringIO()):
        author['run']()
    ar = compare(aout.files['verification.json'],
                 (HERE / 'author-expected.json').read_text(), author=True)
    assert aout.files['static-witnesses.json'].encode() == (HERE / 'static-witnesses.json').read_bytes()
    reviewer = load('independent_replay.py')
    rout = Sink()
    reviewer['OUT'] = rout
    with redirect_stdout(io.StringIO()):
        reviewer['main']()
    rr = compare(rout.files['independent-verification.json'],
                 (HERE / 'independent-expected.json').read_text())
    print(json.dumps({
        'status': 'PASS', 'theory_pin': manifest['theory_pin'],
        'label_extra_exact': ar['label_extra_exact'],
        'inherited_current_and_modular_response_extra_exact': ar['inherited_current_and_modular_response_extra_exact'],
        'author_counters': ar['counters'],
        'independent_counters': rr['counters'],
        'independent_static_lower_transcripts': rr['static_lower_transcripts'],
        'inherited_certificate': ar['inherited_clean_baseline_label_certificate']['certificate'],
        'writes': 0
    }, indent=2))


if __name__ == '__main__':
    main()
