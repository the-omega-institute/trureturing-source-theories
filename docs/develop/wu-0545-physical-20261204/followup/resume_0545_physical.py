"""Resume only the saved unresolved tree using actual residual confinement.

python3.12 -B resume_0545_physical.py [--stop-after 6254]
Default milestone closes the active parent and the old residual parent
6253. All original/accepted work is preserved without numeric replay.
"""
import argparse
import inspect
import json
from pathlib import Path
from fractions import Fraction as Q
import certificate as C
import centered as A
import resume_0545_sharp as J
import resume_0545 as S
import physical0545 as P

ROOT=Path(__file__).resolve().parent
UPGRADE=ROOT/'resume-0545-physical-upgrade.json'
REPORT=ROOT/'physical-coverage-stage.json'
STOP=6254

old_source=S.tile_source
source=old_source
before='gain = sharp_warm_gain(a,b,l,r,gain)'
assert source.count(before)==1
source=source.replace(before,'gain = self.confined_gain(a,b,l,r,gain)')
source=source.replace("    self.work['tested_spatial_cells'] += 1",
                      "    self.work['tested_spatial_cells'] += 1\n    self.latest_gain_proof=None")
assert source.count('    accepted = []')==1
source=source.replace('    accepted = []','    accepted = []\n    physical_records = []')
needle='        if value > TARGET:\n            accepted.append((ka,kb,R.floor24(value),method,depth))'
replacement='''        if value <= TARGET:
            self.physical_stats['energy_confinement_trials'] += 1
            try:
                proof=physical_confine(a,b,l,r,kb)
                if proof['excluded']:
                    physical_records.append(dict(energy=[str(ka),str(kb)],kind='physical_exclusion',proof=proof))
                    accepted.append((ka,kb,None,'physical_exclusion',depth))
                    continue
                rho=Q(proof['rho'])
                physical_derivative=physical_signed(a,b,l,r,self.q,Q0,ka,kb,rho,True)
                physical_bound=physical_signed(a,b,l,r,self.q,self.q if physical_derivative.lo>=0 else Q0,ka,kb,rho)
                candidate=Q(physical_bound.lo,SCALE)
                if candidate>value:
                    value,method=candidate,'confined_physical_signed'
                    if value>TARGET:
                        physical_records.append(dict(energy=[str(ka),str(kb)],kind='confined_physical_signed',
                            proof=proof,q_derivative=physical_derivative.show(),floor=str(candidate)))
            except (AssertionError,ZeroDivisionError):
                self.physical_stats['inapplicable_energy_domains'] += 1
        if value > TARGET:
            accepted.append((ka,kb,R.floor24(value),method,depth))'''
assert source.count(needle)==1
source=source.replace(needle,replacement)
source=source.replace('assert ka == end and value > TARGET',
                      "assert ka == end and ((value is None and method=='physical_exclusion') or value > TARGET)")
source=source.replace('str(value),method,depth] for ka,kb,value,method,depth in accepted]',
                      '(str(value) if value is not None else None),method,depth] for ka,kb,value,method,depth in accepted]')
source=source.replace('[value for _,_,value,_,_ in accepted]+',
                      '[value for _,_,value,_,_ in accepted if value is not None]+')
source=source.replace('original_4_tail_included=True',
                      'original_4_tail_included=True,physical_records=physical_records')
assert source.count('physical_records=physical_records')==1
ns=dict(C.__dict__)
ns.update(centered_lower=A.lower,physical_confine=P.confine,physical_signed=P.confined_signed)
exec(compile(source,'<physical same-state residual confinement branch>','exec'),ns)
S.tile_source=source
OriginalEngine=S.Engine


class PhysicalEngine(OriginalEngine):
    tile=ns['tile']

    def __init__(self,cells):
        super().__init__(cells)
        self.current_parent=None
        self.current_cells=[]
        self.latest_gain_proof=None
        self.physical_stats=dict(confinement_gain_calls=0,gain_improvements=0,energy_confinement_trials=0,
                                 inapplicable_energy_domains=0,accepted_empty_bins=0,
                                 accepted_confined_signed_bins=0,accepted_leaves_with_physical_gain=0)

    def begin_parent(self,index):
        if self.current_parent!=index:
            self.current_parent=index
            self.current_cells=[]

    def confined_gain(self,a,b,l,r,inherited):
        self.physical_stats['confinement_gain_calls']+=1
        gain,records=P.gain(a,b,l,r,inherited,True)
        improved=any('accepted' in z and Q(z['accepted'])>Q(z['prior_gain']) for z in records)
        if improved:self.physical_stats['gain_improvements']+=1
        self.latest_gain_proof=dict(s=[str(a),str(b)],v=[str(l),str(r)],gain=str(gain),
                                    inherited=str(inherited),records=records,physical_improvement=improved)
        return gain

    def accept(self,a,b,l,r,value,method,energy=None):
        if self.latest_gain_proof is not None:
            energy=dict(energy_partition=energy,physical_all_energy_gain=self.latest_gain_proof)
        super().accept(a,b,l,r,value,method,energy)
        record=dict(s=[str(a),str(b)],v=[str(l),str(r)],floor=str(value),method=method,energy=energy,
                    certificate_sha256=self.last_leaf['certificate_sha256'])
        self.current_cells.append(record)
        if self.latest_gain_proof and self.latest_gain_proof['physical_improvement']:
            self.physical_stats['accepted_leaves_with_physical_gain']+=1
        partition=energy.get('energy_partition') if energy and 'energy_partition' in energy else energy
        if partition:
            for bin in partition['bins']:
                if bin[3]=='physical_exclusion':self.physical_stats['accepted_empty_bins']+=1
                if bin[3]=='confined_physical_signed':self.physical_stats['accepted_confined_signed_bins']+=1

    def snapshot(self):
        obj=super().snapshot()
        obj.update(current_physical_parent=self.current_parent,new_accepted_cells=list(self.current_cells),
                   physical_stats=dict(self.physical_stats))
        return obj

    def restore(self,obj):
        super().restore(obj)
        self.current_parent=obj.get('current_physical_parent')
        self.current_cells=list(obj.get('new_accepted_cells',[]))
        if 'physical_stats' in obj:self.physical_stats=dict(obj['physical_stats'])


