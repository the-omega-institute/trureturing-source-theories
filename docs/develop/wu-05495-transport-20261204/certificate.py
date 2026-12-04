"""Analytic transport of the accepted Wu §74 partition, and a local block bound.

Run with CPython 3.12: python3.12 -B certificate.py
No cover search, journal copy, repository write, or floating acceptance decision.
"""
import ast
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import time
from fractions import Fraction as Q
from types import SimpleNamespace

assert sys.version_info[:2] == (3, 12) and not sys.flags.optimize
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / 'next-wu-below-0570-20261204'
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '34b900aec76f4bb7ce3b52ea43657c10575ca253'
PREFIX = 'docs/develop/theory/ContextualSpacetimeQuantum/'
COMPANION = 'docs/develop/wu-0550-sharp-20261204/'
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
sys.path.insert(0, str(OLD))
import sharp_replay as R


def sha(data):
    return hashlib.sha256(data).hexdigest()


def identity(path):
    data = path.read_bytes()
    return dict(bytes=len(data), sha256=sha(data))


def write_json(name, value):
    path = ROOT / name
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    temporary.replace(path)


def git(*args):
    return subprocess.check_output(['git', *args], cwd=THEORY, env=ENV)


def functions(source):
    return {n.name: ast.dump(n, include_attributes=False)
            for n in ast.parse(source).body if isinstance(n, ast.FunctionDef)}


SOURCE = (OLD / 'sharp_replay.py').read_text()
TREE = ast.parse(SOURCE)


def function_source(name):
    node = next(n for n in TREE.body
                if isinstance(n, ast.FunctionDef) and n.name == name)
    return ast.get_source_segment(SOURCE, node)


