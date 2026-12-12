"""Independent exact audit: literal column minima, no import of author code."""
from collections import deque
from fractions import Fraction
from functools import total_ordering
from itertools import product
from pathlib import Path
import hashlib
import json
import os
import subprocess

ROOT = Path(__file__).resolve().parent
AUTHOR = ROOT.parent / "q61-three-next"
PIN = "a96cb6b2dda5d2195d0cfbc398ed4807e2d0c2e1"
THEORY = Path("/Users/macstudio/omega/trureturing-source-theories")


@total_ordering
class Exact:
    __slots__ = ("r", "s")

    def __init__(self, rational=0, radical=0):
        self.r = Fraction(rational)
        self.s = Fraction(radical)

    @staticmethod
    def lift(x):
        return x if isinstance(x, Exact) else Exact(x)

    @staticmethod
    def decode(x):
        return Exact(*x)

    def __add__(self, other):
        other = self.lift(other)
        return Exact(self.r + other.r, self.s + other.s)

    __radd__ = __add__

    def __neg__(self):
        return Exact(-self.r, -self.s)

    def __sub__(self, other):
        return self + -self.lift(other)

    def __rsub__(self, other):
        return self.lift(other) + -self

    def __mul__(self, other):
        other = self.lift(other)
        return Exact(self.r*other.r + 2*self.s*other.s,
                     self.r*other.s + self.s*other.r)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.lift(other)
        norm = other.r**2 - 2*other.s**2
        if not norm:
            raise ZeroDivisionError
        return self*Exact(other.r/norm, -other.s/norm)

    def sign(self):
        r, s = self.r, self.s
        if not s:
            return (r > 0) - (r < 0)
        if not r:
            return (s > 0) - (s < 0)
        if r > 0 and s > 0:
            return 1
        if r < 0 and s < 0:
            return -1
        test = r*r - 2*s*s if r > 0 else 2*s*s - r*r
        assert test != 0  # sqrt(2) is irrational
        return (test > 0) - (test < 0)

    def __eq__(self, other):
        if not isinstance(other, (Exact, int, Fraction)):
            return NotImplemented
        other = self.lift(other)
        return self.r == other.r and self.s == other.s

    def __hash__(self):
        return hash((self.r, self.s))

    def __lt__(self, other):
        return (self - other).sign() < 0

    def __abs__(self):
        return self if self.sign() >= 0 else -self

    def data(self):
        return [str(self.r), str(self.s)]


ZERO, S = Exact(), Exact(0, 1)


def update(row, matrix):
    return tuple(min(row[i] + matrix[i][j] for i in range(2)
                     if row[i] is not None) for j in range(2))


def difference(row):
    return row[0] - row[1]


def mean(row):
    return (row[0] + row[1])/2


def matrix_step(x, matrix):
    row = update((x/2, -x/2), matrix)
    return difference(row), mean(row)


def clip(x, radius):
    return min(radius, max(-radius, x))


def generic_matrices(p, q, radius, tp, tn, rho):
    return {
        "P": ((tp+p/2, tp+p/2+radius), (tp-p/2+radius, tp-p/2)),
        "N": ((tn-q/2, tn-q/2+radius), (tn+q/2+radius, tn+q/2)),
        "J": ((rho+radius, rho), (rho, rho+radius)),
    }


def literal_finite():
    # Typed directly from (19), independently of Q/clip construction.
    return {
        "P": ((Exact(Fraction(3, 2)), Exact(Fraction(21, 8))),
              (Exact(Fraction(13, 8)), Exact(Fraction(1, 2)))),
        "N": ((1-S/2, Fraction(17, 8)-S/2),
              (Fraction(17, 8)+S/2, 1+S/2)),
        "J": ((Exact(Fraction(423, 200)), Exact(Fraction(99, 100))),
              (Exact(Fraction(99, 100)), Exact(Fraction(423, 200)))),
    }


def literal_critical(rho):
    # Typed directly from (16).
    radius = (1+S)/2
    return {
        "P": ((Exact(Fraction(3, 2)), 2+S/2), (1+S/2, Exact(Fraction(1, 2)))),
        "N": ((-S/2, Exact(Fraction(1, 2))), (Fraction(1, 2)+S, S/2)),
        "J": ((rho+radius, rho), (rho, rho+radius)),
    }


