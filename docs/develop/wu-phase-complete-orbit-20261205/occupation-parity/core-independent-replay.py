"""Independent exact algebra for the occupation-pair audit. Python 3 + SymPy.
All reads are local; writes are confined to this file's directory.
The proof in audit.txt supplies the real-exponent continuum arguments.
"""
from itertools import product, combinations, permutations
from fractions import Fraction
from pathlib import Path
import json
import sympy as s

Q = s.Rational
I2 = s.eye(2)
e = s.Matrix([[0, 1], [0, 0]])
z = s.diag(1, -1)

def kron(items):
    out = s.ones(1, 1)
    for item in items:
        out = s.kronecker_product(out, item)
    return out

def jumps(n, signs, backward=False):
    return [kron([e if k == j else z if
            ((k > j) if backward else (k < j)) and signs[min(j,k),max(j,k)] < 0
            else I2 for k in range(n)]) for j in range(n)]

def cell(t, x, y, p=3):
    return Q(p*p, 2*(p-1)) / (1+t**p) * (t*x-y)*((t*x)**(p-1)-y**(p-1))

def energy(M, J, t, p=3):
    gamma = Q(p*p, 2*(p-1)) / (1+t**p)
    return s.expand(gamma * (s.trace(M**p * (t**p * J*J.H + J.H*J))
          - t**(p-1)*s.trace(M**(p-1)*J*M*J.H)
          - t*s.trace(M*J*M**(p-1)*J.H)))

def diag_energy(roots, J, t, p=3):
    return sum(cell(t, roots[x], roots[y], p)*abs(J[x,y])**2
               for x in range(len(roots)) for y in range(len(roots)) if J[x,y])

result = {}
# The ratio at the reference has the removable limit 1 for EVERY real p.
# Taylor in z,y avoids introducing a spurious integrality assumption on p.
a, h, th = s.symbols('a h th', positive=True)
b = 1-a
# energy = (1/[2 th(1-th)(1+odds)])(z^th-y^th)(z^(1-th)-y^(1-th))
# z=odds*(a+h), y=b-h, odds=b/a. Its h^2 coefficient:
zz, yy, bb = s.symbols('zz yy bb', positive=True)
product_function = (zz**th-yy**th)*(zz**(1-th)-yy**(1-th))
directional_second = (s.diff(product_function,zz,2)*(bb/a)**2
                       -2*s.diff(product_function,zz,yy)*(bb/a)
                       +s.diff(product_function,yy,2))
energy_second_coefficient = s.simplify(
    (a/(2*th*(1-th))) * directional_second.subs({zz:bb, yy:bb}) / 2)
energy_second_coefficient = s.simplify(energy_second_coefficient.subs(bb,1-a))
assert s.simplify(energy_second_coefficient - 1/(2*a*b)) == 0
result['binary_reference_ratio_limit'] = 1

# Exact independent random swaps, all 8 three-mode sign patterns, both gauges,
# every v of weight >=2, and both p=2 and p=3. Includes zero/tied roots.
count = 0
field_count = 0
for bits in product((-1,1), repeat=3):
    signs = dict(zip(combinations(range(3),2), bits))
    for backward in (False, True):
        js = jumps(3, signs, backward)
        for v in (3,5,6,7):
            pairs = [(x,x^v) for x in range(8) if x < (x^v)]
            U = s.zeros(8)
            roots = []
            probs = []
            for k,(x,y) in enumerate(pairs):
                c,d = (Q(3,5),Q(4,5)) if k%2 == 0 else (Q(5,13),Q(12,13))
                phase = s.I if k%2 == 0 else -s.I
                U[x,2*k],U[x,2*k+1] = c,phase*d
                U[y,2*k],U[y,2*k+1] = phase*d,c
                roots.extend([(0,1,2,3)[k], (1,1,3,4)[k]])
                probs.append(c*c)
            assert (U.H*U).applyfunc(s.simplify) == s.eye(8)
            assignments = []
            for choice in product((0,1), repeat=4):
                pr = s.prod(probs[k] if bit == 0 else 1-probs[k] for k,bit in enumerate(choice))
                rr = [0]*8
                for k,((x,y),bit) in enumerate(zip(pairs,choice)):
                    rr[x],rr[y] = roots[2*k+bit],roots[2*k+1-bit]
                assignments.append((pr,rr))
            assert sum(pr for pr,_ in assignments) == 1
            M = U*s.diag(*roots)*U.H
            for p in (2,3):
                R = M**p
                for x in range(8):
                    assert s.simplify(R[x,x]-sum(pr*rr[x]**p for pr,rr in assignments)) == 0
                    field_count += 1
                for j,J in enumerate(js):
                    # Matrix bit order is big endian; bit v uses the same order.
                    if v & (1 << (2-j)):
                        t = (Q(1),Q(3,2),Q(2))[j]
                        expected = sum(pr*diag_energy(rr,J,t,p) for pr,rr in assignments)
                        assert s.simplify(energy(M,J,t,p)-expected) == 0
                        count += 1
result['exact_active_interpolations'] = count
result['exact_expected_diagonal_power_entries'] = field_count

# Fixture: direct eight-dimensional physical matrices, no aggregate score input.
signs = {pair:1 for pair in combinations(range(3),2)}
js = jumps(3,signs)
even = [x for x in range(8) if bin(x).count('1') % 2 == 0]
odd = [x for x in range(8) if x not in even]
P = s.zeros(8)
for block in (even,odd):
    for x in block:
        for y in block:P[x,y] = Q(1,4)
