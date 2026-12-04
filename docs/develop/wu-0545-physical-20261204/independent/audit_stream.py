"""Independent streaming geometry/binding audit and direct accepted-leaf replay.

Never invokes an author main(), runner, search, or accepted-prefix evaluator.
All writes are enforced inside this independent audit directory.
"""
import os
import sys
from pathlib import Path
OWN = Path(__file__).resolve().parent
FOLLOW = OWN.parent
PARENT = FOLLOW.parent
ANCHOR = PARENT.parent
OLD = ANCHOR / 'next-wu-below-0570-20261204'
sys.dont_write_bytecode = True

def guard(event, args):
    if event == 'open':
        path, mode, flags = args
        writing = (isinstance(mode, str) and any(x in mode for x in 'wax+')) or (isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        if writing and not isinstance(path, int):
            assert Path(path).resolve().is_relative_to(OWN), ('external write', path)
    if event in ('os.rename', 'os.remove', 'os.rmdir', 'os.mkdir'):
        for p in args[:2] if event == 'os.rename' else args[:1]:
            assert Path(p).resolve().is_relative_to(OWN), (event, p)
    assert event not in ('subprocess.Popen', 'os.system', 'socket.connect', 'socket.bind'), event
sys.addaudithook(guard)

import json
import hashlib
import time
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

T = Q(1, 10**8)
QL, QU = Q(109, 2000), Q(11, 200)
def canon(x): return json.dumps(x, sort_keys=True, separators=(',', ':')).encode()
def sha(x): return hashlib.sha256(x).hexdigest()
def identity(p):
    h = hashlib.sha256(); n = 0
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''):
            h.update(b); n += len(b)
    return dict(bytes=n, sha256=h.hexdigest())
def load(p): return json.loads(p.read_text())
def save(name, obj):
    p = OWN/name
    temp = p.with_suffix(p.suffix+'.tmp')
    temp.write_text(json.dumps(obj, sort_keys=True, indent=2)+'\n')
    temp.replace(p)
def link(prev, x): return sha(bytes.fromhex(prev)+canon(x))
def area(z):
    a,b,l,r = map(Q,z[:4]); return (b-a)*(r-l)
def cube_up(x):
    n,d = x.numerator*10**36, x.denominator
    a,b=0,10**12
    while a<b:
        m=(a+b)//2
        if m**3*d >= n: b=m
        else: a=m+1
    assert a**3*d>=n and (a==0 or (a-1)**3*d<n)
    return Q(a,10**12)
def derivative(a,b):
    x,y=cube_up(b),cube_up(1-a)
    A,B=y*y-x*x,y-x
    z=(QU-a)/(1-2*a)
    f1=A*y-B*x*x-2*A*B*z
    f2=B*y*y-A*x-2*A*B*z
    assert x<y and A>0 and B>0 and 0<=z<Q(1,2) and f1>0 and f2>0
    return Q(9,4*4097)*(-Q(1056,273)+272-(256*f1+16*f2)/(1-2*a))

