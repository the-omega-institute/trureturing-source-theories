"""Read-only sealed-input checks and serial supplement replay; no search."""
import ast
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from fractions import Fraction as Q
import resource
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
PIN = 'd57fc4b30997e6c7bf2462ad564a251114cc4817'
resource.setrlimit(resource.RLIMIT_CPU, (60, 60))


def read_json(path):
    return json.loads(path.read_text())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def functions(source):
    return {n.name: ast.dump(n, include_attributes=False)
            for n in ast.parse(source).body if isinstance(n, ast.FunctionDef)}


def literal(source, name):
    return next(ast.literal_eval(n.value) for n in ast.parse(source).body
                if isinstance(n, ast.Assign) and any(
                    isinstance(t, ast.Name) and t.id == name for t in n.targets))


seal = read_json(BASE / 'seal.json')
assert seal['status'] == 'PASS' and seal['theory_pin'] == PIN
sealed = {}
for name, expected in seal['artifacts'].items():
    data = (BASE / name).read_bytes()
    actual = dict(bytes=len(data), sha256=sha(data))
    assert actual == expected, name
    sealed[name] = actual

recovery = read_json(BASE / 'recovery.json')
assert recovery['theory_pin'] == PIN
theory = {}
for name, expected in recovery['theory_objects_read'].items():
    data = (Path(recovery['repository']) / name).read_bytes()
    actual = dict(bytes=len(data), sha256=sha(data))
    assert actual == expected, name
    theory[name] = actual

# Compare literal function ASTs against the actual pinned-theory bytes,
# rather than just trusting the source's own hash-constant dictionaries.
volume = (Path(recovery['repository']) /
          'docs/develop/theory/ContextualSpacetimeQuantum/'
          'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_II.md').read_text()


def published(section):
    text = volume.split('### ' + section + '.', 1)[1]
    return text.split('```python\n', 1)[1].split('```', 1)[0]


own_source = (BASE / 'replay.py').read_text()
own = functions(own_source)
old = functions(published('72.8'))
supplement = functions(published('72.12'))
embedded_cold = literal(own_source, 'COLD_SOURCE')
assert embedded_cold == literal(published('72.8'), 'COLD_SOURCE')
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

receipt = read_json(BASE / 'receipt.json')
fresh = read_json(HERE / 'replay-receipt.json')
author_validation = read_json(BASE / 'validation.json')
observational = {'elapsed_seconds_display_only',
                 'maximum_resident_set_size_platform_units'}
assert {k: v for k, v in fresh.items() if k not in observational} == {
    k: v for k, v in author_validation.items() if k not in observational}
assert fresh['status'] == 'PASS'
assert fresh['closed_q_interval'] == ['57/1000', '29/500']
assert Q(fresh['minimum_lower_exact']) > Q(11, 10**8) > Q(1, 10**7)
assert fresh['energy_cells'] == receipt['energy_cells'] == 72197

# Reconstruct the claimed new-arithmetic partition digest and summaries
# directly from its actual admitted rows. Fresh mathematical evaluation
# of the same rows is supplied by validate-partition.py, already completed.
digest = hashlib.sha256()
counts, areas = {}, {}
energy = cold_energy = strips = tiles = max_sd = max_vd = max_ed = 0
min_derivative = minimum = None
minimum_cell = minimum_detail = None
endpoint = Q(0)
with (BASE / 'partition.jsonl').open() as f:
    header = json.loads(next(f))
    assert header['q'] == receipt['closed_q_interval']
    assert header['code_sha256'] == sha((BASE / 'replay.py').read_bytes() +
                                        (BASE / 'fast_log.py').read_bytes())
    chain = sha(json.dumps(header, sort_keys=True).encode())
    for line in f:
        row = json.loads(line)
        claimed_chain = row.pop('chain')
        chain = sha(bytes.fromhex(chain) + json.dumps(row, sort_keys=True).encode())
        assert chain == claimed_chain
        a, b = map(Q, row['s'])
        assert a == endpoint < b <= Q(23, 1000)
        max_sd = max(max_sd, row['s_depth'])
        vend = Q(0)
        for ls, rs, vs, depth, detail in row['cover']:
            l, r, value = Q(ls), Q(rs), Q(vs)
            assert l == vend < r <= 1 and value > Q(11, 10**8)
            method = detail['method']
            if a == 0:
                assert method == 'tilted_dual'
            counts[method] = counts.get(method, 0) + 1
            areas[method] = areas.get(method, Q(0)) + (b-a)*(r-l)
            if minimum is None or value < minimum:
                minimum, minimum_cell, minimum_detail = value, [str(a), str(b), ls, rs], detail
            max_vd = max(max_vd, depth)
            if method == 'joint_energy':
                energy += detail['energy_cells']
                cold_energy += detail['cold_energy_cells']
                max_ed = max(max_ed, detail['max_energy_depth'])
                if detail['q_derivative_lower'] != 'None':
                    d = Q(detail['q_derivative_lower'])
                    min_derivative = d if min_derivative is None else min(d, min_derivative)
            digest.update(json.dumps([str(a), str(b), ls, rs, vs, detail], sort_keys=True).encode() + b'\n')
            vend = r
            tiles += 1
        assert vend == 1
        endpoint = b
        strips += 1
