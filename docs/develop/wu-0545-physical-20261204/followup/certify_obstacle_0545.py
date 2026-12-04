"""Certify an exact closed relaxed-bound obstacle and audit saved progress.

python3.12 -B certify_obstacle_0545.py
No accepted numeric floor or accepted replacement parent is replayed.
"""
import json
from pathlib import Path
from fractions import Fraction as Q
import certificate as C
import resume_0545 as S
import warm0545 as W
import relaxed0545 as F

ROOT=Path(__file__).resolve().parent


def maximum(values):
    return C.I(max(x.lo for x in values),max(x.hi for x in values),raw=True)


def progress_audit(cells):
    base=json.loads(S.BASE.read_text())
    for name,expected in base['immutable_inputs'].items():
        assert C.P.identity(ROOT/name)==expected
    assert base['inherited_completed_without_replay']==6215
    prefix=base['prefix'];local=base['local']
    assert prefix['completed_old_rectangles']==6214 and local['index_in_q0545_failures']==6214
    assert local['status']=='PASS' and Q(local['minimum_lower'])>C.TARGET
    state=json.loads(S.ACTIVE.read_text())
    upgrade=json.loads((ROOT/'resume-0545-upgrade.json').read_text())
    for name,expected in upgrade['manifest'].items():
        assert C.P.identity(ROOT/name)==expected
    assert state['algorithm_manifest']==upgrade['manifest']
    previous='00'*32
    index=6215
    leaves=0
    for line in S.JOURNAL.read_bytes().splitlines():
        row=json.loads(line)
        supplied=row.pop('chain')
        assert row['failure_index']==index
        previous=S.chain(previous,row)
        assert supplied==previous
        z=cells[index]
        assert row['parent_id']==list(z[:2])
        assert row['s']==[str(x) for x in z[2:4]] and row['v']==[str(x) for x in z[4:6]]
        assert Q(row['accepted_area'])==(z[3]-z[2])*(z[5]-z[4])
        assert Q(row['minimum'])>C.TARGET
        assert row['checkpoint_after']['next_failure_index']==index+1
        leaves+=row['accepted_leaves']
        index+=1
    assert index==state['next_failure_index']==6233
    assert previous==state['parent_chain']
    active=state['active']
    z=cells[index]
    assert active['parent_id']==list(z[:2])==[990,6]
    remaining=sum((Q(node[1])-Q(node[0]))*(Q(node[3])-Q(node[2])) for node in active['pending'])
    for i,node in enumerate(active['pending']):
        aa,bb,ll,rr=map(Q,node[:4])
        assert z[2]<=aa<bb<=z[3] and z[4]<=ll<rr<=z[5]
        for other in active['pending'][i+1:]:
            oa,ob,ol,orr=map(Q,other[:4])
            assert min(bb,ob)<=max(aa,oa) or min(rr,orr)<=max(ll,ol)
    assert remaining+Q(active['accepted_area'])==(z[3]-z[2])*(z[5]-z[4])
    work=state['engine']['work']
    assert work['accepted_spatial_cells']==leaves+active['accepted_leaves']
    assert work['tested_spatial_cells']==work['accepted_spatial_cells']+work['spatial_splits']
    assert work['accepted_spatial_cells']+len(active['pending'])==(index-6215)+1+work['spatial_splits']
    assert Q(state['engine']['minimum'])>C.TARGET
    return dict(inherited_completed_without_replay=6215,new_completed_parents=index-6215,
                full_completed_failure_prefix=index,active_parent_id=list(z[:2]),
                active_accepted_leaves=active['accepted_leaves'],active_accepted_area=active['accepted_area'],
                active_remaining_area=str(remaining),active_pending_nodes=len(active['pending']),
                exact_area_and_forest_checks=True,parent_chain=previous,
                leaf_chain=state['engine']['leaf_chain'],persisted_work=work,
                actual_failing_cell_energy_trial_budget=8*sum(
                    row[-1].get('energy_cells',0) for row in cells[6215:])+128*sum(
                    row[-1]['method']!='joint_energy' for row in cells[6215:]),
                accepted_numeric_certificates_replayed=False)


