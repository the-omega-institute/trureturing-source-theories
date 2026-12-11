#!/usr/bin/env python3
"""Portable exact replay for appendix §§1177–1183, 11 December 2026.

Adapted from petz-score-audit/replay.py (independent reviewer), SHA-256
 e66165252be116f94691a2010d87a1dca8290c0dd2a373e6a4bbf1a51b4248b7.
The physical fixture originates in petz-score-only/proof.txt and replay.py;
originals are unchanged. No input script is imported. The audit's exact
checks are retained; its NumPy sampling diagnostics are intentionally absent.
Additional exact physical sharpness, zero-source tail, and three-flag debit
checks follow below. Dependencies: sympy, python-flint.
Run: python3 -B replay.py, with assertions enabled. No writes or network.
"""
import os
for thread_option in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[thread_option] = '1'
import sympy as s
if not __debug__:
    raise RuntimeError("Assertions must be enabled; do not use python -O")
from flint import arb, ctx

ctx.prec, ctx.threads = 256, 1
I, O = s.eye(2), s.zeros(2)
X, J, Z = s.Matrix([[0, 1], [1, 0]]), s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)
q = s.Rational
exact = 0


def equal(a, b):
    global exact
    assert s.simplify(a - b) == (s.zeros(*a.shape) if isinstance(a, s.MatrixBase) else 0)
    exact += 1


def root2(a):
    r = (a + s.sqrt(a.det()) * I) / s.sqrt(s.trace(a) + 2 * s.sqrt(a.det()))
    equal(r * r, a)
    assert s.trace(r) > 0 and r.det() >= 0
    return s.simplify(r)


def tn2(a):
    equal(a, a.adjoint())
    t, d = s.simplify(s.trace(a)), s.simplify(a.det())
    return s.simplify(s.sqrt(t*t - 4*d) if d < 0 else abs(t))


def enclosure(x):
    """Algebraic/log expressions evaluated outward, with no float conversion."""
    if x.is_Rational:
        return arb(int(x.p)) / int(x.q)
    if x.is_Add:
        return sum(map(enclosure, x.args), arb(0))
    if x.is_Mul:
        v = arb(1)
        for y in x.args:
            v *= enclosure(y)
        return v
    if x.is_Pow:
        b, p = x.args
        if p == q(1, 2):
            return enclosure(b).sqrt()
        if p.is_Integer:
            return enclosure(b) ** int(p)
    if x.func == s.log:
        return enclosure(x.args[0]).log()
    raise TypeError(x)


def rel2(a, b):
    # log B = (log det B)/2 I + log((c+g)/(c-g))/(2g) (B-cI).
    ca, cb = s.trace(a)/2, s.trace(b)/2
    ga, gb = s.sqrt(ca*ca-a.det()), s.sqrt(cb*cb-b.det())
    ent = ca*s.log(a.det()) + ga*s.log((ca+ga)/(ca-ga)) if ga != 0 else 2*ca*s.log(ca)
    cross = ca*s.log(b.det())
    if gb != 0:
        cross += s.trace(a*(b-cb*I))*s.log((cb+gb)/(cb-gb))/(2*gb)
    return ent-cross


# Rebuild from the literal reference and source, then derive the likelihood.
S = [(3*I+v)/(4*s.sqrt(5)) for v in (Z, -Z, X, -X)]
B = [s.simplify(t*t) for t in S]
A = [b+J/40 for b in B]
A[0] += (I+J)/80
A[1] -= (I-J)/80
P, Q = sum(A, O), sum(B, O)
L = root2(Q).inv()*P*root2(Q).inv()
equal(L, I+J/4)
equal(P, I/2+J/8)
equal(Q, I/2)
Y = [s.simplify(root2(b)*L*root2(b)) for b in B]
for k in range(4):
    equal(root2(B[k]), S[k])
    assert A[k].det() > 0 and s.trace(A[k]) > 0
    equal(Y[k], B[k]+J/40)
