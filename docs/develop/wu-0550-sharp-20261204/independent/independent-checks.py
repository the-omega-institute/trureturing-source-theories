"""Read-only exact source and journal audit; does not execute a replay."""
import ast
import hashlib
import json
from fractions import Fraction as Q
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


def tree_depth(a, b, roots, depth):
    assert isinstance(depth, int) and depth >= 0
    root = next((x, y) for x, y in zip(roots, roots[1:]) if x <= a < b <= y)
    x, y = root
    assert b-a == (y-x)/2**depth
    assert ((a-x)/(b-a)).denominator == 1


record = json.loads(Path('recovery.json').read_text())
pinned = json.loads(Path('pinned-source-manifest.json').read_text())
for name, expected in record['theory_objects_read'].items():
    b = Path(pinned['files'][name]['preserved_path']).read_bytes()
    assert dict(bytes=len(b), sha256=sha(b)) == expected
volume = Path(pinned['files'][next(n for n in pinned['files']
              if n.endswith('CONTINUATION_II.md'))]['preserved_path']).read_text()


def published(section):
    return volume.split('### '+section+'.', 1)[1].split('```python\n', 1)[1].split('```', 1)[0]


source = Path('sharp_replay.py').read_text()
own, old, supplement = map(functions, [source, published('72.8'), published('72.12')])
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
node = next(n for n in ast.parse(published('72.8')).body
            if isinstance(n, ast.FunctionDef) and n.name == 'cold_formula')
expected = ast.get_source_segment(published('72.8'), node)
replacements = [
    ('def cold_formula(', 'def sharp_cold_formula('),
    ('ebar,tmin,_=coupled_thermal_residual(s,v,kb)',
     '_,ebar,tmin,_=joint_thermal_bounds(s,v,kb)'),
    ('beta=tmin/3-ebar.sqrt()', 'beta=(tmin-I(8).sqrt()*ebar.sqrt())/3'),
    ('eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)',
     'gap=beta-eta.sqrt()\n    dg=(gap**2+4*u).sqrt()\n    eps=(2*u/(dg*(dg+gap))).sqrt().cap(s.sqrt()/beta)'),
    ('tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()',
     'tau=tau0*(1-s-u).sqrt()+(2-tau0**2).sqrt()*ebar.sqrt()'),
    ('Residual-refined physical signed deficit floor, plus q derivative.',
     'Sharper orthogonal thermal floor and graph angle; see sharpening.txt.')]
for a, b in replacements:
    assert expected.count(a) == 1
    expected = expected.replace(a, b, 1)
assert own['sharp_cold_formula'] == functions(expected)['sharp_cold_formula']
assert source.count('cold_formula=sharp_cold_formula') == 1
baseline = functions(Path('replay.py').read_text())
assert all(own[n] == baseline[n] for n in baseline if n != 'provenance_audit')
pn = next(n for n in ast.parse(source).body
          if isinstance(n, ast.FunctionDef) and n.name == 'provenance_audit')
ret = pn.body[-1].value
assert isinstance(ret, ast.Call)
assert next(k.value.value for k in ret.keywords if k.arg == 'runtime_cold_replacement') == 'sharp_cold_formula; orthogonal thermal floor, trace and graph angle; sharpening.txt'
ret.keywords = [k for k in ret.keywords if k.arg != 'runtime_cold_replacement']
next(k for k in ret.keywords if k.arg == 'modified_cover').value = ast.Constant('same acceptance inequalities with local resumable closed-strip journal')
assert ast.dump(pn, include_attributes=False) == baseline['provenance_audit']
antecedent_count = 0
for name, expected in record['validated_immediate_antecedent']['artifacts'].items():
    data = (Path(record['validated_immediate_antecedent']['directory'])/name).read_bytes()
    assert dict(bytes=len(data), sha256=sha(data)) == expected, name
    antecedent_count += 1

