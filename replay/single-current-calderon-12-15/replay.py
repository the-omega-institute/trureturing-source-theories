"""Auxiliary exact algebra only; the analytic proofs are in the packet."""
import json
import sympy as s

R = s.symbols('R', positive=True)
S, T = s.symbols('S T', real=True)
z = s.Matrix([1, s.I, 0])
zb = s.conjugate(z)
c = s.Matrix([0, 0, 1])
u = R*z + s.I*S*c + S**2*zb/(4*R)
v = -R*z + s.I*T*c - T**2*zb/(4*R)
checks = {}

def zero(name, value):
    values = list(value) if isinstance(value, s.MatrixBase) else [value]
    assert all(s.simplify(x) == 0 for x in values), name
    checks[name] = True

zero('zeta_exact_null', u.dot(u))
zero('eta_exact_null', v.dot(v))
zero('phase_sum', u+v-s.I*(S+T)*c-(S**2-T**2)*zb/(4*R))
zero('zeta_hermitian_norm', s.conjugate(u).dot(u)-2*(R+S**2/(4*R))**2)
zero('eta_hermitian_norm', s.conjugate(v).dot(v)-2*(R+T**2/(4*R))**2)

x = s.symbols('x', real=True)
a, w, b = (s.Function(name)(x) for name in ['a', 'w', 'b'])
q = s.diff(a, x, 2)/a
zero('liouville_one_coordinate', -s.diff(a*a*s.diff(w/a, x), x)
     - a*(-s.diff(w, x, 2)+q*w))
zero('flux_one_coordinate', a*a*s.diff(w/a, x)
     - (a*s.diff(w, x)-s.diff(a, x)*w))
t = s.symbols('t', real=True)
zero('potential_derivative_one_coordinate',
     s.diff(s.diff(a+t*b, x, 2)/(a+t*b), t).subs(t, 0)
     - (s.diff(b, x, 2)-q*b)/a)

A, B = s.symbols('A B', positive=True)
qv = s.Matrix([B, -A])
constant = s.Matrix([A, B])
P = qv*qv.T/(A*A+B*B)
zero('physical_constant_gauge_orthogonality', qv.dot(constant))
zero('physical_degree_zero_projection', P*P-P)
zero('physical_constant_gauge_removed', P*constant)

print(json.dumps({
    'status': 'pass', 'sympy': s.__version__, 'checks': checks,
    'limits': 'Auxiliary identities only: no PDE existence, Gaussian incidence, '
              'infinite-rank, stability, Lean, kernel or acceptance verification.'
}, indent=2))