def execute(word, matrices, row=(ZERO, ZERO), radius=None, require_uncut=False):
    for letter in word:
        old_x = difference(row)
        row = update(row, matrices[letter])
        if require_uncut:
            d = 1 if letter == "P" else -S if letter == "N" else ZERO
            intended = -old_x if letter == "J" else old_x + d
            assert -radius <= intended <= radius
            assert difference(row) == intended
    return row


def graph(matrices, alphabet):
    states = [ZERO]
    edges = {}
    prefixes = {ZERO: ""}
    for x in states:
        edges[x] = []
        for letter in alphabet:
            y, gain = matrix_step(x, matrices[letter])
            edges[x].append((letter, y, gain))
            if y not in prefixes:
                prefixes[y] = prefixes[x] + letter
                states.append(y)
                assert len(states) < 5000
    return states, edges, prefixes


def provenance():
    receipt = json.loads((AUTHOR/"source-receipt.json").read_text())
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0")
    volumes = []
    for item in receipt["volumes"]:
        content = subprocess.check_output(
            ["git", "-C", str(THEORY), "show", PIN+":"+item["path"]], env=env)
        digest = hashlib.sha256(content).hexdigest()
        assert digest == item["sha256"] and len(content) == item["bytes"]
        assert content == (THEORY/item["path"]).read_bytes()
        volumes.append(dict(path=item["path"], sha256=digest, bytes=len(content)))
    continuation = Path(receipt["requested_continuation"]["path"]).read_bytes()
    pinned = subprocess.check_output([
        "git", "-C", str(THEORY), "show", PIN+
        ":replay/q61-three-matrix-membership-218/q61-three-matrix-membership/proof.txt"], env=env)
    assert continuation == pinned
    assert hashlib.sha256(continuation).hexdigest() == receipt["requested_continuation"]["sha256"]
    primary = Path(receipt["primary"]["cached_file"]).read_bytes()
    assert hashlib.sha256(primary).hexdigest() == receipt["primary"]["sha256"]
    return dict(pin=PIN, volumes=volumes,
                continuation_sha256=hashlib.sha256(continuation).hexdigest(),
                primary_sha256=hashlib.sha256(primary).hexdigest(),
                author_files={name: hashlib.sha256((AUTHOR/name).read_bytes()).hexdigest()
                              for name in ("proof.txt", "replay.py", "replay-output.json", "source-receipt.json")})


def normal_forms():
    count = contacts = strict_clips = 0
    for radius in (Exact(Fraction(1, 4)), Exact(Fraction(9, 8)), (1+S)/2, Exact(2)):
        p, q, tp, tn, rho = Exact(1), S, 1-S/3, S/7-2, 1-S
        matrices = generic_matrices(p, q, radius, tp, tn, rho)
        cuts = {-3*radius, 3*radius, -radius, radius, ZERO,
                radius-p, -radius-p, q-radius, q+radius}
        ordered = sorted(cuts)
        samples = cuts | {(a+b)/2 for a, b in zip(ordered, ordered[1:])}
        for x in samples:
            for translation in (ZERO, Fraction(17, 13)-S/7):
                row = (translation+x/2, translation-x/2)
                for letter, matrix in matrices.items():
                    out = update(row, matrix)
                    if letter == "J":
                        expected_x = -clip(x, radius)
                        expected_g = rho-abs(x-clip(x, radius))/2
                    else:
                        d, reward = (p, tp) if letter == "P" else (-q, tn)
                        raw = x+d
                        expected_x = clip(raw, radius)
                        expected_g = reward-abs(raw-expected_x)/2
                        contacts += int(raw == radius or raw == -radius)
                        strict_clips += int(raw != expected_x)
                    assert difference(out) == expected_x
                    assert mean(out)-mean(row) == expected_g
                    assert min(out) == mean(out)-abs(difference(out))/2
                    count += 1
    assert literal_finite() == generic_matrices(Exact(1), S, Exact(Fraction(9, 8)),
                                                Exact(1), Exact(1), Exact(Fraction(99, 100)))
    assert literal_critical(1-S) == generic_matrices(Exact(1), S, (1+S)/2,
                                                   Exact(1), ZERO, 1-S)
    return dict(literal_matrix_cases=count, translation_contacts=contacts,
                strict_translation_clips=strict_clips, tested_outside_output_strip=True)


