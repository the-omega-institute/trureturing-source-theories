"""Rerun the unchanged author checker without overwriting its archived evidence."""
from pathlib import Path
import json,subprocess,sys,tempfile
a=Path(__file__).resolve().parent/'author'
with tempfile.TemporaryDirectory(prefix='petz-author-replay-') as tmp:
 r=subprocess.run([sys.executable,'-B',str(a/'check.py')],cwd=tmp,check=True,capture_output=True,text=True)
 assert json.loads((Path(tmp)/'checks.json').read_text())==json.loads((a/'checks.json').read_text())
 assert 'EXACT SYMBOLIC' in r.stdout
 print('PASS unchanged exact symbolic checker and byte-equivalent mathematical JSON fields; 200-digit diagnostics only')
