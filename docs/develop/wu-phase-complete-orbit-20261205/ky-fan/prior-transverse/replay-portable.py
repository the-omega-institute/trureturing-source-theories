"""Replay the unchanged prior approach with its pinned source bytes; no Lean."""
from pathlib import Path
import subprocess,tempfile,shutil,sys,json,hashlib
archive=Path(__file__).resolve().parent
repo=Path(subprocess.check_output(['git','-C',str(archive),'rev-parse','--show-toplevel'],text=True).strip())
base='99886e73f04d3a8632ef2b42f9ba67cc85b964a0'
volumes={
 'pinned-continuation.txt':'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md',
 'pinned-occupation.txt':'WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md',
 'pinned-rank-two.txt':'WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md',
 'pinned-all-real.txt':'WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md'}
staging=repo/'.delivery';staging.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(prefix='ky-fan-prior-',dir=staging) as td:
 root=Path(td);work=root/'prior';work.mkdir()
 for name,volume in volumes.items():
  b=subprocess.check_output(['git','-C',str(repo),'show',base+':docs/develop/theory/ContextualSpacetimeQuantum/'+volume])
  (work/name).write_bytes(b)
 for p in (archive/'dependencies').rglob('*'):
  if p.is_file():
   target=root/p.relative_to(archive/'dependencies');target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
 subprocess.run([sys.executable,'-B',str(archive/'replay.py')],cwd=work,check=True)
