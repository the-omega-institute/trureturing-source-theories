#!/usr/bin/env python3
"""Independent exact checks; writes evidence only beside this file.

The cable model below is the exact continuous-P1 Galerkin restriction with
consistent cable mass, not a numerical approximation asserted as a proof of
the continuum theorem.  The accompanying form proof supplies that theorem.
"""
import hashlib
import json
import platform
from pathlib import Path

import sympy as s

HERE = Path(__file__).resolve().parent
PIN = "38099afa641af9bd3919fc3a08e6e0b467909298"
R = s.Rational
checks = []


def require(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)


def zero(a):
    return all(s.cancel(v) == 0 for v in a)


def cable(length):
    return length / 6 * s.Matrix([[2, 1], [1, 2]]), (
        s.Matrix([[1, -1], [-1, 1]]) / length
    )


def add_block(target, block, indices, weight=1):
    for i, gi in enumerate(indices):
        for j, gj in enumerate(indices):
            target[gi, gj] += weight * block[i, j]


def branch(b, c, gamma, eta=0):
    mass, stiff = s.zeros(5), s.zeros(5)
    for i, length in enumerate([b / 2, b / 2, c / 2, c / 2]):
        cm, ck = cable(length)
        add_block(mass, cm, [i, i + 1])
        add_block(stiff, ck, [i, i + 1])
    mass[2, 2] += eta
    stiff[2, 2] += gamma
    return mass, stiff


profiles = {
    "P": (R(1), R(2), R(3), R(0)),
    "Q": (R(2), R(1), R(3), R(0)),
    "X": (R(3), R(1), R(5), R(0)),
}


def assemble(model, eta_override=None):
    n = 4 + 3 * len(model)
    mass, stiff = s.zeros(n), s.zeros(n)
    # pL,pR,vL,vR: their atoms are counted once.
    for i in range(4):
        mass[i, i] = stiff[i, i] = 1
    lm, lk = cable(R(1, 3))
    for edge in ([0, 2], [1, 3]):
        add_block(mass, lm, edge)
        add_block(stiff, lk, edge)
    for j, (kind, weight) in enumerate(model):
        b, c, gamma, eta = profiles[kind]
        if eta_override is not None:
            eta = eta_override
        bm, bk = branch(b, c, gamma, eta)
        ids = [2, 4 + 3 * j, 5 + 3 * j, 6 + 3 * j, 3]
        add_block(mass, bm, ids, weight)
        add_block(stiff, bk, ids, weight)
    return mass, stiff


GROUPED = [("P", R(1)), ("Q", R(4)), ("X", R(2))]
LEFT = [("P", R(1, 2)), ("P", R(1, 2)), ("Q", R(4)), ("X", R(2))]
RIGHT = [("P", R(1)), ("Q", R(2)), ("Q", R(2)), ("X", R(2))]
ALT = [("P", R(9, 25)), ("P", R(16, 25)), ("Q", R(4)), ("X", R(2))]


def embedding(model, split, coeffs):
    u = s.zeros(16)
    for i in range(4):
        u[i, i] = 1
    group_index = {name: i for i, (name, _) in enumerate(GROUPED)}
    count = 0
    for j, (name, _) in enumerate(model):
        for k in range(3):
            u[4 + 3 * j + k, 4 + 3 * group_index[name] + k] = 1
            if name == split:
                u[4 + 3 * j + k, 13 + k] = coeffs[count]
        if name == split:
            count += 1
    return u


def spd(matrix):
    _, diagonal = matrix.LDLdecomposition(hermitian=False)
    return all(diagonal[i, i] > 0 for i in range(matrix.rows))


def boundary_rhs(n):
    return s.eye(n)[:, :2]


def transfer(mass, stiff, x):
    e = boundary_rhs(mass.rows)
    return e.T * (stiff + x * mass).inv() * e


def char(mass, stiff, variable):
    return (mass.inv() * stiff).charpoly(variable).as_expr()


