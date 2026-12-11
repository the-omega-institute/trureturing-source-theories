#!/usr/bin/env python3
"""Independent exact audit; does not import the author's graph or arithmetic.

Uses SymPy's rational Gaussian field matrix solver. Matrices are the genuine
unit-interval boundary operators divided by k, not discrete heat generators.
All output is written beside this script. No sampled heat kernel is used.
"""
from pathlib import Path
import hashlib
import json
import sys
import sympy as S

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE
OUT.mkdir(parents=True, exist_ok=True)
AUTHOR = HERE / 'author'
F = S.Rational
I = S.I


def canonical(a):
    return a.applyfunc(S.expand) if isinstance(a, S.MatrixBase) else S.expand(a)


def encode(x):
    if isinstance(x, S.MatrixBase):
        return [[str(S.cancel(x[i, j])) for j in range(x.cols)] for i in range(x.rows)]
    return str(S.cancel(x))


def physical_graph(m, z, tagged=False):
    d = m + 1
    # Exact integer ceil(log2(4m)), without floating-point rounding.
    D = d + (3 * (4*m - 1).bit_length() if tagged else 0)
    vertices = [('chain', h) for h in range(D + 1)]
    edges = []
    for h in range(1, D + 1):
        for branch in ('baseline', 'alternate'):
            middle = (branch, h)
            vertices.append(middle)
            transport = z if branch == 'alternate' and h <= d else S.Integer(1)
            edges.append((('chain', h-1), middle, transport))
            edges.append((middle, ('chain', h), S.Integer(1)))
    edges.append((('chain', D), ('chain', 0), S.Integer(1)))
    boundary = [('alternate', 2), ('chain', 2)]
    complement = [e for e in edges if e[:2] != tuple(boundary)]
    assert len(edges) == 4*D+1 and len(vertices) == 3*D+1
    assert len(complement) == len(edges)-1
    assert S.expand(z**m) == 1
    return vertices, edges, complement, boundary, D


def interval_data(q):
    # Differentiate sinh interpolants with outward normals (-d/dx,+d/dx).
    cosh = (1/q+q)/2
    sinh = (1/q-q)/2
    diagonal, offdiagonal = cosh/sinh, -1/sinh
    return S.Matrix([[diagonal, offdiagonal], [offdiagonal, diagonal]])


def vertex_operator(vertices, edges, q):
    number = {v: j for j, v in enumerate(vertices)}
    Q = S.zeros(len(vertices))
    E = interval_data(q)
    for u, v, T in edges:
        a, b = number[u], number[v]
        Q[a, a] += E[0, 0]
        Q[b, b] += E[1, 1]
        Q[a, b] += E[0, 1]*S.conjugate(T)
        Q[b, a] += E[1, 0]*T
    assert Q == Q.conjugate().T
    return Q


def dirichlet_boundary(Q, B):
    interior = [j for j in range(Q.rows) if j not in B]
    # Solve for actual vertex values for each boundary Dirichlet basis vector.
    harmonic = S.zeros(Q.rows, len(B))
    for j, b in enumerate(B):
        harmonic[b, j] = 1
    values = canonical(-Q.extract(interior, interior).inv(method='DM') * Q.extract(interior, B))
    for j, v in enumerate(interior):
        harmonic[v, :] = values[j, :]
    flux = canonical(Q * harmonic)
    assert flux.extract(interior, list(range(len(B)))) == S.zeros(len(interior), len(B))
    return flux.extract(B, list(range(len(B))))


def endpoint_compliance(Q, B):
    # Independent Neumann-load solve on the full uncut graph.
    loads = S.zeros(Q.rows, len(B))
    for j, b in enumerate(B):
        loads[b, j] = 1
    values = canonical(Q.inv(method='DM') * loads)
    assert canonical(Q * values) == loads
    return values.extract(B, list(range(len(B))))


