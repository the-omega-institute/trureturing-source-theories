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


source = Path('sharp_replay.py').read_text()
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

# Check each actual new runtime parameter against the declared literal
# change to the pinned formula, retaining all signed algebra and derivatives.
node = next(n for n in ast.parse(published('72.8')).body
            if isinstance(n, ast.FunctionDef) and n.name == 'cold_formula')
expected = ast.get_source_segment(published('72.8'), node)
expected = expected.replace('def cold_formula(', 'def sharp_cold_formula(', 1)
expected = expected.replace('ebar,tmin,_=coupled_thermal_residual(s,v,kb)',
                            '_,ebar,tmin,_=joint_thermal_bounds(s,v,kb)')
expected = expected.replace('beta=tmin/3-ebar.sqrt()',
                            'beta=(tmin-I(8).sqrt()*ebar.sqrt())/3')
expected = expected.replace('eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)',
                            'gap=beta-eta.sqrt()\n    dg=(gap**2+4*u).sqrt()\n    eps=(2*u/(dg*(dg+gap))).sqrt().cap(s.sqrt()/beta)')
expected = expected.replace('tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()',
                            'tau=tau0*(1-s-u).sqrt()+(2-tau0**2).sqrt()*ebar.sqrt()')
expected = expected.replace('Residual-refined physical signed deficit floor, plus q derivative.',
                            'Sharper orthogonal thermal floor and graph angle; see sharpening.txt.')
assert own['sharp_cold_formula'] == functions(expected)['sharp_cold_formula']
assert 'cold_formula=sharp_cold_formula' in source

print(json.dumps(dict(
    status='PASS', theory_pin=record['theory_pin'],
    theory_byte_hashes=theory,
    pin_binding='hash-matching canonical bytes and supplied validated pin; no Git invocation',
    published_function_ast_matches=names + new_names,
    embedded_cold_source_sha256=sha(cold.encode()),
    embedded_cold_literal_match=True,
    verified_antecedent_artifacts=len(antecedent['artifacts']),
    mathematical_formulas_unchanged=False,
    original_published_formula_asts_preserved=True,
    runtime_cold_override='sharp_cold_formula',
    analytic_sharpening_source='sharpening.txt',
    analytic_sharpening_sha256=sha(Path('sharpening.txt').read_bytes()),
    review_role='same author session, local provenance audit only',
    replay_sha256=sha(Path('sharp_replay.py').read_bytes()),
    audit_sha256=sha(Path(__file__).read_bytes())), indent=2))
