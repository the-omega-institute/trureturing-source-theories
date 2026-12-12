#!/usr/bin/env python3
"""Exact algebraic premises for append.txt; Python standard library only.
No file/network/source reads, writes, floating arithmetic, or solver packages.
Continuum, minimax, and implicit-function arguments remain in the prose proof.
"""
from fractions import Fraction as Q
from math import factorial


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def tr(a):
    return [list(r) for r in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def scale(a, c):
    return [[c*x for x in r] for r in a]


def sub(a, b):
    return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]


def inverse_det(a):
    n = len(a)
    w = [[Q(x) for x in r]+s for r, s in zip(a, eye(n))]
    det = Q(1)
    for j in range(n):
        k = next(k for k in range(j, n) if w[k][j])
        if k != j:
            w[k], w[j] = w[j], w[k]
            det = -det
        p = w[j][j]
        det *= p
        w[j] = [x/p for x in w[j]]
        for k in range(n):
            if k != j:
                p = w[k][j]
                w[k] = [x-p*y for x, y in zip(w[k], w[j])]
    return [r[n:] for r in w], det


def solve(a, r):
    return mul(inverse_det(a)[0], [[x] for x in r])


def dot(r, z):
    return sum(x*y[0] for x, y in zip(r, z))


def rowmul(r, a):
    return mul([r], a)[0]


E = eye(4)
L = [[Q(x) for x in r] for r in (
    ('24', '-17/2', '-7', '-17/2'),
    ('-17/2', '25087/1024', '-8191/1024', '-8'),
    ('-7', '-8191/1024', '23', '-8193/1024'),
    ('-17/2', '-8', '-8193/1024', '25089/1024'))]
u = [Q(0), Q(1), Q(-2), Q(1)]
U = [[E[i][j]-u[i]*u[j]/3 for j in range(4)] for i in range(4)]
raw = [Q(-3), Q(0), Q(1), Q(2)]
B, power = [], E
for j in range(7):
    B.append([x/factorial(j) for x in power[0]])
    power = mul(power, scale(L, -1))
F = [r+[Q(j == k) if j < 3 else Q(0) for k in range(3)]
     for j, r in enumerate(B)]
half = [x/2 for x in raw]+[Q(0)]*3
EPS = Q(1, 10000)
A = Q(573164707946037315623963)
B0 = Q(2009552547934699, 2009613929280000)
d2 = Q(2164184598595933436648951, 4419200735534879122391040000)
ds = Q(2303346771004751875, 2326091195337374957568)
d4 = Q(4456982046460854859959799, 4419187765167952295362560000)
dp = Q(1082088844277810211196663, 2209603610359171267952640000)
dm = Q(318355366887181560407441, 315655805713177777274880000)
assert 0 < dp < d2 < ds < dm < d4
assert mul(U, U) == E and rowmul(raw, U) == raw
assert rowmul([1]*4, U) == [1]*4 and U[0] == E[0]
for mat in (L, mul(mul(U, L), U)):
    assert mat == tr(mat) and all(sum(r) == 0 for r in mat)
    assert all(mat[i][j] < 0 for i in range(4) for j in range(4) if i != j)

# (H, zero coordinates, normal w, a3 numerator, a4 numerator, label, interval).
faces = {
    '+1': (1146391813892147697399799, (1, 4, 6, 7), (1, -3, 1, 1),
           -366375394087106772992, -106056956294419447808, E, ds, d4),
    '-1': (573192451925917341572087, (1, 2, 4, 7), (1, -1, -1, 1),
           -38750641921122631680, -39399459761994858496, U, ds, dm),
    '+2': (573206272006543370083337, (0, 1, 6, 7), (-1, -1, 1, 1),
           -616498862410845650944, -93915533302854320128, E, dp, ds),
    '-2': (1146405633972773725911049, (0, 1, 2, 7), (-1, -1, -1, 3),
           -944123614576829792256, -160573029835278909440, U, d2, ds),
}
values, chords = {}, {}
mp, mn = [Q(1)]*4+[Q(0)]*4, [Q(0)]*4+[Q(1)]*4
for name, (h, zeros, w, n3, n4, qi, lo, hi) in faces.items():
    a3, a4, r = Q(n3, h), Q(n4, h), A/(2*h)
    assert a3 < 0 and a4 < 0
    C = [r1+[-x for x in r1] for r1 in qi]
    M = [mp, mn, rowmul(B[3], C), rowmul(B[4], C)]
    M += [[Q(i == j) for j in range(8)] for i in zeros]
    inv, det = inverse_det(M)
    assert det != 0
    c = mul(inv, [[1], [1], [0], [0], [0], [0], [0], [0]])
    t = mul(inv, [[0], [0], [0], [-256], [0], [0], [0], [0]])
    chords[name] = (c, t)
    residual = rowmul([raw[k]/2-a3*B[3][k]-a4*B[4][k] for k in range(4)], qi)
    assert residual == [r*x for x in w]
    assert all(w[k] == max(w) for k in range(4) if k not in zeros)
    assert all(w[k] == min(w) for k in range(4) if k+4 not in zeros)
    assert all(w[k] < max(w) for k in range(4) if k in zeros)
    assert all(w[k] > min(w) for k in range(4) if k+4 in zeros)
    target = raw+[-x for x in raw]
    value = (dot(target, c)/2, dot(target, t)/2)
    assert value == (r*(max(w)-min(w)), -256*a4)
    values[name] = value
    for d in (lo, hi, (lo+hi)/2):
        z = [[x[0]+d*y[0]] for x, y in zip(c, t)]
        assert all(x[0] >= 0 for x in z)
        assert dot(mp, z) == dot(mn, z) == 1
        dz = mul(C, z)
        gains = [-dot(B[k], dz) for k in range(3)]
        assert abs(gains[0]) < Q(1, 20) and abs(gains[2]) < Q(1, 10)
        assert abs(gains[1]) <= EPS
        if d == (lo+hi)/2:
            assert abs(gains[1]) < EPS
            assert all(z[k][0] > 0 for k in range(8) if k not in zeros)
    if name == '-1':
        z = [[x[0]+dm*y[0]] for x, y in zip(c, t)]
        assert -dot(B[1], mul(C, z)) == EPS

