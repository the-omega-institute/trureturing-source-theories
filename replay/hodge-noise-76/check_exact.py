#!/usr/bin/env python3
"""Portable publication adapter of the preserved author exact checks.

JSON goes to stdout; no files are written. Standard library only.

No floating point, BLAS, subprocesses, network, or large candidate search.
Candidate searches: 2<=m<=10, 1<=f<=3, at most C(12,9)=220 vectors.
Literal sparse walk powers: 2<=m<=12, order <=4(m/least_prime(m)).
The immutable predecessor replay supplies the graph, not the new conclusions.
"""
import os

for task_thread_var in (
    "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS",
):
    os.environ[task_thread_var] = "1"

import hashlib
import json
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial, gcd, lcm
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parent
PIN = "2d094fc83ee81b573a4d462a0dea28b780aa6316"

MANIFEST = json.loads((ROOT / "provenance.json").read_text())
for relative, expected in MANIFEST["author_sha256"].items():
    assert hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() == expected
source_raw = (ROOT.parents[1] / MANIFEST["source_path"]).read_bytes()
assert hashlib.sha256(source_raw[:MANIFEST["prior_source_length"]]).hexdigest() == MANIFEST["prior_source_sha256"]
section_start = source_raw.index(b"\n## 76.") + 1
section_end = source_raw.index("\n## 追加锚（本行以下为增补区）".encode(), section_start)
assert hashlib.sha256(source_raw[section_start:section_end]).hexdigest() == MANIFEST["section_76_sha256"]
PROVENANCE = json.loads((ROOT / "author/input-provenance.json").read_text())
assert PROVENANCE["theory_pin"] == PIN
replay_record = next(r for r in PROVENANCE["inputs"] if r["path"].endswith(".py"))
assert hashlib.sha256((ROOT.parent / "hodge-inverse-75/check_exact.py").read_bytes()).hexdigest() == replay_record["sha256"]
PRIOR = runpy.run_path(str(ROOT.parent / "hodge-inverse-75/check_exact.py"), run_name="pinned_input_only")
graph = PRIOR["graph"]
powers = PRIOR["powers"]
reduce_character = PRIOR["reduce_character"]
character = PRIOR["character"]
cyclotomic = PRIOR["cyclotomic"]


def least_prime(m):
    return next(p for p in range(2, m + 1) if m % p == 0)


def divisors(m):
    return [r for r in range(1, m + 1) if m % r == 0]


def phi(m):
    return sum(gcd(k, m) == 1 for k in range(m))


def add_vectors(x, y, sign=1):
    return tuple((x[i] if i < len(x) else 0) + sign * (y[i] if i < len(y) else 0)
                 for i in range(max(len(x), len(y))))


def canonical(m, x):
    v = reduce_character(m, x)
    degree = len(cyclotomic(m)) - 1
    return tuple(v[i] if i < len(v) else 0 for i in range(degree))


def moment(m, a, r):
    return canonical(m, character(m, a, r))


def imaginary_signature(m, a, r):
    return add_vectors(moment(m, a, r), moment(m, a, -r), -1)


def real_signature(m, a, r):
    return add_vectors(moment(m, a, r), moment(m, a, -r))


