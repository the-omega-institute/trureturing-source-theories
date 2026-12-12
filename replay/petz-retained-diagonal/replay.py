#!/usr/bin/env python3
"""Independent exact identities + outward Arb checks. No output files written.
Requires sympy and python-flint; run python3 -B replay.py.
Universal claims are proved in proof.txt, not inferred from these checks.
"""
import sys
import sympy as sp
from flint import arb, ctx

if not __debug__:
    raise RuntimeError('Run with assertions enabled')
ctx.prec = 256
R = sp.Rational
I2 = sp.eye(2)
Z = sp.diag(1, -1)
X = sp.Matrix([[0, 1], [1, 0]])


def simp(M):
    return M.applyfunc(sp.simplify)


def zero(M):
    assert simp(M) == sp.zeros(*M.shape)


def aexpr(x):
    x = sp.sympify(x)
    if x.is_Rational:
        return arb(int(x.p)) / int(x.q)
    if x.is_Add:
        return sum((aexpr(y) for y in x.args), arb(0))
    if x.is_Mul:
        out = arb(1)
        for y in x.args:
            out *= aexpr(y)
        return out
    if x.is_Pow:
        b, e = x.args
        if e == R(1, 2):
            return aexpr(b).sqrt()
        if e == R(-1, 2):
            return 1 / aexpr(b).sqrt()
        if e.is_Integer:
            return aexpr(b) ** int(e)
    raise TypeError(x)


def am(M):
    return [[aexpr(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]


def add(A, B):
    return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def scale(t, A):
    return [[t*x for x in row] for row in A]


def mul(A, B):
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))), arb(0))
             for j in range(len(B[0]))] for i in range(len(A))]


def tr(A):
    return sum((A[i][i] for i in range(len(A))), arb(0))


def sq(x):
    # This installed Arb binding's generic power uses log(x), even for
    # integer exponents; direct multiplication also handles intervals at 0.
    return x*x


def identity2():
    return [[arb(1), arb(0)], [arb(0), arb(1)]]


def det2(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]


def sqrt2(A):
    d = det2(A).sqrt()
    den = (tr(A)+2*d).sqrt()
    return scale(1/den, add(A, scale(d, identity2())))


def log2(A):
    diff = (sq(A[0][0]-A[1][1])+4*A[0][1]*A[1][0]).sqrt()
    lo, hi = (tr(A)-diff)/2, (tr(A)+diff)/2
    assert lo > 0
    if diff == 0:
        return scale(lo.log(), identity2())
    b = (hi.log()-lo.log())/diff
    a = (hi*lo.log()-lo*hi.log())/diff
    return add(scale(a, identity2()), scale(b, A))


def norm2(A):
    d = det2(A)
    if d < 0:
        return (sq(A[0][0]-A[1][1])+4*A[0][1]*A[1][0]).sqrt()
    assert d > 0
    return abs(tr(A))


def rel2(A, B):
    return tr(mul(A, add(log2(A), scale(-1, log2(B)))))


def ber(x, y):
    return x*(x/y).log()+(1-x)*((1-x)/(1-y)).log()


def nearzero(x):
    assert x.contains(0), str(x)
    assert abs(x) < arb('1e-65'), str(x)


def report(name, x):
    print(name + ' = ' + str(x))


# Physical fixture, built as actual retained-first six-dimensional matrices.
theta = R(1, 10)
Q = sp.Matrix([[R(1, 2), R(1, 10)], [R(1, 10), R(1, 2)]])
L = sp.diag(R(1, 2), R(3, 2))
P = sp.Matrix([[R(1, 2)-sp.sqrt(6)/10, R(1, 10)],
               [R(1, 10), R(1, 2)+sp.sqrt(6)/10]])