def incidence_nullity(vertices, edges, parity):
    number = {v: j for j, v in enumerate(vertices)}
    A = S.zeros(len(vertices), len(edges))
    for j, (u, v, T) in enumerate(edges):
        A[number[u], j] = 1
        A[number[v], j] = -parity*T
    return A.cols - A.rank()


def check_fixture(m, z, q, tagged=False, check_modes=True):
    vertices, edges, complement, boundary, D = physical_graph(m, z, tagged)
    B = [vertices.index(v) for v in boundary]
    Qo = vertex_operator(vertices, complement, q)
    Q = vertex_operator(vertices, edges, q)
    L = dirichlet_boundary(Qo, B)  # Lambda/k
    C = endpoint_compliance(Q, B)  # k*C_actual
    E = interval_data(q)
    assert canonical(C.inv(method='DM')) == E + L
    assert dirichlet_boundary(Q, B) == E + L
    assert L == L.conjugate().T and C == C.conjugate().T
    assert L.det() > 0 and L[0, 0] > 0
    # Trial function and compliance bounds, exact Loewner tests for 2x2.
    c = E[0, 0]
    for X in (3*c*S.eye(2)-L, C-S.eye(2)/(5*c), E.inv()-C):
        assert X[0, 0] >= 0 and X[1, 1] >= 0 and S.simplify(X.det()) >= 0
    # Enumerate actual simple three-edge paths from a2 to v2 after the cut.
    neighbors = {v: [] for v in vertices}
    for u, v, T in complement:
        neighbors[u].append((v, T))
        neighbors[v].append((u, S.conjugate(T)))
    paths = []
    for u, t1 in neighbors[boundary[0]]:
        for v, t2 in neighbors[u]:
            for w, t3 in neighbors[v]:
                if w == boundary[1]:
                    paths.append((u, v, t3*t2*t1/(len(neighbors[u])*len(neighbors[v]))))
    assert paths == [(('chain', 1), ('baseline', 2), S.conjugate(z)/8)]
    if q <= F(1, 4):
        error = -L[1, 0]/q**3-S.conjugate(z)
        assert S.expand(error*S.conjugate(error)) <= (128*q)**2
    modes = None
    if check_modes:
        modes = {str(p): incidence_nullity(vertices, complement, p) for p in (1, -1)}
        assert modes['1'] == D-1+int(z == 1)
        assert modes['-1'] == D-1
    return L, C, {
        'm': m, 'root': str(z), 'exp_minus_k': str(q), 'tagged': tagged, 'D': D,
        'vertices': len(vertices), 'edges': len(edges), 'Lambda_over_k': encode(L),
        'k_times_C': encode(C), 'invisible_sine_modes_even_odd': modes,
        'exact_schur_gluing': 'PASS', 'exact_Loewner_bounds': 'PASS',
        'unique_length_three_transport_weight': encode(paths[0][2]),
    }


