#!/usr/bin/env python3
"""Offline identity, append/capacity and finite-certificate replay; no theorem prover.

The supplied audit checker is preserved verbatim. Only its pure arithmetic
helper definitions and mathematical body are executed; its machine-specific
Git/input/output preamble and output-writing main are excluded. The current
source snapshot and the audit's earlier antecedent digest are checked here.
Default output is stdout; --output explicitly selects a receipt destination.
"""
import argparse
import ast
import difflib
from fractions import Fraction as F
import gzip
import hashlib
import json
from math import comb
import os
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent


def digest(data):
    return hashlib.sha256(data).hexdigest()


def count_lines(data):
    return data.count(b'\n') + int(bool(data) and not data.endswith(b'\n'))


def apply_addition_patch(base, patch):
    """Independently apply the unified patch to bytes in memory."""
    original = base.decode().splitlines(keepends=True)
    lines = patch.decode().splitlines(keepends=True)
    assert lines[0].startswith('--- a/') and lines[1].startswith('+++ b/')
    position = 0
    output = []
    i = 2
    hunks = additions = 0
    while i < len(lines):
        match = re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n', lines[i])
        assert match, lines[i]
        old_start, old_count, new_start, new_count = (
            int(match[1]), int(match[2] or 1), int(match[3]), int(match[4] or 1))
        output.extend(original[position:old_start - 1])
        position = old_start - 1
        assert len(output) == new_start - 1
        used = emitted = 0
        i += 1
        while i < len(lines) and not lines[i].startswith('@@ '):
            line = lines[i]
            if line.startswith(' '):
                assert original[position] == line[1:]
                output.append(line[1:])
                position += 1
                used += 1
            else:
                assert line.startswith('+'), 'Deletion or invalid patch record'
                output.append(line[1:])
                additions += 1
            emitted += 1
            i += 1
        assert (used, emitted) == (old_count, new_count)
        hunks += 1
    output.extend(original[position:])
    assert hunks == 1 and additions > 0
    return ''.join(output).encode(), additions


