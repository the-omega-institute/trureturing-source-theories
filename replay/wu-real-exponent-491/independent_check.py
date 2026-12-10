#!/usr/bin/env python3
"""Independent exact physical audit. Requires SymPy; no author code imported.

Matrix cases check the uncentered signed Lindblad functional, entropy,
centering and dual separately. They support, rather than replace, the
continuum proof in the manuscript and independent-review.txt.
"""
import itertools
import json
import sys
import sympy as S

if sys.flags.optimize:
    raise SystemExit('Assertions must be enabled.')

Q = S.Rational
I = S.eye(4)
m = S.Matrix([8, 1, Q(1, 512), Q(1, 4096)])
mass = sum(m)
log2m = S.diag(3, 0, -9, -12)
Jw, Jc = S.zeros(4), S.zeros(4)
Jw[1, 0] = Jw[3, 2] = 1
Jc[2, 0], Jc[3, 1] = -1, 1
zero = S.zeros(4)


def simp(x):
    return S.cancel(S.expand_complex(x))


def eq(x, y=0):
    if isinstance(x, S.MatrixBase):
        if y == 0:
            y = S.zeros(x.rows, x.cols)
        assert (x-y).applyfunc(simp) == zero
    else:
        assert simp(x-y) == 0, simp(x-y)


def lindblad(X, J, M):
    def K(V):
        A = V.H*V
        return (A*X+X*A)/2-V.H*X*V
    return (2*K(J)+2*M*K(J.H))/(1+M)


for J in (Jw, Jc):
    eq(J*J)
    eq(J.H*J+J*J.H, I)
eq(Jw*Jc+Jc*Jw)
eq(Jw.H*Jc+Jc*Jw.H)
eq(lindblad(I, Jw, 8)+lindblad(I, Jc, 4096))

# Independent algebra for the thermal centered function, with q=u^(s-1).
u, q = S.symbols('u q', positive=True)
gamma = 1/(1+u*q)
thermal = (u-1)*(q-1)/(u*q-1)
A = (gamma*(u*q-1+q+u)-thermal)/2
B = (gamma*(1-u*q+q+u)+thermal)/2
assert S.cancel(A-gamma*u*q*(u+q-2)/(u*q-1)) == 0
assert S.cancel(B-gamma*(2*u*q-u-q)/(u*q-1)) == 0
assert S.cancel(A-gamma*q-gamma*u+B) == 0
assert S.cancel(A/(u*q)-gamma-gamma+B) == 0

# Exact Sturm count, not approximate root finding.
v = S.symbols('v')
poly = S.Poly(v**3+9*v**2+49*v-1314, v)
assert poly.count_roots(0, S.oo) == 1
assert poly.count_roots(Q(15, 2), Q(38, 5)) == 1
assert poly.eval(Q(15, 2)) == -Q(147, 8)
assert poly.eval(Q(38, 5)) == Q(2152, 125)
lo, hi = Q(15, 2), Q(38, 5)
for _ in range(64):
    mid = (lo+hi)/2
    if poly.eval(mid) < 0:
        lo = mid
    else:
        hi = mid
assert poly.eval(lo) < 0 < poly.eval(hi)

frames = []
for p in itertools.permutations(range(4)):
    frames.append(('perm'+''.join(map(str, p)), I[:, list(p)]))
vec = S.Matrix([1, 1+S.I, 2-S.I, 3+2*S.I])
H = I-2*vec*vec.H/(vec.H*vec)[0]
frames.append(('dense_complex_householder', H))
# Complex cold rotation in reference order; W10=W32=1 exactly.
R = S.Matrix([[Q(3,5),0,S.I*Q(4,5),0],
              [0,Q(3,5),0,S.I*Q(4,5)],
              [S.I*Q(4,5),0,Q(3,5),0],
              [0,S.I*Q(4,5),0,Q(3,5)]])
frames.append(('complex_cold_rotation', R))
transitions = []
for name, V in frames:
    eq(V.H*V, I)
    probs = []
    for J in (Jw, Jc):
        K = V.H*J*V
        P = K.applyfunc(lambda z: simp(z*S.conjugate(z)))
        for i in range(4):
            eq(sum(P[i,j]+P[j,i] for j in range(4)), 1)
        probs.append(P)
    W, C = probs
    assert all(0 <= W[i,j]+C[i,j] <= 1 for i in range(4) for j in range(4))
    assert 64*W[1,0]+C[2,1]-2*C[3,0] <= 64
    transitions.append((name, V, W, C))

