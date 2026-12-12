"""Replay row envelopes and finite-time threshold shortening with literal matrices."""

import argparse
from itertools import product
import json
from pathlib import Path
import runpy


def raw_step(row, matrix):
    return tuple(
        min(value + matrix[i][j] for i, value in enumerate(row) if value is not None)
        for j in range(2)
    )


def raw_word(row, labels, physical):
    for label in labels:
        row = raw_step(row, physical[label])
    return row


def controller_words(edges, horizon, start):
    yield (), (start,)
    if horizon:
        for source, target, label in edges:
            if source == start:
                for tail_labels, tail_sites in controller_words(edges, horizon - 1, target):
                    yield (label,) + tail_labels, (start,) + tail_sites


def check(root):
    source = runpy.run_path(str(root / "replay/q61-width-cap-219/replay.py"))
    K, sqrt2, zero, matrices = (source[name] for name in ("K", "S", "Z", "matrices"))
    P, N, J = (source[name] for name in ("P", "N", "J"))
    p, q, radius = sqrt2, K(1), K(5) / 4
    t_p, t_n, rho = p / 4, -q / 4, K(3)
    physical = matrices(p, q, radius, t_p, t_n, rho)
    controller = (
        (0, 0, P), (0, 0, N), (0, 1, P), (0, 1, N), (1, 2, J), (2, 0, J)
    )

    envelope_checks = 0
    for strip in ((p + q) / 2, radius, 2 * radius):
        strip_matrices = matrices(p, q, strip, t_p, t_n, rho)
        for x in (-strip, q - strip, zero, strip - p, strip):
            row = x / 2, -x / 2
            for length in range(7):
                by_count = [[] for _ in range(length + 1)]
                for labels in product((P, N), repeat=length):
                    by_count[labels.count(P)].append(raw_word(row, labels, strip_matrices))
                for a, candidates in enumerate(by_count):
                    b = length - a
                    virtual = matrices(a * p - b * q, q, strip, a * t_p + b * t_n, zero, rho)[P]
                    target = raw_step(row, virtual)
                    assert target in candidates
                    assert all(all(u >= v for u, v in zip(target, actual)) for actual in candidates)
                    envelope_checks += len(candidates)

    def shortcut(labels, sites):
        short = []
        row = (zero, zero)
        was_shortened = False
        cursor = 0
        while cursor < len(labels):
            end = cursor
            while end < len(labels) and labels[end] != J:
                end += 1
            if end - cursor <= 2:
                replacement = labels[cursor:end]
            else:
                u, v = sites[cursor], sites[end]
                was_shortened = True
                assert u == 0 and v in (0, 1)
                x = row[0] - row[1]
                replacement = () if u == v else (P if x + p <= radius else N,)
            if end < len(labels):
                replacement += (J,)
            short.extend(replacement)
            row = raw_word(row, replacement, physical)
            cursor = end + 1
        return short, row, was_shortened

    words_checked = shortened = 0
    threshold = K(2)
    # floor(B/gap) = 0, so delta = gap - B = 1/8.
    delta = K(1) / 8
    for start in range(3):
        for labels, sites in controller_words(controller, 8, start):
            short, short_row, changed = shortcut(labels, sites)
            original_row = raw_word((zero, zero), labels, physical)
            saved = len(labels) - len(short)
            assert all(
                s - threshold * len(short) >= o - threshold * len(labels) + delta * saved
                for s, o in zip(short_row, original_row)
            )
            words_checked += 1
            shortened += changed

    row = zero, zero
    phases = {zero}
    for circuits in range(1, 181):
        x = row[0] - row[1]
        letter = P if x < (p + q) / 2 - p else N
        row = raw_word(row, (letter, J, J), physical)
        next_x = row[0] - row[1]
        assert next_x not in phases
        assert -(p + q) / 2 <= next_x < (p + q) / 2
        assert (row[0] + row[1]) / 2 == 6 * circuits + next_x / 4
        phases.add(next_x)

    tilted_checks = 0
    for h in (-K(3) / 4, -K(1) / 2, K(1) / 2, K(3) / 4):
        tilted = matrices(p, q, radius, h * p, -h * q, rho)
        favored, disfavored = (P, N) if h > zero else (N, P)
        for start in range(3):
            for labels, _ in controller_words(controller, 6, start):
                replacement = tuple(favored if label == disfavored else label for label in labels)
                for initial in ((zero, zero), (zero, None), (None, zero)):
                    if not labels:
                        continue
                    actual = raw_word(initial, labels, tilted)
                    majorant = raw_word(initial, replacement, tilted)
                    assert all(a >= b for a, b in zip(majorant, actual))
                    tilted_checks += 1

    return {
        "threshold": threshold.data(),
        "cutoff": 2,
        "strict_gain_per_step_saved": delta.data(),
        "literal_envelope_rows": envelope_checks,
        "threshold_words": words_checked,
        "threshold_shortened_words": shortened,
        "distinct_exact_optimizer_phases": len(phases),
        "tilted_fixed_or_free_start_words": tilted_checks,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--theory", type=Path, default=Path(__file__).resolve().parents[2])
    print(json.dumps(check(parser.parse_args().theory), indent=2))
