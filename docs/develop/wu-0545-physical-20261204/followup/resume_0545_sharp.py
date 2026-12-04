"""Resume the durable runner with stronger finite physical warm gains.

python3.12 -B resume_0545_sharp.py
The previous accepted parent/leaf chains and active pending tree are kept.
"""
import json
from pathlib import Path
import time
import certificate as C
import centered as A
import resume_0545 as S
import warm0545 as W

ROOT=Path(__file__).resolve().parent
UPGRADE=ROOT/'resume-0545-upgrade.json'
old_tile=S.tile_source
before='gain = max(gain, R.joint_warm_gain(a,b,l,r))'
after='gain = sharp_warm_gain(a,b,l,r,gain)'
assert old_tile.count(before)==1
source=old_tile.replace(before,after)
ns=dict(C.__dict__)
ns.update(centered_lower=A.lower,sharp_warm_gain=W.gain)
exec(compile(source,'<same signed centered floor, stronger finite physical warm gains>','exec'),ns)
S.tile_source=source
S.Engine.tile=ns['tile']


def main():
    manifest={name:C.P.identity(ROOT/name) for name in
              ('resume_0545.py','resume_0545_sharp.py','warm0545.py','centered.py')}
    active=json.loads(S.ACTIVE.read_text())
    if not UPGRADE.exists():
        assert active['generated_tile_sha256']==C.P.sha(old_tile.encode())
        assert active['source_sha256']==manifest['resume_0545.py']['sha256']
        upgrade=dict(previous_active=C.P.identity(S.ACTIVE),parent_index=active['next_failure_index'],
                     accepted_parent_chain=active['parent_chain'],accepted_leaf_chain=active['engine']['leaf_chain'],
                     old_generated_tile_sha256=active['generated_tile_sha256'],
                     new_generated_tile_sha256=C.P.sha(source.encode()),manifest=manifest,
                     physical_change='same proved warm coercivity with S1/S3 and six finite caps; no fixed point',
                     accepted_work_replayed=False)
        S.atomic(UPGRADE.name,upgrade)
        active['generated_tile_sha256']=upgrade['new_generated_tile_sha256']
        active['algorithm_manifest']=manifest
        active['status']='IN_PROGRESS'
        active.pop('error',None)
        S.atomic(S.ACTIVE.name,active)
    else:
        upgrade=json.loads(UPGRADE.read_text())
        assert upgrade['manifest']==manifest
        assert active['algorithm_manifest']==manifest
        assert active['generated_tile_sha256']==C.P.sha(source.encode())
    cells,census=S.census_readonly()
    base=S.inputs(cells,census)
    print(json.dumps(dict(resume_sharp=True,next_failure_index=active['next_failure_index'],
                          pending_nodes=len(active['active']['pending']) if active['active'] else 0,
                          upgrade=C.P.identity(UPGRADE))),flush=True)
    S.run(cells,base)
    report=json.loads((ROOT/'slab-109_2000.json').read_text())
    report.update(algorithm_manifest=manifest,upgrade=C.P.identity(UPGRADE),
                  stronger_finite_warm_gains=True,no_limit_fixed_point=True)
    S.atomic('slab-109_2000.json',report)


if __name__=='__main__':
    main()
