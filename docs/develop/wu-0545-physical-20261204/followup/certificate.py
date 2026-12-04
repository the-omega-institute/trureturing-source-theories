"""Failing-cell-only continuation of the accepted signed Wu partition.

CPython 3.12, exact rational acceptance, predecessor inputs read in place.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time
from functools import lru_cache
from fractions import Fraction as Q

sys.dont_write_bytecode = True
assert sys.version_info[:2] == (3, 12) and not sys.flags.optimize
ROOT = Path(__file__).resolve().parent
PARENT = ROOT.parent
spec = importlib.util.spec_from_file_location('transport_parent', PARENT / 'certificate.py')
P = importlib.util.module_from_spec(spec)
saved_argv = sys.argv[:]
sys.argv = [sys.argv[0]]
spec.loader.exec_module(P)
sys.argv = saved_argv
R = P.R
P.original_arithmetic()
I = R.I
SCALE = R.COLD.SCALE
Q0 = Q(11,200)
TARGET = Q(1,10**8)


def bridge_product(s,u,w,tau0):
    """Increasing-branch maximum over the SAME state's d=||F||^2 <= w."""
    b0 = 1-s-u
    t2 = tau0**2
    difference = 2*t2-2
    assert difference.lo > 0 and (b0-w).lo > 0
    assert (t2*b0-2*difference*w).lo >= 0
    return (w*(t2*b0-difference*w)/2).sqrt()


NS = P.interval_cap_namespace()
NS['bridge_product'] = bridge_product
formula_source = P.function_source('sharp_cold_formula')
before = 'zz=tau*(ebar/2).sqrt()+s/2'
after = 'zz=bridge_product(s,u,ebar,tau0)+s/2'
assert formula_source.count(before) == 1
formula_source = formula_source.replace(before, after)
exec(compile(formula_source,'<same-state bridge product only>','exec'),NS)
signed = NS['sharp_cold_formula']


def write(name, obj):
    path = ROOT / name
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(obj, sort_keys=True, indent=2) + '\n')
    tmp.replace(path)


def census():
    primary = json.loads((P.OLD / 'sharp-receipt.json').read_text())
    source = json.loads((PARENT / 'source-check.json').read_text())
    for name, expected in source['local_inputs'].items():
        assert P.identity(P.OLD / name) == expected
    assert source['pr393']['state'] == 'MERGED'
    qs = [Q(1099,20000), Q(549,10000), Q(109,2000)]
    reports = {str(q):dict(fail_positive=0, fail_margin_1e8=0,
                         fail_positive_by_method={}, fail_margin_by_method={},
                         inherited_energy_cells_in_failing_boxes=0,
                         inherited_signed_bins_in_failing_boxes=0) for q in qs}
    failed = {q:[] for q in qs}
    methods, areas = {}, {}
    bytehash = hashlib.sha256()
    partition = hashlib.sha256()
    end = Q(0)
    strips = tiles = 0
    with (P.OLD / 'sharp-partition-0550.jsonl').open('rb') as f:
        line = next(f)
        bytehash.update(line)
        header = json.loads(line)
        assert header == dict(schema=1, q=['11/200','57/1000'],
                              code_sha256=P.sha(P.SOURCE.encode()+(P.OLD/'fast_log.py').read_bytes()))
        chain = P.sha(json.dumps(header, sort_keys=True).encode())
        for line in f:
            bytehash.update(line)
            row = json.loads(line)
            supplied = row.pop('chain')
            chain = P.sha(bytes.fromhex(chain)+json.dumps(row,sort_keys=True).encode())
            assert chain == supplied
            a,b = map(Q,row['s'])
            assert a == end < b <= R.SC
            D = max(Q(0),P.universal_derivative_upper(a,b))
            vend = Q(0)
            for j,(ls,rs,fs,depth,detail) in enumerate(row['cover']):
                l,r,floor = Q(ls),Q(rs),Q(fs)
                assert l == vend < r <= 1 and floor > R.FLOOR
                method = detail['method']
                M = max(D,Q(1,40)) if method == 'joint_energy' else D
                if method.startswith('cold_original'):
                    M = Q(0)
                    sec = next(z for z in R.SECTORS if z[0] == method)
                    _,sa,sb,vl,vr,ql,qr,margin = sec
                    assert sa<=a<b<=sb and vl<=l<r<=vr and ql<=min(qs)<=Q0<=qr
                    assert floor == margin
                for q in qs:
                    lower = floor - M*(Q0-q)
                    report = reports[str(q)]
                    if lower <= 0:
                        report['fail_positive'] += 1
                        d = report['fail_positive_by_method']
                        d[method] = d.get(method,0)+1
                    if lower <= TARGET:
                        report['fail_margin_1e8'] += 1
                        d = report['fail_margin_by_method']
                        d[method] = d.get(method,0)+1
                        report['inherited_energy_cells_in_failing_boxes'] += detail.get('energy_cells',0)
                        report['inherited_signed_bins_in_failing_boxes'] += detail.get('cold_energy_cells',0)
                        failed[q].append((strips,j,a,b,l,r,floor,M,detail))
                methods[method] = methods.get(method,0)+1
                areas[method] = areas.get(method,Q(0))+(b-a)*(r-l)
                partition.update(json.dumps([str(a),str(b),ls,rs,fs,detail],sort_keys=True).encode()+b'\n')
                vend = r
                tiles += 1
            assert vend == 1
            end = b
            strips += 1
    assert end == R.SC and sum(areas.values()) == R.SC
    assert bytehash.hexdigest() == primary['journal_sha256']
    assert chain == primary['journal_chain']
    assert partition.hexdigest() == primary['partition_sha256']
    assert strips == primary['accepted_s_cells'] and tiles == primary['accepted_v_tiles']
    assert methods == primary['accepted_tiles_by_method']
    assert {k:str(v) for k,v in areas.items()} == primary['exact_sv_area_by_method']
    report = dict(status='PASS',old_rectangles=tiles,old_s_strips=strips,
                  convention='fail means transported lower <= stated target; all closed endpoints',
                  derivative_upper='max(0,D_ab,1/40) for joint_energy; max(0,D_ab) for other variable methods; 0 for inherited sectors',
                  q_results=reports,journal_sha256=bytehash.hexdigest(),
                  journal_chain=chain,partition_sha256=partition.hexdigest())
    write('transport-counts.json',report)
    return failed, report


