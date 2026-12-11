#!/usr/bin/env python3
"""Exact scalar replay for proof.txt. Standard library only; no optimizer.

Run with python3 -B replay.py. Prints JSON and writes nothing.
The universal assertions use the analytic arguments in proof.txt.
"""
from fractions import Fraction as Q
from itertools import product
import json

checks = []


def check(name, condition):
    assert condition, name
    checks.append(name)


def transpose(a):
    return list(map(list, zip(*a)))


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


I = [[Q(i == j) for j in range(4)] for i in range(4)]
O = [[Q(0) for j in range(4)] for i in range(4)]
Jw = [[Q(i == 0 and j == 2) + Q(i == 1 and j == 3)
       for j in range(4)] for i in range(4)]
Jc = [[Q(i == 0 and j == 1) - Q(i == 2 and j == 3)
       for j in range(4)] for i in range(4)]
for name, J in [('warm', Jw), ('cold', Jc)]:
    check(name + ' nilpotent', mul(J, J) == O)
    check(name + ' CAR normalization', add(mul(J, transpose(J)),
                                         mul(transpose(J), J)) == I)
check('literal CAR cross', add(mul(Jw, Jc), mul(Jc, Jw)) == O)
check('literal adjoint CAR cross',
      add(mul(Jw, transpose(Jc)), mul(transpose(Jc), Jw)) == O)

# Real-band coefficient and projection-bound arithmetic.
check('fourth root upper', Q(6, 5)**4 > 2)
check('warm fourth root lower', Q(5, 3)**4 < 8)
check('cube root upper', Q(29, 20)**3 > 3)
hw_bound = Q(136, 375)
check('warm h bound arithmetic', (Q(6, 5)**3 + 4*Q(6, 5))/18 == hw_bound)
hc_bound = Q(260, 4097)
cut_margin = Q(1, 4)-Q(5, 3)*(hw_bound/16+2*hc_bound)
check('expanded cut margin', cut_margin == Q(2527, 3687300))
check('expanded cut curvature', Q(2, 9)*cut_margin == Q(2527, 16592850))
check('expanded cut curvature exceeds 1/7000',
      Q(2527, 16592850) > Q(1, 7000))
check('ratio two fifths margin',
      Q(1, 4)-Q(55, 28)*2*hc_bound == Q(79, 114716))
B = Q(47, 270)+Q(252, 4097)
bell_gradient_lower = Q(9, 4)*(Q(19, 72)-Q(87, 80)*B)
check('Bell stationary exclusion margin',
      bell_gradient_lower == Q(226929, 13110400))
check('Bell derivative margin', bell_gradient_lower > Q(1, 100))
check('alpha fourth-exponent bound', Q(511, 1755) < Q(3, 10))

# A strict, attained enlargement of the previous cut domain.
c, z = Q(143, 145), Q(24, 145)
check('rational Bloch unit vector', c*c+z*z == 1)
warm_cuts = [2*z*z, 2, 2-2*z*z]
check('new fixture has an admitted cut', warm_cuts[0] < Q(1, 16))
check('no old warm cut in fixture', min(warm_cuts) > Q(1, 625))
check('no phase equatorial old tube', 2*(1-c) > Q(1, 10000))
check('new fixture spectral ratio', Q(5, 8) > Q(1, 2))

# Nonbinary example. Raw row vectors over Q[t]/(t^2-u) prove
# orthogonality before their positive normalizing square roots are used.
u = Q(43, 50)


