#!/usr/bin/env python3
"""Independent exact audit: physical Kron fixture and continuous cell bounds.

No solver, numerical package, network request, or neighboring worker import.
The certificate integers denote rationals with denominator 10**12.
Run: python3 -B replay.py [--theory-repo PATH]
"""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations
from math import lcm
from pathlib import Path
import argparse
import json
import os
import subprocess


THEORY_SHA = "d937110b5b26f4d6ddd52ba0133f210f216e2885"
THEORY_PATH = "docs/develop/theory/VANISHING_CENTER_MASS_STAR_TRANSPORT.md"
THEORY_FILE_SHA256 = "1d52da54a9d1c242a382cabfa11872e0a8d51b33ae2586ac7711dbce9ac3167c"
CERT_SHA256 = "836b609c60f7e70c9a82295f02f7cef1407a652ae4349c616bd52ba2e45f0c67"
UNIT = 10**12
MASS = Q(11, 2)
G0 = Q(137966227, 518453760)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integrate(poly):
    return sum((a / (k + 1) for k, a in enumerate(poly)), Q(0))


def multiply(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    return out


def physical_fixture(x):
    """Build actual unit physical edges, retaining both ends of every loop."""
    require(sum(x) == 0 and sum(t*t for t in x) == Q(24, 25), "moment fibre")
    v = Q(25, 76)
    p = Q(-15875, 15504)
    q = {"a": v, "b": -v, "ta": Q(1), "tb": Q(-1)}
    phi = {"a": Q(0), "b": p, "ta": Q(59, 152), "tb": p-Q(59, 152)}
    # Each tuple: physical edge name, initial vertex, terminal vertex,
    # conductivity, capacity density. Physical length is always one.
    edges = [("lead-a", "a", "ta", Q(1), Q(1)),
             ("lead-b", "b", "tb", Q(1), Q(1)),
             ("loop-a", "a", "a", Q(5, 2), Q(5, 8)),
             ("loop-b", "b", "b", Q(5, 2), Q(5, 8))]
    for i, xi in enumerate(x):
        vertex = str(i)
        q[vertex] = v*xi
        phi[vertex] = p/2+xi*(-p/2+v/4)
        edges += [("loop-"+vertex, vertex, vertex, Q(1), Q(1, 4)),
                  ("a-"+vertex, "a", vertex, 1+xi, (1+xi)/4),
                  ("b-"+vertex, "b", vertex, 1-xi, (1-xi)/4)]
    require(sum(e[4] for e in edges) == MASS, "physical capacity")
    cells = {vertex: [] for vertex in q}
    harmonic_balance = {vertex: Q(0) for vertex in q}
    mean_q, energy, energy_prime = Q(0), Q(0), Q(0)
    for name, u, w, c, rho in edges:
        require(c > 0 and rho > 0, "positive physical edge")
        ell = Q(1) if rho == c else Q(1, 2)
        require(ell*ell == rho/c, "thermal coordinate")
        qu, qw = q[u], q[w]
        jump = phi[w]-phi[u]
        derivative = [jump+(rho/c)*(2*qu+qw)/6,
                      -(rho/c)*qu, -(rho/c)*(qw-qu)/2]
        require(integrate(derivative) == jump, "potential endpoint values")
        # -(c phi')' = rho q, coefficient by coefficient.
        require(-c*derivative[1] == rho*qu, "Poisson constant coefficient")
        require(-2*c*derivative[2] == rho*(qw-qu), "Poisson linear coefficient")
        m = rho/(ell*MASS)
        outgoing = (c*derivative[0]/MASS, -c*sum(derivative)/MASS)
        require(sum(outgoing) == rho*(qu+qw)/(2*MASS), "edge flux sum")
        cells[u].append((name+":0", m, outgoing[0]))
        cells[w].append((name+":1", m, outgoing[1]))
        harmonic_balance[u] += c*(qw-qu)
        harmonic_balance[w] += c*(qu-qw)
        mean_q += rho*(qu+qw)/(2*MASS)
        squared = multiply(derivative, derivative)
        energy += c*integrate(squared)/MASS
        energy_prime -= c*integrate(multiply(squared, [qu, qw-qu]))/MASS
    require(mean_q == 0, "probability normalization for all preparations")
    require(all(harmonic_balance[z] == 0 for z in q if z not in ("ta", "tb")),
            "physical harmonic Kirchhoff equation")
    require(harmonic_balance["ta"] == -Q(51, 76), "tip DC admittance")
    require(all(sum(d for _, _, d in rows) == 0 for rows in cells.values()),
            "tangent Kirchhoff equation, including loop ends")
    require(energy == G0, "pinned tangent energy")
    require(energy_prime == -Q(1046875, 179102208)*sum(t**3 for t in x),
            "pinned first derivative of tangent energy")
    # These three entries are the common core elimination matrix numerator.
    response_moments = [sum((1+t)**2 for t in x),
                        sum(1-t*t for t in x), sum((1-t)**2 for t in x)]
    require(response_moments == [Q(99, 25), Q(51, 25), Q(99, 25)],
            "full two-port matrix invariants")
    return cells, {"capacity": str(MASS), "tangent_energy": str(energy),
                   "tangent_energy_derivative": str(energy_prime),
                   "response_moments": list(map(str, response_moments))}


def uniform_moments(left, right):
    require(0 <= left <= right, "nonnegative radial interval")
    return ((left+right)/2, (left*left+left*right+right*right)/3)


def interval_bounds(value):
    """Outward rounding, only after the entire rational calculation."""
    n = value.numerator*UNIT
    lo = n//value.denominator
    hi = -((-n)//value.denominator)
    return Q(lo, UNIT), Q(hi, UNIT)


def certify_cell(rows, n, payload):
    labels, m, d = zip(*rows)
    count, degree = n+1, len(rows)
    v = [di/mi for mi, di in zip(m, d)]
    radius = Q(3, 2)*max(map(abs, v))
    if radius == 0:
        require(payload == {}, "zero cell needs no certificate")
        return Q(0), Q(0), {"labels": list(labels), "radius": "0"}
    step = radius/n
    require(set(payload) == {"duals", "prices", "moves"}, "certificate fields")
    require(len(payload["duals"]) == 2*degree*count, "dual dimensions")
    require(len(payload["prices"]) == degree, "price dimensions")
    require(all(type(z) is int for z in payload["duals"]+payload["prices"]),
            "integer dual encoding")
    potentials = [Q(z, UNIT) for z in payload["duals"]]
    require(all(z <= 0 for z in potentials), "nonpositive capacity potentials")
    prices = [Q(z, UNIT) for z in payload["prices"]]
    alpha = [potentials[i*count:(i+1)*count] for i in range(degree)]
    beta = [potentials[(degree+i)*count:(degree+i+1)*count] for i in range(degree)]
    offset = {(i, j): (v[i]*v[i]+v[j]*v[j])/2
              for i, j in permutations(range(degree), 2)}
    denominator = lcm(UNIT, (step*step).denominator,
                      *(z.denominator for z in offset.values()))

    def encode(value):
        scaled = value*denominator
        require(scaled.denominator == 1, "lossless integer inequality scaling")
        return scaled.numerator

    ai = [[encode(z) for z in row] for row in alpha]
    bi = [[encode(z) for z in row] for row in beta]
    li = [encode(z) for z in prices]
    square = [encode(step*step*k*k) for k in range(2*n+1)]
    worst = 0
    checks = 0
    for i, j in offset:
        fixed = li[j]-li[i]+encode(offset[i, j])
        for s in range(count):
            for t in range(count):
                worst = max(worst, ai[i][s]+bi[j][t]+fixed-square[s+t])
                checks += 1
    shift = Q(worst, denominator)
    # Integrals of affine interpolation, less source shift and two gamma terms.
    integral = Q(0)
    for i in range(degree):
        for s in range(n):
            integral += m[i]*step*(alpha[i][s]+alpha[i][s+1]
                                     + beta[i][s]+beta[i][s+1])/2
    lower = integral + sum(prices[i]*d[i] for i in range(degree))
    lower -= sum(m)*radius*(shift+step*step/3)

    # First audit the rounded arc list against capacities in Voronoi cells.
    source = [[Q(0)]*count for _ in rows]
    target = [[Q(0)]*count for _ in rows]
    arcs = []
    for entry in payload["moves"]:
        require(len(entry) == 5 and all(type(z) is int for z in entry), "arc encoding")
        i, s, j, t, units = entry
        require(0 <= i < degree and 0 <= j < degree and i != j,
                "different physical half-edge labels")
        require(0 <= s <= n and 0 <= t <= n and units > 0, "arc nodes and mass")
        amount = Q(units, UNIT)
        source[i][s] += amount
        target[j][t] += amount
        arcs.append((i, s, j, t, amount))
    scale = Q(1)
    for i in range(degree):
        for s in range(count):
            capacity = m[i]*step*(Q(1, 2) if s in (0, n) else 1)
            for usage in (source[i][s], target[i][s]):
                if usage:
                    scale = min(scale, capacity/usage)
    require(0 < scale <= 1, "positive common mass scale")

    # Actual evaluated primal: pack each node's used mass consecutively at
    # density m, separately for the source and target on each labelled ray.
    moments = []
    for usage in (source, target):
        side = []
        for i, row in enumerate(usage):
            endpoint = Q(0)
            intervals = []
            for amount in row:
                left = endpoint
                endpoint += scale*amount/m[i]
                intervals.append(uniform_moments(left, endpoint))
                require(m[i]*(endpoint-left) == scale*amount, "interval capacity")
            require(endpoint <= radius, "packed primal radius")
            side.append(intervals)
        moments.append(side)

    def integrated_kernel(i, j, left_moments, right_moments):
        x1, x2 = left_moments
        y1, y2 = right_moments
        return x2+2*x1*y1+y2-offset[i, j]

    upper = sum((scale*amount*integrated_kernel(i, j, moments[0][i][s], moments[1][j][t])
                 for i, s, j, t, amount in arcs), Q(0))
    residual = [d[i]-scale*(sum(target[i])-sum(source[i])) for i in range(degree)]
    require(sum(residual) == 0, "balanced exact flux residual")
    extra_mass = sum((z for z in residual if z > 0), Q(0))
    repaired_flux = [scale*(sum(target[i])-sum(source[i])) for i in range(degree)]
    if extra_mass:
        extra = [uniform_moments(radius, radius+abs(residual[i])/m[i])
                 for i in range(degree)]
        for i in range(degree):
            for j in range(degree):
                if residual[i] < 0 < residual[j]:
                    amount = -residual[i]*residual[j]/extra_mass
                    upper += amount*integrated_kernel(i, j, extra[i], extra[j])
                    repaired_flux[i] -= amount
                    repaired_flux[j] += amount
    require(repaired_flux == list(d), "continuous lifted primal has exact label flux")
    require(lower <= upper, "continuous weak duality")
    lo, _ = interval_bounds(lower)
    _, hi = interval_bounds(upper)
    return lower, upper, {"labels": list(labels), "m": list(map(str, m)),
                          "d": list(map(str, d)), "radius": str(radius),
                          "dual_inequalities": checks, "source_potential_shift": str(shift),
                          "primal_scale": str(scale), "added_primal_mass": str(extra_mass),
                          "outward_lower": str(lo), "outward_upper": str(hi)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theory-repo", type=Path)
    args = parser.parse_args()
    source_check = "fixed revision and manuscript hash recorded; optional local object check not requested"
    if args.theory_repo:
        data = subprocess.check_output(["git", "show", THEORY_SHA+":"+THEORY_PATH],
                  cwd=args.theory_repo, env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_OPTIONAL_LOCKS": "0"})
        require(sha256(data).hexdigest() == THEORY_FILE_SHA256, "fixed Theory manuscript bytes")
        source_check = "fixed Theory commit object and manuscript bytes checked read-only"
    raw = Path(__file__).with_name("fibre-certificate.input.json").read_bytes()
    require(sha256(raw).hexdigest() == CERT_SHA256, "retained certificate bytes")
    cert = json.loads(raw)
    require(cert["n"] == 190 and set(cert) == {"n", "B", "Aq"}, "complete n=190 fixture")
    designs = {"B": (Q(4, 5), Q(-2, 5), Q(-2, 5)),
               "Aq": (Q(44, 65), Q(-46, 65), Q(2, 65))}
    report = {"theory_commit": THEORY_SHA, "theory_file_sha256": THEORY_FILE_SHA256,
              "source_check": source_check, "certificate_sha256": CERT_SHA256,
              "n": cert["n"], "models": {}}
    bounds = {}
    for name, x in designs.items():
        cells, physics = physical_fixture(x)
        require(set(cert[name]) == set(cells), "all physical vertices recorded")
        lo, hi = Q(0), Q(0)
        audited_cells = {}
        for vertex, rows in cells.items():
            a, b, detail = certify_cell(rows, cert["n"], cert[name][vertex])
            audited_cells[vertex] = detail
            lo += a
            hi += b
        lower, _ = interval_bounds(lo)
        _, upper = interval_bounds(hi)
        bounds[name] = (lo, hi)
        report["models"][name] = {"physics": physics, "cells": audited_cells,
                 "outward_total_lower": str(lower), "outward_total_upper": str(upper)}
    gap = bounds["B"][0]-bounds["Aq"][1]
    require(gap > 0, "strict exact continuous separation B minus Aq")
    conservative_gap, _ = interval_bounds(gap)
    require(conservative_gap > 0, "positive outward rational gap")
    report["exact_gap_lower_bound"] = str(conservative_gap)
    report["checked_node_inequalities"] = sum(
        c.get("dual_inequalities", 0) for model in report["models"].values()
        for c in model["cells"].values())
    report["conclusion"] = "C_B - C_Aq >= exact_gap_lower_bound > 0"
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
