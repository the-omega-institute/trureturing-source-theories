"""Supplied exact replay followed by the independent finite audit."""
from pathlib import Path
import runpy
here = Path(__file__).resolve().parent
runpy.run_path(str(here / "author/asymmetric_exact_replay.py"), run_name="__main__")
runpy.run_path(str(here / "independent_check.py"), run_name="__main__")
