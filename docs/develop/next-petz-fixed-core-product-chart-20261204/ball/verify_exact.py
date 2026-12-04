"""Check the added physical-ball identities with exact symbolic arithmetic."""
import sympy as S

b, u, eta, x, z, s, t = S.symbols("b u eta x z s t", real=True)
g0, g1, g2, g3 = S.symbols("g0 g1 g2 g3", real=True)
a = 1 - b
h0 = 1 - eta**2
d0 = a + u + b*h0*u**2
d1 = b + u + a*h0*u**2
j = x*(s-S.I*t)/2


def verify(expression):
    numerator = S.together(expression).as_numer_denom()[0]
    reduced = S.rem(S.Poly(numerator, x), S.Poly(x**2-a*b, x)).as_expr()
    assert S.simplify(reduced) == 0


I = S.eye(2)
X = S.Matrix([[0, 1], [1, 0]])
Q = S.diag(a, b)
P = Q + eta*x*X
K = S.Matrix([
    [(a+b*h0*u)/d0, eta*x/d0],
    [eta*x/d1, (b+a*h0*u)/d1],
])
populated = S.Matrix([[a*z/2,j],[S.conjugate(j),-b*z/2]])
G = S.Matrix([[g0, g1 + S.I*g2], [g1 - S.I*g2, g3]])
H = G + S.Matrix([[0, j], [S.conjugate(j), 0]]) + z*P/2
R = (I-u*K)*H-populated*K
verify(d0*R[0,0]-(a+b*u)*H[0,0]+eta*x*u*H[1,0]+populated[0,0]*(a+b*h0*u)+j*eta*x*d0/d1)
top = eta**2*u*(b*u+a*d0/d1)/(1+u)
bottom = eta**2*u*(a*u+b*d1/d0)/(1+u)
verify(d0*R[0,1]-(a+b*u)*G[0,1]+eta*x*u*G[1,1]-j*top)
verify(d1*R[1,0]-(b+a*u)*G[1,0]+eta*x*u*G[0,0]-z*b*eta*x-S.conjugate(j)*bottom)
v = S.symbols("v", real=True)
f = 28-18*v
assert [S.integrate(item,(v,1,2)) for item in (f,v*f,f*f)] == [1,0,28]
M = Q + 2*populated
verify(M.det()-a*b*(1-z*z-s*s-t*t))
assert S.simplify(S.trace(M)-1-(a-b)*z)==0
for entry in (M+M.subs({z:-z,s:-s,t:-t}, simultaneous=True))/2-Q:
    verify(entry)
print("PASS: three residual rows, f moments, actual determinant, trace and marginal")
