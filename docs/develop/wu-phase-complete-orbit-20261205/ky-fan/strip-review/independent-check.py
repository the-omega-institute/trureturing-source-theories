"""Independent exact enclosure and literal signed-trace audit; no author imports."""

from fractions import Fraction as F
from functools import lru_cache
import sympy as S


GRID = 1 << 160


def down(x):
    return F(x.numerator * GRID // x.denominator, GRID)


def up(x):
    return -down(-x)


def log_unit(x):
    assert 1 <= x <= 2
    y = (x - 1) / (x + 1)
    y2 = y*y
    power = y
    total = F(0)
    # Positive series; every term is independently rounded down.
    for j in range(32):
        total += down(2*power/(2*j+1))
        power *= y2
    tail = 2*power/(65*(1-y2))
    return down(total), up(total + F(32, GRID) + tail)


L2 = log_unit(F(2))


@lru_cache(None)
def log_interval(x):
    assert x > 0
    if x < 1:
        lo, hi = log_interval(1/x)
        return -hi, -lo
    shift = 0
    while x > 2:
        x /= 2
        shift += 1
    lo, hi = log_unit(x)
    return down(lo + shift*L2[0]), up(hi + shift*L2[1])


def binary_entropy_floor(s):
    assert 0 <= s <= F(1, 2)
    return sum(-t*log_interval(t)[1] for t in (s, 1-s) if t)


gamma = F(9, 16388)
alpha = (F(255,1456)/L2[1], F(255,1456)/L2[0])
a = F(1,4097)
g = F(765,364)
k = F(1,20)


def discriminant_cell(lo, hi):
    sl, sh = lo**3/(1+lo**3), hi**3/(1+hi**3)
    minimum_distance = max(0, 1-16*hi, 16*lo-1)
    maximum_distance = max(abs(1-16*lo), abs(1-16*hi))
    el = gamma*minimum_distance**2*(1+16*lo)/(1+hi**3)
    eh = gamma*maximum_distance**2*(1+16*hi)/(1+lo**3)
    d = (sl-a, sh-a)
    # A' lower bound; H is increasing here. Retain exact rational endpoints.
    al = el - alpha[1]*log_interval(F(4097,4096))[1] - g*sh
    al += alpha[0]*binary_entropy_floor(sl) - k*max(t*t for t in d)
    cl = gamma*272*(1-hi)**2*(1+lo)/(1+hi**3) - k
    products = [di*(g-k*(1-2*sj)) for di in d for sj in (sl,sh)]
    jabs = max(abs(min(products)-eh), abs(max(products)-el))
    return cl, al*cl-jabs*jabs


def independent_coercivity():
    # A different partition: fixed equal cells rather than binary adaptive leaves.
    charts = [(F(0),F(1,20)), (F(3,40),F(11,50))]
    minima = []
    for left, right in charts:
        n = 1024
        chart_min = None
        for i in range(n):
            lo = left + (right-left)*F(i,n)
            hi = left + (right-left)*F(i+1,n)
            c, det = discriminant_cell(lo,hi)
            assert c > 0 and det > 0, (lo,hi,c,det)
            chart_min = det if chart_min is None else min(chart_min,det)
        minima.append(down(chart_min))
    low, high, center = F(1,20), F(3,40), F(1,16)
    slope = high**2+high*center+center**2
    E = gamma*256*(1+16*low)/(1+high**3)
    A = E-(alpha[1]/(a*(1-a))+k)*slope**2
    C = gamma*272*(1-high)**2*(1+low)/(1+high**3)-k
    J = (g+k)*slope + gamma*256*(1+16*high)*max(center-low,high-center)
    assert A > 0 and C > 0 and A*C-J*J > 0
    assert F(9,1000) < F(11,50)**3/(1+F(11,50)**3)
    print('PASS independent fixed-grid discriminant cover: 2048 closed cells, central analytic chart')
    print('downward dyadic determinant minima:', *(str(t) for t in minima))
    print('central scaled determinant floor:', down(A*C-J*J))


def symbolic_formula_and_trace():
    x,v = S.symbols('x v', real=True)
    cell = lambda u,w: S.Rational(9,16388)*(16*u-w)**2*(16*u+w)/(1+x**3)
    energy = (v*(1-v)*(cell(x,x)+cell(1,1))
              +(1-v)**2*cell(x,1)+v*v*cell(1,x))
    e0 = cell(x,1)
    s = x**3/(1+x**3)
    expected = e0 + 2*(S.Rational(765,364)*(s-S.Rational(1,4097))-e0)*v
    expected += S.Rational(9*272,16388)*(1-x)**2*(1+x)/(1+x**3)*v*v
    # Expected above is the deficit's angular part, so add back its Gibbs field.
    assert S.factor(energy-expected-S.Rational(765,364)*(1-2*s)*v) == 0

    roots = [S.Rational(3,40),S.Rational(1,8),S.Integer(1),S.Integer(2)]
    masses = [t**3 for t in roots]
    T = sum(masses)
    H = S.zeros(4)
    H[0,2] = H[2,0] = 1
    H[1,3] = H[3,1] = -1
    Uc = S.Matrix([[99,20],[-20,99]])/101
    # This maps cold-first eigenbasis coordinates into physical warm-first order.
    swap = S.zeros(4)
    for cold in range(2):
        for warm in range(2):
            swap[2*warm+cold, 2*cold+warm] = 1
    V = S.kronecker_product(S.eye(2),Uc)*swap
    e = S.Matrix([[0,1],[0,0]])
    J = S.kronecker_product(S.diag(1,-1),e)
    assert V.T*J*V == S.kronecker_product(Uc.T*e*Uc,S.diag(1,-1))
    Hphysical = V*H*V.T/T
    for i in range(2):
        for j in range(2):
            assert sum(Hphysical[2*w+i,2*w+j] for w in range(2)) == 0
            assert sum(Hphysical[2*i+c,2*j+c] for c in range(2)) == 0
    powers, derivatives = {}, {}
    for k in (1,2):
        powers[k] = V*S.diag(*(r**k for r in roots))*V.T
        B = S.zeros(4)
        for i in range(4):
            for j in range(4):
                if H[i,j]:
                    B[i,j] = H[i,j]*(roots[i]**k-roots[j]**k)/(masses[i]-masses[j])
        derivatives[k] = V*B*V.T
    mixed = {}
    for k in (1,2):
        mixed[k] = S.trace(derivatives[k]*J*powers[3-k]*J.T
                             +powers[k]*J*derivatives[3-k]*J.T)/T
    deriv = -S.Rational(9,16388)*(256*mixed[2]+16*mixed[1])
    assert deriv == S.Rational(159557713920000,7583950664487623621)
    print('PASS independent physical warm-first signed trace:',deriv)
    print('PASS exact qubit angular polynomial and both fixed physical marginals')

    # Nonempty strips and attainment at fixed TRUE cold marginal, not just block mass.
    lam = [F(8,1),F(1),F(1,512),F(27,64000)]
    total = sum(lam)
    lam = [m/total for m in lam]
    z = F(1,30000)
    s = lam[2]+lam[3]+z
    angle = z/(lam[0]-lam[3])
    q = s+(1-2*s)*F(81,1681)  # cold basis [[40,9],[-9,40]]/41
    assert 0 < angle < 1 and s < F(1,2)
    assert z < min(lam[2]-lam[3],lam[0]-lam[1])
    assert F(1,25) <= q < F(2724999,50000000)
    assert z < F(1,25000)
    print('PASS actual faithful top-bottom rotation in both fixed strips; z=1/30000, q=',q)


if __name__ == '__main__':
    symbolic_formula_and_trace()
    independent_coercivity()
