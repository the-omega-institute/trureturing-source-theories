"""Independent exact checks; run with python3 -B in this assigned directory."""
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

import sympy as S


I2, I8 = S.eye(2), S.eye(8)
e = S.Matrix([[0, 1], [0, 0]])
Z = S.diag(1, -1)
X = e + e.H
vertices = [tuple((v >> (2-j)) & 1 for j in range(3)) for v in range(8)]
even = [v for v, bits in enumerate(vertices) if sum(bits) % 2 == 0]
odd = [v for v in range(8) if v not in even]
pairs = list(combinations(range(3), 2))


def tensor(factors):
    return S.kronecker_product(*factors)


def on_site(op, j):
    return tensor([op if k == j else I2 for k in range(3)])


def jumps(signs):
    negative = {pair for pair, sign in zip(pairs, signs) if sign == -1}
    return [tensor([e if k == j else Z if k < j and (k, j) in negative else I2
                    for k in range(3)]) for j in range(3)]


def generator(A, js, temperatures):
    result = S.zeros(8)
    for J, (a, b) in zip(js, temperatures):
        N, Q = J.H*J, J*J.H
        result += a*(N*A+A*N-2*J.H*A*J) + b*(Q*A+A*Q-2*J*A*J.H)
    return result


def cost(u, v, t, p):
    gamma = S.Rational(p*p, 2*(p-1))/(1+t**p)
    return gamma*(t*u-v)*((t*u)**(p-1)-v**(p-1))


def spectral_energy(frame, roots, js, ts, p):
    result = 0
    for J, t in zip(js, ts):
        entries = frame.H*J*frame
        result += sum(cost(roots[i], roots[k], t, p)*S.expand_complex(entries[i, k]*S.conjugate(entries[i, k]))
                      for i in range(8) for k in range(8))
    return S.simplify(result)


def direct_energy(M, js, ts, p):
    # Sandwich actual K_J using G J G^-1=t^-1/2 J; no spectral cells here.
    result = 0
    for J, t in zip(js, ts):
        a, b = 1/(1+t**p), t**p/(1+t**p)
        N, Q = J.H*J, J*J.H
        sandwiched_L = a*(N*M+M*N)+b*(Q*M+M*Q)-2*a*t*J.H*M*J-2*a*t**(p-1)*J*M*J.H
        result += S.Rational(p*p, 4*(p-1))*S.trace(M**(p-1)*sandwiched_L)
    return S.simplify(result)


def rotation(a, b, c, s, phase=1):
    R = S.eye(4)
    R[a, a] = R[b, b] = c
    R[a, b], R[b, a] = -s*S.conjugate(phase), s*phase
    assert R.H*R == S.eye(4)
    return R


def embed(U, rows):
    A = S.zeros(8, 4)
    for i, row in enumerate(rows):
        A[row, :] = U[i, :]
    return A


def birkhoff(P):
    rem, terms = S.MutableDenseMatrix(P), []
    while rem != S.zeros(4):
        pi = next(pi for pi in permutations(range(4)) if all(rem[i, pi[i]] > 0 for i in range(4)))
        weight = min(rem[i, pi[i]] for i in range(4))
        terms.append((weight, pi))
        for i in range(4):
            rem[i, pi[i]] -= weight
    assert sum(weight for weight, _ in terms) == 1
    return terms


out = {"python": sys.version.split()[0], "sympy": S.__version__, "checks": {}}
checks = out["checks"]

# Actual generator, all signs: every matrix-unit difference is invariant.
temperatures = [(S.Rational(1, 3), S.Rational(2, 3)),
                (S.Rational(2, 5), S.Rational(3, 5)),
                (S.Rational(3, 7), S.Rational(4, 7))]
for signs in product((-1, 1), repeat=3):
    js = jumps(signs)
    for x, y in product(range(8), repeat=2):
        A = S.zeros(8)
        A[x, y] = 1
        L = generator(A, js, temperatures)
        assert all(L[u, v] == 0 for u, v in product(range(8), repeat=2) if u ^ v != x ^ y)
checks["all_eight_signs_all_64_units_preserve_xor_difference"] = True