class Replay:
    def __init__(self,q,cells):
        self.q,self.cells = q,cells
        self.work = dict(old_failing_rectangles=len(cells),tested_spatial_cells=0,
                         signed_interval_evaluations=0,derivative_evaluations=0,
                         accepted_spatial_cells=0,accepted_energy_bins=0,
                         spatial_splits=0,domain_failures=0)
        # Derived from actual failures, with room to refine their energy cells.
        inherited = sum(z[-1].get('energy_cells',0) for z in cells)
        nonenergy = sum(z[-1]['method']!='joint_energy' for z in cells)
        self.budget = 8*inherited+128*nonenergy
        self.digest = hashlib.sha256()
        self.minimum = None
        self.methods = {}
        self.max_depth = 0
        self.last_progress = time.monotonic()
        R.Q0,R.Q1 = q,Q0

    @lru_cache(maxsize=8192)
    def cold(self,a,b):
        c,_ = R.cold_cell(a,b)
        return c,c+R.dual_correction_lower(a)

    def accept(self,a,b,l,r,value,method,energy=None):
        assert value > TARGET
        self.minimum = value if self.minimum is None else min(self.minimum,value)
        self.methods[method] = self.methods.get(method,0)+1
        self.digest.update(json.dumps([str(x) for x in (a,b,l,r,value)]+[method,energy],
                                      sort_keys=True).encode()+b'\n')

    def tile(self,a,b,l,r,gain):
        self.work['tested_spatial_cells'] += 1
        cold,raw = self.cold(a,b)
        if raw > TARGET:
            self.accept(a,b,l,r,R.floor24(raw),'tilted_dual_endpoint')
            return True
        correction,recovery = R.entropy_warm_lower(a,b,l,r)
        baseline = cold+correction
        ulow = a*(1-a)*l
        def warm(k):
            return baseline+R.THETA*(k-2)*ulow
        start = 2+gain
        if warm(start) > TARGET:
            self.accept(a,b,l,r,R.floor24(warm(start)),'warm_all_energy')
            return True
        if warm(Q(4)) <= TARGET:
            return False
        # Every finite signed bin is below E=4u. The warm tail includes 4.
        try:
            self.work['derivative_evaluations'] += 1
            derivative = signed(a,b,l,r,self.q,Q0,2,I(2,4),True)
            monotone = derivative.lo >= 0
        except (AssertionError,ZeroDivisionError):
            self.work['domain_failures'] += 1
            monotone = False
        todo = [(start,Q(4),0)]
        accepted = []
        while todo:
            ka,kb,depth = todo.pop()
            value = warm(ka)
            method = 'warm_bin'
            if value <= TARGET:
                self.work['signed_interval_evaluations'] += 1
                if self.work['signed_interval_evaluations'] > self.budget:
                    raise RuntimeError('actual-failing-cell replay budget reached')
                try:
                    bound = signed(a,b,l,r,self.q,self.q if monotone else Q0,ka,kb)
                    candidate = Q(bound.lo,SCALE)+recovery
                    if candidate > value:
                        value,method = candidate,'bridge_signed'
                except (AssertionError,ZeroDivisionError):
                    self.work['domain_failures'] += 1
            if value > TARGET:
                accepted.append((ka,kb,R.floor24(value),method,depth))
            elif depth < 12:
                mid = (ka+kb)/2
                todo.extend([(mid,kb,depth+1),(ka,mid,depth+1)])
            else:
                return False
        accepted.sort()
        end = start
        for ka,kb,value,method,depth in accepted:
            assert ka == end and value > TARGET
            end = kb
        assert end == 4
        bins = [[str(ka),str(kb),str(value),method,depth] for ka,kb,value,method,depth in accepted]
        minimum = min([value for _,_,value,_,_ in accepted]+[R.floor24(warm(Q(4)))])
        self.accept(a,b,l,r,minimum,'finite_energy_plus_warm_tail',
                    dict(start=str(start),end='4',bins=bins,tail_lower=str(R.floor24(warm(Q(4)))),
                         derivative=derivative.show() if monotone else 'direct closed q interval'))
        self.work['accepted_energy_bins'] += len(accepted)
        return True

    def run(self):
        records=[]
        for index,cell in enumerate(self.cells):
            strip,tile,a,b,l,r,oldfloor,M,detail = cell
            gain = Q(detail.get('gain','0'))
            # The original all-energy gain on a parent also holds on children.
            todo=[(a,b,l,r,0)]
            area=Q(0)
            while todo:
                sa,sb,vl,vr,depth = todo.pop()
                self.max_depth = max(self.max_depth,depth)
                if self.tile(sa,sb,vl,vr,gain):
                    area += (sb-sa)*(vr-vl)
                    self.work['accepted_spatial_cells'] += 1
                else:
                    assert depth < 22, ('residual',cell,sa,sb,vl,vr)
                    self.work['spatial_splits'] += 1
                    if sb-sa > (vr-vl)/1000:
                        mid=(sa+sb)/2
                        todo.extend([(mid,sb,vl,vr,depth+1),(sa,mid,vl,vr,depth+1)])
                    else:
                        mid=(vl+vr)/2
                        todo.extend([(sa,sb,mid,vr,depth+1),(sa,sb,vl,mid,depth+1)])
            assert area == (b-a)*(r-l)
            records.append([strip,tile])
            now = time.monotonic()
            if now-self.last_progress >= 30 or index+1 == len(self.cells):
                report=self.report(index+1,False)
                write('replay-progress.json',report)
                print(json.dumps(dict(completed=index+1,total=len(self.cells),
                                      **self.work)),flush=True)
                self.last_progress=now
        report=self.report(len(self.cells),True)
        write('slab-'+str(self.q).replace('/','_')+'.json',report)
        return report

    def report(self,completed,finished):
        return dict(status='PASS' if finished else 'IN_PROGRESS',closed_q=[str(self.q),str(Q0)],
                    strict_delta_margin=str(TARGET),failed_old_rectangles=len(self.cells),
                    completed_old_rectangles=completed,unchanged_transport_rectangles=58907-len(self.cells),
                    replacement_minimum=str(self.minimum),replacement_digest=self.digest.hexdigest(),
                    methods=self.methods,work=self.work,budget_signed_evaluations=self.budget,
                    maximum_spatial_depth=self.max_depth,formula_sha256=P.sha(formula_source.encode()),
                    arithmetic='original 16/24-term Fraction log series and outward fixed rational intervals',
                    inherited_gain_on_children=True,all_energy_tail_included=True,
                    all_complex_phases_ranks_and_multiplicities=True,
                    source_sha256=P.sha(Path(__file__).read_bytes()))


if __name__ == '__main__':
    started = time.monotonic()
    failed, report = census()
    print(json.dumps(report,indent=2),flush=True)
    if len(sys.argv)>1:
        q=Q(sys.argv[1])
        assert q in failed
        print(json.dumps(Replay(q,failed[q]).run(),indent=2),flush=True)
    print('elapsed_seconds_display_only',time.monotonic()-started,flush=True)
