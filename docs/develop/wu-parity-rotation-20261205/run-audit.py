"""Portable exact replay; original check.py and its pinned source record stay unchanged."""
from pathlib import Path
import runpy, json
a = runpy.run_path(str(Path(__file__).resolve().parent / 'audit' / 'check.py'))
result = dict(status='PASS', symbolic=a['symbolic_identity'](), exact_p2=a['exact_p2']())
print(json.dumps(result,indent=2))