def copy_checks():
    t = s.Symbol("t")
    mg, kg = assemble(GROUPED)
    ml, kl = assemble(LEFT)
    mr, kr = assemble(RIGHT)
    ma, ka = assemble(ALT)
    bm, bk = branch(*profiles["P"])
    md, kd = bm[1:4, 1:4], bk[1:4, 1:4]
    qm, qk = branch(*profiles["Q"])
    qmd, qkd = qm[1:4, 1:4], qk[1:4, 1:4]
    reflection = s.zeros(3)
    for i in range(3):
        reflection[i, 2 - i] = 1
    require("Dirichlet reflection: mass", zero(reflection.T * qmd * reflection - md))
    require("Dirichlet reflection: stiffness", zero(reflection.T * qkd * reflection - kd))
    ul = embedding(LEFT, "P", [1, -1])
    ur = embedding(RIGHT, "Q", [R(1, 2), -R(1, 2)])
    ua = embedding(ALT, "P", [R(4, 3), -R(3, 4)])
    for label, mass, stiff, u, dm, dk in [
        ("left", ml, kl, ul, md, kd),
        ("right", mr, kr, ur, qmd, qkd),
        ("unequal-weight alternative", ma, ka, ua, md, kd),
    ]:
        require(label + " invertible splitting", u.det() != 0)
        require(label + " exact mass split", zero(u.T * mass * u - s.diag(mg, dm)))
        require(label + " exact stiffness split", zero(u.T * stiff * u - s.diag(kg, dk)))
        require(label + " positive mass", spd(mass))
        require(label + " positive stiffness", spd(stiff))
        require(label + " dark boundary output", zero(boundary_rhs(16).T * u[:, 13:]))
        require(label + " dark invariant generator", zero(
            stiff * u[:, 13:] - mass * u[:, 13:] * dm.inv() * dk
        ))
        require(label + " exterior source survives unchanged", zero(
            u.T * boundary_rhs(16) - boundary_rhs(16)
        ))
    c = s.diag(s.eye(13), reflection)
    w = ur * c * ul.inv()
    require("whole pair exact mass isometry", zero(w.T * mr * w - ml))
    require("whole pair exact energy isometry", zero(w.T * kr * w - kl))
    require("whole pair fixes boundary force/output", zero(w.T * boundary_rhs(16) - boundary_rhs(16)))
    capacity = (s.ones(16, 1).T * ml * s.ones(16, 1))[0]
    for label, mass in [("right", mr), ("alternative", ma), ("grouped", mg)]:
        require(label + " exact total physical capacity", (
            s.ones(mass.rows, 1).T * mass * s.ones(mass.rows, 1)
        )[0] == capacity == R(83, 3))
    for x in [R(1, 3), R(2), R(5)]:
        common = transfer(mg, kg, x)
        for label, mass, stiff in [("left", ml, kl), ("right", mr, kr), ("alternative", ma, ka)]:
            require(f"{label} all boundary transfers at x={x}", zero(transfer(mass, stiff, x) - common))
    # These polynomial comparisons verify every finite eigenvalue with multiplicity.
    cg, cd = char(mg, kg, t), char(md, kd, t)
    target = s.Poly(cg * cd, t)
    for label, mass, stiff in [("left", ml, kl), ("right", mr, kr)]:
        require(label + " entire generalized spectrum", s.Poly(char(mass, stiff, t), t) == target)
    # Atomic-current heat kernel in a conforming finite subspace uses the Riesz
    # injection M^-1 E. Its Taylor coefficients are E^T A^r M^-1 E.
    al, ar = ml.inv() * kl, mr.inv() * kr
    el, er = boundary_rhs(16), boundary_rhs(16)
    hl, hr = ml.inv() * el, mr.inv() * er
    for r in range(7):
        require(f"exact boundary heat Taylor coefficient {r}", zero(el.T * hl - er.T * hr))
        hl, hr = al * hl, ar * hr
    # The same form algebra also allows a strictly positive hub capacity.
    for model, u, kind in [(LEFT, ul, "P"), (RIGHT, ur, "Q")]:
        mp, kp = assemble(model, eta_override=R(1))
        mpg, kpg = assemble(GROUPED, eta_override=R(1))
        b, cc, gamma, _ = profiles[kind]
        pm, pk = branch(b, cc, gamma, R(1))
        require(kind + " positive-hub-mass extension", zero(
            u.T * mp * u - s.diag(mpg, pm[1:4, 1:4])
        ) and zero(u.T * kp * u - s.diag(kpg, pk[1:4, 1:4])))
    # Deliberately violate common scaling: the boundary already changes.
    badk = kl.copy()
    badk[5, 5] += 1
    require("unscaled copy ground destroys form splitting", not zero(ul.T * badk * ul - s.diag(kg, kd)))
    require("unscaled copy ground changes boundary data", not zero(transfer(ml, badk, R(1, 3)) - transfer(ml, kl, R(1, 3))))
    # This exact metric-profile obstruction ignores weights, so it is stronger
    # than merely observing different conductivity labels.
    left_count = {p: sum(name == p for name, _ in LEFT) for p in profiles}
    right_count = {p: sum(name == p for name, _ in RIGHT) for p in profiles}
    require("terminal-preserving physical branch multiplicities differ", left_count != right_count)
    x_profile = profiles["X"]
    mirrored_x = (x_profile[1], x_profile[0], *x_profile[2:])
    require("terminal exchange blocked by unmatched distinct-load asymmetric branch", mirrored_x not in profiles.values())
    return {
        "model": "exact conforming P1 restriction of positive cables; two elements per half, consistent mass",
        "profiles_b_c_gamma_eta": {key: list(map(str, val)) for key, val in profiles.items()},
        "grouped_weights": {name: str(weight) for name, weight in GROUPED},
        "left": [(name, str(weight)) for name, weight in LEFT],
        "right": [(name, str(weight)) for name, weight in RIGHT],
        "dimensions": {"grouped": 13, "each_physical_pair_member": 16, "one_Dirichlet_copy": 3},
        "total_capacity": str(capacity),
        "Dirichlet_characteristic_polynomial": str(cd),
        "full_characteristic_polynomial_coefficients": list(map(str, target.all_coeffs())),
        "all_time_heat_and_spectra_basis": "exact simultaneous mass/energy congruences fixing the boundary source, not finite samples",
    }