equal([a.det() for a in A][0], q(19, 1600))
equal(A[1].det(), q(9, 1600))
equal(A[2].det(), q(3, 320))
equal(A[3].det(), q(3, 320))
e = sum(tn2(a-y) for a, y in zip(A, Y))
equal(e, q(1, 20))
g = ((0, 2), (1, 3))
At = [sum((A[i] for i in cell), O) for cell in g]
Bt = [sum((B[i] for i in cell), O) for cell in g]
Yt = [s.simplify(root2(b)*L*root2(b)) for b in Bt]
for k in range(2):
    equal(Bt[k].det(), q(82, 1600))
    equal(Yt[k], Bt[k]+s.sqrt(82)*J/160)
    equal(s.trace(Yt[k]), sum(s.trace(Y[i]) for i in g[k]))
    equal(At[k]-Yt[k], (-1)**k*I/80+(10-s.sqrt(82))*J/160)
    # Forward benchmark covariance fails, while exact reference reverse works.
    assert s.simplify(sum((Y[i] for i in g[k]), O)-Yt[k]) != O
    kraus = [S[i]*root2(Bt[k]).inv() for i in g[k]]
    equal(sum((v.adjoint()*v for v in kraus), O), I)
    for i, v in zip(g[k], kraus):
        equal(v*Yt[k]*v.adjoint(), Y[i])
equal(sum(tn2(a-y) for a, y in zip(At, Yt)), e)
# Check every legal assignment of the zero-residual flags, not just the author's.
for g0 in (0,1):
    for g1 in (0,1):
        groups = [[0],[1]]
        groups[g0].append(2)
        groups[g1].append(3)
        et = 0
        for cell in groups:
            ac,bc = sum((A[i] for i in cell),O),sum((B[i] for i in cell),O)
            yc = s.simplify(root2(bc)*L*root2(bc))
            equal(s.trace(yc),sum(s.trace(Y[i]) for i in cell))
            et += tn2(ac-yc)
        assert s.simplify(et-e) >= 0
# Direct-sum replica padding preserves all relative entropy terms algebraically.
for n in (2,7):
    equal(n*rel2(A[0]/n,B[0]/n),rel2(A[0],B[0]))
pi = q(9, 20)
ci = [tn2(pi*a-(1-pi)*y) for a, y in zip(A, Y)]
co = [tn2(pi*a-(1-pi)*y) for a, y in zip(At, Yt)]
for actual, target in zip(ci+co, [q(13,800),q(29,800),q(1,40),q(1,40),q(31,800),q(49,800)]):
    equal(actual, target)
equal((sum(ci)-sum(co))/2, q(1,800))
equal((1-e/2)/2, q(39,80))
D = enclosure(sum((rel2(a,b) for a,b in zip(A,B)), s.S.Zero)-rel2(P,Q))
Dt = enclosure(sum((rel2(a,b) for a,b in zip(At,Bt)), s.S.Zero)-rel2(P,Q))
assert arb('0.01129075505906376995671844146794548884') < D < arb('0.01129075505906376995671844146794548885')
assert arb('0.00385157407119944657176934665543493019') < Dt < arb('0.00385157407119944657176934665543493020')
assert 0 < Dt < D and arb(1)/(400*Dt) < 6
print('Exact physical fixture:', exact, 'identities so far; deficiency >= 1/800')
print('Independent directed Delta:', D)
print('Independent directed Delta_T:', Dt)
print('Independent directed debit:', D-Dt)
print('Independent directed scores:', arb(1)/(400*D), arb(1)/(400*Dt))

# Singular noncommuting reference flags, with Q approaching a rank-one limit.
# sqrt(B_i)=2 B_i exactly. Varying retained conditionals never commute jointly.
for eps in (s.S.One, q(1,32), q(1,32768)):
    vectors = [s.Matrix([1, t*eps]) for t in (1,-1,s.I,-s.I)]
    bs = [v*v.adjoint()/(4*(1+eps*eps)) for v in vectors]
    aa = [t*b for t,b in zip((q(3,2),q(1,2),q(4,3),q(2,3)), bs)]
    qq, pp = sum(bs,O), sum(aa,O)
    ll = s.Matrix([[1,q(1,4)-s.I/6],[q(1,4)+s.I/6,1]])
    equal(root2(qq)*ll*root2(qq), pp)
    yy = [s.simplify(4*b*ll*b) for b in bs]
    assert bs[0]*bs[2] != bs[2]*bs[0]
    for a,b,y in zip(aa,bs,yy):
        equal(b.det(), 0)
        equal((a-y).det(), 0)  # rank-one Hermitian residual is semidefinite.
        equal(tn2(a-y), abs(s.trace(a-y)))
    for cell in ((0,2),(1,3)):
        bg = sum((bs[i] for i in cell),O)
        equal(s.trace(root2(bg)*ll*root2(bg)), sum(s.trace(yy[i]) for i in cell))

