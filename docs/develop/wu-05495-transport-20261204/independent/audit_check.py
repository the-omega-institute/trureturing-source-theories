"""Small independent audit; no Git, network, search, or author-file writes."""
import ast
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import resource
import sys
import time
from fractions import Fraction as Q

assert sys.version_info[:2] == (3, 12) and not sys.flags.optimize
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent
PIN = '34b900aec76f4bb7ce3b52ea43657c10575ca253'


def guard(event, args):
    if event in {'subprocess.Popen', 'os.system', 'os.posix_spawn', 'socket.connect'}:
        raise AssertionError(('forbidden external execution/network', event))
    if event == 'open':
        path, mode, flags = args
        write = (mode and any(c in mode for c in 'wax+')) or (
            isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC))
        if write and not isinstance(path, int):
            assert Path(path).resolve().is_relative_to(HERE), ('external write', path)
    if event == 'os.rename':
        assert all(Path(p).resolve().is_relative_to(HERE) for p in args[:2])


sys.addaudithook(guard)
resource.setrlimit(resource.RLIMIT_CPU, (120, 120))
started = time.monotonic()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def identity(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'sha256': sha(data)}


def load(path):
    return json.loads(path.read_text())


watched = [AUTHOR / n for n in ['proof.txt', 'certificate.py', 'source-check.json',
                                'continuation.json', 'local-coupled.json', 'receipt.json']]
before = {str(p): identity(p) for p in watched}
spec = importlib.util.spec_from_file_location('author_certificate', AUTHOR / 'certificate.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
R = C.R

# Resolve provenance through retained exact-object evidence, without executing
# source_check(), which invokes Git and gh and writes to the author's directory.
evidence = load(AUTHOR / 'source-check.json')
assert evidence['status'] == 'PASS' and evidence['theory_pin'] == PIN
assert evidence['pr393']['state'] == 'MERGED' and evidence['pr393']['number'] == 393
assert evidence['pr393']['mergeCommit']['oid'] == 'b223ffd66948b78d89859f41b36f941ae2ca4885'
assert sha((AUTHOR / 'certificate.py').read_bytes()) == load(AUTHOR / 'receipt.json')['source_sha256']
volume = None
for path, record in evidence['exact_git_objects_read'].items():
    data = (C.THEORY / path).read_bytes()
    assert {'bytes': len(data), 'sha256': sha(data)} == {k: record[k] for k in ['bytes', 'sha256']}
    old = record['inherited_prefix']
    assert sha(data[:old['bytes']]) == old['sha256']
    if path.endswith('_CONTINUATION_II.md'):
        volume = data.decode()
assert volume is not None
companion = C.THEORY / C.COMPANION
manifest = load(companion / 'manifest.json')
for name, expected in evidence['local_inputs'].items():
    assert identity(C.OLD / name) == expected == manifest['files'][name]
    assert (C.OLD / name).read_bytes() == (companion / name).read_bytes()
for name in ['independent/audit.txt', 'independent/validator.stdout.json',
             'independent/independent-checks.json', 'validate-sharp.py']:
    assert identity(companion / name) == manifest['files'][name]


def published(section):
    return volume.split('### ' + section + '.', 1)[1].split('```python\n', 1)[1].split('```', 1)[0]


own = C.functions(C.SOURCE)
base = C.functions(published('72.8'))
names = ['sqrt_up', 'hellinger_tile', 'log_series', 'logs', 'cube_up',
         'entropy_lower', 'entropy_upper', 'alpha_lower_times', 'alpha_upper_times',
         'cold_cell', 'dual_correction_lower', 'kl_tile', 'recovery_correction_lower',
         'algebra_audit', 'variable_warm_gain', 'coupled_thermal_residual',
         'cap_derivative', 'cold_formula', 'entropy_warm_lower', 'energy_cover', 'sector']
assert all(own[name] == base[name] for name in names)
supplement = C.functions(published('72.12'))
assert all(own[name] == supplement[name] for name in
           ['joint_thermal_bounds', 'joint_warm_gain', 'joint_coupling_audit'])
literal = next(ast.literal_eval(n.value) for n in ast.parse(published('72.8')).body
               if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and
               t.id == 'COLD_SOURCE' for t in n.targets))
assert literal == R.COLD_SOURCE
expected = base['cold_formula']
# Compare ASTs after exact stated substitutions, including the derivative body.
original_tree = ast.parse(published('72.8'))
node = next(n for n in original_tree.body if isinstance(n, ast.FunctionDef) and n.name == 'cold_formula')
text = ast.get_source_segment(published('72.8'), node)
for old, new in [
    ('def cold_formula(', 'def sharp_cold_formula('),
    ('ebar,tmin,_=coupled_thermal_residual(s,v,kb)', '_,ebar,tmin,_=joint_thermal_bounds(s,v,kb)'),
    ('beta=tmin/3-ebar.sqrt()', 'beta=(tmin-I(8).sqrt()*ebar.sqrt())/3'),
    ('eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)',
     'gap=beta-eta.sqrt()\n    dg=(gap**2+4*u).sqrt()\n    eps=(2*u/(dg*(dg+gap))).sqrt().cap(s.sqrt()/beta)'),
    ('tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()',
     'tau=tau0*(1-s-u).sqrt()+(2-tau0**2).sqrt()*ebar.sqrt()'),
    ('Residual-refined physical signed deficit floor, plus q derivative.',
     'Sharper orthogonal thermal floor and graph angle; see sharpening.txt.')]:
    assert text.count(old) == 1
    text = text.replace(old, new, 1)
