"""Structural/source audit of the new physical coverage; no numeric replay.

python3.12 -B audit_physical_coverage.py
Checks stored certificates, exact geometry, chains and immutable sources.
Does not call any cold/energy evaluator on an accepted cell.
"""
import hashlib
import json
from pathlib import Path
from fractions import Fraction as Q
import certificate as C
import resume_0545_physical as D
import resume_0545 as S
import physical0545 as P

ROOT=Path(__file__).resolve().parent


def area(node):
    a,b,l,r=map(Q,node[:4])
    return (b-a)*(r-l)


def split(node):
    a,b,l,r=map(Q,node[:4]);depth=node[4]
    if b-a>(r-l)/1000:
        m=(a+b)/2
        nodes=[(m,b,l,r,depth+1),(a,m,l,r,depth+1)]
    else:
        m=(l+r)/2
        nodes=[(a,b,m,r,depth+1),(a,b,l,m,depth+1)]
    return [[str(x) for x in z[:4]]+[z[4]] for z in nodes]


def consume(pending,cell):
    target=cell['s']+cell['v']
    a,b,l,r=map(Q,target)
    while pending[-1][:4]!=target:
        node=pending.pop()
        sa,sb,vl,vr=map(Q,node[:4])
        assert sa<=a<b<=sb and vl<=l<r<=vr and node[4]<64
        pending.extend(split(node))
    pending.pop()


def root_certificate(proof):
    """Check recorded scalar root logic using rational polynomial tests."""
    e=Q(proof['cap'])-2
    rho=None
    exclusion=False
    for step in proof['records']:
        root=step['root']
        A,B,d,K=map(Q,[root[k] for k in ('A','B','d0','K')])
        assert A>0 and B>=0 and d>0 and K>0 and Q(root['excess'])==e
        H=d+K*B*B
        m=K*A*A*d/H
        assert Q(root['H'])==H and Q(root['minimum'])==m
        if root['case']=='strict_minimum_exclusion':
            assert m>e and Q(root['gap'])==m-e
            exclusion=True
            break
        x=Q(root['x_upper'])
        assert x>=0 and H*x>=K*A*B
        assert d*x*x+K*max(Q(0),A-B*x)**2>=e
        rho=x*x if rho is None else min(rho,x*x)
        assert Q(step['rho'])==rho
        beta=list(map(Q,step['beta']));eps=list(map(Q,step['epsilon']))
        gain=list(map(Q,step['completed_gain']))
        assert 0<beta[0]<=beta[1] and 0<=eps[0]<=eps[1]<Q(1,2)
        assert 0<gain[0]<=gain[1]
        if gain[0]>e:
            exclusion=True
            break
    if proof['excluded']:
        assert exclusion or Q(proof['gain'])>e
    else:
        assert rho is not None and Q(proof['rho'])==rho


def cell_certificate(cell):
    assert Q(cell['floor'])>C.TARGET
    core={k:cell[k] for k in ('s','v','floor','method','energy')}
    assert C.P.sha(S.canonical(core))==cell['certificate_sha256']
    obj=cell['energy']
    if not obj:
        return core,0,0
    if 'physical_all_energy_gain' in obj:
        g=obj['physical_all_energy_gain']
        assert g['s']==cell['s'] and g['v']==cell['v']
        assert Q(g['gain'])>=Q(g['inherited'])>=0
        for record in g['records']:
            if 'accepted' in record:
                assert 0<=Q(record['accepted'])<=Q(record['cap'])-2
                assert len(record['certificate_sha256'])==64
        obj=obj['energy_partition']
        if obj is not None:
            assert Q(obj['start'])==2+Q(g['gain'])
    if not obj:
        return core,0,0
    start,end=Q(obj['start']),Q(obj['end'])
    assert 2<=start<end<=4 and obj['original_4_tail_included']
    assert Q(obj['tail_lower'])>C.TARGET
    physical={tuple(z['energy']):z for z in obj['physical_records']}
    empty=confined=0
    boundary=start
    positive_floors=[Q(obj['tail_lower'])]
    for ka,kb,floor,method,depth in obj['bins']:
        assert Q(ka)==boundary<Q(kb)<=end
        if method=='physical_exclusion':
            assert floor is None and (ka,kb) in physical
            record=physical[(ka,kb)]
            assert record['kind']==method and record['proof']['excluded']
            root_certificate(record['proof'])
            empty+=1
        else:
            assert Q(floor)>C.TARGET
            positive_floors.append(Q(floor))
            if method=='confined_physical_signed':
                record=physical[(ka,kb)]
                assert record['kind']==method and not record['proof']['excluded']
                assert Q(floor)<=Q(record['floor'])
                root_certificate(record['proof'])
                confined+=1
        boundary=Q(kb)
    assert boundary==end
    assert Q(cell['floor'])<=min(positive_floors)
    return core,empty,confined


