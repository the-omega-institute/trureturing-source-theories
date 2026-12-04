"""Durable one-CPU continuation at q=109/2000, starting after parent 6214.

python3.12 -B resume_0545.py
The accepted old/prefix/local certificates are read and bound, never replayed.
Only newly accepted replacement leaves are journalled. Atomic active state
and a chained per-parent journal allow restart without redoing accepted work.
"""
import hashlib
import json
import os
from pathlib import Path
import sys
import time
from fractions import Fraction as Q
import certificate as C
import centered as A
import local_centered as L

ROOT=Path(__file__).resolve().parent
assert Path.cwd().resolve()==ROOT
QLOW=Q(109,2000)
BASE=ROOT/'resume-0545-base.json'
ACTIVE=ROOT/'resume-0545-active.json'
JOURNAL=ROOT/'resume-0545-parents.jsonl'
START=6215


def atomic(name,obj):
    path=ROOT/name
    temp=path.with_suffix(path.suffix+'.tmp')
    with temp.open('w') as out:
        json.dump(obj,out,sort_keys=True,indent=2)
        out.write('\n')
        out.flush()
        os.fsync(out.fileno())
    temp.replace(path)


def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':')).encode()


def chain(previous,obj):
    return C.P.sha(bytes.fromhex(previous)+canonical(obj))


def census_readonly():
    writer=C.write
    try:
        C.write=lambda name,obj:None
        failed,report=C.census()
    finally:
        C.write=writer
    return failed[QLOW],report


def inputs(cells,census):
    state=json.loads((ROOT/'continuation-state.json').read_text())
    if not BASE.exists():
        assert state['next_failure_index']==START
        prefix=json.loads((ROOT/state['prefix_checkpoint']).read_text())
        local=json.loads((ROOT/state['next_parent_local_certificate']).read_text())
        assert prefix['completed_old_rectangles']==6214
        assert local['status']=='PASS' and local['index_in_q0545_failures']==6214
        assert prefix['closed_q']==local['closed_q']==['109/2000','11/200']
        assert Q(prefix['replacement_minimum'])>C.TARGET
        assert Q(local['minimum_lower'])>C.TARGET
        assert prefix['source_sha256']==C.P.identity(ROOT/'certificate.py')['sha256']
        assert local['source_sha256']==C.P.identity(ROOT/'local_centered.py')['sha256']
        assert local['centered_source_sha256']==C.P.identity(ROOT/'centered.py')['sha256']
        z=cells[6214]
        assert list(z[:2])==local['old_journal_id']
        assert [str(x) for x in z[2:4]]==local['s']
        assert [str(x) for x in z[4:6]]==local['v']
        assert Q(local['exact_sv_area'])==(z[3]-z[2])*(z[5]-z[4])
        base=dict(schema=1,q=['109/2000','11/200'],start_failure_index=START,
                  total_failed=len(cells),preserved_old_rectangles=58907-len(cells),
                  original_journal_sha256=census['journal_sha256'],
                  original_partition_sha256=census['partition_sha256'],
                  prefix=prefix,local=local,
                  prior_state=state,
                  immutable_inputs={name:C.P.identity(ROOT/name) for name in
                      ['certificate.py','centered.py','extend.py','local_centered.py',
                       'prefix-0545.json','replay-progress.json','local-centered.json']},
                  minimum_inherited_replacements=str(min(Q(prefix['replacement_minimum']),
                                                        Q(local['minimum_lower']))),
                  inherited_completed_without_replay=START)
        atomic(BASE.name,base)
    base=json.loads(BASE.read_text())
    assert base['start_failure_index']==START and base['total_failed']==len(cells)==27355
    assert base['original_journal_sha256']==census['journal_sha256']
    for name,expected in base['immutable_inputs'].items():
        assert C.P.identity(ROOT/name)==expected,name
    return base


