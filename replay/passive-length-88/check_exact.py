"""Run original exact scripts unchanged, keeping regenerated output disposable."""
from pathlib import Path
from hashlib import sha256
import json
import shutil
import subprocess
import sys
import tempfile
here=Path(__file__).resolve().parent
provenance=json.loads((here/'provenance.json').read_text())
for name,digest in provenance['author_input_sha256'].items():
    assert sha256((here/'author'/name).read_bytes()).hexdigest()==digest,name
with tempfile.TemporaryDirectory(prefix='passive-exact-') as directory:
    root=Path(directory)
    for name in provenance['replay_scripts']:
        shutil.copyfile(here/'author'/name,root/name)
        run=subprocess.run([sys.executable,'-B',str(root/name)],cwd=root,
                           text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        print(run.stdout.replace(str(root),'.'),end='')
        if run.returncode:
            raise SystemExit(run.returncode)
print('PASS: original input hashes and disposable replay cleanup')