def source_check():
    assert git('rev-parse', 'HEAD').decode().strip() == PIN
    recovery = json.loads((OLD / 'recovery.json').read_text())
    pinned = {}
    volume = None
    for path, expected in recovery['theory_objects_read'].items():
        data = git('show', PIN + ':' + path)
        assert (THEORY / path).read_bytes() == data
        # Exact old physical input bytes are either the whole object or its
        # unmodified preappend prefix; no substitution of the old pin occurs.
        prefix = data[:expected['bytes']]
        assert identity_bytes(prefix) == expected
        pinned[path] = dict(**identity_bytes(data), inherited_prefix=expected,
                            appended_bytes=len(data)-len(prefix))
        if path.endswith('_CONTINUATION_II.md'):
            volume = data.decode()
    assert volume is not None
    # Bind the actual files used to the published reproducibility companion.
    used = ['sharp_replay.py', 'fast_log.py', 'proof.txt', 'sharpening.txt',
            'sharp-receipt.json', 'sharp-validation.json', 'sharp-witness.json']
    for name in used:
        assert git('show', PIN + ':' + COMPANION + name) == (OLD / name).read_bytes(), name
    own = functions(SOURCE)

    def published(section):
        return volume.split('### ' + section + '.', 1)[1].split('```python\n', 1)[1].split('```', 1)[0]

    old, supplement = functions(published('72.8')), functions(published('72.12'))
    names = ['sqrt_up', 'hellinger_tile', 'log_series', 'logs', 'cube_up',
             'entropy_lower', 'entropy_upper', 'alpha_lower_times',
             'alpha_upper_times', 'cold_cell', 'dual_correction_lower',
             'kl_tile', 'recovery_correction_lower', 'algebra_audit',
             'variable_warm_gain', 'coupled_thermal_residual', 'cap_derivative',
             'cold_formula', 'entropy_warm_lower', 'energy_cover', 'sector']
    for name in names:
        assert own[name] == old[name], name
    for name in ['joint_thermal_bounds', 'joint_warm_gain', 'joint_coupling_audit']:
        assert own[name] == supplement[name], name
    node = next(n for n in ast.parse(published('72.8')).body
                if isinstance(n, ast.FunctionDef) and n.name == 'cold_formula')
    expected = ast.get_source_segment(published('72.8'), node)
    changes = [
        ('def cold_formula(', 'def sharp_cold_formula('),
        ('ebar,tmin,_=coupled_thermal_residual(s,v,kb)', '_,ebar,tmin,_=joint_thermal_bounds(s,v,kb)'),
        ('beta=tmin/3-ebar.sqrt()', 'beta=(tmin-I(8).sqrt()*ebar.sqrt())/3'),
        ('eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)',
         'gap=beta-eta.sqrt()\n    dg=(gap**2+4*u).sqrt()\n    eps=(2*u/(dg*(dg+gap))).sqrt().cap(s.sqrt()/beta)'),
        ('tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()',
         'tau=tau0*(1-s-u).sqrt()+(2-tau0**2).sqrt()*ebar.sqrt()'),
        ('Residual-refined physical signed deficit floor, plus q derivative.',
         'Sharper orthogonal thermal floor and graph angle; see sharpening.txt.')]
    for before, after in changes:
        assert expected.count(before) == 1
        expected = expected.replace(before, after, 1)
    assert own['sharp_cold_formula'] == functions(expected)['sharp_cold_formula']
    literal = next(ast.literal_eval(n.value) for n in ast.parse(published('72.8')).body
                   if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name)
                   and t.id == 'COLD_SOURCE' for t in n.targets))
    assert literal == R.COLD_SOURCE
    primary = json.loads((OLD / 'sharp-receipt.json').read_text())
    independent = json.loads((OLD / 'independent-sharp/validator.stdout.json').read_text())
    author = json.loads((OLD / 'sharp-validation.json').read_text())
    omit = {'elapsed_seconds_display_only', 'maximum_resident_set_size_platform_units'}
    assert {k:v for k,v in author.items() if k not in omit} == {
        k:v for k,v in independent.items() if k not in omit}
    assert independent['status'] == primary['status'] == 'PASS'
    assert primary['replay_sha256'] == sha(SOURCE.encode())
    portable = THEORY / COMPANION / 'verify-source.py'
    # Read the already published separate source check without executing any
    # replay or generating its optional disposable reproduction tree.
    assert portable.is_file()
    pr = json.loads(subprocess.check_output([
        'gh', 'pr', 'view', '393', '--repo', 'the-omega-institute/trureturing-source-theories',
        '--json', 'number,title,state,mergedAt,mergeCommit,headRefOid,updatedAt,url']))
    assert pr['state'] == 'MERGED'
    update = json.loads(subprocess.check_output([
        'gh', 'api', 'repos/the-omega-institute/trureturing-source-theories/compare/' + PIN + '...dev',
        '--jq', '{status,ahead_by,behind_by,total_commits,scoped_files:[.files[] | select(.filename | test("WU_CUBIC_|wu-0550|wu-0580")) | {filename,status,changes}]}']))
    report = dict(status='PASS', theory_pin=PIN, exact_git_objects_read=pinned,
                  working_files_equal_pin=True, published_companion_matches=used,
                  original_function_ast_matches=len(names), completion_ast_matches=3,
                  signed_embedded_literal_sha256=sha(R.COLD_SOURCE.encode()),
                  declared_sharp_substitutions_only=True,
                  retained_independent_validation_matches=True,
                  pr393=pr, scoped_update_check=update,
                  scoped_update_check_limit='one read-only dev comparison at execution time; mathematics uses the fixed pin',
                  local_inputs={name:identity(OLD / name) for name in used},
                  new_independent_review=False, git_mutation=False)
    write_json('source-check.json', report)
    return primary, author, report


def identity_bytes(data):
    return dict(bytes=len(data), sha256=sha(data))


def original_arithmetic():
    # Restore both literal Fraction-log namespaces. All calculations below,
    # including local recovery, use their original outward arithmetic.
    node = next(n for n in TREE.body if isinstance(n, ast.FunctionDef) and n.name == 'logs')
    exec(compile(ast.Module(body=[node], type_ignores=[]), '<original outer logs>', 'exec'), R.__dict__)
    namespace = {'__name__': 'original_cold_for_analytic_transport'}
    exec(compile(R.COLD_SOURCE, '<original cold arithmetic>', 'exec'), namespace)
    R.COLD = SimpleNamespace(**namespace)
    R.I = R.COLD.I
    assert R.COLD.I.log.__globals__['log_point'] is R.COLD.log_point


def interval_cap_namespace():
    # Only generalize a scalar energy cap to an interval cap. The finite
    # induction and every numeric expression remain the published ones.
    ns = dict(R.__dict__)
    for name in ['coupled_thermal_residual', 'joint_thermal_bounds']:
        text = function_source(name)
        for before, after in [
            ('assert k>=2 and rounds>=0', 'assert I.lift(k).lo>=2*COLD.SCALE and rounds>=0'),
            ('assert cap>=2', 'assert I.lift(cap).lo>=2*COLD.SCALE'),
            ('I(k)', 'I.lift(k)'), ('I(k-2)', 'I.lift(k-2)'),
            ('I(cap-2)', 'I.lift(cap-2)')]:
            text = text.replace(before, after)
        exec(compile(text, '<same formulas, interval energy cap>', 'exec'), ns)
    exec(compile(function_source('sharp_cold_formula'), '<published signed derivative>', 'exec'), ns)
    return ns


