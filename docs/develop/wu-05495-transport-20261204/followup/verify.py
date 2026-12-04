"""Final source/coverage audit; does not rerun replacement searches.

python3.12 -B verify.py
This is a same-author audit, not independent numerical validation.
"""
import hashlib
import json
from pathlib import Path
import resource
import sys
from fractions import Fraction as Q

sys.dont_write_bytecode = True
import certificate as C

ROOT = Path(__file__).resolve().parent


def main():
    inherited_seal = json.loads((C.PARENT/'seal.json').read_text())
    for name, record in inherited_seal['artifacts'].items():
        actual = C.P.identity(C.PARENT/name)
        assert actual == {k:record[k] for k in ('bytes','sha256')}, name
    source_check = json.loads((C.PARENT/'source-check.json').read_text())
    assert source_check['theory_pin'] == C.P.PIN
    assert source_check['retained_independent_validation_matches']
    assert source_check['pr393']['state'] == 'MERGED'
    author = json.loads((C.P.OLD/'sharp-validation.json').read_text())
    independent = json.loads((C.P.OLD/'independent-sharp/validator.stdout.json').read_text())
    omit = {'elapsed_seconds_display_only','maximum_resident_set_size_platform_units'}
    assert {k:v for k,v in author.items() if k not in omit} == {
        k:v for k,v in independent.items() if k not in omit}
    # Freshly prove the old signed derivative bound used by the census.
    ns = C.P.interval_cap_namespace()
    derivative = ns['sharp_cold_formula'](0,Q(3,1000),0,1,Q(27,500),Q(57,1000),
                                         2,C.I(2,4),True)
    assert derivative.hi*40 < C.SCALE
    inherited_continuation = json.loads((C.PARENT/'continuation.json').read_text())
    assert derivative.show() == inherited_continuation['signed_derivative_enclosure']
    failed,census = C.census()
    completed=[]
    for path in sorted(ROOT.glob('slab-*.json')):
        slab=json.loads(path.read_text())
        assert slab['status'] == 'PASS'
        q,qend = map(Q,slab['closed_q'])
        assert qend == C.Q0 and q < Q(13749,250000)
        assert slab['completed_old_rectangles'] == slab['failed_old_rectangles'] == len(failed[q])
        assert slab['unchanged_transport_rectangles'] == 58907-len(failed[q])
        assert slab['source_sha256'] == C.P.sha((ROOT/'certificate.py').read_bytes())
        assert slab['formula_sha256'] == C.P.sha(C.formula_source.encode())
        if slab.get('prefix_and_suffix_only'):
            import extend as E
            assert slab['driver_sha256'] == C.P.sha((ROOT/'extend.py').read_bytes())
            assert slab['refined_tile_source_sha256'] == C.P.sha(E.tile_source.encode())
            assert slab['prefix_checkpoint'] == C.P.identity(E.PREFIX)
            assert slab['prefix_count'] == E.prefix['completed_old_rectangles']
            assert slab['prefix_count']+slab['suffix_count'] == len(failed[q])
            assert slab['replacement_digest']['prefix'] == E.prefix['replacement_digest']
        assert Q(slab['replacement_minimum']) > C.TARGET
        assert Q(slab['strict_delta_margin']) == C.TARGET
        work=slab['work']
        assert work['accepted_spatial_cells'] == len(failed[q])+work['spatial_splits']
        assert work['tested_spatial_cells'] == work['accepted_spatial_cells']+work['spatial_splits']
        assert sum(slab['methods'].values()) == work['accepted_spatial_cells']
        assert work['signed_interval_evaluations'] <= slab['budget_signed_evaluations']
        assert slab['all_energy_tail_included'] and slab['inherited_gain_on_children']
        # Recheck exact transported minimum only on preserved old rectangles.
        # This is analytic arithmetic on stored floors, not a cover replay.
        minimum=None
        keep_digest=hashlib.sha256()
        kept=0
        for line in (C.P.OLD/'sharp-partition-0550.jsonl').open():
            row=json.loads(line)
            if 's' not in row:
                continue
            a,b=map(Q,row['s'])
            D=max(Q(0),C.P.universal_derivative_upper(a,b))
            for ls,rs,fs,depth,detail in row['cover']:
                M=max(D,Q(1,40)) if detail['method']=='joint_energy' else D
                if detail['method'].startswith('cold_original'):
                    M=Q(0)
                lower=Q(fs)-M*(C.Q0-q)
                if lower > C.TARGET:
                    kept += 1
                    minimum=lower if minimum is None else min(minimum,lower)
                    keep_digest.update(json.dumps([str(a),str(b),ls,rs,str(lower)]).encode()+b'\n')
        assert kept == slab['unchanged_transport_rectangles']
        margin=min(minimum,Q(slab['replacement_minimum']))
        assert margin > C.TARGET
        completed.append(dict(closed_q=[str(q),str(qend)],width=str(qend-q),
                              width_multiple_of_parent=str((qend-q)/Q(1,250000)),
                              exact_minimum_stored_floor=str(margin),
                              minimum_preserved_transport_floor=str(minimum),
                              preserved_transport_digest=keep_digest.hexdigest(),
                              replacement_digest=slab['replacement_digest'],
                              preserved_rectangles=kept,replaced_rectangles=len(failed[q]),
                              strict_delta_margin=str(C.TARGET),
                              combined_with_published=[str(q),'271/4000']))
    assert completed
    report=dict(status='PASS',completed_slabs=completed,
                old_signed_derivative_enclosure=derivative.show(),
                parent_seal_all_hashes_match=True,
                original_author_independent_validation_matches=True,
                journal_sha256=census['journal_sha256'],
                original_physical_signs_and_rank_phase_scope_retained=True,
                no_replacement_search_replay=True,new_independent_validation=False,
                no_kernel_or_official_acceptance=True,
                peak_rss_bytes_this_audit=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                artifacts={p.name:C.P.identity(p) for p in ROOT.iterdir()
                           if p.name in ('certificate.py','extend.py','verify.py','proof.txt','bridge.txt',
                                         'prefix-0545.json','transport-counts.json')
                           or (p.name.startswith('slab-') and p.suffix=='.json')})
    C.write('receipt.json',report)
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
