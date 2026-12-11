#!/usr/bin/env python3
"""Independent exact replay; no imported research replay, LP, float or network.

Run: python3 -B replay.py [--theory-repo PATH]
The continuum inequalities are proved in Theory manuscript section 29. This replay certifies
their symbolic algebra and reconstructs the actual physical graph separately.
"""
import argparse
import hashlib
import os
import subprocess
import json
import sys
from pathlib import Path
import sympy as S

ROOT = Path(__file__).resolve().parent
checks = []


def rat(expr):
    return S.cancel(S.together(expr))


def eq(name, left, right=0):
    residual = rat(left-right)
    assert residual == 0, (name, S.factor(residual))
    checks.append(name)


u, w = S.symbols('u w', positive=True)
k = S.symbols('k', nonnegative=True)
x, y = S.symbols('x y', nonnegative=True)
a, b = u**2, w**2
p, q = 1/a, 1/b                 # A=1; cubic scaling restores all A>0.
z = 1/(k+(u+w)**2)
X, Y = z*(1+2*w/u), z*(1+2*u/w)


def positive(name, expr):
    """Positive-coefficient rational certificate, including k=0."""
    n, d = S.fraction(S.cancel(expr))
    for pol in (n, d):
        terms = S.Poly(pol, u, w, k).terms()
        assert terms and all(c > 0 for _, c in terms), (name, pol)
        assert any(m[2] == 0 for m, _ in terms), (name, 'not strict at k=0')
    checks.append(name)


for name, expr in [('z', z), ('X-z', X-z), ('p-X', p-X),
                   ('Y-z', Y-z), ('q-Y', q-Y)]:
    positive(name, expr)
eq('threshold definition X', X, (1-(b+k)*z)/a)
eq('threshold definition Y', Y, (1-(a+k)*z)/b)
eq('middle rectangle product', (X-z)*(Y-z), 4*z*z)

# Derive the radial pairing from cumulative mass on each of three pieces.
fl = [(1-(a+k)*x)/b, (1-k*z-a*x)/b, (1-a*x)/(b+k)]
gl = [(1-(b+k)*y)/a, (1-k*z-b*y)/a, (1-b*y)/(a+k)]
xx, yy = [0, z, X, p], [0, z, Y, q]
for i in range(3):
    eq(f'f seam left {i}', fl[i].subs(x, xx[i]), yy[3-i])
    eq(f'f seam right {i}', fl[i].subs(x, xx[i+1]), yy[2-i])
    eq(f'inverse {i}', gl[2-i].subs(y, fl[i]), x)
    src = a+k if i == 0 else a
    dst = b+k if i == 2 else b
    eq(f'pushforward density {i}', -S.diff(fl[i], x)*dst, src)
    positive(f'strict decreasing f {i}', -S.diff(fl[i], x))


def primitives(fs, var, knots):
    middle = S.integrate(fs[1], var)
    middle += -z*z/2-middle.subs(var, z)
    low = S.integrate(fs[0], var)
    low += -z*z/2-low.subs(var, z)
    high = S.integrate(fs[2], var)
    high += middle.subs(var, knots[2])-high.subs(var, knots[2])
    return [S.cancel(t) for t in [low, middle, high]]


# Build both concave potentials independently, anchored at their zero thresholds.
hs, js = primitives(fl, x, xx), primitives(gl, y, yy)
Us = [2*h+x*x for h in hs]
Ws = [2*j+y*y for j in js]
hp, jq = hs[-1].subs(x, p), js[-1].subs(y, q)
Up, Wq = 2*hp+p*p, 2*jq+q*q
positive('strict hp', hp)
positive('strict jq', jq)
for i in range(3):
    eq(f'conjugate equality branch {i}',
       hs[i]+js[2-i].subs(y, fl[i]), x*fl[i])
    eq(f'U derivative {i}', S.diff(Us[i], x), 2*(x+fl[i]))
    eq(f'W derivative {i}', S.diff(Ws[i], y), 2*(y+gl[i]))
    for v in xx[i:i+2]:
        positive(f'U increasing endpoint {i} {v == xx[i]}',
                 S.diff(Us[i], x).subs(x, v))
eq('U zero', Us[0].subs(x, z))
eq('W zero', Ws[0].subs(y, z))
eq('endpoint conjugacy 1', hp+js[0].subs(y, 0))
eq('endpoint conjugacy 2', jq+hs[0].subs(x, 0))