def source_bindings():
    seal=load(PARENT/'seal.json')
    checked={}
    def check(p, expected):
        actual=identity(p)
        assert actual=={k:expected[k] for k in ('bytes','sha256')},str(p)
        checked[str(p)]=actual
    for n,e in seal['artifacts'].items(): check(PARENT/n,e)
    src=load(PARENT/'source-check.json')
    assert src['theory_pin']=='34b900aec76f4bb7ce3b52ea43657c10575ca253'
    assert src['pr393']['state']=='MERGED' and src['retained_independent_validation_matches']
    for n,e in src['local_inputs'].items(): check(OLD/n,e)
    theory=Path('/Users/macstudio/omega/trureturing-source-theories')
    for n,e in src['exact_git_objects_read'].items():
        data=(theory/n).read_bytes()
        assert len(data)>=e['bytes'] and sha(data[:e['bytes']])==e['sha256']
        prefix=e['inherited_prefix']
        assert sha(data[:prefix['bytes']])==prefix['sha256']
        checked[str(theory/n)]={'bound_prefix_bytes':e['bytes'],'bound_prefix_sha256':e['sha256'],'current_bytes':len(data)}
    base=load(FOLLOW/'resume-0545-base.json')
    up=load(FOLLOW/'resume-0545-physical-upgrade.json')
    for n,e in base['immutable_inputs'].items(): check(FOLLOW/n,e)
    for n,e in up['manifest'].items(): check(FOLLOW/n,e)
    approved=ANCHOR/'next-wu-0545-physical-realizability-20261204'
    for n,e in up['approval']['approved_sources'].items(): check(approved/n,e)
    independent=load(approved/'independent/result.json')['conclusion']
    assert independent['verdict']=='approve'
    assert independent['status']=='PASS_INDEPENDENT_AUDIT_AND_EXACT_REPLAY'
    assert independent['replay']['exit_code']==0 and independent['replay']['recursive_mathematical_match']
    assert independent['separate_arithmetic']['exit_code']==0
    for n,e in independent['original_evidence']['files'].items(): check(Path(n),e)
    author=load(OLD/'sharp-validation.json'); other=load(OLD/'independent-sharp/validator.stdout.json')
    omit={'elapsed_seconds_display_only','maximum_resident_set_size_platform_units'}
    assert {k:v for k,v in author.items() if k not in omit}=={k:v for k,v in other.items() if k not in omit}
    assert author['status']=='PASS'
    historic=load(FOLLOW/'resume-0545-receipt.json')
    encoded=(json.dumps(up['base_active'],sort_keys=True,indent=2)+'\n').encode()
    assert dict(bytes=len(encoded),sha256=sha(encoded))==historic['artifacts']['resume-0545-active.json']
    n=up['base_parent_journal']['bytes']
    with (FOLLOW/'resume-0545-parents.jsonl').open('rb') as f: data=f.read(n)
    assert dict(bytes=n,sha256=sha(data))==up['base_parent_journal']==historic['artifacts']['resume-0545-parents.jsonl']
    for n in ('certify_obstacle_0545.py','obstacle-0545.json','proof-0545.txt'):
        check(FOLLOW/n,historic['artifacts'][n])
    save('bindings.json',dict(status='PASS',checked=checked,old_active_exact_bytes=True,old_parent_journal_exact_prefix=True,network_or_git_authentication=False))
    return base,up

def old_partition():
    primary=load(OLD/'sharp-receipt.json')
    h=hashlib.sha256(); part=hashlib.sha256(); keptdigest=hashlib.sha256()
    end=Q(0); count=0; strips=0; failures=[]; kept=0; minimum=None; methods=Counter(); areas={}
    with (OLD/'sharp-partition-0550.jsonl').open('rb') as f:
        raw=next(f);h.update(raw);header=json.loads(raw)
        assert header==dict(schema=1,q=['11/200','57/1000'],code_sha256=sha((OLD/'sharp_replay.py').read_bytes()+(OLD/'fast_log.py').read_bytes()))
        chain=sha(json.dumps(header,sort_keys=True).encode())
        for raw in f:
            h.update(raw); row=json.loads(raw); c=row.pop('chain')
            chain=sha(bytes.fromhex(chain)+json.dumps(row,sort_keys=True).encode()); assert c==chain
            a,b=map(Q,row['s']); assert a==end<b<=Q(23,1000)
            D=max(Q(0),derivative(a,b)); v=Q(0)
            for j,(ls,rs,fs,depth,detail) in enumerate(row['cover']):
                l,r,floor=map(Q,(ls,rs,fs)); assert l==v<r<=1 and floor>Q(11,10**8)
                method=detail['method']; assert method in ('tilted_dual','variable_warm','joint_energy','cold_original_1','cold_original_2')
                M=max(D,Q(1,40)) if method=='joint_energy' else D
                if method=='joint_energy': assert b<=Q(3,1000) and 0<=Q(detail['gain'])<=2
                if method.startswith('cold_original'): M=Q(0)
                transported=floor-M*(QU-QL)
                if transported>T:
                    kept+=1; minimum=transported if minimum is None else min(minimum,transported)
                    keptdigest.update(canon([str(a),str(b),ls,rs,str(transported)]))
                else: failures.append((strips,j,a,b,l,r,detail))
                part.update(json.dumps([str(a),str(b),ls,rs,fs,detail],sort_keys=True).encode()+b'\n')
                methods[method]+=1; areas[method]=areas.get(method,Q(0))+(b-a)*(r-l)
                count+=1;v=r
            assert v==1; end=b;strips+=1
    assert end==Q(23,1000) and sum(areas.values())==end
    assert count==58907 and strips==2751 and kept==31552 and len(failures)==27355
    assert h.hexdigest()==primary['journal_sha256'] and chain==primary['journal_chain'] and part.hexdigest()==primary['partition_sha256']
    assert dict(methods)==primary['accepted_tiles_by_method']
    assert {k:str(v) for k,v in areas.items()}==primary['exact_sv_area_by_method']
    save('old-partition.json',dict(status='PASS',rectangles=count,strips=strips,kept=kept,failed=len(failures),minimum_preserved=str(minimum),preserved_digest=keptdigest.hexdigest(),journal_sha256=h.hexdigest(),partition_sha256=part.hexdigest(),inherited_floors_replayed=False))
    return failures,minimum

