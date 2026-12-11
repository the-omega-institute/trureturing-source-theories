#!/usr/bin/env python3
"""Bounded corroboration, not a replacement for proof.txt's universal proof."""
from pathlib import Path
import hashlib
import json
import math
import subprocess
import sys
import xml.etree.ElementTree as ET

import numpy as np
import scipy
from scipy.integrate import quad, solve_bvp, solve_ivp
import sympy as sp

ROOT = Path(__file__).resolve().parent
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '9976642fad2531bc046baba01687525593c16a75'
PRIOR = ROOT.parent / 'heat-inverse'
AUDIT = ROOT.parent / 'heat-inverse-audit'
RESULTS = {}


def exact_checks():
    c, s, p = sp.symbols('c s p', nonzero=True, real=True)
    d = (1+s*p)/c
    F = sp.Matrix([[c, s], [p, d]])
    J = sp.diag(1, -1)
    Fr = sp.simplify(J * F.inv() * J)
    assert sp.simplify(Fr - sp.Matrix([[d, s], [p, c]])) == sp.zeros(2)
    A = sp.Matrix([[c/s, -1/s], [-1/s, d/s]])
    Ar = sp.Matrix([[d/s, -1/s], [-1/s, c/s]])
    LX = A + sp.diag(d/s, c/s)
    LY = Ar + sp.diag(c/s, d/s)
    assert sp.simplify(LX-LY) == sp.zeros(2)
    # Independently solve the two endpoint interpolation equations.
    h0, h1 = sp.symbols('h0 h1')
    left_slope = (h1-c*h0)/s
    normals = sp.Matrix([-left_slope, p*h0+d*left_slope])
    assert sp.simplify(normals-A*sp.Matrix([h0, h1])) == sp.zeros(2, 1)
    alpha, D = sp.symbols('alpha D', nonzero=True, real=True)
    R = sp.Matrix([[1, -D], [-D, D**2]])/alpha
    assert sp.simplify(R.det()) == 0
    assert sp.simplify(R-R[:, 0]*R[0, :]/R[0, 0]) == sp.zeros(2)
    ell, rr = sp.symbols('ell rr', nonnegative=True)
    total_R = R + sp.diag(ell, rr)
    assert sp.simplify(total_R.det()-(rr/alpha+D**2*ell/alpha+ell*rr)) == 0
    # Ordered point-packet determinant; nonnegative packets integrate this.
    k, L, x, y = sp.symbols('k L x y', positive=True)
    det = (sp.sinh(k*(L-x))*sp.sinh(k*y)
           - sp.sinh(k*x)*sp.sinh(k*(L-y))) / sp.sinh(k*L)**2
    assert sp.simplify(sp.expand_trig(det)-sp.sinh(k*(y-x))/sp.sinh(k*L)) == 0
    RESULTS['exact_symbolic'] = {
        'status': 'PASS',
        'checks': ['outward-normal endpoint solve', 'transfer reversal',
                   'physical reflected-arc/pendant collision identity',
                   'rank-one residue factorization', 'noncollision residue determinant',
                   'ordered free packet determinant'],
        'collision_matrix': str(LX),
    }


def interval(length, potential, kappa):
    def ode(x, Y):
        q = potential(x)+kappa*kappa
        return [Y[1], q*Y[0], Y[3], q*Y[2]]
    f = solve_ivp(ode, [0, length], [1, 0, 0, 1],
                  rtol=2e-12, atol=2e-13, dense_output=True)
    assert f.success
    c, cp, s, ds = f.y[:, -1]
    A = np.array([[c/s, -1/s], [-1/s, ds/s]])
    return A, f


def packet(x, length, label):
    w = length/8
    a = length*(1/4 if label == 0 else 5/8)
    u = np.asarray(x)-a
    return np.where((u >= 0) & (u <= w), math.sqrt(30)*w**(-2.5)*u*(w-u), 0.0)


def pairings(fun, length):
    out = []
    for label in [0, 1]:
        a = length*(1/4 if label == 0 else 5/8)
        out.append(quad(lambda x: float(packet(x, length, label))*float(fun(x)),
                        a, a+length/8, epsabs=2e-11, epsrel=2e-11)[0])
    return np.array(out)