receipt = json.loads(Path('sharp-receipt.json').read_text())
assert receipt['status'] == 'PASS'
assert receipt['closed_q_interval'] == ['11/200', '57/1000']
rawsource, fast = Path('sharp_replay.py').read_bytes(), Path('fast_log.py').read_bytes()
assert receipt['replay_sha256'] == sha(rawsource)
journal = Path('sharp-partition-0550.jsonl').read_bytes()
assert receipt['journal_sha256'] == sha(journal)
lines = journal.splitlines()
header = json.loads(lines[0])
assert header == dict(schema=1, code_sha256=sha(rawsource+fast), q=['11/200', '57/1000'])
assert header['code_sha256'] == receipt['code_and_arithmetic_sha256']
chain = sha(json.dumps(header, sort_keys=True).encode())
digest = hashlib.sha256()
sroots = list(map(Q, ['0', '1/2000', '1/1250', '3/2500', '3/2000', '1/625', '1/500', '23/1000']))
vroots = list(map(Q, ['0', '4/5', '17/20', '22/25', '9/10', '23/25', '47/50', '19/20', '49/50', '1']))
counts, areas, minima, gains = {}, {}, {}, []
energy = coldenergy = maxed = maxsd = maxvd = 0
minimum = None
mind = None
send = Q(0)
lasttested = lastfailed = 0
for line in lines[1:]:
    row = json.loads(line)
    given = row.pop('chain')
    chain = sha(bytes.fromhex(chain)+json.dumps(row, sort_keys=True).encode())
    assert chain == given
    a, b = map(Q, row['s'])
    assert a == send < b <= Q(23, 1000)
    tree_depth(a, b, sroots, row['s_depth'])
    maxsd = max(maxsd, row['s_depth'])
    vend = Q(0)
    for ls, rs, claimed, vd, detail in row['cover']:
        l, r, value = map(Q, [ls, rs, claimed])
        assert l == vend < r <= 1
        assert value > Q(11, 10**8) > Q(1, 10**7)
        tree_depth(l, r, vroots, vd)
        maxvd = max(maxvd, vd)
        method = detail['method']
        assert method in ['tilted_dual', 'variable_warm', 'joint_energy', 'cold_original_1', 'cold_original_2']
        if method == 'cold_original_1':
            assert Q(1,1250) <= a < b <= Q(3,2500) and l >= Q(19,20) and value == Q(1,50000)
        if method == 'cold_original_2':
            assert Q(3,2500) <= a < b <= Q(1,500) and l >= Q(49,50) and value == Q(1,100000)
        counts[method] = counts.get(method, 0)+1
        areas[method] = areas.get(method, Q(0))+(b-a)*(r-l)
        cell = [str(x) for x in [a, b, l, r]]
        if method not in minima or value < minima[method]['value']:
            minima[method] = dict(value=value, s_v_cell=cell)
        if minimum is None or value < minimum[0]:
            minimum = (value, cell, detail)
        if 'gain' in detail:
            gains.append(Q(detail['gain']))
        if method == 'joint_energy':
            energy += detail['energy_cells']
            coldenergy += detail['cold_energy_cells']
            maxed = max(maxed, detail['max_energy_depth'])
            assert 0 <= detail['cold_energy_cells'] <= detail['energy_cells']
            if detail['q_derivative_lower'] != 'None':
                d = Q(detail['q_derivative_lower'])
                assert d > 0
                mind = d if mind is None else min(mind, d)
        digest.update(json.dumps([str(a), str(b), ls, rs, claimed, detail], sort_keys=True).encode()+b'\n')
        vend = r
    assert vend == 1
    assert row['vtested'] >= lasttested and row['failed'] >= lastfailed
    lasttested, lastfailed = row['vtested'], row['failed']
    send = b
assert send == Q(23,1000)
assert len(lines)-1 == receipt['accepted_s_cells'] == 2751
assert 2*(len(lines)-1)-(len(sroots)-1) == receipt['tested_s_cells']
assert sum(counts.values()) == receipt['accepted_v_tiles'] == 58907
assert counts == receipt['accepted_tiles_by_method']
assert {k:str(v) for k,v in areas.items()} == receipt['exact_sv_area_by_method']
assert sum(areas.values()) == Q(receipt['exact_total_sv_area']) == Q(23,1000)
assert sum(areas.values())*Q(1,500) == Q(receipt['exact_total_sqv_volume']) == Q(23,500000)
assert energy == receipt['energy_cells'] == 222341
assert coldenergy == receipt['cold_energy_cells'] == 91976
assert maxed == receipt['max_energy_depth'] == 11
assert maxsd == receipt['max_s_depth'] == 14
assert maxvd == receipt['max_v_depth'] == 11
assert lasttested == receipt['tested_v_tiles']
assert lastfailed == receipt['discarded_partial_v_covers']
assert str(mind) == receipt['minimum_cold_q_derivative_exact']
assert str(minimum[0]) == receipt['minimum_lower_exact']
assert minimum[1] == receipt['minimum_s_v_cell'] and minimum[2] == receipt['minimum_detail']
assert {k:dict(lower_exact=str(v['value']), s_v_cell=v['s_v_cell']) for k,v in minima.items()} == receipt['minimum_by_method']
assert [str(min(gains)), str(max(gains))] == receipt['gain_range']
assert chain == receipt['journal_chain']
assert digest.hexdigest() == receipt['partition_sha256']
result = dict(status='PASS', scope='static provenance and complete exact journal structure; no second mathematical replay',
              pinned_volumes=4, original_function_ast_matches=len(names), supplement_function_ast_matches=len(new_names),
              embedded_cold_source_sha256=sha(cold.encode()), declared_runtime_substitution_only=True,
              all_baseline_mathematical_functions_preserved=True, provenance_reporting_changes_only=True,
              antecedent_artifacts=antecedent_count,
              strips=len(lines)-1, rectangles=sum(counts.values()), energy_cells=energy, signed_cold_cells=coldenergy,
              closed_q=['11/200','57/1000'], closed_s=['0','23/1000'], closed_v=['0','1'],
              binary_s_and_v_forest_depths_checked=True, exact_area_and_volume_checked=True,
              all_primary_receipt_partition_fields_match=True, partition_sha256=digest.hexdigest(),
              journal_sha256=sha(journal), journal_chain=chain, minimum_lower_exact=str(minimum[0]),
              minimum_signed_q_derivative_exact=str(mind), script_sha256=sha(Path(__file__).read_bytes()))
Path('independent-checks.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
