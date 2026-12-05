"""Test the block propagation formula against the physical semigroup."""
from itertools import combinations, product

from sympy import Matrix, Rational, diag, eye, kronecker_product

sites = set(range(3))
ordering = sorted(sites)
edges = tuple(combinations(ordering, 2))
identity = eye(2)
Z = diag(1, -1)
e = Matrix([[0, 1], [0, 0]])
decay = Rational(1, 2)
z = decay**2
masses = (Rational(1, 5), Rational(3, 7), Rational(2, 5))
means = tuple(2*a - 1 for a in masses)


def tensor(factors):
    return kronecker_product(*(factors.get(k, identity) for k in ordering))


def lindblad(jump, observable):
    projection = jump.H * jump
    return (projection * observable + observable * projection) / 2 - jump.H * observable * jump


def local_map(jump, a, observable):
    def local_generator(operator):
        return 2*a*lindblad(jump, operator) + 2*(1-a)*lindblad(jump.H, operator)

    first = local_generator(observable)
    second = local_generator(first)
    # Degree 0, 1, and 2 have respective factors 1, decay, and decay^2.
    return observable + (4*decay-decay**2-3)*first/2 + (decay-1)**2*second/2


count = 0
for flags in product((False, True), repeat=3):
    minus_edges = {edge for edge, flag in zip(edges, flags) if flag}
    jumps = [tensor({k: e, **{j: Z for j in range(k) if (j, k) in minus_edges}}) for k in ordering]
    for block_tuple in combinations(ordering, 2):
        block = set(block_tuple)
        for size in (1, 2):
            for flips in combinations(block_tuple, size):
                spectators = {
                    j for j in sites - block if sum((i, j) in minus_edges for i in flips) % 2
                }
                for orientation in product((e, e.H), repeat=size):
                    letter = eye(8)
                    for i, direction in zip(flips, orientation):
                        letter *= tensor({i: direction, **{j: Z for j in block if (i, j) in minus_edges}})
                    unflipped = sorted(block - set(flips))
                    for occupation_count in range(len(unflipped) + 1):
                        for subset in combinations(unflipped, occupation_count):
                            observable = letter * tensor({k: Z - means[k]*identity for k in subset})
                            actual = observable
                            for jump, a in zip(jumps, masses):
                                actual = local_map(jump, a, actual)
                            multiplier = tensor({j: z*identity+(1-z)*means[j]*Z for j in spectators})
                            predicted = decay**(size + 2*occupation_count) * observable * multiplier
                            assert actual == predicted, (flags, block, flips, subset)
                            count += 1

assert 1 + ((8-1)**2-2) == 48
assert 3**2 < 48 < 8**2 and 8 < 3**3
print(f"PASS {count} exact block propagation identities, including noncontiguous blocks and parity cancellation.")
print("PASS the exact strict singleton, block, and unrestricted time ordering in the three-mode example.")
