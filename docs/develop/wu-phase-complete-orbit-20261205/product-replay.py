"""Exact cross-block factorization in an interleaved signed model."""
from itertools import product

import sympy as sp

e = sp.Matrix([[0, 1], [0, 0]])
Z = sp.diag(1, -1)
I = sp.eye(2)
site_caps = (16, 2, 4)
block_ends = (0, 2)
angles = sp.Matrix([[3, 4 * sp.I], [4 * sp.I, 3]]) / 5
middle_vectors = sp.Matrix([[5, 12 * sp.I], [12 * sp.I, 5]]) / 13
frame = sp.eye(4)
frame[0:2, 0:2] = angles
frame[2:4, 2:4] = middle_vectors
frame.row_swap(1, 2)
root_lists = ((1, 3, 0, 5), (2, 3))
spaces = (frame, angles)
powers = [
    [basis * sp.diag(*(v ** k for v in roots)) * basis.H for k in (1, 2, 3)]
    for basis, roots in zip(spaces, root_lists)
]
masses = [sum(v**3 for v in roots) for roots in root_lists]
ordered = list(product((0, 1), repeat=3))
perm = sp.zeros(8)
for row, (x, y, z) in enumerate(ordered):
    perm[row, ordered.index((x, z, y))] = 1
physical = [perm * sp.kronecker_product(a, b) * perm.T
            for a, b in zip(*powers)]


def cell_terms(pair, mass, jump, odds):
    r1, r2, _ = pair
    return tuple(sp.expand(t / mass) for t in (
        odds**2 * sp.trace(r2 * jump * r1 * jump.H),
        odds * sp.trace(r1 * jump * r2 * jump.H),
    ))


for bits in product((0, 1), repeat=3):
    negative = dict(zip(((0, 1), (0, 2), (1, 2)), bits))
    for j, odds in enumerate(site_caps):
        parity_sites = [k for k in range(j) if negative[k, j]]
        factors = [e if k == j else Z if k in parity_sites else I for k in range(3)]
        block_factors = [sp.kronecker_product(factors[0], factors[2]), factors[1]]
        active = 0 if j in block_ends else 1
        remote = 1 - active
        r1, r2, _ = powers[remote]
        W = block_factors[remote]
        f1 = sp.expand(sp.trace(r1*W*r2*W)/masses[remote])
        f2 = sp.expand(sp.trace(r2*W*r1*W)/masses[remote])
        assert 0 <= f1 <= 1 and f1 == f2
        whole = cell_terms(physical, masses[0]*masses[1], sp.kronecker_product(*factors), odds)
        local = cell_terms(powers[active], masses[active], block_factors[active], odds)
        assert whole == tuple(f1 * term for term in local)
    print(f"PASS signs {bits}: two directed gains factor in an actual mixed complex block", flush=True)
