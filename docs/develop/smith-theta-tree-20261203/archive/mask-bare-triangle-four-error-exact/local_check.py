#!/usr/bin/env python3
"""Replay the local continuation certificates for the triangle strategy."""
from decode import BALANCED, EXTENDED, STANDARD, local


def split(state, kind, budget):
    remaining, families, fresh, unequal = state
    outcomes = local.branches(families, kind, fresh, unequal, budget)
    assert outcomes is not None
    remaining = local.consume(remaining, kind)
    return [(value, (remaining, *child)) for value, child in outcomes]


def check_flags(screen, budget, verticals, cap, wrong, confirm, flag_lengths):
    state = local.start(budget, verticals)
    checked = 0
    for length, kind in enumerate(screen[3:], 4):
        options = split(state, kind, budget)
        if wrong and length == 4:
            expected = None
        else:
            expected = (1,) if wrong and kind == 3 else ()
        state = next(child for value, child in options if value == expected)
        if length not in flag_lengths:
            continue
        for value, child in options:
            if value == expected or not child[1]:
                continue
            count = length
            continuations = [(value, child)]
            if confirm and screen[:length].count(kind) == 2:
                count += 1
                continuations = split(child, kind, budget)
            for reply, final in continuations:
                assert local.strategy(final[0], cap - count, *final[1:], budget) is not None, (
                    screen, budget, wrong, length, value, reply)
                checked += 1
    return checked


def verify():
    # The 8/12 branch isolates the outlier exactly at its first four reads.
    state = local.start(4, 2)
    wrong_sum = next(child for form, child in split(state, 3, 4) if form is None)
    assert local.strategy(wrong_sum[0], 11, *wrong_sum[1:], 4) is not None
    checked = check_flags(STANDARD, 4, 2, 15, False, False, range(5, 11))
    print(f'Isolated edge, two verticals and cap 15: 1 sum flag and {checked} repeat flags.')

    # Each row is given the entire local budget 3 regardless of the other flag.
    # These checks cover the literal extra confirmation before local.decode.
    counts = {}
    for name, schedule, lengths in (
        ('standard', STANDARD, range(5, 11)),
        ('balanced', BALANCED, range(5, 11)),
        ('extended', EXTENDED, (11, 12)),
    ):
        counts[name] = [check_flags(schedule, 3, 0, 12, wrong, True, lengths)
                        for wrong in (False, True)]
    print(f'Two flags, known total: cap 12 using horizontals only. Branch counts {counts}.')
    local.strategy.cache_clear()
    return 1 + checked + sum(sum(pair) for pair in counts.values())


if __name__ == '__main__':
    print(f'{verify()} symbolic starting states certified.')
