"""Exact one-slot checks for the fixed-phase parity comparison."""
import sympy as s

i = s.I
z = (9999 + 200*i) / s.Integer(10001)
omega = (-1 + i*s.sqrt(3))/2
zbar = s.conjugate(z)
phase = -z**3
Pi = s.diag(-1,-1,1)
D = s.diag(z,zbar,1)
vp = s.Matrix([1,1,1])/s.sqrt(3)
vm = s.Matrix([1,1,-1])/s.sqrt(3)
w = s.Matrix([1,-1,0])/s.sqrt(2)
B = s.Matrix([[2,phase,1],[s.conjugate(phase),2,1],[1,1,2]])/6
folded = s.simplify(D.conjugate().T*B*D)
u = D.conjugate().T*vp
assert s.simplify((u.conjugate().T*Pi*u)[0]) == -s.Rational(1,3)
assert D*Pi == Pi*D

vectors = []
values = []
for j in range(3):
    t = s.expand(-z * omega**j)
    tbar = s.conjugate(t)
    vector = s.Matrix([t,tbar,1])/s.sqrt(3)
    eigenvalue = s.simplify((2+t+tbar)/6)
    assert all(s.simplify(x)==0 for x in B*vector-eigenvalue*vector)
    vectors.append(vector)
    values.append(eigenvalue)

matrix = s.Matrix.hstack(*vectors)
assert s.simplify(matrix.conjugate().T*matrix) == s.eye(3)
assert s.simplify(folded*vm-values[0]*vm).is_zero_matrix
assert s.simplify(sum(values)) == 1
assert s.simplify(s.trace(B**2)) == s.Rational(1,2)
assert values[0] == s.Rational(2,30003)
# With the split common eigenvalues the w projection does not commute
# with the exact alternative, so it must be charged in the retained cutoff.
W = w*w.conjugate().T
assert not s.simplify(folded*W-W*folded).is_zero_matrix

for root in (-omega,-omega**2):
    v = s.Matrix([root,s.conjugate(root),1])/s.sqrt(3)
    weight = s.simplify(s.Abs((vp.conjugate().T*v)[0])**2)
    assert weight == s.Rational(4,9)
    a,b=s.Rational(2,3),s.Rational(1,6)
    assert a*weight/(a*weight+b*(1-weight)) == s.Rational(16,21)
print("PASS: exact rare and split common eigenspaces, parity rotation, noncommuting W, tilted means")
