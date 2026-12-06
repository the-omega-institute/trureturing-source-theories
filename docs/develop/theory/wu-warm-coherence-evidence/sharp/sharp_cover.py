"""Exact rank-two CAR projection slab certificate using the existing scalar replay."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import sys
import time

from cuts import projection_rows

HERE = Path(__file__).resolve().parent
research_lower = HERE.parent.parent / "round2" / "lower"
published_lower = HERE.parent / "lower"
sys.path.insert(0, str(published_lower if published_lower.exists() else research_lower))
import exact_replay as h

DOMAIN = ((F(49, 25), F(51, 25)), (F(29, 200), F(73, 500)),
          (F(4, 25), F(41, 50)))
MARGIN = F(1, 10**6)
TARGET = HERE / "sharp-certificate.json"
ROWS = h.B + projection_rows()
RHS = h.BETA + [F(4)] * len(projection_rows())


@lru_cache(maxsize=None)
def prepare(serialized):
    family = json.loads(serialized)
    ys, zs = [[h.unpack(poly) for poly in family[k]] for k in ("eq", "ub")]
    assert len(ys) == len(h.A) and len(zs) == len(ROWS)
    slacks = [h.plus(cost,
                     *(h.times(poly, -row[j]) for poly, row in zip(ys, h.A) if row[j]),
                     *(h.times(poly, -row[j]) for poly, row in zip(zs, ROWS) if row[j]))
              for j, cost in enumerate(h.COST)]
    objective = h.plus(*ys, *(h.times(poly, rhs) for poly, rhs in zip(zs, RHS)))
    return zs, slacks, objective


def certify(serialized, box):
    zs, slacks, objective = prepare(serialized)
    repair = sum(max(F(0), h.bounds(poly, box)[1]) * rhs
                 for poly, rhs in zip(zs, RHS) if poly)
    for group in (slacks[:16], slacks[16:]):
        repair += 2 * max([F(0)] + [-h.bounds(poly, box)[0] for poly in group if poly])
    entropy = h.entropy(box)
    assert h.bounds(entropy, box)[0] > 0
    excess = h.plus(objective, h.times(h.ONE, -repair), h.times(entropy, h.AL),
                    h.times(h.TOTAL, -MARGIN))
    return h.bounds(excess, box)[0]


def split_box(box, path):
    # Relative side length ties are resolved in r, c, u order.
    coordinate = max(range(3), key=lambda i: (box[i][1] - box[i][0]) /
                     (DOMAIN[i][1] - DOMAIN[i][0]))
    a, b = box[coordinate]
    center = (a + b)/2
    for suffix, side in (("0", (a, center)), ("1", (center, b))):
        child = list(box)
        child[coordinate] = side
        yield path + suffix, tuple(child)


def reconstruct(path):
    box = DOMAIN
    for bit in path:
        box = tuple(split_box(box, ""))[int(bit)][1]
    return box


def verify():
    start = time.monotonic()
    raw = TARGET.read_bytes()
    data = json.loads(raw)
    assert data["domain"] == [list(map(str, pair)) for pair in DOMAIN]
    assert F(data["margin"]) == MARGIN
    families = [json.dumps(family, sort_keys=True) for family in data["families"]]
    paths = set()
    worst = None
    for path, index in data["leaves"]:
        assert set(path) <= {"0", "1"} and path not in paths
        assert type(index) is int and 0 <= index < len(families)
        paths.add(path)
        value = certify(families[index], reconstruct(path))
        assert value > 0, path
        worst = value if worst is None else min(value, worst)
    assert sum(F(1, 2**len(path)) for path in paths) == 1
    assert all(path[:j] not in paths for path in paths for j in range(len(path)))
    print(json.dumps(dict(verdict="PASS", domain=data["domain"], margin=data["margin"],
                          leaves=len(paths), families=len(families), maxdepth=max(map(len, paths)),
                          minimum_unnormalized_excess=str(worst),
                          sha256=hashlib.sha256(raw).hexdigest(),
                          seconds=round(time.monotonic()-start, 3)), indent=2))


def generate():
    """Use a floating-point solver solely to select a dual active basis."""
    import numpy as np
    from scipy.optimize import linprog

    lhs_eq = np.array(h.A, dtype=float)
    lhs_ub = np.array(ROWS, dtype=float)
    rhs_ub = np.array(RHS, dtype=float)
    basis_cache = {}
    families = []
    family_ids = {}
    leaves = []
    stack = [("", DOMAIN)]
    visited = 0
    start = time.monotonic()
    while stack:
        path, box = stack.pop()
        center = [(a+b)/2 for a,b in box]
        values = [float(h.evaluate(poly, center)) for poly in h.COST]
        lp = linprog(values, A_eq=lhs_eq, b_eq=np.ones(8),
                     A_ub=lhs_ub, b_ub=rhs_ub, bounds=(0, None))
        assert lp.success, lp.message
        support = [(0, i) for i, x in enumerate(lp.eqlin.marginals) if abs(x) > 1e-9]
        support += [(1, i) for i, x in enumerate(lp.ineqlin.marginals) if abs(x) > 1e-9]
        tight = [j for j, x in enumerate(lp.lower.marginals) if abs(x) < 1e-8]
        system = [[(h.A if kind == 0 else ROWS)[i][j] for kind, i in support] for j in tight]
        selected = h.independent(system)
        assert len(selected) == len(support), (path, support, tight)
        indexes = [tight[j] for j in selected]
        key = tuple(support), tuple(indexes)
        if key not in basis_cache:
            inverse = h.inverse([system[j] for j in selected])
            ys, zs = [{} for _ in h.A], [{} for _ in ROWS]
            for (kind, i), coefficients in zip(support, inverse):
                (ys if kind == 0 else zs)[i] = h.plus(*(h.times(h.COST[j], c)
                                                        for j, c in zip(indexes, coefficients)))
            family = dict(eq=list(map(h.pack, ys)), ub=list(map(h.pack, zs)))
            basis_cache[key] = json.dumps(family, sort_keys=True)
        serialized = basis_cache[key]
        lower = certify(serialized, box)
        if lower <= 0 and len(path) >= 12:
            def constant_dual(value):
                return h.pack(h.times(h.ONE, F(round(value*10**14), 10**14)))
            constant = json.dumps(dict(eq=list(map(constant_dual, lp.eqlin.marginals)),
                                       ub=list(map(constant_dual, lp.ineqlin.marginals))), sort_keys=True)
            lower = certify(constant, box)
            if lower > 0:
                serialized = constant
        if lower > 0:
            if serialized not in family_ids:
                family_ids[serialized] = len(families)
                families.append(json.loads(serialized))
            leaves.append([path, family_ids[serialized]])
        else:
            assert len(path) < 33, (path, box)
            stack.extend(reversed(tuple(split_box(box, path))))
        visited += 1
        if visited % 250 == 0:
            print(visited, len(leaves), len(stack), round(time.monotonic()-start, 1), flush=True)
    data = dict(domain=[list(map(str, row)) for row in DOMAIN], margin=str(MARGIN),
                families=families, leaves=leaves)
    TARGET.write_text(json.dumps(data, separators=(",", ":"))+"\n")
    print("generated", len(leaves), "leaves", len(families), "families",
          round(time.monotonic()-start, 1), "seconds")


if __name__ == "__main__":
    if "--generate" in sys.argv:
        generate()
    else:
        verify()