def children(node):
    a,b,l,r=map(Q,node[:4]);d=node[4]
    if b-a>(r-l)/1000:
        m=(a+b)/2;z=[(m,b,l,r,d+1),(a,m,l,r,d+1)]
    else:
        m=(l+r)/2;z=[(a,b,m,r,d+1),(a,b,l,m,d+1)]
    return [[str(x) for x in q[:4]]+[q[4]] for q in z]

def consume(stack, cell):
    target=cell['s']+cell['v']; a,b,l,r=map(Q,target)
    assert a<b and l<r
    while stack and stack[-1][:4]!=target:
        n=stack.pop();sa,sb,vl,vr=map(Q,n[:4])
        assert sa<=a<b<=sb and vl<=l<r<=vr and n[4]<64
        stack.extend(children(n))
    assert stack and stack[-1][:4]==target
    return stack.pop()[4]

def root(proof):
    e=Q(proof['cap'])-2; rho=None; prior=None;excluded=False
    for j,step in enumerate(proof['records']):
        assert step['step']==j
        r=step['root']; A,B,d,K=map(Q,[r[k] for k in ('A','B','d0','K')])
        assert A>0 and B>=0 and d>0 and K>0 and Q(r['excess'])==e>=0
        H=d+K*B*B;m=K*A*A*d/H
        assert Q(r['H'])==H and Q(r['minimum'])==m
        if r['case']=='strict_minimum_exclusion':
            assert e<m and Q(r['gap'])==m-e;excluded=True
            assert j==len(proof['records'])-1;break
        assert e>=m
        x=Q(r['x_upper']); assert x>=0 and x*10**12==(x*10**12).__floor__()
        if B==0: assert r['case']=='zero_B' and d*x*x>=e-K*A*A
        elif e<d*A*A/(B*B):
            assert r['case']=='positive_part_root' and H*x>=K*A*B
            assert (H*x-K*A*B)**2>=H*e-K*d*A*A
        else: assert r['case']=='zero_positive_part_root' and d*x*x>=e
        rho=x*x if rho is None else min(rho,x*x);assert Q(step['rho'])==rho
        g=list(map(Q,step['completed_gain']));beta=list(map(Q,step['beta']));eps=list(map(Q,step['epsilon']))
        assert 0<beta[0]<=beta[1] and 0<=eps[0]<=eps[1]<Q(1,2) and 0<g[0]<=g[1]
        if g[0]>e:
            excluded=True;assert j==len(proof['records'])-1
    if proof['excluded']: assert excluded or Q(proof['gain'])>e
    else: assert not excluded and rho is not None and Q(proof['rho'])==rho

def cell_structure(cell):
    assert Q(cell['floor'])>T
    core={k:cell[k] for k in ('s','v','floor','method','energy')}
    assert sha(canon(core))==cell['certificate_sha256']
    obj=cell['energy']; stats=Counter()
    if obj and 'physical_all_energy_gain' in obj:
        g=obj['physical_all_energy_gain']; assert g['s']==cell['s'] and g['v']==cell['v']
        assert Q(g['gain'])>=Q(g['inherited'])>=0
        for rec in g['records']:
            if 'accepted' in rec: assert 0<=Q(rec['accepted'])<=Q(rec['cap'])-2 and len(rec['certificate_sha256'])==64
        obj=obj['energy_partition']
        if obj: assert Q(obj['start'])==2+Q(g['gain'])
    if obj:
        start,end=Q(obj['start']),Q(obj['end']);assert 2<=start<end<=4 and obj['original_4_tail_included']
        physical={tuple(z['energy']):z for z in obj['physical_records']}
        assert len(physical)==len(obj['physical_records'])
        prev=start;floors=[Q(obj['tail_lower'])];used=set()
        for ka,kb,fs,method,depth in obj['bins']:
            assert Q(ka)==prev<Q(kb)<=end
            stats['energy_bins']+=1;stats[method]+=1
            if method in ('physical_exclusion','confined_physical_signed'):
                rec=physical[(ka,kb)];used.add((ka,kb))
                assert rec['kind']==method and Q(rec['proof']['cap'])==Q(kb)
                root(rec['proof'])
                assert rec['proof']['excluded']==(method=='physical_exclusion')
                if fs is not None: assert Q(fs)<=Q(rec['floor'])
            if method=='physical_exclusion': assert fs is None
            else: assert Q(fs)>T;floors.append(Q(fs))
            prev=Q(kb)
        assert used==set(physical) and prev==end and Q(cell['floor'])<=min(floors) and min(floors)>T
        a,b,l,r=map(Q,cell['s']+cell['v']); assert a>0 and l>0
    return core,stats

