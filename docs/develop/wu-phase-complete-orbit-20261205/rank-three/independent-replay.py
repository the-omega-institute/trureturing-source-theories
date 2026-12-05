#!/usr/bin/env python3
"""Independent rank-three audit; no import or execution of the author checker.

Exact symbolic physical identities, and a separate ternary rational partition.
Run from this audit directory.  Evidence files are written only here.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import sympy as S

R = S.Rational
r, c = S.symbols('r c', nonnegative=True)
af = R(765, 364)
f = af / 4
beta = (3-af)/2
gamma = R(9, 16388)
theta = R(71, 156)
lam = R(352, 91)
k = lambda u, v: (2*u-v)**2*(2*u+v)

# Literal physical CAR identity, in all sixteen real component variables.
e = S.Matrix([[0, 1], [0, 0]])
z = S.diag(1, -1)
jw = S.kronecker_product(e, S.eye(2))
jc = S.kronecker_product(z, e)
assert jw*jw.H+jw.H*jw == S.eye(4)
assert jc*jc.H+jc.H*jc == S.eye(4)
assert jw*jc+jc*jw == S.zeros(4)
assert jw.H*jc+jc*jw.H == S.zeros(4)
ab2 = lambda x: S.expand(x*S.conjugate(x))
vbl = []
for name in ('a', 'b', 'c', 'd', 'x', 'y', 'z', 't'):
    re, im = S.symbols(name+'_re '+name+'_im', real=True)
    vbl.append(re+S.I*im)
a,b,cc,d,x,y,zz,t = vbl
u, v = S.Matrix(vbl[:4]), S.Matrix(vbl[4:])
transition = sum(ab2((left.H*jump*right)[0])
                 for left,right in ((u,v),(v,u)) for jump in (jw,jc))
squares = (ab2(a*t-d*x-b*zz+cc*y)
           +ab2(S.conjugate(a)*x+S.conjugate(d)*t)
           +ab2(S.conjugate(b)*y+S.conjugate(cc)*zz))
assert S.expand((u.H*u)[0]*(v.H*v)[0]-transition-squares) == 0
print('PASS literal signed all-complex CAR identity (16 real variables)')
assert jc*jc.H == S.kronecker_product(S.eye(2),S.diag(1,0))
assert S.expand((ab2(a)+ab2(cc))*(ab2(b)+ab2(d))
                -ab2(S.conjugate(a)*b-S.conjugate(cc)*d)-ab2(a*d+cc*b)) == 0

# Physical mixed trace expansion.  The first index is target, not source.
roots = (r, S.Integer(1), c, S.Integer(0))
costs = S.Matrix(4,4,lambda i,j:k(roots[i],roots[j]))
mixed = S.Matrix(4,4,lambda i,j:256*roots[i]**2*roots[j]+16*roots[i]*roots[j]**2)
assert mixed[2,0] == 256*c**2*r+16*c*r**2
assert mixed[0,2] == 256*r**2*c+16*r*c**2
for i in range(4):
    for j in range(4):
        assert S.expand(8*roots[i]**3+roots[j]**3
                        -4*roots[i]**2*roots[j]-2*roots[i]*roots[j]**2
                        -costs[i,j]) == 0
        if i == j:
            assert S.expand(mixed[i,i]-272*roots[i]**3) == 0
assert S.factor(mixed[0,1]-mixed[1,0]) == 240*r*(r-1)
assert S.expand((256*c+16*c*c)*r**3-mixed[0,2]
                -16*c*r*(r-1)*(16*r+c*(r+1))) == 0
assert S.expand(mixed[2,0]-mixed[2,1]-16*c*(r-1)*(16*c+r+1)) == 0
qi = S.symbols('q1 q2 q3',real=True)
weights = [roots[i]**3/(1+r**3+c**3) for i in range(3)]
qactual = sum(weights[i]*qi[i] for i in range(3))
jensen = sum(weights[i]*qi[i]**2 for i in range(3))-qactual**2
jensen -= sum(weights[i]*weights[j]*(qi[i]-qi[j])**2
              for i in range(3) for j in range(i+1,3))
assert S.factor(jensen) == 0
xx, qq, bb = S.symbols('xx qq bb',real=True)
assert S.expand(bb*xx-272*qq**2+(272-bb)*qq**2-bb*(xx-qq**2)) == 0
assert S.expand(bb*xx-272*xx+(272-bb)*qq**2+(272-bb)*(xx-qq**2)) == 0
print('PASS physical diagonal square, cold exponent comparisons, Jensen and both row-credit branches')
W = S.Matrix(4,4,lambda i,j:S.Symbol('W_'+str(i)+str(j)))
degree = [sum(W[i,j]+W[j,i] for j in range(4)) for i in range(4)]
T = 1+r**3+c**3
dc = 4*gamma*(256*r*r+16*r)
mu1 = k(1,r)-af+dc
for small in (True,False):
    prices = (mu1, 0, beta*c**3 if small else 0, 0)
    sub = (af*r**3, af, af*c**3 if small else 0, 0)
    adjusted = S.Matrix(4,4,lambda i,j:costs[i,j]-sub[i]
                        +(dc if (i,j) in ((0,1),(1,0)) else 0))
    slacks = S.Matrix(4,4,lambda i,j:adjusted[i,j]-prices[i]-prices[j])
    assert S.expand(slacks[1,0]) == 0
    assert S.expand(slacks[0,1]-(r-1)*((7-af)*r*r+(5-af)*r+7-af)) == 0
    if small:
        assert S.expand(slacks[2,2]) == 0
    rowmass = sum(roots[i]**3*sum(W[i,j] for j in range(4))
                  for i in (range(3) if small else range(2)))
    raw = sum(costs[i,j]*W[i,j] for i in range(4) for j in range(4))
    paid = raw-k(1,r)-af*(rowmass-1)-dc*(1-W[0,1]-W[1,0])-prices[2]
    expansion = sum(slacks[i,j]*W[i,j] for i in range(4) for j in range(4))
    expansion += sum(prices[i]*(degree[i]-1) for i in range(4))
    assert S.expand(paid-expansion) == 0
print('PASS both warm raw dual/degree identities and directed coefficients')

# Independent exact endpoint comparisons justifying all sixteen slacks.
lo, hi, cut, cap = R(7,4), R(7,3), R(7,20), R(217,300)
assert S.factor(S.diff(k(1,r),r)) == (r-2)*(3*r+2)
assert max(k(1,lo),k(1,hi)) == R(13,27)
assert dc.subs(r,hi) == R(12880,4097)
assert dc.subs(r,2) == R(9504,4097)
assert R(13,27)-af+dc.subs(r,hi) < R(7,4)
assert (3-af)*lo**3 > R(7,2)
assert 5-af > 0
assert (2*R(169,100)**2-af)*lo**3 > R(7,4)+beta*cut**3
assert 2*(2-cap)**2-af > beta*cut**3
assert (8-af)*lo**3 > R(7,4) and lo**3 > R(7,4)
assert k(R(1,5),1)*lo**3 > R(7,4)+(af+beta)*cut**3
assert k(cut,1) > (af+beta)*cut**3
assert 8-af-beta > 0 and 1-beta > 0
kap = k(R(31,100),1)
assert R(13,27)-af+dc.subs(r,2) < kap*lo**3
assert R(7,4) < 8*kap
assert cap**3/(1+lo**3) < R(1,10)
assert 256*cap+16*cap**2 < 272
print('PASS inclusive warm slack endpoints in both regimes')

# Entropy field identity: log8, log9 and log cold ratio are kept independent.
L = S.symbols('L', nonnegative=True)
w,q,H,hh,log8,log9,logcold,log4096 = S.symbols('w q H hh log8 log9 logcold log4096')
vw = 1/(1+r**3)
original = -hh-(1-L)*H+log9-(1-w)*log8+logcold+q*log4096
decomposed = ((1-L)*(-H+log9-(1-vw)*log8)-hh
              +L*(log9-log8)+(w-(1-L)*vw)*log8+logcold+q*log4096)
assert S.factor(original-decomposed) == 0
assert 4*f/gamma-3823 == lam
assert 1-(R(255,1456)/R(9,28)) == theta
assert beta/4 == (3-af)/8
print('PASS full entropy identity, both low-mass charges, alpha ratio and cold field')

# Global localization, including the B-pairing radical comparison.
x = S.symbols('x', nonnegative=True)
fa = k(x,1)/(4*(1+x**3))
assert S.factor(S.diff(fa,x)-(2*x-1)*(2*x**3+3*x*x+12*x+2)/(4*(1+x**3)**2)) == 0
hstar = R(9477,1136000)
assert theta*hstar == R(243,64000)
assert hstar < R(1,96)
assert R(977,1000) > R(49,50)**2
assert R(184,1000) < R(43,100)**2
assert R(2,9)*(R(49,50)-R(43,100))**2 == R(121,1800) > hstar
for endpoint in (R(3,7),R(4,7)):
    assert R(977,1000)*fa.subs(x,endpoint) > hstar
assert (1+R(4,7)**3)/R(977,1000) < R(5,4)
assert R(23,1000)*R(5,4) < R(31,100)**3
# Directed square-root coercivity is a manifest nonnegative factor.
s,t = S.symbols('s t', nonnegative=True)
assert S.expand(9*(s*s-t*t)**2*(s*s+t*t)-8*(s**3-t**3)**2
                -(s-t)**4*(s*s+4*s*t+t*t)) == 0
print('PASS exhaustive localization, exact coercivity and all inclusive endpoint comparisons')

# This scalar evaluator uses a separate logarithm implementation, a decimal
# output grid, and ternary subdivisions (no dyadic log recurrence).
def series_log(value, n):
    assert value >= 1
    a = (value-1)/(value+1)
    partial = 2*sum((a**(2*j+1))/F(2*j+1) for j in range(n))
    tail = 2*a**(2*n+1)/((2*n+1)*(1-a*a))
    return partial, partial+tail

grid = 10**24
floor_grid = lambda value: F((value*grid).__floor__(),grid)
ceil_grid = lambda value: F((value*grid).__ceil__(),grid)
two = series_log(F(2),32)
ln2lo, ln2hi = floor_grid(two[0]), ceil_grid(two[1])
ln98hi = ceil_grid(series_log(F(9,8),16)[1])
lncoldhi = ceil_grid(series_log(F(4097,4096),8)[1])
alo, ahi = F(255,1456)/ln2hi, F(255,1456)/ln2lo
g, th, ell = F(9,16388), F(71,156), F(352,91)
fsmall = (3-F(765,364))/8-ahi*ln98hi
flarge = F(765,1456)+ahi*ln98hi
assert fsmall > 0

def loglower(value):
    assert value >= 1
    reduced = value
    exponent = 0
    while reduced >= 2:
        reduced /= 2
        exponent += 1
    return exponent*ln2lo+floor_grid(series_log(reduced,12)[0])

def lower(box, small):
    ra,rb,ca,cb = box
    tmin, tmax = 1+ra**3+ca**3, 1+rb**3+cb**3
    la = ca**3/(1+rb**3+ca**3)
    lb = cb**3/(1+ra**3+cb**3)
    ent = la*(1-la+loglower(1/la)) if la else F(0)
    d = F(0) if ra <= 2 <= rb else min(abs(ra-2),abs(rb-2))
    warm = th*d*d*(2+ra)/(4*tmax)
    cross = (256*cb**2*rb+16*cb*rb**2)/tmin
    credit = 272-256*cb-16*cb**2
    assert credit > 0 and 0 <= la <= lb < F(1,10)
    answer = (g-ahi*lncoldhi+warm+alo*ent
              +(fsmall*la if small else -flarge*lb)
              -g*cross-g*ell*ell/(4*credit))
    return floor_grid(answer)

threshold = F(1,100000)
leaves = []
statistics = []
for small,ca,cb in ((True,F(0),F(7,20)),(False,F(7,20),F(217,300))):
    root = (F(7,4),F(7,3),ca,cb)
    stack = [(root,0)]
    count, depthmax, area, minimum = 0,0,F(0),None
    while stack:
        box,depth = stack.pop()
        bound = lower(box,small)
        if bound > threshold:
            count += 1
            depthmax = max(depthmax,depth)
            minimum = bound if minimum is None else min(minimum,bound)
            area += (box[1]-box[0])*(box[3]-box[2])
            leaves.append(dict(small=small,box=list(map(str,box)),lower=str(bound)))
            continue
        assert depth < 28, (box,bound)
        ra,rb,cc,cd = box
        # Ternary partition along the longer absolute side. Its three closed
        # children exactly cover the parent and have disjoint interiors.
        if rb-ra >= cd-cc:
            step = (rb-ra)/3
            children = [(ra+i*step,ra+(i+1)*step,cc,cd) for i in range(3)]
        else:
            step = (cd-cc)/3
            children = [(ra,rb,cc+i*step,cc+(i+1)*step) for i in range(3)]
        assert sum((b-a)*(d-c) for a,b,c,d in children) == (rb-ra)*(cd-cc)
        stack.extend((child,depth+1) for child in children)
    assert area == (root[1]-root[0])*(root[3]-root[2])
    statistics.append(dict(small=small,c_interval=[str(ca),str(cb)],cells=count,
                           maximum_depth=depthmax,area=str(area),minimum_lower=str(minimum)))
    print('PASS independent ternary partition',json.dumps(statistics[-1],sort_keys=True))

Path('independent-cells.json').write_text(json.dumps(leaves,separators=(',',':'))+'\n')
Path('independent-statistics.json').write_text(json.dumps(statistics,indent=2)+'\n')
print('PASS independent exact scalar floor > 1/100000 on both closed rectangles')
print('cells sha256',hashlib.sha256(Path('independent-cells.json').read_bytes()).hexdigest())