js = jumps((-1, -1, -1))
gs = [g for J in js for g in (J+J.H, S.I*(J.H-J))]
B = gs[0]*gs[2]*gs[4]  # C=B K
for a, b in product(range(6), repeat=2):
    assert gs[a]*gs[b]+gs[b]*gs[a] == (2*I8 if a == b else S.zeros(8))
assert B*B.conjugate() == -I8
for J in js:
    assert B*J.conjugate()*B.H == J.H
checks["CAR_and_particle_hole_orientations"] = True

U4 = rotation(0, 1, S.Rational(3, 5), S.Rational(4, 5), S.I)*rotation(1, 2, S.Rational(5, 13), S.Rational(12, 13))
V4 = rotation(0, 3, S.Rational(3, 5), S.Rational(4, 5))*rotation(1, 2, S.Rational(5, 13), S.Rational(12, 13), S.I)*S.diag(1, S.I, -1, -S.I)
U, V = embed(U4, even), embed(V4, odd)
frame = U.row_join(V)
assert frame.H*frame == I8
roots = list(map(S.Integer, (1, 2, 3, 4, 2, 3, 5, 7)))
M = frame*S.diag(*roots)*frame.H
P = (V.H*B*U.conjugate()).applyfunc(lambda z: S.simplify(z*S.conjugate(z))).T
assert all(sum(P[i, k] for k in range(4)) == 1 for i in range(4))
assert all(sum(P[i, k] for i in range(4)) == 1 for k in range(4))
for i, k in product(range(4), repeat=2):
    w = sum(S.simplify((V[:, k].H*A*U[:, i])[0]*S.conjugate((V[:, k].H*A*U[:, i])[0]))
            for J in js for A in (J, J.H))
    assert S.simplify(w+P[i, k]-1) == 0
terms = birkhoff(P)
checks["complex_frame_transition_identity_and_birkhoff"] = {"terms": len(terms), "P": str(P)}

energies = {}
for p in (2, 3):
    unequal_ts = [S.Integer(2), S.Rational(3, 2), S.Rational(4, 3)]
    assert direct_energy(M, js, unequal_ts, p) == spectral_energy(frame, roots, js, unequal_ts, p)
    gibbs_roots = [S.prod(t**bit for t, bit in zip(unequal_ts, bits)) for bits in vertices]
    assert direct_energy(S.diag(*gibbs_roots), js, unequal_ts, p) == 0
    for t in (S.Integer(1), S.Rational(3, 2)):
        Ec = spectral_energy(frame, roots, js, [t]*3, p)
        ph_frame = B*frame.conjugate()
        Eph = spectral_energy(ph_frame, roots, js, [t]*3, p)
        average = S.simplify((Ec+Eph)/2)
        via_identity = sum((1-P[i, k])*(cost(roots[i], roots[4+k], t, p)+cost(roots[4+k], roots[i], t, p))/2
                           for i, k in product(range(4), repeat=2))
        assert S.simplify(average-via_identity) == 0
        via_diagonal = 0
        for weight, pi in terms:
            dr = [S.Integer(0)]*8
            for i, vertex in enumerate(even):
                dr[vertex], dr[vertex ^ 7] = roots[i], roots[4+pi[i]]
            dM = S.diag(*dr)
            dMc = B*dM*B.H
            via_diagonal += weight*(direct_energy(dM, js, [t]*3, p)+direct_energy(dMc, js, [t]*3, p))/2
        assert S.simplify(average-via_diagonal) == 0
        if t == 1:
            assert Ec == Eph == average
        energies[f"p={p},root_odds={t}"] = str(average)
    Mp = M**p
    Mcp = B*Mp.conjugate()*B.H
    for j in range(3):
        Nj = js[j].H*js[j]
        assert S.simplify(S.trace(Nj*(Mp+Mcp))-S.trace(Mp)) == 0
checks["direct_generator_equals_target_first_cells_p2_p3_unequal_caps"] = True
checks["zero_cap_individual_and_equal_cap_paired_diagonal_interpolation"] = energies
checks["paired_occupation_each_one_half_entropy_orientation"] = True

# A genuinely C-invariant coherent input: matched parity spectra.
Mc = U*S.diag(1, 2, 3, 4)*U.H
Mc += B*Mc.conjugate()*B.H
assert B*Mc.conjugate()*B.H == Mc
dr = [0]*8
for i, vertex in enumerate(even):
    dr[vertex] = dr[vertex ^ 7] = i+1
