#!/usr/bin/env python3
"""Independent exact endpoint audit; Python 3 standard library, no sibling imports.

Run: python3 -B replay.py [--output result.json]
All comparisons use rational arithmetic in the positive embedding of Q(sqrt(2)).
Endpoint equality certifies each closed z interval by monotonicity and the
1-Lipschitz property of min(A,z+B); no interval splitting or sampling is used.
"""
import argparse
import hashlib
import json
from dataclasses import dataclass
from fractions import Fraction
from functools import total_ordering
from pathlib import Path


@total_ordering
@dataclass(frozen=True)
class Q2:
    a: Fraction = Fraction(0)
    b: Fraction = Fraction(0)

    def __post_init__(self):
        object.__setattr__(self, "a", Fraction(self.a))
        object.__setattr__(self, "b", Fraction(self.b))

    @staticmethod
    def cast(x):
        return x if isinstance(x, Q2) else Q2(x)

    def __add__(self, other):
        other = self.cast(other)
        return Q2(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        other = self.cast(other)
        return Q2(self.a * other.a + 2 * self.b * other.b,
                  self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        denominator = other.a**2 - 2 * other.b**2
        if denominator == 0:
            raise ZeroDivisionError
        return self * Q2(other.a / denominator, -other.b / denominator)

    def __eq__(self, other):
        if not isinstance(other, (Q2, int, Fraction)):
            return NotImplemented
        other = self.cast(other)
        return self.a == other.a and self.b == other.b

    def __lt__(self, other):
        a, b = (self - self.cast(other)).coefficients()
        if a == 0:
            return b < 0
        if b == 0 or (a > 0) == (b > 0):
            return a < 0
        if a > 0:
            return a*a < 2*b*b
        return a*a > 2*b*b

    def __abs__(self):
        return -self if self < 0 else self

    def coefficients(self):
        return self.a, self.b

    def conjugate(self):
        return Q2(self.a, -self.b)

    def floor(self):
        # Rational enclosure from 1 < sqrt(2) < 2, then exact bisection.
        a, b = self.coefficients()
        left = min(a+b, a+2*b).__floor__() - 1
        right = max(a+b, a+2*b).__floor__() + 2
        while right-left > 1:
            middle = (left+right)//2
            if Q2(middle) <= self:
                left = middle
            else:
                right = middle
        return left

    def __str__(self):
        return f"{self.a} + ({self.b})*sqrt(2)"


ZERO, ONE, ROOT = Q2(), Q2(1), Q2(0, 1)
t = Q2(Fraction(1, 4), Fraction(2, 15))
r = Q2(Fraction(1, 5))
b = Q2(Fraction(1, 2), Fraction(1, 5))
v = Q2(Fraction(1, 25))
ell = Q2(Fraction(1, 3))
d, e, c = t-r, b-v, 3*b-2
h = 1-d-e
width = c+h
cut, top = ell+h, ell+width
z0 = 2*b-1
alpha, eta = c/width, (z0-ell)/width
gI, gP, gM = -t/3, (2-3*b-2*t)/3, (1-2*b-3*t)/3


def native(theta, toll, minus=False, y_axis=False, preparation=False):
    """Literal equation (1); permutation applies to both rows and columns."""
    a = theta - int(minus)
    C = [[ZERO, min(ONE, 1-a), ONE],
         [-max(ZERO, -a), ZERO, ONE],
         [ZERO, ONE if preparation else -toll, ZERO]]
    shift = (-a/3, 2*a/3, -a/3)
    permutation = (0, 2, 1) if y_axis else (0, 1, 2)
    return tuple(tuple(C[i][j]+shift[j]-(10 if preparation else 0)
                       for j in permutation) for i in permutation)


matrices = {"R": tuple(tuple(Q2(x) for x in row)
                        for row in ((0, 1, 1), (0, 0, 1), (0, 1, 0))),
            "L": ((Q2(-1),)*3,)*3}
for axis, theta, toll in (("X", t, r), ("Y", b, v)):
    for minus, sign in ((False, "+"), (True, "-")):
        matrices[axis+sign] = native(theta, toll, minus, axis == "Y")
        matrices["U"+axis+sign] = native(theta, toll, minus, axis == "Y", True)
matrices["UI"] = tuple(tuple(x-10 for x in row) for row in matrices["R"])


def multiply(A, B):
    return tuple(tuple(min(A[i][k]+B[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def compound(word):
    assert word
    result = matrices[word[0]]
    for label in word[1:]:
        result = multiply(result, matrices[label])
    return result


def apply(row, matrix):
    # None represents infinity in a prescribed-start INPUT row only.
    return tuple(min(row[i]+matrix[i][j] for i in range(3)
                     if row[i] is not None) for j in range(3))


def walk(row, word):
    for label in word:
        row = apply(row, matrices[label])
    return row


def normalized(row):
    scalar = min(row)
    return scalar, tuple(x-scalar for x in row)


def chart(z):
    return ZERO, z+d, z


def pairs(*letters):
    return tuple(item for letter in letters for item in (letter, "R"))


I = pairs("X+")
P = pairs("Y-", "Y+", "X+", "Y-", "X+")
M = pairs("Y+", "Y-", "X+", "X+", "X+")
E = I+P
S = pairs("X-")
words = {"I": I, "P": P, "M": M, "E": E, "S": S, "EP": E+P}
products = {name: compound(word) for name, word in words.items()}


def trace(row, word):
    """All nine native candidates at each physical edge, with scalar ledger."""
    records = []
    for label in word:
        columns = [tuple(row[i]+matrices[label][i][j] for i in range(3))
                   for j in range(3)]
        output = tuple(min(column) for column in columns)
        gain, phase = normalized(output)
        records.append({"physical_edge": label, "input_row": row,
                        "column_candidates": columns,
                        "winning_predecessors": [
                            [i for i, x in enumerate(column) if x == min(column)]
                            for column in columns],
                        "output_row": output, "scalar": gain,
                        "normalized_output": phase})
        row = output
    return records


def encode(value):
    if isinstance(value, Q2):
        return [str(value.a), str(value.b)]
    if isinstance(value, dict):
        return {key: encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(item) for item in value]
    return value


def main():
    assert __debug__, "Run without -O: mathematical checks use assertions."
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    # Every strict comparison in (5), expressed as a positive exact slack.
    slacks = {
        "r>0": r, "t>r": t-r, "1>t": 1-t,
        "v>0": v, "d>v": d-v, "b>d": b-d, "1>b": 1-b,
        "c>0": c, "h>0": h,
        "ell>0": ell, "ell>1-b": ell-(1-b),
        "ell>1-2t+r": ell-(1-2*t+r),
        "ell>2-2b-d": ell-(2-2*b-d),
        "cut<2-2b-v": 2-2*b-v-cut,
        "cut<3-3b-d": 3-3*b-d-cut,
        "top<1-d": 1-d-top,
        "d-v<1-b": 1-b-d+v,
        "1-b+d+t<1": b-d-t,
        "b+v<1-b+d+t": 1-2*b+d+t-v,
        "t<2b-1": 2*b-1-t, "c<2t": 2*t-c,
        "ell<z0": z0-ell, "z0<top": top-z0,
    }
    assert all(slack > ZERO for slack in slacks.values())
    assert alpha == Q2(Fraction(28350, 12791), Fraction(-11460, 12791))
    assert alpha.b and t.b and b.b and ZERO < alpha < ONE and ZERO < eta < ONE
    assert t < Q2(Fraction(1, 2)) and v < 2*b-Q2(Fraction(5, 6))
    assert len(matrices) == 11 and sum(len(row) for A in matrices.values() for row in A) == 99
    for adjacency in (((1, 9), (1, 0)), ((1, 4), (1, 0))):
        assert all(sum(adjacency[i][k]*adjacency[k][j] for k in range(2)) > 0
                   for i in range(2) for j in range(2))

    # Compact independently derived envelopes, valid for every real z at this fixture.
    # Each triple means gain + min(A_j,z+B_j), not a normalized/projective row.
    compact_envelopes = {
        "I": (gI, ((ZERO, ZERO), (ONE, d), (ONE, ZERO))),
        "P": (gP, ((ZERO, b-1), (1-h, c+d), (e, c))),
        "M": (gM, ((ZERO, -h), (1-h, d-h), (e, -h))),
        "S": ((1-t)/3, ((ZERO, d-1), (t, d-1), (ONE, ZERO))),
    }
    for name, (gain, envelopes) in compact_envelopes.items():
        matrix = products[name]
        assert tuple((matrix[0][j]-gain,
                      min(d+matrix[1][j], matrix[2][j])-gain)
                     for j in range(3)) == envelopes

    endpoints = []
    for name, lo, hi, gain, shift in (
            ("I", ell, top, gI, ZERO),
            ("P", ell, cut, gP, c),
            ("M", cut, top, gM, -h)):
        for z in (lo, hi):
            expected = tuple(gain+x for x in chart(z+shift))
            actual = apply(chart(z), products[name])
            assert actual == expected == walk(chart(z), words[name])
            # Each compounded column equals min(A,z+B); expected slopes 0,1,1.
            envelopes = [(products[name][0][j],
                          min(d+products[name][1][j], products[name][2][j]))
                         for j in range(3)]
            assert actual == tuple(min(A, z+B) for A, B in envelopes)
            endpoints.append({"branch": name, "z": z, "actual": actual,
                              "expected": expected, "column_envelopes_A_B": envelopes,
                              "physical_trace": trace(chart(z), words[name])})
    # Same physical input, different allowed words at the contact.
    assert normalized(apply(chart(cut), products["P"]))[1] == chart(top)
    assert normalized(apply(chart(cut), products["M"]))[1] == chart(ell)
    assert chart(top) != chart(ell)
    for z in (ell, top):
        residual = z+d-1+(1-t)/3
        expected = (residual, residual, z+(1-t)/3)
        assert apply(chart(z), products["S"]) == expected
        endpoints.append({"branch": "S", "z": z, "actual": expected,
                          "expected": expected,
                          "physical_trace": trace(chart(z), S)})
    entry = apply((ZERO,)*3, products["E"])
    entry_gain, entry_phase = normalized(entry)
    assert entry_gain == -t-Q2(Fraction(1, 3)) and entry_phase == chart(z0)

    # Explicit independent check of every intermediate normalized pair in (8),(9).
    def ledger(z, word, expected_pairs, gains):
        row, accumulated = chart(z), ZERO
        for index, (pair, gain) in enumerate(zip(expected_pairs, gains)):
            row = walk(row, word[2*index:2*index+2])
            accumulated += gain
            assert row == tuple(accumulated+x for x in (ZERO,)+pair)
    for z in (ell, cut):
        ledger(z, P, ((z+d, z+b-1), (z+d, z+2*b-1), (ONE, z+2*b-1),
                      (ONE, z+c), (z+c+d, z+c)),
               ((1-b)/3, -b/3, -t/3, (1-b)/3, -t/3))
    for z in (cut, top):
        ledger(z, M, ((z+d, ONE), (z+d, z-h), (z-h+d, z-h),
                      (z-h+d, z-h), (z-h+d, z-h)),
               (-b/3, (1-b)/3, -t/3, -t/3, -t/3))

    # Periodic competitor is outside the claimed P interval: test it separately.
    periodic_entry_gain, periodic_phase = normalized(apply(entry, products["P"]))
    assert periodic_phase == chart(e)
    assert apply(chart(e), products["P"]) == tuple(gP+x for x in chart(e))
    rho = (h*gP+c*gM)/(10*width)
    assert rho == Q2(Fraction(-45581, 767460), Fraction(-4504, 2877975))
    assert gP == Q2(0, Fraction(-13, 45))
    assert gM == Q2(Fraction(-1, 4), Fraction(-4, 15))
    assert gP-gM == (1-b+t)/3 > ZERO and gP/10 > rho

    # A concrete exact all-physical-horizon error constant for the chosen word.
    # Each edge changes the free-terminal minimum by at most C=max |M_ij|.
    C = max(abs(x) for label in ("X+", "X-", "Y+", "Y-", "R")
            for row in matrices[label] for x in row)
    horizon_constant = abs(entry_gain-12*rho)+abs(gM-gP)+9*(C+abs(rho))

    k = 128
    phases, macro_gains = [], []
    z, gain = z0, ZERO
    chosen = []
    for j in range(k+1):
        phases.append(z)
        macro_gains.append(gain)
        assert ell <= z < top
        n_j = (eta+j*alpha).floor()
        assert z == z0+j*c-n_j*width
        assert gain == j*gP+n_j*(gM-gP)
        assert abs(n_j-j*alpha) < ONE
        assert gain-10*j*rho == (n_j-j*alpha)*(gM-gP)
        if j < k:
            name = "P" if z < cut else "M"
            chosen.append(name)
            next_gain, next_row = normalized(apply(chart(z), products[name]))
            assert next_gain == (gP if name == "P" else gM)
            z, gain = next_row[2], gain+next_gain

    distinct = len(set(phases))
    assert distinct == k+1
    min_gap = min(abs(phases[j]-phases[i]) for j in range(k+1) for i in range(j))
    ordered = sorted(phases)
    circle_gap = max([ordered[j+1]-ordered[j] for j in range(k)]
                     + [width+ordered[0]-ordered[-1]])
    assert min_gap == Q2(Fraction(155, 4), Fraction(-137, 5))
    assert circle_gap == Q2(Fraction(981, 100), Fraction(-104, 15))
    assert Q2(Fraction(150, 300), Fraction(180, 300)) < Q2(Fraction(7, 5))
    for j in range(1, k+1):
        for i in range(j):
            m = j-i
            n = (eta+j*alpha).floor()-(eta+i*alpha).floor()
            assert 0 <= n <= m
            difference = phases[j]-phases[i]
            assert difference == Q2(Fraction(-150*m+3*n, 300),
                                    Fraction(180*m-80*n, 300))
            norm = difference*difference.conjugate()
            assert norm.b == 0 and (norm.a*90000).denominator == 1 and norm != ZERO
            assert abs(difference) > Q2(Fraction(1, 126000*m))

    # All padded prefixes are actually replayed on physical edges, scalar intact.
    word_prefix = E
    residuals = []
    for j, phase in enumerate(phases):
        word = word_prefix+I*(5*(k-j))
        assert len(word) == 12+10*k
        actual = walk((ZERO,)*3, word)
        scalar, row = normalized(actual)
        assert row == chart(phase)
        assert scalar == entry_gain+macro_gains[j]+5*(k-j)*gI
        residual = min(walk(actual, S))-scalar
        assert residual == phase+d-1+(1-t)/3
        residuals.append(residual)
        if j < k:
            word_prefix += words[chosen[j]]
    assert len(set(residuals)) == k+1

    start_checks = []
    for alice in ("A", "B", "free"):
        for bob in (0, 1, 2, "free"):
            row = tuple(ZERO if bob == "free" or bob == i else None for i in range(3))
            reset = (("R",) if alice == "B" else ())+ ("L",)
            reset_output = walk(row, reset)
            reset_gain, reset_phase = normalized(reset_output)
            assert reset_phase == (ZERO,)*3
            final_gain, phase = normalized(walk(row, reset+E))
            assert phase == chart(z0) and final_gain == reset_gain+entry_gain
            start_checks.append({"alice": alice, "bob": bob,
                                 "entry_time": len(reset+E), "scalar": final_gain})

    output = {
        "status": "PASS", "method": "exact raw matrices and closed interval endpoints",
        "arithmetic": "Q(sqrt(2)), coefficient pairs, positive embedding, no floats",
        "scope": "finite fixture; universal chamber justified separately in audit.txt",
        "parameters": dict(t=t, r=r, b=b, v=v, ell=ell),
        "derived": dict(d=d, e=e, c=c, h=h, W=width, z0=z0, alpha=alpha, eta=eta,
                        gI=gI, gP=gP, gM=gM, rho=rho),
        "chamber_positive_slacks": slacks,
        "all_eleven_native_matrices": matrices,
        "physical_words": words, "full_three_by_three_products": products,
        "compact_envelopes_gain_A_B": compact_envelopes,
        "eight_closed_endpoint_tests": endpoints,
        "entry": {"time": len(E), "gain": entry_gain, "row": entry_phase,
                  "physical_trace": trace((ZERO,)*3, E)},
        "periodic_competitor": {"entry_time": len(E+P), "entry_gain": periodic_entry_gain,
                                "eigenrow": periodic_phase, "period": P,
                                "period_gain": gP, "rate": gP/10,
                                "strict_improvement": gP/10-rho},
        "rotation_all_horizon_constant_n_ge_12": horizon_constant,
        "fixed_time": 12+10*k, "phases_and_residuals": distinct,
        "min_gap": min_gap, "max_circle_gap": circle_gap,
        "macros_P_M": [chosen.count("P"), chosen.count("M")],
        "twelve_start_resets": start_checks,
    }
    if args.output:
        args.output.write_text(json.dumps(encode(output), indent=2)+"\n")
    print("PASS: 11 native matrices / 99 finite entries; all 9 endpoints in each product")
    print("PASS: I,P,M and common suffix: 8 exact closed endpoint checks; no splitting")
    print("PASS: both contact outputs, physical normalization ledger, zero entry at time 12")
    print("PASS: 129 actual padded words at time 1292, 129 distinct common-suffix residuals")
    print("PASS: exact norm separation, 1/(504000*k) implication; 12 start reset checks")
    print("PASS: separate entered periodic eigenrow; rate", gP/10, "> rho", rho)
    print("minimum phase gap:", min_gap)
    print("maximum circular gap:", circle_gap)
    print("replay SHA256:", hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
