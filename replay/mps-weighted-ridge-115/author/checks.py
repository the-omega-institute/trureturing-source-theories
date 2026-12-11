"""One-process checks for proof.txt; writes only beside this script.

Asymptotic localization uses the established limits in Theory section 114.
Finite physical controls here use original central labels at small T and
diagnostic t, WITHOUT an assertion of nonempty original ridge projections.
"""
import hashlib
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
REPO = Path('/Users/macstudio/omega/trureturing-source-theories')
PIN = '9d97fe29dee55daedbdc8f76733a2037dbcd2473'
AUTHOR = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/'
              'next-verified-wave-dec11/mps/physical-source-mass/exact_source_replay.py')


def source_checks():
    records = []
    for suffix in ('', '_CONTINUATION_I', '_CONTINUATION_II'):
        name = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS' + suffix + '.md'
        data = subprocess.check_output(
            ['git', '-c', 'core.optionalLocks=false', 'show', PIN + ':' + name],
            cwd=REPO, env={**__import__('os').environ,
                          'GIT_NO_LAZY_FETCH': '1', 'GIT_OPTIONAL_LOCKS': '0'})
        if suffix == '':
            assert b'(61.5)' in data
        if suffix == '_CONTINUATION_II':
            for anchor in (b'## 109.', b'## 110.', b'## 111.', b'## 112.',
                           b'## 113.', b'## 114.', b'111.14', b'111.23', b'114.5'):
                assert anchor in data
        records.append({'commit': PIN, 'path': name, 'bytes': len(data),
                        'sha256': hashlib.sha256(data).hexdigest(),
                        'working_file_matches_pin_at_check': (REPO/name).read_bytes() == data})
    assert F(2,49375) < F(158,3110321) < F(917,17910000)
    return records


def scalar_checks():
    count = 0
    for m in range(7):
        t = F(1, 2**m)
        shifts = [F(2)**(j-m) for j in range(m+2)] * (m+1)
        eps = F(1, 3**(m+1))
        assert 9*eps**2/t <= t**2
        count += 1
        for j in range(25):
            x = t + (2-t)*F(j,24)
            rho = F(1)
            f = F(0)
            for sigma in shifts:
                f += 2*rho/(sigma+x)
                rho *= (sigma-x)/(sigma+x)
            assert abs(rho) <= eps
            assert x*f == 1-rho
            count += 2
        for j in range(9):
            x = t + (2-t)*F(j,8)
            y = t + (2-t)*F(8-j,8)
            rx = F(1)
            ry = F(1)
            for sigma in shifts:
                rx *= (sigma-x)/(sigma+x)
                ry *= (sigma-y)/(sigma+y)
            residual = rx+ry-rx*ry
            assert abs(residual) <= 3*eps
            assert t*residual**2/(x*y) <= t**2
            count += 2
    return count