def stream_partition(failures,base,up,keptmin):
    old=up['base_active']; assert old['next_failure_index']==6233 and old['active']['accepted_leaves']==1527
    prefix_pending=old['active']['pending'];z=failures[6233]
    assert sum(map(area,prefix_pending))+Q(old['active']['accepted_area'])==(z[3]-z[2])*(z[5]-z[4])
    # Reconstruct the accepted DFS prefix as the exact complement of the saved stack.
    # Numeric claims in that prefix remain inherited and are never evaluated.
    whole=[[str(x) for x in z[2:6]]+[0]]; remaining=list(reversed(prefix_pending))
    # Disjoint dyadic tree membership plus exact area verifies the saved unresolved cells.
    def key(n):return tuple(n[:4])
    assert len(set(map(key,prefix_pending)))==len(prefix_pending)
    for i,n in enumerate(prefix_pending):
        a,b,l,r=map(Q,n[:4]);assert z[2]<=a<b<=z[3] and z[4]<=l<r<=z[5]
        for other in prefix_pending[:i]:
            c,d,t,u=map(Q,other[:4]);assert min(b,d)<=max(a,c) or min(r,u)<=max(l,t)
    parent='00'*32;leaf=old['engine']['leaf_chain'];h=hashlib.sha256();index=6215
    count=0;new_area=Q(0);minimum=None;stats=Counter();methods=Counter();maxdepth=0
    for line in (FOLLOW/'resume-0545-parents.jsonl').open('rb'):
        h.update(line); row=json.loads(line); supplied=row.pop('chain');assert row['failure_index']==index
        assert row['checkpoint_after']['parent_chain']==parent
        parent=link(parent,row);assert parent==supplied
        z=failures[index]; assert row['parent_id']==list(z[:2])
        assert row['s']==[str(x) for x in z[2:4]] and row['v']==[str(x) for x in z[4:6]]
        assert Q(row['accepted_area'])==(z[3]-z[2])*(z[5]-z[4])
        assert row['checkpoint_after']['next_failure_index']==index+1 and row['checkpoint_after']['active'] is None
        if index==6232: assert parent==old['parent_chain']
        if index>=6233:
            stack=[list(n) for n in (prefix_pending if index==6233 else [[str(x) for x in z[2:6]]+[0]])]
            eng=row['checkpoint_after']['engine'];assert eng['current_physical_parent']==index
            pa=Q(0);n=0
            for cell in eng['new_accepted_cells']:
                maxdepth=max(maxdepth,consume(stack,cell)); core,ss=cell_structure(cell);stats.update(ss)
                leaf=link(leaf,core);pa+=area(cell['s']+cell['v']);n+=1;count+=1
                methods[cell['method']]+=1
                minimum=Q(cell['floor']) if minimum is None else min(minimum,Q(cell['floor']))
            assert not stack
            assert pa==(z[3]-z[2])*(z[5]-z[4])-(Q(old['active']['accepted_area']) if index==6233 else 0)
            assert n+(1527 if index==6233 else 0)==row['accepted_leaves']
            assert leaf==eng['leaf_chain']==row['leaf_chain'];new_area+=pa
        index+=1
    state=load(FOLLOW/'resume-0545-active.json');slab=load(FOLLOW/'slab-109_2000.json')
    assert index==len(failures)==state['next_failure_index']==27355 and state['active'] is None
    assert parent==state['parent_chain'] and leaf==state['engine']['leaf_chain']
    assert state['algorithm_manifest']==up['manifest'] and state['generated_tile_sha256']==up['generated_tile_sha256']
    assert slab['status']=='PASS' and slab['closed_q']==['109/2000','11/200'] and Q(slab['strict_delta_margin'])==T
    assert slab['parent_journal']==identity(FOLLOW/'resume-0545-parents.jsonl')
    assert h.hexdigest()==slab['parent_journal']['sha256']
    assert slab['base_checkpoint']==identity(FOLLOW/'resume-0545-base.json')
    assert slab['completed_old_rectangles']==slab['failed_old_rectangles']==27355
    assert slab['unchanged_transport_rectangles']==31552
    assert slab['replacement_digests']['new_parent_chain']==parent and slab['replacement_digests']['new_leaf_chain']==leaf
    assert count==state['engine']['work']['accepted_spatial_cells']-old['engine']['work']['accepted_spatial_cells']
    assert stats['physical_exclusion']==state['engine']['physical_stats']['accepted_empty_bins']
    assert stats['confined_physical_signed']==state['engine']['physical_stats']['accepted_confined_signed_bins']
    overall=min(Q(base['minimum_inherited_replacements']),Q(old['engine']['minimum']),minimum)
    assert Q(slab['replacement_minimum'])==overall>T
    report=dict(status='PASS',complete=True,closed_q=[str(QL),str(QU)],old_rectangles=58907,preserved_rectangles=31552,replacement_parents=27355,previous_completed_parents=6233,previous_partial_leaves=1527,new_completed_parents=index-6233,new_leaves=count,new_methods=dict(methods),new_stats=dict(stats),new_sv_area=str(new_area),new_qsv_volume=str(new_area/2000),new_minimum=str(minimum),inherited_replacement_minimum=str(overall),minimum_preserved_transport=str(keptmin),global_minimum_stored_floor=str(min(keptmin,overall)),global_excess_above_target=str(min(keptmin,overall)-T),final_parent_chain=parent,final_leaf_chain=leaf,max_new_depth=maxdepth,streaming=True,accepted_prefix_numerically_replayed=False)
    save('partition-replay.json',report)
    print(json.dumps(report,sort_keys=True),flush=True)
    return report

