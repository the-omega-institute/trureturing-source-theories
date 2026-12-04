from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import os
import subprocess

root = Path(__file__).resolve().parent
research = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d')
repo = Path('/Users/macstudio/omega/trureturing-source-theories')
revision = 'b223ffd66948b78d89859f41b36f941ae2ca4885'
relative = 'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md'
git_env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_LAZY_FETCH='1')
pinned = subprocess.run(['git', '-C', str(repo), 'show', revision + ':' + relative],
                        env=git_env, capture_output=True, check=True).stdout
assert pinned == (repo / relative).read_bytes()

m, L = F(8, 25), F(77, 75)
C0 = F(1, 3) + F(1, 75)**2 / (6 * L**2)
Ch = F(1, 3) + F(1, 75)**2 * 4 / (6 * L**2)
assert C0 == F(3953, 11858)
def plane(S, V, c):
    return c*c/S + (1-c)**2/V
A0 = plane(F(11, 5), F(20, 3), C0)
B0 = plane(F(3), F(12), C0)
assert A0 == F(103564535, 883847888)
assert B0 == F(124993861, 1687345968)
p = L**4 * (6*m**3*A0 + 2*L*m**2*B0)
assert p == F(2099675017496, 48944091796875)
angles = []
for S, V in [(F(11, 5), F(20, 3)), (F(3), F(12))]:
    overlap = C0*Ch/S + (1-C0)*(1-Ch)/V
    cosine2 = overlap**2 / (plane(S, V, C0)*plane(S, V, Ch))
    source = 1-S*V*(Ch-C0)**2 / (
        ((1-C0)**2*S+C0**2*V)*((1-Ch)**2*S+Ch**2*V))
    assert cosine2 == source and 0 < cosine2 < 1
    angles.append(str(cosine2))

def zeros(n): return [[F(0) for _ in range(n)] for _ in range(n)]
def transpose(A): return [list(row) for row in zip(*A)]
def multiply(A, B):
    Bt = transpose(B)
    return [[sum((x*y for x,y in zip(row,col)), F(0)) for col in Bt] for row in A]
def trace(A): return sum((A[i][i] for i in range(len(A))), F(0))
def outer(v): return [[x*y for y in v] for x in v]
def mixture(vectors, weights):
    n = len(vectors[0]); A = zeros(n)
    for v,w in zip(vectors, weights):
        O = outer(v)
        for i in range(n):
            for j in range(n): A[i][j] += w*O[i][j]
    tr = trace(A)
    return [[x/tr for x in row] for row in A]
def sylvester(A, C, Q, q):
    # Exact original-spectra floor: Y solves A Y + Y C + q Y = Q.
    n = len(A); n2 = n*n
    augmented = [[F(0) for _ in range(n2+1)] for _ in range(n2)]
    for i in range(n):
        for j in range(n):
            row = augmented[i*n+j]
            for k in range(n):
                row[k*n+j] += A[i][k]
                row[i*n+k] += C[k][j]
            row[i*n+j] += q
            row[-1] = Q[i][j]
    for k in range(n2):
        pivot = next(i for i in range(k,n2) if augmented[i][k])
        augmented[k],augmented[pivot] = augmented[pivot],augmented[k]
        v = augmented[k][k]
        augmented[k] = [x/v for x in augmented[k]]
        for i in range(n2):
            if i != k and augmented[i][k]:
                v = augmented[i][k]
                augmented[i] = [x-v*y for x,y in zip(augmented[i],augmented[k])]
    return [[augmented[i*n+j][-1] for j in range(n)] for i in range(n)]
def floor(A, C, Q, q):
    Y = sylvester(A, C, Q, q)
    return q*q*trace(multiply(multiply(multiply(A,Y),C),transpose(Y)))

c, s = F(3,5), F(4,5)
A = mixture([[1,0,0,0,1],[0,2,0,0,-1]], [F(1,3),F(2,3)])
C = mixture([[c,0,s,0,2],[0,2*c,0,2*s,1]], [F(2,5),F(3,5)])
Q = zeros(5); I = zeros(5); Qperp = zeros(5)
for i in range(5):
    I[i][i] = 1
    Q[i][i] = int(i<4)
    Qperp[i][i] = int(i==4)
assert multiply(A,Q) != multiply(Q,A)
assert multiply(C,Q) != multiply(Q,C)
ar, cr = trace(multiply(A,Q)), trace(multiply(C,Q))
compressed_overlap = trace(multiply(multiply(multiply(A,Q),C),Q))
assert compressed_overlap <= c*c*ar*cr
q = F(1,7)
fq, fp, fi = floor(A,C,Q,q), floor(A,C,Qperp,q), floor(A,C,I,q)
bound = c*c*min(q*q*2/4, q*min(ar,cr)/4, ar*cr)
assert 0 <= fq <= bound
cross = fi-fq-fp
assert cross <= 0 or cross*cross <= 4*fq*fp

paths = [repo/relative,
         research/'next-mps-small-exponent-20261204/theory-stronger-p-append.txt',
         research/'next-mps-continuum-tilt-20261203/proof.txt',
         research/'next-mps-continuum-tilt-20261203/sources/msw-section4-excerpts.tex',
         research/'next-mps-continuum-tilt-20261203/sources/fang-hayashi-assumptions.tex',
         root/'proof.txt', root/'verify.py']
output = {
    'status': 'passed', 'arithmetic': 'exact fractions; no floating point',
    'source_revision': revision,
    'pinned_bytes_equal_actual_source': True,
    'checks': ['exact section-36 p', 'both physical plane-angle identities at h=1',
               'angle-weighted trace product with noncommuting A,C,Q',
               'original-spectra regularized floor via exact Sylvester solve',
               'coherent triangle bound without pinching'],
    'plane_cosine_squared': angles,
    'operator_example': {'q':str(q),'floor_Q':str(fq),'upper_bound':str(bound),
                         'all_three_operators_noncommuting_as_required': True},
    'scope': 'Finite corroboration only; all-T and strict-interval proofs are analytic in proof.txt.',
    'sha256': {str(path):hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
}
(root/'verification.json').write_text(json.dumps(output, indent=2, allow_nan=False)+'\n')
print(json.dumps({'status':output['status'],'checks':output['checks']}))