def physical_matrices(lib, lengths, vertices):
    """Reconstruct literal complex central Grams from original legal paths."""
    T, B = sum(lengths), len(lengths)
    d = T//2
    labels = []
    for den in (18000,9000):
        n = (T+den-1)//den
        labels.append([k for k in range(-min(n,d),min(n,d)+1)
                       if k not in {d,d-1,-d,-d+1}])
    I0,I1 = labels
    H = lib.zeros(len(I0),len(I0))
    Brev = lib.zeros(len(I0),len(I0))
    C = lib.zeros(len(I1),len(I1))
    D = lib.zeros(len(I0),len(I1))
    Dminus = lib.zeros(len(I0),len(I1))
    counts = lib.actual_counts(lengths,vertices)
    norm = 3**B * 900**T
    for n,multiplicity in counts.items():
        features = []
        for delta,sigma,inds in ((0,1,I0),(0,-1,I0),(1,1,I1)):
            polynomial = {0:lib.K(1)}
            for e,nn in enumerate(n):
                for _ in range(nn//2):
                    polynomial = lib.polymul(polynomial,
                        lib.chart_numerator(delta,sigma,e//3,e%3))
            features.append([polynomial.get(k,lib.K()) for k in inds])
        plus,minus,alt = features
        for matrix,left,right in ((H,plus,plus),(Brev,plus,minus),
                                  (C,alt,alt),(D,plus,alt),(Dminus,minus,alt)):
            for i,x in enumerate(left):
                for j,y in enumerate(right):
                    matrix[i][j] += multiplicity*x.conj()*y/norm
    assert D == Dminus
    A = lib.scale(lib.add(H,Brev),F(1,2))
    assert A == lib.adj(A) and C == lib.adj(C)
    return A,C,D,labels,counts


def physical_checks():
    from flint import arb, acb, acb_mat, ctx
    ctx.prec = 192
    ctx.threads = 1
    spec = importlib.util.spec_from_file_location('original_exact_source_readonly',AUTHOR)
    lib = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lib)

    def ball(q):
        return arb(q.numerator)/q.denominator

    def complex_ball(x):
        a,b,c,d = x.v
        return acb(ball(a)+ball(b)*arb(3).sqrt(),ball(c)+ball(d)*arb(3).sqrt())

    def matrix(M):
        return acb_mat([[complex_ball(x) for x in row] for row in M])

    def adj(M):
        return acb_mat([[M[j,i].conjugate() for j in range(M.nrows())]
                        for i in range(M.ncols())])

    def eye(n):
        return acb_mat([[int(i==j) for j in range(n)] for i in range(n)])

    def norm2(M):
        total = arb(0)
        for i in range(M.nrows()):
            for j in range(M.ncols()):
                total += M[i,j].real**2+M[i,j].imag**2
        return total

    def contains_zero(M):
        assert all(M[i,j].contains(0) for i in range(M.nrows()) for j in range(M.ncols()))

    def rational_filter(U,m):
        I = eye(U.nrows())
        product = I
        approx = 0*I
        # Only shifted solves at t+sigma, never the target shift t.
        inverses = []
        for j in range(m+2):
            sigma = arb(2)**(j-m)
            inverse = (U+sigma*I).inv()
            inverses.append((sigma,inverse))
        for _ in range(m+1):
            for sigma,inverse in inverses:
                approx = approx + 2*inverse*product
                product = (2*sigma*inverse-I)*product
        contains_zero(U*approx-(I-product))
        return product,approx

    results = []
    expected = json.loads((AUTHOR.parent/'exact-source-replay.json').read_text())
    expected_hashes = {tuple(f['supply']): f['original_gram_sha256']
                       for f in expected['fixtures']}
    for lengths,vertices in (([8],[0]),([4,4],[0,1])):
        Ae,Ce,De,labels,counts = physical_matrices(lib,lengths,vertices)
        A,C,D = map(matrix,(Ae,Ce,De))
        source2 = norm2(D)
        nonreal_source_entries = sum(bool(x.v[2] or x.v[3]) for row in De for x in row)
        I,J = eye(A.nrows()),eye(C.nrows())
        # Both original half masses: the original stacked source norm is exact.
        source_original = norm2(D/arb(2).sqrt())*2
        assert source_original.overlaps(source2)
        tests = []
        for m in (1,3):
            t = arb(2)**(-m)
            U,V = A+t*I,C+t*J
            ra,fa = rational_filter(U,m)
            rc,fc = rational_filter(V,m)
            X = fa*D*fc
            R = D-U*X*V
            R2 = ra*D+D*rc-ra*D*rc
            contains_zero(R-R2)
            # Inversion here is only an independent small diagnostic check.
            weighted = t*(U.inv()*R*V.inv()*adj(R)).trace()
            assert weighted.imag.contains(0)
            upper = (arb(2)/9)**m * source2
            assert weighted.real < upper
            assert weighted.real < t**2*source2
            tests.append({'diagnostic_dyadic_m':m,'rational_degree_per_class':(m+1)*(m+2),
                          'distinct_poles_per_class':m+2,
                          'weighted_residual_over_source_squared':str(weighted.real/source2),
                          'certified_upper_ratio':str((arb(2)/9)**m),
                          'original_source_phase_and_residual_identity':True})
        data = [[str(q) for row in M for x in row for q in x.v] for M in (Ae,Ce,De)]
        gram_hash = hashlib.sha256(json.dumps(data).encode()).hexdigest()
        assert gram_hash == expected_hashes[tuple(lengths)]
        results.append({'supply':lengths,'closed_vertices':vertices,'T':sum(lengths),
                        'stationary_squared_factor':str(F(1,3**len(lengths))),
                        'global_parity':'one shared even mask',
                        'null_orientation_masses':['1/2','1/2'],'alternative_merged_mass':'1',
                        'original_surviving_labels':labels,'legal_even_count_cells':len(counts),
                        'nonreal_source_entries':nonreal_source_entries,
                        'exact_gram_sha256':gram_hash,
                        'matches_preserved_original_gram':True,
                        'finite_projection':'unprojected; diagnostic t, no original-ridge claim',
                        'rational_tests':tests})
    assert any(r['nonreal_source_entries'] for r in results)
    return {'precision_bits':ctx.prec,'computational_threads':ctx.threads,
            'imported_author_replay':str(AUTHOR),
            'imported_author_sha256':hashlib.sha256(AUTHOR.read_bytes()).hexdigest(),
            'fixtures':results}


def main():
    sources = source_checks()
    count = scalar_checks()
    physical = physical_checks()
    output = {'status':'PASS','theory_pin':PIN,'sources':sources,
              'exact_scalar_checks':count,'physical_controls':physical,
              'asymptotic_localization':'analytic consequence of pinned section 114; not finite extrapolation',
              'scope':'weighted residual bound and restricted polynomial localization; W5 and original floor remain open',
              'proof_sha256':hashlib.sha256((ROOT/'proof.txt').read_bytes()).hexdigest(),
              'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (ROOT/'verification.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'status':'PASS','exact_scalar_checks':count,
                      'original_physical_fixtures':len(physical['fixtures']),
                      'weighted_rational_residual_checks':4,'threads':physical['computational_threads']}))


if __name__ == '__main__':
    main()
