"""Replay the preserved rotor checks against one immutable Theory revision.

Python >=3.9 and mpmath are required. No files, Git state or network are written.
From the published repository: python3 -B replay/rotor-growing-depth-26/check_exact.py
During preparation pass --repository /path/to/the/existing/Theory/checkout.
The original programs remain byte-identical. Source transport adaptations are
explicit below; no mathematical calculation in either program is rewritten.
"""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
PIN = '69a89706fff14ae184c2e42d11af1789b3400ea7'
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0',
           PYTHONDONTWRITEBYTECODE='1')
MANUSCRIPTS = {
    'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md': (
        'f4832e1022606136276e7b620221dbb28c0fd690',
        '7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91'),
    'docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md': (
        'fdbcc9a86a3378103e2ba237979774684061d0b9',
        '7c6c3e068703fb9b66ece8dde0c36915d45796835de3f06af7d2fb39737741cf'),
}
PAYLOAD = {
    'author/proof.txt': '18db6a562c685eb36974d65e34199a16fe6e262f4e86b31d65c918289f590293',
    'author/replay.py': '66d87a9147a0643dcb7f3af7683f275cc431adcadc0faa9ef987b77c3dc6fa7e',
    'audit/review.txt': '5ac0a48c2b8f52b2de8a6c0791f9b9ca06d8f73224526d0c48d94730093d89f6',
    'audit/independent_check.py': 'd6b3312419185fbf62e43a525f748d6bb3d17561360efd874574b2949376b9bf',
    'inputs/fixed-depth-proof.txt': '73519f15a6b727f9b4e4efadb094a1dc5adce39ebfd50cbac33f159471f1c52a',
    'inputs/two-boundary-proof.txt': 'f2cbc60f46d0f3e34017a719d0eaee4f7721aef2f64128e9c3950c60607ec83a',
}
ROW1 = 'replay/rotor-design-chance-25/author/proof.txt'
ROW1_HASH = 'e31b81ee4d4bf94877c8b8ceaf623dbf785283ed53ad3b774914da886a2679e1'
INTERVAL = 'docs/develop/rotor-subcritical-leading-term-20261202/replay.py'
INTERVAL_HASH = '8924aa4e133f340e8d11a5db0a9f5ebec1e15b359d59b3d298a6ddcae40adaab'


def git(repository, *args):
    return subprocess.check_output(['git', *args], cwd=repository, env=ENV)


def blob(repository, path):
    return git(repository, 'show', PIN + ':' + path)


def checked_replace(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)


def main():
    assert __debug__, 'Assertions must be enabled; do not use -O or -OO.'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', type=Path, default=HERE.parents[1])
    args = parser.parse_args()
    repository = args.repository.resolve()
    assert git(repository, 'rev-parse', PIN).decode().strip() == PIN
    for path, digest in PAYLOAD.items():
        assert sha256((HERE / path).read_bytes()).hexdigest() == digest, path
    for path, (oid, digest) in MANUSCRIPTS.items():
        assert git(repository, 'rev-parse', PIN + ':' + path).decode().strip() == oid
        assert sha256(blob(repository, path)).hexdigest() == digest
        print('SOURCE', PIN + ':' + path, oid, digest)
    row1 = blob(repository, ROW1)
    assert sha256(row1).hexdigest() == ROW1_HASH
    assert sha256(blob(repository, INTERVAL)).hexdigest() == INTERVAL_HASH
    print('PASS unchanged author, audit and essential predecessor hashes')
    print('PASS pin preserves the manuscript blob identities recorded in the audit')
    print('PASS literal #1226 row-1 proof identity; distinct from fixed-depth proof')

    # Author adapter: use the single requested pin; the two missing local
    # predecessors are frozen in inputs/. Reuse the already published row-1
    # proof instead of duplicating it. The former moving-HEAD observation is
    # replaced by a labelled pin read, never represented as observed HEAD.
    original = (HERE / 'author/replay.py').read_text()
    adapted = checked_replace(original,
        "['git', 'rev-parse', 'HEAD']", "['git', 'rev-parse', PIN]")
    adapted = checked_replace(adapted, 'Observed shared HEAD:',
                              'Replay mathematical source pin:')
    adapted = checked_replace(adapted, 'data = path.read_bytes()',
                              'data = frozen_input(path)')
    ns = {'__name__': 'preserved_author', '__file__': str(HERE / 'author/replay.py')}
    exec(compile(adapted, str(HERE / 'author/replay.py'), 'exec'), ns)
    # Virtual keys distinguish frozen bytes from Git paths even after the
    # packet is installed inside the repository. No virtual file is created.
    virtual = Path('/__rotor_frozen_inputs__')
    frozen = {
        virtual / 'row1.txt': row1,
        virtual / 'two-boundary.txt': (HERE / 'inputs/two-boundary-proof.txt').read_bytes(),
        virtual / 'fixed-depth.txt': (HERE / 'inputs/fixed-depth-proof.txt').read_bytes(),
    }
    ns.update(THEORY=repository, PIN=PIN, frozen_input=frozen.__getitem__)
    ns['SOURCES'] = {
        **{repository / path: digest for path, (_, digest) in MANUSCRIPTS.items()},
        virtual / 'row1.txt': ROW1_HASH,
        virtual / 'two-boundary.txt': PAYLOAD['inputs/two-boundary-proof.txt'],
        virtual / 'fixed-depth.txt': PAYLOAD['inputs/fixed-depth-proof.txt'],
    }
    print('AUTHOR REPLAY (declared frozen-source transport adapter)')
    ns['main']()

    # Independent checker: replace only its old multi-pin/local-path source
    # verification by the stronger single-pin and payload verification above.
    # Its three mathematical routines execute unchanged and import no author
    # code. The original source-check function is preserved but not called.
    ns = {'__name__': 'preserved_audit',
          '__file__': str(HERE / 'audit/independent_check.py')}
    code = (HERE / 'audit/independent_check.py').read_text()
    exec(compile(code, ns['__file__'], 'exec'), ns)
    print('INDEPENDENT REPLAY (single-pin source verification above)')
    ns['moments_and_heat']()
    ns['physical_rotor'](*ns['interval_constants']())
    print('ALL_PINNED_ROTOR_GROWING_DEPTH_CHECKS_PASSED')
    print('Analytic estimates and policy quantifiers are proved in the preserved proof and review.')
    print('No Lean, policy enumeration, numerical J_infinity or unrestricted upper is certified.')


if __name__ == '__main__':
    main()
