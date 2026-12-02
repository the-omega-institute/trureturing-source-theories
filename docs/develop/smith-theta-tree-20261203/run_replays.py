#!/usr/bin/env python3
"""Replay unmodified archived sources without their former host path."""
from pathlib import Path
import hashlib
import importlib.util
import json
import runpy
import sys

sys.dont_write_bytecode = True
root = Path(__file__).resolve().parent
manifest = json.loads((root / 'companion-manifest.json').read_bytes())
for entry in manifest['files']:
    data = (root / entry['path']).read_bytes()
    assert len(data) == entry['bytes']
    assert hashlib.sha256(data).hexdigest() == entry['sha256'], entry['path']

# One inherited source embeds an absolute source filename. Redirect only
# that exact load. The archived source bytes and mathematical code stay intact.
source_spec = importlib.util.spec_from_file_location
old_path = Path(manifest['absolute_import_remap']['original'])
new_path = root / manifest['absolute_import_remap']['archived']

def relocated_spec(name, location, *args, **kwargs):
    if Path(location) == old_path:
        location = new_path
    return source_spec(name, location, *args, **kwargs)

importlib.util.spec_from_file_location = relocated_spec
choices = {
    'transfer': 'next-smith-theta-tree-transfer-20261203/check_transfer.py',
    'audit': 'next-smith-theta-tree-transfer-audit-20261203/audit_checks.py',
}
if len(sys.argv) != 2 or sys.argv[1] not in choices:
    raise SystemExit('usage: python3.12 -I -B -u run_replays.py transfer|audit')
runpy.run_path(str(root / 'archive' / choices[sys.argv[1]]), run_name='__main__')
