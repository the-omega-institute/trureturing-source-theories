"""Run unedited author code and compare its displayed bounds as exact rationals."""
from pathlib import Path
from fractions import Fraction as Q
import runpy
a=runpy.run_path(str(Path(__file__).resolve().parent / 'author' / 'replay.py'))
assert a['minimum'].lo > Q('0.0015373711646266063212')
assert a['minimum'].hi < Q('0.0015373711646266063213')
print('PASS: both strict decimal endpoints checked as rational numbers')
