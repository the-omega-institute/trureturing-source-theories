#!/usr/bin/env python3
"""Exact certificate for proof.txt. Python >=3.12; standard library only.

No floating-point acceptance predicates, optimizer, or sampled-exponent claim.
Run: /opt/homebrew/bin/python3.12 -B replay.py
"""
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


def root_bracket(x, degree, bits=64):
    """Enclose x**(1/degree), for rational 0<=x<=1, on a dyadic grid."""
    assert 0 <= x <= 1
    scale = 1 << bits
    target = x.numerator * scale**degree
    lo, hi = 0, scale
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**degree * x.denominator <= target:
            lo = mid
        else:
            hi = mid
    assert lo**degree * x.denominator <= target
    assert target <= hi**degree * x.denominator
    return F(lo, scale), F(hi, scale)


def log_bracket(x, terms=40):
    assert x > 0
    if x < 1:
        lo, hi = log_bracket(1 / x, terms)
        return -hi, -lo
    power = 0
    y = x
    while y > 2:
        y /= 2
        power += 1

    def unit(z):
        q = (z - 1) / (z + 1)
        low = 2 * sum((q**(2*j+1) / (2*j+1) for j in range(terms)), F(0))
        tail = 2*q**(2*terms+1) / ((2*terms+1)*(1-q*q))
        return low, low + tail

    lo, hi = unit(y)
    l2, h2 = unit(F(2))
    return lo + power*l2, hi + power*h2


def positive_root(x, degree):
    scale = 1
    while scale**degree < x:
        scale *= 2
    lo, hi = root_bracket(x/F(scale**degree), degree)
    return scale*lo, scale*hi


def ia(x, y):
    return x[0]+y[0], x[1]+y[1]


def im(x, y):
    corners = [a*b for a in x for b in y]
    return min(corners), max(corners)


def isc(c, x):
    return im((c, c), x)


def ine(x):
    return -x[1], -x[0]


def inv(x):
    assert x[0] > 0
    return 1/x[1], 1/x[0]


K0 = F(211, 500)
MU0 = F(337, 2000)
THETA0 = F(8, 25)
GAP = F(1, 100000)


def constants():
    # R=2^(1/25), sqrt(8), bounded by explicit rational endpoints.
    scale = 10**15
    rl, rh = F(1028113826656066, scale), F(1028113826656067, scale)
    sl, sh = F(2828427124746190, scale), F(2828427124746191, scale)
    assert rl**25 < 2 < rh**25
    assert sl**2 < 8 < sh**2
    ul, uh = 256*rl**4 + 8*rl**21, 256*rh**4 + 8*rh**21
    capK = F(625, 136)
    kappa_low = 2*(sl-1)/(sl+1) - capK*(4097-ul)/(8*4095)
    mu_high = capK*uh / (2*4097)
    assert kappa_low > K0
    assert mu_high < MU0
    # V(1/8)=( (1/8)^8 (7/8)^17 )^(1/25) <939/2000.
    assert F(1, 8)**8 * F(7, 8)**17 < F(939, 2000)**25
    low_margin = F(3, 4)*K0 - 4*MU0*F(939, 2000)
    assert low_margin == F(57, 1000000)
    return {
        "R_bracket": [str(rl), str(rh)],
        "sqrt8_bracket": [str(sl), str(sh)],
        "kappa_lower_exceeds": str(K0),
        "mu_upper_below": str(MU0),
        "low_mass_rotation_margin": str(low_margin),
    }


def v_upper(left, right):
    # V(t)=t^(8/25)(1-t)^(17/25) has its maximum at t=8/25.
    peak = min(max(THETA0, left), right)
    return root_bracket(peak**8 * (1-peak)**17, 25)[1]


def leaf_bound(left, right):
    l2, h2 = log_bracket(F(2))
    c_low = K0/(3*h2)
    # D_bin is increasing for t>1/9; both coefficients below are positive.
    divergence_low = (left*log_bracket(9*left)[0]
                      + (1-left)*log_bracket(9*(1-left)/8)[0])
    assert divergence_low > 0
    m_high = MU0*v_upper(left, right)
    a_low = K0*(1-2*right)
    assert m_high > 0 and a_low >= 0
    excess = max(F(0), 4*m_high-a_low)
    loss = excess**2/(16*m_high)
    return c_low*divergence_low-loss


