from fractions import Fraction
from itertools import permutations


def rank(rows, size):
    basis = {}
    for row in rows:
        row = list(row)
        for pivot in sorted(basis):
            coefficient = row[pivot]
            if coefficient:
                row = [left - coefficient * right for left, right in zip(row, basis[pivot])]
        pivot = next((i for i in range(size) if row[i]), None)
        if pivot is not None:
            basis[pivot] = [entry / row[pivot] for entry in row]
    return len(basis)


def constraint_rows(size, edges, factor):
    rows = []
    for source, target in edges:
        row = [Fraction(0)] * size
        row[source] = -factor
        row[target] = Fraction(1)
        rows.append(row)
    return rows


def components(size, edges, directed_levels):
    adjacent = [[] for _ in range(size)]
    for source, target in edges:
        adjacent[source].append((target, 1))
        adjacent[target].append((source, -1 if directed_levels else 1))
    assigned = {}
    good = []
    for root in range(size):
        if root in assigned:
            continue
        assigned[root] = 0
        stack = [root]
        consistent = True
        while stack:
            vertex = stack.pop()
            for neighbor, increment in adjacent[vertex]:
                value = assigned[vertex] + increment
                if not directed_levels:
                    value %= 2
                if neighbor in assigned:
                    consistent &= assigned[neighbor] == value
                else:
                    assigned[neighbor] = value
                    stack.append(neighbor)
        if consistent:
            good.append(root)
    return good


count = 0
for size in range(2, 5):
    edge_list = list(permutations(range(size), 2))
    for mask in range(1 << len(edge_list)):
        edges = [edge for i, edge in enumerate(edge_list) if mask & (1 << i)]
        if set(vertex for edge in edges for vertex in edge) != set(range(size)):
            continue
        count += 1
        for directed_levels, factor in ((True, Fraction(1, 3)), (False, Fraction(-1))):
            good = components(size, edges, directed_levels)
            rows = constraint_rows(size, edges, factor)
            assert size - rank(rows, size) == len(good)
            for root in good:
                row = [Fraction(int(i == root)) for i in range(size)]
                rows.append(row)
            assert rank(rows, size) == size

print(f"Exact scalar and density rank checks passed on {count} directed acquisition graphs.")
