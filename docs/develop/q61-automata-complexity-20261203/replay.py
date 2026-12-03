"""Exact checks of the NFA-to-offline-game compiler."""
from collections import deque
from itertools import product
from random import Random


def shortest_rejected(transition, initial, finals):
    initial = frozenset(initial)
    pending = deque([(initial, 0)])
    visited = {initial}
    while pending:
        states, distance = pending.popleft()
        if states.isdisjoint(finals):
            return distance
        for relation in transition:
            target = frozenset(j for i, j in relation if i in states)
            if target not in visited:
                visited.add(target)
                pending.append((target, distance + 1))
    return None


def compiler(size, transition, initial, finals):
    guard = size
    bob = range(size + 1)
    edges = {}
    for src, dst in product(range(4), repeat=2):
        if (src, dst) == (0, 1):
            cost = lambda i, j: int(j not in initial and j != guard)
        elif (src, dst) == (1, 0):
            cost = lambda i, j: int(i not in finals)
        elif src == 1 and dst in (2, 3):
            relation = transition[dst - 2]
            cost = lambda i, j: int((i, j) not in relation and not i == j == guard)
        elif src in (2, 3) and dst == 1:
            cost = lambda i, j: int(i != j)
        else:
            cost = lambda i, j: -2
        edges[src, dst] = tuple(tuple(cost(i, j) for j in bob) for i in bob)
    return edges


def update(scores, matrix):
    return tuple(min(x + row[j] for x, row in zip(scores, matrix))
                 for j in range(len(scores)))


def audit_game(size, transition, initial, finals, horizon):
    edges = compiler(size, transition, initial, finals)
    ell = shortest_rejected(transition, initial, finals)
    length = 2 + 2 * ell if ell is not None else None
    comparisons = 0
    for start in range(4):
        states = {(start, (0,) * (size + 1)): 0}
        for n in range(1, horizon + 1):
            advanced = {}
            for (src, scores), scalar in states.items():
                for dst in range(4):
                    result = update(scores, edges[src, dst])
                    increment = min(result)
                    state = dst, tuple(x - increment for x in result)
                    total = scalar + increment
                    if state not in advanced or total > advanced[state]:
                        advanced[state] = total
            states = advanced
            actual = max(states.values())
            if length is None:
                assert 0 <= actual <= 2
            else:
                assert (n - 2) // length <= actual <= n // length + 2
            if n <= 3:
                brute = max(
                    min(sum(edges[a[t], a[t + 1]][b[t]][b[t + 1]]
                            for t in range(n))
                        for b in product(range(size + 1), repeat=n + 1))
                    for suffix in product(range(4), repeat=n)
                    for a in [(start,) + suffix]
                )
                assert brute == actual
            comparisons += 1
    return ell, comparisons


def main():
    random = Random(61)
    cases = []
    for a, b, i, f in product(range(2), repeat=4):
        transition = ({(0, 0)} if a else set(), {(0, 0)} if b else set())
        cases.append((1, transition, {0} if i else set(), {0} if f else set()))
    for size, count in ((2, 72), (3, 24)):
        for _ in range(count):
            pairs = list(product(range(size), repeat=2))
            density = random.choice((0.2, 0.4, 0.6, 0.8))
            transition = tuple({p for p in pairs if random.random() < density}
                               for _ in range(2))
            initial = {i for i in range(size) if random.randrange(2)}
            finals = {i for i in range(size) if random.randrange(2)}
            cases.append((size, transition, initial, finals))
    for size in (3, 4):
        transition = ({(i, (i + 1) % size) for i in range(size)},) * 2
        cases.append((size, transition, {0}, set(range(size - 1))))
    universals = comparisons = longest = 0
    for size, transition, initial, finals in cases:
        ell, checked = audit_game(size, transition, initial, finals, 16)
        universals += ell is None
        if ell is not None:
            longest = max(longest, ell)
            assert ell < 2 ** size
        comparisons += checked
    print(f"{len(cases)} NFAs, {universals} universal, longest tested ell {longest}")
    print(f"{comparisons} exact horizon and start comparisons passed")
    print("Each horizon up to 3 also checked by independent enumeration of both walks.")


if __name__ == "__main__":
    main()
