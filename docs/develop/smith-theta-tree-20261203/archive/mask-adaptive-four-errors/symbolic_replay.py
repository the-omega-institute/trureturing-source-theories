#!/usr/bin/env python3
"""One-edge potential certificates for the physical length-4/5 mask."""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, zip_longest

# Potentials (0, x, y, w). Probe types are U, P, L, -Q, W, then the target.
PAIRS = ((1, 0), (3, 1), (2, 3), (2, 0), (3, 0), (1, 2))
CAPACITY = (4, 5, 4, 5, 2)
DIRECT_PREFIX = (0, 1, 2, 3, 0, 2)
SCREEN = (0, 1, 2, 3, 0, 2, 3, 0, 1, 3)
ZERO = ()
INITIAL = tuple((node, ZERO) for node in range(4))


def trim(coefficients):
    coefficients = tuple(coefficients)
    end = len(coefficients)
    while end and not coefficients[end - 1]:
        end -= 1
    return coefficients[:end]


def add(left, right):
    return trim(a + b for a, b in zip_longest(left, right, fillvalue=0))


def neg(form):
    return tuple(-coefficient for coefficient in form)


def sub(left, right):
    return add(left, neg(right))


def sign_normal(form):
    return neg(form) if form and form[-1] < 0 else form


# A system stores the least vertex in each known component and offsets from it.
def difference(system, head, tail):
    root_head, offset_head = system[head]
    root_tail, offset_tail = system[tail]
    return sub(offset_head, offset_tail) if root_head == root_tail else None


def connect(system, head, tail, reply):
    root_head, offset_head = system[head]
    root_tail, offset_tail = system[tail]
    assert root_head != root_tail
    root_difference = add(sub(reply, offset_head), offset_tail)
    if root_head < root_tail:
        losing, winning, shift = root_tail, root_head, neg(root_difference)
    else:
        losing, winning, shift = root_head, root_tail, root_difference
    return tuple((winning, add(offset, shift)) if root == losing else (root, offset)
                 for root, offset in system)


def canonical(systems, budget):
    costs = {}
    for system, cost in systems:
        costs[system] = min(costs.get(system, budget), cost)
    return tuple(sorted(costs.items()))


def branches(families, probe, fresh, unequal, budget):
    """Return the possible replies and children or decline this probe."""
    head, tail = PAIRS[probe]
    forced = defaultdict(list)
    free = []
    for system, cost in families:
        value = difference(system, head, tail)
        if value is None:
            free.append((system, cost))
        else:
            forced[value].append((system, cost))
    values = tuple(sorted(forced))
    # Declining an unresolved collision makes the search conservative.
    if any(sign_normal(sub(left, right)) not in unequal
           for left, right in combinations(values, 2)):
        return None

    unnamed = (0,) * fresh + (1,)
    outcomes = []
    for reply in (*values, unnamed):
        children = [(connect(system, head, tail, reply), cost) for system, cost in free]
        children.extend((system, cost + 1) for system, cost in free if cost < budget)
        for value, systems in forced.items():
            if value == reply:
                children.extend(systems)
            else:
                children.extend((system, cost + 1) for system, cost in systems if cost < budget)
        if reply == unnamed:
            known = unequal | {sign_normal(sub(reply, value)) for value in values}
            outcomes.append((None, (canonical(children, budget), fresh + 1, known)))
        else:
            outcomes.append((reply, (canonical(children, budget), fresh, unequal)))
    return outcomes


def targets(families):
    return {difference(system, *PAIRS[-1]) for system, _ in families}


@lru_cache(maxsize=12000)
def strategy(remaining, depth, families, fresh, unequal, budget=4, forced=()):
    possibilities = targets(families)
    if not possibilities or (len(possibilities) == 1 and None not in possibilities):
        return 'stop'
    if not depth:
        return None
    probes = forced[:1] if forced else range(len(remaining))
    for probe in probes:
        if not remaining[probe]:
            continue
        children = branches(families, probe, fresh, unequal, budget)
        if children is None:
            continue
        shorter = consume(remaining, probe)
        if all(strategy(shorter, depth - 1, *child, budget, forced[1:]) is not None for _, child in children):
            return probe
    return None


def consume(remaining, probe):
    return remaining[:probe] + (remaining[probe] - 1,) + remaining[probe + 1:]


def start(budget, verticals):
    """The first three queries are the spanning tree U, P, L, normalized to zero."""
    families = ((INITIAL, 0),)
    remaining = CAPACITY[:-1] + (verticals,)
    for probe in DIRECT_PREFIX[:3]:
        head, tail = PAIRS[probe]
        children = [(connect(system, head, tail, ZERO), cost) for system, cost in families]
        children.extend((system, cost + 1) for system, cost in families if cost < budget)
        families = canonical(children, budget)
        remaining = consume(remaining, probe)
    return remaining, families, 0, frozenset()


def evaluate(form, assigned, modulus):
    return sum(coefficient * value for coefficient, value in zip(form, assigned)) % modulus


def advance(state, probe, reply, budget, assigned, modulus):
    remaining, families, fresh, unequal = state
    outcomes = branches(families, probe, fresh, unequal, budget)
    assert outcomes is not None
    for form, child in outcomes:
        if form is None:
            assigned.append(reply)
        if form is None or evaluate(form, assigned, modulus) == reply:
            return (consume(remaining, probe), *child)
    raise AssertionError('unrepresented answer')


def decode(prefix, total, budget, cap, read, read_vertical, verticals, modulus):
    """Recover U+Q from a physical prefix and a certified residual state."""
    u, p, l = (value for _, value in prefix[:3])
    translation = (0, u, u + p + l, u + p)
    state = start(budget, verticals)
    assigned = []

    def normalize(probe, raw):
        head, tail = PAIRS[probe]
        value = total - raw if probe == 3 else raw
        return (value - translation[head] + translation[tail]) % modulus

    for probe, raw in prefix[3:]:
        state = advance(state, probe, normalize(probe, raw), budget, assigned, modulus)
    for depth in range(cap - len(prefix), -1, -1):
        probe = strategy(state[0], depth, *state[1:], budget)
        assert probe is not None
        if probe == 'stop':
            answer, = targets(state[1])
            return (evaluate(answer, assigned, modulus) + total
                    + translation[1] - translation[2]) % modulus
        raw = read_vertical() if probe == 4 else read(probe)
        state = advance(state, probe, normalize(probe, raw), budget, assigned, modulus)
    raise AssertionError('certificate failed to stop')


def verify():
    initial = start(4, 2)
    assert strategy(initial[0], 12, *initial[1:], 4, DIRECT_PREFIX[3:]) == 3
    print('Uniform 15-probe policy after the prescribed six physical probes.')
    settings = ((4, 15, 2), (3, 12, 1), (2, 11, 0), (1, 11, 0))
    for budget, cap, verticals in settings:
        for length in range(4, len(SCREEN) + 1):
            state = start(budget, verticals)
            for index, probe in enumerate(SCREEN[3:length], start=4):
                remaining, families, fresh, unequal = state
                outcomes = branches(families, probe, fresh, unequal, budget)
                reply = None if index == length else ZERO
                child = next(child for form, child in outcomes if form == reply)
                state = (consume(remaining, probe), *child)
            assert strategy(state[0], cap - length, *state[1:], budget) is not None
        print(f'All seven first-disagreement prefixes: errors={budget}, '
              f'cap={cap}, endpoint verticals={verticals}')
    print(strategy.cache_info())
    strategy.cache_clear()


if __name__ == '__main__':
    verify()