def universal_derivative_upper(a, b):
    """Exact maximum of the strip floor derivative for q<=11/200."""
    x, y = R.cube_up(b), R.cube_up(1-a)
    A, B = y*y-x*x, y-x
    xi = (Q(11,200)-a)/(1-2*a)
    d1 = A*y-B*x*x-2*A*B*xi
    d2 = B*y*y-A*x-2*A*B*xi
    assert x < y and A > 0 and B > 0 and 0 <= xi < Q(1,2)
    assert d1 > 0 and d2 > 0
    # The derivative is increasing with q: F''=544 gamma A B/(1-2a)^2.
    return R.GAMMA*(-R.LAMBDA+272-(256*d1+16*d2)/(1-2*a))


def transport(primary):
    ns = interval_cap_namespace()
    deriv = ns['sharp_cold_formula'](0,Q(3,1000),0,1,Q(54,1000),Q(57,1000),2,R.I(2,4),True)
    assert deriv.hi*40 < R.COLD.SCALE
    q0 = Q(11,200)
    specifications = [(Q(1,250000), Q(1,10**8)), (Q(1,2500000), Q(1,10**7))]
    minima = [None, None]
    by_method = [{}, {}]
    max_derivative = None
    max_joint_s = Q(0)
    endpoint = Q(0)
    methods, areas = {}, {}
    strips = tiles = energy = signed = 0
    original_digest = hashlib.sha256()
    transported_digest = hashlib.sha256()
    journal_hash = hashlib.sha256()
    journal = OLD / 'sharp-partition-0550.jsonl'
    with journal.open('rb') as f:
        line = next(f)
        journal_hash.update(line)
        header = json.loads(line)
        assert header == dict(schema=1, q=['11/200','57/1000'],
                             code_sha256=sha(SOURCE.encode()+(OLD / 'fast_log.py').read_bytes()))
        chain = sha(json.dumps(header, sort_keys=True).encode())
        for line in f:
            journal_hash.update(line)
            row = json.loads(line)
            supplied = row.pop('chain')
            chain = sha(bytes.fromhex(chain)+json.dumps(row, sort_keys=True).encode())
            assert supplied == chain
            a,b = map(Q,row['s'])
            assert a == endpoint < b <= R.SC
            D = universal_derivative_upper(a,b)
            max_derivative = D if max_derivative is None else max(D,max_derivative)
            vend = Q(0)
            for ls,rs,fs,depth,detail in row['cover']:
                l,r,floor = Q(ls),Q(rs),Q(fs)
                assert l == vend < r <= 1 and floor > R.FLOOR
                method = detail['method']
                assert method in ['tilted_dual','variable_warm','joint_energy','cold_original_1','cold_original_2']
                M = max(Q(0),D)
                if method == 'joint_energy':
                    assert b <= Q(3,1000)
                    max_joint_s = max(max_joint_s,b)
                    assert Q(0) <= Q(detail['gain']) <= 2
                    M = max(M,Q(1,40))
                    energy += detail['energy_cells']
                    signed += detail['cold_energy_cells']
                elif method.startswith('cold_original'):
                    M = Q(0)
                    name = method
                    sectors = [z for z in R.SECTORS if z[0] == name]
                    assert len(sectors) == 1
                    _,sa,sb,vl,vr,ql,qr,margin = sectors[0]
                    assert sa<=a<b<=sb and vl<=l<r<=vr
                    assert ql <= q0-specifications[0][0] <= q0 <= qr
                    assert floor == margin
                new_values=[]
                for index,(delta,target) in enumerate(specifications):
                    assert q0-delta > R.SC
                    lower = floor-M*delta
                    assert lower > target
                    record = dict(lower_exact=str(lower), s=[str(a),str(b)], v=[ls,rs],
                                  method=method, inherited_floor=fs, derivative_upper=str(M))
                    if minima[index] is None or lower < Q(minima[index]['lower_exact']):
                        minima[index]=record
                    if method not in by_method[index] or lower < by_method[index][method]:
                        by_method[index][method]=lower
                    new_values.append(str(lower))
                methods[method] = methods.get(method,0)+1
                areas[method] = areas.get(method,Q(0))+(b-a)*(r-l)
                original_digest.update(json.dumps([str(a),str(b),ls,rs,fs,detail],sort_keys=True).encode()+b'\n')
                transported_digest.update(json.dumps([str(a),str(b),ls,rs,fs,str(M),new_values],sort_keys=True).encode()+b'\n')
                vend=r
                tiles+=1
            assert vend == 1
            endpoint=b
            strips+=1
    assert endpoint == R.SC and sum(areas.values()) == R.SC
    assert journal_hash.hexdigest() == primary['journal_sha256']
    assert chain == primary['journal_chain']
    assert original_digest.hexdigest() == primary['partition_sha256']
    assert strips == primary['accepted_s_cells'] == 2751
    assert tiles == primary['accepted_v_tiles'] == 58907
    assert energy == primary['energy_cells'] == 222341
    assert signed == primary['cold_energy_cells'] == 91976
    assert methods == primary['accepted_tiles_by_method']
    assert {k:str(v) for k,v in areas.items()} == primary['exact_sv_area_by_method']
    large_e=R.THETA/3-R.AU*R.SC*(1+R.logs(1/R.SC)[1])
    large_s=Q(72,512125)
    assert min(large_e,large_s) > Q(1,10**7)
    report = dict(status='PASS', method='analytic one-sided margin transport of the existing accepted partition',
                  new_cover_search=False, inherited_numeric_floors_replayed=False,
                  signed_derivative_domain=dict(s=['0','3/1000'],v=['0','1'],q=['27/500','57/1000'],
                                                upper_energy_cap=['2','4']),
                  signed_derivative_enclosure=deriv.show(), signed_derivative_upper='1/40',
                  all_signed_domains_checked_on_entire_domain=True,
                  maximum_joint_energy_s=str(max_joint_s),
                  universal_derivative_maximum=str(max_derivative),
                  universal_derivative_maximum_display_only=float(max_derivative),
                  coverage=dict(s_strips=strips,v_rectangles=tiles,finite_energy_bins=energy,
                                signed_cold_bins=signed,methods=methods,
                                exact_sv_area_by_method={k:str(v) for k,v in areas.items()},
                                exact_s_v_adjacency=True,energy_partition_inherited=True),
                  original_journal_sha256=journal_hash.hexdigest(),original_journal_chain=chain,
                  original_partition_sha256=original_digest.hexdigest(),
                  transport_sha256=transported_digest.hexdigest(),
                  certificates=[dict(closed_new_slab=[str(q0-delta),str(q0)],width=str(delta),
                                     strict_delta_margin=str(target),minimum_transport=minima[i],
                                     minima_by_method={k:str(v) for k,v in by_method[i].items()},
                                     exact_new_sqv_volume=str(R.SC*delta),
                                     combined_with_published=[str(q0-delta),'271/4000'])
                                for i,(delta,target) in enumerate(specifications)],
                  inherited_large_s_lower=str(large_s),large_energy_lower_exact=str(large_e),
                  all_complex_phases_ranks_and_multiplicities=True,
                  boundary_coverage='s=0 and u=0 use universal/raw floors; positive-u energy covers and tails are inherited unchanged',
                  independent_review=False)
    write_json('continuation.json',report)
    return report