def replay_new(failures,up):
    sys.path.insert(0,str(FOLLOW));os.chdir(FOLLOW)
    import certificate as C
    import physical0545 as P
    import centered as A
    import resume_0545_physical as D
    import resume_0545 as S
    assert P.approval()==up['approval']
    assert sha(D.source.encode())==up['generated_tile_sha256'] and sha(D.run_source.encode())==up['run_source_sha256']
    assert C.formula_source.count('zz=bridge_product(s,u,ebar,tau0)+s/2')==1
    C.R.Q0,C.R.Q1=QL,QU
    # Fresh large-domain derivative is independent of all saved floors.
    deriv=C.P.interval_cap_namespace()['sharp_cold_formula'](0,Q(3,1000),0,1,Q(27,500),Q(57,1000),2,C.I(2,4),True)
    assert deriv.hi*40<C.SCALE
    large_energy=C.R.THETA/3-C.R.AU*C.R.SC*(1+C.R.logs(1/C.R.SC)[1])
    assert min(large_energy,Q(72,512125))>T
    @lru_cache(maxsize=8192)
    def cold(a,b):
        x,_=C.R.cold_cell(a,b);return x,x+C.R.dual_correction_lower(a)
    counts=Counter();minimum=None;start=time.monotonic();notice=start
    samples={};digest=hashlib.sha256()
    for line in (FOLLOW/'resume-0545-parents.jsonl').open('rb'):
        row=json.loads(line);index=row['failure_index']
        if index<6233:continue
        parent_gain=Q(failures[index][-1].get('gain','0'))
        for cell in row['checkpoint_after']['engine']['new_accepted_cells']:
            a,b,l,r=map(Q,cell['s']+cell['v']); obj=cell['energy'];gain=parent_gain
            cc,raw=cold(a,b);corr,recovery=C.R.entropy_warm_lower(a,b,l,r)
            baseline=cc+corr;ulow=a*(1-a)*l
            def warm(k):return baseline+C.R.THETA*(k-2)*ulow
            if obj and 'physical_all_energy_gain' in obj:
                g=obj['physical_all_energy_gain']; assert Q(g['inherited'])==parent_gain
                gain,records=P.gain(a,b,l,r,parent_gain,True)
                assert gain==Q(g['gain']) and records==g['records']
                assert g['physical_improvement']==any('accepted' in z and Q(z['accepted'])>Q(z['prior_gain']) for z in records)
                counts['physical_gains']+=1;obj=obj['energy_partition']
                if g['physical_improvement'] and 'gain' not in samples:samples['gain']=dict(parent=index,cell=cell)
            method=cell['method'];floor=Q(cell['floor'])
            if method=='tilted_dual_endpoint':value=raw
            elif method in ('warm_all_energy','refreshed_warm_all_energy'):value=warm(2+gain)
            else:
                assert method=='finite_energy_plus_warm_tail' and obj
                assert Q(obj['start'])==2+gain
                tail=warm(Q(obj['end']));assert C.R.floor24(tail)==Q(obj['tail_lower']) and tail>T
                dd=C.signed(a,b,l,r,QL,QU,2,C.I(2,4),True)
                mono=dd.lo>=0
                assert obj['derivative']==(dd.show() if mono else 'direct closed q interval')
                physical={tuple(z['energy']):z for z in obj['physical_records']}
                vals=[Q(obj['tail_lower'])]
                for ka0,kb0,fs,met,depth in obj['bins']:
                    ka,kb=Q(ka0),Q(kb0)
                    if met=='warm_bin':val=warm(ka)
                    elif met=='bridge_signed':
                        bd=C.signed(a,b,l,r,QL,QL if mono else QU,ka,kb)
                        val=Q(bd.lo,C.SCALE)+recovery
                        if C.R.floor24(val)<Q(fs):
                            val=max(val,A.lower(a,b,l,r,QL,QL if mono else QU,ka,kb));counts['centered_bins']+=1
                    else:
                        assert met in ('physical_exclusion','confined_physical_signed')
                        rec=physical[(ka0,kb0)];proof=P.confine(a,b,l,r,kb)
                        assert proof==rec['proof']
                        counts['physical_proofs']+=1
                        if met=='physical_exclusion':
                            assert proof['excluded'];counts['excluded_bins']+=1
                            samples.setdefault('exclusion',dict(parent=index,cell=cell,record=rec))
                            continue
                        assert not proof['excluded'];rho=Q(proof['rho'])
                        pd=P.confined_signed(a,b,l,r,QL,QU,ka,kb,rho,True)
                        assert pd.show()==rec['q_derivative']
                        bd=P.confined_signed(a,b,l,r,QL,QL if pd.lo>=0 else QU,ka,kb,rho)
                        val=Q(bd.lo,C.SCALE);assert val==Q(rec['floor'])
                        samples.setdefault('confined',dict(parent=index,cell=cell,record=rec))
                        counts['confined_bins']+=1
                    assert C.R.floor24(val)>=Q(fs)>T,(index,met,fs,str(val))
                    vals.append(Q(fs));counts['positive_bins']+=1
                value=min(vals)
            assert C.R.floor24(value)>=floor>T,(index,method,str(value),cell['floor'])
            counts['leaves']+=1;minimum=floor if minimum is None else min(minimum,floor)
            digest.update(canon([index,cell['certificate_sha256']]))
            if time.monotonic()-notice>=30:
                p=dict(status='IN_PROGRESS',last_parent=index,counts=dict(counts),elapsed_seconds=time.monotonic()-start)
                save('arithmetic-progress.json',p);print(json.dumps(p),flush=True);notice=time.monotonic()
    report=dict(status='PASS',scope='all new accepted leaves after saved physical upgrade; no old accepted prefix replay',counts=dict(counts),minimum=str(minimum),leaf_binding_digest=digest.hexdigest(),original_signed_derivative=deriv.show(),large_energy_floor=str(large_energy),large_s_floor='72/512125',elapsed_seconds=time.monotonic()-start,author_evaluator_direct_replay=True,main_worker_or_search_executed=False,separate_arithmetic_backend=False)
    save('challenge-samples.json',samples);save('arithmetic-replay.json',report)
    print(json.dumps(report,sort_keys=True),flush=True)

if __name__=='__main__':
    base,up=source_bindings()
    failures,keptmin=old_partition()
    stream_partition(failures,base,up,keptmin)
    replay_new(failures,up)