# Keep the literal checked local centered implementation. The sole new
# numerical organization is to solve its linear warm-tail threshold upward
# on a rational 10^-6 grid and cover [2+gain,cut] instead of [2+gain,4].
tile_source=L.source
before='    todo = [(start,Q(4),0)]'
after='''    coefficient=R.THETA*ulow
    assert coefficient>0
    threshold=2+(TARGET+Q(1,10**9)-baseline)/coefficient
    scaled=threshold*10**6
    cut=min(Q(4),Q(-(-scaled.numerator//scaled.denominator),10**6))
    assert start<cut<=4 and warm(cut)>TARGET
    todo = [(start,cut,0)]'''
assert tile_source.count(before)==1
tile_source=tile_source.replace(before,after)
assert tile_source.count('assert end == 4')==1
tile_source=tile_source.replace('assert end == 4','assert end == cut')
tile_source=tile_source.replace('[R.floor24(warm(Q(4)))]','[R.floor24(warm(cut))]')
tile_source=tile_source.replace("end='4',bins=bins,tail_lower=str(R.floor24(warm(Q(4))))",
                              "end=str(cut),bins=bins,tail_lower=str(R.floor24(warm(cut))),original_4_tail_included=True")
assert "original_4_tail_included=True" in tile_source
ns=dict(C.__dict__)
ns['centered_lower']=A.lower
exec(compile(tile_source,'<centered signed continuation, rational warm-tail threshold>','exec'),ns)


class Engine(C.Replay):
    tile=ns['tile']

    def __init__(self,cells):
        super().__init__(QLOW,cells[START:])
        self.centered_calls=0
        self.leaf_chain='00'*32
        self.last_leaf=None

    def accept(self,a,b,l,r,value,method,energy=None):
        assert value>C.TARGET
        record=dict(s=[str(a),str(b)],v=[str(l),str(r)],floor=str(value),method=method,
                    energy=energy)
        self.leaf_chain=chain(self.leaf_chain,record)
        self.last_leaf=dict(s=record['s'],v=record['v'],floor=str(value),method=method,
                            certificate_sha256=C.P.sha(canonical(record)))
        self.minimum=value if self.minimum is None else min(self.minimum,value)
        self.methods[method]=self.methods.get(method,0)+1

    def snapshot(self):
        return dict(work=dict(self.work),minimum=str(self.minimum) if self.minimum is not None else None,
                    methods=dict(self.methods),max_depth=self.max_depth,
                    centered_calls=self.centered_calls,leaf_chain=self.leaf_chain)

    def restore(self,snapshot):
        self.work=dict(snapshot['work'])
        self.minimum=Q(snapshot['minimum']) if snapshot['minimum'] is not None else None
        self.methods=dict(snapshot['methods'])
        self.max_depth=snapshot['max_depth']
        self.centered_calls=snapshot['centered_calls']
        self.leaf_chain=snapshot['leaf_chain']


def initial_checkpoint(engine):
    return dict(next_failure_index=START,parent_chain='00'*32,engine=engine.snapshot(),
                status='IN_PROGRESS',q=['109/2000','11/200'],active=None,
                source_sha256=C.P.identity(Path(__file__))['sha256'],
                centered_sha256=C.P.identity(ROOT/'centered.py')['sha256'],
                generated_tile_sha256=C.P.sha(tile_source.encode()))


def open_progress(engine):
    state=initial_checkpoint(engine)
    last=None
    journal_chain='00'*32
    next_index=START
    if JOURNAL.exists():
        # Only a partial final line can arise from interruption during append.
        data=JOURNAL.read_bytes()
        if data and not data.endswith(b'\n'):
            data=data[:data.rfind(b'\n')+1]
            with JOURNAL.open('wb') as out:
                out.write(data);out.flush();os.fsync(out.fileno())
        for line in data.splitlines():
            row=json.loads(line)
            supplied=row.pop('chain')
            assert row['failure_index']==next_index
            journal_chain=chain(journal_chain,row)
            assert supplied==journal_chain
            last=row
            next_index+=1
    if last is not None:
        state=last['checkpoint_after']
        state['parent_chain']=journal_chain
        assert state['next_failure_index']==next_index
    if ACTIVE.exists():
        active=json.loads(ACTIVE.read_text())
        assert active['source_sha256']==state['source_sha256']
        if active['next_failure_index']==next_index:
            assert active['parent_chain']==journal_chain
            state=active
        else:
            assert active['next_failure_index']==next_index-1 and last is not None
    assert state['source_sha256']==C.P.identity(Path(__file__))['sha256']
    assert state['centered_sha256']==C.P.identity(ROOT/'centered.py')['sha256']
    assert state['generated_tile_sha256']==C.P.sha(tile_source.encode())
    engine.restore(state['engine'])
    return state