def full_forced(edges, kappa, source):
    """Eight first-order ODEs, original continuity/Kirchhoff/leaf conditions."""
    def ode(t, Y):
        ans = np.empty_like(Y)
        for e, (length, q) in enumerate(edges):
            x = length*t
            force = packet(x, length, source) if e == 0 else 0.0
            ans[2*e] = length*Y[2*e+1]
            ans[2*e+1] = length*((q(x)+kappa*kappa)*Y[2*e]-force)
        return ans

    def bc(a, b):
        return np.array([
            a[0]-a[2], a[0]-a[4],  # v0 continuity
            b[0]-b[2], b[0]-a[6],  # v1 continuity
            b[4], b[6],            # Dirichlet leaves
            a[1]+a[3]+a[5],        # v0 inward-edge derivatives
            -b[1]-b[3]+a[7],       # v1 inward-edge derivatives
        ])
    mesh = np.linspace(0, 1, 321)
    sol = solve_bvp(ode, bc, mesh, np.zeros((8, len(mesh))),
                    tol=1e-9, max_nodes=12000)
    assert sol.success, sol.message
    assert np.max(np.abs(bc(sol.y[:, 0], sol.y[:, -1]))) < 1e-10
    return pairings(lambda x: sol.sol(x/edges[0][0])[0], edges[0][0]), len(sol.x)


def dirichlet_forced(length, q, kappa, source):
    def ode(x, Y):
        return np.vstack([Y[1], (q(x)+kappa*kappa)*Y[0]-packet(x, length, source)])
    mesh = np.linspace(0, length, 321)
    sol = solve_bvp(ode, lambda a, b: np.array([a[0], b[0]]),
                    mesh, np.zeros((2, len(mesh))), tol=1e-9, max_nodes=12000)
    assert sol.success
    return pairings(lambda x: sol.sol(x)[0], length)


def gluing_check():
    kappa = 1.4
    L0 = 1.2
    q0 = lambda x: 2+0.3*x+0.1*x*x
    edges = [(L0, q0), (1.1, lambda x: 0.2+x*x),
             (0.8, lambda x: -0.1+0.2*x), (1.6, lambda x: 0.7+0.1*np.cos(x))]
    E0, f0 = interval(L0, q0, kappa)
    _, fr = interval(L0, lambda x: q0(L0-x), kappa)
    sL = f0.y[2, -1]
    b0 = lambda x: fr.sol(L0-x)[2]/sL
    b1 = lambda x: f0.sol(x)[2]/sL
    W = np.column_stack([pairings(b0, L0), pairings(b1, L0)])
    assert np.linalg.det(W) > 0
    arc, _ = interval(*edges[1], kappa)
    left, _ = interval(*edges[2], kappa)
    right, _ = interval(*edges[3], kappa)
    Lambda = arc + np.diag([left[0, 0], right[0, 0]])
    C = np.linalg.inv(E0+Lambda)
    Mcols, Dcols, nodes = [], [], []
    for label in [0, 1]:
        m, n = full_forced(edges, kappa, label)
        Mcols.append(m)
        nodes.append(n)
        Dcols.append(dirichlet_forced(L0, q0, kappa, label))
    M, D = np.column_stack(Mcols), np.column_stack(Dcols)
    err = np.max(np.abs(M-D-W@C@W.T))
    Cr = np.linalg.solve(W, M-D)@np.linalg.inv(W.T)
    Lr = np.linalg.inv(Cr)-E0
    recovery_err = np.max(np.abs(Lr-Lambda))
    assert err < 2e-9
    assert recovery_err < 2e-6
    # Actual positive rank-one preparations and the imaginary-sign formula.
    eI = np.array([1., 0.])
    eJ = np.array([0., 1.])
    eR = (eI+eJ)/math.sqrt(2)
    eP = (eI+1j*eJ)/math.sqrt(2)
    M = (M+M.T)/2
    vals = [float(np.vdot(v, M@v).real) for v in [eI, eJ, eR, eP]]
    reconstructed = np.array([[vals[0], vals[2]-(vals[0]+vals[1])/2],
                              [vals[2]-(vals[0]+vals[1])/2, vals[1]]])
    assert np.max(np.abs(reconstructed-M)) < 1e-14
    assert abs(vals[3]-(vals[0]+vals[1])/2) < 1e-14
    RESULTS['continuous_gluing'] = {
        'status': 'PASS', 'kappa': kappa, 'known_length': L0,
        'known_potential': '2+0.3*x+0.1*x^2',
        'unknown_arc_length': 1.1, 'unknown_arc_potential': '0.2+x^2',
        'pendants': ['length 0.8; -0.1+0.2*x', 'length 1.6; 0.7+0.1*cos(x)'],
        'W': W.tolist(), 'det_W': float(np.linalg.det(W)),
        'direct_8_ODE_Kirchhoff_BVP_nodes': nodes,
        'packet_gluing_max_error': float(err), 'DN_recovery_max_error': float(recovery_err),
        'four_preparation_resolvent_values': vals,
        'note': 'Direct graph BVP uses no DN gluing in its solver; no all-pole disjointness is claimed for this numerical fixture.'}