sqQ = (Q+sp.sqrt(Q.det())*I2)/sp.sqrt(Q.trace()+2*sp.sqrt(Q.det()))
zero(sqQ*sqQ-Q)
zero(sqQ*L*sqQ-P)
assert P.det() == R(9, 50)
assert simp(P*Q-Q*P) != sp.zeros(2)
Ah, Bh = P-I2/20, Q-I2/20
assert sp.simplify(Ah.det()) == R(53, 400)
assert Bh.det() == R(77, 400)
s0 = s1 = I2/2
u0, u1 = (I2+R(4, 5)*Z)/2, (I2+R(4, 5)*X)/2
U, S = sp.diag(u0, u1)/2, sp.eye(4)/4
H0, H1 = u0-L[0, 0]*s0, u1-L[1, 1]*s1
assert sorted(H0.eigenvals()) == [R(-3, 20), R(13, 20)]
assert sorted(H1.eigenvals()) == [R(-13, 20), R(3, 20)]
Pi0, Pi1 = (I2+Z)/2, (I2+X)/2
assert Pi0*Pi1 != Pi1*Pi0
rho, sigma = sp.zeros(6), sp.zeros(6)
hi, ti = [0, 3], [1, 2, 4, 5]
for i in range(2):
    for j in range(2):
        rho[hi[i], hi[j]], sigma[hi[i], hi[j]] = Ah[i, j], Bh[i, j]
for i in range(4):
    for j in range(4):
        rho[ti[i], ti[j]], sigma[ti[i], ti[j]] = theta*U[i, j], theta*S[i, j]


def partial_trace(M):
    return sp.Matrix(2, 2, lambda i, j: sum(M[3*i+k, 3*j+k] for k in range(3)))


zero(partial_trace(rho)-P)
zero(partial_trace(sigma)-Q)
assert rho.trace() == sigma.trace() == 1
# Explicit map 3 -> 2: keep head, erase its two tail basis states.
K0 = sp.Matrix([[1, 0, 0], [0, 0, 0]])
K1 = sp.Matrix([[0, 0, 0], [0, 1, 0]])
K2 = sp.Matrix([[0, 0, 0], [0, 0, 1]])
assert sum((K.T*K for K in [K0, K1, K2]), sp.zeros(3)) == sp.eye(3)
rhoT = sum((sp.kronecker_product(I2, K)*rho*sp.kronecker_product(I2, K.T)
            for K in [K0, K1, K2]), sp.zeros(4))
sigmaT = sum((sp.kronecker_product(I2, K)*sigma*sp.kronecker_product(I2, K.T)
              for K in [K0, K1, K2]), sp.zeros(4))
for i in range(2):
    for j in range(2):
        assert sp.simplify(sum(rhoT[2*i+k, 2*j+k] for k in range(2))-P[i, j]) == 0
        assert sp.simplify(sum(sigmaT[2*i+k, 2*j+k] for k in range(2))-Q[i, j]) == 0

# Actual roots and full entropy subtraction, without comparator replacement.
AA, BB, PP, QQ, LL = map(am, [Ah, Bh, P, Q, L])
sqB = sqrt2(BB)
nearzero(sq(det2(sqB))-det2(BB))
Yh = mul(mul(sqB, LL), sqB)
a = norm2(add(AA, scale(-1, Yh)))
Dt = rel2(AA, BB)-rel2(PP, QQ)
d = ber(arb(9)/10, arb(1)/2)
eT, e = a+arb(1)/20, a+arb(2)/25
D = Dt+d/10
nearzero(tr(Yh)+arb(1)/20*tr(LL)-1)
assert Dt > 0 and D > Dt
assert e*e < 6*D and eT*eT < 6*Dt
assert arb('0.016379') < Dt < arb('0.016380')
assert arb('0.053185') < D < arb('0.053186')
assert arb('0.323399') < e*e/D < arb('0.323400')
assert arb('0.624643') < eT*eT/Dt < arb('0.624644')
report('head_residual', a)
report('Delta_T', Dt)
report('Delta', D)
report('input_score (below six)', e*e/D)
report('erased_score (below six)', eT*eT/Dt)
report('uniform_all_classical_residual_loss_lower_bound', (8-arb(57).sqrt())/100)
assert (8-arb(57).sqrt())/100 > 0
assert (8-arb(57).sqrt())/100 > arb('0.00450')
assert R(57) < 64  # Exact rational source of strictness.