def main():
    cells,census=S.census_readonly()
    progress=progress_audit(cells)
    # This is one actual uncompleted parent in the next old s strip, obtained
    # by following the narrow crossing found in the active parent.
    s0=Q(6267,5120000)
    v0=Q(635640679779,10**12)
    k0=Q(2045483626773,10**12)
    q0=Q(109,2000)
    sa,sb=s0-Q(1,10**12),s0+Q(1,10**12)
    vl,vr=v0-Q(1,10**10),v0+Q(1,10**10)
    kl,kh=k0-Q(1,10**10),k0+Q(1,10**10)
    ql,qh=q0,q0+Q(1,10**10)
    parent_index=6253
    parent=cells[parent_index]
    assert list(parent[:2])==[991,6]
    assert parent[2]<=sa<sb<=parent[3] and parent[4]<=vl<vr<=parent[5]
    assert parent_index>=progress['full_completed_failure_prefix']
    s,v,k,q=C.I(sa,sb),C.I(vl,vr),C.I(kl,kh),C.I(ql,qh)
    u=s*(1-s)*v
    energy=k*u
    assert 0<s.lo<s.hi<C.SCALE//2 and 0<v.lo<v.hi<C.SCALE
    assert 0<u.lo and energy.hi*3<C.SCALE
    assert 2<kl<kh<4 and sb<C.R.SC and sb<ql<qh<1-sb
    # Both strongest universal branches are upper-enclosed, with the full
    # same-state recovery maximum, rather than tile-lower approximations.
    universal=F.universal(sa,sb,vl,vr,ql,qh,kl,kh)
    signed=F.signed(sa,sb,vl,vr,ql,qh,kl,kh)
    tilted=F.tilted(sa,sb,ql,qh)
    for value in (universal,signed,tilted):
        assert value.hi < -C.SCALE//(5*10**7)  # strictly less than -2*10^-8
    # All finite signed energy bins containing this residual have upper cap
    # at least k. Verify the full cap domain; the proof gives monotonic
    # weakening of w,beta,epsilon,m,kappa,d and the signed error as cap rises.
    cap_domain=F.scalar_signed(sa,sb,vl,vr,ql,qh,2,C.I(kl,4),True)
    F.gain_functions(sa,sb,vl,vr,kl,4)  # conditional warm domains over same caps
    for name,aa,bb,ll,rr,qq,qqh,margin in C.R.SECTORS:
        assert sb<aa or bb<sa or vr<ll or rr<vl or qh<qq or qqh<ql
    # Rule out an artificial obstruction at E below its own conditional
    # warm-coercivity floor. Test the unrounded sharp gain at the ACTUAL k.
    g=F.gain_functions(sa,sb,vl,vr,kl,kh,details=True)
    consistency=(k-2)-maximum([g['direct'],g['completion']])
    assert consistency.lo>0
    # Explicitly exhibit feasible r/u for the scalar joint warm relaxation.
    mid=F.gain_functions(s0,s0,v0,v0,k0,k0,details=True)
    xinterval=6*mid['gap']*mid['a']*mid['epsilon']/(4*mid['d']+36*mid['gap']*mid['epsilon']**2)
    x=Q(xinterval.lo+xinterval.hi,2*C.SCALE)
    off=g['a']-6*g['epsilon']*x
    assert off.lo>0
    required=g['d']*x*x+g['gap']*off**2/4
    residual_slack=(k-2)-required
    assert residual_slack.lo>0 and (g['residual_ratio']-C.I(x)**2).lo>0
    # Check the original inherited and strengthened finite all-energy floors.
    inherited_gain=Q(parent[-1].get('gain','0'))
    strong_gain,cap_records=W.gain(sa,sb,vl,vr,inherited_gain,True)
    assert 2+strong_gain<kl
    assert C.R.variable_warm_gain(sa,sb,vl,vr)==0  # v<.8; fixed sectors also absent
    for record in cap_records:
        assert record.get('domain_certified',True)
        cap=Q(record['cap'])
        if cap<kl:
            continue  # the complementary energy branch is already satisfied
        d0,c0=F.gain_functions(sa,sb,vl,vr,cap,cap)
        assert 2+Q(max(d0.hi,c0.hi),C.SCALE)<kl
    # Exact first zero of this fixed-coordinate scalar path, not a global
    # physical occupation frontier. All three functions strictly increase.
    du=F.universal_q_derivative(s0,s0,q0,C.Q0)
    ds=C.signed(s0,s0,v0,v0,q0,C.Q0,k0,k0,True)
    assert du.lo>0 and ds.lo>0
    lo,hi=q0,C.Q0
    for _ in range(40):
        m=(lo+hi)/2
        value=maximum([*F.values(s0,v0,m,k0),F.tilted(s0,s0,m,m)])
        if value.hi<0:lo=m
        elif value.lo>0:hi=m
        else:break
    left=maximum([*F.values(s0,v0,lo,k0),F.tilted(s0,s0,lo,lo)])
    right=maximum([*F.values(s0,v0,hi,k0),F.tilted(s0,s0,hi,hi)])
    assert left.hi<0<right.lo and hi-lo<Q(1,10**12)
    # Preserve the scientifically relevant rejection of the earlier apparent
    # obstruction: its energy lies below its OWN stronger coercivity floor.
    fs,fv,fk=Q(783,640000),Q(6354937238,10**10),Q(20453504,10**7)
    fd,fc=F.gain_functions(fs,fs,fv,fv,fk,fk)
    exclusion=maximum([fd,fc])-(C.I(fk)-2)
    assert exclusion.lo>0
    report=dict(status='PASS_RELAXED_BOUND_OBSTACLE',target_q='109/2000',
                target_closed_slab=['109/2000','11/200'],target_slab_completed=False,
                residual=dict(s=[str(sa),str(sb)],v=[str(vl),str(vr)],q=[str(ql),str(qh)],
                              energy_ratio=[str(kl),str(kh)],u=u.show(),energy=energy.show(),
                              failed_parent_index=parent_index,old_journal_id=[991,6]),
                universal_sufficient_expression=universal.show(),signed_sufficient_expression=signed.show(),
                tilted_dual_sufficient_expression=tilted.show(),
                maximum_of_available_floors=maximum([universal,signed,tilted]).show(),
                exact_negative_upper_target='-1/50000000',full_same_state_recovery_included_once=True,
                all_signed_cap_domains_checked=[str(kl),'4'],
                cap_domain_q_derivative_enclosure=cap_domain.show(),
                conditional_energy_gain_direct=g['direct'].show(),
                conditional_energy_gain_completion=g['completion'].show(),
                conditional_energy_consistency_slack=consistency.show(),
                feasible_warm_residual=dict(sqrt_r_over_u=str(x),r_over_u=str(x*x),
                                            required_excess=required.show(),energy_slack=residual_slack.show()),
                finite_all_energy_gain=str(strong_gain),finite_gain_cap_records=cap_records,
                q_crossing_at_fixed_coordinates=dict(s=str(s0),v=str(v0),energy_ratio=str(k0),
                    bracket=[str(lo),str(hi)],bracket_width=str(hi-lo),
                    left_maximum=left.show(),right_maximum=right.show(),
                    universal_derivative=du.show(),signed_derivative=ds.show(),
                    interpretation='unique zero of max of the specified sufficient expressions along this fixed scalar path'),
                progress=progress,
                original_journal_sha256=census['journal_sha256'],
                physical_signs_phases_rank_and_energy_domains_unchanged=True,
                density_matrix_attainment_not_asserted=True,no_physical_counterexample=True,
                further_joint_residual_coupling_not_excluded=True,
                no_global_first_failure_or_physical_frontier_claim=True,
                rejected_earlier_low_energy_candidate=dict(s=str(fs),v=str(fv),energy_ratio=str(fk),
                                                           exclusion_gap=exclusion.show()),
                artifacts={name:C.P.identity(ROOT/name) for name in
                    ['resume_0545.py','resume_0545_sharp.py','warm0545.py','centered.py','relaxed0545.py',
                     'certify_obstacle_0545.py','resume-0545-base.json','resume-0545-upgrade.json',
                     'resume-0545-active.json','resume-0545-parents.jsonl','proof-0545.txt']})
    S.atomic('obstacle-0545.json',report)
    state=json.loads((ROOT/'continuation-state.json').read_text())
    state.update(status='RELAXED_BOUND_OBSTACLE',decisive_obstacle='obstacle-0545.json',
                 no_running_computation=True,target_slab_completed=False,
                 scientific_next_step='A further coupled lower bound must improve the certified negative scalar residual; preserve all accepted leaves and the active pending tree.')
    S.atomic('continuation-state.json',state)
    receipt=dict(status=report['status'],target_slab_completed=False,
                 exact_obstacle='obstacle-0545.json',proof='proof-0545.txt',
                 command='python3.12 -B certify_obstacle_0545.py',
                 completed_failure_prefix=progress['full_completed_failure_prefix'],
                 new_completed_parents=progress['new_completed_parents'],
                 accepted_prefix_and_local_replayed=False,one_cpu_runner=True,
                 all_own_processes_ended=True,
                 artifacts={name:C.P.identity(ROOT/name) for name in
                     ['obstacle-0545.json','proof-0545.txt','continuation-state.json',
                      'certify_obstacle_0545.py','resume-0545-active.json','resume-0545-parents.jsonl']})
    S.atomic('resume-0545-receipt.json',receipt)
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
