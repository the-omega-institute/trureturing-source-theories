"""Exact complex matrix check of the saturated CAR transition tables."""
import sympy as s


def circle(t):
    t = s.Rational(t)
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def check(warm_angle, cold_angle, phase):
    A, B = circle(warm_angle)
    a, b = circle(cold_angle)
    h, k = circle(phase)
    eta = h+s.I*k
    v = s.Matrix([a, eta*b])
    w = s.Matrix([b, -eta*a])
    phi = h-s.I*k
    empty, occupied = s.Matrix([1,0]), s.Matrix([0,1])
    product = s.kronecker_product
    frame = s.Matrix.hstack(product(occupied,v), product(empty,v),
                           A*product(occupied,w)+phi*B*product(empty,w),
                           -s.conjugate(phi)*B*product(occupied,w)+A*product(empty,w))
    inner = (frame.adjoint()*frame).applyfunc(s.expand)
    assert inner == s.eye(4)
    e = s.Matrix([[0,1],[0,0]])
    W, C = tuple(
        (frame.adjoint()*J*frame).applyfunc(lambda z: s.expand(z*s.conjugate(z)))
        for J in (product(e,s.eye(2)), product(s.diag(1,-1),e))
    )
    p, q = B*B, a*a
    d, z = q*(1-q),p*(1-p)
    expected_w = s.Matrix([[0,0,0,0],[1,0,0,0],[0,0,z,p*p],[0,0,(1-p)**2,z]])
    expected_c = s.Matrix([
        [d,0,(1-p)*q*q,p*q*q],
        [0,d,p*q*q,(1-p)*q*q],
        [(1-p)*(1-q)**2,p*(1-q)**2,d*(1-2*p)**2,4*d*z],
        [p*(1-q)**2,(1-p)*(1-q)**2,4*d*z,d*(1-2*p)**2],
    ])
    assert W == expected_w and C == expected_c


for index in range(9):
    check(s.Rational(index,7), s.Rational(8-index,5), s.Rational(index+1,5))
print('PASS: both transition tables in nine exact complex physical frames.')