assert C.functions(text)['sharp_cold_formula'] == own['sharp_cold_formula']

primary = load(C.OLD / 'sharp-receipt.json')
independent = load(companion / 'independent/validator.stdout.json')
omit = {'elapsed_seconds_display_only', 'maximum_resident_set_size_platform_units'}
assert {k: v for k, v in independent.items() if k not in omit} == {
    k: v for k, v in load(C.OLD / 'sharp-validation.json').items() if k not in omit}
assert load(C.OLD / 'independent-sharp/validator.stdout.json') == independent
sealed = manifest['generated_journal']
assert identity(C.OLD / 'sharp-partition-0550.jsonl') == {k: sealed[k] for k in ['bytes', 'sha256']}
assert primary['minimum_lower_exact'] == manifest['acceptance']['primary_minimum']

# Replay the exact transport and narrow-box calculation, redirecting every
# generated receipt into this audit directory. No source_check()/main() call.
C.ROOT = HERE
C.original_arithmetic()
continuation = C.transport(primary)
local = C.local_coupled_bound()
assert continuation == load(AUTHOR / 'continuation.json')
assert local == load(AUTHOR / 'local-coupled.json')

# Independently recalculate the sharp rational margins and transport sign.
m = Q(11006560296473999, 10**23)
delta1, delta2 = Q(1, 250000), Q(1, 2500000)
q0 = Q(11, 200)
assert q0-delta1 == Q(13749, 250000)
assert q0-delta2 == Q(137499, 2500000)
assert m-delta1/40 == Q(1006560296473999, 10**23) > Q(1, 10**8)
assert m-delta2/40 == Q(10006560296473999, 10**23) > Q(1, 10**7)
assert (m-delta1/40)-Q(1, 10**8) == (m-delta2/40)-Q(1, 10**7) == Q(6560296473999, 10**23)
# F(q0)-F(q)=integral_q^q0 F'(t)dt <= M(q0-q).
# Independent comparison of the enclosing signed derivative and 1/40.
assert Q(continuation['signed_derivative_enclosure'][1]) < Q(1, 40)
newlo = Q(local['new_signed_physical_lower_floor'][0])
oldhi = Q(local['old_signed_sufficient_expression'][1])
assert newlo > Q(1, 250000000) and oldhi < 0
assert newlo-oldhi == Q(local['strict_improvement_lower']) > 0
assert Q(local['new_q_derivative'][0]) > 0

# Independent polynomial check of the simultaneous product inequality:
# (a²+b²) - (a+b*y)²(1-y²)
# = (b-a*y)²(1-y²) + (a²+b²)y⁴ >= 0 for 0<=y<=1.
def poly_add(*terms):
    out = {}
    for term in terms:
        for monomial, coefficient in term.items():
            out[monomial] = out.get(monomial, 0)+coefficient
    return {m: c for m, c in out.items() if c}
def poly_mul(p, q):
    out = {}
    for m, c in p.items():
        for n, d in q.items():
            exponent = tuple(x+y for x, y in zip(m, n))
            out[exponent] = out.get(exponent, 0)+c*d
    return {m: c for m, c in out.items() if c}
def poly_neg(p):
    return {m: -c for m, c in p.items()}
a, b, y, one = [{m: 1} for m in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0)]]
aa_bb = poly_add(poly_mul(a, a), poly_mul(b, b))
one_yy = poly_add(one, poly_neg(poly_mul(y, y)))
a_by = poly_add(a, poly_mul(b, y))
b_ay = poly_add(b, poly_neg(poly_mul(a, y)))
lhs = poly_add(aa_bb, poly_neg(poly_mul(poly_mul(a_by, a_by), one_yy)))
rhs = poly_add(poly_mul(poly_mul(b_ay, b_ay), one_yy),
               poly_mul(aa_bb, poly_mul(poly_mul(y, y), poly_mul(y, y))))
assert lhs == rhs

assert before == {str(p): identity(p) for p in watched}
report = dict(status='PASS', theory_pin=PIN,
    provenance='Fresh local byte/hash/AST binding to retained exact-pin and merged-393 evidence; no new Git or remote lookup',
    source_ast_matches=21, completion_ast_matches=3,
    exact_embedded_cold_and_declared_sharp_override=True,
    retained_original_fraction_validation_matches=True,
    fresh_checks='Entire accepted journal hash chain, strip/tile adjacency, counts, areas and exact transport; whole signed derivative box; exact narrow-box old/new/recovery/derivative',
    fresh_full_old_floor_or_energy_partition_replay=False,
    continuation_exact_match=True, local_exact_match=True,
    strict_margin_surplus_both=str(Q(6560296473999, 10**23)),
    author_files_unchanged=before, subprocesses_git_network_search_build=False,
    elapsed_seconds_display_only=time.monotonic()-started,
    peak_rss_bytes_on_darwin=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
C.write_json('audit-receipt.json', report)
print(json.dumps(report, indent=2, sort_keys=True))