# Independent conjugate verification via actual tilted binary densities.
def conjugate(lam, k):
    if k == 0:
        return arb(0), arb(1)/2, arb(1)/2, arb(0)
    if lam > 1:
        A, B = k.exp()-1, k*lam
        if A < B:
            return arb(0), arb(1)/2, arb(1)/2, arb(0)
        assert A > B
        y = 1/B-1/A
        x = k.exp()*y/(1+A*y)
        h = x-lam*y
    else:
        A, B = 1-(-k).exp(), k*lam
        if B < A:
            return arb(0), arb(1)/2, arb(1)/2, arb(0)
        assert B > A
        y = 1/A-1/B
        x = (-k).exp()*y/(1-A*y)
        h = lam*y-x
    assert 0 < x < 1 and 0 < y < 1 and h > 0
    rat = B/A
    C = rat-1-rat.log()
    nearzero(k*h-ber(x, y)-C)
    # Verify stationarity in the ORIGINAL two-variable objective.
    dx = (x*(1-y)/(y*(1-x))).log()
    if lam > 1:
        nearzero(dx-k)
        nearzero((y-x)/(y*(1-y))+k*lam)
    else:
        nearzero(dx+k)
        nearzero((y-x)/(y*(1-y))-k*lam)
    return C, x, y, h


for lam in [arb(1)/2, arb(3)/2]:
    for k in [arb(1)/4, arb(1), arb(2), arb(3)]:
        C, xx, yy, hh = conjugate(lam, k)
        report('C_lambda=' + str(lam) + '_k=' + str(k), C)
        if C > 0:
            # Matrix-level normalized tail cost and norm agree with binary h.
            MM = [[xx, arb(0)], [arb(0), 1-xx]]
            NN = [[yy, arb(0)], [arb(0), 1-yy]]
            nearzero(norm2(add(MM, scale(-lam, NN)))-abs(1-lam)-2*hh)
            nearzero(rel2(MM, NN)-ber(xx, yy))

# Check all factors in the physical squared-surplus dual at a nonzero k.
c, w = arb(2), arb(1)
k = 4*w/c
rows = [conjugate(lam, k) for lam in [arb(1)/2, arb(3)/2]]
Csum = sum((row[0] for row in rows), arb(0))
hsum = sum((row[3] for row in rows), arb(0))
dsum = sum((ber(row[1], row[2]) for row in rows), arb(0))
ee = eT+hsum/10
DD = Dt+dsum/20
psi = 2*w*eT-w*w-c*Dt+c/20*Csum
affine = 2*w*ee-w*w-c*DD
nearzero(psi-affine)
nearzero(ee*ee-c*DD-psi-sq(ee-w))
assert ee < 2 and DD > 0
report('dual_affine_factor_check', psi)

# Exact independent Jordan-algebra verification at several sizes.
for m in [1, 2, 3]:
    blocks = []
    angles = []
    for ell in range(m):
        rr = R(1, ell+3)
        cc, ss = (1-rr*rr)/(1+rr*rr), 2*rr/(1+rr*rr)
        blocks.append(sp.Matrix([[cc*cc, cc*ss], [cc*ss, ss*ss]]))
        angles.append(cc*cc)
    P0 = sp.diag(*([sp.diag(1, 0)]*m))
    P1 = sp.diag(*blocks)
    identity = sp.eye(2*m)
    central = (P0-P1)**2
    generators = []
    for ell, t in enumerate(angles):
        proj = identity
        for jj, tt in enumerate(angles):
            if jj != ell:
                proj = proj*(central-(1-tt)*identity)/(tt-t)
        target = sp.zeros(2*m)
        target[2*ell, 2*ell] = target[2*ell+1, 2*ell+1] = 1
        assert proj == target
        generators += [proj, proj*P0, proj*P1, proj*P0*P1]
    span = sp.Matrix.hstack(*(g.reshape(4*m*m, 1) for g in generators))
    assert span.rank() == 4*m  # m distinct full M_2 factors.
    for lam, ai, bi, Pi in [
        (R(1, 2), R(7, 8), R(1, 2), P0),
        (R(3, 2), R(3, 4), R(1, 3), P1),
    ]:
        si = (bi*Pi+(1-bi)*(identity-Pi))/m
        ui = (ai*Pi+(1-ai)*(identity-Pi))/m
        assert ui.trace() == si.trace() == 1
        hp, hm = ai-lam*bi, (1-ai)-lam*(1-bi)
        assert hp > 0 and hm < 0
        assert ui-lam*si == (hp*Pi+hm*(identity-Pi))/m
    print('Jordan factors:', m, '; exact d_min:', 2*m, '; algebra dimension:', span.rank())

print('PASS: exact physical identities, outward true gaps, binary conjugates,')
print('      surplus factors, uniform classical separator, and Jordan algebra.')
print('Universal optimization/encoder claims rely on the analytic proof, not sampling.')