expected = {
    '+1': (2*A, Q(27150580811371378638848)),
    '-1': (A, Q(10086261699070683774976)),
    '+2': (A, Q(24042376525530705952768)),
    '-2': (2*A, Q(41106695637831400816640)),
}
for name, nums in expected.items():
    assert values[name] == tuple(n/faces[name][0] for n in nums)
for first, den in ((True, 657103134672640049045617226107160603776817810513),
                   (False, 657126899656831533257728635632631624691379090513)):
    tag = '1' if first else '2'
    diff = tuple(x-y for x, y in zip(values['+'+tag], values['-'+tag]))
    assert diff == (-3*A*2303346771004751875/den, 3*A*2326091195337374957568/den)

def val(name, d):
    x, y = values[name]
    return x+y*d

beta = [Q(573164707946037315623963, 165529511628435358128),
        Q(-71411222521191989248, 1149510497419689987),
        Q(-17981061342697619456, 3448531492259069961)]
assert [sum(beta[k]*B[j][i] for k, j in enumerate((1, 3, 4))) for i in range(4)] == [x/2 for x in raw]
assert beta[0] > 0 and beta[2] < 0
values['0'] = (beta[0]*EPS, -256*beta[2])
assert values['0'] == (A/Q(1655295116284353581280000), Q(2209512817790683478753280000, 1655295116284353581280000))
for d in (Q(0), d2):
    temp = solve([[1]*4, B[1], B[3], B[4]], [0, EPS, 0, -256*d])
    nt = mul(U, temp)
    assert all(nt[i][0] < 0 for i in (0, 1, 2)) and 0 < nt[3][0] <= 1
    assert (nt[3][0] == 1) == (d == d2)
    pad = (1-nt[3][0])/4
    p = [[max(Q(0), x[0])+pad] for x in nt]
    v = [[max(Q(0), -x[0])+pad] for x in nt]
    assert sum(x[0] for x in p) == sum(x[0] for x in v) == 1
    assert sub(p, v) == nt
    assert abs(dot(B[0], temp)) < Q(1, 20)
    assert abs(dot(B[2], temp)) < Q(1, 10)
assert val('0', d2) == val('-2', d2)
assert val('0', dp) == val('+2', dp)
assert val('+1', d4) == B0
for sign in ('+', '-'):
    assert val(sign+'1', ds) == val(sign+'2', ds)
for d in (d2, ds):
    assert val('+2', d) <= val('-2', d)
for d in (ds, d4):
    assert val('-1', d) <= val('+1', d)

for qi, qj, a1, a3, bound in (
    (E, U, Q(-12346654699, 100480696464), Q(3276800, 2093347843), Q(1339705814174699, 2009613929280000)),
    (U, E, Q(50425692175, 100471554192), Q(-4849664, 2093157379), Q(53589755728487, 80377243353600))):
    br = [a1*x+a3*y for x, y in zip(B[1], B[3])]
    ri = [x-y for x, y in zip(raw, rowmul(br, qi))]
    rj = [-x+y for x, y in zip(raw, rowmul(br, qj))]
    hi, hj = max(ri)+EPS*max(0, -a1), max(rj)+EPS*max(0, a1)
    assert hi > 0 and hj > 0 and (hi+hj)/2 == bound < Q(7, 10)
assert Q(7, 10) < val('-2', d2) < val('+1', ds)

