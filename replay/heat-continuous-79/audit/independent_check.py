#!/usr/bin/env python3
"""Local exact corroboration and preservation checks; no builds or network.

The universal analytic arguments are audited in audit.txt. Mathematical
helpers here are independent of the author's check.py. Its separate replay
executes its exact source and redirects only the final checks.json write.
"""
from contextlib import redirect_stdout
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import io
import json
import os
from pathlib import Path
import runpy
import subprocess

import sympy as s

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
AUTHOR = BASE / 'heat-continuous-ring'
THEORY = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '9976642fad2531bc046baba01687525593c16a75'


def identity(path):
    b = path.read_bytes()
    return dict(bytes=len(b), sha256=hashlib.sha256(b).hexdigest(),
                git_blob_sha1=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())


def git(*args):
    return subprocess.check_output(['git', '-C', str(THEORY), *args],
        env=dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0'))


def exact_math():
    c, d = s.symbols('c d', real=True)
    b = s.Symbol('b', real=True, nonzero=True)
    cp = (c*d-1)/b
    F = s.Matrix([[c, b], [cp, d]])
    J = s.diag(1, -1)
    rev = s.simplify(J*F.inv()*J)
    assert rev == s.Matrix([[d, b], [cp, c]])
    h, k = s.symbols('h k', real=True)
    slope = (k-c*h)/b
    normal = s.Matrix([-slope, cp*h+d*slope])
    A = s.Matrix([[c/b, -1/b], [-1/b, d/b]])
    assert s.simplify(normal-A*s.Matrix([h, k])) == s.zeros(2, 1)
    Ar = s.Matrix([[d/b, -1/b], [-1/b, c/b]])
    assert s.simplify(A+s.diag(d/b, c/b)-Ar-s.diag(c/b, d/b)) == s.zeros(2)

    alpha, D = s.symbols('alpha D', positive=True)
    # D may have either sign: use a separate real nonzero symbol.
    D = s.Symbol('D', real=True, nonzero=True)
    R = s.Matrix([[1, -D], [-D, D*D]])/alpha
    ell, rr = s.symbols('ell rr', nonnegative=True)
    assert R.det() == 0
    assert s.simplify((R+s.diag(ell, rr)).det()
                      -(rr+D*D*ell)/alpha-ell*rr) == 0
    assert s.simplify(R[0, 1]**2/R[0, 0]-R[1, 1]) == 0
    # Differentiated s(d,z) and the Wronskian give these signed residues.
    assert s.simplify((1/D)/(alpha/D)-R[0, 0]) == 0
    assert s.simplify(-1/(alpha/D)-R[0, 1]) == 0

    u, w = s.symbols('u w', positive=True)
    assert s.integrate(30*u*u*(w-u)**2/w**5, (u, 0, w)) == 1
    a, e, re, im = s.symbols('a e re im', real=True)
    M = s.Matrix([[a, re+s.I*im], [re-s.I*im, e]])
    plus = s.Matrix([1, s.I])/s.sqrt(2)
    real = s.Matrix([1, 1])/s.sqrt(2)
    assert s.expand((plus.conjugate().T*M*plus)[0]) == (a+e)/2-im
    assert s.expand((real.T*M*real)[0]) == (a+e)/2+re
    # Literal polynomial packets at kappa=8 log(2), L0=1.
    # W has a common positive scalar N_phi*J(kappa)/(2*sinh(kappa)).
    Wfactor = s.Matrix([[s.Rational(2047, 32), s.Rational(31, 4)],
                        [s.Rational(31, 4), s.Rational(2047, 32)]])
    assert Wfactor.det() == s.Rational(4128705, 1024)

    # A finite exact check of the nonconstant-potential transmutation formula.
    # V(x)=g*x; check the full ODE power series through x^12, with arbitrary z.
    xi, eta, aa, bb, x, t, g, z = s.symbols('xi eta aa bb x t g z')
    term = g*(xi**2-eta**2)/4
    Fseries = term
    for unused in range(2):
        term = s.expand(s.integrate(s.integrate(
            g*(aa+bb)*term.subs({xi: aa, eta: bb}), (bb, 0, eta)), (aa, 0, xi)))
        Fseries += term
    K = s.expand(Fseries.subs({xi: (x+t)/2, eta: (x-t)/2}))
    free_t = sum((-z)**j*t**(2*j+1)/s.factorial(2*j+1) for j in range(6))
    transformed = free_t.subs(t, x)+s.integrate(K*free_t, (t, 0, x))
    coeff = [s.Integer(0)]*13
    coeff[1] = s.Integer(1)
    for n in range(11):
        coeff[n+2] = s.expand((g*(coeff[n-1] if n else 0)-z*coeff[n])/((n+2)*(n+1)))
    expected = sum(coeff[n]*x**n for n in range(13))
    assert s.expand(s.series(transformed, x, 0, 13).removeO()-expected) == 0

    # Weighted form: the real part of the cross term cancels exactly.
    ur, ui, dr, di, gamma = s.symbols('ur ui dr di gamma', real=True)
    val = s.expand(((dr+s.I*di)-gamma*(ur+s.I*ui))
                   *((dr-s.I*di)+gamma*(ur-s.I*ui)))
    assert s.simplify(s.re(val)-(dr**2+di**2-gamma**2*(ur**2+ui**2))) == 0
    time, tau, dist = s.symbols('time tau dist', positive=True)
    assert s.simplify(1/tau+1/(time-tau)-4/time
                      -(time-2*tau)**2/(time*tau*(time-tau))) == 0
    deriv = s.diff(time*s.exp(-dist**2/time), time)
    assert s.simplify(deriv-s.exp(-dist**2/time)*(1+dist**2/time)) == 0

    # A genuinely history-dependent Bernoulli tree with five fresh shots.
    eps = Q(1, 97)
    distributions = []
    for hypothesis in [0, 1]:
        law = {(): Q(1)}
        for step in range(5):
            nxt = {}
            for prefix, mass in law.items():
                p = Q(2+(sum(prefix)+step) % 4, 8)
                if hypothesis:
                    p += (-1 if sum(prefix) % 2 else 1)*eps
                assert 0 < p < 1
                nxt[prefix+(0,)] = mass*(1-p)
                nxt[prefix+(1,)] = mass*p
            law = nxt
        assert sum(law.values()) == 1
        distributions.append(law)
    tv = sum(abs(distributions[0][v]-distributions[1][v])
             for v in distributions[0])/2
    assert tv <= 1-(1-eps)**5 <= 5*eps
    return dict(status='PASS', exact_checks=[
        'unit-normal DN endpoint solve', 'unrestricted det-one transfer reversal',
        'physical reflected-potential collision identity', 'signed rank-one residues',
        'two-clean-lead residue determinant', 'designated-clean-lead extraction',
        'actual packet normalization and complex polarization sign',
        'actual packet W rational factor determinant',
        'V(x)=g*x Volterra transmutation through x^12, symbolic in z and g',
        'complex weighted-form identity', 'Duhamel exponent and age monotonicity',
        'exact adaptive Bernoulli transcript TV fixture'],
        adaptive_fixture_tv=str(tv), adaptive_union_bound=str(5*eps),
        universal_proof='audit.txt; finite identities do not prove the all-pole or continuum statements')


def main():
    paths = [AUTHOR/'proof.txt', AUTHOR/'check.py', AUTHOR/'checks.json',
             AUTHOR/'normalization-note.txt',
             BASE/'heat-continuous-stability/instability.txt',
             BASE/'heat-inverse/proof.txt',
             BASE/'heat-inverse-audit/review-result.json',
             BASE/'heat-inverse-audit/audit.txt']
    original_checks = json.loads((AUTHOR/'checks.json').read_text())
    paths += [AUTHOR/'sources'/name for name in original_checks['provenance']['sources']]
    before = {str(p): identity(p) for p in paths}
    assert before[str(AUTHOR/'proof.txt')]['sha256'] == original_checks['proof_sha256']
    assert before[str(AUTHOR/'check.py')]['sha256'] == original_checks['script_sha256']
    for name, meta in original_checks['provenance']['sources'].items():
        assert before[str(AUTHOR/'sources'/name)]['sha256'] == meta['sha256']
    blobs = {}
    for name, meta in original_checks['provenance']['immutable_blobs'].items():
        data = git('show', PIN+':'+name)
        blob = git('rev-parse', PIN+':'+name).decode().strip()
        assert hashlib.sha256(data).hexdigest() == meta['sha256']
        assert blob == meta['git_blob']
        blobs[name] = dict(git_blob=blob, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    result = exact_math()
    # Execute the author's exact source, redirecting ONLY its output artifact.
    write = Path.write_text
    def redirect_write(path, data, *args, **kwargs):
        if path.resolve() != (AUTHOR/'checks.json').resolve():
            raise RuntimeError('Unexpected write in author replay: '+str(path))
        return write(HERE/'author-replay.json', data, *args, **kwargs)
    captured = io.StringIO()
    Path.write_text = redirect_write
    try:
        with redirect_stdout(captured):
            runpy.run_path(str(AUTHOR/'check.py'), run_name='__main__')
    finally:
        Path.write_text = write
    replay = json.loads((HERE/'author-replay.json').read_text())
    expected = json.loads(json.dumps(original_checks))
    note_meta = expected['provenance']['approved_predecessor'][str(AUTHOR/'normalization-note.txt')]
    annotation = note_meta.pop('role')
    assert annotation == 'caller-supplied research guidance, not independent review'
    assert replay == expected, 'Replay differs beyond the one submitted provenance annotation'
    after = {str(p): identity(p) for p in paths}
    assert before == after
    result.update(author_replay='PASS; all computed values and hashes exactly reproduced',
                  submitted_json_annotation=dict(
                      path='provenance.approved_predecessor.'+str(AUTHOR/'normalization-note.txt')+'.role',
                      value=annotation,
                      note='This sole descriptive field is in submitted checks.json but is not emitted by check.py.'),
                  preservation='All checked inputs unchanged',
                  shared_repository_status=git('status', '--porcelain=v1').decode(),
                  pin=PIN, immutable_blobs=blobs, inputs=before,
                  completed_utc=datetime.now(timezone.utc).isoformat(),
                  no_builds_network_workers_or_worktrees=True)
    assert result['shared_repository_status'] == ''
    (HERE/'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    (HERE/'author-replay.stdout.txt').write_text(captured.getvalue())
    print(json.dumps({k: result[k] for k in ['status','author_replay','preservation']}))


if __name__ == '__main__':
    main()
