"""Read-only input audit; write this script's JSON only beside this script.

No author verification code is imported. Finite fixtures are diagnostic,
unprojected original central sources, not asymptotic ridge certificates.
"""
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

sys.dont_write_bytecode = True
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('OMP_NUM_THREADS', '1')

ROOT = Path(__file__).resolve().parent
INPUT = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/'
             'renewal-wu-compression-dec11/mps-weighted-ridge')
PIN = '9d97fe29dee55daedbdc8f76733a2037dbcd2473'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def provenance():
    sources = []
    for suffix in ('', '_CONTINUATION_I', '_CONTINUATION_II'):
        name = ('docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS'
                + suffix + '.md')
        data = subprocess.check_output(
            ['git', 'show', PIN + ':' + name], cwd=ROOT,
            env={**os.environ, 'GIT_NO_LAZY_FETCH': '1', 'GIT_OPTIONAL_LOCKS': '0'})
        sources.append({'path': name, 'bytes': len(data), 'sha256': digest(data),
                        'working_bytes_match_pin': (ROOT / name).read_bytes() == data})
    inputs = [{'path': str(INPUT / name), 'sha256': digest((INPUT / name).read_bytes())}
              for name in ('proof.txt', 'checks.py', 'verification.json')]
    return {'theory_commit': PIN, 'theory_sources': sources, 'input_files': inputs}


def scalar_checks():
    checks = 0
    degrees = []
    for m in range(7):
        a = F(1, 2**m)
        shifts = [F(2)**(j-m) for j in range(m+2)] * (m+1)
        epsilon = F(1, 3**(m+1))
        delta = 2*epsilon + epsilon**2
        assert delta < 1
        # Non-dyadic t, including points arbitrarily near the upper bin edge.
        ts = [F(1)] if m == 0 else [a, a*F(3, 2), a*F(199, 100)]
        for t in ts:
            assert a <= t < 2*a or (m == 0 and t == 1)
            assert t+a >= 3*t/2
            assert 9*epsilon**2/t <= F(2, 9)**m
            assert F(2, 9)**m <= a**2 <= t**2
            checks += 4
        for j in range(33):
            x = a + (2-a)*F(j, 32)
            product, approx = F(1), F(0)
            for sigma in shifts:
                approx += 2*product/(sigma+x)
                product *= (sigma-x)/(sigma+x)
            assert abs(product) <= epsilon
            assert x*approx == 1-product
            assert any(x <= sigma <= 2*x for sigma in shifts)
            checks += 3
        # Independently form both polynomials: f=(den-num)/x.
        den, num = [F(1)], [F(1)]
        for sigma in shifts:
            def times_linear(poly, sign):
                out = [F(0)]*(len(poly)+1)
                for j, value in enumerate(poly):
                    out[j] += sigma*value
                    out[j+1] += sign*value
                return out
            den, num = times_linear(den, 1), times_linear(num, -1)
        difference = [d-n for d, n in zip(den, num)]
        assert difference[0] == difference[-1] == 0
        assert difference[-2] != 0
        n = (m+1)*(m+2)
        assert len(shifts) == n and n % 2 == 0
        degrees.append({'m': m, 'numerator_degree': n-2, 'denominator_degree': n})
        checks += 4
    assert F(2, 49375) < F(158, 3110321) < F(917, 17910000)
    return {'exact_assertions': checks+1, 'degree_checks': degrees,
            'alpha_formula': 'log(9/2)/log(2)', 'alpha_gt_2_reason': '9/2 > 4'}


