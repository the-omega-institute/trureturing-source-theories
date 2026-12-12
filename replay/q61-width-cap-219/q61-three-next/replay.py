# Share the byte-preserved §219 author checker; no duplicate helper.
from pathlib import Path
_source = Path(__file__).resolve().parents[1] / 'replay.py'
exec(compile(_source.read_bytes(), str(_source), 'exec'), globals())