def collision_check():
    V = lambda x: x
    Vr = lambda x: 1-x
    q0 = lambda x: 2+x
    fixtures = []
    for kappa in [1.2, 2.3]:
        A, _ = interval(1, V, kappa)
        Ar, _ = interval(1, Vr, kappa)
        LX = A + np.diag([Ar[0, 0], A[0, 0]])
        LY = Ar + np.diag([A[0, 0], Ar[0, 0]])
        err = np.max(np.abs(LX-LY))
        assert err < 2e-10
        assert np.max(np.abs(A-Ar)) > 1e-3
        eX = [(1, q0), (1, V), (1, Vr), (1, V)]
        eY = [(1, q0), (1, Vr), (1, V), (1, Vr)]
        MX = np.column_stack([full_forced(eX, kappa, j)[0] for j in [0, 1]])
        MY = np.column_stack([full_forced(eY, kappa, j)[0] for j in [0, 1]])
        merr = np.max(np.abs(MX-MY))
        assert merr < 2e-10
        fixtures.append({'kappa': kappa, 'DN_alias_max_error': float(err),
                         'direct_BVP_packet_alias_max_error': float(merr),
                         'arc_DN_difference': float(np.max(np.abs(A-Ar)))})
    RESULTS['physical_continuous_collision'] = {'status': 'PASS', 'fixtures': fixtures,
        'potentials': 'known arc 2+x; unknown arc x versus 1-x; pendants reflected/original in opposite orders',
        'all_lengths': 1, 'all_nonnegative': True,
        'universal_equality_basis': 'Exact symbolic reflection and DN identity; numeric samples do not establish all-z equality.'}


def series_and_asymptotics():
    length, kappa, sigma, N = 1.0, 8.0, 3.0, 100000
    n = np.arange(1, N+1, dtype=float)
    lam = (n*np.pi/length)**2
    residue = 2*lam/length
    # A combined fraction avoids subtracting two nearly equal reciprocals.
    terms = residue*(sigma*sigma-kappa*kappa)/((lam+sigma*sigma)*(lam+kappa*kappa))
    approx = kappa+float(np.sum(terms))
    exact = sigma/math.tanh(sigma*length)
    bound = (2*abs(kappa*kappa-sigma*sigma)*length/(math.pi**2*N)
             +2*kappa/math.expm1(2*kappa*length))
    assert abs(approx-exact) <= bound*1.001
    asym = []
    for k in [4., 8., 16.]:
        A, _ = interval(1, lambda x: x, k)
        scaled = k*(np.diag(A)-k)
        assert np.max(np.abs(scaled)) < 2
        asym.append({'kappa': k, 'kappa_times_diagonal_minus_kappa': scaled.tolist()})
    RESULTS['pole_series'] = {'status': 'PASS', 'free_length': length, 'evaluation_z': -sigma*sigma,
        'normalizing_kappa': kappa, 'retained_poles': N, 'approximation': approx,
        'exact': exact, 'error': abs(approx-exact), 'proved_tail_plus_normalization_bound': bound,
        'tail_bound_derivation': 'lambda_n=(n*pi/L)^2, r_n=2*lambda_n/L; tail <=2*abs(k^2-sigma^2)*L/(pi^2*N); |k*coth(kL)-k|=2*k/expm1(2*kL).'}
    RESULTS['negative_energy_normalization'] = {'status': 'PASS', 'potential': 'x on [0,1]', 'fixtures': asym}