def certify_finite(data):
    matrices = literal_finite()
    items = [("PNJ", data["finite_wider_case"])] + [
        (c["alphabet"], c) for c in data["finite_wider_pairs"]]
    results = []
    for alphabet, cert in items:
        states, edges, prefixes = graph(matrices, alphabet)
        supplied = [Exact.decode(x) for x in cert["signed_states"]]
        assert len(set(supplied)) == len(supplied)
        assert set(states) == set(supplied)
        assert len(states) == cert["states"]
        potentials = dict(zip(supplied, map(Exact.decode, cert["upper_potential"])))
        assert len(potentials) == len(states)
        lam = Exact.decode(cert["value"])
        checked = 0
        for x in states:
            for _, y, gain in edges[x]:
                assert gain <= lam + potentials[y] - potentials[x]
                checked += 1
        start = Exact.decode(cert["cycle_start"])
        actual = execute(prefixes[start], matrices)
        assert difference(actual) == start
        after = execute(cert["cycle"], matrices, actual)
        gain = mean(after)-mean(actual)
        assert difference(after) == start
        assert gain == lam*len(cert["cycle"])
        assert min(after)-min(actual) == gain
        if "cycle_gain" in cert:
            assert gain == Exact.decode(cert["cycle_gain"])
        full = Exact.decode(data["finite_wider_case"]["value"])
        if alphabet != "PNJ":
            assert full > lam
            assert full-lam == Exact.decode(cert["full_minus_pair"])
        clips = 0
        row = actual
        radius = Exact(Fraction(9, 8))
        for letter in cert["cycle"]:
            if letter != "J":
                raw = difference(row)+(1 if letter == "P" else -S)
                clips += int(not -radius <= raw <= radius)
            row = update(row, matrices[letter])
        results.append(dict(alphabet=alphabet, states=len(states), edges=checked,
                            value=lam.data(), physical_prefix=prefixes[start],
                            cycle=cert["cycle"], cycle_length=len(cert["cycle"]),
                            cycle_gain=gain.data(), cycle_strict_clips=clips,
                            full_minus_value=(full-lam).data()))
    # Explicit same-sign uncut transition and true first N reset.
    radius = Exact(Fraction(9, 8))
    x, gain = matrix_step(-radius, matrices["P"])
    assert x == Exact(Fraction(-1, 8)) and gain == 1
    first = update((ZERO, ZERO), matrices["N"])
    assert difference(first) == -radius
    assert mean(first) == Fraction(25, 16)-S/2
    assert min(first) == 1-S/2
    assert results[0]["cycle_length"] == 56 and results[0]["cycle_strict_clips"] == 0
    assert results[0]["cycle_gain"] == Exact(Fraction(2799, 50)).data()
    assert 2*5600**2 == 62720000 and 7729**2 == 59737441
    assert Exact(Fraction(-7729, 81200), Fraction(5600, 81200)) > ZERO
    return results


def offline():
    matrices = literal_finite()
    cases = walks = 0
    bound = Fraction(9, 8)+S
    for n in range(1, 6):
        for symbols in product("PNJ", repeat=n):
            word = "".join(symbols)
            free = min(execute(word, matrices))
            for start in (None, 0, 1):
                best = None
                for bob in product(range(2), repeat=n+1):
                    if start is not None and bob[0] != start:
                        continue
                    payoff = sum((matrices[e][bob[k]][bob[k+1]]
                                  for k, e in enumerate(word)), ZERO)
                    best = payoff if best is None else min(best, payoff)
                    walks += 1
                initial = (ZERO, ZERO) if start is None else (
                    (ZERO, None) if start == 0 else (None, ZERO))
                row = initial
                for e in word:
                    row = update(row, matrices[e])
                assert best == min(row)
                assert free <= best <= free+bound
                cases += 1
    assert (cases, walks) == (1089, 37320)
    return dict(alice_word_start_cases=cases, complete_bob_walks=walks)