def physical_checks():
    from sympy import QQ, I, Rational, cos, sin, pi, sqrt, expand
    from flint import acb, arb, acb_mat, ctx
    field = QQ.algebraic_field(sqrt(3), I)
    zero, one = field.zero, field.one
    ctx.prec, ctx.threads = 256, 1

    def convert(expr):
        return field.from_sympy(expand(expr))

    def conj(x):
        return convert(field.to_sympy(x).conjugate())

    # Literal Definition 94.1, derived from its phase and skew formulas.
    r = Rational(1, 75)
    omega = (-1 + I*sqrt(3))/2
    charts = {}
    for delta, sigma in ((0, 1), (0, -1), (1, 1)):
        for i in range(3):
            for j in range(3):
                base = Rational(1, 3) + r*(int(i == j)-Rational(1, 3))
                skew = r*sin(2*pi*(i-j)/3)/3
                positive = r*expand(omega**(i+j))/6
                charts[delta, sigma, 3*i+j] = {
                    -1: convert((1+delta)*positive.conjugate()),
                    0: convert(base+sigma*(1-delta)*skew),
                    1: convert((1+delta)*positive)}

    def closed_counts(length, vertex):
        # Dynamic program, with no parity filtering inside a true block.
        states = {(vertex, (0,)*9): 1}
        for _ in range(length):
            nxt = Counter()
            for (last, counts), multiplicity in states.items():
                for new in range(3):
                    counts1 = list(counts)
                    counts1[3*new+last] += 1
                    nxt[new, tuple(counts1)] += multiplicity
            states = nxt
        return {counts: mult for (last, counts), mult in states.items() if last == vertex}

    def global_counts(lengths, vertices):
        counts = {(0,)*9: 1}
        for length, vertex in zip(lengths, vertices):
            nxt = Counter()
            for a, ma in counts.items():
                for b, mb in closed_counts(length, vertex).items():
                    nxt[tuple(x+y for x, y in zip(a, b))] += ma*mb
            counts = nxt
        return {a: ma for a, ma in counts.items() if all(x % 2 == 0 for x in a)}

    def feature(counts, delta, sigma, labels):
        poly = {0: one}
        for edge, count in enumerate(counts):
            for _ in range(count//2):
                nxt = {}
                for k, a in poly.items():
                    for l, b in charts[delta, sigma, edge].items():
                        nxt[k+l] = nxt.get(k+l, zero)+a*b
                poly = nxt
        return [poly.get(k, zero) for k in labels]

    def empty(n=3):
        return [[zero for _ in range(n)] for _ in range(n)]

    def add(a, b):
        return [[x+y for x, y in zip(ar, br)] for ar, br in zip(a, b)]

    def scale(a, value):
        return [[x*value for x in row] for row in a]

    def mul(a, b):
        return [[sum((a[i][k]*b[k][j] for k in range(len(b))), zero)
                 for j in range(len(b[0]))] for i in range(len(a))]

    def inner(a, b):
        value = sum((conj(x)*y for ar, br in zip(a, b) for x, y in zip(ar, br)), zero)
        return F(str(field.to_sympy(value)))

    def components(x):
        re, im = expand(field.to_sympy(x)).as_real_imag()
        return [str(re.coeff(sqrt(3), 0)), str(re.coeff(sqrt(3))),
                str(im.coeff(sqrt(3), 0)), str(im.coeff(sqrt(3)))]

    def ball(x):
        a, b, c, d = [arb(q) for q in components(x)]
        return acb(a+b*arb(3).sqrt(), c+d*arb(3).sqrt())

    def matrix(a):
        return acb_mat([[ball(x) for x in row] for row in a])

    def eye(n):
        return acb_mat([[int(i == j) for j in range(n)] for i in range(n)])

    def adj(a):
        return acb_mat([[a[j, i].conjugate() for j in range(a.nrows())]
                        for i in range(a.ncols())])

    def norm2(a):
        return (adj(a)*a).trace().real

    def assert_zero(a):
        assert all(a[i, j].contains(0) for i in range(a.nrows()) for j in range(a.ncols()))

    def scalar_ball(q):
        return arb(q.numerator)/q.denominator

    expected = json.loads((INPUT/'verification.json').read_text())
    expected_hashes = {tuple(f['supply']): f['exact_gram_sha256']
                       for f in expected['physical_controls']['fixtures']}
    output = []
    for lengths, vertices in (([8], [0]), ([4, 4], [0, 1])):
        T, B = sum(lengths), len(lengths)
        labels = [[k for k in range(-cutoff, cutoff+1)
                   if abs(k) <= T//2 and k not in {T//2, T//2-1, -T//2, -T//2+1}]
                  for cutoff in ((T+den-1)//den for den in (18000, 9000))]
        assert labels == [[-1, 0, 1], [-1, 0, 1]]
        counts = global_counts(lengths, vertices)
        H, Brev, C, D, Dminus = [empty() for _ in range(5)]
        for n, multiplicity in counts.items():
            plus = feature(n, 0, 1, labels[0])
            minus = feature(n, 0, -1, labels[0])
            alt = feature(n, 1, 1, labels[1])
            factor = field.convert(QQ(multiplicity, 3**B))
            for gram, left, right in ((H, plus, plus), (Brev, plus, minus),
                                       (C, alt, alt), (D, plus, alt),
                                       (Dminus, minus, alt)):
                for i, x in enumerate(left):
                    for j, y in enumerate(right):
                        gram[i][j] += factor*conj(x)*y
        assert D == Dminus
        A = scale(add(H, Brev), field.convert(QQ(1, 2)))
        data = [[q for row in mat for x in row for q in components(x)] for mat in (A, C, D)]
        gram_digest = digest(json.dumps(data).encode())
        assert gram_digest == expected_hashes[tuple(lengths)]

        # Exact finite Galerkin equations, independently of least squares.
        galerkin = []
        t0 = field.convert(QQ(1, 1000))
        A0 = [[A[i][j]+(t0 if i == j else zero) for j in range(3)] for i in range(3)]
        C0 = [[C[i][j]+(t0 if i == j else zero) for j in range(3)] for i in range(3)]
        for name, op in (
            ('L', lambda x: add(add(mul(A, x), mul(x, C)), scale(x, t0))),
            ('M_t', lambda x: mul(mul(A0, x), C0))):
            powers = [D]
            for _ in range(4):
                powers.append(op(powers[-1]))
            mu = [inner(D, power) for power in powers]
            det = mu[1]*mu[3]-mu[2]**2
            assert det > 0
            b = [(mu[0]*mu[3]-mu[1]*mu[2])/det,
                 (mu[1]**2-mu[0]*mu[2])/det]
            assert mu[0]-b[0]*mu[1]-b[1]*mu[2] == 0
            assert mu[1]-b[0]*mu[2]-b[1]*mu[3] == 0
            assert mu[2]-b[0]*mu[3]-b[1]*mu[4] != 0
            galerkin.append({'operator': name, 'degree': 2, 'exact_orthogonality': True,
                             'differs_from_least_squares': True})

        a, c, d = map(matrix, (A, C, D))
        ident = eye(3)
        tests = []
        for t, m in ((F(1), 0), (F(1, 2), 1), (F(3, 10), 2), (F(1, 8), 3)):
            tb = scalar_ball(t)
            u, v = a+tb*ident, c+tb*ident

            def filter_matrix(w):
                rho, f = ident, 0*ident
                for _ in range(m+1):
                    for j in range(m+2):
                        sigma = arb(2)**(j-m)
                        inverse = (w+sigma*ident).inv()
                        f += 2*inverse*rho
                        rho = (sigma*ident-w)*inverse*rho
                assert_zero(w*f-(ident-rho))
                return rho, f

            ra, fa = filter_matrix(u)
            rc, fc = filter_matrix(v)
            trial = fa*d*fc
            residual = d-u*trial*v
            assert_zero(residual-(ra*d+d*rc-ra*d*rc))
            weighted = tb*(adj(residual)*u.inv()*residual*v.inv()).trace()
            phi = tb*(adj(d)*u.inv()*d*v.inv()).trace()
            variational = tb*(2*(adj(d)*trial).trace().real
                              -(adj(trial)*u*trial*v).trace().real)
            assert weighted.imag.contains(0) and phi.imag.contains(0)
            assert (phi.real-variational-weighted.real).contains(0)
            eps = F(1, 3**(m+1))
            delta = 2*eps+eps**2
            assert weighted.real < scalar_ball(F(2, 9)**m)*norm2(d)
            assert weighted.real < tb**2*norm2(d)
            assert weighted.real < scalar_ball(delta**2)*phi.real
            tests.append({'t': str(t), 'm': m,
                          'weighted_residual_over_source_squared': str(weighted.real/norm2(d)),
                          'completion_of_square_enclosed_zero': True,
                          'relative_variational_bound_passed': True})
        output.append({'supply': lengths, 'closed_vertices': vertices,
                       'original_labels': labels, 'global_even_count_cells': len(counts),
                       'stationary_squared_factor': str(F(1, 3**B)),
                       'gram_sha256_matches_supplied_fixture': gram_digest,
                       'nonreal_source_entries': sum(any(F(q) for q in components(x)[2:])
                                                     for row in D for x in row),
                       'galerkin': galerkin, 'rational_residuals': tests})
    return {'precision_bits': ctx.prec, 'threads': ctx.threads,
            'author_code_imported': False, 'fixtures': output,
            'scope': 'Original central matrices, unprojected at diagnostic t only.'}


def main():
    inputs_before = provenance()
    result = {'status': 'PASS', 'provenance': inputs_before,
              'scalar_checks': scalar_checks(), 'physical_checks': physical_checks(),
              'script_sha256': digest(Path(__file__).read_bytes())}
    assert provenance() == inputs_before
    path = ROOT/'mps-weighted-ridge-independent-checks.json'
    path.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'status': result['status'], 'exact_scalar_assertions':
                      result['scalar_checks']['exact_assertions'], 'physical_fixtures': 2,
                      'rational_controls': 8, 'exact_galerkin_controls': 4,
                      'output': str(path)}))


if __name__ == '__main__':
    main()
