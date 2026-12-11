#!/usr/bin/env python3
"""Portable exact replay, Python 3.9+ standard library; no writes or network.

The two original programs are retained byte-for-byte. AST adaptation changes
only packet paths, captures author output in memory, supplies those captures to
the independent port, and removes its Unix resource/timer harness. The port is
executed through the end of its mathematical checks, before its historical
repository/inventory/timing footer. Packet hashes are checked here instead;
the fixed-pin source receipt is historical evidence, not a replayed Git check.
No mathematical checker, fixture, assertion or search recurrence is replaced.
"""
import ast
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def file_operand(node):
    if (isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
            and isinstance(node.left, ast.Name) and node.left.id == 'HERE'
            and isinstance(node.right, ast.Constant)):
        return node.right.value
    return None


class Relocate(ast.NodeTransformer):
    def __init__(self, independent):
        self.independent = independent
        self.paths = set()
        self.writes = set()
        self.reads = set()
        self.harness = []

    def visit_Import(self, node):
        if self.independent:
            node.names = [n for n in node.names if n.name not in ('resource', 'signal')]
            if not node.names:
                return None
        return node

    def visit_FunctionDef(self, node):
        if self.independent and node.name == 'guard':
            self.harness.append('guard')
            return None
        return self.generic_visit(node)

    def visit_Assign(self, node):
        if len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name == 'HERE' or (self.independent and name == 'SRC'):
                self.paths.add(name)
                node.value = ast.Name(id='_packet_root', ctx=ast.Load())
                return node
        return self.generic_visit(node)

    def visit_Expr(self, node):
        call = node.value
        if (self.independent and isinstance(call, ast.Call)
                and isinstance(call.func, ast.Attribute)
                and isinstance(call.func.value, ast.Name)
                and call.func.value.id in ('resource', 'signal')):
            self.harness.append(call.func.value.id + '.' + call.func.attr)
            return None
        return self.generic_visit(node)

    def visit_Call(self, node):
        if isinstance(node.func, ast.Attribute):
            name = file_operand(node.func.value)
            if not self.independent and node.func.attr == 'write_text':
                assert name in ('verification.json', 'static-witnesses.json')
                assert len(node.args) == 1 and not node.keywords
                self.writes.add(name)
                return ast.Call(func=ast.Name(id='_capture', ctx=ast.Load()),
                                args=[ast.Constant(value=name), self.visit(node.args[0])],
                                keywords=[])
            if self.independent and name in ('rerun-verification.json', 'rerun-static-witnesses.json'):
                assert node.func.attr in ('read_text', 'read_bytes')
                assert not node.args and not node.keywords
                self.reads.add(name)
                value = ast.Subscript(value=ast.Name(id='_author_output', ctx=ast.Load()),
                                      slice=ast.Constant(value=name.removeprefix('rerun-')),
                                      ctx=ast.Load())
                if node.func.attr == 'read_bytes':
                    value = ast.Call(func=ast.Attribute(value=value, attr='encode', ctx=ast.Load()),
                                     args=[ast.Constant(value='utf-8')], keywords=[])
                return value
        return self.generic_visit(node)


def execute(name, output, independent=False):
    source = (ROOT / name).read_text(encoding='utf-8')
    module = ast.parse(source, filename=str(ROOT / name))
    if independent:
        cut = [i for i, n in enumerate(module.body)
               if isinstance(n, ast.Assign) and len(n.targets) == 1
               and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'source_hashes']
        assert len(cut) == 1
        module.body = module.body[:cut[0]]
    transformer = Relocate(independent)
    module = transformer.visit(module)
    assert transformer.paths == ({'HERE', 'SRC'} if independent else {'HERE'})
    assert transformer.writes == (set() if independent else {'verification.json', 'static-witnesses.json'})
    assert transformer.reads == ({'rerun-verification.json', 'rerun-static-witnesses.json'} if independent else set())
    if independent:
        assert transformer.harness == ['resource.setrlimit', 'guard', 'signal.signal', 'signal.setitimer']
    ast.fix_missing_locations(module)

    def capture(filename, data):
        assert filename not in output and isinstance(data, str)
        output[filename] = data
        return len(data)

    namespace = {'__name__': '__main__', '__file__': str(ROOT / name),
                 '_packet_root': ROOT, '_capture': capture, '_author_output': output}
    with redirect_stdout(io.StringIO()):
        exec(compile(module, str(ROOT / name), 'exec'), namespace)
    return namespace


def main():
    manifest = load('manifest.json')
    for name, record in manifest['files'].items():
        data = (ROOT / name).read_bytes()
        assert len(data) == record['bytes'], name
        assert hashlib.sha256(data).hexdigest() == record['sha256'], name
    output = {}
    execute('author_replay.py', output)
    author = json.loads(output['verification.json'])
    saved = load('verification.json')
    author.pop('seconds')
    saved.pop('seconds')
    assert author == saved
    assert output['static-witnesses.json'].encode('utf-8') == (ROOT / 'static-witnesses.json').read_bytes()
    independent = execute('independent_port.py', output, independent=True)
    result = {'geometry': dict(vertices=78, edges=94, girth=independent['girth'],
                               prefix=independent['prefix']),
              'lower_dag': independent['lower_result'],
              'upper_trees': independent['tree_results'],
              'sparse_fibres': independent['fibre_results'],
              'full_residue_preludes': independent['prelude_results'],
              'small_regime': independent['small_results']}
    result = json.loads(json.dumps(result))
    expected = load('independent-result.json')
    for name, value in result.items():
        assert value == expected[name], name
    ten = sum(test['observable_static_transcripts'] for case in author['cases']
              for test in case['tests'] if test['cap'] == 10)
    four = sum(test['observable_static_transcripts'] for case in author['cases']
               for test in case['tests'] if test['cap'] == 4)
    assert (ten, four) == (79084, 36762)
    print(json.dumps(dict(status='PASS', theory_pin=manifest['theory_pin'],
                         source_verification='preserved fixed-pin receipt; no repository access',
                         original_author_pin=author['theory_pin'],
                         author=dict(ten_policy_transcripts=ten, four_policy_transcripts=four,
                                     total_transcripts=ten+four, expected_results_match=True,
                                     static_witness_bytes_match=True),
                         independent=result, independent_expected_results_match=True,
                         packet_files_verified=len(manifest['files']),
                         writes=False, network=False, expanded_dag_file=False), indent=2))


if __name__ == '__main__':
    main()