def replay_arithmetic():
    source = (HERE / 'supplied/exact-checks.py').read_text()
    parsed = ast.parse(source)
    names = {'add', 'scale', 'trim', 'mul', 'integral', 'remainder'}
    helpers = [node for node in parsed.body if isinstance(node, ast.FunctionDef)
               and node.name in names]
    assert {node.name for node in helpers} == names
    namespace = {'F': F, 'comb': comb}
    exec(compile(ast.Module(body=helpers, type_ignores=[]), '<supplied-helpers>', 'exec'), namespace)
    start = source.index('# Literal packet:')
    end = source.index('\nresult = {', start)
    # This is the unchanged, byte-for-byte mathematical body of the audit.
    exec(compile(source[start:end], '<supplied-arithmetic>', 'exec'), namespace)
    got = {
        'packet': {'norm_squared': str(namespace['packet_norm_squared']),
                   'form_energy': str(namespace['packet_energy'])},
        'legendre': {'degrees': list(range(1, 9)),
                     'orthogonality_cases': namespace['orthogonality_cases'],
                     'division_exactness_cases': namespace['exactness_cases']},
        'explicit_positive_gauss_rules': {'degrees': [2, 3],
                                         'moment_cases': namespace['explicit_rule_cases']},
        'tail_disk_parameter_cases': namespace['disk_cases'],
        'high_moment_filter_cases': namespace['filter_cases'],
    }
    saved = json.loads((HERE / 'supplied/exact-checks.json').read_text())
    assert saved['status'] == 'pass'
    assert all(saved[key] == value for key, value in got.items())

    age_cases = 0
    for c2 in [F(1), F(4), F(16), F(64)]:
        for h in [F(1, 4), F(1, 16), F(1, 64)]:
            c = F(1, 16)/(c2+3)
            upper = c+(c2+3)/h**2
            ell = (upper.numerator // upper.denominator)+2
            assert ell > upper
            for age_cap in [F(1, 1000), F(1, 7), F(1), F(7), F(1000)]:
                for precision_scale in [F(1), F(2), F(11), F(101)]:
                    scale = max(precision_scale, 1/age_cap)
                    target = ell*scale
                    m = -(-target.numerator // target.denominator)
                    assert m*age_cap >= ell > upper
                    assert 0 < c/m < upper/m < age_cap
                    age_cases += 1
    got['strict_maximum_age_cases'] = age_cases
    got['supplied_mathematical_body_sha256'] = digest(source[start:end].encode())
    got['saved_mathematical_fields_match'] = True
    return got


def verify(repo=None):
    manifest = json.loads((HERE / 'manifest.json').read_text())
    for entry in manifest['files']:
        relative = Path(entry['path'])
        assert not relative.is_absolute() and '..' not in relative.parts
        content = (HERE / relative).read_bytes()
        assert len(content) == entry['bytes'], entry['path']
        assert digest(content) == entry['sha256'], entry['path']
    source = gzip.decompress((HERE / 'pinned/theory-volume.md.gz').read_bytes())
    identity = manifest['theory']
    assert digest(source) == identity['sha256']
    blob = hashlib.sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest()
    assert blob == identity['git_blob']
    sections = [int(x) for x in re.findall(rb'^## (\d+)\.', source, re.M)]
    assert sections == list(range(77, 85))
    anchor = '## 追加锚（本行以下为增补区）\n'.encode()
    assert source.endswith(anchor)
    section84 = source.index(b'## 84.')
    prior_end = source.rfind('## 追加锚'.encode(), 0, section84)
    prior = source[source.index(b'## 82.'):prior_end]
    assert digest(prior) == identity['sections_82_83_sha256']
    saved = json.loads((HERE / 'supplied/exact-checks.json').read_text())
    assert saved['inputs']['theory']['sections_82_83_sha256'] == digest(prior)
    assert saved['inputs']['candidate']['sha256'] == digest((HERE/'supplied/proof.txt').read_bytes())
    actual84 = source[section84:source.rfind('## 追加锚'.encode())]
    for token in [b'**Theorem 84.2', b'**Lemma 84.3', b'**Proposition 84.5',
                  b'**Proposition 84.6', b'\\tag{84.7}', b'\\tag{84.33}']:
        assert token in actual84
    assert digest(actual84) == identity['section_84_sha256']
    if repo:
        observed = subprocess.check_output(
            ['git', '--no-optional-locks', 'show', identity['commit']+':'+identity['path']],
            cwd=repo, env=os.environ | {'GIT_NO_LAZY_FETCH': '1', 'GIT_OPTIONAL_LOCKS': '0'})
        assert observed == source

    append = (HERE/'publication/theory-append.md').read_bytes()
    assert append.lstrip().startswith(b'## 85. ')
    assert append.endswith(anchor)
    assert re.findall(rb'^## (\d+)\.', append, re.M) == [b'85']
    claims = re.findall(rb'^\*\*(?:Theorem|Proposition|Lemma|Corollary) (85\.\d+)', append, re.M)
    assert claims == [b'85.1', b'85.2'] and len(set(claims)) == len(claims)
    combined = source+append
    patch = (HERE/'publication/theory-append.patch').read_bytes()
    expected = ''.join(difflib.unified_diff(
        source.decode().splitlines(keepends=True), combined.decode().splitlines(keepends=True),
        fromfile='a/'+identity['path'], tofile='b/'+identity['path'])).encode()
    assert patch == expected
    applied, additions = apply_addition_patch(source, patch)
    assert applied == combined and applied[:len(source)] == source
    capacity_tree = ast.parse((HERE/'pinned/theory_capacity.py').read_text())
    limits = [ast.literal_eval(node.value) for node in capacity_tree.body
              if isinstance(node, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == 'LIMIT' for t in node.targets)]
    assert limits == [5000]
    after_lines = count_lines(combined)
    assert after_lines <= limits[0]
    assert b'atomizer = "generic-v1"' in (HERE/'pinned/source.toml').read_bytes()
    assert (HERE/'supplied/audit.txt').read_text().startswith('INDEPENDENT VERDICT: APPROVE\n')
    arithmetic = replay_arithmetic()
    return {
        'status': 'pass',
        'request': 'Requests #1943',
        'theory_pin': identity['commit'],
        'theory_sha256': digest(source),
        'section_84_sha256': digest(actual84),
        'last_existing_section': max(sections), 'actual_next_section': 85,
        'live_pinned_git_bytes_checked': bool(repo),
        'manifest_files_verified': len(manifest['files']),
        'supplied_audit': 'APPROVE; preserved input, not a new independent verdict',
        'capacity': {'before_lines': count_lines(source), 'append_lines': count_lines(append),
                     'after_lines': after_lines, 'limit': limits[0],
                     'remaining_lines': limits[0]-after_lines},
        'append_only': {'prior_bytes_preserved': True, 'empty_anchor_boundary_preserved': True,
                        'in_memory_patch_applied': True, 'addition_lines': additions,
                        'new_claims': [x.decode() for x in claims]},
        'finite_replay': arithmetic,
        'boundary': 'Identity/capacity and finite exact checks only. General proofs are in '
                    'the append and supplied proof/audit. No Lean, new independent review, '
                    'ingestion, remote publication, frozen coverage or official acceptance.',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, help='Optional read-only local Theory checkout')
    parser.add_argument('--output', type=Path, help='Explicit receipt destination; default stdout only')
    args = parser.parse_args()
    result = verify(args.repo)
    encoded = json.dumps(result, indent=2)+'\n'
    if args.output:
        temporary = args.output.with_name(args.output.name+'.tmp')
        temporary.write_text(encoded)
        os.replace(temporary, args.output)
    print(encoded, end='')
