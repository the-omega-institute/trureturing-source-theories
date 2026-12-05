"""Portable exact audit replay; leaves original script and evidence unchanged."""
from pathlib import Path
import runpy
a=runpy.run_path(str(Path(__file__).resolve().parent/'audit'/'check_audit.py'))
a['symbolic_checks']()
assert len(a['EXACT'])==28
print('PASS all 28 independently authored exact symbolic identities')
