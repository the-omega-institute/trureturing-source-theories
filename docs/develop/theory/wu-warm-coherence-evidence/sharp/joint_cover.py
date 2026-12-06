"""Exact joint-constraint extension below the sharp projection slab."""
from fractions import Fraction as F
import sys

from joint_cuts import nonnegative, occupation_rows, spectator_rows
import sharp_cover as h

extra = nonnegative(spectator_rows() + occupation_rows())
h.ROWS = h.ROWS + [row for row, _ in extra]
h.RHS = h.RHS + [rhs for _, rhs in extra]
h.DOMAIN = ((F(49, 25), F(51, 25)), (F(71, 500), F(29, 200)),
            (F(4, 25), F(41, 50)))
h.TARGET = h.HERE / "joint-certificate.json"
if __name__ == "__main__":
    if "--generate" in sys.argv:
        h.generate()
    else:
        h.verify()
