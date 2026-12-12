#!/usr/bin/env python3
"""Exact Gaussian-rational supporting checks; continuum proofs are in proof.txt."""
from dataclasses import dataclass
from fractions import Fraction as F
import json


@dataclass(frozen=True)
class Q:
    r: F = F(0)
    i: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'r', F(self.r))
        object.__setattr__(self, 'i', F(self.i))

    def __add__(self, x):
        x = q(x)
        return Q(self.r+x.r, self.i+x.i)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.r, -self.i)

    def __sub__(self, x):
        return self + (-q(x))

    def __rsub__(self, x):
        return q(x) + (-self)

    def __mul__(self, x):
        x = q(x)
        return Q(self.r*x.r-self.i*x.i, self.r*x.i+self.i*x.r)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = q(x)
        v = x.r*x.r+x.i*x.i
        return self * Q(x.r/v, -x.i/v)

    def conj(self):
        return Q(self.r, -self.i)


def q(x):
    return x if isinstance(x, Q) else Q(x)


def eye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def sc(c, a):
    return [[q(c)*v for v in row] for row in a]


def add(a, b):
    return [[v+w for v, w in zip(x, y)] for x, y in zip(a, b)]


def sub(a, b):
    return add(a, sc(-1, b))


def mm(a, b):
    bt = list(zip(*b))
    return [[sum((x*y for x, y in zip(row, col)), Q()) for col in bt]
            for row in a]


def dag(a):
    return [[v.conj() for v in col] for col in zip(*a)]


def bar(a):
    return [[v.conj() for v in row] for row in a]


def tr(a):
    return sum((a[i][i] for i in range(len(a))), Q())


def real(v):
    assert v.i == 0
    return v.r


def hs2(a):
    return real(tr(mm(dag(a), a)))


def comm(a, b):
    return sub(mm(a, b), mm(b, a))


def kron(a, b):
    return [[v*w for v in ar for w in br] for ar in a for br in b]


def prod(items):
    out = items[0]
    for b in items[1:]:
        out = mm(out, b)
    return out


def power(a, n):
    out = eye(len(a))
    for _ in range(n):
        out = mm(out, a)
    return out


I2 = eye(2)
e = [[Q(), Q(1)], [Q(), Q()]]
Z = [[Q(1), Q()], [Q(), Q(-1)]]
X = add(e, dag(e))
Y = sc(Q(0, 1), sub(dag(e), e))
I4 = eye(4)
Jw, Jc = kron(e, I2), kron(Z, e)
H = add(kron(I2, Y), add(sc(F(3, 10), kron(X, Y)),
                       sc(F(2, 5), kron(Y, I2))))
checks = []


def check(name, condition):
    assert condition, name
    checks.append(name)


def energy_cell(rho_num, root, comp, total, jumps, odds, tvals, s):
    K = s*s/(s-1)
    ans = F(0)
    for j, z, t in zip(jumps, odds, tvals):
        jd = dag(j)
        pure = z*real(tr(mm(rho_num, mm(j, jd))))
        pure += real(tr(mm(rho_num, mm(jd, j))))
        mixed_a = real(tr(prod([comp, j, root, jd])))
        mixed_t = real(tr(prod([root, j, comp, jd])))
        ans += K/(2*(1+z))*(pure-(z/t)*mixed_a-t*mixed_t)/total
    return ans


def energy_direct(root, comp, total, jumps, odds, tvals, s):
    """Literal transformed positive Lindblad generator, not cell weights."""
    K = s*s/(s-1)
    out = F(0)
    for j, z, t in zip(jumps, odds, tvals):
        jd = dag(j)
        n, p = mm(jd, j), mm(j, jd)
        a = F(1, 1+z)
        b = 1-a
        B = add(sc(a, add(mm(n, root), mm(root, n))),
                sc(b, add(mm(p, root), mm(root, p))))
        B = sub(B, sc(2*a*t, prod([jd, root, j])))
        B = sub(B, sc(2*a*(z/t), prod([j, root, jd])))
        out += K*real(tr(mm(comp, B)))/(4*total)
    return out


def flag_data(n, internal_negative, optimal=True):
    if n == 1:
        return [e], sc(F(1, 2), add(I2, Y))
    assert n == 2
    ff = [kron(e, I2), kron(Z if internal_negative else I2, e)]
    quadrature = kron(Y, Z if internal_negative and optimal else I2)
    return ff, sc(F(1, 2), add(I4, quadrature))


def encoding(p, a):
    return add(kron(p, a), kron(sub(eye(len(p)), p), bar(a)))