def public_state(state,base,status='IN_PROGRESS'):
    completed=state['next_failure_index']
    obj=dict(status=status,q='109/2000',closed_q=['109/2000','11/200'],
             next_failure_index=completed,covered_failure_prefix_with_local=completed,
             completed_original_prefix=6214,integrated_local_replacement=6214,
             total_failed_old_rectangles=base['total_failed'],
             remaining_failed_old_rectangles=base['total_failed']-completed,
             immutable_base_checkpoint=BASE.name,durable_active_checkpoint=ACTIVE.name,
             new_parent_journal=JOURNAL.name,parent_chain=state['parent_chain'],
             no_running_computation=status in ('PASS','NEEDS_DIAGNOSIS','INTERRUPTED'),
             scientific_next_step='Continue resume_0545.py from its durable next parent/active stack',
             accepted_prefix_never_replayed=True)
    atomic('continuation-state.json',obj)


def run(cells,base):
    engine=Engine(cells)
    state=open_progress(engine)
    last_notice=time.monotonic()
    began=time.monotonic()
    while state['next_failure_index']<len(cells):
        index=state['next_failure_index']
        strip,tile,a,b,l,r,oldfloor,M,detail=cells[index]
        gain=Q(detail.get('gain','0'))
        if state['active'] is None:
            state['active']=dict(parent_id=[strip,tile],pending=[[str(x) for x in (a,b,l,r)]+[0]],
                                 accepted_area='0',parent_minimum=None,accepted_leaves=0)
            atomic(ACTIVE.name,state)
        active=state['active']
        assert active['parent_id']==[strip,tile]
        try:
            while active['pending']:
                # Leave the current node on the durable pending stack until
                # its acceptance or exact split is atomically committed.
                item=active['pending'][-1]
                sa,sb,vl,vr=map(Q,item[:4]);depth=item[4]
                engine.max_depth=max(engine.max_depth,depth)
                if engine.tile(sa,sb,vl,vr,gain):
                    active['pending'].pop()
                    active['accepted_area']=str(Q(active['accepted_area'])+(sb-sa)*(vr-vl))
                    active['accepted_leaves']+=1
                    active['parent_minimum']=str(engine.minimum if active['parent_minimum'] is None else
                                                min(Q(active['parent_minimum']),Q(engine.last_leaf['floor'])))
                    engine.work['accepted_spatial_cells']+=1
                    active['last_leaf']=engine.last_leaf
                else:
                    if depth>=24:
                        raise RuntimeError('spatial enclosure ceiling: requires direct residual analysis')
                    active['pending'].pop()
                    engine.work['spatial_splits']+=1
                    if sb-sa>(vr-vl)/1000:
                        mid=(sa+sb)/2
                        children=[(mid,sb,vl,vr,depth+1),(sa,mid,vl,vr,depth+1)]
                    else:
                        mid=(vl+vr)/2
                        children=[(sa,sb,mid,vr,depth+1),(sa,sb,vl,mid,depth+1)]
                    active['pending'].extend([[str(x) for x in z[:4]]+[z[4]] for z in children])
                state['engine']=engine.snapshot()
                atomic(ACTIVE.name,state)
                now=time.monotonic()
                if now-last_notice>=30:
                    public_state(state,base)
                    print(json.dumps(dict(completed=index,total=len(cells),parent_id=[strip,tile],
                                          pending_nodes=len(active['pending']),
                                          signed_trials=engine.work['signed_interval_evaluations'],
                                          centered_calls=engine.centered_calls)),flush=True)
                    last_notice=now
        except BaseException as exc:
            # No partially solved tile was committed; restore on next launch
            # from the last exact accepted leaf/split and preserved pending node.
            state['status']='INTERRUPTED' if isinstance(exc,KeyboardInterrupt) else 'NEEDS_DIAGNOSIS'
            state['error']=dict(type=type(exc).__name__,message=str(exc),failure_index=index,
                                parent_id=[strip,tile],current_node=item)
            atomic(ACTIVE.name,state)
            public_state(state,base,state['status'])
            raise
        assert Q(active['accepted_area'])==(b-a)*(r-l)
        record=dict(failure_index=index,parent_id=[strip,tile],s=[str(a),str(b)],v=[str(l),str(r)],
                    accepted_area=active['accepted_area'],accepted_leaves=active['accepted_leaves'],
                    minimum=active['parent_minimum'],leaf_chain=engine.leaf_chain)
        state['active']=None
        state['next_failure_index']=index+1
        state['engine']=engine.snapshot()
        record['checkpoint_after']=dict(state)
        new_chain=chain(state['parent_chain'],record)
        record['chain']=new_chain
        with JOURNAL.open('ab') as out:
            out.write(canonical(record)+b'\n');out.flush();os.fsync(out.fileno())
        state['parent_chain']=new_chain
        atomic(ACTIVE.name,state)
        if time.monotonic()-last_notice>=30:
            public_state(state,base)
            print(json.dumps(dict(completed=index+1,total=len(cells),
                                  signed_trials=engine.work['signed_interval_evaluations'],
                                  centered_calls=engine.centered_calls)),flush=True)
            last_notice=time.monotonic()
    public_state(state,base,'PASS')
    prefix=base['prefix'];local=base['local'];new=engine.snapshot()
    counters={key:prefix['work'][key]+local['work'][key]+new['work'][key]
              for key in new['work'] if key!='old_failing_rectangles'}
    counters['old_failing_rectangles']=len(cells)
    assert counters['accepted_spatial_cells']==len(cells)+counters['spatial_splits']
    assert counters['tested_spatial_cells']==counters['accepted_spatial_cells']+counters['spatial_splits']
    minimum=min(Q(base['minimum_inherited_replacements']),engine.minimum)
    assert minimum>C.TARGET
    report=dict(status='PASS',closed_q=['109/2000','11/200'],strict_delta_margin=str(C.TARGET),
                completed_old_rectangles=len(cells),failed_old_rectangles=len(cells),
                unchanged_transport_rectangles=base['preserved_old_rectangles'],
                inherited_completed_without_replay=START,newly_completed_parents=len(cells)-START,
                replacement_minimum=str(minimum),new_replacement_minimum=str(engine.minimum),
                replacement_digests=dict(inherited_prefix=prefix['replacement_digest'],
                                         integrated_local=local['replacement_digest'],
                                         new_parent_chain=state['parent_chain'],new_leaf_chain=engine.leaf_chain),
                work=counters,new_segment_work=new['work'],centered_calls_new_segment=engine.centered_calls,
                maximum_new_spatial_depth=engine.max_depth,actual_failing_cell_budget=engine.budget,
                all_complex_phases_ranks_and_multiplicities=True,all_energy_tail_included=True,
                both_q_endpoints_included=True,physical_signs_unchanged=True,
                arithmetic='original rational logarithm series, directed roots and certified centered intervals',
                original_journal_sha256=base['original_journal_sha256'],
                source_sha256=C.P.identity(Path(__file__))['sha256'],
                generated_tile_sha256=C.P.sha(tile_source.encode()),
                base_checkpoint=C.P.identity(BASE),parent_journal=C.P.identity(JOURNAL),
                elapsed_this_invocation_seconds_display_only=time.monotonic()-began,
                no_new_independent_review_or_official_acceptance=True)
    atomic('slab-109_2000.json',report)
    print(json.dumps(report,indent=2),flush=True)


if __name__=='__main__':
    cells,census=census_readonly()
    base=inputs(cells,census)
    print(json.dumps(dict(resume=True,next_failure_index=(json.loads(ACTIVE.read_text())['next_failure_index']
                                                        if ACTIVE.exists() else START),
                          total=len(cells),base=C.P.identity(BASE))),flush=True)
    run(cells,base)