assert P*P == P and s.trace(P) == 2
M = s.eye(8)+P
R = M**3
assert R == s.eye(8)+7*P and s.trace(R) == 22
assert M.det() == 4 and M == M.H
for J in js:
    assert s.trace(P*J*P*J.H) == Q(1,2)
    assert s.trace(P*J*J.H) == s.trace(P*J.H*J) == 1
fixture = []
for t in (Q(1),Q(101,100)):
    field = Q(9,4)*(t*t-1)/(t*t+t+1)
    coherent = sum(energy(M,J,t)+field*s.trace(R*J.H*J) for J in js)
    diagonal = {}
    for pair in combinations(range(8),2):
        roots = [2 if x in pair else 1 for x in range(8)]
        diagonal[pair] = sum(diag_energy(roots,J,t)+field*sum(roots[x]**3*(J.H*J)[x,x] for x in range(8)) for J in js)
    gap = s.factor((min(diagonal.values())-coherent)/22)
    expected = Q(27,176) if t == 1 else Q(1166951475,8128788668)
    assert gap == expected and gap > 0
    fixture.append({'root_odds':str(t),'gap':str(gap),'minimizers':[list(x) for x,val in diagonal.items() if val == min(diagonal.values())]})
result['commuting_fixture'] = fixture

# Six CAR Majoranas and antiunitary C=(c1 c3 c5)K.
js = jumps(3,{pair:-1 for pair in combinations(range(3),2)})
cs = [c for J in js for c in (J+J.H,s.I*(J.H-J))]
for i in range(6):
    for j in range(6):
        assert cs[i]*cs[j]+cs[j]*cs[i] == (2*s.eye(8) if i == j else s.zeros(8))
B = cs[0]*cs[2]*cs[4]
assert B*B.conjugate() == -s.eye(8)
for c in cs:assert B*c.conjugate() == c*B
Bc = B.extract(odd,even)
Ms = [c.extract(odd,even) for c in cs]
As = [Bc.H*m for m in Ms]
assert all(A.T == -A for A in As)
assert s.Matrix(6,6,lambda i,j:s.trace(As[i].H*As[j])) == 4*s.eye(6)
# All 256 coefficients of the arbitrary-complex-spinor Fierz identity.
# sum_a (M_a u)(M_a u)^* = 2(||u||^2 I - (B conj(u))(B conj(u))^*)
fierz_count = 0
for k,l,i,j in product(range(4),repeat=4):
    lhs = sum(m[k,i]*s.conjugate(m[l,j]) for m in Ms)
    rhs = 2*(int(i == j and k == l)-Bc[k,j]*s.conjugate(Bc[l,i]))
    assert s.simplify(lhs-rhs) == 0
    fierz_count += 1
result['CAR_Fierz_coefficients'] = fierz_count
result['CAR_complement_matrix'] = str(Bc)
result['CAR_antisymmetric_basis'] = [str(A) for A in As]

# One complex rational frame on each chirality: compare exact Majorana energy
# to the Birkhoff formula and a concrete optimal diagonal assignment.
F = Q(1,2)*s.Matrix([[1,1,1,1],[1,s.I,-1,-s.I],[1,-1,1,-1],[1,-s.I,-1,s.I]])
rot = s.diag(1,1,1,1)
rot[0,0],rot[0,1],rot[1,0],rot[1,1] = Q(3,5),4*s.I/5,4*s.I/5,Q(3,5)
UE = F
UO = (rot*F.conjugate()).applyfunc(s.expand)
U = s.zeros(8)
for i,x in enumerate(even):
    for j in range(4):U[x,j] = UE[i,j]
for i,x in enumerate(odd):
    for j in range(4):U[x,j+4] = UO[i,j]
assert (U.H*U).applyfunc(s.simplify) == s.eye(8)
roots_e = [Q(4),Q(3),Q(1),Q(0)]
roots_o = [Q(5),Q(2),Q(2),Q(1)]
W = s.Matrix(4,4,lambda i,j:abs((Bc*UE[:,i].conjugate()).H.dot(UO[:,j]))**2)
assert all(sum(W[i,j] for i in range(4)) == 1 for j in range(4))
assert all(sum(W[i,j] for j in range(4)) == 1 for i in range(4))
for p in (2,3):
    roots = roots_e+roots_o
    M = U*s.diag(*roots)*U.H
    T = sum(r**p for r in roots)
    H = s.Matrix(4,4,lambda i,j:roots_e[i]**(p-1)*roots_o[j]+roots_e[i]*roots_o[j]**(p-1))
    coefficient = Q(p*p,4*(p-1))
    reduced = coefficient*(3*T-sum(H)+sum(H[i,j]*W[i,j] for i,j in product(range(4),repeat=2)))
    direct = sum(energy(M,J,1,p) for J in js)
    assert s.simplify(direct-reduced) == 0
    optimum = min(sum(H[i,pi[i]] for i in range(4)) for pi in permutations(range(4)))
    assert optimum == sum(H[i,3-i] for i in range(4))
    optimal_roots = [0]*8
    for i,x in enumerate(even):
        optimal_roots[x] = roots_e[i]
        optimal_roots[x^7] = roots_o[3-i]
    diagonal = sum(diag_energy(optimal_roots,J,1,p) for J in js)
    assert diagonal == coefficient*(3*T-sum(H)+optimum)
    assert direct >= diagonal
result['CAR_complex_frame_reductions'] = 2

# Exact local tensor/convexity arguments in audit.txt handle arbitrary dimension,
# beta, real p and singular/tied states; these checks replay their finite algebra.
print(json.dumps(result,indent=2))
Path(__file__).with_name('independent-results.json').write_text(json.dumps(result,indent=2)+'\n')
