"""Physical transition constraints for two literal CAR jumps."""
from itertools import combinations

def projection_rows():
    rows = []
    for mode in range(2):
        for target in combinations(range(4), 2):
            source = set(range(4)).difference(target)
            row = [0] * 32
            for i in target:
                for j in source:
                    row[16 * mode + 4 * i + j] = 2
                    row[16 * (1-mode) + 4 * i + j] = 1
                    row[16 * (1-mode) + 4 * j + i] = 1
            rows.append(row)
    return rows