S.Engine=PhysicalEngine
old_public=S.public_state


def public(state,base,status='IN_PROGRESS'):
    old_public(state,base,status)
    obj=json.loads((ROOT/'continuation-state.json').read_text())
    obj.update(scientific_next_step='resume_0545_physical.py continues only the saved pending tree',
               previous_relaxed_obstacle_physically_excluded=True,
               no_running_computation=status in ('PASS','STAGE_COMPLETE','NEEDS_DIAGNOSIS','INTERRUPTED'))
    S.atomic('continuation-state.json',obj)


def stage_report(state,base,engine):
    obj=dict(status='PASS_STRICTLY_WIDER_PHYSICAL_COVERAGE',closed_q=['109/2000','11/200'],
             global_target_slab_complete=False,completed_failure_prefix=state['next_failure_index'],
             old_failure_prefix=6233,old_partial_parent_leaves=1527,
             newly_completed_parents=state['next_failure_index']-6233,
             integrated_approved_physical_exclusion=True,physical_stats=engine.physical_stats,
             exact_prefix_retained=True,accepted_cells_replayed=False,
             new_parent_chain=state['parent_chain'],new_leaf_chain=engine.leaf_chain,
             full_saved_state=S.ACTIVE.name,new_parent_journal=S.JOURNAL.name,
             branch_source_sha256=C.P.sha(source.encode()),upgrade=C.P.identity(UPGRADE),
             current_source=C.P.identity(Path(__file__)),confinement_source=C.P.identity(ROOT/'physical0545.py'))
    S.atomic(REPORT.name,obj)
    print(json.dumps(obj,indent=2),flush=True)


S.public_state=public
S.stage_report=stage_report
S.STAGE_STOP=STOP
run_source=inspect.getsource(S.run)
assert run_source.count("while state['next_failure_index']<len(cells):")==1
run_source=run_source.replace("while state['next_failure_index']<len(cells):",
                              "while state['next_failure_index']<min(len(cells),STAGE_STOP):")
run_source=run_source.replace("        gain=Q(detail.get('gain','0'))",
                              "        gain=Q(detail.get('gain','0'))\n        engine.begin_parent(index)")
needle="    public_state(state,base,'PASS')"
assert run_source.count(needle)==1
run_source=run_source.replace(needle,"""    if state['next_failure_index']<len(cells):
        public_state(state,base,'STAGE_COMPLETE')
        stage_report(state,base,engine)
        return
"""+needle)
exec(compile(run_source,'<durable resumed tree with physical confinement>','exec'),S.__dict__)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--stop-after',type=int,default=STOP)
    args=parser.parse_args()
    S.STAGE_STOP=args.stop_after
    approved=P.approval()
    manifest={name:C.P.identity(ROOT/name) for name in
              ['resume_0545.py','resume_0545_sharp.py','warm0545.py','centered.py',
               'physical0545.py','resume_0545_physical.py']}
    active=json.loads(S.ACTIVE.read_text())
    if not UPGRADE.exists():
        previous=json.loads((ROOT/'resume-0545-upgrade.json').read_text())
        assert active['algorithm_manifest']==previous['manifest']
        assert active['generated_tile_sha256']==C.P.sha(old_source.encode())
        assert active['next_failure_index']==6233 and active['active']['accepted_leaves']==1527
        upgrade=dict(base_active=active,base_parent_journal=C.P.identity(S.JOURNAL),
                     approval=approved,manifest=manifest,
                     generated_tile_sha256=C.P.sha(source.encode()),run_source_sha256=C.P.sha(run_source.encode()),
                     accepted_work_replayed=False)
        S.atomic(UPGRADE.name,upgrade)
        active.update(generated_tile_sha256=upgrade['generated_tile_sha256'],
                      algorithm_manifest=manifest,status='IN_PROGRESS')
        active.pop('error',None)
        S.atomic(S.ACTIVE.name,active)
    else:
        upgrade=json.loads(UPGRADE.read_text())
        assert upgrade['manifest']==manifest and upgrade['approval']==approved
        assert active['algorithm_manifest']==manifest
        assert active['generated_tile_sha256']==C.P.sha(source.encode())
    cells,census=S.census_readonly()
    base=S.inputs(cells,census)
    assert 6233<args.stop_after<=len(cells)
    print(json.dumps(dict(resume_physical=True,next_failure_index=active['next_failure_index'],
                          stop_after=args.stop_after,accepted_work_replayed=False)),flush=True)
    S.run(cells,base)


if __name__=='__main__':
    main()
