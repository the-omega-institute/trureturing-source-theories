"""Symbolic checks for the arbitrary-faithful-P extension."""
import sympy as S

b, p, u, x, c, r, z, s, t = S.symbols("b p u x c r z s t", real=True)
a, q = 1-b, 1-p
D = p*q-c*c
K0 = a+u+D*u*u/a
K1 = b+u+D*u*u/b
P = S.Matrix([[p,c],[c,q]])
Q = S.diag(a,b)
K = S.Matrix([[(p+D*u/a)/K0,c/K0],[c/K1,(q+D*u/b)/K1]])
zero = lambda value: S.cancel(value) == 0
assert all(zero(entry) for entry in Q*K+u*K*P-P)
g0,g1,g2,g3=S.symbols("g0 g1 g2 g3", real=True)
H=S.Matrix([[g0,g1+S.I*g2],[g1-S.I*g2,g3]])
j=x*(s-S.I*t)/2
J=S.Matrix([[a*z/2,j],[S.conjugate(j),-b*z/2]])
R=(S.eye(2)-u*K)*H-J*K
assert zero(K0*R[0,0]-(a+u*q)*H[0,0]+c*u*H[1,0]+J[0,0]*(p+D*u/a)+j*c*K0/K1)
assert zero(K0*R[0,1]-(a+u*q)*H[0,1]+c*u*H[1,1]+J[0,0]*c+j*(q+D*u/b)*K0/K1)
assert zero(K1*R[1,0]-(b+u*p)*H[1,0]+c*u*H[0,0]+J[1,1]*c+S.conjugate(j)*(p+D*u/a)*K1/K0)
G0=((p+D*u/a)*K1/K0).subs(c,0)
assert zero(G0-p*(1+u*q/b)-p*(b-a)*(1+u*q/b)/(a+p*u))
assert zero(S.diff(G0,u,2)-2*p*p*(a-b)*(a-p)/(b*(a+p*u)**3))
v,m=S.symbols("v m", real=True)
scaled=((b/q)*(q+D*u/b)*K0/K1).subs(u,b*v/q).subs(c*c,q*(p-m))
expected=(q+m*v)*(a+(b/q)*v+(q*m/a)*(b/q)**2*v*v)/(q+v+m*v*v)
assert zero(scaled-expected)
assert zero(expected.subs(m,p)-(a+(b/q)*v+(p*q/a)*(b/q)**2*v*v)/(1+v))
print("PASS: exact Sylvester solve, three residual rows, both commuting and large-ratio moments")
