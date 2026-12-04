"""Resume .0545 after fixing its localized energy-resolution failure.

python3.12 -B extend.py
python3.12 -B extend.py --fresh-prefix  # optional exact prefix reproduction

The prefix contains a digest and aggregate evidence, never an old partition
copy. Both the original and refined algorithms are retained as source.
"""
import inspect
import json
from pathlib import Path
import sys
import textwrap
import time
from fractions import Fraction as Q

sys.dont_write_bytecode = True
import certificate as C

ROOT = Path(__file__).resolve().parent
QLOW = Q(109,2000)
PREFIX = ROOT/'prefix-0545.json'

# The first .0545 run reached an energy-resolution ceiling, not a negative
# certified sufficient expression. Keep the original prefix intact.
if not PREFIX.exists():
    progress=json.loads((ROOT/'replay-progress.json').read_text())
    assert progress['closed_q'] == ['109/2000','11/200']
    assert progress['completed_old_rectangles'] == 6138
    assert progress['source_sha256'] == C.P.sha((ROOT/'certificate.py').read_bytes())
    C.write(PREFIX.name,progress)

prefix=json.loads(PREFIX.read_text())
assert prefix['source_sha256'] == C.P.sha((ROOT/'certificate.py').read_bytes())

# Preserve the original implementation; declare precisely two refinements.
tile_source=textwrap.dedent(inspect.getsource(C.Replay.tile))
assert tile_source.count('elif depth < 12:') == 1
tile_source=tile_source.replace('elif depth < 12:','elif depth < 20:')
before='    if warm(Q(4)) <= TARGET:\n'
after='''    gain = max(gain, R.joint_warm_gain(a,b,l,r))
    start = 2+gain
    if warm(start) > TARGET:
        self.accept(a,b,l,r,R.floor24(warm(start)),'refreshed_warm_all_energy')
        return True
    if warm(Q(4)) <= TARGET:
'''
assert tile_source.count(before) == 1
tile_source=tile_source.replace(before,after)
namespace=dict(C.__dict__)
exec(compile(tile_source,'<failing cells: refreshed gain and finer energy>','exec'),namespace)


class Continued(C.Replay):
    tile=namespace['tile']

    def __init__(self,cells):
        self.full_cells=cells
        self.prefix_count=prefix['completed_old_rectangles']
        super().__init__(QLOW,cells[self.prefix_count:])
        self.full_budget=8*sum(z[-1].get('energy_cells',0) for z in cells)+128*sum(
            z[-1]['method']!='joint_energy' for z in cells)
        self.budget=self.full_budget-prefix['work']['signed_interval_evaluations']

    def report(self,completed,finished):
        result=super().report(completed,finished)
        suffix=dict(result)
        work={k:prefix['work'][k]+v for k,v in self.work.items()
              if k!='old_failing_rectangles'}
        work['old_failing_rectangles']=len(self.full_cells)
        methods=dict(prefix['methods'])
        for name,count in self.methods.items():
            methods[name]=methods.get(name,0)+count
        result.update(completed_old_rectangles=self.prefix_count+completed,
                      failed_old_rectangles=len(self.full_cells),
                      unchanged_transport_rectangles=58907-len(self.full_cells),
                      replacement_minimum=str(min(Q(prefix['replacement_minimum']),
                                                  self.minimum if self.minimum is not None else Q(1))),
                      replacement_digest=dict(prefix=prefix['replacement_digest'],
                                              suffix=self.digest.hexdigest()),
                      work=work,methods=methods,budget_signed_evaluations=self.full_budget,
                      maximum_spatial_depth=max(prefix['maximum_spatial_depth'],self.max_depth),
                      prefix_checkpoint=C.P.identity(PREFIX),prefix_count=self.prefix_count,
                      suffix_count=completed,refined_tile_source_sha256=C.P.sha(tile_source.encode()),
                      driver_sha256=C.P.sha(Path(__file__).read_bytes()),
                      refinements=['energy depth 12 -> 20','refresh proved all-energy gain on failing children'],
                      prefix_and_suffix_only=True,
                      work_scope='successful saved prefix plus resumed suffix; discarded ceiling exploration excluded')
        return result


def reproduce_prefix(cells):
    old_write=C.write
    try:
        C.write=lambda name,value:None
        result=C.Replay(QLOW,cells[:prefix['completed_old_rectangles']]).run()
    finally:
        C.write=old_write
    assert result['replacement_digest'] == prefix['replacement_digest']
    assert result['replacement_minimum'] == prefix['replacement_minimum']
    assert result['maximum_spatial_depth'] == prefix['maximum_spatial_depth']
    assert result['methods'] == prefix['methods']
    assert {k:v for k,v in result['work'].items() if k!='old_failing_rectangles'} == {
        k:v for k,v in prefix['work'].items() if k!='old_failing_rectangles'}
    print('EXACT PREFIX REPRODUCTION PASS',flush=True)


if __name__=='__main__':
    started=time.monotonic()
    failed,_=C.census()
    cells=failed[QLOW]
    if '--fresh-prefix' in sys.argv:
        reproduce_prefix(cells)
    result=Continued(cells).run()
    print(json.dumps(result,indent=2),flush=True)
    print('elapsed_seconds_display_only',time.monotonic()-started,flush=True)