def cap_checks():
    endpoint_count = horizons = 0
    lam = 2-S
    for radius in ((1+S)/2, Exact(2), Exact(4)):
        for slope in (S-1, 1-S, Exact(Fraction(1, 2)), Exact(Fraction(-1, 2)), ZERO):
            cap = lam-2*radius*abs(slope)
            tp, tn = lam+slope, lam-slope*S
            for rho in (cap, cap-1):
                matrices = generic_matrices(Exact(1), S, radius, tp, tn, rho)
                endpoints = {-radius, radius, ZERO}
                endpoints.update(x for x in (radius-1, S-radius) if -radius <= x <= radius)
                sorted_points = sorted(endpoints)
                samples = endpoints | {(a+b)/2 for a, b in zip(sorted_points, sorted_points[1:])}
                for x in samples:
                    for letter in "PNJ":
                        y, gain = matrix_step(x, matrices[letter])
                        assert gain <= lam+slope*(y-x)
                        assert slope*y-abs(y)/2 <= ZERO
                        endpoint_count += 1
            matrices = generic_matrices(Exact(1), S, radius, tp, tn, cap)
            row, seen = (ZERO, ZERO), {ZERO}
            for n in range(1, 1001):
                x = difference(row)
                letter = "P" if x < (1+S)/2-1 else "N"
                row = execute(letter, matrices, row, radius, True)
                y = difference(row)
                assert y not in seen
                seen.add(y)
                assert mean(row) == n*lam+slope*y
                assert n*lam-(Fraction(1, 2)+abs(slope))*radius <= min(row) <= n*lam
                horizons += 1
    assert (Fraction(1, 2)+S-1)*(1+S)/2 == (3+S)/4
    return dict(literal_cap_branch_endpoint_and_midpoint_checks=endpoint_count,
                actual_rotation_horizons=horizons, phases_per_rotation=1001,
                tested_slope_signs_and_closed_endpoints=True)


def strict_certificate(data):
    cert = data["strict_above_cap"]
    rho = Fraction(101, 100)-S
    radius, lam, slope = (1+S)/2, 2-S, S-1
    assert rho == Exact.decode(cert["rho"])
    matrices = literal_critical(rho)
    a, b = map(Exact.decode, (cert["a"], cert["b"]))
    initial = execute(cert["prefix"], matrices, radius=radius, require_uncut=True)
    assert difference(initial) == a
    intermediate = execute(cert["translation_word"], matrices, initial, radius, True)
    assert difference(intermediate) == b
    word = cert["translation_word"]+"J"+cert["translation_word"][::-1]+"J"
    assert word == cert["period"] and len(word) == cert["period_length"] == 480
    assert set(word) == set("PNJ")
    after = execute(word, matrices, initial, radius, True)
    assert difference(after) == a
    gain = mean(after)-mean(initial)
    rate = gain/len(word)
    gap = rate-lam
    assert gain == Exact.decode(cert["period_gain"])
    assert rate == Exact.decode(cert["period_rate"])
    assert gap == Exact.decode(cert["rate_minus_baseline"])
    assert gap == Exact(Fraction(-33799, 24000), Fraction(239, 240)) and gap > ZERO
    assert gain == len(word)*lam+2*(slope*(b-a)+rho-lam)
    # Same complete physical word and bounded fixed/free score comparison.
    full_word = cert["prefix"]+3*word
    free = execute(full_word, matrices)
    for start in (0, 1):
        row = (ZERO, None) if start == 0 else (None, ZERO)
        for e in full_word:
            row = update(row, matrices[e])
        assert min(free) <= min(row) <= min(free)+radius+S
    return dict(prefix_length=len(cert["prefix"]), period_length=len(word),
                a=a.data(), b=b.data(), gain=gain.data(), rate=rate.data(),
                gap=gap.data(), all_steps_literal_and_uncut=True,
                actual_prefix_and_three_periods_fixed_starts_checked=True)


