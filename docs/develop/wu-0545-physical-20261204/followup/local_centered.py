"""Close the actual first unfinished .0545 old rectangle, without a cover rerun.

python3.12 -B local_centered.py
"""
import json
from pathlib import Path
import time
from fractions import Fraction as Q
import certificate as C
import extend as E
import centered as A

ROOT=Path(__file__).resolve().parent
QLOW=Q(109,2000)
source=E.tile_source
before='candidate = Q(bound.lo,SCALE)+recovery'
after=before+'''
                if candidate <= TARGET:
                    self.centered_calls += 1
                    candidate=max(candidate,centered_lower(a,b,l,r,self.q,self.q if monotone else Q0,ka,kb))'''
assert source.count(before)==1
source=source.replace(before,after)
ns=dict(C.__dict__)
ns['centered_lower']=A.lower
exec(compile(source,'<same signed floor with exact centered enclosure>','exec'),ns)


class Local(C.Replay):
    tile=ns['tile']
    def __init__(self,cell):
        super().__init__(QLOW,[cell])
        # One actual failing old rectangle; allow up to 4096 energy trials.
        self.budget=4096
        self.centered_calls=0


def main():
    started=time.monotonic()
    failed,_=C.census()
    progress=json.loads((ROOT/'replay-progress.json').read_text())
    index=progress['completed_old_rectangles']
    assert index==6214 and progress['closed_q']==['109/2000','11/200']
    cell=failed[QLOW][index]
    strip,tile,a,b,l,r,oldfloor,M,detail=cell
    assert (strip,tile)==(989,7)
    gain=Q(detail['gain'])
    engine=Local(cell)
    todo=[(a,b,l,r,0)]
    area=Q(0)
    maxdepth=0
    while todo:
        sa,sb,vl,vr,depth=todo.pop()
        maxdepth=max(maxdepth,depth)
        if engine.tile(sa,sb,vl,vr,gain):
            area+=(sb-sa)*(vr-vl)
            engine.work['accepted_spatial_cells']+=1
        else:
            assert depth<12, ('unresolved local subcell',sa,sb,vl,vr)
            engine.work['spatial_splits']+=1
            if sb-sa>(vr-vl)/1000:
                mid=(sa+sb)/2
                todo.extend([(mid,sb,vl,vr,depth+1),(sa,mid,vl,vr,depth+1)])
            else:
                mid=(vl+vr)/2
                todo.extend([(sa,sb,mid,vr,depth+1),(sa,sb,vl,mid,depth+1)])
    assert area==(b-a)*(r-l)
    report=dict(status='PASS',scope='conditional full old rectangle; all physical energies; entire closed q slab',
                closed_q=[str(QLOW),str(C.Q0)],s=[str(a),str(b)],v=[str(l),str(r)],
                old_journal_id=[strip,tile],index_in_q0545_failures=index,
                strict_delta_margin=str(C.TARGET),minimum_lower=str(engine.minimum),
                exact_sv_area=str(area),maximum_spatial_depth=maxdepth,
                work=engine.work,centered_evaluations=engine.centered_calls,
                budget_energy_trials=engine.budget,replacement_digest=engine.digest.hexdigest(),
                method='same signed bridge formula and full recovery; centered interval enclosure in s,v',
                all_energy_tail_and_both_q_endpoints=True,
                no_all_state_q0545_claim=True,no_method_failure_or_physical_counterexample=True,
                source_sha256=C.P.sha(Path(__file__).read_bytes()),
                centered_source_sha256=C.P.sha((ROOT/'centered.py').read_bytes()),
                refined_tile_source_sha256=C.P.sha(source.encode()),
                elapsed_seconds_display_only=time.monotonic()-started)
    C.write('local-centered.json',report)
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
