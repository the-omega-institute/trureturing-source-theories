"""Local read-only provenance audit of the fixed physical input bytes."""
import ast
import hashlib
import json
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).hexdigest()


def functions(source):
    return {n.name: ast.dump(n, include_attributes=False)
            for n in ast.parse(source).body if isinstance(n, ast.FunctionDef)}


def literal(source, name):
    return next(ast.literal_eval(n.value) for n in ast.parse(source).body
                if isinstance(n, ast.Assign) and any(
                    isinstance(t, ast.Name) and t.id == name for t in n.targets))


record = json.loads(Path('recovery.json').read_text())
assert record['theory_pin'] == 'd57fc4b30997e6c7bf2462ad564a251114cc4817'
theory = {}
for name, expected in record['theory_objects_read'].items():
    data = (Path(record['repository']) / name).read_bytes()
    actual = dict(bytes=len(data), sha256=sha(data))
    assert actual == expected, name
    theory[name] = actual

volume = (Path(record['repository']) /
          'docs/develop/theory/ContextualSpacetimeQuantum/'
          'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.md').read_text()


def published(section):
    text = volume.split('### ' + section + '.', 1)[1]
    return text.split('```python\n', 1)[1].split('```', 1)[0]


source = Path('replay.py').read_text()
own = functions(source)
old = functions(published('72.8'))
supplement = functions(published('72.12'))
names = ['sqrt_up', 'hellinger_tile', 'log_series', 'logs', 'cube_up',
         'entropy_lower', 'entropy_upper', 'alpha_lower_times',
         'alpha_upper_times', 'cold_cell', 'dual_correction_lower',
         'kl_tile', 'recovery_correction_lower', 'algebra_audit',
         'variable_warm_gain', 'coupled_thermal_residual', 'cap_derivative',
         'cold_formula', 'entropy_warm_lower', 'energy_cover', 'sector']
for name in names:
    assert own[name] == old[name], name
new_names = ['joint_thermal_bounds', 'joint_warm_gain', 'joint_coupling_audit']
for name in new_names:
    assert own[name] == supplement[name], name
cold = literal(source, 'COLD_SOURCE')
assert cold == literal(published('72.8'), 'COLD_SOURCE')
antecedent = record['validated_immediate_antecedent']
for name, expected in antecedent['artifacts'].items():
    data = (Path(antecedent['directory']) / name).read_bytes()
    assert dict(bytes=len(data), sha256=sha(data)) == expected, name

print(json.dumps(dict(
    status='PASS', theory_pin=record['theory_pin'],
    theory_byte_hashes=theory,
    pin_binding='hash-matching canonical bytes and supplied validated pin; no Git invocation',
    published_function_ast_matches=names + new_names,
    embedded_cold_source_sha256=sha(cold.encode()),
    embedded_cold_literal_match=True,
    verified_antecedent_artifacts=len(antecedent['artifacts']),
    mathematical_formulas_unchanged=True,
    review_role='same author session, local provenance audit only',
    replay_sha256=sha(Path('replay.py').read_bytes()),
    audit_sha256=sha(Path(__file__).read_bytes())), indent=2))