check('active CAR direct', add(mm(Jw, Jc), mm(Jc, Jw)) == sc(0, I4))
check('active CAR adjoint', add(mm(Jw, dag(Jc)), mm(dag(Jc), Jw)) == sc(0, I4))
check('cold literal minus', Jc[2][3] == Q(-1))
check('H Hermitian and imaginary', dag(H) == H and bar(H) == sc(-1, H))
check('H trace', tr(H) == Q())
check('H square trace', real(tr(power(H, 2))) == 5)
check('warm commutator', hs2(comm(H, Jw)) == 1)
check('cold commutator', hs2(comm(H, Jc)) == F(141, 25))
check('triangle invariant', H[0][1]*H[1][2]*H[2][0] == Q(0, F(3, 25)))
bvals = [F(-3, 2), F(-1, 2), F(1, 2), F(3, 2)]
spectral_projections = []
for b in bvals:
    p = I4
    for c in bvals:
        if c != b:
            p = sc(1/(b-c), mm(p, sub(H, sc(c, I4))))
    check('H rank-one spectral projection '+str(b),
          dag(p) == p and mm(p, p) == p and tr(p) == Q(1))
    spectral_projections.append(p)
check('H spectral resolution',
      sum((real(tr(mm(H, p))) for p in spectral_projections), F(0)) == 0)
check('rho endpoint ratio', (F(1, 4)-F(3, 200))/(F(1, 4)+F(3, 200)) == F(47, 53))

M = add(I4, sc(F(1, 10), H))
check('fixture root strictly positive by exact spectrum',
      all(1+b/10 > 0 for b in bvals))
cases = [(F(3), 12, [8, 4096], [F(2), F(16)]),
         (F(4), 12, [16, 4096], [F(2), F(8)]),
         (F(5, 2), 10, [32, 1024], [F(4), F(16)]),
         (F(5, 3), 10, [32, 1024], [F(8), F(64)])]
case_results = []
for s, ell, odds, tvals in cases:
    theta = 1/s
    root_degree = ell*theta
    assert root_degree.denominator == 1
    rd = root_degree.numerator
    rn, rt, ra = power(M, ell), power(M, rd), power(M, ell-rd)
    total = real(tr(rn))
    base_cell = energy_cell(rn, rt, ra, total, [Jw, Jc], odds, tvals, s)
    base_direct = energy_direct(rt, ra, total, [Jw, Jc], odds, tvals, s)
    check('base direct physical contraction s='+str(s), base_cell == base_direct)
    overlap = real(tr(mm(ra, bar(rt))))/total
    check('strict conjugate overlap s='+str(s), 0 < overlap < 1)
    branch_results = []
    for n, negative, optimal in [(1, False, True), (2, True, True),
                                  (2, True, False), (2, False, True)]:
        ff, p = flag_data(n, negative, optimal)
        k = len(p)
        tag = f's={s},flags={n},negative={negative},optimal={optimal}'
        check('conjugate flag '+tag,
              dag(p) == p and mm(p, p) == p and bar(p) == sub(eye(k), p)
              and real(tr(p)) == F(k, 2))
        B = sum((hs2(comm(p, f)) for f in ff), F(0))
        check('flag gap '+tag, B >= F(k, 4))
        if optimal:
            check('sharp flag gap '+tag, B == F(k, 4))
        er, ea, en = encoding(p, rt), encoding(p, ra), encoding(p, rn)
        check('real encoded physical root '+tag, bar(er) == er and dag(er) == er)
        check('encoded power pairing '+tag, mm(er, ea) == en)
        check('encoded normalization '+tag, real(tr(en)) == k*total)
        extj = [kron(f, I4) for f in ff]+[kron(eye(k), j) for j in [Jw, Jc]]
        extz, extt = [1]*n+odds, [F(1)]*n+tvals
        ecell = energy_cell(en, er, ea, k*total, extj, extz, extt, s)
        edir = energy_direct(er, ea, k*total, extj, extz, extt, s)
        tax = (s*s/(s-1))/(2*k)*B*(1-overlap)
        check('encoded direct contraction '+tag, ecell == edir)
        check('exact realification energy tax '+tag, edir-base_direct == tax)
        if optimal:
            check('no dilution equality '+tag, tax == (s*s/(s-1))/8*(1-overlap))
        branch_results.append({'n': n, 'internal_negative': negative,
                               'optimal': optimal, 'B': str(B), 'tax': str(tax)})
    case_results.append({'s': str(s), 'density_power': ell, 'odds': odds,
                         'overlap': str(overlap), 'flags': branch_results})

# The same s=3 input, but an actual all-CAR extension, must not be confused
# with the cross-positive extension. Check its changed active mixed traces.
s, ell, odds, ts = cases[0]
rn, rt, ra = power(M, ell), power(M, 4), power(M, 8)
total = real(tr(rn))
ff, p = flag_data(1, False)
er, ea, en = encoding(p, rt), encoding(p, ra), encoding(p, rn)
all_car_jumps = [kron(e, I4), kron(Z, Jw), kron(Z, Jc)]
for i in range(3):
    for j in range(i+1, 3):
        check(f'all-CAR extension relation {i},{j}',
              add(mm(all_car_jumps[i], all_car_jumps[j]),
                  mm(all_car_jumps[j], all_car_jumps[i])) == sc(0, eye(8)))
differences = []
for name, j in [('warm', Jw), ('cold', Jc)]:
    actual = real(tr(prod([ea, kron(Z, j), er, kron(Z, dag(j))])))/(2*total)
    cross = real(tr(prod([ra, j, bar(rt), dag(j)])))/total
    old = real(tr(prod([ra, j, rt, dag(j)])))/total
    check('all-CAR cross-overlap formula '+name, actual == cross)
    differences.append(cross-old)
