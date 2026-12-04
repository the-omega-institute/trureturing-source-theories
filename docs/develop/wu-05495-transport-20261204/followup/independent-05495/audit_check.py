"""Single-process independent review of ONLY the completed .05495 slab.

The author journal is streamed in place, never copied. Reuse the audited
generator's arithmetic while independently checking its emitted subdivisions;
also use a separately implemented rational/AD formula for numerical spots.
"""
import ast
from collections import Counter
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import resource
import sys
import time

sys.dont_write_bytecode = True
assert sys.version_info[:2] == (3,12) and not sys.flags.optimize
HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent
qlo,qhi,target = Q(1099,20000),Q(11,200),Q(1,10**8)
started = time.monotonic()


def guard(event,args):
    if event in {'subprocess.Popen','os.system','os.posix_spawn','socket.connect','_thread.start_new_thread'}:
        raise AssertionError(('forbidden external execution, network, or thread',event))
    if event == 'open':
        path,mode,flags = args
        write = (mode and any(c in mode for c in 'wax+')) or (
            isinstance(flags,int) and flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC))
        if write and not isinstance(path,int):
            assert Path(path).resolve().is_relative_to(HERE),('external write',path)
    if event == 'os.rename':
        assert all(Path(p).resolve().is_relative_to(HERE) for p in args[:2])


sys.addaudithook(guard)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def identity(path):
    data = path.read_bytes()
    return dict(bytes=len(data),sha256=sha(data))


def load(path):
    return json.loads(path.read_text())