def rm(x, y):
    return (x[0]*y[0]+u*x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def dot(x, y):
    terms = [rm(a, b) for a, b in zip(x, y)]
    return tuple(sum(v[k] for v in terms) for k in range(2))


one, zero, t = (Q(1), Q(0)), (Q(0), Q(0)), (Q(0), Q(1))
raw = [[one, one, t], [t, t, (Q(-2), Q(0))],
       [one, (Q(-1), Q(0)), zero]]
for i in range(3):
    for j in range(i):
        check('physical raw row orthogonality %d%d' % (i, j),
              dot(raw[i], raw[j]) == (0, 0))
check('physical raw row norms',
      [dot(x, x) for x in raw] == [(u+2, 0), (2*u+4, 0), (2, 0)])
a2 = [1/(u+2), 1/(u+2), u/(u+2), Q(0)]
b2 = [Q(1, 2), Q(1, 2), Q(0), Q(0)]
c2 = [u/(2*(u+2)), u/(2*(u+2)), 2/(u+2), Q(0)]
ww = [[a2[i]*b2[l] if l < 3 else c2[i]
       for l in range(4)] for i in range(4)]
wc = [[a2[i]*c2[l] if l < 3 else b2[i]
       for l in range(4)] for i in range(4)]
for name, W in [('warm', ww), ('cold', wc)]:
    check(name+' physical jump HS norm', sum(map(sum, W)) == 2)


def uniform_edges(Ww, Wc):
    return {(i, j): Q(1, 3)*(Ww[i][j]+Ww[j][i])
                    + Q(136, 4097)*(Wc[i][j]+Wc[j][i])
            for i in range(4) for j in range(i+1, 4)}


edges = uniform_edges(ww, wc)
expected = {(0, 1): Q(1774750, 14784627),
            (0, 2): Q(1766285, 29569254),
            (1, 2): Q(1766285, 29569254),
            (0, 3): Q(13795, 206778),
            (1, 3): Q(13795, 206778), (2, 3): Q(100, 429)}
check('nonbinary physical edge table', edges == expected)
f = [Q(1), Q(1), -Q(26, 25), -Q(24, 25)]
rf = sum(v*(f[i]-f[j])**2 for (i, j), v in edges.items())/sum(x*x for x in f)
check('nonbinary uniform Rayleigh fraction', rf == Q(4672154585, 18495568377))
cut_quotients = []
for mask in range(1, 8):
    A = {i for i in range(4) if (mask >> i) & 1}
    cut = sum(v for (i, j), v in edges.items() if (i in A) != (j in A))
    cut_quotients.append(4*cut/(len(A)*(4-len(A))))
cut_min = min(cut_quotients)
check('all seven cuts and exact minimum', cut_min == Q(3738970, 14784627))

# Genuine distinct masses, with rational cubic mixed monomials.
eps = Q(1, 10**6)
x = [1+i*eps for i in range(4)]
T = sum(v**3 for v in x)
p = [v**3/T for v in x]
lam = (1+3*eps)**3
check('distinct faithful spectrum', all(p[i] < p[i+1] for i in range(3)))
check('spectral ratio in Bell theorem', min(p)*3 > max(p))
check('mass comparison', all(1/(4*lam) <= v <= lam/4 for v in p))
check('mass distortion bound', lam*lam < Q(50001, 50000))


def variance(v):
    mean = sum(pi*fi for pi, fi in zip(p, v))
    return sum(pi*(fi-mean)**2 for pi, fi in zip(p, v))


def coefficients(Ww, Wc):
    out = [[Q(0) for l in range(4)] for i in range(4)]
    for zeta, root, W in [(8, 2, Ww), (4096, 16, Wc)]:
        for i, l in product(range(4), repeat=2):
            out[i][l] += ((root**2*x[i]**2*x[l]+root*x[i]*x[l]**2)
                          *W[i][l]/(2*(1+zeta)*T))
    return out


def rayleigh(v, cc):
    return sum(cc[i][l]*(v[i]-v[l])**2
               for i, l in product(range(4), repeat=2))/variance(v)


cc = coefficients(ww, wc)
rf_actual = rayleigh(f, cc)
check('actual nonbinary energy upper comparison', rf_actual <= lam*lam*rf)
alpha_lo, alpha_hi = Q(252669, 10**6), Q(252670, 10**6)
delta_s = Q(1, 10**6)
check('real interval nonbinary strict margin',
      alpha_lo-lam*lam*(rf+4*delta_s) > Q(1, 20000))
check('real interval all-cut strict margin',
      cut_min/(lam*lam)-(alpha_hi+delta_s) > Q(1, 5000))
check('negative curvature magnitude', Q(1251, 1250)/lam > 1)
for mask in range(1, 8):
    fi = [Q((mask >> i) & 1) for i in range(4)]
    check('actual binary cut %d passes' % mask,
          rayleigh(fi, cc) > alpha_hi+Q(1, 5000))

# Bell representation; 2 J in this basis is the integer matrix below.
Aw2 = [[0, 0, 1, -1], [0, 0, 1, -1],
       [1, -1, 0, 0], [1, -1, 0, 0]]
Ac2 = [[0, 0, 1, 1], [0, 0, 1, 1],
       [-1, 1, 0, 0], [1, -1, 0, 0]]
Braw = [[1, 1, 0, 0], [0, 0, 1, 1],
        [0, 0, 1, -1], [1, -1, 0, 0]]
check('Bell orthogonal realization',
      mul(transpose(Braw), Braw) == [[2*v for v in row] for row in I])
check('Bell literal warm transformation',
      mul(mul(transpose(Braw), Jw), Braw) == Aw2)
check('Bell literal cold transformation',
      mul(mul(transpose(Braw), Jc), Braw) == Ac2)
WBw = [[Q(v*v, 4) for v in row] for row in Aw2]
WBc = [[Q(v*v, 4) for v in row] for row in Ac2]
check('Bell warm and cold squared weights agree', WBw == WBc)
bell_warm_cuts = []
for mask in (3, 5, 9):
    bell_warm_cuts.append(sum(WBw[i][l] for i, l in product(range(4), repeat=2)
                               if ((mask >> i) & 1) != ((mask >> l) & 1)))
check('Bell rank-two cuts miss accepted region', sorted(bell_warm_cuts) == [1, 1, 2])
check('full spectral Bell obstruction on real band',
      1/(3*lam*lam)-Q(3, 10) > Q(3, 100))

# Independent multiplication of the native gradient's off-diagonal entry
# at s=3. Powers of T cancel, so these Fréchet products are rational.
dx = [[x[i] if i == j else Q(0) for j in range(4)] for i in range(4)]
dx2 = mul(dx, dx)
d1 = (x[0]-x[1])/(x[0]**3-x[1]**3)
d2 = (x[0]**2-x[1]**2)/(x[0]**3-x[1]**3)
gw, gc = Q(1, 4), Q(9, 4*4097)
qw, qc = 7*gw-Q(765, 1456), 4095*gc-Q(765, 364)
gradient_01 = (qw+qc)/2
for rawj, root, gamma in [(Aw2, 2, gw), (Ac2, 16, gc)]:
    J = [[Q(v, 2) for v in row] for row in rawj]
    Jt = transpose(J)
    A1 = mul(mul(J, dx), Jt)[0][1]
    A2 = mul(mul(Jt, dx2), J)[0][1]
    B1 = mul(mul(J, dx2), Jt)[0][1]
    B2 = mul(mul(Jt, dx), J)[0][1]
    gradient_01 -= gamma*root**2*(d2*A1+d1*A2)
    gradient_01 -= gamma*root*(d1*B1+d2*B2)
gradient_formula = ((qw+qc)/2-(2*gw+240*gc)
                    *(d2*(x[2]+x[3])-d1*(x[2]**2+x[3]**2))/4)
check('Bell native full gradient agrees with exact simplified formula',
      gradient_01 == gradient_formula)
check('Bell native gradient exceeds real-band uniform bound',
      gradient_01 > bell_gradient_lower)

# Strict rational logarithm bounds; binary scaling avoids a slow series.
def atanh_log(v, terms=16):
    y = (v-1)/(v+1)
    assert 0 <= y <= Q(1, 3)
    lo = sum(2*y**(2*k+1)/(2*k+1) for k in range(terms))
    tail = 2*y**(2*terms+1)/((2*terms+1)*(1-y*y))
    return lo, lo+tail


log2 = atanh_log(Q(2))


def log_interval(v):
    k = 0
    while v < 1:
        v *= 2
        k -= 1
    while v >= 2:
        v /= 2
        k += 1
    a, b = atanh_log(v)
    return ((a+k*log2[0], b+k*log2[1]) if k >= 0
            else (a+k*log2[1], b+k*log2[0]))


alpha = (Q(255, 1456)/log2[1], Q(255, 1456)/log2[0])
check('certified alpha enclosure', alpha_lo < alpha[0] < alpha[1] < alpha_hi)


def native_deficit_interval(Ww, Wc):
    energy = Q(0)
    for zeta, root, W in [(8, 2, Ww), (4096, 16, Wc)]:
        gamma = Q(9, 4*(1+zeta))
        energy += sum(gamma*(zeta*x[i]**3+x[l]**3
                                -root**2*x[i]**2*x[l]-root*x[i]*x[l]**2)
                      *W[i][l]/T for i, l in product(range(4), repeat=2))
    entropy = [Q(0), Q(0)]
    for pi in p:
        lp = log_interval(pi)
        entropy[0] += pi*lp[0]
        entropy[1] += pi*lp[1]
    nw = sum(p[l]*sum(Ww[i][l] for i in range(4)) for l in range(4))
    nc = sum(p[l]*sum(Wc[i][l] for i in range(4)) for l in range(4))
    field = 3*nw+12*nc
    ld = log_interval(Q(36873))
    rel_lo = entropy[0]+ld[0]-field*log2[1]
    rel_hi = entropy[1]+ld[1]-field*log2[0]
    assert rel_lo > 0
    return energy-alpha[1]*rel_hi, energy-alpha[0]*rel_lo


for name, Ww, Wc in [('nonbinary', ww, wc), ('Bell', WBw, WBc)]:
    lo, hi = native_deficit_interval(Ww, Wc)
    check(name+' original deficit strictly positive', Q(43, 100) < lo < hi < Q(9, 20))

print(json.dumps({
    'status': 'pass', 'checks_passed': len(checks),
    'checks': checks,
    'cut_warm_threshold': '1/4',
    'cut_curvature_upper': '-2527/16592850',
    'Bell_gradient_01_lower': str(bell_gradient_lower),
    'Bell_sector_ratio_lower': '1/3',
    'real_exponent_band': ['3', '4'],
    'nonbinary_real_band': ['3', '3000001/1000000'],
    'nonbinary_uniform_Rayleigh': str(rf),
    'nonbinary_all_binary_cut_min': str(cut_min),
    'nonbinary_curvature_upper': '-1/20000',
    'nonbinary_binary_Rayleigh_excess_lower': '1/5000',
    'Bell_spectral_Hessian_over_variance_lower': '3/100',
    'native_deficit_enclosures_at_s3': {
        'nonbinary': ['43/100', '9/20'], 'Bell': ['43/100', '9/20']},
    'scope': 'Exact arithmetic support for analytic proof; no optimizer or sign certificate on all states.'
}, indent=2))
