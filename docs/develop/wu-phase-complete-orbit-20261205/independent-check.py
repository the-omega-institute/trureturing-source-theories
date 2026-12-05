"""Read-only audit checks; no repository imports, builds, or mutations."""
from itertools import product
from pathlib import Path
import hashlib
import json
import sympy as S
import mpmath as mp

I2 = S.eye(2)
e = S.Matrix([[0, 1], [0, 0]])
Z = S.diag(1, -1)


def tensor(items):
    return S.kronecker_product(*items) if len(items) > 1 else items[0]


def jump(sites, j, neg, gauge):
    return tensor([e if k == j else Z if (min(k, j), max(k, j)) in neg
                   and (k < j if gauge == "forward" else k > j) else I2
                   for k in sites])


def energy(M, J, t):
    mass = S.trace(M**3)
    c = S.Rational(9, 4) / (1 + t**3)
    Q = J * J.H
    nonlinear = c * (t**2 * S.trace(M**2 * J * M * J.H)
                     + t * S.trace(M * J * M**2 * J.H)) / mass
    return c * (1 + (t**3 - 1) * S.trace(M**3 * Q) / mass) - nonlinear, nonlinear


def root(n, singular):
    dim = 2**n
    U = S.eye(dim)
    U[0, 0] = U[-1, -1] = S.Rational(3, 5)
    U[0, -1] = U[-1, 0] = 4*S.I/5
    assert U.H * U == S.eye(dim)
    return U * S.diag(*[0 if k == 0 and singular else k+1 for k in range(dim)]) * U.H


exact_cases = 0
for blocks in [((0,), (1,), (2,)), ((0, 2), (1,))]:
    order = sum((list(b) for b in blocks), [])
    perm = S.zeros(8)
    for idx, bits in enumerate(product((0, 1), repeat=3)):
        grouped = [bits[k] for k in order]
        dest = sum(x * 2**(2-k) for k, x in enumerate(grouped))
        perm[idx, dest] = 1
    for singular in [False, True]:
        roots = [root(len(block), singular) for block in blocks]
        M = perm * tensor(roots) * perm.T
        for flags in product((0, 1), repeat=3):
            neg = {p for p, flag in zip(((0, 1), (0, 2), (1, 2)), flags) if flag}
            for gauge in ["forward", "reverse"]:
                full = internal = correction = 0
                for j, t in enumerate((2, 4, 16)):
                    E, _ = energy(M, jump((0, 1, 2), j, neg, gauge), t)
                    owner = next(k for k, b in enumerate(blocks) if j in b)
                    Eint, B = energy(roots[owner], jump(blocks[owner], j, neg, gauge), t)
                    spectator_product = 1
                    for k, block in enumerate(blocks):
                        if k == owner:
                            continue
                        W = tensor([Z if (min(i, j), max(i, j)) in neg
                                    and (i < j if gauge == "forward" else i > j)
                                    else I2 for i in block])
                        A = roots[k]
                        f = S.trace(A * W * A**2 * W) / S.trace(A**3)
                        assert f == S.trace(A**2 * W * A * W) / S.trace(A**3)
                        assert f.is_real and 0 <= f <= 1
                        assert (f == 1) == (A**3 * W == W * A**3)
                        spectator_product *= f
                    full += E
                    internal += Eint
                    correction += B * (1 - spectator_product)
                assert S.simplify(full - internal - correction) == 0
                exact_cases += 1

# The Gibbs imaginary Gram witness, independent one-mode symbolic calculation.
t = S.symbols("t", positive=True)
c = S.Rational(9, 4) / (1+t**3)
a = 1/(1+t**3)
M = S.diag(1, t)
def H(B, C):
    return S.simplify(c*(t**2*S.trace(M**2*B*M*C.H)
                         + t*S.trace(M*B*M**2*C.H))/(1+t**3))
Y = -S.I*(e-e.H)
imag12 = S.simplify(S.im(H(e+e.H, Y)))
assert S.simplify(imag12 + c*a*t**2*(t-1)**2) == 0

