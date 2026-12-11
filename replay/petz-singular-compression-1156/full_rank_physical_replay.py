#!/usr/bin/env python3
"""Finite physical Petz replay; Python 3 + mpmath, no repository/network access.

All original tensor modes are populated in a sparse joint G on R tensor E.
Small eigensystems are its verified invariant blocks, not limiting substitutes.
Actual finite singular/Helstrom vectors select the environmental projection.
The output reference is formed first and its positive root is recomputed.
High-precision diagnostics supplement the analytic proof in the appendix.
"""
import json
from fractions import Fraction
import mpmath as mp


def adj(a):
    return a.transpose_conj()


def outer(v):
    return v*adj(v)


def trace(a):
    return sum(a[i, i] for i in range(a.rows))


def norm(a):
    return mp.sqrt(sum(abs(x)**2 for x in a))


def block(a, indices):
    return mp.matrix([[a.get((i, j), mp.mpf(0)) for j in indices] for i in indices])


def sparse_square(a):
    rows = {}
    for (i, j), x in a.items():
        rows.setdefault(i, []).append((j, x))
    out = {}
    for (i, j), x in a.items():
        for k, y in rows.get(j, []):
            out[i, k] = out.get((i, k), mp.mpf(0))+x*y
    return out


def partial(a, dim):
    q = mp.zeros(2)
    for (i, j), x in a.items():
        if i % dim == j % dim:
            q[i//dim, j//dim] += x
    return q


def positive_root(a):
    vals, vecs = mp.eigsy(a)
    assert vals[0] > 0
    return vecs*mp.diag([mp.sqrt(x) for x in vals])*adj(vecs), vals, vecs


def log_entry(vals, vecs, i):
    return sum(abs(vecs[i, j])**2*mp.log(vals[j]) for j in range(len(vals)))


def coefficient_frame(columns):
    result, residuals = [], []
    for c in columns:
        v = c/norm(c)
        for _ in range(2):
            for q in result:
                v -= q*(adj(q)*v)[0]
        residuals.append(norm(v))
        assert norm(v) > mp.mpf('1e-70')
        result.append(v/norm(v))
    v = mp.matrix(4, 3)
    for j, c in enumerate(result):
        v[:, j] = c
    return v, residuals


def pure_contrast(y, rare_index, spectator_value, p):
    n = y.rows
    rho_vec = mp.zeros(n+1, 1)
    rho_vec[rare_index] = mp.sqrt(1-p)
    rho_vec[n] = mp.sqrt(p)
    extended = mp.zeros(n+1)
    extended[:n, :n] = y
    extended[n, n] = spectator_value
    vals, vecs = mp.eigsy(outer(rho_vec)-extended)
    assert vals[n] > 0 and vals[n-1] < 0
    return vals, vecs, rho_vec


def run_case(k, n, s_string, t_string, digits, small_loss=False):
    mp.mp.dps = digits
    s, t = mp.mpf(s_string), mp.mpf(t_string)
    p = mp.mpf(k)**-10 if small_loss else mp.mpf(1)/(k+10)**2
    theta = mp.mpf(1)/k if small_loss else mp.mpf(1)
    rare_mass = 1+theta*theta
    f, c = k-1, mp.mpf(2)
    assert n > f
    nodes, unit_u = [mp.mpf(x) for x in (1, 4, 16, 64)], mp.matrix([mp.mpf('0.5')]*4)
    u = theta*unit_u
    aa = mp.diag(nodes)
    assert t*sum(u[i]**2/(s*nodes[i]) for i in range(4)) < 1
    dim = 1+4+f+n
    rare, star = dim, 5
    active = [1, 2, 3, 4, rare]
    # Physical indices are r*dim+e; all occupied spectators are written explicitly.
    g = {(i+1, i+1): s*nodes[i] for i in range(4)}
    g[rare, rare] = t
    for i in range(4):
        g[i+1, rare] = g[rare, i+1] = t*u[i]
    for e in range(5, 5+f):
        g[e, e] = 1/mp.sqrt(f)
    for e in range(5+f, dim):
        g[e, e] = 1/mp.sqrt(n)
    g2 = sparse_square(g)
    z = sum(x for (i, j), x in g2.items() if i == j)
    sigma = {ij: x/z for ij, x in g2.items()}
    rho = {(rare, rare): 1-p, (star, star): p,
           (rare, star): mp.sqrt(p*(1-p)), (star, rare): mp.sqrt(p*(1-p))}
    pp, qq = partial(rho, dim), partial(sigma, dim)
    bt = c+s*s*sum(a*a for a in nodes)+t*t*theta*theta
    tolerance = mp.mpf('1e-65')
    assert norm(pp-mp.diag([p, 1-p])) < tolerance
    assert qq[0, 1] == qq[1, 0] == 0
    assert norm(qq-mp.diag([bt/z, rare_mass*t*t/z])) < tolerance
    assert abs(qq[1, 1]/(rare_mass*t*t/z)-1) < tolerance
    assert g2[1, rare] != 0  # Nonzero joint coherence, with exactly zero partial trace.
    assert abs(z-(c+s*s*sum(a*a for a in nodes)+(1+2*theta*theta)*t*t)) < tolerance
    weights = [pp[i, i]/qq[i, i] for i in range(2)]
    assert all(x > 0 for x in weights)
    sp = {ij: mp.sqrt(weights[ij[0]//dim]/z)*x for ij, x in g.items()}
    assert abs(sum(abs(x)**2 for x in sp.values())-1) < tolerance
    ga, sa = block(g, active), block(sp, active)
    beta, gamma = mp.sqrt(p/bt), mp.sqrt((1-p)/rare_mass)
    expected_s = mp.zeros(5)
    expected_s[:4, :4] = beta*s*aa
    expected_s[:4, 4] = beta*t*u
    expected_s[4, :4] = gamma*adj(u)
    expected_s[4, 4] = gamma
    assert norm(sa-expected_s) < tolerance
    ya = adj(sa)*sa
    eig_y, vec_y = mp.eigsy(ya)
    assert eig_y[0] > 0
    cluster, lower_cluster = beta*beta/f, beta*beta/n
    assert eig_y[4] > cluster > max(eig_y[3], lower_cluster)
    right = vec_y[:, 4]
    left = sa*right/mp.sqrt(eig_y[4])
    assert norm(adj(sa)*left-mp.sqrt(eig_y[4])*right) < tolerance
    vals, vecs, source6 = pure_contrast(ya, 4, cluster, p)
    mu, signed = vals[5], vecs[:, 5]
    e = 2*mu
    assert abs(sum(abs(x) for x in vals)+(f-1)*cluster+n*lower_cluster-e) < tolerance
    assert abs(trace(ya)+f*cluster+n*lower_cluster-1) < tolerance
    assert right[4] != 0 and left[4] != 0 and signed[4] != 0
    # F is selected in its entirety. Removing its coordinates and e0 leaves
    # exactly these three ACTUAL finite-t joint-vector environmental coefficients.
    v, qr_residuals = coefficient_frame([right[:4, :], left[:4, :], signed[:4, :]])
    projector = v*adj(v)
    for col in [right[:4, :], left[:4, :], signed[:4, :]]:
        assert norm(projector*col-col) < tolerance
    assert norm(adj(v)*v-mp.eye(3)) < tolerance
    # Actual output reference is J G^2 J plus a flag; form the kept block first.
    embedding = mp.zeros(5, 4)
    embedding[:4, :3] = v
    embedding[4, 3] = 1
    nk = adj(embedding)*(ga*ga)*embedding
    root, ev_n, vec_n = positive_root(nk)
    assert norm(root*root-nk) < tolerance
    assert abs(sum(abs(root[i, 3])**2 for i in range(4))/(rare_mass*t*t)-1) < tolerance
    likelihood_no_z = mp.diag([p/bt]*3+[(1-p)/(rare_mass*t*t)])
    yt = root*likelihood_no_z*root
    flag_reference = trace((ga*ga)[:4, :4])-trace(nk[:3, :3])+1
    flag_y = p*flag_reference/bt
    assert flag_reference > 1 and abs(ev_n[0]) > 0
    assert abs((1-p)*nk[3, 3]/(rare_mass*t*t)-(1-p)) < tolerance
    assert abs(trace(yt)+f*cluster+flag_y-1) < tolerance
    vt, qt, source5 = pure_contrast(yt, 3, cluster, p)
    et = 2*vt[4]
    assert abs(sum(abs(x) for x in vt)+(f-1)*cluster+flag_y-et) < tolerance
    # Supported entropy; source coherence links invariant blocks but has zero
    # cross contribution to log(reference), not to the source projector.
    eg, vg = mp.eigsy(ga)
    assert eg[0] > 0
    log_rare_g = log_entry(eg, vg, 4)
    marginal_d = sum(pp[i, i]*mp.log(pp[i, i]/qq[i, i]) for i in range(2))
    delta = mp.log(z)-2*(1-p)*log_rare_g+p*mp.log(f)-marginal_d
    dt = mp.log(z)-(1-p)*log_entry(ev_n, vec_n, 3)+p*mp.log(f)-marginal_d
    assert 0 < dt < delta
    # Exact alternative: retain all H, e0 and e_*; recompute its root independently.
    alt_root, ev_alt, vec_alt = positive_root(ga*ga)
    assert norm((alt_root-ga)[:, 4])/t < tolerance
    yalt = alt_root*mp.diag([p/bt]*4+[(1-p)/(rare_mass*t*t)])*alt_root
    assert norm(yalt-ya) < tolerance
    alt_vals, _, _ = pure_contrast(yalt, 4, cluster, p)
    alt_flag = p*(1-mp.mpf(1)/f+1)/bt
    ealt = sum(abs(x) for x in alt_vals)+alt_flag
    dalt = mp.log(z)-(1-p)*log_entry(ev_alt, vec_alt, 4)+p*mp.log(f)-marginal_d
    assert abs(ealt-e) < tolerance and abs(dalt-delta) < tolerance
    # Sequential limiting frame is compared without replacing the finite frame.
    k0 = mp.matrix(4, 3)
    for j in range(3):
        k0[:, j] = aa**j*u
    p0 = k0*(adj(k0)*k0)**-1*adj(k0)
    av = aa*v
    gamma2 = (adj(u)*av*(adj(av)*av)**-1*adj(av)*u)[0]
    loss = mp.mpf(8037225)/74362436
    entropy_p = -p*mp.log(p)-(1-p)*mp.log(1-p)
    predicted_d = (1-p)*mp.log(rare_mass)+entropy_p+p*mp.log(f*(c+s*s*sum(a*a for a in nodes)))
    predicted_dt = (1-p)*mp.log(rare_mass/(rare_mass-gamma2))+entropy_p+p*mp.log(f*(c+s*s*sum(a*a for a in nodes)))
    assert abs(delta-predicted_d) < mp.mpf('1e-12')
    assert abs(dt-predicted_dt) < mp.mpf('1e-12')
    assert abs(gamma2/(theta*theta)-(1-loss)) < mp.mpf('1e-7')
    assert abs(ev_n[0]/(t*t)-(rare_mass-gamma2)) < mp.mpf('1e-12')
    if k >= 256 and not small_loss:
        assert e-et > mp.mpf(1)/32
        assert mp.log(2)/2 < delta < 2*mp.log(2)
        assert e*e/delta < 4 and et*et/dt < 4
    def out(x):
        return mp.nstr(x, 28)
    result = {
        'k': k, 'omitted_occupied_spectators': n, 's': s_string, 't': t_string,
        'decimal_precision': digits, 'theta': out(theta), 'source_bright_mass': out(p),
        'input_environment_dimension': dim,
        'input_joint_dimension': 2*dim, 'reference_rank': dim,
        'weighted_root_rank': dim, 'W_rank': 2*dim,
        'source_rank': 1, 'P_and_Q_rank': 2,
        'kept_H_rank': 3, 'selected_keep_dimension': k+3,
        'output_environment_dimension': k+4, 'output_reference_rank': k+4,
        'alternative_output_environment_dimension': 7,
        'joint_coherence_magnitude': out(sigma[1, rare]), 'Q_off_diagonal': 'exactly 0',
        'W_condition_number': out(weights[1]/weights[0]),
        'three_coefficient_QR_residuals': [out(x) for x in qr_residuals],
        'smallest_active_positive_singular_value_squared': out(eig_y[0]),
        'selected_spectator_singular_value_squared': out(cluster),
        'largest_omitted_active_singular_value_squared': out(eig_y[3]),
        'e': out(e), 'e_T': out(et), 'residual_gap': out(e-et),
        'equal_prior_risk_gap_and_reverse_deficiency_lower_bound': out((e-et)/4),
        'Delta': out(delta), 'Delta_T': out(dt),
        'score': out(e*e/delta), 'score_T': out(et*et/dt),
        'actual_subspace_distance_to_K0': out(norm(projector-p0)),
        'actual_projection_norm_squared': out(gamma2),
        'kept_root_small_eigenvalue_over_t_squared': out(ev_n[0]/(t*t)),
        'discarded_reference_mass': out(flag_reference/z),
        'rare_flag_mass': 'exactly 0',
        'alternative_residual_error': out(abs(ealt-e)),
        'alternative_entropy_error': out(abs(dalt-delta)),
    }
    if small_loss:
        copies = k*k
        input_overlap = 1/rare_mass
        output_overlap = root[3, 3]**2/(t*t*rare_mass)
        pure_gap = (mp.sqrt(1-input_overlap**copies)-mp.sqrt(1-output_overlap**copies))/2
        # Each experiment's trace separation differs from its pure comparison by
        # at most 2*N*(sqrt(p)+p), hence this risk-gap error bound for the two pairs.
        risk_error = copies*(mp.sqrt(p)+p)
        assert pure_gap-risk_error > 0
        assert abs(delta/(theta*theta)-1) < mp.mpf('0.001')
        assert abs(dt/(theta*theta)-(1-loss)) < mp.mpf('0.001')
        result.update({
            'Delta_over_theta_squared': out(delta/(theta*theta)),
            'Delta_T_over_theta_squared': out(dt/(theta*theta)),
            'e_over_theta': out(e/theta), 'e_T_over_theta': out(et/theta),
            'copies': copies, 'N_Delta': out(copies*delta),
            'collective_pure_comparison_risk_gap': out(pure_gap),
            'collective_risk_gap_error_bound': out(risk_error),
            'collective_actual_risk_gap_lower_bound': out(pure_gap-risk_error),
        })
    return result


def main():
    nodes = [Fraction(x) for x in (1, 4, 16, 64)]
    weights = []
    for i, x in enumerate(nodes):
        a = Fraction(1)
        for j, y in enumerate(nodes):
            if i != j:
                a *= -y/(x-y)
        weights.append(a)
    assert sum(weights) == 1
    assert all(sum(w*x**j for w, x in zip(weights, nodes)) == 0 for j in (1, 2, 3))
    exact_loss = 1/(4*sum(w*w for w in weights))
    assert exact_loss == Fraction(8037225, 74362436) and exact_loss > Fraction(39, 400)
    eps256 = 2*Fraction(1, 266)+2*Fraction(1, 266**2)
    assert 2*eps256 < Fraction(1, 64)
    cases = [(8, 17, '1e-4', '1e-24', 140),
             (64, 129, '1e-6', '1e-35', 170),
             (256, 513, '1e-6', '1e-40', 180),
             (256, 5000, '1e-6', '1e-40', 180)]
    results = []
    for case in cases:
        result = run_case(*case)
        print(json.dumps(result, indent=2), flush=True)
        results.append(result)
    for field in ('e', 'e_T', 'Delta', 'Delta_T', 'actual_projection_norm_squared'):
        assert results[-1][field] == results[-2][field]
    print(json.dumps(run_case(256, 5000, '1e-6', '1e-60', 260, small_loss=True), indent=2), flush=True)
    print('PASS: exact interpolation and quantified constants; finite joint physical data;')
    print('all original occupied modes; actual top-k/Helstrom span; recomputed output root;')
    print('supported input/output entropies; positive residual/deficiency gap; bounded exact alternative.')
    print('Numerics are high-precision diagnostics, not interval certificates or an all-CPTP obstruction.')


if __name__ == '__main__':
    main()
