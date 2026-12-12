"""Portable replay of unchanged author and independent §220 checks.

The historical auditor main requires its old host and HEAD. Numerical functions
run unchanged; the original provenance receipt remains in the saved output.
"""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def main():
    assert __debug__, 'Assertions must be enabled'
    manifest = json.loads((ROOT/'wide-manifest.json').read_text())
    for entry in manifest['files']:
        data = (ROOT/entry['path']).read_bytes()
        assert hashlib.sha256(data).hexdigest() == entry['sha256'], entry['path']
    # Replay the complete original file in a fresh output directory. Console
    # output is deliberately not compared with the distinct saved JSON file.
    with tempfile.TemporaryDirectory(prefix='q61-replay-', dir=ROOT) as tmp:
        runner = 'import sys; from pathlib import Path; p=Path(sys.argv[1]); exec(compile(p.read_bytes(),str(p),"exec"), {"__name__":"__main__","__file__":sys.argv[2]})'
        run = subprocess.run([sys.executable, '-I', '-B', '-c', runner,
                              str(ROOT/'replay.py'), str(Path(tmp)/'replay.py')],
                             check=True, capture_output=True)
        assert not run.stderr
        assert (Path(tmp)/'replay-output.json').read_bytes() == (ROOT/'replay-output.json').read_bytes()
    run = subprocess.run([sys.executable, '-I', '-B', str(ROOT/'q61-wide-exact-replay.py')],
                         check=True, capture_output=True)
    assert not run.stderr
    assert run.stdout == (ROOT/'q61-wide-exact-replay-output.txt').read_bytes()
    checker = ROOT/'wide-audit/independent_replay.py'
    ns = {'__file__':str(checker), '__name__':'preserved_wide_auditor'}
    exec(compile(checker.read_bytes(), str(checker), 'exec'), ns)
    ns['count_block_checks']()
    rewards = ns['reward_checks']()
    ns['offline_start_checks']()
    fixture = ns['fixture']()
    expected = json.loads((ROOT/'wide-audit/independent-replay-output.json').read_text())
    assert ns['COUNTS'] == expected['counts']
    assert json.loads(json.dumps(rewards)) == expected['reward_regimes']
    assert fixture == expected['fixture']
    print(json.dumps({'PASS':True, 'fresh_full_file_replay_byte_equal':True,
                      'wide_author_stdout_byte_equal':True,
                      'independent_counts':ns['COUNTS'], 'fixture':fixture}, indent=2))


if __name__ == '__main__':
    main()