def additional_strict_returns():
    results = []
    for radius, slope in ((Exact(2), S-1), (Exact(2), 1-S),
                          (Exact(4), S-1), ((1+S)/2, Exact(Fraction(1, 2))),
                          ((1+S)/2, Exact(Fraction(-1, 2))), (Exact(2), ZERO)):
        lam, delta = 2-S, Exact(Fraction(1, 100))
        cap = lam-2*radius*abs(slope)
        rho = cap+delta
        matrices = generic_matrices(Exact(1), S, radius, lam+slope, lam-slope*S, rho)
        if not slope.sign():
            after = execute("J", matrices)
            assert difference(after) == ZERO and mean(after) == rho > lam
            results.append(dict(R=radius.data(), h=slope.data(), period="J", gap=(rho-lam).data()))
            continue
        eps = min(delta/(4*abs(slope)), radius/4, (1+S)/10)
        row = (ZERO, ZERO)
        prefix = []

        def append(letter, word):
            nonlocal row
            row = execute(letter, matrices, row, radius, True)
            word.append(letter)
            assert len(word) < 20000

        def seek(lower, low_end, word):
            while difference(row) < lower:
                append("P", word)
            while difference(row) >= lower+1+S:
                append("N", word)
            while not (difference(row) < lower+eps if low_end else
                       difference(row) > lower+1+S-eps):
                append("P" if difference(row) < lower+S else "N", word)

        seek(-radius if slope > ZERO else radius-1-S, slope > ZERO, prefix)
        a, initial = difference(row), row
        u = []
        seek(radius-1-S if slope > ZERO else -radius, slope < ZERO, u)
        b = difference(row)
        period = "".join(u)+"J"+"".join(u)[::-1]+"J"
        after = execute(period, matrices, initial, radius, True)
        gain = mean(after)-mean(initial)
        assert difference(after) == a
        assert gain == len(period)*lam+2*(slope*(b-a)+rho-lam)
        assert gain/len(period) > lam
        results.append(dict(R=radius.data(), h=slope.data(), prefix_length=len(prefix),
                            period_length=len(period), a=a.data(), b=b.data(),
                            gap=(gain/len(period)-lam).data(), strict_clips=0))
    return results


def constrained_controller():
    # Primitive, constrained, with two distinct parallel N edges 0 -> 1.
    controller = {
        0: [("a", 0, "P"), ("b", 1, "N"), ("b_parallel", 1, "N")],
        1: [("c", 0, "P"), ("d", 1, "N"), ("e", 0, "J")],
    }
    matrices = literal_finite()
    count_states = []
    checked = 0
    for start in (0, 1):
        reached = {(start, ZERO)}
        queue = deque(reached)
        transitions = {}
        while queue:
            v, x = queue.popleft()
            records = []
            for identity, w, label in controller[v]:
                y, g = matrix_step(x, matrices[label])
                target = (w, y)
                records.append((identity, target, g))
                if target not in reached:
                    reached.add(target)
                    queue.append(target)
            transitions[v, x] = records
        assert len(reached) <= 2*67
        count_states.append(len(reached))
        paths = [(start, (ZERO, ZERO), ZERO)]
        for n in range(1, 6):
            nxt = []
            for v, row, accumulated in paths:
                for identity, w, label in controller[v]:
                    new_row = update(row, matrices[label])
                    rec = next(r for r in transitions[v, difference(row)] if r[0] == identity)
                    _, (v2, x2), g = rec
                    assert (v2, x2) == (w, difference(new_row))
                    assert accumulated+g == mean(new_row)
                    assert min(new_row) == accumulated+g-abs(x2)/2
                    nxt.append((w, new_row, accumulated+g))
                    checked += 1
            paths = nxt
    return dict(reachable_product_states_by_start=count_states,
                literal_legal_paths_through_horizon_five=checked,
                primitive_and_parallel_edge_identity_retained=True)


def main():
    proof_hash_before = hashlib.sha256((AUTHOR/"proof.txt").read_bytes()).hexdigest()
    data = json.loads((AUTHOR/"replay-output.json").read_text())
    out = dict(independence="No author imports; independent exact arithmetic and literal matrix minima",
               arithmetic="Q(sqrt(2)), rational coefficients and exact square comparisons",
               provenance=provenance(), normal_forms=normal_forms(),
               finite_certificates=certify_finite(data), offline=offline(),
               wide_cap=cap_checks(), strict_return=strict_certificate(data),
               additional_above_cap_returns=additional_strict_returns(),
               constrained_controller=constrained_controller())
    assert proof_hash_before == hashlib.sha256((AUTHOR/"proof.txt").read_bytes()).hexdigest()
    (ROOT/"independent-replay-output.json").write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps({k: v for k, v in out.items() if k != "provenance"}, indent=2))
    print("PASS: independent exact literal-matrix replay")


if __name__ == "__main__":
    main()