def nu(m, a):
    assert sum(a) == 0 and any(a)
    budget = sum(max(x, 0) for x in a)
    for r in range(1, m // least_prime(m) + 1):
        if any(moment(m, a, r)):
            assert m % r == 0 and r <= budget
            return (4 * r - 1 if any(imaginary_signature(m, a, r)) else 4 * r), r
    raise AssertionError("nonzero integer difference with all moments zero")


def H(m, r, s):
    n = m // r
    return [int(k % n == s % n) for k in range(m)]


def conductor(m, counts):
    out = 1
    for k, count in enumerate(counts):
        assert count >= 0
        if count:
            out = lcm(out, m // gcd(m, k))
    return out


def pair(m, r, kind):
    n = m // r
    h0 = H(m, r, 0)
    if kind == "even":
        assert n % 2 == 0
        left, right = h0, H(m, r, n // 2)
        expected_nu, conductors = 4 * r, (r, 2 * r)
    elif kind == "symmetric":
        assert n % 2 == 1 and n >= 3
        left = [2 * x for x in h0]
        right = [x + y for x, y in zip(H(m, r, 1), H(m, r, n - 1))]
        expected_nu, conductors = 4 * r, (r, m)
    elif kind == "odd":
        assert n >= 3
        left, right = h0, H(m, r, 1)
        expected_nu, conductors = 4 * r - 1, (r, m)
    else:
        raise AssertionError(kind)
    assert sum(left) == sum(right)
    a = [x - y for x, y in zip(left, right)]
    assert nu(m, a) == (expected_nu, r)
    assert (conductor(m, left), conductor(m, right)) == conductors
    # Common trivial padding preserves physicality and represented conductor.
    for padding in (0, 1, 4):
        lp, rp = left[:], right[:]
        lp[0] += padding
        rp[0] += padding
        assert sum(lp) == sum(rp) == sum(left) + padding
        assert (conductor(m, lp), conductor(m, rp)) == conductors
    return left, right, a, expected_nu


@lru_cache(None)
def literal_port_rows(m, tags, stage, branch):
    _, D, _, deg, adj = graph(m, tags)
    private = D + 1 + 2 * stage + branch
    # Positive diamond edge convention copied from the pinned graph replay.
    a, b, charge = (stage, private, 1) if branch else (private, stage, 0)
    max_order = 4 * (m // least_prime(m))
    aa = powers(adj, a, a, max_order)
    bb = powers(adj, b, b, max_order)
    edge = powers(adj, a, b, max_order, shift=-charge)
    assert {deg[a], deg[b]} in ({2, 3}, {2, 4})
    for j in range(max_order + 1):
        assert all(abs(r) <= j // 4 for r in aa[j])
        assert all(abs(r) <= j // 4 for r in bb[j])
        assert all(abs(r) <= (j + 1) // 4 for r in edge[j])
    for r in range(1, m // least_prime(m) + 1):
        assert aa[4 * r][r] >= 1 and bb[4 * r][r] >= 1
        assert edge[4 * r - 1][r] == 0
        assert edge[4 * r - 1][-r] >= 1
    return aa, bb, edge


def twice_Q_derivative(m, a, diag_a, diag_b, edge):
    """2 d^j[e^(4t) Delta Q]/dt^j, exactly in Q(zeta_lcm(m,4))."""
    ell = lcm(m, 4)
    step, imaginary = ell // m, ell // 4
    poly = [0] * ell
    for row in (diag_a, diag_b):
        for winding, weight in row.items():
            for k, count in enumerate(a):
                poly[(step * winding * k) % ell] += weight * count
    # 2 Im h = -i(h-conjugate(h)), retaining the actual oriented transport.
    for winding, weight in edge.items():
        for k, count in enumerate(a):
            poly[(imaginary + step * winding * k) % ell] -= weight * count
            poly[(imaginary - step * winding * k) % ell] += weight * count
    return canonical(ell, poly)


def twice_real_or_imag(m, a, r, imag=False):
    ell = lcm(m, 4)
    step, imaginary = ell // m, ell // 4
    poly = [0] * ell
    for k, count in enumerate(a):
        if imag:
            poly[(imaginary + step * r * k) % ell] -= count
            poly[(imaginary - step * r * k) % ell] += count
        else:
            poly[(step * r * k) % ell] += count
            poly[(-step * r * k) % ell] += count
    return canonical(ell, poly)


def check_literal_pair(m, tags, stage, branch, a, expected_nu, r):
    aa, bb, edge = literal_port_rows(m, tags, stage, branch)
    derivatives = [twice_Q_derivative(m, a, aa[j], bb[j], edge[j])
                   for j in range(expected_nu + 1)]
    assert all(not any(x) for x in derivatives[:expected_nu])
    assert any(derivatives[expected_nu])
    if expected_nu == 4 * r - 1:
        beta = edge[expected_nu][-r]
        expected = tuple(-beta * x for x in twice_real_or_imag(m, a, r, imag=True))
    else:
        alpha = aa[expected_nu][r] + bb[expected_nu][r]
        assert alpha >= 2
        expected = tuple(alpha * x for x in twice_real_or_imag(m, a, r))
    assert derivatives[-1] == expected
    return list(derivatives[-1])


def compositions(f, m):
    if m == 1:
        yield (f,)
    else:
        for x in range(f + 1):
            for rest in compositions(f - x, m - 1):
                yield (x,) + rest


def jet_key(m, counts):
    key = []
    for r in range(1, m // least_prime(m) + 1):
        key += [imaginary_signature(m, counts, r), real_signature(m, counts, r)]
    return tuple(key)


def power_of_prime(m):
    p = least_prime(m)
    x = m
    while x % p == 0:
        x //= p
    return x == 1


def bounded_rank_search(m, f):
    assert 2 <= m <= 10 and 1 <= f <= 3
    candidates = list(compositions(f, m))
    assert len(candidates) == comb(f + m - 1, m - 1) <= 220
    keyed = sorted((jet_key(m, n), n) for n in candidates)
    assert len({k for k, _ in keyed}) == len(keyed)
    best_order, best_pair = -1, None
    # Maximum common prefix is attained by adjacent lexicographic keys.
    # The first distinct feature is a C_r or A_r, hence its exact jet order.
    for (key1, n1), (key2, n2) in zip(keyed, keyed[1:]):
        feature = next(j for j, (x, y) in enumerate(zip(key1, key2)) if x != y)
        r = feature // 2 + 1
        order = 4 * r - (1 if feature % 2 == 0 else 0)
        difference = [x - y for x, y in zip(n1, n2)]
        assert nu(m, difference) == (order, r)
        if order > best_order:
            best_order, best_pair = order, [n1, n2]
    r_f = max(r for r in divisors(m) if r < m and r <= f)
    n = m // r_f
    assert best_order <= 4 * r_f
    assert best_order >= 4 * r_f - (0 if n % 2 == 0 or f >= 2 * r_f else 1)
    predicted = None
    if n % 2 == 0 or f >= 2 * r_f:
        predicted = 4 * r_f
    elif power_of_prime(m):
        predicted = 4 * r_f - 1
    else:
        g = m // least_prime(m)
        if m % 2 and g <= f < 2 * g:
            predicted = 4 * g - 1
    if predicted is not None:
        assert best_order == predicted
    return {"m": m, "f": f, "candidate_count": len(candidates),
            "r_f": r_f, "R_star": best_order,
            "closed_case_prediction": predicted, "attaining_pair": best_pair}


def rational_constants(m, f, R):
    degree = phi(lcm(m, 4)) // 2
    gamma = Fraction(1, 2 * (4 * f) ** (degree - 1))
    tau = min(Fraction(1, 8), gamma / (32 * f * 4 ** R))
    assert 16 * f * 4 ** R * tau / gamma <= Fraction(1, 2)
    s = gamma * tau ** R / (4 * f * factorial(R))
    assert tau > 0 and s > 0
    return {"m": m, "f": f, "R": R, "real_field_degree": degree,
            "gamma": str(gamma), "tau": str(tau),
            "separation_at_tau": str(s)}


def top_rank_checks():
    """At most ten symmetric period vectors per case; not the full rank class."""
    out = []
    for m in (3, 5, 7, 9):
        p = least_prime(m)
        g, degree = m // p, (p - 1) // 2
        for F in (2, 3, 4):
            T = F // 2
            periods = []
            for budget in range(T + 1):
                for x in compositions(budget, degree):
                    v = [0] * p
                    v[0] = F - 2 * budget
                    for s, count in enumerate(x, 1):
                        v[s] = v[-s] = count
                    periods.append(v)
            assert len(periods) == comb(T + degree, degree) <= 10
            full = []
            # A common trivial remainder also tests ranks not divisible by g.
            remainder = min(1, g - 1)
            f = g * F + remainder
            for v in periods:
                a = [v[k % p] for k in range(m)]
                a[0] += remainder
                assert sum(a) == f
                full.append(a)
            last_moments = [moment(m, a, g) for a in full]
            assert len(set(last_moments)) == len(full)
            for i, a in enumerate(full):
                for b in full[i + 1:]:
                    difference = [x - y for x, y in zip(a, b)]
                    assert nu(m, difference) == (4 * g, g)
                    assert all(not any(imaginary_signature(m, difference, r))
                               for r in range(1, m))
            R = 4 * g
            gamma = Fraction(1, 2 * (4 * f) ** (phi(lcm(m, 4)) // 2 - 1))
            tau = min(Fraction(1, 8), gamma / (32 * f * 4 ** R))
            b_top = Fraction(g, (4 * F) ** (degree - 1))
            tau_top = min(tau, gamma / b_top)
            assert tau_top <= tau and b_top * tau_top <= gamma
            out.append({"m": m, "p": p, "g": g, "f": f, "F": F,
                        "period_real_degree": degree, "M_sym": len(full),
                        "b_top": str(b_top), "tau_top": str(tau_top)})
    return out


def flux_checks():
    out = []
    for m, p in ((2, 2), (6, 2), (6, 3), (10, 5), (12, 3)):
        assert m % p == 0
        step = m // p
        for f in (1, 2, 3):
            candidates = []
            for counts in compositions(f, p):
                n = [0] * m
                for k, count in enumerate(counts):
                    n[step * k] = count
                candidates.append(n)
            best = 0
            for i, a in enumerate(candidates):
                for b in candidates[i + 1:]:
                    order, r = nu(m, [x - y for x, y in zip(a, b)])
                    assert r == 1
                    best = max(best, order)
            expected = 3 if p % 2 and f == 1 else 4
            assert best == expected
            out.append({"ambient_m": m, "exponent_p": p, "f": f,
                        "R_star": best, "candidate_count": len(candidates)})
    return out


def main():
    families, literal_count = [], 0
    # Each m contributes only proper divisors, not arbitrary spectra.
    for m in range(2, 13):
        for r in divisors(m)[:-1]:
            n = m // r
            kinds = ["even"] if n % 2 == 0 else ["symmetric"]
            if n >= 3:
                kinds += ["odd"]
            for kind in kinds:
                left, right, a, order = pair(m, r, kind)
                # Explicitly bounded arithmetic family may have first r>g;
                # this is impossible because r is a proper divisor: r<=g.
                assert r <= m // least_prime(m)
                ports = [(0, 0), (0, 1), (m // 2, 0), (m // 2, 1)]
                leading = []
                for stage, branch in ports:
                    leading.append(check_literal_pair(m, 0, stage, branch, a, order, r))
                    literal_count += 1
                if m in (2, 3):
                    tags = 3 * ((4 * m - 1).bit_length())
                    for branch in (0, 1):
                        leading.append(check_literal_pair(m, tags, 0, branch, a, order, r))
                        literal_count += 1
                families.append({"m": m, "r": r, "kind": kind,
                                 "rank": sum(left), "nu": order,
                                 "conductors": [conductor(m, left), conductor(m, right)],
                                 "multiplicities": [left, right],
                                 "twice_leading_derivatives_at_checked_ports": leading})
    searches = [bounded_rank_search(m, f) for m in range(2, 11) for f in (1, 2, 3)]
    constants = [rational_constants(m, f, max(s["R_star"] for s in searches
                                                if s["m"] == m and s["f"] == f))
                 for m, f in ((2, 1), (3, 1), (3, 2), (5, 2), (6, 3), (9, 3))]
    output = {
        "status": "PASS", "theory_pin": PIN,
        "proof_sha256": hashlib.sha256((ROOT / "author/instrument-noise-proof.txt").read_bytes()).hexdigest(),
        "check_script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "predecessor_replay_sha256": replay_record["sha256"],
        "arithmetic": "exact integers, rational numbers and cyclotomic remainders",
        "numeric_threads": 1, "literal_port_family_checks": literal_count,
        "candidate_search_maximum": 220, "candidate_search_total": sum(s["candidate_count"] for s in searches),
        "families": families, "bounded_rank_searches": searches,
        "rational_noise_margins": constants, "actual_flux_restrictions": flux_checks(),
        "top_rank_prefactor_checks": top_rank_checks(),
        "scope": "Finite corroboration only; all-parameter proofs are in instrument-noise-proof.txt. No numerical LW test.",
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