def cover():
    stack = [(F(1, 8), F(1, 2), 0)]
    leaves = []
    while stack:
        left, right, depth = stack.pop()
        bound = leaf_bound(left, right)
        if bound > GAP:
            leaves.append((left, right, depth, bound))
        else:
            assert depth < 22, (left, right, bound)
            mid = (left+right)/2
            stack.extend([(mid, right, depth+1), (left, mid, depth+1)])
    leaves.sort()
    assert leaves[0][0] == F(1, 8) and leaves[-1][1] == F(1, 2)
    assert all(a[1] == b[0] for a, b in zip(leaves, leaves[1:]))
    assert all(row[3] > GAP for row in leaves)
    return {
        "interval": ["1/8", "1/2"],
        "leaf_count": len(leaves),
        "maximum_depth": max(row[2] for row in leaves),
        "strict_deficit_floor": str(GAP),
        "leaves": [[str(l), str(h), d] for l, h, d, _ in leaves],
    }


def matrix_checks():
    """Rational structural fixture with s=5/2 and four distinct masses."""
    def tr(a):
        return sum((a[i][i] for i in range(len(a))), F(0))
    def transpose(a):
        return [list(row) for row in zip(*a)]
    def mm(a, b):
        return [[sum((x*y for x, y in zip(row, col)), F(0))
                 for col in zip(*b)] for row in a]
    def add(a, b):
        return [[x+y for x, y in zip(ar, br)] for ar, br in zip(a, b)]
    def mul(a, x):
        return [[x*y for y in row] for row in a]
    def kron(a, b):
        return [[x*y for x in ar for y in br] for ar in a for br in b]
    def power(a, n):
        ans = [[F(i == j) for j in range(len(a))] for i in range(len(a))]
        for _ in range(n):
            ans = mm(ans, a)
        return ans
    def rotation(a, b, c):
        return [[F(a, c), F(-b, c)], [F(b, c), F(a, c)]]
    def trace_product(*args):
        ans = args[0]
        for a in args[1:]:
            ans = mm(ans, a)
        return tr(ans)

    I = [[F(1), F(0)], [F(0), F(1)]]
    Z = [[F(1), F(0)], [F(0), F(-1)]]
    e = [[F(0), F(1)], [F(0), F(0)]]
    jw, jc = kron(e, I), kron(Z, e)
    assert all(x == 0 for row in add(mm(jw, jc), mm(jc, jw)) for x in row)
    assert all(x == 0 for row in add(mm(jw, transpose(jc)), mm(transpose(jc), jw)) for x in row)
    uw = rotation(9999, 200, 10001)
    v0, v1 = rotation(9999, 200, 10001), rotation(2499, 100, 2501)
    block = [[F(0) for _ in range(4)] for _ in range(4)]
    for i in range(2):
        for j in range(2):
            block[i][j], block[i+2][j+2] = v0[i][j], v1[i][j]
    frame = mm(kron(uw, I), block)
    roots = [1, 4, 2, 6]
    q = mm(mm(frame, [[F(roots[i] if i == j else 0) for j in range(4)]
                      for i in range(4)]), transpose(frame))
    q2, q3, q5 = power(q, 2), power(q, 3), power(q, 5)
    total = tr(q5)
    assert total == 8833
    rho = mul(q5, 1/total)
    pi = kron(Z, Z)
    comm = add(mm(rho, pi), mul(mm(pi, rho), -1))
    assert any(x != 0 for row in comm for x in row)
    # Conditional states and their 2/5,3/5 powers up to cancelling scalars.
    def cond(v, r1, r2):
        n = r1**5+r2**5
        diag = [[F(r1**5, n), F(0)], [F(0), F(r2**5, n)]]
        return mm(mm(v, diag), transpose(v))
    sig0, sig1 = cond(v0, 1, 4), cond(v1, 2, 6)
    assert any(x != 0 for row in add(mm(sig0, sig1), mul(mm(sig1, sig0), -1)) for x in row)
    # A real perturbation with positive warm discord, inside the proved ball.
    x = [[F(0), F(1)], [F(1), F(0)]]
    oddblock = kron(mm(mm(uw, x), transpose(uw)), Z)
    epsilon = F(1, 2*10**11)
    coherent = add(rho, mul(oddblock, epsilon))
    assert any(y != 0 for row in add(mm(coherent, pi), mul(mm(pi, coherent), -1)) for y in row)
    marginal = [[sum((coherent[2*i+k][2*j+k] for k in range(2)), F(0))
                 for j in range(2)] for i in range(2)]
    marginal_lift = kron(marginal, I)
    discord_commutator = add(mm(coherent, marginal_lift), mul(mm(marginal_lift, coherent), -1))
    assert any(y != 0 for row in discord_commutator for y in row)
    commutator_norm_sq = sum((y*y for row in discord_commutator for y in row), F(0))
    assert commutator_norm_sq == 4*epsilon**2*F(7808-1025, 8833)**2
    assert epsilon < F(1, 2*8833)
    assert 2*epsilon < F(31, 8833)  # the smallest gap between the four center masses
    assert 2*F(625, 136)*(1+2*17666)+44 < 400000
    assert GAP-F(400000, 10**11) > F(1, 200000)
    assert log_bracket(F(17666))[1] < 10
    assert log_bracket(F(36873))[1] < 11
    # The two mixed traces for every signed jump are exact rational/T.
    modes = {}
    native_energy = (F(0), F(0))
    unrotated = mm(mm(block, [[F(roots[i] if i == j else 0) for j in range(4)]
                             for i in range(4)]), transpose(block))
    raw2, raw3 = power(unrotated, 2), power(unrotated, 3)
    krot = 4*uw[0][1]**2*(1-uw[0][1]**2)
    for name, jump in [("warm", jw), ("cold", jc)]:
        adj = transpose(jump)
        empty = trace_product(rho, jump, adj)
        full = trace_product(rho, adj, jump)
        mat = trace_product(q3, jump, q2, adj)/total
        mta = trace_product(q2, jump, q3, adj)/total
        modes[name] = {
            "empty_occupation": str(empty), "full_occupation": str(full),
            "mixed_a_theta": str(mat), "mixed_theta_a": str(mta),
        }
        z = F(8 if name == "warm" else 4096)
        bracket = ia((z*empty+full, z*empty+full),
                     ine(ia(isc(mat, positive_root(z**3, 5)),
                            isc(mta, positive_root(z**2, 5)))))
        native_energy = ia(native_energy, isc(F(25, 6)/(2*(1+z)), bracket))
        if name == "cold":
            # Exact common-rotation identity for the two mixed orientations.
            sa = (raw3[0][0]-raw3[2][2])*(raw2[1][1]-raw2[3][3])/total
            st = (raw2[0][0]-raw2[2][2])*(raw3[1][1]-raw3[3][3])/total
            assert trace_product(raw3, jump, raw2, adj)/total-mat == krot*sa
            assert trace_product(raw2, jump, raw3, adj)/total-mta == krot*st

    # Interval readback of the actual native Phi_(5/2), with all original fields.
    log2 = log_bracket(F(2))
    relative = log_bracket(F(36873, total))
    for root in roots:
        relative = ia(relative, isc(F(5*root**5, total), log_bracket(F(root))))
    nw = F(modes["warm"]["full_occupation"])
    nc = F(modes["cold"]["full_occupation"])
    relative = ia(relative, isc(-(3*nw+12*nc), log2))
    zsum = ia(positive_root(F(4096)**3, 5), positive_root(F(4096)**2, 5))
    alpha = im(isc(F(25, 6)/(2*4095*12), ia((F(4097), F(4097)), ine(zsum))), inv(log2))
    deficit = ia(native_energy, ine(im(alpha, relative)))
    # This fixture lies in the small-mass branch and the cold/warm occupation gap.
    t = F(1025, 8833)
    p = F(40000, 100020001)
    divergence = t*log_bracket(9*t)[0] + (1-t)*log_bracket(9*(1-t)/8)[0]
    promised = K0/(3*log2[1])*divergence + F(57, 1000000)*p
    assert promised > GAP
    assert deficit[0] > F(1, 1000)
    assert F(modes["cold"]["empty_occupation"]) < F(1, 100)
    assert F(1, 9) < F(modes["warm"]["empty_occupation"]) < F(1, 8)

    # Original Gibbs-conjugated Lindblad energy, in Q[r]/(r^5-2), r=2^(1/5).
    # D^(1/5)=36873^(-1/5) diag(r^0,r^12,r^3,r^15). Its common scalar
    # cancels in G L(G^(-1) Q^2 G^(-1)) G, so this is exact field arithmetic.
    zero = (F(0),)*5
    def fc(c):
        return (F(c), F(0), F(0), F(0), F(0))
    def fa(a, b):
        return tuple(x+y for x, y in zip(a, b))
    def fs(a, c):
        return tuple(x*c for x in a)
    def fp(n):
        quotient, remainder = divmod(n, 5)
        out = [F(0)]*5
        out[remainder] = F(2)**quotient
        return tuple(out)
    def fm(a, b):
        out = [F(0)]*5
        for i in range(5):
            for j in range(5):
                quotient, remainder = divmod(i+j, 5)
                out[remainder] += a[i]*b[j]*2**quotient
        return tuple(out)
    def embed(a):
        return [[fc(x) for x in row] for row in a]
    def ma(a, b):
        return [[fa(x, y) for x, y in zip(ar, br)] for ar, br in zip(a, b)]
    def ms(a, c):
        return [[fs(x, c) for x in row] for row in a]
    def mp(a, b):
        return [[sum_field([fm(x, y) for x, y in zip(row, col)])
                 for col in zip(*b)] for row in a]
    def sum_field(xs):
        out = zero
        for x in xs:
            out = fa(out, x)
        return out
    def km(jump, value):
        adj = transpose(jump)
        vv = mp(adj, jump)
        return ma(ms(ma(mp(vv, value), mp(value, vv)), F(1, 2)),
                  ms(mp(mp(adj, value), jump), F(-1)))
    exp = [0, 12, 3, 15]
    gd = [[fp(exp[i]) if i == j else zero for j in range(4)] for i in range(4)]
    gi = [[fp(-exp[i]) if i == j else zero for j in range(4)] for i in range(4)]
    native_x = mp(mp(gi, embed(q2)), gi)
    lindblad = [[zero for _ in range(4)] for _ in range(4)]
    normalized = zero
    for name, jump, z, za_exp, zt_exp in [
            ("warm", jw, F(8), 9, 6), ("cold", jc, F(4096), 36, 24)]:
        j = embed(jump)
        mode = ms(ma(km(j, native_x), ms(km(transpose(j), native_x), z)), 2/(1+z))
        lindblad = ma(lindblad, mode)
        dat = modes[name]
        cell = fc(z*F(dat["empty_occupation"])+F(dat["full_occupation"]))
        cell = fa(cell, fs(fp(za_exp), -F(dat["mixed_a_theta"])))
        cell = fa(cell, fs(fp(zt_exp), -F(dat["mixed_theta_a"])))
        normalized = fa(normalized, fs(cell, F(25, 6)/(2*(1+z))))
    raw = mp(mp(mp(embed(q3), gd), lindblad), gd)
    direct = fs(sum_field([raw[i][i] for i in range(4)]), F(25, 24)/total)
    assert direct == normalized
    return {
        "s": "5/2", "warm_masses": ["1025/8833", "7808/8833"],
        "spectrum": [str(F(root**5, total)) for root in roots],
        "warm_rotation_p": str(p), "real_faithful_four_root": True,
        "breaks_occupation_parity": True, "cold_conditionals_do_not_commute": True,
        "guaranteed_strict_native_deficit_lower_bound": str(GAP),
        "direct_native_deficit_lower_bound": "1/1000",
        "direct_native_interval": [str(x) for x in deficit],
        "original_Gibbs_conjugated_Lindblad_energy_matches_exactly": True,
        "energy_field_coefficients_in_1_r_r2_r3_r4": [str(x) for x in direct],
        "full_matrix_ball": {
            "operator_norm_radius": "1/100000000000",
            "all_real_s": ["25/17", "25/8"],
            "uniform_strict_native_deficit_lower_bound": "1/200000",
            "explicit_positive_discord_perturbation_epsilon": str(epsilon),
            "discord_commutator_HS_squared": str(commutator_norm_sq),
        },
        "native_trace_data": modes,
    }


def main():
    assert __import__("sys").version_info >= (3, 12)
    result = {
        "verdict": "PASS", "arithmetic": "exact rational",
        "constants": constants(), "scalar_cover": cover(),
        "noninteger_fixture": matrix_checks(),
        "source_pin": "27670b791901b9399bd7304529419775ffc4e8d9",
        "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
