"""Freshly check every admitted rectangle with the ORIGINAL Fraction logs.

This is a second serial CPU worker in the same author session, not an
independent reviewer. No fast-log value is used in acceptance below.
"""
import ast
import hashlib
import json
from pathlib import Path
from fractions import Fraction as Q
from types import SimpleNamespace
import resource
import sys
import time
import sharp_replay as R


def main():
    resource.setrlimit(resource.RLIMIT_CPU,(900,900))
    started = time.monotonic()
    receipt = json.loads(Path('sharp-receipt.json').read_text())
    source = Path('sharp_replay.py').read_bytes()
    fast = Path('fast_log.py').read_bytes()
    assert receipt['status'] == 'PASS'
    assert receipt['replay_sha256'] == hashlib.sha256(source).hexdigest()
    journal = Path(receipt['journal_path'])
    assert receipt['journal_sha256'] == hashlib.sha256(journal.read_bytes()).hexdigest()
    # Restore the literal original outer Fraction logarithm function.
    original = ast.parse(Path('sharp_replay.py').read_text())
    original_logs = next(n for n in original.body if isinstance(n,ast.FunctionDef) and n.name=='logs')
    exec(compile(ast.Module(body=[original_logs],type_ignores=[]),'<original Fraction logs>','exec'),R.__dict__)
    # Recreate the literal original 24-term cold arithmetic namespace;
    # its methods now resolve their own original log_point, never fast_logs.
    oldcold = {'__name__':'original_cold_for_validation'}
    exec(compile(R.COLD_SOURCE,'<original Fraction cold>','exec'),oldcold)
    R.COLD = SimpleNamespace(**oldcold)
    R.I = R.COLD.I
    assert R.logs is not R.fixed_logs if hasattr(R,'fixed_logs') else True
    assert R.COLD.I.log.__globals__['log_point'] is R.COLD.log_point
    header = None
    chain = None
    endpoint = Q(0)
    minimum = None
    methods = {}
    areas = {}
    count = strips = energy = 0
    digest = hashlib.sha256()
    with journal.open() as f:
        header = json.loads(next(f))
        assert header['q'] == receipt['closed_q_interval'] == [str(R.Q0),str(R.Q1)]
        assert header['code_sha256'] == hashlib.sha256(source+fast).hexdigest()
        chain = hashlib.sha256(json.dumps(header,sort_keys=True).encode()).hexdigest()
        for line in f:
            row = json.loads(line)
            given_chain = row.pop('chain')
            chain = hashlib.sha256(bytes.fromhex(chain)+json.dumps(row,sort_keys=True).encode()).hexdigest()
            assert chain == given_chain
            a,b = map(Q,row['s'])
            assert a == endpoint < b <= R.SC
            cold,derivative = R.cold_cell(a,b)
            assert derivative > 0
            raw = cold+R.dual_correction_lower(a)
            vend = Q(0)
            for ls,rs,claimed,vd,detail in row['cover']:
                l,r = Q(ls),Q(rs)
                assert l == vend < r <= 1
                assert Q(claimed) > R.FLOOR
                sec = R.sector(a,b,l,r)
                if sec:
                    method,value = sec
                    fresh_detail = {'method':method}
                elif raw > R.FLOOR:
                    value,fresh_detail = raw,{'method':'tilted_dual'}
                else:
                    correction,recovery = R.entropy_warm_lower(a,b,l,r)
                    gain = R.joint_warm_gain(a,b,l,r)
                    fresh = R.energy_cover(a,b,l,r,cold,correction,recovery,gain)
                    assert fresh is not None, (str(a),str(b),ls,rs)
                    value,fresh_detail = fresh
                    assert str(gain) == detail['gain']
                value = R.floor24(value)
                assert value > R.FLOOR > R.TARGET
                assert fresh_detail['method'] == detail['method']
                method = fresh_detail['method']
                methods[method] = methods.get(method,0)+1
                areas[method] = areas.get(method,Q(0))+(b-a)*(r-l)
                energy += fresh_detail.get('energy_cells',0)
                minimum = value if minimum is None else min(minimum,value)
                digest.update(json.dumps([str(a),str(b),ls,rs,str(value),fresh_detail],sort_keys=True).encode()+b'\n')
                vend = r
                count += 1
            assert vend == 1
            endpoint = b
            strips += 1
            if strips % 500 == 0:
                print('legacy revalidated strips',strips,'endpoint',str(endpoint),file=sys.stderr,flush=True)
    assert endpoint == R.SC
    assert count == receipt['accepted_v_tiles'] and strips == receipt['accepted_s_cells']
    assert methods == receipt['accepted_tiles_by_method']
    assert {k:str(v) for k,v in areas.items()} == receipt['exact_sv_area_by_method']
    assert sum(areas.values()) == R.SC
    assert chain == receipt['journal_chain']
    large_e = R.THETA/3-R.AU*R.SC*(1+R.logs(1/R.SC)[1])
    large_s = R.GAMMA*Q(256,1000)
    assert min(large_e,large_s) > R.FLOOR
    result = dict(status='PASS',scope='fresh original-Fraction-log evaluation of EVERY admitted rectangle and its energy cover',
                  review_role='same author session, no independent reviewer claimed',
                  closed_q_interval=receipt['closed_q_interval'],
                  revalidated_s_strips=strips,revalidated_v_tiles=count,
                  energy_cells=energy,minimum_lower_exact=str(minimum),
                  strict_full_fiber_margin=str(R.TARGET),methods=methods,
                  exact_sv_area_by_method={k:str(v) for k,v in areas.items()},
                  exact_total_sqv_volume=str(R.SC*(R.Q1-R.Q0)),
                  journal_sha256=receipt['journal_sha256'],journal_chain=chain,
                  new_arithmetic_partition_sha256=receipt['partition_sha256'],
                  original_arithmetic_partition_sha256=digest.hexdigest(),
                  acceptance_arithmetic='original 16/24-term Fraction logarithms and original integer root intervals; fast logs disabled',
                  large_energy_lower_exact=str(large_e),inherited_large_s_lower_exact=str(large_s),
                  cpu_seconds_hard_limit=900,single_process=True,
                  elapsed_seconds_display_only=time.monotonic()-started,
                  maximum_resident_set_size_platform_units=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  validator_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  replay_sha256=receipt['replay_sha256'])
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
