"""Exact replay of the rank-14 product length on the audited 3 x 5 branch."""
from fractions import Fraction
from math import isqrt
from itertools import combinations, permutations

# All intervals use integer endpoints in units 2^-100.
S = 1 << 100
class I:
    def __init__(self, x=0):
        p=Fraction(x)
        self.l=p.numerator*S//p.denominator
        self.u=-((-p.numerator*S)//p.denominator)
    @classmethod
    def box(cls,l,u):
        v=object.__new__(cls)
        v.l,v.u=l,u
        return v
    @staticmethod
    def coerce(x):
        return x if isinstance(x,I) else I(x)
    def __add__(self,y):
        if isinstance(y,(Z,D)):return NotImplemented
        y=I.coerce(y)
        return I.box(self.l+y.l,self.u+y.u)
    __radd__=__add__
    def __neg__(self):return I.box(-self.u,-self.l)
    def __sub__(self,y):
        if isinstance(y,(Z,D)):return NotImplemented
        return self+-I.coerce(y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if isinstance(y,(Z,D)):return NotImplemented
        y=I.coerce(y)
        p=(self.l*y.l,self.l*y.u,self.u*y.l,self.u*y.u)
        return I.box(min(p)//S,-(-max(p)//S))
    __rmul__=__mul__
    def __truediv__(self,y):
        if isinstance(y,(Z,D)):return NotImplemented
        y=I.coerce(y)
        assert y.l*y.u>0
        return self*I.box(S*S//y.u,-(-S*S//y.l))
    def __rtruediv__(self,y):return I.coerce(y)/self
    def sqrt(self):
        assert self.l>=0
        return I.box(isqrt(self.l*S),1+isqrt(self.u*S))
    def mid(self):return Fraction(self.l+self.u,2*S)
    def abs_units(self):return max(self.u,-self.l)

class Z:
    def __init__(self,r=0,i=0):self.r,self.i=I.coerce(r),I.coerce(i)
    @staticmethod
    def coerce(y):return y if isinstance(y,Z) else Z(y)
    def __add__(self,y):
        y=Z.coerce(y);return Z(self.r+y.r,self.i+y.i)
    __radd__=__add__
    def __neg__(self):return Z(-self.r,-self.i)
    def __sub__(self,y):return self+-Z.coerce(y)
    def __rsub__(self,y):return Z.coerce(y)+-self
    def __mul__(self,y):
        if isinstance(y,Z):
            return Z(self.r*y.r-self.i*y.i,self.r*y.i+self.i*y.r)
        return Z(self.r*y,self.i*y)
    __rmul__=__mul__
    def __truediv__(self,y):return Z(self.r/y,self.i/y)
    def conj(self):return Z(self.r,-self.i)
    def norm(self):return self.r*self.r+self.i*self.i

# Directional first derivative. Each evaluation takes one coordinate
# direction, or the straight-line direction from the proposed center.
class D:
    def __init__(self,x,d=0):self.x,self.d=I.coerce(x),I.coerce(d)
    @staticmethod
    def coerce(y):return y if isinstance(y,D) else D(y)
    def __add__(self,y):
        y=D.coerce(y);return D(self.x+y.x,self.d+y.d)
    __radd__=__add__
    def __neg__(self):return D(-self.x,-self.d)
    def __sub__(self,y):return self+-D.coerce(y)
    def __rsub__(self,y):return D.coerce(y)+-self
    def __mul__(self,y):
        y=D.coerce(y);return D(self.x*y.x,self.x*y.d+self.d*y.x)
    __rmul__=__mul__
    def __truediv__(self,y):
        y=D.coerce(y)
        z=self.x/y.x
        return D(z,(self.d-z*y.d)/y.x)


F = Fraction
EPS_MAX = F(1, 10**8)
TS = (-2, -1, 1, 2)
DELTA = {t: F(1, 4) - F(t**4 + t*t, 10000) for t in (-2, -1, 0, 1, 2)}
Z_RE = (-1, 3, -3, 1, 0)
Z_IM = (0, -1, 3, -3, 1)
Z_FULL = {t: Z(RE*DELTA[t], IM*DELTA[t])
          for t, RE, IM in zip(DELTA, Z_RE, Z_IM)}
PAIRS = list(combinations(range(4), 2))

# Fixed rational centers and the square Jacobian minor.
CHARTS = (
    (1, (1, 3), (0, 2)),
    (0, (1, 3), (0, 2)),
    (1, (0, 2), (1, 3)),
    (0, (0, 3), (1, 2)),
    (1, (0, 3), (2, 1)),
    (0, (0, 3), (2, 1)),
    (0, (0, 1), (3, 2)),
)
CENTER = tuple(map(F, """
0.044297578451904969 0.021815202536025858 0.42836796648649372 -0.11748030144596763 0.035352944485394416
-0.050845688084789412 0.025358592944007347 0.97311928833904537 -0.048277556798099648 0.072346525313184348
0.016369745046628203 0.014842189511514963 0.38429067491286373 -0.29491170316299514 0.0055858253338708676
-0.01457752802540916 0.013537349205404467 0.97081085367290165 -0.037638661410383162 -0.20150219808338285
0.022194069611853218 0.00014407541267616515 0.4003099924930798 -0.095368880436603215 0.75522406758666893
-0.015088834391448498 -0.010121313774743998 0.97130698719857544 -0.019384172409846089 0.26341058126500289
-0.046702994186023278 -0.019640819203917755 0.96813006309811556 -0.017027007394760773 0.07430802614698849
""".split()))
ROWS = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 17, 21, 22,
        23, 27, 30, 31, 32, 33, 34, 40, 43, 45, 47, 50, 55, 61, 62)
COLS = tuple(j for j in range(35) if j not in (14, 23))


def witness_data():
    a = sum(F(1, 4)/d for d in DELTA.values())
    b = sum(F(t*t, 100)/d for t, d in DELTA.items())
    c = sum(1/d for d in DELTA.values())
    assert (a, b, c) == tuple(F(x, 77438) for x in (388563, 31180, 1554252))
    a, b, c = I(a), I(b), I(c)
    top = (a+c+((a-c)*(a-c)+4*b*b).sqrt())/2
    q = 1/top
    r = b/(top-a)
    assert I(F(1, 25)).u < q.l <= q.u < I(F(1, 20)).l
    assert I(0).u < r.l <= r.u < I(1).l
    # The smaller eigenvalue of qM is < 1/2.
    assert (q*(a+c-top)).u < I(F(1, 2)).l
    for coeff in (Z_RE, Z_IM):
        assert all(sum(v*t**k for t, v in zip(DELTA, coeff)) == 0 for k in range(3))
    for t, d in DELTA.items():
        assert d > 0 and F(4, 5)*F(1, 20) > F(t**4+t*t, 10000)
    wr = [[(r/4+F(t*t, 100))/DELTA[t] for t in TS],
          [(1+r*F(t*t, 100))/DELTA[t] for t in TS]]
    wi = [[-I(F(t, 100))/DELTA[t] for t in TS],
          [r*F(t, 100)/DELTA[t] for t in TS]]
    return q, wr, wi


def certify_complex_phase_and_preparation_bound(q):
    eps = I.box(0, I(EPS_MAX).u)
    z_sq = sum(z.norm() for z in Z_FULL.values())
    assert z_sq.u < I(F(5, 2)).l
    assert (F(1, 10)-5*q+eps*z_sq).u < 0  # Tr(C_epsilon)
    assert (eps*z_sq-q).u < 0

    # The cubic coefficient of the triangle is real. Certify that the
    # imaginary part divided by epsilon is strictly positive.
    edges = [Z_FULL[j]*Z_FULL[k].conj() for j, k in ((-2, 0), (0, 2), (2, -2))]
    linear = sum(edge.i for edge in edges)
    quadratic = sum((a*b).i for a, b in combinations(edges, 2))
    assert (q*q*linear-eps*q*quadratic).l > 0

    # A nonzero four-row minor of [e, Te, z, Tz] gives commutator rank 4.
    rows = [[Z(1), Z(t), Z_FULL[t], t*Z_FULL[t]] for t in (-2, -1, 0, 1)]
    det = Z()
    for p in permutations(range(4)):
        inversions = sum(p[j] > p[k] for j, k in PAIRS)
        term = Z((-1)**inversions)
        for i, j in enumerate(p):
            term *= rows[i][j]
        det += term
    assert det.i.l > I(6).u
    print("Positive output triangle phase and rank-four commutator certified.")


def atom(chart, params, eps, wr, wi):
    anchor, (j, k), free = chart
    ar, ai = [D(1), D(1)], [D(0), D(0)]
    ar[1-anchor], ai[1-anchor] = params[:2]
    x = [sum(ar[h]*wr[h][l]+ai[h]*wi[h][l] for h in range(2)) for l in range(4)]
    y = [sum(ar[h]*wi[h][l]-ai[h]*wr[h][l] for h in range(2)) for l in range(4)]
    det = x[j]*y[k]-x[k]*y[j]
    assert det.x.l*det.x.u > 0

    def complete(free_values):
        result = [None]*4
        for l, value in zip(free, free_values):
            result[l] = value
        vx = -sum(x[l]*result[l] for l in free)
        vy = -sum(y[l]*result[l] for l in free)
        result[j] = (vx*y[k]-vy*x[k])/det
        result[k] = (x[j]*vy-y[j]*vx)/det
        return result

    v = complete(params[2:4])
    w = complete((D(0), params[4]))
    coeff = [ar[0]*ar[0]+ai[0]*ai[0], ar[1]*ar[1]+ai[1]*ai[1],
             ar[0]*ar[1]+ai[0]*ai[1], ai[0]*ar[1]-ar[0]*ai[1]]
    eps2 = eps*eps
    even = [vj*vj+(wj*wj)*eps2 for vj, wj in zip(v, w)]
    even += [v[j]*v[k]+(w[j]*w[k])*eps2 for j, k in PAIRS]
    odd = [w[j]*v[k]-v[j]*w[k] for j, k in PAIRS]
    return [c*p for p_set in (even, odd) for c in coeff for p in p_set]


def target(q, eps):
    # If s=-q e + eps*n, where n_t=z_t conjugate(z_0), the two
    # Schur terms are ss*/p_h. Cancel epsilon analytically before
    # computing the odd coordinates divided by epsilon.
    z = [Z_FULL[t] for t in TS]
    z0 = Z_FULL[0]
    n = [v*z0.conj() for v in z]
    even, odd = [], []
    for d in (1, F(1, 4)):
        p0 = d-q
        p = p0+eps*z0.norm()
        assert p.l > 0
        zero_update = q+q*q/p0

        def delta(j, k):
            return ((z[j]*z[k].conj()) + q*q*z0.norm()/(p*p0)
                    + (n[j]+n[k].conj())*(q/p)
                    - (n[j]*n[k].conj())*(eps/p))

        even.extend([d-zero_update+eps*delta(j, j).r for j in range(4)])
        even.extend([-zero_update+eps*delta(j, k).r for j, k in PAIRS])
        odd.extend([delta(j, k).i for j, k in PAIRS])

    even += [I(F(-t*t, 100)) for t in TS] + [I()]*6
    even += [I(F(t, 100)) for t in TS] + [I()]*6
    return even + odd + [I()]*12


def support_constraint(parity, wr, wi):
    # Four input Hermitian basis matrices, in coordinate order.
    inputs = (
        ((0, 0, Z(1)),),
        ((1, 1, Z(1)),),
        ((0, 1, Z(1)), (1, 0, Z(1))),
        ((0, 1, Z(0, 1)), (1, 0, Z(0, -1))),
    )
    if parity == "even":
        outputs = [((j, j, Z(1)),) for j in range(4)]
        outputs += [((j, k, Z(1)), (k, j, Z(1))) for j, k in PAIRS]
    else:
        outputs = [((j, k, Z(0, 1)), (k, j, Z(0, -1))) for j, k in PAIRS]

    columns = []
    for P in inputs:
        for H in outputs:
            dest = [Z() for _ in range(8)]
            for h, i, v in P:
                for j, k, w in H:
                    dest[4*h+j] += v*w*Z(wr[i][k], wi[i][k])
            columns.append([z.r for z in dest]+[z.i for z in dest])

    constraints = list(map(list, zip(*columns)))
    if parity == "odd":
        moments = [[F(t**degree)/DELTA[t] for t in TS] for degree in range(3)]
        for i in range(4):
            for l, h in combinations(range(3), 2):
                cross = [I(moments[l][j]*moments[h][k]-moments[l][k]*moments[h][j])
                         for j, k in PAIRS]
                constraints.append([I()]*(6*i)+cross+[I()]*(6*(3-i)))
    return constraints


def certify_rank(matrix, rank):
    # Complete pivoting. Each nonzero interval pivot certifies one rank.
    for k in range(rank):
        _, a, b = max((max(v.l, -v.u), i, j)
                      for i, row in enumerate(matrix[k:], k)
                      for j, v in enumerate(row[k:], k))
        matrix[k], matrix[a] = matrix[a], matrix[k]
        for row in matrix:
            row[k], row[b] = row[b], row[k]
        pivot = matrix[k][k]
        assert pivot.l*pivot.u > 0
        for row in matrix[k+1:]:
            ratio = row[k]/pivot
            for j in range(k+1, len(row)):
                row[j] -= ratio*matrix[k][j]


def evaluate(values, eps, wr, wi):
    atoms = [atom(chart, [D(x) for x in values[5*j:5*j+5]], eps, wr, wi)
             for j, chart in enumerate(CHARTS)]
    return [sum(term[i].x for term in atoms) for i in ROWS]


def jacobian(values, eps, wr, wi):
    columns = []
    for i in COLS:
        j, h = divmod(i, 5)
        values_j = [D(x, int(k == h)) for k, x in enumerate(values[5*j:5*j+5])]
        column = atom(CHARTS[j], values_j, eps, wr, wi)
        columns.append([column[r].d for r in ROWS])
    return list(map(list, zip(*columns)))


def inverse_rational(matrix):
    # Invert rational midpoints. The resulting preconditioner is exact.
    n = len(matrix)
    A = [[v.mid() for v in row]+[F(i == j) for j in range(n)]
         for i, row in enumerate(matrix)]
    for k in range(n):
        pivot = max(range(k, n), key=lambda t: abs(A[t][k]))
        A[k], A[pivot] = A[pivot], A[k]
        d = A[k][k]
        assert d != 0
        A[k] = [v/d for v in A[k]]
        for i in range(n):
            if i != k:
                factor = A[i][k]
                A[i] = [a-factor*b for a, b in zip(A[i], A[k])]
    return [row[n:] for row in A]


def certify():
    q, wr, wi = witness_data()
    certify_complex_phase_and_preparation_bound(q)
    certify_rank(support_constraint("even", wr, wi), 15)
    certify_rank(support_constraint("odd", wr, wi), 16)
    print("Support dimension upper bounds = 25 even + 8 scaled odd.")

    eps = I.box(0, I(EPS_MAX).u)
    center = list(map(I, CENTER))
    midpoint_jac = jacobian(center, I(EPS_MAX), wr, wi)
    L = [[I(x) for x in row] for row in inverse_rational(midpoint_jac)]
    radius = F(1, 10**7)
    directed_radius = I(radius).u
    box = [x+I.box(-directed_radius, directed_radius) if i in COLS else x
           for i, x in enumerate(center)]
    assert all(box[5*j+2].l > 0 for j in range(7))
    J = jacobian(box, eps, wr, wi)
    center_value = evaluate(center, eps, wr, wi)
    rhs = target(q, eps)
    residual = [x-rhs[r] for x, r in zip(center_value, ROWS)]
    center_bound = F(max(sum(l*v for l, v in zip(row, residual)).abs_units()
                         for row in L), S)/radius
    derivative_bound = max(F(sum((sum(l*x for l, x in zip(row, col))-int(i == j)).abs_units()
                                 for j, col in enumerate(zip(*J))), S)
                           for i, row in enumerate(L))
    center_limit = F(67341151, 100000000)
    derivative_limit = F(20415161, 100000000)
    assert center_bound <= center_limit
    assert derivative_bound <= derivative_limit
    assert center_limit + derivative_limit < 1
    print("Center and derivative bounds =", center_limit, derivative_limit)
    print("A seven-product Schur remainder is certified for every 0 <= epsilon <= 1e-8.")


if __name__ == "__main__":
    certify()