assert direct_energy(Mc, js, [S.Rational(3, 2)]*3, 3) == direct_energy(S.diag(*dr), js, [S.Rational(3, 2)]*3, 3)
checks["equal_positive_cap_C_invariant_individual_interpolation"] = True

# Independent exact four-point norm polynomial and attained witnesses.
s, c, w = S.symbols('s c w', real=True)
norm4 = ((1+3*s*c)**4+3*(1-s*c)**4)/4
norm2fourth = (1+3*c*c)**2
gap = S.expand(norm4-norm2fourth)
assert S.expand(gap-3*c*c*((6*s*s-2)+8*s**3*c+(7*s**4-3)*c*c)) == 0
alpha = (4*S.sqrt(3)-3)/13
sstar = S.sqrt(alpha)
cstar = 4*sstar**3/(3-7*alpha**2)
assert S.simplify(gap.subs({s:sstar, c:cstar})) == 0
assert 0 < alpha < S.Rational(1, 3)
assert 0 < cstar < 1
assert S.simplify(gap.subs({s:1/S.sqrt(3), c:S.sqrt(3)/5})) == S.Rational(12, 125)
assert S.simplify(norm4.subs({s:1/S.sqrt(3), c:S.sqrt(3)/5})) == S.Rational(1216, 625)
assert S.simplify(norm2fourth.subs(c,S.sqrt(3)/5)) == S.Rational(1156, 625)
# For fixed cstar>0, derivative of norm4 is 36 s c^2+72 s^2 c^3+84 s^3 c^4>0.
assert S.expand(S.diff(norm4,s)-(36*s*c*c+72*s*s*c**3+84*s**3*c**4)) == 0
t4 = S.log((4*S.sqrt(3)+3)/3)/4
tcar = S.log(3)/4
checks["four_point_sharp_time_and_positive_witness"] = {
    "alpha=e^-4t4": str(alpha), "cstar": str(cstar),
    "cstar_decimal": str(S.N(cstar, 18)),
    "t4": str(t4), "t4_decimal": str(S.N(t4,18)),
    "tCAR": str(tcar), "tCAR_decimal": str(S.N(tcar,18)),
    "gap_at_CAR_time_for_c=sqrt(3)/5": "12/125",
    "norm4_fourth": "1216/625", "norm2_fourth": "1156/625"}

commuting = jumps((1, 1, 1))
A = on_site(X,0)*on_site(X,1)
C = on_site(X,0)*on_site(X,2)
H = on_site(X,1)*on_site(X,2)
Q = (I8+A)*(I8+C)/4
assert Q*Q == Q and S.trace(Q) == 2
M2 = I8+2*Q
assert direct_energy(M2, commuting, [S.Integer(1)]*3, 2)/24 == S.Rational(1,2)
assert generator(A, commuting, [(S.Rational(1,2),)*2]*3) == 2*A
assert generator(C, commuting, [(S.Rational(1,2),)*2]*3) == 2*C
assert generator(H, commuting, [(S.Rational(1,2),)*2]*3) == 2*H
checks["physical_commuting_subalgebra_degree2_and_energy_witness"] = {
    "rank_P": 2, "E2": "1/2", "relative_entropy": "log(3)/2", "E2_over_entropy": "1/log(3)"}

source = Path('/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/next-wu-cubic-unequal-separated-quartic-window-20261203/source-v1.html')
assert sha256(source.read_bytes()).hexdigest() == 'c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892'
theory = Path('../conditional-energy-audit/theory-fixed.txt')
assert sha256(theory.read_bytes()).hexdigest() == '72e651cbd94c568c26ab726dfe95e4b65b4ba6aa1389b621951bc40a63dc637c'
checks['source_v1_and_fixed_theory_continuation_hashes'] = True
out['input_sha256'] = {str(p): sha256(p.read_bytes()).hexdigest() for p in [
    Path('../antipodal-occupation')/name for name in ['proof.txt', 'three-mode-car.txt', 'three-mode-sign-switching.txt', 'time-transfer.txt', 'three-mode-car-replay.py']
]}
out['status'] = 'PASS'
print(json.dumps(out, indent=2, ensure_ascii=False))
