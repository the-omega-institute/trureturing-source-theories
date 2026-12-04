#!/usr/bin/env python3
"""Exact raw min-plus replay for the two alternating-convergent fixtures."""

from fractions import Fraction
import json
from pathlib import Path
import sys

import importlib.util
import os
SOURCE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get('Q61_REPLAY_OUT', str(SOURCE))).resolve()
ROOT.mkdir(parents=True, exist_ok=True)
ANTECEDENT = Path(os.environ.get('Q61_ANTECEDENT_DIR', str(SOURCE.parent.parent/'q61-reset-cutoff-pell-20261204'))).resolve()
spec = importlib.util.spec_from_file_location('q61_pinned_cutoff', ANTECEDENT/'cutoff-replay.py')
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
K, row_step = module.K, module.row_step

ALPHA = K(0, Fraction(1, 4))
S = 1 - ALPHA
ZERO = K()


def replay(epsilon, cutoff):
    matrices = {
        "A": ((ALPHA / 2, -ALPHA / 2), (ALPHA / 2 + S, -ALPHA / 2)),
        "B": ((-S / 2, -S / 2), (1 - S / 2, S / 2)),
        "Z": ((epsilon - S / 2, epsilon - S / 2),
              (epsilon + S / 2, epsilon + S / 2)),
    }
    phase = best = ZERO
    row = (ZERO, ZERO)
    winners = []
    selected_rates = {}
    for duration in range(1, cutoff + 1):
        rate = (epsilon - abs(phase - S) / 2) / duration
        assert row_step(row, matrices["Z"]) == (rate * duration,) * 2
        if duration in (17, 82, 99):
            selected_rates[str(duration)] = rate.pair()
        if rate > best:
            best = rate
            winners = [duration]
        elif rate == best:
            winners.append(duration)
        edge = "A" if phase < S else "B"
        phase = phase + ALPHA if edge == "A" else phase - S
        row = row_step(row, matrices[edge])
        assert row == (phase / 2, -phase / 2)
    assert epsilon / (cutoff + 1) < best
    return {
        "bonus": epsilon.pair(),
        "last_checked_duration": cutoff,
        "winners": winners,
        "value": best.pair(),
        "selected_rates": selected_rates,
    }


def main():
    tie = replay(K(Fraction(1, 164)), 2000)
    single = replay(K(Fraction(1, 200)), 2000)
    assert tie["winners"] == [17, 99] and tie["value"] == ["29/164", "-1/8"]
    assert single["winners"] == [99] and single["value"] == ["389/2200", "-1/8"]
    receipt = {
        "status": "PASS",
        "raw_min_plus_reset_checks": 4000,
        "exact_certificates": [tie, single],
    }
    (ROOT / "fixture-replay.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
