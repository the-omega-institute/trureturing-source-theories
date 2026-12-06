"""Support the shared physical spectator Bloch cuts by rational duals."""
from fractions import Fraction as F
from itertools import combinations, product
import json
import sys

import joint_cover
import sharp_cover as h
from joint_cuts import nonnegative

CUTS = h.HERE / "bloch-cuts.json"
DOMAIN = ((F(49, 25), F(51, 25)), (F(69, 500), F(71, 500)),
          (F(4, 25), F(41, 50)))


def bloch_row(mode, i, j, t, s):
    assert mode in (0, 1) and 0 <= i < j < 4 and s > 0
    row = [0]*32
    row[16*mode+4*i+j] = row[16*mode+4*j+i] = 1
    other = 16*(1-mode)
    for k in range(4):
        row[other+4*i+k] += 2*t
        row[other+4*j+k] -= 2*t
    row[other+5*i] += 1-s
    row[other+5*j] += 1-1/s
    return row, 1+t*t


def install(keys):
    for row, rhs in nonnegative([bloch_row(*key) for key in keys]):
        h.ROWS.append(row)
        h.RHS.append(rhs)


def discover():
    import numpy as np
    from scipy.optimize import linprog

    r_points = [F(2), F(99, 50), F(101, 50), F(49, 25), F(51, 25)]
    u_points = [F(38, 100), F(2, 5), F(9, 25), F(11, 25), F(8, 25),
                F(12, 25), F(1, 4), F(3, 5), F(4, 25), F(41, 50)]
    keys, known = [], set()
    for r, u in product(r_points, u_points):
        point = (r, DOMAIN[1][0], u)
        cost = [float(h.h.evaluate(p, point)) for p in h.h.COST]
        for _ in range(4):
            lp = linprog(cost, A_eq=h.h.A, b_eq=np.ones(8),
                         A_ub=np.array(h.ROWS, dtype=float), b_ub=list(map(float,h.RHS)))
            assert lp.success
            new = []
            for mode in range(2):
                other = 16*(1-mode)
                for i,j in combinations(range(4), 2):
                    x1,x2 = (lp.x[other+5*k] for k in (i,j))
                    t_value = sum(lp.x[other+4*i+k]-lp.x[other+4*j+k] for k in range(4))
                    s_value = min(32,max(1/32,((x2+1e-16)/(x1+1e-16))**.5))
                    t = F(round(256*t_value),256)
                    s = F(float(s_value)).limit_denominator(64)
                    key = mode,i,j,t,s
                    row, rhs = bloch_row(*key)
                    if key not in known and np.dot(np.array(row, dtype=float),lp.x)>float(rhs)+1e-6:
                        new.append(key)
                        known.add(key)
            if not new:
                break
            install(new)
            keys.extend(new)
    CUTS.write_text(json.dumps([[i,j,k,str(t),str(s)] for i,j,k,t,s in keys])+"\n")
    print("Discovered",len(keys),"rational cuts",flush=True)


if __name__ == "__main__":
    h.DOMAIN = DOMAIN
    h.TARGET = h.HERE / "bloch-certificate.json"
    if "--discover" in sys.argv:
        discover()
    else:
        install([(i,j,k,F(t),F(s)) for i,j,k,t,s in json.loads(CUTS.read_text())])
    if "--generate" in sys.argv:
        h.generate()
    elif "--discover" not in sys.argv:
        if "--slow" not in sys.argv:
            from fast_bernstein import bounds
            h.h.bounds = bounds
        h.verify()