watched = [AUTHOR/n for n in ('proof.txt','certificate.py','verify.py','bridge.txt','slab-1099_20000.json')]
watched += [AUTHOR.parent/'independent'/n for n in ('audit.txt','audit_check.py','audit-receipt.json')]
before = {str(p):identity(p) for p in watched}
spec = importlib.util.spec_from_file_location('reviewed_certificate',AUTHOR/'certificate.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
R,P,I,SCALE = C.R,C.P,C.I,C.SCALE
C.ROOT = HERE
R.Q0,R.Q1 = qlo,qhi
import exact_reference as X

# Inherited inputs and provenance. No Git or remote request is executed.
seal = load(C.PARENT/'seal.json')
for name,record in seal['artifacts'].items():
    assert identity(C.PARENT/name) == {k:record[k] for k in ('bytes','sha256')}
evidence = load(C.PARENT/'source-check.json')
assert evidence['status'] == 'PASS' and evidence['theory_pin'] == '34b900aec76f4bb7ce3b52ea43657c10575ca253'
assert evidence['pr393']['state'] == 'MERGED'
assert evidence['pr393']['mergeCommit']['oid'] == 'b223ffd66948b78d89859f41b36f941ae2ca4885'
for name,record in evidence['local_inputs'].items():
    assert identity(P.OLD/name) == record
for name,record in evidence['exact_git_objects_read'].items():
    data = (P.THEORY/name).read_bytes()
    assert dict(bytes=len(data),sha256=sha(data)) == {k:record[k] for k in ('bytes','sha256')}
    assert identity(P.THEORY/name)['sha256'] == record['sha256']
    prefix = record['inherited_prefix']
    assert sha(data[:prefix['bytes']]) == prefix['sha256']
independent_receipt = load(C.PARENT/'independent'/'audit-receipt.json')
assert independent_receipt['status'] == 'PASS'
for path,record in independent_receipt['author_files_unchanged'].items():
    assert identity(Path(path)) == record
primary = load(P.OLD/'sharp-receipt.json')
old_author = load(P.OLD/'sharp-validation.json')
old_independent = load(P.OLD/'independent-sharp'/'validator.stdout.json')
omit = {'elapsed_seconds_display_only','maximum_resident_set_size_platform_units'}
assert {k:v for k,v in old_author.items() if k not in omit} == {k:v for k,v in old_independent.items() if k not in omit}
assert old_independent['status'] == primary['status'] == 'PASS'
expected = load(AUTHOR/'slab-1099_20000.json')
assert expected['closed_q'] == [str(qlo),str(qhi)]
assert expected['source_sha256'] == sha((AUTHOR/'certificate.py').read_bytes())
assert expected['formula_sha256'] == sha(C.formula_source.encode())
assert P.function_source('sharp_cold_formula').replace(
    'zz=tau*(ebar/2).sqrt()+s/2','zz=bridge_product(s,u,ebar,tau0)+s/2') == C.formula_source
assert C.formula_source.split('    dx=',1)[1] == P.function_source('sharp_cold_formula').split('    dx=',1)[1]

# Formal polynomial identities supporting the new same-state coupling.
def add(*ps):
    out = Counter()
    for p in ps:
        out.update(p)
    return {m:c for m,c in out.items() if c}


def neg(p):
    return {m:-c for m,c in p.items()}


def mul(p,q):
    out = Counter()
    for m,c in p.items():
        for n,d in q.items():
            out[tuple(a+b for a,b in zip(m,n))] += c*d
    return {m:c for m,c in out.items() if c}


a,b,y,one = [{m:1} for m in ((1,0,0),(0,1,0),(0,0,1),(0,0,0))]
aa_bb = add(mul(a,a),mul(b,b))
one_yy = add(one,neg(mul(y,y)))
a_by,b_ay = add(a,mul(b,y)),add(b,neg(mul(a,y)))
assert add(aa_bb,neg(mul(mul(a_by,a_by),one_yy))) == add(
    mul(mul(b_ay,b_ay),one_yy),mul(aa_bb,mul(mul(y,y),mul(y,y))))
tau2 = ((1+X.H(8).sqrt())/3)**2
delta2 = ((X.H(8).sqrt()-1)/3)**2
assert (tau2+delta2).lo <= 2 <= (tau2+delta2).hi
assert (tau2-delta2).lo > 0
# P(w)-P(d)=(w-d)(T*B-c*(w+d))/2, c=2*T-2.
T,B,w,d,one = [{m:1} for m in ((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(0,0,0,0))]
c = add(mul({(0,0,0,0):2},T),{(0,0,0,0):-2})
poly = lambda z: mul(z,add(mul(T,B),neg(mul(c,z))))
assert add(poly(w),neg(poly(d))) == mul(add(w,neg(d)),add(mul(T,B),neg(mul(c,add(w,d)))))
old_square_twice = mul(w,add(mul(T,B),mul(add({(0,0,0,0):2},neg(T)),w)))
assert add(old_square_twice,neg(poly(w))) == mul(T,mul(w,w))

# Independent journal classification and analytic transport, q=.05495 ONLY.
failed,kept = [],0
counts,areas,fail_methods = Counter(),{},Counter()
bytehash,partition,keep_digest = hashlib.sha256(),hashlib.sha256(),hashlib.sha256()
end,tiles,strips = Q(0),0,0
kept_min,kept_arg = None,None
inherited_bins = 0
max_joint_s = Q(0)
with (P.OLD/'sharp-partition-0550.jsonl').open('rb') as stream:
    line = next(stream)
    bytehash.update(line)
    header = json.loads(line)
    assert header == dict(schema=1,q=['11/200','57/1000'],code_sha256=sha(P.SOURCE.encode()+(P.OLD/'fast_log.py').read_bytes()))
    chain = sha(json.dumps(header,sort_keys=True).encode())
    for line in stream:
        bytehash.update(line)
        row = json.loads(line)
        supplied = row.pop('chain')
        chain = sha(bytes.fromhex(chain)+json.dumps(row,sort_keys=True).encode())
        assert chain == supplied
        a,b = map(Q,row['s'])
        assert a == end < b <= Q(23,1000) < qlo
        x,y = R.cube_up(b),R.cube_up(1-a)
        assert Q(0) <= x < y <= 1
        # Algebraically differentiate the two quadratic directed terms.
        A,B = y*y-x*x,y-x
        z = (qhi-a)/(1-2*a)
        f1p = A*(y-B*z)-B*(x*x+A*z)
        f2p = B*(y*y-A*z)-A*(x+B*z)
        assert A*B > 0 and f1p > 0 and f2p > 0 and Q(0) <= z < Q(1,2)
        D = Q(9,4*4097)*(-Q(1056,273)+272-(256*f1p+16*f2p)/(1-2*a))
        assert D == P.universal_derivative_upper(a,b)
        vend = Q(0)
        for j,(ls,rs,fs,depth,detail) in enumerate(row['cover']):
            l,r,floor = Q(ls),Q(rs),Q(fs)
            assert l == vend < r <= 1 and floor > Q(11,10**8)
            method = detail['method']
            assert method in {'tilted_dual','variable_warm','joint_energy','cold_original_1','cold_original_2'}
            M = max(Q(0),D,Q(1,40)) if method == 'joint_energy' else max(Q(0),D)
            if method.startswith('cold_original'):
                _,sa,sb,vl,vr,ql,qr,margin = next(t for t in R.SECTORS if t[0] == method)
                assert sa <= a < b <= sb and vl <= l < r <= vr and ql <= qlo < qhi <= qr
                assert floor == margin
                M = Q(0)
            if method == 'joint_energy':
                max_joint_s = max(max_joint_s,b)
            lower = floor-M*(qhi-qlo)
            if lower <= target:
                failed.append((strips,j,a,b,l,r,floor,M,detail))
                fail_methods[method] += 1
                inherited_bins += detail.get('energy_cells',0)
            else:
                kept += 1
                keep_digest.update(json.dumps([str(a),str(b),ls,rs,str(lower)]).encode()+b'\n')
                if kept_min is None or lower < kept_min:
                    kept_min,kept_arg = lower,[str(a),str(b),ls,rs,method,str(M)]
            counts[method] += 1
            areas[method] = areas.get(method,Q(0))+(b-a)*(r-l)
            partition.update(json.dumps([str(a),str(b),ls,rs,fs,detail],sort_keys=True).encode()+b'\n')
            vend,tiles = r,tiles+1
        assert vend == 1
        end,strips = b,strips+1
assert end == sum(areas.values()) == R.SC
assert strips == primary['accepted_s_cells'] == 2751 and tiles == primary['accepted_v_tiles'] == 58907
assert counts == primary['accepted_tiles_by_method']
assert {k:str(v) for k,v in areas.items()} == primary['exact_sv_area_by_method']
assert bytehash.hexdigest() == primary['journal_sha256']
assert chain == primary['journal_chain'] and partition.hexdigest() == primary['partition_sha256']
assert len(failed) == 12296 and kept == 46611 and inherited_bins == 119066
assert fail_methods == {'tilted_dual':45,'variable_warm':1746,'joint_energy':10505}
assert max_joint_s == Q(10607,4096000) < Q(3,1000)
old_derivative = P.interval_cap_namespace()['sharp_cold_formula'](0,Q(3,1000),0,1,Q(27,500),Q(57,1000),2,I(2,4),True)
assert old_derivative.hi*40 < SCALE
assert old_derivative.show() == load(C.PARENT/'continuation.json')['signed_derivative_enclosure']
assert kept_min > target
print(json.dumps(dict(stage='transport_verified',failed=len(failed),kept=kept,kept_minimum=str(kept_min))),flush=True)

# Observe EVERY new bridge call, including the derivative's interval cap.
bridge_calls,bridge_slack = 0,None
original_bridge = C.bridge_product
def checked_bridge(s,u,w,tau0):
    global bridge_calls,bridge_slack
    b0,t2 = 1-s-u,tau0**2
    assert w.lo >= 0 and (b0-w).lo > 0
    slack = t2*b0-2*(2*t2-2)*w
    assert slack.lo >= 0
    bridge_slack = slack.lo if bridge_slack is None else min(bridge_slack,slack.lo)
    bridge_calls += 1
    return original_bridge(s,u,w,tau0)
C.NS['bridge_product'] = checked_bridge

original_signed = C.signed
derivatives = {}
def checked_signed(a,b,l,r,qa,qb,ka,kb,derivative=False):
    assert qa == qlo and qb in {qlo,qhi}
    ans = original_signed(a,b,l,r,qa,qb,ka,kb,derivative)
    if derivative:
        assert qa == qlo and qb == qhi and ka == 2 and kb.show() == I(2,4).show()
        derivatives[(a,b,l,r)] = ans
    return ans
C.signed = checked_signed


def spatial_union(parent,leaves):
    """Independent exact sweep; area is NOT used as the coverage argument."""
    a,b,l,r = parent
    xs = sorted({a,b}|{x for A,B,L,R in leaves for x in (A,B)})
    assert xs[0] == a and xs[-1] == b
    for A,B in zip(xs,xs[1:]):
        intervals = sorted((L,R) for sa,sb,L,R in leaves if sa <= A and B <= sb)
        at = l
        for L,R in intervals:
            assert L == at < R <= r
            at = R
        assert at == r


class AuditReplay(C.Replay):
    def __init__(self):
        super().__init__(qlo,failed)
        self.bin_methods = Counter()
        self.min_start,self.max_start = None,None
        self.min_tail,self.tail_arg = None,None
        self.spots = []
        self.leaves = []
        self.parent_index = -1
        self.derivative_positive = 0
        self.derivative_direct = 0
        self.minimum_arg = None

    def accept(self,a,b,l,r,value,method,energy=None):
        pa,pb,pl,pr = self.parent
        assert pa <= a < b <= pb and pl <= l < r <= pr
        cold,raw = self.cold(a,b)
        if method == 'tilted_dual_endpoint':
            assert value == R.floor24(raw) > target and energy is None
        else:
            correction,recovery = R.entropy_warm_lower(a,b,l,r)
            baseline,ulow = cold+correction,a*(1-a)*l
            warm = lambda k: baseline+Q(71,156)*(k-2)*ulow
            if method == 'warm_all_energy':
                assert value == R.floor24(warm(2+self.gain)) > target and energy is None
            else:
                assert method == 'finite_energy_plus_warm_tail'
                assert l > 0 and a > 0 and ulow > 0
                assert Q(energy['start']) == 2+self.gain and Q(energy['end']) == 4
                at = 2+self.gain
                bins = energy['bins']
                deriv = derivatives[(a,b,l,r)]
                if deriv.lo >= 0:
                    assert energy['derivative'] == deriv.show()
                    self.derivative_positive += 1
                else:
                    assert energy['derivative'] == 'direct closed q interval'
                    self.derivative_direct += 1
                assert Q(energy['tail_lower']) == R.floor24(warm(4)) > target
                if self.min_tail is None or Q(energy['tail_lower']) < self.min_tail:
                    self.min_tail,self.tail_arg = Q(energy['tail_lower']),[str(x) for x in (a,b,l,r)]
                for j,(ks,kt,vs,meth,depth) in enumerate(bins):
                    ka,kb,floor = Q(ks),Q(kt),Q(vs)
                    assert at == ka < kb <= 4 and 2 <= ka and floor > target
                    assert meth in {'bridge_signed','warm_bin'} and isinstance(depth,int) and 0 <= depth <= 12
                    assert (kb-ka)*2**depth == 4-(2+self.gain)
                    if meth == 'warm_bin':
                        assert floor == R.floor24(warm(ka))
                    self.bin_methods[meth] += 1
                    at = kb
                assert at == 4
                assert value == min([Q(row[2]) for row in bins]+[Q(energy['tail_lower'])])
                self.min_start = min(self.min_start or 4,2+self.gain)
                self.max_start = max(self.max_start or 2,2+self.gain)
                # Select emitted bins across the entire failing-parent range.
                if self.parent_index % 521 == 0:
                    chosen = next((row for row in bins if row[3]=='bridge_signed'),None)
                    if chosen is not None:
                        self.spots.append((a,b,l,r,chosen,deriv.show(),self.parent_index))
        if self.minimum is None or value < self.minimum:
            self.minimum_arg = dict(cell=[str(x) for x in (a,b,l,r)],method=method,energy=energy)
        self.leaves.append((a,b,l,r))
        super().accept(a,b,l,r,value,method,energy)

    def run(self):
        last = time.monotonic()
        for index,cell in enumerate(self.cells):
            strip,tile,a,b,l,r,oldfloor,M,detail = cell
            self.parent_index = index
            self.parent,self.gain = (a,b,l,r),Q(detail.get('gain','0'))
            assert 0 <= self.gain < 2
            self.leaves = []
            todo = [(a,b,l,r,0)]
            while todo:
                sa,sb,vl,vr,depth = todo.pop()
                self.max_depth = max(self.max_depth,depth)
                previous_leaves = len(self.leaves)
                if self.tile(sa,sb,vl,vr,self.gain):
                    assert len(self.leaves) == previous_leaves+1
                    self.work['accepted_spatial_cells'] += 1
                else:
                    assert len(self.leaves) == previous_leaves and depth < 22
                    self.work['spatial_splits'] += 1
                    if sb-sa > (vr-vl)/1000:
                        mid = (sa+sb)/2
                        todo += [(mid,sb,vl,vr,depth+1),(sa,mid,vl,vr,depth+1)]
                    else:
                        mid = (vl+vr)/2
                        todo += [(sa,sb,mid,vr,depth+1),(sa,sb,vl,mid,depth+1)]
            spatial_union(self.parent,self.leaves)
            assert sum((sb-sa)*(vr-vl) for sa,sb,vl,vr in self.leaves) == (b-a)*(r-l)
            if time.monotonic()-last >= 30 or index+1 == len(self.cells):
                print(json.dumps(dict(stage='replacement_replay',completed=index+1,total=len(self.cells),work=self.work)),flush=True)
                last = time.monotonic()
        actual = self.report(len(self.cells),True)
        assert actual == expected,[(k,actual[k],expected.get(k)) for k in actual if actual[k] != expected.get(k)]
        C.write('replayed-slab-1099_20000.json',actual)
        return actual


replay = AuditReplay()
actual = replay.run()
assert bridge_calls == actual['work']['derivative_evaluations']+actual['work']['signed_interval_evaluations']
assert replay.derivative_positive+replay.derivative_direct == 12027
assert sum(replay.bin_methods.values()) == 140918
assert actual['work']['domain_failures'] == 0

# Exact independent high-precision / AD spots at corners, endpoints and centers.
# No author arithmetic is used in the reference formula in exact_reference.py.
minimum = replay.minimum_arg
row = next((z for z in minimum['energy']['bins'] if Q(z[2]) == replay.minimum),None)
assert row is not None and row[3] == 'bridge_signed'
a,b,l,r = map(Q,minimum['cell'])
replay.spots.append((a,b,l,r,row,derivatives[(a,b,l,r)].show(),'minimum'))
spot_results = []
for spot in replay.spots:
    a,b,l,r,row,deriv,parent_index = spot
    ka,kb,floor = map(Q,row[:3])
    correction,recovery = R.entropy_warm_lower(a,b,l,r)
    qb = qlo if Q(deriv[0]) >= 0 else qhi
    author_bound = original_signed(a,b,l,r,qlo,qb,ka,kb)
    assert floor == R.floor24(Q(author_bound.lo,SCALE)+recovery)
    for s,v,q,k in ((a,l,qlo,ka),(b,r,qhi,kb),((a+b)/2,(l+r)/2,(qlo+qhi)/2,(ka+kb)/2)):
        # The reference uses ka for TOTAL energy and kb for residual cap.
        ref = X.signed_point(s,v,q,ka,kb)
        assert floor <= ref.x.lo
        assert Q(deriv[0]) <= ref.dx.lo <= ref.dx.hi <= Q(deriv[1])
        # Also probe the energy-cap endpoints of the WHOLE derivative box.
        if parent_index == 'minimum':
            for cap in (Q(2),Q(4)):
                capref = X.signed_point(s,v,q,ka,cap)
                assert Q(deriv[0]) <= capref.dx.lo <= capref.dx.hi <= Q(deriv[1])
        spot_results.append(dict(parent=parent_index,s=str(s),v=str(v),q=str(q),
                                 ka=str(ka),kb=str(kb),accepted_floor=str(floor),
                                 independent_signed_plus_full_recovery=ref.x.show(),
                                 independent_automatic_q_derivative=ref.dx.show()))

# Independently repeat inherited parent gain calculations on the selected
# parent rectangles; no gain is inferred from child scalar attainability.
gain_spots = []
for index in sorted({z[-1] for z in replay.spots if isinstance(z[-1],int)}):
    _,_,a,b,l,r,_,_,detail = failed[index]
    if detail['method'] in {'joint_energy','variable_warm'}:
        fresh = R.joint_warm_gain(a,b,l,r)
        assert fresh == Q(detail['gain'])
        gain_spots.append(dict(parent=index,gain=str(fresh)))

large_energy = R.THETA/3-R.AU*R.entropy_upper(R.SC)
assert large_energy > Q(1,10**7) and Q(72,512125) > Q(1,10**7)
assert before == {str(p):identity(p) for p in watched}
global_minimum = min(kept_min,replay.minimum)
assert global_minimum > target
report = dict(status='PASS',verdict='approve',closed_q=[str(qlo),str(qhi)],
    strict_delta_margin=str(target),exact_minimum_stored_floor=str(global_minimum),
    strict_surplus=str(global_minimum-target),preserved_transport_minimum=str(kept_min),
    preserved_transport_minimizer=kept_arg,preserved_transport_digest=keep_digest.hexdigest(),
    replacement_minimum=str(replay.minimum),replacement_minimizer=minimum,
    replacement_digest=actual['replacement_digest'],replayed_slab_exact_match=True,
    original_journal_sha256=bytehash.hexdigest(),journal_chain=chain,partition_sha256=partition.hexdigest(),
    inherited_old_numeric_floors_not_replayed=True,inherited_independent_audit_verified=True,
    provenance='Current bytes match retained fixed-pin / merged-393 records; no new Git-object or remote read',
    failed_parent_counts_by_method=dict(fail_methods),failed_parents=len(failed),preserved_parents=kept,
    independent_spatial_sweep_every_parent=True,exact_energy_adjacency_every_emitted_bin=True,
    full_failing_cell_replay_work=actual['work'],all_energy_tail_count=12027,
    energy_bin_methods=dict(replay.bin_methods),finite_energy_start_range=[str(replay.min_start),str(replay.max_start)],
    finite_energy_end='4',minimum_warm_tail_floor=str(replay.min_tail),minimum_warm_tail_cell=replay.tail_arg,
    positive_derivative_finite_cells=replay.derivative_positive,direct_q_interval_finite_cells=replay.derivative_direct,
    all_new_bridge_uses_checked=bridge_calls,minimum_bridge_monotonicity_slack=str(Q(bridge_slack,SCALE)),
    original_signed_transport_derivative=old_derivative.show(),
    formal_cauchy_schwarz_polynomial_identity=True,formal_increasing_branch_identity=True,
    formal_improvement_tau_squared_w_squared_over_two=True,
    independent_40_decimal_64_term_log_automatic_derivative_spots=spot_results,
    independently_recomputed_inherited_gain_spots=gain_spots,
    all_complex_phases_eigenframes_multiplicities_and_joint_ranks=[1,2,3,4],
    q_is_cold_occupation_not_deformation=True,physical_signed_jump_and_total_energy_unchanged=True,
    scope='Conditional inherited physical theorems and accepted #393 numerical inputs; no kernel/official acceptance or full conjecture solution',
    replay_scope_only_q_1099_20000=True,one_process_one_cpu=True,
    author_files_unchanged=before,no_journal_copy_no_git_no_network_no_workers=True,
    elapsed_seconds_display_only=time.monotonic()-started,
    peak_rss_bytes_on_darwin=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
C.write('audit-receipt.json',report)
print(json.dumps(dict(status='PASS',receipt='audit-receipt.json',
                      exact_minimum_stored_floor=str(global_minimum),spots=len(spot_results),
                      elapsed_seconds_display_only=report['elapsed_seconds_display_only'])),flush=True)
