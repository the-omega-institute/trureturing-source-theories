"""Pure source, signed algebra, sector-routing and root endpoint checks."""
import audit_stream as G
import sys,os,json
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(G.FOLLOW));os.chdir(G.FOLLOW)
import certificate as C
import physical0545 as P

pub=Path('/Users/macstudio/omega/trureturing-source-theories/docs/develop')
equalities=[]
for n in ('sharp_replay.py','fast_log.py','proof.txt','sharpening.txt','sharp-validation.json'):
    assert (G.OLD/n).read_bytes()==(pub/'wu-0550-sharp-20261204'/n).read_bytes()
    equalities.append(str(G.OLD/n))
for left,right in [(G.PARENT/'certificate.py',pub/'wu-05495-transport-20261204/certificate.py'),(G.FOLLOW/'certificate.py',pub/'wu-05495-transport-20261204/followup/certificate.py')]:
    assert left.read_bytes()==right.read_bytes();equalities.append(str(left))
algebra=C.R.algebra_audit()
sectors={z[0]:z for z in C.R.SECTORS}
sector_count=0;boundary_count=0;boundary_min=None;failure_index=0;boundary_failures=[]
for raw in (G.OLD/'sharp-partition-0550.jsonl').open():
    row=json.loads(raw)
    if 's' not in row:continue
    a,b=map(Q,row['s']);D=max(Q(0),G.derivative(a,b))
    for ls,rs,fs,depth,detail in row['cover']:
        l,r=map(Q,(ls,rs));m=detail['method']
        M=max(D,Q(1,40)) if m=='joint_energy' else D
        if m.startswith('cold_original'):
            _,sa,sb,vl,vr,ql,qr,margin=sectors[m]
            assert sa<=a<b<=sb and vl<=l<r<=vr and ql<=G.QL<=G.QU<=qr
            assert Q(fs)==margin;M=Q(0);sector_count+=1
        floor=Q(fs)-M*(G.QU-G.QL)
        if a==0:assert floor>G.T
        if a==0 or l==0:
            if floor>G.T:boundary_min=floor if boundary_min is None else min(boundary_min,floor)
            else:boundary_failures.append(failure_index)
            boundary_count+=1
        if floor<=G.T:failure_index+=1
assert boundary_count>0
new_boundary_leaves=0;new_boundary_parents=set()
for raw in (G.FOLLOW/'resume-0545-parents.jsonl').open():
    row=json.loads(raw);index=row['failure_index']
    if index<6233:continue
    for cell in row['checkpoint_after']['engine']['new_accepted_cells']:
        if Q(cell['v'][0])==0:
            assert cell['method'] in ('warm_all_energy','tilted_dual_endpoint') and cell['energy'] is None
            assert Q(cell['floor'])>G.T
            new_boundary_leaves+=1;new_boundary_parents.add(index)
assert new_boundary_parents=={i for i in boundary_failures if i>=6233}
tests=[]
for B,e,case in [(Q(1),Q(499,1000),'strict_minimum_exclusion'),(Q(1),Q(1,2),'positive_part_root'),(Q(1),Q(3,4),'positive_part_root'),(Q(1),Q(1),'zero_positive_part_root'),(Q(1),Q(2),'zero_positive_part_root'),(Q(0),Q(999,1000),'strict_minimum_exclusion'),(Q(0),Q(1),'zero_B'),(Q(0),Q(2),'zero_B')]:
    x,r=P.positive_root(C.I(1),C.I(B),C.I(1),C.I(1),e)
    assert r['case']==case
    if x is None:assert e<Q(r['minimum'])
    else:
        H=1+B*B
        assert H*x>=B and x*x+max(Q(0),1-B*x)**2>=e
        if B==1 and e==Q(1,2):assert x==Q(1,2)
        if B==1 and e==1:assert x==1
        if B==0 and e==1:assert x==0
    tests.append(dict(B=str(B),excess=str(e),upper=None if x is None else str(x),case=case))
report=dict(status='PASS',published_exact_equalities=equalities,physical_signed_CAR_and_scalar_algebra=algebra,sector_rectangles=sector_count,sector_q_domain_contains_closed_target=True,s_zero_or_v_zero_rectangles=boundary_count,minimum_preserved_boundary_transport=str(boundary_min),boundary_transport_failures=len(boundary_failures),inherited_boundary_replacement_parents=sum(i<6233 for i in boundary_failures),new_boundary_replacement_parents=len(new_boundary_parents),new_boundary_leaves_without_energy_division=new_boundary_leaves,physical_energy_ratios_never_needed_at_u_zero=True,positive_root_endpoint_tests=tests,live_git_or_network_used=False)
G.save('source-domain-check.json',report)
print(json.dumps(report,sort_keys=True,indent=2))
