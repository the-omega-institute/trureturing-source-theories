"""Exact affine verification for the enlarged mixed-strip certificate."""
from fractions import Fraction as F
from itertools import product
import json


DOMINATORS = (
    (0, 1, 0, 2), (0, 3, 0, 3), (0, 0, 0, 4),
    (0, 5, 2, 0), (0, 0, 0, 0), (0, 3, 0, 0),
)
PATH_CODES = (
    "00/00/00 00/00/10 00/20/00 00/20/00",
    "00/00/22 00/11/11 00/22/22 22/22/22",
    "01/11/11 11/11/11 01/11/01 01/22/22",
    "00/00/22 00/11/11 00/22/22 22/22/22",
    "01/11/11 11/11/11 01/11/01 01/22/22",
    "02/02/22 02/11/11 02/22/22 22/22/22",
)
RETURN = ((0, 1, 1), (0, 0, 1), (0, 1, 0))
VERTICES = tuple(product((F(7, 10), F(17, 24)),
                         (F(7, 20), F(3, 8)), (F(9, 20), F(1, 2))))


def critical_matrix(angle, toll, minus, exchange):
    h = angle - minus
    raw = ((0, min(1, 1-h), 1), (-max(0, -h), 0, 1), (0, -toll, 0))
    shift = (-h/3, 2*h/3, -h/3)
    order = (0, 2, 1) if exchange else (0, 1, 2)
    return [[raw[i][j] + shift[j] for j in order] for i in order]


def columns(t, r, b, a):
    return (
        (0, 0, 0),
        (F(1, 9), t-F(8, 9), t-r-F(8, 9)),
        (F(1, 9)+(t-b)/3, (t-b)/3-a-F(8, 9), (t+2*b)/3-F(8, 9)),
        (F(2, 9), 2*t-F(16, 9), 2*t-r-F(16, 9)),
        (F(2, 9)+2*(t-b)/3-a, (2*t+b)/3-a-F(16, 9), (2*t+4*b)/3-F(16, 9)),
        (F(1, 3), 3*t-F(8, 3), 3*t-r-F(8, 3)),
    )


def slack(t, r, b, a, j, edge, i, k, ell):
    x_axis = edge < 2
    matrix = critical_matrix(t if x_axis else b, r if x_axis else b+a,
                             edge % 2, not x_axis)
    c = columns(t, r, b, a)
    rho = F(2, 9)-t/3
    return rho + c[DOMINATORS[j][edge]][i] - matrix[i][k] - RETURN[k][ell] - c[j][ell]


def threshold_values(t, r, b):
    return (2*(t-b)/3-F(1, 9), t-F(2, 3))


def verify():
    dominant = [0, 0]
    independent = 0
    for j, row in enumerate(PATH_CODES):
        for edge, path in enumerate(row.split()):
            for i, code in enumerate(path.split("/")):
                k, ell = map(int, code)
                at_zero = [slack(*v, 0, j, edge, i, k, ell) for v in VERTICES]
                slope = [slack(*v, 1, j, edge, i, k, ell)-base
                         for v, base in zip(VERTICES, at_zero)]
                assert len(set(slope)) == 1
                assert slope[0] >= 0
                if slope[0] == 0:
                    assert min(at_zero) >= 0
                    independent += 1
                    continue
                choices = [which for which in range(2) if all(
                    base+slope[0]*threshold_values(*v)[which] >= 0
                    for v, base in zip(VERTICES, at_zero))]
                assert choices, (j, edge, i)
                dominant[choices[0]] += 1
    for t, r, b in VERTICES:
        at_floor = columns(t, r, b, threshold_values(t, r, b)[0])
        assert max(max(col) for col in at_floor) <= F(1, 3)
        assert max(col[2] for col in at_floor[1:]) < 0
    assert sum(dominant) + independent == 72
    print(json.dumps({"threshold_independent_slacks": independent,
                      "covered_by_threshold_1": dominant[0],
                      "covered_by_threshold_2": dominant[1],
                      "uniform_threshold": str(max(max(threshold_values(*v))
                                                   for v in VERTICES)),
                      "status": "PASS"}, indent=2))


if __name__ == "__main__":
    verify()