# Singular retained source and zero-reference sector; exact support convention.
bs = [s.diag(q(1,6),q(1,12)), s.diag(q(1,12),q(1,6)), I/4, O]
aa = [s.diag(q(1,2),0), s.diag(q(1,3),0), s.diag(q(1,6),0), O]
equal(sum(aa,O), s.diag(1,0))
equal(sum(bs,O), I/2)
ff = [a-2*b*s.diag(1,0) for a,b in zip(aa,bs)]
for f in ff:
    equal(tn2(f), abs(s.trace(f)))
# Actual global rank-one Q (the theorem restricts R to its support).
aa1, bb1 = [q(2,3),q(1,3)], [q(1,2),q(1,2)]
equal(sum(abs(a-b) for a,b in zip(aa1,bb1)), q(1,3))

# Unbounded global likelihood; singular P does not commute with the actual Q.
t = q(1,1000)
qq = s.diag(1,t*t)/(1+t*t)
pp = (I+X)/2
ll = (1+t*t)*s.Matrix([[1,1/t],[1/t,1/(t*t)]])/2
equal(root2(qq)*ll*root2(qq),pp)
assert pp*qq != qq*pp and ll[1,1] > 500000
yr = root2(qq/4)*ll*root2(qq/4)
equal(yr,pp/4)
equal(sum(tn2(w*pp-yr) for w in (q(3,8),q(1,8),q(3,8),q(1,8))),q(1,2))

# Supported singular tail q_U, with global L having off-support coherence.
pr = s.diag(1,0)
aa = [pr/8,pr/16,s.Matrix([[q(7,16),q(1,16)],[q(1,16),q(3,8)]])]
bb = [pr/8,pr/8,s.diag(q(1,4),q(1,2))]
ll = 2*sum(aa,O)
equal(sum(bb,O),I/2)
assert ll*pr != pr*ll
yy = [root2(b)*ll*root2(b) for b in bb]
fu = sum(tn2(a-y) for a,y in zip(aa[:2],yy[:2]))
au,bu = sum(aa[:2],O),sum(bb[:2],O)
zu = tn2(au-root2(bu)*ll*root2(bu))
equal(fu, q(1,8))
equal(fu-zu,0)
equal(tn2(au-bu),q(1,16))  # Incorrect local-likelihood substitution changes z_U.
for yi in yy[:2]:
    equal(pr*(root2(bu)*ll*root2(bu))*pr/2,yi)
equal(tn2(q(2,3)*pr-pr/2)+tn2(pr/3-pr/2),q(1,3))
equal(s.trace(root2(bu)*ll*root2(bu)),sum(s.trace(y) for y in yy[:2]))

# Sharp trace-defect coefficient: C=e also checked (no trace information).
fs = [s.diag(q(1,16),-q(1,32)), s.diag(-q(1,32),q(1,16))]
fs += [-f for f in fs]
equal(sum(tn2(f) for f in fs), q(3,8))
equal(sum(abs(s.trace(f)) for f in fs), q(1,8))
equal(tn2(fs[0]+fs[1])+tn2(fs[2]+fs[3]), q(1,8))
equal(tn2(Z/16)+tn2(-Z/16), q(1,4))
equal(s.trace(Z/16), 0)

# Negative signed tail loss: erasure can INCREASE the recomputed residual.
aa = [s.diag(q(1,2),0), (I+X)/8, (I-X)/8]
bb = [I/4, (I+X)/8, (I-X)/8]
ll = s.diag(q(3,2),q(1,2))
yy = [root2(b)*ll*root2(b) for b in bb]
equal(sum(tn2(a-y) for a,y in zip(aa,yy)), q(1,4))
f_tail = sum(tn2(a-y) for a,y in zip(aa[1:],yy[1:]))
z_tail = tn2(sum(aa[1:],O)-root2(sum(bb[1:],O))*ll*root2(sum(bb[1:],O)))
equal(f_tail-z_tail, -q(1,4))
print('Exact singular/support/sharpness/negative-tail checks:', exact, 'total identities')