def main():
    cells,census=S.census_readonly()
    upgrade=json.loads(D.UPGRADE.read_text())
    assert upgrade['approval']==P.approval()
    for name,expected in upgrade['manifest'].items():
        assert C.P.identity(ROOT/name)==expected
    assert upgrade['generated_tile_sha256']==C.P.sha(D.source.encode())
    assert upgrade['run_source_sha256']==C.P.sha(D.run_source.encode())
    base=json.loads(S.BASE.read_text())
    for name,expected in base['immutable_inputs'].items():
        assert C.P.identity(ROOT/name)==expected
    old=upgrade['base_active']
    old_receipt=json.loads((ROOT/'resume-0545-receipt.json').read_text())
    encoded=(json.dumps(old,sort_keys=True,indent=2)+'\n').encode()
    assert C.P.identity_bytes(encoded)==old_receipt['artifacts']['resume-0545-active.json']
    with S.JOURNAL.open('rb') as stream:
        oldbytes=stream.read(upgrade['base_parent_journal']['bytes'])
    assert upgrade['base_parent_journal']==old_receipt['artifacts']['resume-0545-parents.jsonl']
    assert C.P.identity_bytes(oldbytes)==upgrade['base_parent_journal']
    assert old['next_failure_index']==6233 and old['active']['accepted_leaves']==1527
    base_pending=old['active']['pending']
    z=cells[6233]
    assert sum(map(area,base_pending))+Q(old['active']['accepted_area'])==(z[3]-z[2])*(z[5]-z[4])
    parent_chain='00'*32
    leaf_chain=old['engine']['leaf_chain']
    bytehash=hashlib.sha256()
    index=6215
    new_area=Q(0)
    accepted_cells=empty_bins=confined_bins=0
    minimum=None
    first_new=None
    physical_margins=[]
    for line in S.JOURNAL.open('rb'):
        bytehash.update(line)
        row=json.loads(line)
        supplied=row.pop('chain')
        assert row['failure_index']==index
        parent_chain=S.chain(parent_chain,row)
        assert supplied==parent_chain
        if index==6232:
            assert parent_chain==old['parent_chain']
        if index>=6233:
            z=cells[index]
            assert row['parent_id']==list(z[:2])
            assert row['s']==[str(x) for x in z[2:4]] and row['v']==[str(x) for x in z[4:6]]
            records=row['checkpoint_after']['engine']['new_accepted_cells']
            assert row['checkpoint_after']['engine']['current_physical_parent']==index
            pending=[list(node) for node in (base_pending if index==6233 else
                      [[str(x) for x in z[2:6]]+[0]])]
            parent_new_area=Q(0)
            for cell in records:
                consume(pending,cell)
                core,empties,confined=cell_certificate(cell)
                leaf_chain=S.chain(leaf_chain,core)
                accepted_cells+=1;empty_bins+=empties;confined_bins+=confined
                parent_new_area+=area(cell['s']+cell['v'])
                margin=Q(cell['floor'])
                minimum=margin if minimum is None else min(minimum,margin)
                if first_new is None:first_new=cell
            assert not pending
            expected=(z[3]-z[2])*(z[5]-z[4])-(Q(old['active']['accepted_area']) if index==6233 else 0)
            assert parent_new_area==expected
            assert Q(row['accepted_area'])==(z[3]-z[2])*(z[5]-z[4])
            assert leaf_chain==row['leaf_chain']==row['checkpoint_after']['engine']['leaf_chain']
            new_area+=parent_new_area
        index+=1
    state=json.loads(S.ACTIVE.read_text())
    assert index==state['next_failure_index']
    assert parent_chain==state['parent_chain']
    assert state['generated_tile_sha256']==C.P.sha(D.source.encode())
    assert state['algorithm_manifest']==upgrade['manifest']
    if state['active'] is not None:
        z=cells[index]
        records=state['engine']['new_accepted_cells']
        pending=[list(node) for node in (base_pending if index==6233 else
                  [[str(x) for x in z[2:6]]+[0]])]
        for cell in records:
            consume(pending,cell)
            core,empties,confined=cell_certificate(cell)
            leaf_chain=S.chain(leaf_chain,core)
            accepted_cells+=1;empty_bins+=empties;confined_bins+=confined
            new_area+=area(cell['s']+cell['v'])
            margin=Q(cell['floor'])
            minimum=margin if minimum is None else min(minimum,margin)
        assert pending==state['active']['pending']
    assert state['engine']['leaf_chain']==leaf_chain
    assert new_area>0 and minimum>C.TARGET
    complete=index==len(cells)
    failed_area=sum((z[3]-z[2])*(z[5]-z[4]) for z in cells)
    previous_covered_area=sum((z[3]-z[2])*(z[5]-z[4]) for z in cells[:6233])+Q(old['active']['accepted_area'])
    if complete:
        assert state['active'] is None
        assert new_area+previous_covered_area==failed_area
        slab=json.loads((ROOT/'slab-109_2000.json').read_text())
        assert slab['status']=='PASS' and slab['completed_old_rectangles']==len(cells)
        assert Q(slab['replacement_minimum'])>C.TARGET
        assert slab['parent_journal']['sha256']==bytehash.hexdigest()
        assert slab['generated_tile_sha256']==upgrade['generated_tile_sha256']
        # The only global scalar checks added here are analytic arithmetic
        # on stored old floors and the inherited q-independent completion.
        kept=0
        preserved_minimum=None
        preserved_digest=hashlib.sha256()
        for line in (C.P.OLD/'sharp-partition-0550.jsonl').open():
            row=json.loads(line)
            if 's' not in row:continue
            a,b=map(Q,row['s'])
            derivative=max(Q(0),C.P.universal_derivative_upper(a,b))
            for vl,vr,fs,depth,detail in row['cover']:
                M=max(derivative,Q(1,40)) if detail['method']=='joint_energy' else derivative
                if detail['method'].startswith('cold_original'):M=Q(0)
                lower=Q(fs)-M*Q(1,2000)
                if lower>C.TARGET:
                    kept+=1
                    preserved_minimum=lower if preserved_minimum is None else min(preserved_minimum,lower)
                    preserved_digest.update(S.canonical([str(a),str(b),vl,vr,str(lower)]))
        assert kept==31552
        large_energy=C.R.THETA/3-C.R.AU*C.R.SC*(1+C.R.logs(1/C.R.SC)[1])
        large_s=Q(72,512125)
        assert min(large_energy,large_s)>C.TARGET
        slab.update(physical_confinement_upgrade=C.P.identity(D.UPGRADE),
                    physical_confinement_manifest=upgrade['manifest'],
                    approved_local_ingredient=upgrade['approval'],physical_stats=state['engine']['physical_stats'],
                    minimum_preserved_transport=str(preserved_minimum),
                    preserved_transport_digest=preserved_digest.hexdigest(),
                    exact_minimum_stored_floor=str(min(preserved_minimum,Q(slab['replacement_minimum']))),
                    inherited_large_energy_floor=str(large_energy),inherited_large_s_floor=str(large_s))
        S.atomic('slab-109_2000.json',slab)
    report=dict(status='PASS_ALL_STATE_SLAB' if complete else 'PASS_STRICTLY_WIDER_PHYSICAL_REGION',
                closed_q=['109/2000','11/200'],strict_delta_margin=str(C.TARGET),
                whole_target_slab_complete=complete,completed_failure_prefix=index,
                previous_failure_prefix=6233,newly_completed_parents=index-6233,
                old_partial_parent_leaves_preserved=1527,new_accepted_cells=accepted_cells,
                exact_new_sv_area=str(new_area),exact_new_qsv_volume=str(new_area/Q(2000)),
                new_accepted_minimum=str(minimum),empty_energy_bins=empty_bins,
                confined_signed_energy_bins=confined_bins,
                exact_failed_parent_sv_area=str(failed_area),
                exact_previous_failure_coverage_sv_area=str(previous_covered_area),
                exact_preserved_transport_sv_area=str(C.R.SC-failed_area),
                exact_total_small_s_sv_area=str(C.R.SC) if complete else None,
                exact_minimum_stored_floor=slab['exact_minimum_stored_floor'] if complete else None,
                physical_stats=state['engine']['physical_stats'],
                old_prefix_bytes_and_chains_unchanged=True,
                old_accepted_leaf_chain_retained=True,metadata_partition_reconstruction=True,
                accepted_cells_numerically_replayed=False,new_broad_independent_replay=False,
                both_q_endpoints_and_warm_tail=True,physical_signs_complex_phases_all_ranks=True,
                source_approval=upgrade['approval'],new_coverage_independently_reviewed=False,
                first_new_cell=first_new,final_parent_chain=parent_chain,final_leaf_chain=leaf_chain,
                original_journal_sha256=census['journal_sha256'],
                artifacts={name:C.P.identity(ROOT/name) for name in
                  ['physical0545.py','resume_0545_physical.py','audit_physical_coverage.py',
                   'resume-0545-physical-upgrade.json','resume-0545-active.json',
                   'resume-0545-parents.jsonl','continuation-state.json','proof-physical-integration.txt']})
    S.atomic('physical-coverage-audit.json',report)
    receipt=dict(status=report['status'],closed_q=report['closed_q'],strict_delta_margin=str(C.TARGET),
                 whole_target_slab_complete=complete,completed_failure_prefix=index,
                 inherited_transport_rectangles=31552,
                 newly_completed_parents=report['newly_completed_parents'],new_accepted_cells=accepted_cells,
                 exact_new_sv_area=str(new_area),exact_minimum_stored_floor=report['exact_minimum_stored_floor'],
                 primary_runner_terminal_exit=0 if complete else None,
                 command='python3.12 -B resume_0545_physical.py --stop-after 27355',
                 audit_command='python3.12 -B audit_physical_coverage.py',
                 accepted_numeric_cells_replayed=False,new_independent_full_replay=False,
                 one_cpu_runner=True,no_own_background_computation=True,
                 artifacts={name:C.P.identity(ROOT/name) for name in
                    ['physical-coverage-audit.json','proof-physical-integration.txt','physical0545.py',
                     'resume_0545_physical.py','audit_physical_coverage.py','continuation-state.json']})
    if complete:
        receipt['artifacts']['slab-109_2000.json']=C.P.identity(ROOT/'slab-109_2000.json')
    S.atomic('physical-coverage-receipt.json',receipt)
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