# All nine ordered group rows: exact slack decompositions into the Fenchel
# gap, clipping gaps, nonnegative products, and strictly positive constants.
U, W, h, j, H, J, cu, cw, pp, qq = S.symbols('U W h j H J cu cw pp qq')
LM, LP = 2*H+pp**2/2, 2*J+qq**2/2
alpha = {'-': U-(2*H+pp**2), '+': 0, '0': cu}
beta = {'-': 0, '+': W-(2*J+qq**2), '0': cw}
price = {'-': -LM, '+': LP, '0': 0}
speed2 = {'-': pp**2, '+': qq**2, '0': 0}
F = (x+y)**2-U-W
decompositions = {
    '-+': F, '-0': F+W-cw, '0+': F+U-cu,
    '+-': (x+y)**2+2*H+2*J,
    '+0': (x+y)**2+2*J-cw,
    '0-': (x+y)**2+2*H-cu,
    '--': 2*(H-h)+2*x*y+y*y,
    '++': 2*(J-j)+2*x*y+x*x,
    '00': (x+y)**2-cu-cw,
}
for s in ['-', '+', '0']:
    for t in ['-', '+', '0']:
        slack = (x+y)**2-(speed2[s]+speed2[t])/2
        slack -= alpha[s]+beta[t]+price[t]-price[s]
        eq('ordered arc '+s+t, slack.subs({U:2*h+x*x, W:2*j+y*y}),
           decompositions[s+t].subs({U:2*h+x*x, W:2*j+y*y}))


def piece_integral(polys, var, knots):
    return rat(sum(rat(S.integrate(f, (var, l, r)))
                   for f, l, r in zip(polys, knots[:-1], knots[1:])))


radial = sum((a+k if i == 0 else a)*S.integrate(
    (x+fl[i])**2, (x, xx[i], xx[i+1])) for i in range(3))
primal = rat(radial-(p*p+q*q)/2)
closed = -(1/a**2+1/b**2)/6 + (k*(a+b)+(u+w)**4)/(3*a*b*(k+(u+w)**2)**2)
eq('independent three-branch radial integral', primal, closed)
print('primal and all ordered arc algebra passed', file=sys.stderr, flush=True)
dual = rat(a*piece_integral([t-Up for t in Us], x, xx))
dual += rat(b*piece_integral([t-Wq for t in Ws], y, yy))
dual += rat(k*(S.integrate(Us[0], (x, 0, z))+S.integrate(Ws[0], (y, 0, z))))
dual += Up-p*p/2+Wq-q*q/2
eq('integrated weak dual equals primal', dual, closed)
eq('no stationary endpoint', closed.subs(k, 0), -(p-q)**2/6)
eq('balanced reduction', closed.subs(w, u), -k*(k+6*a)/(3*a*a*(k+4*a)**2))
eq('large stationary first correction', S.limit(k*(closed+(1/a**2+1/b**2)/6), k, S.oo),
   (1/a+1/b)/3)
print('integrated dual and endpoint identities passed', file=sys.stderr, flush=True)

# Prefix insertion: speed constants cancel exactly, and the error is controlled
# by 0<=r,s<=1. This is independent of any equality-of-speed hypothesis.
v, delta, r, s = S.symbols('v delta r s', nonnegative=True)
t, vv = delta*s, v+delta*r
change = (x+t)**2+(vv+y)**2-(x+y)**2-v*v
eq('prefix insertion exact slack', change,
   2*(v-x)*y+2*delta*(x*s+(v+y)*r)+delta**2*(s*s+r*r))

# Preserve the finite-gap example independently, including its exact direct
# quantile cost and exact uniform-product inserted arc cost.
e = S.symbols('e', positive=True)
direct = (1-2*e)*(1-e)**2 + S.integrate(((1+x)/2)**2, (x,1-2*e,1))
direct -= (1+(1-e)**3+e**3)/2
eq('finite witness exact direct cost', direct, -e/2+3*e**2/2-4*e**3/3)
inserted = e*(S.Rational(1,25)+S.Rational(2,5)*e+S.Rational(7,6)*e*e
              -((1-e)**2+e*e)/2)
witness = -S.Rational(7,75)+e-S.Rational(7,10)*e*e+inserted
eq('finite witness exact competitor', witness,
   -S.Rational(7,75)+S.Rational(27,50)*e+S.Rational(7,10)*e*e+e**3/6)
upper = -S.Rational(7,75)+e+e*(S.Rational(1,5)+2*e)**2
eq('finite witness uniform upper endpoint', upper.subs(e,S.Rational(1,20)), -S.Rational(233,6000))
eq('finite witness uniform gap', -S.Rational(21,800)+S.Rational(233,6000), S.Rational(151,12000))

