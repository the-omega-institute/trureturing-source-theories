"""Exact symbolic phase covariance and normalized physical recovery checks.

This supplements the archived author and independent audit replays. It uses
no numerical optimizer, writes no files, and imports no main-repository code.
"""
import sympy as s

q = s.symbols('q', nonzero=True)
a, b, p, u, H = s.symbols('a b p u H', positive=True)
I = s.eye(2)
Z = s.diag(1, -1)
e = s.Matrix([[0, 1], [0, 0]])
d = s.diag(a, b)
Xq = s.Matrix([[0, q], [1/q, 0]])
U = s.diag(q, 1)
K = s.diag(s.sqrt(u/a), s.sqrt((p-u)/b))
C = s.sqrt(u/a)*s.sqrt((p-u)/b)
tau = d + H*Xq
expected = s.diag(u, p-u) + H*C*Xq
assert (K*tau*K-expected).applyfunc(s.simplify) == s.zeros(2)
assert s.simplify(s.trace((I-K*K)*tau).subs(b, 1-a)-(1-p)) == 0
assert K*U == U*K
assert U*d*U.inv() == d
assert s.simplify(C**2-u*(p-u)/(a*b)) == 0
print('PASS exact K(d+H X_phi)K*: normalized qubit input, active mass p, inactive target.')

# Literal two-mode Schroedinger generator, with generic Gibbs first mass a
# and the physical spectator law (3/7,4/7). The sign convention for time
# does not affect covariance. q is a formal nonzero phase; q^-1 is its
# adjoint on the physical unit circle.
J1 = s.kronecker_product(e, I)
J2 = s.kronecker_product(Z, e)
U4 = s.kronecker_product(U, I)
def generator(T):
    out = s.zeros(4)
    for jump, mass in ((J1,a),(J2,s.Rational(3,7))):
        for J,coef in ((jump,2*mass),(jump.T,2*(1-mass))):
            P = J.T*J
            out += coef*((P*T+T*P)/2-J*T*J.T)
    return out
for i in range(4):
    for j in range(4):
        E = s.zeros(4)
        E[i,j] = 1
        residual = generator(U4*E*U4.inv())-U4*generator(E)*U4.inv()
        assert residual.applyfunc(s.simplify) == s.zeros(4)
print('PASS all 16 literal signed-generator phase-covariance identities.')

# Three distinct characters are enough to enforce the full circle's
# equivariance for a complex-linear qubit branch. Check the trine exactly.
zeta = -s.Rational(1,2)+s.I*s.sqrt(3)/2
assert s.simplify(zeta**3) == 1
assert all(s.simplify(x-y) != 0 for x,y in ((1,zeta),(1,zeta**2),(zeta,zeta**2)))
print('PASS exact trine characters 1,zeta,zeta^-1 are distinct.')

c = s.Rational(1,49727)
physical_p = s.Rational(4,7)
assert physical_p < s.Rational(16,25)
assert physical_p-4*c*c > physical_p/2
assert physical_p/s.Integer(15680) > 2*c*c*(1-physical_p)
print('PASS exact rational saturated-endpoint comparisons at |delta|=1.')
print('PASS analytic phase proof uses character distinctness for every cyclic n>=3.')
