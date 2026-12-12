#!/usr/bin/env python3
"""Exact finite evidence for proof.txt. No numerical optimization or floats."""
import hashlib
import json
import os
import subprocess
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = 'c5a957637755ccb5119337671879ac03efc33e2c'
RESEARCH = HERE.parent.parent
ENV = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0',
           GIT_TERMINAL_PROMPT='0', PYTHONDONTWRITEBYTECODE='1')


def git(*args):
    return subprocess.check_output(['git', '-C', str(REPO), *args], env=ENV)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[sum((x*y for x, y in zip(row, col)), F(0))
             for col in zip(*b)] for row in a]


def add(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(a, c):
    return [[c*x for x in row] for row in a]


def sub(a, b):
    return add(a, scale(b, -1))


def comm(a, b):
    return sub(mm(a, b), mm(b, a))


def kron(a, b):
    return [[x*y for x in ar for y in br] for ar in a for br in b]


def power(a, n):
    out = eye(len(a))
    for _ in range(n):
        out = mm(out, a)
    return out


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def diag(values):
    return [[F(v) if i == j else F(0) for j in range(len(values))]
            for i, v in enumerate(values)]


def iszero(a):
    return all(x == 0 for row in a for x in row)


def hs2(a):
    return sum(x*x for row in a for x in row)


def trace_s(a, active=4, spectator=2):
    return [[sum(a[spectator*i+r][spectator*j+r] for r in range(spectator))
             for j in range(active)] for i in range(active)]


def trace_a(a, active=4, spectator=2):
    return [[sum(a[spectator*i+r][spectator*i+t] for i in range(active))
             for t in range(spectator)] for r in range(spectator)]


def source_checks():
    assert git('rev-parse', 'HEAD').decode().strip() == PIN
    names = [
        'AGENTS.md',
        'docs/develop/theory/ContextualSpacetimeQuantum/'
        'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_XI.md',
        'docs/develop/theory/ContextualSpacetimeQuantum/'
        'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VI.md',
        'docs/develop/theory/ContextualSpacetimeQuantum/'
        'WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_VIII.md',
        'docs/develop/theory/ContextualSpacetimeQuantum/'
        'WU_CUBIC_GLOBAL_MARGINAL_SECTORS.md',
        'docs/develop/theory/ContextualSpacetimeQuantum/'
        'WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md',
        'docs/develop/theory/ContextualSpacetimeQuantum/'
        'WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md',
        'replay/wu-real-exponent-491/wu-v1.html',
        'replay/wu-warm-real-band/proof.txt',
        'replay/wu-warm-real-band/replay.py',
        'replay/wu-warm-real-band/audit-portable.py',
        'replay/wu-warm-real-band/exact-evidence.json',
        'replay/wu-warm-real-band/audit-evidence.json',
        'replay/poisson-exact-cutoff/exact-poisson/proof.txt',
    ]
    records = []
    for name in names:
        data = (REPO/name).read_bytes()
        pinned = git('show', f'{PIN}:{name}')
        assert data == pinned, name
        records.append(dict(path=name, bytes=len(data), sha256=sha(data),
                            working_bytes_equal_requested_pin=True))
    nearby = [
        'dec12-head-and-controllers/wu/proof.txt',
        'dec12-priority-round/wu/proof.txt',
        'dec12-wu-statistical/wu-sign/proof.txt',
        'dec12-wu-statistical/wu-realification-audit/audit.txt',
        'dec12-wu-statistical/wu-tensor-realification-audit/audit.txt',
        'dec12-wu-statistical/wu-direct-norm-realification.txt',
        'dec12-wu-statistical/poisson-explicit-exact-cutoff.txt',
    ]
    nearby_records = []
    for name in nearby:
        data = (RESEARCH/name).read_bytes()
        nearby_records.append(dict(path=str(RESEARCH/name),
                                   sha256=sha(data), bytes=len(data)))
    inherited = json.loads((HERE/'inherited-check.json').read_text())
    assert inherited['verdict'] == 'PASS'
    return dict(repository=str(REPO), requested_pin=PIN, pinned_reads=records,
                nearby_dec12_comparison=nearby_records,
                actual_inherited_replay=inherited,
                inherited_replay_command=(
                    '/opt/homebrew/bin/python3.12 -B '
                    f'{REPO}/replay/wu-warm-real-band/audit-portable.py'),
                inherited_receipt_sha256=sha((HERE/'inherited-check.json').read_bytes()))


def constants():
    gamma, delta, eta, relative = F(1, 100000), F(1, 10**11), F(1, 200000), F(1, 400)
    assert F(1, 8833)-delta > F(1, 10000)
    assert F(1, 10000)-eta > 0
    assert F(31, 8833)-2*(eta+delta) > 0
    complex_floor = gamma-400000*delta-20000*eta**2
    assert complex_floor == F(11, 2000000) > F(1, 200000)
    spectator_floor = gamma-F(1, 2)*relative**2
    assert spectator_floor == F(11, 1600000) > F(1, 200000)
    assert eta/delta == 500000
    composed = F(1, 200000)-F(1, 2)*F(1, 800)**2
    assert composed == F(27, 6400000) > F(1, 250000)
    return dict(complex_floor=str(complex_floor), spectator_floor=str(spectator_floor),
                composed_complex_anchor_spectator_floor=str(composed),
                relative_operator_norm_allowance=str(relative),
                chi_square_allowance=str(relative**2),
                imaginary_width_over_old_radius=500000)


def center():
    def rot(a, b, c):
        return [[F(a, c), F(-b, c)], [F(b, c), F(a, c)]]
    u, v = rot(9999, 200, 10001), rot(2499, 100, 2501)
    block = [[F(0) for _ in range(4)] for _ in range(4)]
    for i in range(2):
        for j in range(2):
            block[i][j], block[i+2][j+2] = u[i][j], v[i][j]
    w = mm(kron(u, eye(2)), block)
    assert mm(w, transpose(w)) == eye(4)
    masses = [1, 1024, 32, 7776]
    r = scale(mm(mm(w, diag(masses)), transpose(w)), F(1, 8833))
    rinv = mm(mm(w, diag([F(8833, m) for m in masses])), transpose(w))
    assert mm(r, rinv) == eye(4) and tr(r) == 1
    return u, w, r, rinv


def complex_four_spectrum(u, w, r, rinv):
    eps = F(1, 400000)
    b = [[F(0) for _ in range(4)] for _ in range(4)]
    b[0][3], b[3][0] = eps, -eps
    assert transpose(b) == scale(b, -1)
    assert diag([eps**2, 0, 0, eps**2]) == scale(mm(b, b), -1)
    marginal = trace_s(r, active=2, spectator=2)
    expected = mm(mm(u, diag([F(1025, 8833), F(7808, 8833)])), transpose(u))
    assert marginal == expected
    assert iszero(trace_s(b, active=2, spectator=2))
    assert iszero(comm(r, kron(marginal, eye(2))))
    imaginary_comm = comm(b, kron(marginal, eye(2)))
    t, p = F(1025, 8833), F(40000, 100020001)
    assert imaginary_comm[0][3] == eps*(1-2*t)*(1-2*p) != 0
    assert r[0][1] != 0 and r[1][3] != 0
    triangle_im = -eps*r[0][1]*r[1][3]
    assert triangle_im != 0
    chi = -tr(mm(mm(b, rinv), b))
    assert 0 < chi <= 10000*hs2(b) <= 40000*eps**2
    assert F(1, 100000)-chi/2 > F(1, 200000)
    return dict(epsilon=str(eps), triangle_imaginary_part=str(triangle_im),
                warm_discord_commutator_imaginary_03=str(imaginary_comm[0][3]),
                chi_square_exact=str(chi),
                positive_four_spectrum_by_exact_Weyl_bounds=True,
                nonreal_under_every_diagonal_rephasing=True)


def jump_data():
    e = [[F(0), F(1)], [F(0), F(0)]]
    z, x = diag([1, -1]), [[F(0), F(1)], [F(1), F(0)]]
    sign_cases = 0
    for mask in range(8):
        pairs = [(0, 1), (0, 2), (1, 2)]
        signs = {pair: (-1 if mask & (1 << bit) else 1)
                 for bit, pair in enumerate(pairs)}
        jumps = []
        for j in range(3):
            out = [[F(1)]]
            for i in range(3):
                f = e if i == j else z if i < j and signs[(i, j)] == -1 else eye(2)
                out = kron(out, f)
            jumps.append(out)
        for j in range(3):
            jj = jumps[j]
            assert iszero(mm(jj, jj))
            assert add(mm(jj, transpose(jj)), mm(transpose(jj), jj)) == eye(8)
            for i in range(j):
                assert mm(jumps[i], jj) == scale(mm(jj, jumps[i]), signs[(i, j)])
                assert mm(jumps[i], transpose(jj)) == scale(mm(transpose(jj), jumps[i]), signs[(i, j)])
        for spectator in [2]:
            vz = kron(kron(eye(2), eye(2)), z)
            vx = kron(kron(eye(2), eye(2)), x)
            for j in range(3):
                assert mm(mm(vz, jumps[j]), vz) == scale(jumps[j], -1 if j == spectator else 1)
                assert mm(mm(vx, jumps[j]), vx) == (transpose(jumps[j]) if j == spectator else jumps[j])
        sign_cases += 1
    return dict(three_mode_sign_matrices_verified=sign_cases,
                exact_signed_relations_and_dephasing_covariance=True,
                terminal_tracial_X_symmetry_swaps_jump_orientations=True)


def spectator(w, r, rinv):
    # Omega=Sigma+i H_imag. All calculations below are real rational.
    x01 = [[F(0) for _ in range(4)] for _ in range(4)]
    x01[0][1] = x01[1][0] = 1
    a = mm(mm(w, x01), transpose(w))
    y_im = [[F(0), F(-1)], [F(1), F(0)]]
    assert power(a, 4) == power(a, 2) and tr(power(a, 2)) == 2
    assert tr(a) == tr(mm(r, a)) == 0
    d, dinv = diag([F(1, 5), F(4, 5)]), diag([5, F(5, 4)])
    sigma, sigmainv = kron(r, d), kron(rinv, dinv)
    eta0 = F(1, 400)
    him = scale(kron(a, y_im), eta0*F(64, 5*8833))
    assert transpose(him) == scale(him, -1) and tr(sigma) == 1
    assert iszero(trace_a(him)) and iszero(trace_s(him))
    assert trace_s(sigma) == r and trace_a(sigma) == d
    assert all(him[i][j] == 0 for i in range(8) for j in range(8) if i % 2 == j % 2)
    assert not iszero(comm(him, kron(r, eye(2))))
    assert not iszero(comm(him, kron(eye(4), d)))
    chi = -tr(mm(mm(him, sigmainv), him))
    assert chi == eta0**2*F(1025, 8833) < F(1, 160000)
    frame = kron(w, eye(2))
    diag_sigma = mm(mm(transpose(frame), sigma), frame)
    hspectral = mm(mm(transpose(frame), him), frame)
    masses = [1, 4, 1024, 4096, 32, 128, 7776, 31104]
    assert diag_sigma == diag([F(m, 44165) for m in masses])
    relative = scale(kron(x01, y_im), eta0)
    for i in range(8):
        for j in range(8):
            assert (hspectral[i][j] == 0) == (relative[i][j] == 0)
            assert hspectral[i][j]**2 == relative[i][j]**2*diag_sigma[i][i]*diag_sigma[j][j]
            assert hspectral[i][j]*relative[i][j] >= 0
    # Thus H=sqrt(Sigma) (i*relative) sqrt(Sigma); relative has two Y blocks.
    assert scale(mm(relative, relative), -1) == scale(kron(diag([1, 1, 0, 0]), eye(2)), eta0**2)
    norm_h = eta0*F(64, 44165)
    sorted_m = sorted(masses)
    min_gap = min(b-a for a, b in zip(sorted_m, sorted_m[1:]))
    assert min_gap == 3
    assert F(1, 44165) > norm_h
    assert F(min_gap, 44165) > 2*norm_h
    # At real noninteger s=5/2, rho_*^a and rho_*^theta use Q^3,Q^2.
    q = mm(mm(w, diag([1, 4, 2, 6])), transpose(w))
    assert scale(power(q, 5), F(1, 8833)) == r
    q3, q2 = power(q, 3), power(q, 2)
    z = diag([1, -1])
    prefix_records = []
    for name, prefix in [('I', eye(4)), ('Z_w', kron(z, eye(2))),
                         ('Z_c', kron(eye(2), z)), ('Z_w Z_c', kron(z, z))]:
        f = F(tr(mm(mm(mm(q3, prefix), q2), prefix)), 8833)
        exchanged = F(tr(mm(mm(mm(q2, prefix), q3), prefix)), 8833)
        assert f == exchanged and 0 < f <= 1
        tax = F(25, 6)*F(4, 25)*(1-f)
        assert tax >= 0
        prefix_records.append(dict(active_prefix=name, overlap=str(f),
                                   exact_s_5_over_2_spectator_energy=str(tax)))
    return dict(fields_log2_multipliers=[3, 12, 2], cap_log2_multiplier=12,
                actual_all_CAR=True, exact_matrix_has_Gaussian_rational_entries=True,
                unchanged_marginals=True, correlated_and_discord_on_both_sides=True,
                relative_operator_norm=str(eta0), chi_square_exact=str(chi),
                baseline_masses_over_44165=masses, perturbation_operator_norm=str(norm_h),
                faithful_eight_distinct_eigenvalues_by_Weyl=True,
                noninteger_product_prefix_checks=prefix_records)


def supplied_fiber():
    companion = HERE/'unrestricted-spectator-coherence.txt'
    data = companion.read_bytes()
    t = F(1, 2**16)
    tau = [[F(1, 2), t-F(1, 2)], [t-F(1, 2), F(1, 2)]]
    assert tr(tau) == 1
    assert tau[0][0]*tau[1][1]-tau[0][1]*tau[1][0] == t*(1-t) > 0
    assert 0 < t <= F(1, 8)
    # Raise the positive comparison 2*t**(8/25)<1/16 to the 25th power.
    assert F(2)**25*t**8 < F(1, 16)**25
    assert 1-F(1, 16) == F(15, 16)
    assert 2*F(15, 16) == F(15, 8)
    assert F(15, 8)-1 == F(7, 8)
    assert F(7, 8)*6-5 == F(1, 4) > 0
    anchor_floor = F(57, 1000000)*F(1, 2)
    assert anchor_floor == F(57, 2000000) > F(1, 200000)
    z = diag([1, -1])
    # Z swaps the two warm eigenspaces exactly.
    warm_plus = scale([[F(1), F(1)], [F(1), F(1)]], F(1, 2))
    warm_minus = sub(eye(2), warm_plus)
    assert mm(mm(z, warm_plus), z) == warm_minus
    masses = [1, 4096, 65535, 65535*4096]
    assert len(set(masses)) == 4 and min(masses) > 0
    return dict(attribution='Supplied companion; verified derivation is Theorem C of proof.txt.',
                companion_path=str(companion), companion_sha256=sha(data),
                warm_smaller_mass=str(t), uniform_anchor_floor=str(anchor_floor),
                parity_overlap_strict_upper='1/16',
                cap_comparison='B>=12 log 2>=6; 7B/8-5>=1/4',
                unrestricted_positive_dephasing_fiber=True,
                required_cross_sign='warm-to-each-spectator is -1',
                all_finite_spectator_counts_and_fields_in_cap=True)


def main():
    assert __import__('sys').version_info >= (3, 12)
    u, w, r, rinv = center()
    report = dict(verdict='PASS', arithmetic='exact rational; no floating point',
                  sources=source_checks(), constants=constants(),
                  complex_four_spectrum=complex_four_spectrum(u, w, r, rinv),
                  signed_physics=jump_data(),
                  correlated_nontracial_spectator=spectator(w, r, rinv),
                  supplied_unrestricted_fiber=supplied_fiber(),
                  proof_sha256=sha((HERE/'proof.txt').read_bytes()),
                  checker_sha256=sha(Path(__file__).read_bytes()),
                  verification_scope='Author-side finite checks support the ordinary universal proof; no independent new review or Lean acceptance.')
    (HERE/'evidence.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'sources'}, indent=2))


if __name__ == '__main__':
    main()
