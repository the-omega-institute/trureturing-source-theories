"""Exact replay of the physical dual transport and statistical separation."""
import sympy as s

a = s.symbols("a", positive=True)
b = 1 - a
p0, p1 = s.Rational(3, 7), s.Rational(4, 7)
I = s.eye(2)
Z = s.diag(1, -1)
X = s.Matrix([[0, 1], [1, 0]])
e = s.Matrix([[0, 1], [0, 0]])
J1 = s.kronecker_product(e, I)
J2 = s.kronecker_product(Z, e)
Dhalf = s.kronecker_product(s.diag(s.sqrt(a), s.sqrt(b)),
                            s.diag(s.sqrt(p0), s.sqrt(p1)))


def term(jump, observable, adjoint):
    projection = jump.H * jump
    gain = jump * observable * jump.H if adjoint else jump.H * observable * jump
    return (projection * observable + observable * projection) / 2 - gain


def generator(observable, adjoint=False):
    total = s.zeros(4)
    for jump, empty in ((J1, a), (J2, p0)):
        total += (2*empty*term(jump, observable, adjoint)
                  + 2*(1-empty)*term(jump.H, observable, adjoint))
    return total


def sandwich(observable):
    return Dhalf * observable * Dhalf


def zero(matrix):
    return all(s.simplify(entry) == 0 for entry in matrix)


for i in range(4):
    for j in range(4):
        matrix_unit = s.zeros(4)
        matrix_unit[i, j] = 1
        assert zero(generator(sandwich(matrix_unit), adjoint=True)
                    - sandwich(generator(matrix_unit)))

delta = s.symbols("delta", real=True)
z = s.Rational(1, 8)
vmax = s.sqrt(z) / 4
delta2_diagonal = s.kronecker_product(s.diag(b, -a), I)
coherence = s.kronecker_product(X, I)
dressed = s.kronecker_product(X, Z)
centered_spectator = s.kronecker_product(I, Z - (p0-p1)*I)
assert zero(generator(delta2_diagonal) - 2*delta2_diagonal)
assert zero(generator(dressed) - dressed)
assert zero(generator(dressed * centered_spectator) - 3*dressed*centered_spectator)
assert zero(coherence - dressed*centered_spectator - (p0-p1)*dressed)
output_coherence = s.sqrt(z)*((p0-p1)*dressed + z*dressed*centered_spectator)
assert output_coherence == s.kronecker_product(X, s.diag(0, vmax))
output = sandwich(s.eye(4) + delta*output_coherence + delta**2*z*delta2_diagonal)
dshift = s.diag(a + delta**2*z*a*b, b - delta**2*z*a*b)
predicted = (s.kronecker_product(dshift, s.diag(p0, p1))
             + delta*s.sqrt(a*b)*vmax*s.kronecker_product(X, s.diag(0, p1)))
assert zero(output - predicted)

mean, second = p1*vmax, p1*vmax**2
assert mean**2 == s.Rational(1, 392) and second == s.Rational(1, 224)
assert second/mean**2 == s.Rational(7, 4)
assert 0 < mean < (mean+vmax)/2 < vmax < 1
print("PASS 16 symbolic dual generator identities and exact curved-path output.")
print("PASS exact Fisher ratio and strict unequal-prior threshold window.")

v, w, k = s.symbols("v w k", real=True)
d = s.diag(a, b)
two_copy = v*s.kronecker_product(X, d) + w*s.kronecker_product(d, X)
parity_order = (0, 3, 1, 2)
odd_block = s.Matrix([[a*w, a*v], [b*v, b*w]])
assert two_copy.extract(parity_order, parity_order) == s.BlockMatrix(
    [[s.zeros(2), odd_block], [odd_block.T, s.zeros(2)]]).as_explicit()
nuclear_square = s.trace(odd_block * odd_block.T) - 2*odd_block.det()
assert s.expand(nuclear_square - (v**2 + (a-b)**2*w**2)) == 0

det_root = s.symbols("det_root", positive=True)
overlap_trace = s.trace((d+k*X+det_root*I)*(d-k*X+det_root*I))
assert s.expand(overlap_trace - (1+2*det_root-4*k**2)).subs(det_root**2, a*b-k**2).expand() == 0
print("PASS exact two-copy Helstrom and midpoint Chernoff polynomial identities.")