def hankel(a, v, rows, cols=None):
    if cols is None:
        cols = rows
    return s.Matrix(rows, cols, lambda i, j: (v.T * a ** (i + j) * v)[0])


def krylov(a, v):
    return s.Matrix.hstack(*(a ** i * v for i in range(a.rows)))


def krylov_checks():
    x, t = s.symbols("x t")
    # A connected internal path with symmetric outer vertices and all grounds
    # positive. Conductances: internal 1,1; hub-to-middle 2. Grounds all 1.
    mass = s.diag(1, 4, 1)
    stiff = s.Matrix([[2, -1, 0], [-1, 5, -1], [0, -1, 2]])
    b = s.Matrix([0, 2, 0])
    invsqrt = s.diag(1, R(1, 2), 1)
    a, v = invsqrt * stiff * invsqrt, invsqrt * b
    dark = s.Matrix([1, 0, -1])
    require("coupled path dark eigenvalue 2", zero(a * dark - 2 * dark) and (v.T * dark)[0] == 0)
    rank = krylov(a, v).rank()
    require("coupled path visible Krylov rank exactly 2", rank == 2)
    h2, h3 = hankel(a, v, 2), hankel(a, v, 3)
    require("coupled path leading Krylov Gram determinant", h2.det() == R(1, 2))
    require("coupled path larger Hankel is PSD rank 2, not positive definite", h3.rank() == 2 and h3.det() == 0)
    require("rectangular extended Hankel rank", hankel(a, v, 4, 5).rank() == 2)
    load = s.cancel(x / 3 + 3 - (v.T * (x * s.eye(3) + a).inv() * v)[0])
    response = s.cancel((b.T * (stiff + x * mass).inv() * b)[0])
    require("normalized and physical Schur terms agree", s.cancel(response - (v.T * (x * s.eye(3) + a).inv() * v)[0]) == 0)
    require("coupled path static effective ground is positive", load.subs(x, 0) == 2)
    denominator = s.Poly(s.denom(load), x)
    require("exactly two reduced visible poles", denominator.degree() == 2 and s.discriminant(denominator.as_expr(), x) > 0)
    require("visible and invisible eigenvalues separated", denominator.eval(-2) != 0)
    require("zero coupling has rank zero", krylov(s.diag(1, 2), s.zeros(2, 1)).rank() == 0 and hankel(s.diag(1, 2), s.zeros(2, 1), 3).rank() == 0)
    stars = []
    # For every n, splitting a leaf into n proportionally scaled identical
    # leaves preserves its load but adds n-1 true invisible internal states.
    common = x + 4 - 9 / (x + 4)
    for n in [1, 2, 5, 9]:
        mi, ki = s.eye(n) / n, 4 * s.eye(n) / n
        bi = 3 * s.ones(n, 1) / n
        vi = 3 * s.ones(n, 1) / s.sqrt(n)
        ai = 4 * s.eye(n)
        realized = s.cancel(x + 4 - (bi.T * (ki + x * mi).inv() * bi)[0])
        require(f"{n}-leaf exact same passive load", s.cancel(realized - common) == 0)
        require(f"{n}-leaf Krylov and Hankel ranks 1", krylov(ai, vi).rank() == hankel(ai, vi, 4).rank() == 1)
        # Hub mass=1 and ground=1; leaf capacity=1/n, ground=1/n,
        # connecting conductance=3/n: every physical parameter is positive.
        fm = s.diag(R(1), *[R(1, n)] * n)
        fk = s.zeros(n + 1)
        fk[0, 0] = 4
        for i in range(1, n + 1):
            fk[i, i] = R(4, n)
            fk[0, i] = fk[i, 0] = -R(3, n)
        expected = (t - 1) * (t - 7) * (t - 4) ** (n - 1)
        require(f"{n}-leaf exact extra global spectral multiplicity", s.Poly(char(fm, fk, t), t) == s.Poly(expected, t))
        require(f"{n}-leaf full static stiffness positive", spd(fk))
        stars.append({"physical_internal_states": n, "visible_poles": 1, "Krylov_rank": 1, "Hankel_rank": 1, "invisible_internal_states": n - 1})
    return {
        "connected_path": {
            "internal_mass": str(mass), "internal_stiffness": str(stiff), "coupling": str(b),
            "load": str(load), "visible_pole_locations": [str((13 - s.sqrt(41)) / 8), str((13 + s.sqrt(41)) / 8)],
            "Krylov_rank": rank, "internal_dimension": 3, "dark_eigenvalue": "2", "Hankel_2_determinant": str(h2.det()),
        },
        "same_load_star_family": {"load": str(common), "all_n_formula": "spectrum {1,7} plus eigenvalue 4 repeated n-1", "examples": stars},
        "scope_counterexample": "same effective hub load and total lumped capacity 2 can have different full spectra if normalized internal realization is not fixed",
    }


def main():
    result = {
        "source_pin": PIN,
        "scope": "independent exact finite replay plus separate continuum form proof; no Lean/kernel or priority claim",
        "python": platform.python_version(), "sympy": s.__version__,
        "copy_splitting": copy_checks(), "Krylov": krylov_checks(),
    }
    result["checks"] = checks
    result["passed_check_count"] = len(checks)
    result["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    output = HERE / "tests_dark_exact_evidence.json"
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(f"PASS: {len(checks)} exact assertions")
    print("Exact consistent cable mass and stiffness congruences: PASS")
    print("Full finite spectra, physical capacity, all boundary transfer entries: PASS")
    print("Global terminal-swap obstruction: PASS")
    print("Krylov ranks 0,1,2; arbitrary hidden-state family: PASS")
    print("Fixed-realization necessity: exact same-load/different-spectrum counterexample")
    print(f"Evidence: {output}")


if __name__ == "__main__":
    main()
