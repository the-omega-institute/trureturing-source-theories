#!/usr/bin/env python3
"""Replay the exact declared-period envelope against the physical matrices."""
import importlib.util
import json
import sys
from itertools import product
from pathlib import Path

base = Path(sys.argv[1]) if len(sys.argv) > 1 else (
    Path(__file__).resolve().parent.parent / "q61-primitive-quadratic-gap-191" / "replay.py"
)
spec = importlib.util.spec_from_file_location("physical_q61_at_191", base)
model = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = model
spec.loader.exec_module(model)
K, theta = model.K, model.TH

def floor_rotation(count):
    lower, upper = 0, count + 1
    while lower + 1 < upper:
        middle = (lower + upper) // 2
        if middle <= count * theta:
            lower = middle
        else:
            upper = middle
    return lower

def penalty(u, v):
    return max(u + v, v - 2 * u, u - 2 * v)

def candidates(period, all_counts=False):
    for a in range((period + 2) // 3, period // 2 + 1):
        c = period - a
        x, y = floor_rotation(a), floor_rotation(c)
        choices_a = range(a + 1) if all_counts else (x, x + 1)
        choices_c = range(c + 1) if all_counts else (y, y + 1)
        for b, d in product(choices_a, choices_c):
            yield penalty(a * theta - b, c * theta - d), a, c, b, d

def physical_period(a, c, b, d):
    x, y = (max(K(), b - a * theta), max(K(), d - c * theta))
    initial = K(), x, y
    letters = []
    for round_index in range(a):
        axes = "XYY" if round_index < c - a else "XY"
        for axis in axes:
            label, phase = model.rotate(axis, x if axis == "X" else y)
            letters.append(label)
            if axis == "X":
                x = phase
            else:
                y = phase
    assert letters.count("X-") == b and letters.count("Y-") == d
    word = tuple(letters)
    u, v = a * theta - b, c * theta - d
    diagonal = (-(u + v) / 3, (2 * u - v) / 3, (2 * v - u) / 3)
    assert model.run(word, initial) == tuple(s + d_j for s, d_j in zip(initial, diagonal))
    assert model.cycle_rate(word) == -penalty(u, v) / (3 * len(word))
    return word

results = []
for period in range(2, 29):
    h, a, c, b, d = min(candidates(period))
    assert h == min(candidates(period, all_counts=True))[0] and h > 0
    word = physical_period(a, c, b, d)
    assert len(word) == period
    if period <= 8:
        assert max(model.cycle_rate(w) for w, end in model.words(0, period) if end == 0) == (
            -h / (3 * period)
        )
    results.append({"period": period, "rate": (-h / (3 * period)).out()})
p, q, old_p, old_q = 1, 2, 0, 1
pell = []
epsilon = theta * theta
for n in range(1, 10):
    if n % 2:
        assert q * theta - p == -epsilon
        assert 2 * K(0, 1) * q * epsilon == 1 - epsilon * epsilon
        pell.append({"period": 2 * q, "normalized_gap": (2 * q * epsilon / 3).out()})
    p, q, old_p, old_q = 2 * p + old_p, 2 * q + old_q, p, q
    epsilon = epsilon * theta
print(json.dumps({"periods": results, "complete_word_checks_through": 8, "odd_pell": pell}, indent=2))