assert endpoint == Q(23, 1000) and sum(areas.values()) == endpoint
assert counts == receipt['accepted_tiles_by_method']
assert {k: str(v) for k, v in areas.items()} == receipt['exact_sv_area_by_method']
assert digest.hexdigest() == receipt['partition_sha256']
assert chain == receipt['journal_chain']
assert str(minimum) == receipt['minimum_lower_exact']
assert minimum_cell == receipt['minimum_s_v_cell']
assert minimum_detail == receipt['minimum_detail']
assert strips == receipt['accepted_s_cells'] == 2465
assert tiles == receipt['accepted_v_tiles'] == 36273
assert energy == receipt['energy_cells'] and cold_energy == receipt['cold_energy_cells']
assert str(min_derivative) == receipt['minimum_cold_q_derivative_exact']
assert min_derivative > 0
assert (max_sd, max_vd, max_ed) == (14, 7, 11)
assert receipt['tested_s_cells'] == 2*strips-7
assert str(endpoint*Q(1, 1000)) == receipt['exact_total_sqv_volume']
assert 'cold_extra_B' not in counts

# Sequential, bounded exact whole-box supplement. Importing the replay
# does not invoke full_cover, resume, or any artifact writer.
os.chdir(BASE)
sys.path.insert(0, str(BASE))
import replay as R
spec = importlib.util.spec_from_file_location('diagonal_supplement', BASE / 'diagonal-supplement.py')
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)
witness = D.witness()
diagonal_receipt = read_json(BASE / 'diagonal-receipt.json')
assert all(diagonal_receipt[k] == v for k, v in witness.items())
assert witness['proved_energy_coefficient'] == '1034707/500000'
assert R.joint_coupling_audit() == receipt['new_combined_residual_audit']
assert R.provenance_audit() == receipt['provenance_audit']
car = R.algebra_audit()
assert car['signed_CAR_and_Gibbs_ratios'] == 'PASS'

# The reads and witness must leave every supplied artifact unchanged.
for name, expected in sealed.items():
    data = (BASE / name).read_bytes()
    assert dict(bytes=len(data), sha256=sha(data)) == expected

print(json.dumps(dict(
    status='PASS', role='independent review; no new search', theory_pin=PIN,
    audit_check_source_sha256=sha(Path(__file__).read_bytes()),
    sealed_artifacts=sealed, theory_file_hashes=theory,
    theory_binding='actual file bytes match recovery.json hashes recorded at the specified pin; no Git invoked',
    published_function_ast_matches=names+new_names,
    literal_embedded_cold_source_equals_published_section_72_8=True,
    embedded_cold_source_sha256=sha(embedded_cold.encode()),
    fresh_original_arithmetic_receipt_matches_author_nonobservational_fields=True,
    journal_partition_digest=digest.hexdigest(), journal_chain=chain,
    accepted_s_strips=strips, accepted_v_tiles=tiles,
    finite_energy_bins=energy, signed_cold_energy_bins=cold_energy,
    original_arithmetic_minimum=fresh['minimum_lower_exact'],
    new_arithmetic_stored_minimum=str(minimum),
    minimum_signed_cold_q_derivative=str(min_derivative),
    exact_sqv_volume=receipt['exact_total_sqv_volume'],
    literal_CAR_and_Gibbs_check=car,
    diagonal_witness=witness,
    supplied_artifacts_unchanged=True, single_cpu_process_at_a_time=True,
    cpu_seconds_hard_limit=60), indent=2))
