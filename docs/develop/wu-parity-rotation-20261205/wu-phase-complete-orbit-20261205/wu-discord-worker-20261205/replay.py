"""Resolve the unchanged author replay against the existing #458 archive."""
from pathlib import Path
import runpy
prior = Path(__file__).resolve().parents[3] / 'wu-phase-complete-orbit-20261205' / 'povm-frontier' / 'wu-discord-worker-20261205' / 'replay.py'
globals().update(runpy.run_path(str(prior)))