def kernel_and_polarization(C):
    # exp(-k/8)=1/2, so exp(-k)=1/256. Evaluate the literal interpolants.
    r = F(1, 2)
    sh = lambda n: (r**(-n)-r**n)/2
    ch = lambda n: (r**(-n)+r**n)/2
    b = lambda n: S.Matrix([sh(8-n)/sh(8), sh(n)/sh(8)])
    # Outward normal derivative of Dirichlet Green/k normalization cancels k.
    y = 5
    normal_dirichlet = -b(y)
    h = canonical(C*b(y))
    normal_observed = canonical(interval_data(r**8)*h+normal_dirichlet)
    L = canonical(C.inv()-interval_data(r**8))
    assert canonical(normal_observed+L*h) == S.zeros(2, 1)
    # The derivative jump of G_D is -1, using exact hyperbolic addition.
    jump = -(sh(y)*ch(8-y)+ch(y)*sh(8-y))/sh(8)
    assert jump == -1
    # G = G_D + b C b^T, exact self-adjoint kernel test at x=2/8,y=5/8.
    gd = sh(2)*sh(3)/sh(8)
    gxy = gd + (b(2).T*C*b(5))[0]
    gyx = gd + (b(5).T*C*b(2))[0]
    assert S.expand(gxy-S.conjugate(gyx)) == 0
    # Literal packet integral from (20), with its SAME common scalar removed.
    Z = S.Matrix([[r**(-6)-r**5, r**(-3)-r**2],
                  [r**(-3)-r**2, r**(-6)-r**5]])
    assert Z.det() == F(4128705, 1024)
    M = canonical(Z*C*Z.T)
    packets = [S.Matrix([1, 0]), S.Matrix([0, 1]),
               S.Matrix([1, 1])/S.sqrt(2), S.Matrix([1, I])/S.sqrt(2)]
    p = [S.expand((v.conjugate().T*M*v)[0]) for v in packets]
    recovered = S.Matrix([[p[0], p[2]-(p[0]+p[1])/2+I*((p[0]+p[1])/2-p[3])],
                          [p[2]-(p[0]+p[1])/2-I*((p[0]+p[1])/2-p[3]), p[1]]])
    assert canonical(recovered) == M
    assert canonical(Z.inv()*recovered*Z.inv().T) == C
    return {'Dirichlet_forcing_normal_sign': 'PASS', 'Green_jump': str(jump),
            'kernel_Hermitian_symmetry': 'PASS', 'four_packet_sign_and_inverse': 'PASS',
            'actual_W_common_scalar_factor': 'N_phi*J(k)/(2*sinh(k))',
            'W_rational_part': encode(Z), 'W_rational_determinant': str(Z.det())}


def profile_and_statistics():
    u, k = S.symbols('u k', positive=True)
    w = F(1, 8)
    polynomial = u*(w-u)
    norm = S.integrate(polynomial**2, (u, 0, w))
    energy = S.integrate(S.diff(polynomial, u)**2, (u, 0, w))/norm
    assert norm == w**5/30 and energy == 640
    integral = S.integrate(polynomial*S.exp(-k*u), (u, 0, w))
    formula = ((k*w-2)+(k*w+2)*S.exp(-k*w))/k**3
    assert S.simplify(integral-formula) == 0
    # Verify the normalizing profile mass without introducing irrational units.
    assert S.integrate(polynomial, (u, 0, w))**2/norm == 5*w/6
    p, eps = S.symbols('p eps', positive=True)
    kl = (p+eps)*S.log((p+eps)/p)+(1-p-eps)*S.log((1-p-eps)/(1-p))
    assert S.simplify(S.diff(kl, eps, 2).subs(eps, 0)/2-1/(2*p*(1-p))) == 0
    # Laplace transfer coefficient via the exact half-integer Bessel formula.
    # Integral t^(7/2)e^(-k^2 t-L^2/(4t)) =
    # 2*(L/(2k))^(9/2) K_(9/2)(kL).
    # K_(9/2)(x)=sqrt(pi/(2x))*e^-x*(1+10/x+45/x^2+105/x^3+105/x^4).
    L = S.symbols('L', positive=True)
    leading = S.simplify(k**2*2*(L/(2*k))**F(9, 2)*S.sqrt(S.pi/(2*k*L)))
    assert S.simplify(leading-S.sqrt(S.pi)*L**4/(16*k**3)) == 0
    return {'profile_energy': str(energy), 'profile_mass_squared': str(5*w/6),
            'exact_J_integral': 'PASS', 'Bernoulli_KL_quadratic_coefficient': '1/(2*p*(1-p))',
            'bounded_age_variance': '640*t+o(t)',
            'bounded_age_risk_inverse_information': 't^(-6)*exp(L_*^2/(2*t))',
            'Laplace_leading_multiplier': 'sqrt(pi)*L^4/16',
            'discarded_exp_age_risk_inverse_information': 'k^4*exp(2*L_*k)',
            'scope': 'Risk reductions and all-age equality are proved analytically in audit.txt; finite checks do not simulate tiny heat differences.'}