cases = []
for ar in (Q(9,8), Q(5,4), Q(3,2), Q(2), Q(5,2), Q(11,4)):
    a = ar**2
    x = S.Matrix([a, 1, a**-3, a**-4])
    G = S.diag(ar, 1, ar**-3, ar**-4)
    Gi = G.inv()
    t = a**4
    vv = a+8/a
    fc = (t-1)*(4096-t)/(4095*t)
    fw = fc/4
    costs, ys, residuals = [], [], []
    for uu, M, f in ((a, 8, fw), (t, 4096, fc)):
        # Derived from the directed contraction, not the author's Laurent class.
        cost = S.Matrix(4,4,lambda i,j:
            (M*m[i]+m[j]-(M/uu)*(m[i]/x[i])*x[j]
             -uu*x[i]*(m[j]/x[j]))/(1+M)-f*m[i])
        y = [cost[i,i]/2 for i in range(4)]
        centered = S.Matrix(4,4,lambda i,j: cost[i,j]-y[i]-y[j])
        costs.append(cost); ys.append(y); residuals.append(centered)
    rw, rc = residuals
    AA, pp, hh = -rw[1,0], -rc[1,0], -rc[2,1]
    d4, d5, qq = AA-pp-64*hh, (AA-pp)/4096, pp/4096
    eq(rc[3,0]-2*hh, (9-vv)*(1314-49*vv-9*vv**2-vv**3)/2396745)
    eq(d4, (9-vv)*(7927659-117809*vv-46089*vv**2-9281*vv**3)/19173960)
    Z = t+4096/t
    eq(rc[0,2], Z*(4097-Z)/2097664)
    sw, sc = rw.copy(), rc.copy()
    sw[1,0] += pp+64*hh+d4; sw[3,2] += qq+d5
    sc[1,0] += pp; sc[3,2] += qq; sc[2,1] += hh; sc[3,0] -= 2*hh
    inside = poly.eval(vv) <= 0
    if inside:
        assert d4 > Q(1,50) and d5 > Q(1,204800) and rc[0,2] > Q(1,7)
        assert all(z >= 0 for z in list(sw)+list(sc)+[pp, qq, hh, d4, d5])
    for name, V, W, C in transitions:
        Y = V*S.diag(*x)*V.H
        X = Gi*Y*Gi
        Ysm1 = V*S.diag(*(m[i]/x[i] for i in range(4)))*V.H
        LX = lindblad(X, Jw, 8)+lindblad(X, Jc, 4096)
        # T*energy/g: ss'/4 divided by g is 1/2. Normalized T powers cancel.
        energy = simp(S.trace(Ysm1*G*LX*G)/2)
        rho_mass = V*S.diag(*m)*V.H
        # T*relative entropy/log(2); both mass-log terms cancel exactly.
        entropy = simp(S.trace(S.diag(*m)*log2m)-S.trace(rho_mass*log2m))
        physical = simp(energy-fc*entropy/12)
        directed = fw*(1+Q(1,4096))+fc*Q(9,4096)
        directed += sum(costs[0][i,j]*W[i,j]+costs[1][i,j]*C[i,j]
                        for i in range(4) for j in range(4))
        dual = sum(sw[i,j]*W[i,j]+sc[i,j]*C[i,j]
                   for i in range(4) for j in range(4))
        dual += pp*(1-W[1,0]-C[1,0])+qq*(1-W[3,2]-C[3,2])
        dual += hh*(64-64*W[1,0]-C[2,1]+2*C[3,0])
        dual += d4*(1-W[1,0])+d5*(1-W[3,2])
        eq(physical, directed); eq(physical, dual)
        if inside:
            assert physical >= (1-W[1,0])/50+(1-W[3,2])/204800+C[0,2]/7
        if name == 'complex_cold_rotation':
            eq(physical/mass, Z*(4097-Z)/4097**2*Q(16,25)**2)
            eq(entropy/mass/12, Q(4095,4097)*Q(16,25))
        cases.append(dict(a=str(a), frame=name, inside=bool(inside),
                          physical_T_deficit_over_g=str(physical)))

print(json.dumps(dict(status='PASS', arithmetic='SymPy exact rational complex matrices',
                     author_code_imported=False, physical_cases=len(cases),
                     frames_per_anchor=len(frames), signed_CAR=True,
                     direct_Lindblad_entropy_and_dual_agree=True,
                     thermal_roots_symbolic=True, critical_root_Sturm=True,
                     root_bracket_64_bisections=[str(lo),str(hi)],
                     continuum_proof='proof.txt and independent-review.txt; cases are supporting checks',
                     cases=cases),indent=2))
