#!/usr/bin/env python3
"""All-modulus lower certificate after the stated 36 physical queries."""
from collections import Counter
from functools import cache
import json

words = ((0,0,0,0,0), (1,1,0,0,0), (1,0,1,0,1), (1,0,0,1,1))
caps = (3,4,3,4,2)
cost = (0,0,0,0)

def successor(capacity, costs, query, reply):
    remaining = tuple(n - (i == query) for i, n in enumerate(capacity))
    updated = tuple(min(3, c + (w[query] != reply)) for c, w in zip(costs, words))
    return remaining, updated

@cache
def winning(capacity, costs, horizon):
    if sum(c < 3 for c in costs) <= 1:
        return True
    if horizon == 0:
        return False
    return any(all(winning(*successor(capacity, costs, q, reply), horizon - 1)
                   for reply in (0, 1)) for q, n in enumerate(capacity) if n)

visited = set()
def certify_losing(capacity, costs, horizon):
    state = capacity, costs, horizon
    if state in visited:
        return
    visited.add(state)
    assert sum(c < 3 for c in costs) >= 2
    if horizon == 0:
        return
    for q, n in enumerate(capacity):
        if not n:
            continue
        bad = [child for reply in (0, 1)
               if not winning(*(child := successor(capacity, costs, q, reply)), horizon - 1)]
        assert bad
        certify_losing(*bad[0], horizon - 1)

assert not winning(caps, cost, 8)
assert winning(caps, cost, 9)
certify_losing(caps, cost, 8)
print(json.dumps({"horizon_8": False, "horizon_9": True,
                  "states": len(visited), "depths": dict(sorted(Counter(h for _,_,h in visited).items()))},
                 indent=2))