def provenance():
    def git(*args):
        import os
        env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
        return subprocess.check_output(['git', '-C', str(THEORY), *args], env=env)
    assert git('cat-file', '-t', PIN).strip() == b'commit'
    assert git('status', '--porcelain') == b''
    files = [
        'docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_II.md',
        'docs/develop/theory/PASSIVE_METRIC_GRAPH_DIFFUSION_CONTINUATION_I.md',
    ]
    blobs = {}
    for name in files:
        blob = git('show', PIN+':'+name)
        blobs[name] = {'git_blob': git('rev-parse', PIN+':'+name).decode().strip(),
                       'sha256': hashlib.sha256(blob).hexdigest(), 'bytes': len(blob)}
    prior_inputs = {}
    for path in [PRIOR/'proof.txt', AUDIT/'review-result.json', AUDIT/'audit.txt',
                 ROOT/'normalization-note.txt']:
        data = path.read_bytes()
        prior_inputs[str(path)] = {'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
    approval = json.loads((AUDIT/'review-result.json').read_text())
    assert approval['conclusion']['verdict'] == 'approve'
    source_files = {}
    for path in sorted((ROOT/'sources').iterdir()):
        if path.is_file():
            b = path.read_bytes()
            source_files[path.name] = {'sha256': hashlib.sha256(b).hexdigest(), 'bytes': len(b)}
    source_urls = {
        'avdonin-edward-2508.10121v1.html': 'https://arxiv.org/html/2508.10121v1',
        'avdonin-edward-current-abs.html': 'https://arxiv.org/abs/2508.10121',
        'scalar-weyl-2101.08930v2.html': 'https://arxiv.org/html/2101.08930v2',
    }
    for name, url in source_urls.items():
        source_files[name]['url'] = url
    from bs4 import BeautifulSoup
    abs_soup = BeautifulSoup((ROOT/'sources'/'avdonin-edward-current-abs.html').read_bytes(), 'html.parser')
    history = abs_soup.select_one('.submission-history')
    assert history is not None
    history_text = history.get_text(' ', strip=True)
    assert '[v1]' in history_text and '[v2]' not in history_text
    assert source_files['avdonin-edward-2508.10121v1.html']['sha256'] == '796d1615c2a1bfc7515e53a8c979d176f32c7cc172b32a3007551158fb02b802'
    RESULTS['provenance'] = {'theory_pin': PIN, 'shared_repository_clean': True,
        'immutable_blobs': blobs, 'approved_predecessor': prior_inputs, 'sources': source_files,
        'predecessor_approval_scope': approval['conclusion']['scope'],
        'fresh_abstract_submission_history': history_text,
        'latest_accessible_arxiv_version': '2508.10121v1',
        'checks_date': '2026-12-11',
        'publisher_revision_fulltext_independently_checked': False}


def main():
    exact_checks()
    gluing_check()
    collision_check()
    series_and_asymptotics()
    provenance()
    RESULTS['status'] = 'PASS'
    RESULTS['versions'] = {'python': sys.version.split()[0], 'numpy': np.__version__,
                           'scipy': scipy.__version__, 'sympy': sp.__version__}
    RESULTS['proof_sha256'] = hashlib.sha256((ROOT/'proof.txt').read_bytes()).hexdigest()
    RESULTS['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    RESULTS['limits'] = ['Self-check, not independent review or formal/kernel acceptance.',
                         'Bounded numerical fixtures do not prove analytic continuation or all-pole uniqueness.',
                         'The written proof supplies the universal claims and exact physical collision alias.']
    target = ROOT/'checks.json'
    target.write_text(json.dumps(RESULTS, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'status': RESULTS['status'], 'checks': str(target),
                      'gluing_error': RESULTS['continuous_gluing']['DN_recovery_max_error'],
                      'collision_fixtures': RESULTS['physical_continuous_collision']['fixtures']}))


if __name__ == '__main__':
    main()