def recovery_interval(s,v):
    p0,r0 = 1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,r1 = s*v,s*v*(2-v)
    def h2(p,r):
        return (p.sqrt()-r.sqrt())**2+((1-p).sqrt()-(1-r).sqrt())**2
    def kl(p,r):
        return p*(p/r).log()+(1-p)*((1-p)/(1-r)).log()
    candidates=[s*(1-s)*v**2*(1-v)**2,
                s*h2(p0,r0)+(1-s)*h2(p1,r1),
                s*kl(p0,r0)+(1-s)*kl(p1,r1)]
    return R.I(max(z.lo for z in candidates),max(z.hi for z in candidates),raw=True)


def local_coupled_bound():
    before='zz=tau*(ebar/2).sqrt()+s/2'
    after='zz=(ebar*(tau0**2*(1-s-u)+(2-tau0**2)*ebar)/2).sqrt()+s/2'
    text=function_source('sharp_cold_formula')
    assert text.count(before) == 1
    text=text.replace('def sharp_cold_formula(', 'def trace_cold_formula(',1).replace(before,after,1)
    ns=dict(R.__dict__)
    exec(compile(text,'<coupled trace/offdiagonal norm bound>','exec'),ns)
    center_s,center_v,center_k=Q(13066,10**7),Q(1311,2000),Q(40899,20000)
    sa,sb=center_s-Q(1,10**12),center_s+Q(1,10**12)
    va,vb=center_v-Q(1,10**10),center_v+Q(1,10**10)
    ka,kb=center_k-Q(1,10**9),center_k+Q(1,10**9)
    q=Q(1083,20000)
    s,v=R.I(sa,sb),R.I(va,vb)
    rec=recovery_interval(s,v)
    old=R.sharp_cold_formula(sa,sb,va,vb,q,q,ka,kb)+R.COLD.ALPHA*rec
    new=ns['trace_cold_formula'](sa,sb,va,vb,q,q,ka,kb)+R.COLD.ALPHA*rec
    assert old.hi < 0 and new.lo*10**9 > 4*R.COLD.SCALE
    derivative=ns['trace_cold_formula'](sa,sb,va,vb,q,Q(11,200),ka,kb,True)
    assert derivative.lo > 0
    # Also display the universal sufficient expression used by the cover.
    # This is an interval for that explicit expression, not an upper bound
    # on the physical deficit.
    previous=(R.Q0,R.Q1)
    R.Q0=R.Q1=q
    c,_=R.cold_cell(sa,sb)
    R.Q0,R.Q1=previous
    u=s*(1-s)*v
    H=s*R.COLD.entropy((1-s)*v)+(1-s)*R.COLD.entropy(s*v)
    universal=R.I(c)+R.COLD.THETA*R.I(ka)*u+R.COLD.ALPHA*(R.COLD.entropy(s)-H+rec)
    assert universal.hi < 0
    _,w,t,_=R.joint_thermal_bounds(s,v,kb)
    tau0=(1+R.I(8).sqrt())/3
    oldproduct=(tau0*(1-s-u).sqrt()+(2-tau0**2).sqrt()*w.sqrt())*(w/2).sqrt()
    newproduct=(w*(tau0**2*(1-s-u)+(2-tau0**2)*w)/2).sqrt()
    assert newproduct.hi < oldproduct.lo
    gain=R.joint_warm_gain(sa,sb,va,vb)
    assert 2+gain < ka
    report=dict(status='PASS',scope='entire stated closed s,v box, fixed physical occupation, and conditional closed E/u bin',
                q=str(q),s=[str(sa),str(sb)],v=[str(va),str(vb)],energy_ratio=[str(ka),str(kb)],
                new_bound='|(Tr B) B01| <= sqrt((w/2)*(tau0^2*B0+(2-tau0^2)*w))',
                substitution_before=before,substitution_after=after,
                sole_new_formula_change=True,generated_formula_sha256=sha(text.encode()),
                exact_recovery_maximum_enclosure=rec.show(),
                old_signed_sufficient_expression=old.show(),
                old_universal_directed_sufficient_expression=universal.show(),
                new_signed_physical_lower_floor=new.show(),strict_physical_margin='1/250000000',
                strict_improvement_lower=str(Q(new.lo-old.hi,R.COLD.SCALE)),
                old_trace_times_offdiagonal_upper_function=oldproduct.show(),
                new_trace_times_offdiagonal_upper_function=newproduct.show(),
                new_q_derivative=derivative.show(),new_q_continuation=[str(q),'11/200'],
                inherited_all_energy_gain_lower=str(gain),
                no_physical_state_attainment_claim=True,no_global_first_failure_claim=True,
                no_whole_occupation_cover_at_this_q=True,
                negative_old_expressions_are_not_physical_counterexamples=True,
                arbitrary_complex_phases_singular_ranks_and_multiplicities=True)
    write_json('local-coupled.json',report)
    return report


def main():
    resource.setrlimit(resource.RLIMIT_CPU,(120,120))
    started=time.monotonic()
    primary,author,source=source_check()
    original_arithmetic()
    continuation=transport(primary)
    local=local_coupled_bound()
    result=dict(status='PASS',theory_pin=PIN,
                source_check='source-check.json',continuation='continuation.json',local_bound='local-coupled.json',
                command='python3.12 -B certificate.py',exit_scope='analytic transport plus exact local comparison; not a full floor replay',
                arithmetic='original 16/24-term Fraction logarithms, integer outward roots, rational acceptance only',
                source_sha256=sha(Path(__file__).read_bytes()),
                elapsed_seconds_display_only=time.monotonic()-started,
                peak_rss_bytes_on_darwin=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                new_global_independent_review=False,no_lean_or_official_acceptance=True)
    write_json('receipt.json',result)
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