# Six-jet inverse and the three actual five-dimensional affine charts.
zd = [[E[i][j]-E[i][3] for j in range(3)] for i in range(4)]
D6 = [r+[Q(0)]*3 for r in zd]+[[Q(0)]*3+r for r in eye(3)]
inv, det = inverse_det(mul(F[:6], D6))
assert det == Q(1229684860946055183924101093, 138350580552821637120)
assert rowmul(rowmul(half, D6), inv) == [Q(0), Q(0), Q(0),
    Q(604628034559750138129912984005551, 10073578380870084066706236153856),
    Q(18634906514810295057524817920, 1229684860946055183924101093),
    Q(1467301652341855527997345280, 1229684860946055183924101093)]
for name, dirs, gain_indices, base_temp, base_gains, expected_det in (
    ('+1', [[E[i][0]-E[i][3], E[i][2]-E[i][3]] for i in range(4)], (0, 1, 2),
     [[E[i][3]-E[i][1]] for i in range(4)], [0, 0, 0], Q(-faces['+1'][0], 108086391056891904)),
    ('-2', mul(U, [[E[i][1]-E[i][0], E[i][1]-E[i][2]] for i in range(4)]), (0, 1, 2),
     mul(U, [[E[i][3]-E[i][1]] for i in range(4)]), [0, 0, 0], Q(faces['-2'][0], 108086391056891904)),
    ('0', zd, (0, 2), [[0]]*4, [0, -EPS, 0], Q(3448531492259069961, 1125899906842624))):
    n = len(dirs[0])
    D = [r+[Q(0)]*len(gain_indices) for r in dirs]
    D += [[Q(0)]*n+[Q(k == j) for j in gain_indices] for k in range(3)]
    inv, det = inverse_det(mul(F[:5], D))
    assert det == expected_det
    H = mul(D, inv)
    assert mul(F[:5], H) == eye(5)
    base = base_temp+[[Q(x)] for x in base_gains]
    gb = sub(base, mul(H, mul(F[:5], base)))
    assert mul(F[:5], gb) == [[0]]*5
    ah = rowmul(half, H)
    if name == '0':
        assert ah == [0, beta[0], 0, beta[1], beta[2]]
        k5 = dot(F[5], gb)
        assert k5 == Q(1147790301823959049, 3955342753382400000)
        assert -Q(5, 2)*beta[2]*k5 == Q(73486349869160416903168, 19427061449406873616875)
        residual = [half[i]-sum(beta[k]*F[j][i] for k, j in enumerate((1, 3, 4))) for i in range(7)]
        assert residual == [0, 0, 0, 0, 0, -beta[0], 0]
    else:
        h, _, _, n3, n4, *_ = faces[name]
        assert ah == [0, 0, 0, Q(n3, h), Q(n4, h)]

# Exact Q(sqrt(2)) arithmetic for contact/Jacobian certificates.
def add2(x, y):
    return (x[0]+y[0], x[1]+y[1])

def neg2(x):
    return (-x[0], -x[1])

def mul2(x, y):
    return (x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def pow2(x, k):
    r = (Q(1), Q(0))
    for _ in range(k):
        r = mul2(r, x)
    return r

def polyeval(coeff, x):
    r = (Q(0), Q(0))
    for c in reversed(coeff):
        r = add2(mul2(r, x), (Q(c), Q(0)))
    return r

nodes = [(Q(0), Q(0)), (Q(1, 2), Q(-1, 4)), (Q(1, 2), Q(0)),
         (Q(1, 2), Q(1, 4)), (Q(1), Q(0))]
c = [-1, 32, -160, 256, -128]
c1, c2 = [j*c[j] for j in range(1, 5)], [j*(j-1)*c[j] for j in range(2, 5)]
assert [polyeval(c, x) for x in nodes] == [(Q((-1)**(i+1)), Q(0)) for i in range(5)]
assert all(polyeval(c1, x) == (0, 0) for x in nodes[1:-1])
assert [polyeval(c2, x) for x in nodes[1:-1]] == [(-128, 0), (64, 0), (-128, 0)]
vdm = (Q(1), Q(0))
for i in range(5):
    for j in range(i):
        vdm = mul2(vdm, add2(nodes[i], neg2(nodes[j])))
assert mul2(vdm, (Q(128*64*128), Q(0))) == (0, 256)
assert tuple(-sum(x[j] for x in nodes) for j in range(2)) == (Q(-5, 2), 0)
extract = [16, -32, 32, -32, 16]
for k in range(5):
    moment = (Q(0), Q(0))
    for w, x in zip(extract, nodes):
        moment = add2(moment, mul2((Q(w), Q(0)), pow2(x, k)))
    assert moment == (Q(k == 4), Q(0))
print('ALL_EXACT_QUARTIC_PREMISES_PASSED')