# Source (3.22): the literal recursive parity is -Z, not Z.
assert I2 - 2*e*e.H == -Z

# Direct high precision source energy, without the product correction formula.
mp.mp.dps = 80
def mat(A):
    return mp.matrix([[complex(A[i, j]) for j in range(A.cols)] for i in range(A.rows)])
def kron(A, B):
    return mp.matrix([[A[i//B.rows, j//B.cols]*B[i%B.rows, j%B.cols]
                       for j in range(A.cols*B.cols)] for i in range(A.rows*B.rows)])
def tr(A):
    return sum(A[k,k] for k in range(A.rows))
def power(A, q):
    vals, vecs = mp.eighe(A)
    return vecs*mp.diag([mp.power(vals[k],q) for k in range(len(vals))])*vecs.H
def deficit_parts(R, betas, s, gauge):
    ds = [mp.matrix([[1/(1+mp.exp(b)),0],[0,mp.exp(b)/(1+mp.exp(b))]]) for b in betas]
    D = kron(*ds)
    G = power(D, 1/(2*s))
    Gi = G**-1
    M = power(R, 1/s)
    X = Gi*M*Gi
    LX = mp.zeros(4)
    for j in range(2):
        J = mat(jump((0,1),j,{(0,1)},gauge))
        def K(A):
            N = A.H*A
            return (N*X+X*N)/2-A.H*X*A
        LX += 2*ds[j][0,0]*K(J)+2*ds[j][1,1]*K(J.H)
    E = mp.re(s*(s/(s-1))/4*tr(power(M,s-1)*G*LX*G))
    vals, U = mp.eighe(R)
    entropy = sum(v*mp.log(v) for v in vals)
    entropy -= sum(mp.re(R[k,k])*mp.log(D[k,k]) for k in range(4))
    return E, entropy
def A_s(beta,s):
    if beta == 0:
        return mp.mpf('0.5')
    return s*(s/(s-1))*mp.sinh(beta/(2*s))*mp.sinh(beta/(2*(s/(s-1))))/(beta*mp.sinh(beta/2))

numeric_cases = []
for s in [mp.mpf('1.3'),mp.mpf('2'),mp.mpf('3'),mp.mpf('4.7')]:
    for betas in [(mp.mpf('0'),mp.mpf('0')),(mp.mpf('2.1'),mp.mpf('0.6'))]:
        for gauge in ['forward','reverse']:
            for i in range(2):
                for diagonal in [False,True]:
                    delta = mp.mpf('1e-16')
                    factors = [mp.matrix([[1/(1+mp.exp(b)),0],[0,mp.exp(b)/(1+mp.exp(b))]]) for b in betas]
                    direction = mp.matrix([[1,0],[0,-1]]) if diagonal else mp.matrix([[0,1j],[-1j,0]])
                    factors[i] += delta*direction
                    R = kron(*factors)
                    E, entropy = deficit_parts(R,betas,s,gauge)
                    spectator = 1-i
                    outgoing = spectator>i if gauge == 'forward' else spectator<i
                    aj = 1/(1+mp.exp(betas[spectator]))
                    predicted = mp.mpf(1) if diagonal else A_s(betas[i],s)*(1+(8*aj*(1-aj) if outgoing else 0))
                    error = abs(E/entropy-predicted)
                    assert error < mp.mpf('1e-13'), (s,betas,gauge,i,diagonal,error)
                    numeric_cases.append(error)

result = {
    'exact_product_energy_identities': exact_cases,
    'exact_product_checks': 'all 8 sign patterns; both gauges; singleton and noncontiguous pair partitions; faithful and singular complex roots',
    'exact_imaginary_gram': str(imag12),
    'source_literal_parity': 'I-2Q=-Z',
    'direct_source_local_ratio_cases': len(numeric_cases),
    'direct_source_local_ratio_max_error': mp.nstr(max(numeric_cases), 12),
    'numeric_scope': '80-digit mpmath evidence, not a universal proof',
}
Path('independent-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