check('all-CAR cross-overlap really changes', any(x != 0 for x in differences))
allcar_active_energy = energy_direct(er, ea, 2*total, all_car_jumps[1:], odds, ts, s)
old_energy = energy_direct(rt, ra, total, [Jw, Jc], odds, ts, s)
check('all-CAR active energy really changes', allcar_active_energy != old_energy)

# Cubic small root gives a short closed-form tax fixture as well.
total3 = real(tr(power(M, 3)))
f3 = real(tr(mm(power(M, 2), bar(M))))/total3
check('short cubic overlap', f3 == F(79, 83))
check('short cubic optimal tax', F(9, 16)*(1-f3) == F(9, 332))

# Exponent-uniform metric debt on the same faithful complex root family.
# bar(H)=-H, so conjugation reverses its four explicit eigenvalues.
roots = [1+b/10 for b in bvals]
total12 = sum((v**12 for v in roots), F(0))
sqrt_distance = sum(((v**6-w**6)**2 for v, w in zip(roots, reversed(roots))), F(0))/total12
density_distance = sum(((v**12-w**12)**2 for v, w in zip(roots, reversed(roots))), F(0))/total12**2
largest_mass = max(roots)**12/total12
check('metric square-root to density bound',
      sqrt_distance/4 >= density_distance/(16*largest_mass) > 0)
metric_results = []
for s in [F(2), F(3), F(3, 2), F(4), F(4, 3), F(6), F(6, 5)]:
    degree = 12/s
    assert degree.denominator == 1
    degree = degree.numerator
    f = sum((v**(12-degree)*w**degree
             for v, w in zip(roots, reversed(roots))), F(0))/total12
    tax = s*s/(s-1)/8*(1-f)
    check('exponent-uniform metric tax s='+str(s), tax >= sqrt_distance/4)
    if s == 2:
        check('metric tax sharp at s=2', tax == sqrt_distance/4)
    else:
        check('strict scalar Heinz fixture s='+str(s), tax > sqrt_distance/4)
    metric_results.append({'s': str(s), 'tax': str(tax),
                           'square_root_lower_bound': str(sqrt_distance/4)})

# Exact constants supporting the full real-band proof.
check('warm fourth-root bound', F(6, 5)**4 > 2)
check('warm h bound', (4*F(6, 5)+F(6, 5)**3)/18 == F(136, 375))
check('cold h bound', F(512+8, 2*4097) == F(260, 4097))
A = F(136, 375)+F(141, 25)*F(260, 4097)
margin = 4*(F(125, 106)-F(50, 47)**3*A)
check('band energy coefficient', A == F(1107092, 1536375))
check('affine curvature exact margin', margin == F(84318619250, 67632690129))
check('affine curvature below minus one', margin > 1)
check('entropy curvature lower bound', F(1, 2)*5/F(47, 200) == F(500, 47))
check('native positive qualification', F(43, 100)-F(1, 1880) > F(21, 50))


def log_atanh_interval(x, terms=128):
    assert x >= 1
    y = (x-1)/(x+1)
    lo = sum((2*y**(2*j+1)/(2*j+1) for j in range(terms)), F(0))
    hi = lo+2*y**(2*terms+1)/((2*terms+1)*(1-y*y))
    return lo, hi


log2 = log_atanh_interval(F(2))
red = log_atanh_interval(F(36873, 32768))
log36873 = (15*log2[0]+red[0], 15*log2[1]+red[1])
check('log2 elementary interval', F(2, 3) < log2[0] < log2[1] < F(7, 10))
check('alpha_3 continuum lower anchor', F(255, 1456)/log2[1] > F(1, 4))
e0 = F(9, 4)*(1-F(1, 3)-F(136, 4097))
v0_lo = e0-F(255, 1456)*(log36873[1]/log2[0]-F(19, 2))
v0_hi = e0-F(255, 1456)*(log36873[0]/log2[1]-F(19, 2))
check('uniform native deficit enclosure', F(43, 100) < v0_lo < v0_hi < F(9, 20))


def decimal_outer(lo, hi, digits=12):
    scale = 10**digits
    a = lo.numerator*scale//lo.denominator
    b = -((-hi.numerator*scale)//hi.denominator)
    return {'lower_numerator': a, 'upper_numerator': b, 'denominator': scale}


result = {'status': 'PASS', 'exact_checks': len(checks),
          'checks': checks,
          'real_exponent_fixture_cases': case_results,
          'all_CAR_active_energy_difference': str(allcar_active_energy-old_energy),
          'all_CAR_mixed_trace_differences': [str(x) for x in differences],
          'curvature_margin': str(margin),
          'uniform_native_deficit_s3': decimal_outer(v0_lo, v0_hi),
          'short_cubic_tax': '9/332',
          'metric_cost_fixtures': metric_results,
          'scope': 'Exact finite supporting identities. Universal real exponents, '
                   'all flag counts, and all density quantifiers use proof.txt; '
                   'no original global sign or official acceptance is claimed.'}
print(json.dumps(result, indent=2))
