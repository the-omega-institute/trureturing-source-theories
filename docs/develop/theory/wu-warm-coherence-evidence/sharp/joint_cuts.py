"""Consequences of the common four-outcome occupation matrix and spectator bound."""
from fractions import Fraction as F
from itertools import combinations


def spectator_rows():
    rows = []
    grid = tuple(F(k, 8) for k in (-8, -6, -4, -2, -1, 1, 2, 4, 6, 8))
    for mode in range(2):
        for i, j in combinations(range(4), 2):
            for t in grid:
                row = [0]*32
                row[16*mode + 4*i + j] = 1
                row[16*mode + 4*j + i] = 1
                for k in range(4):
                    row[16*(1-mode) + 4*i + k] = 2*t
                    row[16*(1-mode) + 4*j + k] = -2*t
                rows.append((row, 1+t*t))
    return rows


def occupation_rows():
    rows = []
    for size in range(1, 4):
        for subset in combinations(range(4), size):
            ids = set(subset)
            upper = [int((k % 16)//4 in ids) for k in range(32)]
            lower = [-int(((k % 16)//4 in ids) == (k < 16)) for k in range(32)]
            rows.extend(((upper, size+1), (lower, -1)))
    return rows


def nonnegative(rows):
    """Add multiples of the two sum-of-transition equalities, each with RHS 2."""
    result = []
    for row, rhs in rows:
        warm, cold = row[:16], row[16:]
        a, b = max(0, -min(warm)), max(0, -min(cold))
        result.append(([x+a for x in warm]+[x+b for x in cold], rhs+2*(a+b)))
    return result
