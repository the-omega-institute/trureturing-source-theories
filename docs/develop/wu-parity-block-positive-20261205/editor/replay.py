"""Exact editorial replay. Run with Python 3 and SymPy; no author-code imports."""
from itertools import product
from sympy import (
    Matrix, Rational as Q, Symbol, diag, expand, eye, factor,
    kronecker_product as kron, simplify, sqrt, symbols, trace, zeros,
)

# Abstract spectral powers share the physical even/odd eigenframes.
x, y, ex, ey, c, s, v = symbols('x y ex ey c s v', real=True)
sr, dr, sb, db, gap = symbols('sr dr sb db gap', real=True)
def power_block(total, difference):
    M = zeros(4)
    for i, j, z, h in ((0, 3, x, ex), (1, 2, y, ey)):
        M[i, i], M[j, j] = (total+difference*z)/2, (total-difference*z)/2
        M[i, j] = M[j, i] = difference*h/2
    return M

Pr, Pb = power_block(sr, dr), power_block(sb, db)
rho = power_block(Q(1, 2), gap)
U = kron(eye(2), Matrix([[c, s], [s, -c]]))
Jw = Matrix([[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]])
Jc = Matrix([[0,1,0,0],[0,0,0,0],[0,0,0,-1],[0,0,0,0]])
def reduce(expr):
    expr = expand(expr).subs(ex**2, 1-x*x).subs(ey**2, 1-y*y).expand()
    result = 0
    for (i, j), coefficient in expr.as_poly(c, s).terms():
        assert i % 2 == j % 2 == 0
        result += coefficient*(1-v)**(i//2)*v**(j//2)
    return factor(result)

R, A, B = (U*M*U.T for M in (rho, Pr, Pb))
occupations, forward, reverse = [], [], []
for J in (Jw, Jc):
    occupations.append(reduce(trace(R*J*J.T)))
    forward.append(reduce(trace(B*J*A*J.T)))
    reverse.append(reduce(trace(A*J*B*J.T)))
H, D, T, w = sr*sb, dr*db, db*sr-sb*dr, 1-2*v
expected_f = [H/2+T*(x+y)/4-D*x*y/2,
              H/2+D*v*(1-v)+D*((1-v)**2+v*v)*x*y/2
              +T*w*(x-y)/4+D*v*(1-v)*ex*ey]
expected_g = [expected_f[0]-T*(x+y)/2,
              expected_f[1]-T*w*(x-y)/2]
assert all(factor(a-b) == 0 for a,b in zip(forward, expected_f))
assert all(factor(a-b) == 0 for a,b in zip(reverse, expected_g))
assert factor(occupations[0]-(Q(1,2)+gap*(x+y)/2)) == 0
assert factor(occupations[1]-(Q(1,2)+gap*w*(x-y)/2)) == 0

gw, gc, Pw, Pc, Uw, Uc, Vw, Vc, qw, qc = symbols('gw gc Pw Pc Uw Uc Vw Vc qw qc')
a_w = (gw*(Pw-1)-qw)*gap/2-gw*(Uw-Vw)*T/4
a_c = (gc*(Pc-1)-qc)*gap/2-gc*(Uc-Vc)*T/4
k_w, k_c = gw*(Uw+Vw)*D/4, gc*(Uc+Vc)*D/4
C0 = gw*(1+Pw-(Uw+Vw)*H)/2+gc*(1+Pc-(Uc+Vc)*H)/2-(qw+qc)/2
actual = 0
for gamma, power, upper, lower, q, z, F, G in zip(
        (gw,gc), (Pw,Pc), (Uw,Uc), (Vw,Vc), (qw,qc), occupations, forward, reverse):
    actual += gamma*(1+(power-1)*z-upper*F-lower*G)-q*z
L = k_c*(1-w*w)
predicted = C0-L+(a_w+a_c*w)*x+(a_w-a_c*w)*y+(2*(k_w-k_c)+L)*x*y-L*ex*ey
assert factor(actual-predicted) == 0
print('PASS: general common-spectrum signed CAR traces and all-temperature coefficients')

# The reduced angular objective and the affine interior value used by the proof.
z,u,h,kw,kc,aw,ac,cd = symbols('z u h kw kc aw ac cd', real=True)
objective = -2*kc+2*kw*z*z+2*kc*u*u-2*(kw-kc)*h*h-2*aw*z*cd-2*ac*u*h
interior = objective.subs({z:aw*cd/(2*kw), u:ac*h/(2*kc)})
G = aw*aw/(2*kw)-ac*ac/(2*kc)-2*(kw-kc)
assert factor(expand(interior+2*kc+aw*aw/(2*kw)-G*h*h).subs(cd*cd,1-h*h)) == 0
assert factor(objective.subs({h:0,u:0,cd:1})-(-2*kc+2*kw*z*z-2*aw*z)) == 0
assert factor(objective.subs({h:1,z:0,cd:0})-(-2*kw+2*kc*u*u-2*ac*u)) == 0
print('PASS: two boundary branches and affine-in-squared-angle interior identity')

# Strict temperature-branch switch with the actual common alpha.
def cubic_parameters(t, alpha_beta):
    gamma = Q(9,4)/(1+t**3)
    a = (gamma*(t**3-1)-alpha_beta)*Q(7,36)-gamma*(t*t-t)/18
    k = gamma*(t*t+t)/24
    return factor(a), factor(k)
def cubic_q(t):
    return Q(9,4)*(t-1)*(t*t-1)/(t**3-1)
tw, tc = Q(5,4), Q(25,16)
acq = cubic_q(tc)
awq, kwq = cubic_parameters(tw, acq/2)
acv, kcv = cubic_parameters(tc, acq)
assert (awq,kwq,acv,kcv) == (Q(2663,40992),Q(5,56),Q(128625,1202981),Q(75,962))
assert 0 < awq < 2*kwq and 0 < acv < 2*kcv
Gq = factor(awq**2/(2*kwq)-acv**2/(2*kcv)-2*(kwq-kcv))
assert Gq == -Q(17548955556191,242617977987840)
print('PASS: exact strict split-temperature branch switch, gain', -Gq)

# Physical cubic endpoint table and product/PPT-versus-spectrum gap.
def physical_reduced(xv, yv, t, mixing):
    sub = {x:xv,y:yv,ex:sqrt(1-xv*xv),ey:sqrt(1-yv*yv),v:mixing,
           sr:3,dr:1,sb:5,db:3}
    F = [q.subs(sub)/18 for q in forward]
    Gs = [q.subs(sub)/18 for q in reverse]
    occ = [q.subs(sub).subs(gap,Q(7,18)) for q in occupations]
    gamma, q = Q(9,4)/(1+t**3), cubic_q(t)
    return simplify(sum(gamma*(1+(t**3-1)*zz-t*t*ff-t*gg)-q*zz
                        for zz,ff,gg in zip(occ,F,Gs)))
t = Q(3,2)
ends = {(xx,yy):physical_reduced(xx,yy,t,Q(1,2)) for xx,yy in product((1,-1),repeat=2)}
assert ends == {(1,1):Q(24,95),(1,-1):-Q(117,1064),(-1,1):-Q(117,1064),(-1,-1):-Q(201,1330)}
C = sum(ends.values())/4
a,k = cubic_parameters(t,cubic_q(t))
minimum = C-k-a*a/(2*k)
assert physical_reduced(-a/(2*k),-a/(2*k),t,Q(1,2)) == minimum
Hmat = diag(*(ends[xx,yy] for xx,yy in product((1,-1),repeat=2)))
for i,j in ((0,3),(1,2)):Hmat[i,j]=Hmat[j,i]=-k
bell = Matrix([0,1,1,0])
assert Hmat*bell == (C-2*k)*bell
assert minimum-(C-2*k) == Q(2449,144400)
gaps = [d-minimum for d in Hmat.diagonal()]
budget_e,budget_o = sqrt(gaps[0]*gaps[3]),sqrt(gaps[1]*gaps[2])
assert simplify(budget_e-(2*k-a*a/(2*k))) == 0
assert simplify(budget_o-a*a/(2*k)) == 0
assert simplify(budget_e+budget_o-2*k) == 0
M = diag(*gaps)
M[0,3]=M[3,0]=-budget_e
M[1,2]=M[2,1]=-budget_o
Mt = M.copy()
Mt[0,3]=Mt[3,0]=-budget_o
Mt[1,2]=Mt[2,1]=-budget_e
assert simplify((M+Mt)/2-Hmat+minimum*eye(4)) == zeros(4)
print('PASS: exact cubic endpoints, attained physical minimum, PPT certificate and Bell gap')

# Restore the original entropy offset; every logarithm bound is rational.
def log_bounds(argument):
    ratio = (argument-1)/(argument+1)
    assert 0 <= ratio < 1
    n = 60
    lower = 2*sum(ratio**(2*j+1)/(2*j+1) for j in range(n))
    tail = 2*ratio**(2*n+1)/((2*n+1)*(1-ratio*ratio))
    return lower,lower+tail
for tq, gapq in ((Q(4,3),Q(354511,6976424)),(Q(5,4),None)):
    av,kv = cubic_parameters(tq,cubic_q(tq))
    assert 0 < av < kv
    if gapq is not None:
        assert kv-av*av/(2*kv) == gapq
        continue
    V0 = physical_reduced(0,0,tq,0)
    beta = [3*q for q in log_bounds(tq)]
    entropy = [2*(Q(4,9)*a+Q(1,18)*b) for a,b in zip(log_bounds(Q(9,4)),log_bounds(Q(18)))]
    gl,gu = log_bounds(1+tq**3)
    numerators = [entropy[0]-2*gu,entropy[1]-2*gl]
    offsets = [cubic_q(tq)*(2+n/b) for n,b in product(numerators,beta)]
    low,high = V0+min(offsets),V0+max(offsets)
    gain = 2*kv+av*av/(2*kv)
    assert Q(37,1000) < low-gain <= high-gain < Q(39,1000)
    assert -Q(29,1000) < low-3*kv <= high-3*kv < -Q(28,1000)
print('PASS: global cubic gap and rational zero-margin physical-positive/spectral-negative enclosures')