# Reconstruct q and the Neumann potential by solving the physical equations.
# No copied replay or manuscript flux formula supplies these linear solutions.
def actual_graph(params):
    nodes = ['a','b','i0','i1','i2','ta','tb']
    edges = []
    for i, val in enumerate(params):
        edges += [('a',f'i{i}',1+val,(1+val)/4),
                  ('b',f'i{i}',1-val,(1-val)/4),
                  (f'i{i}',f'i{i}',S.Integer(1),S.Rational(1,4))]
    edges += [('a','a',S.Rational(5,2),S.Rational(5,8)),
              ('b','b',S.Rational(5,2),S.Rational(5,8)),
              ('ta','a',S.Integer(1),S.Integer(1)),
              ('tb','b',S.Integer(1),S.Integer(1))]
    L = S.zeros(len(nodes)); ix = {n:i for i,n in enumerate(nodes)}
    for n,m,c,rho in edges:
        i,j = ix[n],ix[m]
        L[i,i] += c; L[j,j] += c; L[i,j] -= c; L[j,i] -= c
    interior = list(range(5))
    qv = list(L.extract(interior,interior).inv()*(-L.extract(interior,[5,6])*S.Matrix([1,-1])))+[S.Integer(1),S.Integer(-1)]
    load = S.zeros(len(nodes),1)
    for n,m,c,rho in edges:
        i,j=ix[n],ix[m]
        load[i] += rho*(2*qv[i]+qv[j])/6
        load[j] += rho*(qv[i]+2*qv[j])/6
    eq('actual Neumann compatibility '+str(params),sum(load))
    free=list(range(1,7))
    phiv=[S.Integer(0)]+list(L.extract(free,free).inv()*load.extract(free,[0]))
    M=sum(t[3] for t in edges)
    eq('actual total capacity '+str(params),M,S.Rational(11,2))
    fluxsum={n:0 for n in nodes}; hubs={f'i{i}':[] for i in range(3)}
    energy=0
    Z=S.symbols('Z')
    for n,m,c,rho in edges:
        i,j=ix[n],ix[m]; qi,qj=qv[i],qv[j]; diff=phiv[j]-phiv[i]
        ell=S.sqrt(rho/c); density=c*ell/M
        di=c/M*(diff+rho/c*(2*qi+qj)/6)
        dj=c/M*(-diff+rho/c*(qi+2*qj)/6)
        fluxsum[n] += di; fluxsum[m] += dj
        for node,d in [(n,di),(m,dj)]:
            if node in hubs:hubs[node].append((S.cancel(d/density),n==m))
        derivative=diff+rho/c*(qi*(S.Rational(1,2)-Z)+(qj-qi)*(S.Rational(1,6)-Z*Z/2))
        energy += c/M*S.integrate(derivative**2,(Z,0,1))
    for node,total in fluxsum.items():eq('actual tangent Kirchhoff '+node+' '+str(params),total)
    eq('actual tangent energy '+str(params), energy, S.Rational(137966227,518453760))
    for i,val in enumerate(params):
        values=hubs[f'i{i}']
        eq('hub a speed '+str(val),values[0][0],S.Rational(4075,3876)-S.Rational(925,816)*val)
        eq('hub b speed '+str(val),values[1][0],-S.Rational(4075,3876)-S.Rational(925,816)*val)
        for speed,loop in values[2:]:
            assert loop
            eq('hub loop speed '+str(val),speed,S.Rational(25,304)*val)


for values in [(S.Rational(4,5),-S.Rational(2,5),-S.Rational(2,5)),
               (S.Rational(44,65),-S.Rational(46,65),S.Rational(2,65)),
               (2*S.sqrt(3)/5,-2*S.sqrt(3)/5,S.Integer(0))]:
    actual_graph(values)
eq('uniform fast minus slow hub gap',S.Rational(4075,3876)-S.Rational(4,5)*(S.Rational(925,816)+S.Rational(25,304)),S.Rational(305,3876))
H=S.Rational(4075,3876)
eq('zero hub old exact coefficient', -S.Rational(4,27)*S.Rational(1,11)*H**3,
   -S.Rational(67667921875,4323622449168))

# Portable publication of the independent replay. The mathematical checks
# above are unchanged from the audited research replay, SHA-256
# 29c9b51a409f4b58b8cb76cc2269e7c5cc172bab0c6033277dd3089308757df9.
# Ordinary-proof inputs: kron/unequal-proof.txt SHA-256
# a4a7d9cba9296efec0e1fd67ac303137e54ac267d87032fe3b6d61be92888fc8;
# kron/one-way-criterion.txt SHA-256
# a1a73ad669182ccb0783b2c9dc136bed1389030b2807aa22f104ac45efda613f.
# Authorship: the separate kron proof line; independent audit and replay
# by the audit-kron-criterion-bc8bd5de-independent research line.
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--theory-repo', type=Path)
args=parser.parse_args()
source_pin_verified=False
if args.theory_repo is not None:
    raw=subprocess.check_output([
        'git','show','bc8bd5de3ba576c754c124339ae9de36fec9c7a2:'
        'docs/develop/theory/VANISHING_CENTER_MASS_STAR_TRANSPORT.md'],
        cwd=args.theory_repo,
        env=dict(os.environ,GIT_NO_LAZY_FETCH='1',GIT_OPTIONAL_LOCKS='0'))
    assert hashlib.sha256(raw).hexdigest()==(
        'fe100eaf64170968982888c3d293f756e198061dc9960b6e89fd6f2551d8f383')
    source_pin_verified=True
print(json.dumps({'status':'PASS','exact_checks':len(checks),'checks':checks,
                  'sympy':S.__version__, 'source_pin_verified':source_pin_verified,
                  'no_lp_floats_or_external_replay':True},indent=2))