# Recompute the complete physical sharpness fixture, rather than just its F_i.
bs = [I/8 for _ in range(4)]
fs = [s.diag(q(1,16),-q(1,32)), s.diag(-q(1,32),q(1,16))]
fs += [-f for f in fs]
aa = [b+f for b,f in zip(bs,fs)]
pp,qq = sum(aa,O),sum(bs,O)
ll = root2(qq).inv()*pp*root2(qq).inv()
equal(ll,I)
equal(pp,I/2)
equal(qq,I/2)
for a,b,f in zip(aa,bs,fs):
    assert a.det() > 0 and s.trace(a) > 0 and b.det() > 0
    equal(a-root2(b)*ll*root2(b),f)
ee = sum(map(tn2,fs))
cc = sum(tn2(f)-abs(s.trace(f)) for f in fs)
et = 0
for cell in ((0,1),(2,3)):
    ag,bg = sum((aa[i] for i in cell),O),sum((bs[i] for i in cell),O)
    et += tn2(ag-root2(bg)*ll*root2(bg))
equal(ee,q(3,8))
equal(cc,q(1,4))
equal(et,ee-cc)
equal(et,q(1,8))

# Complete physical C=e case: zero traces carry no numerator information.
bs = [I/4,I/4]
aa = [bs[0]+Z/16,bs[1]-Z/16]
equal(sum(aa,O),sum(bs,O))
equal(sum(tn2(a-b) for a,b in zip(aa,bs)),q(1,4))
equal(tn2(sum(aa,O)-sum(bs,O)),0)

# Exact scalar mass cancellation used for arbitrary supported subdensities.
# h and k stand for Tr A log A and Tr A log B; Tr A = am.
am,bm = s.symbols('am bm',positive=True)
h,k = s.symbols('h k',real=True)
normalized = (h/am-s.log(am))-(k/am-s.log(bm))
equal(s.expand_log(am*normalized+am*s.log(am/bm),force=False),h-k)

# A literal three-flag output of the faithful fixture: U={1,3}, H={2,4}.
a3,b3 = [A[1],A[3],At[0]],[B[1],B[3],Bt[0]]
y3 = [root2(b)*L*root2(b) for b in b3]
equal(sum(a3,O),P)
equal(sum(b3,O),Q)
e3 = sum(tn2(a-y) for a,y in zip(a3,y3))
equal(e3,e)
fu = tn2(A[0]-Y[0])+tn2(A[2]-Y[2])
zu = tn2(At[0]-Yt[0])
equal(fu-zu,0)
equal(e3,sum(abs(s.trace(A[i]-Y[i])) for i in (1,3))+zu)
# Tail reference reverse transports the GLOBAL-likelihood benchmark exactly.
for i in (0,2):
    v = s.simplify(S[i]*root2(Bt[0]).inv())
    equal(v*Yt[0]*v.adjoint(),Y[i])
am,bm = s.trace(At[0]),s.trace(Bt[0])
equal(am,q(21,40))
equal(bm,q(1,2))
du_expr = sum((rel2(A[i],B[i]) for i in (0,2)),s.S.Zero)-rel2(At[0],Bt[0])
local_expr = am*(sum((rel2(A[i]/am,B[i]/bm) for i in (0,2)),s.S.Zero)
                 -rel2(At[0]/am,Bt[0]/bm))
du,du_local = enclosure(du_expr),enclosure(local_expr)
D3 = enclosure(sum((rel2(a,b) for a,b in zip(a3,b3)),s.S.Zero)-rel2(P,Q))
assert 0 < du < D and 0 < D3 < D
# Independent directed evaluations of the exact identity proved by mass cancellation.
assert abs(du-du_local) < arb(1)/10**65
assert abs(D-D3-du) < arb(1)/10**65
print('Three-flag actual tail debit:',du)
print('Three-flag actual loss:',D3)

# A zero-source, positive-reference tail is retained, not thrown away.
bs = [I/8,I/8,I/4]
aa = [O,O,I/2]
equal(sum(aa,O),I/2)
equal(sum(bs,O),I/2)
fu = tn2(-bs[0])+tn2(-bs[1])
zu = tn2(-bs[0]-bs[1])
equal(fu, q(1,2))
equal(fu-zu,0)
equal(sum(s.trace(b) for b in bs[:2]),q(1,2))
# The tail relative entropies are zero by the supported zero-source convention;
# head blocks and retained marginals do not change, hence the debit is zero.

print('PASS:',exact,'exact identities plus outward 256-bit entropy certificates')
print('Sharp coefficient 1; source/actual-return reverse deficiency >= 1/800')
print('No files written; no sampling, builds, network calls, or strict seed claim.')

