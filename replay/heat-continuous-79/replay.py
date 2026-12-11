#!/usr/bin/env python3
"""Portable replay of preserved research functions, without Git or network.

Original authorship is in provenance.json and the verbatim proof/audit.
This implementation changes execution and output plumbing only. Exact
functions are extracted unedited from the preserved original scripts.
Finite checks corroborate the written universal proofs; they do not
constitute an additional independent audit, a formal proof or acceptance.
"""
import argparse
import ast
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import runpy
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def identity(path):
    data = path.read_bytes()
    return dict(bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
                git_blob_sha1=hashlib.sha1(
                    b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())


def verify_inputs():
    manifest = json.loads((HERE/'provenance.json').read_text())
    verified = {}
    for name, expected in manifest['inputs'].items():
        observed = identity(HERE/name)
        assert observed == {k: expected[k] for k in observed}, name
        verified[name] = observed
    return verified


def original_function(relative_path, name, bindings):
    path = HERE/relative_path
    tree = ast.parse(path.read_text(), filename=str(path))
    nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef)
             and n.name == name]
    assert len(nodes) == 1, (relative_path, name)
    # Compile the original AST node, preserving every mathematical statement.
    unit = ast.Module(body=nodes, type_ignores=[])
    namespace = dict(bindings)
    exec(compile(unit, str(path), 'exec'), namespace)
    return namespace[name]


def sobolev_protocol(inputs, sympy):
    p = inputs['sobolev_protocol']
    L0, u = sympy.symbols('L0 u', positive=True)
    width_fraction = Fraction(p['width_L0_units'])
    w = sympy.Rational(width_fraction.numerator, width_fraction.denominator)*L0
    shape = u*(w-u)
    squared_scale = p['packet_coefficient_squared']/w**5
    norm = sympy.integrate(squared_scale*shape**2, (u, 0, w))
    derivative = sympy.integrate(squared_scale*sympy.diff(shape, u)**2, (u, 0, w))
    assert norm == p['L2_norm_squared'] == 1
    assert sympy.simplify(derivative*w**2) == p['derivative_norm_squared_times_w_squared']
    assert sympy.simplify(derivative*L0**2) == p['derivative_norm_squared_times_L0_squared']
    assert shape.subs(u, 0) == shape.subs(u, w) == 0
    supports = [[Fraction(v) for v in interval]
                for interval in p['supports_L0_units']]
    assert 0 < supports[0][0] < supports[0][1] < supports[1][0] < supports[1][1] < 1
    assert all(b-a == width_fraction for a, b in supports)
    return dict(status='PASS', norm_squared=str(norm),
                derivative_norm_squared=str(sympy.simplify(derivative)),
                derivative_times_L0_squared=str(sympy.simplify(derivative*L0**2)),
                regularity='Continuous piecewise polynomial with square-integrable weak derivative and zero endpoint traces: H1_0; no H2 claim.')


def atomic_json(path, value):
    temporary = path.with_name(path.name+'.tmp')
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False,
                                    allow_nan=False)+'\n')
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output_directory', type=Path)
    parser.add_argument('--continuous', action='store_true',
                        help='also run the original floating ODE/BVP fixtures (NumPy/SciPy)')
    parser.add_argument('--verify-only', action='store_true',
                        help='verify frozen inputs using only the standard library')
    args = parser.parse_args()
    if args.verify_only and args.continuous:
        parser.error('--verify-only and --continuous describe different modes')
    output = args.output_directory.resolve()
    assert output != HERE and HERE not in output.parents, 'Keep replay outputs outside the frozen input bundle'
    before = verify_inputs()
    result = dict(status='PASS', preserved_inputs=before,
                  execution='No repository, Git, subprocess, network or original main/provenance invocation',
                  universal_proofs=['author/proof.txt', 'stability/instability.txt', 'audit/audit.txt'])
    if not args.verify_only:
        import sympy
        author_results = {}
        original_function('author/check.py', 'exact_checks',
                          {'sp': sympy, 'RESULTS': author_results})()
        expected_author = json.loads((HERE/'author/checks.json').read_text())
        assert author_results['exact_symbolic'] == expected_author['exact_symbolic']
        independent = original_function('audit/independent_check.py', 'exact_math',
                                        {'s': sympy, 'Q': Fraction})()
        expected_independent = json.loads((HERE/'audit/checks.json').read_text())
        for key, value in independent.items():
            assert value == expected_independent[key], key
        protocol = json.loads((HERE/'inputs.json').read_text())
        result.update(author_exact=author_results['exact_symbolic'],
                      independent_exact=independent,
                      sobolev_protocol=sobolev_protocol(protocol, sympy),
                      exact_comparison='Original mathematical outputs match preserved author/audit JSON exactly',
                      versions=dict(python=sys.version.split()[0], sympy=sympy.__version__))
        if args.continuous:
            # Non-main loading defines functions only. Original main and its
            # local Git/provenance checks remain uncalled and unmodified.
            namespace = runpy.run_path(str(HERE/'author/check.py'),
                                      run_name='portable_continuous_fixture_definitions')
            for function in ['exact_checks', 'gluing_check', 'collision_check',
                             'series_and_asymptotics']:
                namespace[function]()
            fixture = namespace['RESULTS']
            assert fixture['exact_symbolic'] == author_results['exact_symbolic']
            result['continuous'] = fixture
            result['versions'].update(numpy=namespace['np'].__version__,
                                      scipy=namespace['scipy'].__version__)
            result['continuous_comparison'] = (
                'All original numerical assertions pass; numeric fixture dict matches retained output: '
                +str(all(value == expected_author[key] for key, value in fixture.items())))
    assert before == verify_inputs(), 'Frozen input changed during replay'
    result['preservation'] = 'All frozen input identities unchanged'
    result['limits'] = (
        'No finite check proves infinite-pole, continuum, analytic continuation or arbitrary-policy claims. '
        'The original reviewer approval applies to the original written scope; this portable replay adds no independent approval.')
    output.mkdir(parents=True, exist_ok=True)
    atomic_json(output/'checks.json', result)
    print(json.dumps(dict(status=result['status'], checks=str(output/'checks.json'),
                          exact=not args.verify_only, continuous=args.continuous)))


if __name__ == '__main__':
    main()
