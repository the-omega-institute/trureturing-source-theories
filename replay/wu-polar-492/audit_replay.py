#!/usr/bin/env python3
"""Independent exact audit; run python3 -B audit_replay.py. No source imports."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import sympy as S

Q = S.Rational
a, v = S.symbols("a v", positive=True)
m = S.Matrix([8, 1, Q(1, 512), Q(1, 4096)])
T = sum(m)
x = S.Matrix([a, 1, a**-3, a**-4])
fc = (a**4 - 1) * (4096 - a**4) / (4095 * a**4)
fw = fc / 4
checks = []


def eq(name, lhs, rhs=0):
    entries = list(lhs - rhs) if isinstance(lhs, S.MatrixBase) else [lhs - rhs]
    assert all(S.cancel(z) == 0 for z in entries), name
    checks.append(name)


def centered(u, M, f):
    E = S.Matrix(4, 4, lambda i, j: (
        M*m[i] + m[j] - (M/u)*(m[i]/x[i])*x[j]
        - u*x[i]*(m[j]/x[j])) / (1 + M))
    G = E - S.Matrix(4, 4, lambda i, j: f*m[i])
    y = S.Matrix([G[i, i]/2 for i in range(4)])
    return E, G, y, S.Matrix(4, 4, lambda i, j: S.cancel(G[i, j]-y[i]-y[j]))


Ew, Gw, yw, Rw = centered(a, 8, fw)
Ec, Gc, yc, Rc = centered(a**4, 4096, fc)
H = v**3 + 9*v**2 + 49*v - 144
J = 73*v**3 + 72*v**2 - 1688*v - 1152
U = 1170-H
P = 73*v**3 + 657*v**2 + 7737*v - 63747
A = (9-v)**2 * (v**2+18*v+211)/4680
p = 8*(9-v)*J/2396745
h = (9-v)*H/2396745
B4 = Q(4097, 8)*(1755-H) - 8*J - 19*H
B30 = 1170-Q(9, 10)*H
d4 = (9-v)*B4/2396745
d5 = (A-p)/4096
Z0 = v**4-32*v**2+128
av = {v: a+8/a}
for name, lhs, rhs in [
    ("thermal warm gap", (a-1)*(8-a)/(7*a)-fw,
     (9-v)**2*(v**2+18*v+211)/16380),
    ("A", -Rw[1, 0], A), ("p", -Rc[1, 0], p),
    ("h", -Rc[2, 1], h), ("old cold residual", Rc[3, 0]-2*h.subs(av), (9-v)*U/2396745),
    ("new cold residual", Rc[3, 0]-Q(19, 10)*h.subs(av), (9-v)*B30/2396745),
    ("new warm reserve", A-p-19*h, d4),
    ("warm 21 sign", Rw[2, 1], (9-v)*P/2396160),
    ("cold 02", Rc[0, 2], Z0*(4097-Z0)/2097664),
    ("Z0", a**4+4096/a**4, Z0),
]:
    eq(name, lhs.subs(av), rhs.subs(av))
eq("new bracket polynomial", 8*B4, 7875819-100169*v-42849*v**2-8921*v**3)
eq("warm 32", Rw[3, 2], -A.subs(av)/4096)
eq("cold 32", Rc[3, 2], -p.subs(av)/4096)
eq("cold thermal zeros", S.Matrix([Rc[2, 0], Rc[3, 1]]), S.zeros(2, 1))
K = fw*(1+Q(1, 4096))+9*fc/4096
eq("centering constant", K+sum(yw)+sum(yc), (A*(1+Q(1, 4096))).subs(av))
eq("dual constant", p+p/4096+19*h+d4+d5, A*(1+Q(1, 4096)))
Sw, Sc = Rw.copy(), Rc.copy()
Sw[1, 0] += (p+19*h+d4).subs(av)
Sw[3, 2] += (p/4096+d5).subs(av)
Sc[1, 0] += p.subs(av)
Sc[2, 1] += h.subs(av)
Sc[3, 2] += (p/4096).subs(av)
Sc[3, 0] -= (Q(19, 10)*h).subs(av)
for i in range(4):
    for j in range(4):
        eq(f"warm residual {i}{j}", Sw[i, j], 0 if (i, j) in [(1, 0), (3, 2)] else Rw[i, j])
        expected = 0 if (i, j) in [(1, 0), (2, 1), (3, 2)] else Rc[i, j]
        if (i, j) == (3, 0):
            expected = ((9-v)*B30/2396745).subs(av)
        eq(f"cold residual {i}{j}", Sc[i, j], expected)
endpoint = Q(79, 10)
eq("warm bracket endpoint", B4.subs(v, endpoint), Q(11876891, 8000))
eq("cold bracket endpoint", B30.subs(v, endpoint), Q(19539, 10000))
margin = Q(10049677, 14749200000)
eq("uniform warm margin", d4.subs(v, endpoint), margin)
assert S.diff(H, v).subs(v, Q(28, 5)) > 0
assert S.diff(J, v).subs(v, Q(28, 5)) > 0
assert S.diff(J, v, 2).subs(v, Q(28, 5)) > 0
assert all(c < 0 for c in S.Poly(S.diff(B4, v), v).all_coeffs())
assert 128 < Z0.subs(v, endpoint) < 3969
eq("cold 02 uniform margin identity", Z0*(4097-Z0)-128*3969, (Z0-128)*(3969-Z0))
eq("Young coefficient", (1+1/Q(9, 10))*9, 19)
assert Q(96, 11) < 9
eq("polar denominator threshold", 1+3*Q(8, 9), Q(11, 3))
alo, ahi = (79-S.sqrt(3041))/20, (79+S.sqrt(3041))/20
eq("endpoint product", alo*ahi, 8)
eq("endpoint sum", alo+ahi, endpoint)

Jw, Jc = S.zeros(4), S.zeros(4)
Jw[1, 0] = Jw[3, 2] = 1
Jc[2, 0], Jc[3, 1] = -1, 1
I4 = S.eye(4)
for name, jump in [("warm", Jw), ("cold", Jc)]:
    eq(name+" CAR", jump.H*jump+jump*jump.H, I4)
eq("signed mixed CAR", Jw*Jc+Jc*Jw, S.zeros(4))
eq("signed mixed star CAR", Jw.H*Jc+Jc*Jw.H, S.zeros(4))
Cwick = S.diag(-1, 1, 1, 1)  # Reference basis 11,01,10,00.
eq("Wick gauge squared", Cwick*Cwick, I4)
eq("gauge commutes with Gibbs", Cwick*S.diag(*m), S.diag(*m)*Cwick)
wickw, wickc = Jw.copy(), Jc.copy()
wickw[1, 0], wickc[2, 0] = -1, 1
eq("warm suffix jump", Cwick*Jw*Cwick, wickw)
eq("cold suffix jump", Cwick*Jc*Cwick, wickc)
z = S.Matrix([1, S.I, 2, 1+S.I])
frame = I4-z*z.H/4  # Dense, genuinely complex exact Householder unitary.
eq("complex witness unitary", frame.H*frame, I4)


def lindblad(X):
    out = S.zeros(4)
    for jump, M in [(Jw, 8), (Jc, 4096)]:
        jj, kk = jump.H*jump, jump*jump.H
        out += (jj*X+X*jj-2*jump.H*X*jump
                + M*(kk*X+X*kk-2*jump*X*jump.H))/(1+M)
    return out


def witness(aa):
    xx = x.subs(a, aa)
    G0 = S.diag(*[S.sqrt(t) for t in xx])
    Y0 = frame*S.diag(*xx)*frame.H
    X = G0.inv()*Y0*G0.inv()
    eq("original sandwich", G0*X*G0, Y0)
    rho = frame*S.diag(*m)*frame.H/T
    energy = S.simplify(S.trace(frame*S.diag(*[m[i]/xx[i] for i in range(4)])
                              *frame.H*G0*lindblad(X)*G0)/(2*T))
    occw, occc = Jw*Jw.H, Jc*Jc.H
    D = S.diag(*m)/T
    dw = S.simplify(S.trace((rho-D)*occw))
    dc = S.simplify(S.trace((rho-D)*occc))
    entropy_charge = S.simplify(fw.subs(a, aa)*dw+fc.subs(a, aa)*dc)
    deficit = S.simplify(energy-entropy_charge)
    W = (frame.H*Jw*frame).applyfunc(lambda t: S.expand_complex(t*S.conjugate(t)))
    C = (frame.H*Jc*frame).applyfunc(lambda t: S.expand_complex(t*S.conjugate(t)))
    for mode in (W, C):
        for i in range(4):
            eq("witness balance", sum(mode[i, j]+mode[j, i] for j in range(4)), 1)
    assert all(W[i, j]+C[i, j] <= 1 for i in range(4) for j in range(4))
    polar_slack = 19-19*W[1, 0]-C[2, 1]+Q(19, 10)*C[3, 0]
    assert polar_slack >= 0
    cost = K+sum(Gw[i, j]*W[i, j]+Gc[i, j]*C[i, j] for i in range(4) for j in range(4))
    eq("original matrix objective equals directed cost", deficit, cost.subs(a, aa)/T)
    dual = sum(Sw[i, j]*W[i, j]+Sc[i, j]*C[i, j] for i in range(4) for j in range(4))
    dual += (p*(1-W[1, 0]-C[1, 0])+(p/4096)*(1-W[3, 2]-C[3, 2])
             +h*polar_slack+d4*(1-W[1, 0])+d5*(1-W[3, 2])).subs(av)
    eq("original matrix objective equals full dual", deficit, dual.subs(a, aa)/T)
    assert deficit > 0
    vv = aa+8/aa
    assert U.subs(v, vv) < 0 and vv < endpoint
    scalar_residuals = list(Sw.subs(a, aa))+list(Sc.subs(a, aa))
    assert all(S.simplify(t) >= 0 for t in scalar_residuals)
    assert d4.subs(v, vv) > 0 and d5.subs(v, vv) > 0
    return {"a": str(aa), "v": str(vv), "energy_over_g": str(energy),
            "entropy_charge_over_g": str(entropy_charge), "deficit_over_g": str(deficit),
            "old_cold_residual": str(((9-v)*U/2396745).subs(v, vv)),
            "new_cold_residual": str(((9-v)*B30/2396745).subs(v, vv)),
            "W10": str(W[1, 0]), "C21": str(C[2, 1]), "C30": str(C[3, 0]),
            "warm_occupation_change": str(dw), "cold_occupation_change": str(dc)}


witnesses = [witness(Q(6, 5)), witness(Q(20, 3))]
assert witnesses[0]["deficit_over_g"] == witnesses[1]["deficit_over_g"]
# Independent high precision evaluation with the original hyperbolic coefficient.
mp.mp.dps = 70
aa = mp.mpf(6)/5
ss = mp.log(8)/mp.log(aa)
sp = ss/(ss-1)
g = ss*sp/2
beta, bias = 12*mp.log(2), 3*mp.log(2)
alpha = ss*sp*mp.sinh(beta/(2*ss))*mp.sinh(beta/(2*sp))/(beta*mp.sinh(beta/2))
to_mp = lambda r: mp.mpf(str(S.numer(S.sympify(r))))/mp.mpf(str(S.denom(S.sympify(r))))
ww = witnesses[0]
entropy_original = bias*to_mp(ww["warm_occupation_change"])+beta*to_mp(ww["cold_occupation_change"])
raw_deficit = g*to_mp(ww["energy_over_g"])-alpha*entropy_original
assert abs(raw_deficit-g*to_mp(ww["deficit_over_g"])) < mp.mpf("1e-60")
new_warm_root = S.polys.polytools.count_roots(-8*B4, Q(79, 10), Q(7905, 1000))
assert new_warm_root == 1
# The warm reserve fails before the new cold residual does.
assert B4.subs(v, Q(7905, 1000)) < 0 < B30.subs(v, Q(7905, 1000))
print(json.dumps({
    "status": "PASS", "proof_sha256": hashlib.sha256(Path(__file__).with_name("proof.txt").read_bytes()).hexdigest(),
    "source_pin": "354387b7e9f2f994d6df26a5a2bc07b94e7ed625",
    "exact_identity_checks": len(checks), "endpoint": str(endpoint),
    "warm_bracket_endpoint": str(B4.subs(v, endpoint)),
    "cold_bracket_endpoint": str(B30.subs(v, endpoint)), "warm_uniform_margin": str(margin),
    "cold02_uniform_margin": str(Q(3969, 16388)),
    "exact_s_interval": ["log(8)/log((79+sqrt(3041))/20)", "log(8)/log((79-sqrt(3041))/20)"],
    "s_interval_decimal": [str(S.N(S.log(8)/S.log(ahi), 30)), str(S.N(S.log(8)/S.log(alo), 30))],
    "witness_frame": [[str(t) for t in frame.row(i)] for i in range(4)],
    "witnesses": witnesses,
    "original_hyperbolic_check": {"s": mp.nstr(ss, 40), "alpha": mp.nstr(alpha, 40),
                                  "entropy": mp.nstr(entropy_original, 40), "deficit": mp.nstr(raw_deficit, 40)},
    "optional_maximal_dual_v_root_polynomial": "8921*v^3+42849*v^2+100169*v-7875819",
    "optional_maximal_dual_v_root_bracket": ["79/10", "1581/200"],
}, indent=2))