def main():
    reports, data = [], {}
    for q in [F(1, 2), F(1, 1024)]:
        for z in [S.Integer(1), S.Integer(-1), I, -I]:
            l, c, r = check_fixture(4, z, q, check_modes=(q == F(1, 2)))
            reports.append(r)
            data[q, z] = l, c
    _, _, r = check_fixture(2, S.Integer(-1), F(1, 2), tagged=True)
    reports.append(r)
    for z in [I, -I]:
        l, c, r = check_fixture(4, z, F(1, 256), check_modes=False)
        reports.append(r)
        data[F(1, 256), z] = l, c
    lp, cp = data[F(1, 2), I]
    lm, cm = data[F(1, 2), -I]
    assert lp == lm.conjugate() and cp == cm.conjugate()
    assert S.im(lp[1, 0]) == F(443256, 3065303)
    l1, c1 = data[F(1, 2), S.Integer(1)]
    ln, cn = data[F(1, 2), S.Integer(-1)]
    Cbar = (c1+cn)/2
    Lbar = (l1+ln)/2
    difference = (Cbar.inv()-interval_data(F(1, 2)))-Lbar
    assert difference != S.zeros(2)
    assert difference[0, 0] < 0  # inverse operator convexity has the correct direction.
    # One explicit resolving energy, all four scalar roots. General rank-f
    # multiplicity separation then follows analytically from their disjoint disks.
    # Every normalized -Lambda_10/q^3 is within 1/8 of its own conjugate root.
    q = F(1, 1024)
    for z in [S.Integer(1), S.Integer(-1), I, -I]:
        l, _ = data[q, z]
        e = -l[1, 0]/q**3-S.conjugate(z)
        assert S.expand(e*S.conjugate(e)) <= F(1, 64)
    # At scalar rank, a simultaneous endpoint U(1) gauge acts trivially.
    assert lp != lm
    at_profile = data[F(1, 256), I][1]
    at_profile_conj = data[F(1, 256), -I][1]
    Z = S.Matrix([[F(2047, 32), F(31, 4)], [F(31, 4), F(2047, 32)]])
    vplus = Z*S.Matrix([1, I])
    vminus = S.conjugate(vplus)
    quadratic = lambda c, v: S.expand((v.conjugate().T*c*v)[0]/2)
    assert quadratic(at_profile, vplus) == quadratic(at_profile_conj, vminus)
    assert quadratic(at_profile, vplus) != quadratic(at_profile_conj, vplus)
    result = {
        'status': 'PASS', 'independence': 'Fresh graph, interval-normal differentiation, SymPy exact Gaussian-field linear solves; no author functions imported.',
        'sympy_version': S.__version__, 'fixtures': reports,
        'signed_DN_witness_Im_Lambda10_over_k': str(S.im(lp[1, 0])),
        'higher_rank_effective_minus_traced_DN_over_k': encode(difference),
        'higher_rank_obstruction': 'PASS: physical U=diag(1,-1), f=2, m=4, q=1/2',
        'fixed_energy_root_separation': 'PASS: k=log(1024); four disjoint rational-certified root disks; all rank-f multiplicities follow by sector multiplicities.',
        'actual_profile_conjugated_phase_ambiguity': 'PASS; fixed-handedness pair differs',
        'kernel_and_packets': kernel_and_polarization(at_profile),
        'normalization_and_statistics': profile_and_statistics(),
        'proof_sha256': hashlib.sha256((AUTHOR/'proof.txt').read_bytes()).hexdigest(),
        'author_script_sha256': hashlib.sha256((AUTHOR/'replay.py').read_bytes()).hexdigest(),
        'independent_script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    (OUT/'independent-replay.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'status': result['status'], 'fixtures': len(reports),
                      'signed_fraction': result['signed_DN_witness_Im_Lambda10_over_k'],
                      'higher_rank_difference': result['higher_rank_effective_minus_traced_DN_over_k']}))


if __name__ == '__main__':
    main()
