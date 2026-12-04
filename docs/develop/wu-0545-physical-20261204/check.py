"""Portable source/representative check; optional exact-journal new-leaf replay.

CPython 3.12, assertions enabled. Standard library only. No network, search,
accepted-prefix arithmetic replay, journal copy, or writes to source inputs.
The immutable original scripts are retained; adapters below only supply pure
module bindings, journal paths and in-memory report destinations.
"""
import argparse
import ast
from collections import Counter
import contextlib
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import importlib.util
import io
import json
from math import isqrt
from pathlib import Path
import sys
import time
from types import ModuleType, SimpleNamespace

ROOT = Path(__file__).resolve().parent
DOCS = ROOT.parent
sys.dont_write_bytecode = True


def identity(path):
    h = hashlib.sha256()
    size = 0
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
            size += len(chunk)
    return dict(bytes=size, sha256=h.hexdigest())


def read(path):
    return json.loads(path.read_text())


def function(source, name):
    node = next(n for n in ast.parse(source).body
                if isinstance(n, ast.FunctionDef) and n.name == name)
    return ast.get_source_segment(source, node)


def define(module, source, *names):
    for name in names:
        exec(compile(function(source, name), '<preserved ' + name + '>', 'exec'), module.__dict__)


def imported(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def replace_once(source, before, after):
    assert source.count(before) == 1, before
    return source.replace(before, after, 1)


def source_checks():
    manifest = read(ROOT / 'manifest.json')
    for name, expected in manifest['files'].items():
        assert identity(ROOT / name) == expected, name
    for name, expected in manifest['existing_companion_inputs'].items():
        assert identity(DOCS / name) == expected, name
    audit = read(ROOT / 'independent/result.json')['conclusion']
    assert audit['verdict'] == 'approve' and not audit['blocking_findings']
    assert audit['status'] == 'PASS_INDEPENDENT_SLAB_AUDIT_AND_NEW_ACCEPTED_REPLAY'
    slab = read(ROOT / 'followup/slab-109_2000.json')
    receipt = read(ROOT / 'followup/physical-coverage-receipt.json')
    assert slab['status'] == 'PASS' and receipt['status'] == 'PASS_ALL_STATE_SLAB'
    assert slab['closed_q'] == receipt['closed_q'] == ['109/2000', '11/200']
    assert receipt['whole_target_slab_complete']
    minimum = Q(slab['exact_minimum_stored_floor'])
    assert minimum == Q(10000059728699063, 10**24) > Q(1, 10**8)
    assert audit['partition']['global_minimum_stored_floor'] == str(minimum)
    assert audit['new_accepted_arithmetic']['counts']['leaves'] == 23541
    assert audit['new_accepted_arithmetic']['author_evaluator_direct_replay']
    assert not audit['independent_second_backend']['full_second_backend_slab_replay']
    assert slab['parent_journal'] == manifest['local_journals']['continued']['identity']
    for name, expected in audit['checkpoint_preserved']['identities'].items():
        actual = (manifest['local_journals']['continued']['identity']
                  if name == 'resume-0545-parents.jsonl'
                  else identity(ROOT / 'followup' / name))
        assert actual == expected, name
    base = read(ROOT / 'followup/resume-0545-base.json')
    for name, expected in base['immutable_inputs'].items():
        assert identity(ROOT / 'followup' / name) == expected, name
    for name, expected in receipt['artifacts'].items():
        assert identity(ROOT / 'followup' / name) == expected, name
    up = read(ROOT / 'followup/resume-0545-physical-upgrade.json')
    for name, expected in up['manifest'].items():
        assert identity(ROOT / 'followup' / name) == expected, name
    for name, expected in up['approval']['approved_sources'].items():
        assert identity(ROOT / 'approved-local' / name) == expected, name
    historical = read(ROOT / 'followup/resume-0545-receipt.json')
    for name in ('proof-0545.txt', 'obstacle-0545.json', 'certify_obstacle_0545.py'):
        assert identity(ROOT / 'followup' / name) == historical['artifacts'][name], name
    # Existing portable AST check is executed, never its journal regenerator.
    module = imported('wu_published_source_check', DOCS / 'wu-0550-sharp-20261204/verify-source.py')
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        module.main()
    source = json.loads(output.getvalue())
    assert source['status'] == 'PASS'
    return manifest, source


def representative_checks():
    # Mathematical statements of the original main are unmodified. Replace
    # only its final report writer/printer with a return to avoid input writes.
    source = (ROOT / 'independent/exact_challenges.py').read_text()
    module = imported('wu_separate_exact_backend', ROOT / 'independent/exact_challenges.py')
    original = function(source, 'main')
    writer = original.index("    p=ROOT/'exact-challenges.json'")
    pure = original[:writer] + '    return result\n'
    module.ROOT = ROOT / 'independent'
    exec(compile(pure, '<preserved representative checks, report returned>', 'exec'), module.__dict__)
    actual = module.main()
    assert actual == read(ROOT / 'independent/exact-challenges.json')
    assert actual['radical_endpoints_verified'] == 1730
    return dict(status='PASS', matches_preserved_result=True,
                radical_endpoints_verified=1730, full_second_backend_slab_replay=False)


def evaluator_modules():
    old = DOCS / 'wu-0550-sharp-20261204'
    parent = DOCS / 'wu-05495-transport-20261204'
    sys.path.insert(0, str(old))
    argv = sys.argv
    try:
        sys.argv = [str(old / 'sharp_replay.py')]
        R = imported('wu_preserved_sharp_replay', old / 'sharp_replay.py')
    finally:
        sys.argv = argv
    source = (parent / 'certificate.py').read_text()
    P = ModuleType('wu_transport_pure')
    P.__dict__.update(R=R, SOURCE=(old / 'sharp_replay.py').read_text(),
                      Q=Q, ast=ast, SimpleNamespace=SimpleNamespace, hashlib=hashlib)
    P.TREE = ast.parse(P.SOURCE)
    define(P, source, 'sha', 'identity', 'function_source', 'original_arithmetic',
           'interval_cap_namespace', 'recovery_interval')
    P.original_arithmetic()
    C = ModuleType('certificate')
    C.__dict__.update(P=P, R=R, I=R.I, SCALE=R.COLD.SCALE, Q=Q)
    sys.modules['certificate'] = C
    source = (ROOT / 'followup/certificate.py').read_text()
    define(C, source, 'bridge_product')
    start = source.index('NS = P.interval_cap_namespace()')
    end = source.index('\ndef write(', start)
    exec(compile(source[start:end], '<preserved bridge binding>', 'exec'), C.__dict__)
    F = imported('relaxed0545', ROOT / 'followup/relaxed0545.py')
    W = imported('warm0545', ROOT / 'followup/warm0545.py')
    approved = ModuleType('wu_approved_refined_parameters')
    approved.__dict__.update(C=C, I=C.I, Q=Q)
    define(approved, (ROOT / 'approved-local/certify_physical_exclusion.py').read_text(), 'refined_parameters')
    physical = ModuleType('physical0545')
    physical.__dict__.update(C=C, F=F, W=W, P=approved, I=C.I, Q=Q, json=json)
    sys.modules['physical0545'] = physical
    define(physical, (ROOT / 'followup/physical0545.py').read_text(),
           'positive_root', 'confine', 'gain', 'confined_signed')
    A = imported('centered', ROOT / 'followup/centered.py')
    return C, physical, A


def full_journal_checks(manifest, journal, old_journal):
    assert identity(journal) == manifest['local_journals']['continued']['identity']
    assert identity(old_journal) == manifest['local_journals']['inherited']['identity']
    C, physical, A = evaluator_modules()
    G = ModuleType('wu_independent_stream_pure')
    reports = {}
    G.__dict__.update(Q=Q, json=json, hashlib=hashlib, Counter=Counter,
        lru_cache=lru_cache, time=time, isqrt=isqrt,
        T=Q(1, 10**8), QL=Q(109, 2000), QU=Q(11, 200),
        FOLLOW=ROOT / 'followup', OLD=DOCS / 'wu-0550-sharp-20261204',
        JOURNAL=journal, OLD_JOURNAL=old_journal,
        save=lambda name, obj: reports.__setitem__(name, obj), C=C, P=physical, A=A)
    source = (ROOT / 'independent/audit_stream.py').read_text()
    define(G, source, 'canon', 'sha', 'identity', 'load', 'link', 'area', 'cube_up',
           'derivative', 'children', 'consume', 'root', 'cell_structure')
    for name in ('old_partition', 'stream_partition', 'replay_new'):
        text = function(source, name)
        if name == 'old_partition':
            text = replace_once(text, "OLD/'sharp-partition-0550.jsonl'", 'OLD_JOURNAL')
        else:
            journal_expression = "FOLLOW/'resume-0545-parents.jsonl'"
            assert text.count(journal_expression) == (2 if name == 'stream_partition' else 1)
            text = text.replace(journal_expression, 'JOURNAL')
        if name == 'replay_new':
            plumbing = """    sys.path.insert(0,str(FOLLOW));os.chdir(FOLLOW)
    import certificate as C
    import physical0545 as P
    import centered as A
    import resume_0545_physical as D
    import resume_0545 as S
    assert P.approval()==up['approval']
    assert sha(D.source.encode())==up['generated_tile_sha256'] and sha(D.run_source.encode())==up['run_source_sha256']
"""
            # These original source/approval identities were already checked
            # against immutable snapshots above. No runner is imported here.
            text = replace_once(text, plumbing, '')
        exec(compile(text, '<preserved ' + name + ', portable I/O>', 'exec'), G.__dict__)
    failures, keptmin = G.old_partition()
    base = read(ROOT / 'followup/resume-0545-base.json')
    up = read(ROOT / 'followup/resume-0545-physical-upgrade.json')
    G.stream_partition(failures, base, up, keptmin)
    for name in ('old-partition.json', 'partition-replay.json'):
        assert reports[name] == read(ROOT / 'independent' / name), name
    G.replay_new(failures, up)
    actual = reports['arithmetic-replay.json']
    expected = read(ROOT / 'independent/arithmetic-replay.json')
    assert {k:v for k,v in actual.items() if k != 'elapsed_seconds'} == {
        k:v for k,v in expected.items() if k != 'elapsed_seconds'}
    return dict(status='PASS', complete_geometry=True,
                new_leaves_directly_replayed=actual['counts']['leaves'],
                accepted_historical_prefix_replayed=False,
                matches_preserved_nonobservational_fields=True)


def main():
    global DOCS
    assert sys.implementation.name == 'cpython' and sys.version_info[:2] == (3, 12)
    assert not sys.flags.optimize, 'Assertions must be enabled'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--existing-companions', type=Path, default=DOCS, help='docs/develop containing the existing #393/#401 companions')
    parser.add_argument('--journal', type=Path)
    parser.add_argument('--old-journal', type=Path)
    args = parser.parse_args()
    DOCS = args.existing_companions.resolve()
    assert bool(args.journal) == bool(args.old_journal), 'Supply both journal paths'
    manifest, source = source_checks()
    report = dict(status='PASS', role='publication packaging verification; no new independent review',
                  files_verified=len(manifest['files']), inherited_portable_source=source,
                  representative_second_backend=representative_checks(),
                  journals_copied=0, accepted_prefix_recomputed=False)
    if args.journal:
        report['full_journal'] = full_journal_checks(manifest, args.journal.resolve(), args.old_journal.resolve())
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
