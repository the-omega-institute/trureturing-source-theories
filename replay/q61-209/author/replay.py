#!/usr/bin/env python3
"""Exact certificate for an optimized region inside Theory V section 208.

Run: python3 -B replay.py
Python standard library only. No network, files written, prior checker imports,
floating arithmetic, optimization oracle, or convergence stopping rule.
"""
from fractions import Fraction as F
from itertools import product
from functools import total_ordering
import json

assert __debug__, "Run with assertions enabled"

# Affine expressions in (1,t,r,b); beta is fixed, NOT the actual Y excess.
Z = (F(0),) * 4
def k(x): return (F(x),) + Z[1:]
def add(x, y): return tuple(a + b for a, b in zip(x, y))
def scale(x, q): return tuple(a * F(q) for a in x)
def sub(x, y): return add(x, scale(y, -1))
def at(x, p): return x[0] + sum(a*b for a, b in zip(x[1:], p))
t, r, b = [tuple(F(i == j+1) for i in range(4)) for j in range(3)]
one, beta = k(1), F(1, 15)
vertices = list(product(map(F, ['7/10', '17/24']),
                        map(F, ['7/20', '3/8']),
                        map(F, ['9/20', '1/2'])))
ar = [[k(x) for x in row] for row in ((0,1,1), (0,0,1), (0,1,0))]

def affine_matrix(angle, toll, minus, axis):
    h = sub(angle, k(minus))
    c = [[Z, sub(one, h) if not minus else one, one],
         [Z if not minus else h, Z, one], [Z, scale(toll, -1), Z]]
    m = [[add(c[i][j], scale(h, (F(-1,3), F(2,3), F(-1,3))[j]))
          for j in range(3)] for i in range(3)]
    ix = (0,1,2) if axis == 0 else (0,2,1)
    return [[m[i][j] for j in ix] for i in ix]

am = [affine_matrix(t, r, 0, 0), affine_matrix(t, r, 1, 0),
      affine_matrix(b, add(b, k(beta)), 0, 1),
      affine_matrix(b, add(b, k(beta)), 1, 1)]
rho = sub(k(F(2,9)), scale(t, F(1,3)))
def xc(n):
    z = sub(scale(t, n), k(F(8*n,9)))
    return [k(F(n,9)), z, sub(z,r)]
def yc(n):
    first = add(k(F(n,9)), scale(sub(t,b), F(n,3)))
    if n == 2: first = sub(first, k(beta))
    last = sub(add(scale(t,F(n,3)), scale(b,F(2*n,3))), k(F(8*n,9)))
    return [first, sub(last, add(b,k(beta))), last]
columns = [[Z,Z,Z], xc(1), yc(1), xc(2), yc(2), xc(3)]
dominators = [[0,1,0,2], [0,3,0,3], [0,0,0,4],
              [0,5,2,0], [0,0,0,0], [0,3,0,0]]
paths = '''00/00/00 00/00/10 00/20/00 00/20/00
00/00/22 00/11/11 00/22/22 22/22/22
01/11/11 11/11/11 01/11/01 01/22/22
00/00/22 00/11/11 00/22/22 22/22/22
01/11/11 11/11/11 01/11/01 01/22/22
02/02/22 02/11/11 02/22/22 22/22/22'''
paths = [line.split() for line in paths.splitlines()]
slacks = []
for j in range(6):
    for e in range(4):
        for i, code in enumerate(paths[j][e].split('/')):
            u, v = map(int, code)
            path_cost = add(add(am[e][i][u], ar[u][v]), columns[j][v])
            s = sub(add(rho, columns[dominators[j][e]][i]), path_cost)
            assert all(at(s,p) >= 0 for p in vertices), (j,e,i,s)
            slacks.append(s)
assert len(slacks) == 72
assert sum(s == Z for s in slacks) == 17
positive_floor = min(at(s,p) for s in slacks if s != Z for p in vertices)
assert positive_floor == F(1,360)
assert max(at(x,p) for c in columns for x in c for p in vertices) == F(1,3)
assert all(at(c[2],p) < 0 for c in columns[1:] for p in vertices)

# An attaining predecessor at every PHYSICAL edge, with all competitors.
branches = [(0,1,0)]*4 + [(0,2,0), (0,1,0)]
period = [1, 'R', 0, 'R', 1, 'R']
initial = [Z, sub(t,r), one]
row = initial[:]
eigen_checks = 0
for label, branch in zip(period, branches):
    mat = ar if label == 'R' else am[label]
    out = []
    for j, pred in enumerate(branch):
        candidates = [add(row[i],mat[i][j]) for i in range(3)]
        chosen = candidates[pred]
        for c in candidates:
            assert all(at(sub(c,chosen),p) >= 0 for p in vertices)
            eigen_checks += len(vertices)
        out.append(chosen)
    row = out
assert row == [add(x,scale(rho,3)) for x in initial]
assert eigen_checks == 432

# Independently implemented scalar arithmetic and literal physical matrices.
@total_ordering
class Q2:
    __slots__ = ('p','q')
    def __init__(self, p=0, q=0): self.p,self.q = F(p),F(q)
    @staticmethod
    def cast(x): return x if isinstance(x,Q2) else Q2(x)
    def __add__(self,x):
        x=self.cast(x); return Q2(self.p+x.p,self.q+x.q)
    __radd__=__add__
    def __neg__(self): return Q2(-self.p,-self.q)
    def __sub__(self,x): return self+-self.cast(x)
    def __rsub__(self,x): return self.cast(x)+-self
    def __mul__(self,x):
        x=self.cast(x)
        return Q2(self.p*x.p+2*self.q*x.q,self.p*x.q+self.q*x.p)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=self.cast(x); d=x.p*x.p-2*x.q*x.q
        assert d
        return self*Q2(x.p/d,-x.q/d)
    def sign(self):
        p,q=self.p,self.q
        if not q: return (p>0)-(p<0)
        if not p: return (q>0)-(q<0)
        if p>0 and q>0: return 1
        if p<0 and q<0: return -1
        z=p*p-2*q*q
        return ((z>0)-(z<0)) if p>0 else ((z<0)-(z>0))
    def __eq__(self,x):
        x=self.cast(x); return self.p==x.p and self.q==x.q
    def __lt__(self,x): return (self-self.cast(x)).sign()<0
    def __repr__(self): return f'({self.p})+({self.q})*sqrt(2)'
    def record(self): return [str(self.p),str(self.q)]

zero, root = Q2(), Q2(0,1)
tt, rr, bb, aa = root/2, root/4, root/3, Q2(F(1,8))
vv=bb+aa
tau=Q2(F(1,9))-tt/6
assert tau == Q2(F(1,9), F(-1,12))
assert Q2(F(7,10)) < tt < Q2(F(17,24))
assert Q2(F(7,20)) < rr < Q2(F(3,8))
assert Q2(F(9,20)) < bb < Q2(F(1,2))
assert aa > beta

def literal(angle,toll,minus,axis):
    h=angle-minus
    c=[[zero,min(Q2(1),1-h),Q2(1)],
       [-max(zero,-h),zero,Q2(1)], [zero,-toll,zero]]
    shift=(-h/3,2*h/3,-h/3)
    out=[[c[i][j]+shift[j] for j in range(3)] for i in range(3)]
    ix=(0,1,2) if axis==0 else (0,2,1)
    return [[out[i][j] for j in ix] for i in ix]

nr=[[Q2(x) for x in row] for row in ((0,1,1),(0,0,1),(0,1,0))]
nl=[[Q2(-1)]*3 for _ in range(3)]
matrices=[literal(tt,rr,0,0),literal(tt,rr,1,0),
          literal(bb,vv,0,1),literal(bb,vv,1,1),nr,nl]
preps=[[[x-10 for x in row] for row in literal(ang,Q2(-1),m,axis)]
       for axis,ang in enumerate((tt,bb)) for m in (0,1)]
preps.append([[x-10 for x in row] for row in nr])
matrices += preps
assert len(matrices)==11
def update(s,m):
    return tuple(min(s[i]+m[i][j] for i in range(3) if s[i] is not None)
                 for j in range(3))
def word(s,labels):
    for e in labels: s=update(s,matrices[e])
    return s
def normalize(s):
    g=min(s);return tuple(x-g for x in s),g

fixture_columns = [tuple(Q2(x[0])+x[1]*tt+x[2]*rr+x[3]*bb for x in c)
                   for c in columns]
def potential(s):
    return max(min(s[i]+c[i] for i in range(3) if s[i] is not None)
               for c in fixture_columns)
starts=[(zero,zero,zero)]+[tuple(zero if i==h else None for i in range(3))
                         for h in range(3)]
for c in fixture_columns:
    assert max(c)<=F(1,3)
assert potential(starts[0])==0
for c in fixture_columns:
    for e in range(4):
        native_column=[min(matrices[e][i][u]+nr[u][v]+c[v]
                           for u in range(3) for v in range(3)) for i in range(3)]
        j=fixture_columns.index(c)
        d=fixture_columns[dominators[j][e]]
        assert all(native_column[i]<=2*tau+d[i] for i in range(3))
assert all(x<=-8 for m in preps for row in m for x in row)

# Whole Bob paths for P, without row recursion and without boundary restarts.
physical_period=[1,4,0,4,1,4]
costs=[[None]*3 for _ in range(3)]
for bob in product(range(3),repeat=7):
    cost=sum((matrices[e][bob[k]][bob[k+1]]
              for k,e in enumerate(physical_period)),zero)
    i,j=bob[0],bob[-1]
    if costs[i][j] is None or cost<costs[i][j]:costs[i][j]=cost
seed=(zero,tt-rr,Q2(1))
assert all(costs[i][j]>=6*tau+seed[j]-seed[i]
           for i in range(3) for j in range(3))
assert tuple(min(seed[i]+costs[i][j] for i in range(3)) for j in range(3)) == \
       tuple(x+6*tau for x in seed)
assert word(seed,physical_period)==tuple(x+6*tau for x in seed)

# Literal original/core finite horizons, all eight elementary start roots.
# The free Alice start adds four further conventions by taking maxima AFTER
# each whole-word Bob minimum. None represents infinity in a singular row.
def horizons(full,alice_start,nmax=5):
    best=[[None]*4 for _ in range(nmax+1)]
    count=0
    def visit(vertex,rows,n):
        nonlocal count
        count+=1
        for h,s in enumerate(rows):
            score=min(x for x in s if x is not None)
            if best[n][h] is None or score>best[n][h]:best[n][h]=score
        if n==nmax:return
        choices=([5]+list(range(4))+(list(range(6,11)) if full else [])) \
                if vertex==0 else [4]
        for e in choices:
            target=0 if e in (4,5) else 1
            visit(target,[update(s,matrices[e]) for s in rows],n+1)
    visit(alice_start,starts,0)
    return best,count
hc={}; enumerated=0
for ast in range(2):
    core,nc=horizons(False,ast)
    full,nf=horizons(True,ast)
    assert core==full
    enumerated+=nc+nf;hc[ast]=full
    for n,values in enumerate(full):
        for value in values:
            assert n*tau-5<=value<=n*tau+F(1,2)
free_alice=[[max(hc[0][n][h],hc[1][n][h]) for h in range(4)]
            for n in range(6)]
for n,values in enumerate(free_alice):
    assert all(n*tau-5<=value<=n*tau+F(1,2) for value in values)

# Reach the actual positive-strip rotation and check complete physical macros.
d=tt-rr;e=d-aa;q=1-tt
assert 0<e<q and bb>e
assert e/q == Q2(F(1,4),F(3,8))  # irrational by its nonzero sqrt(2) coefficient
phase,g=normalize(word(starts[0],[2,4]))
assert phase==(zero,aa,zero)
z=aa;entry=0
while z<tt:
    out,h=normalize(word(phase,[0,4,2,4]))
    assert h==-(tt+bb)/3
    z=z+e;assert out==(zero,z,z-aa)
    phase=out;entry+=1
assert entry==3
longs=0
for _ in range(64):
    down=z>=1-e
    labels=[1,4,0,4,2,4] if down else [0,4,2,4]
    out,h=normalize(word(phase,labels))
    assert h==-(tt+bb)/3+(q/3 if down else 0)
    z=z+e-(q if down else 0)
    assert tt<=z<1 and out==(zero,z,z-aa)
    phase=out;longs+=down
rotation_rate=-(tt+bb-e)/(3*(4+2*e/q))
assert rotation_rate==Q2(F(5,918),F(-3,68))
gap=tau-rotation_rate
assert gap==Q2(F(97,918),F(-2,51)) and gap>0

report={
    'status':'PASS',
    'arithmetic':'Fraction affine expressions and ordered Q(sqrt(2)); no floats',
    'universal_certificate':{
        'rational_vertices':8,'columns':6,'pair_inequalities':24,
        'affine_path_slacks':72,'bellman_vertex_comparisons':576,
        'identically_zero_slacks':17,'minimum_nonzero_slack':str(positive_floor),
        'maximum_column_entry':'1/3','physical_eigenperiod_competitor_checks':eigen_checks},
    'fixture':{
        'theta_X':tt.record(),'r_X':rr.record(),'theta_Y':bb.record(),'r_Y':vv.record(),
        'optimized_value':tau.record(),
        'attaining_physical_period':['X-','R','X+','R','X-','R'],
        'whole_Bob_paths_checked':3**7,
        'start_conventions':12,'horizons_checked':[0,1,2,3,4,5],
        'original_core_horizon_comparisons':72,'Alice_prefixes_enumerated':enumerated,
        'dense_rotation_ratio':(e/q).record(),'entry_macro_count':entry,
        'physical_macros_checked':64,'long_macros':longs,
        'published_rotation_rate':rotation_rate.record(),'strict_optimized_gap':gap.record()},
    'scope':'Exact optimized value on the proved parameter region; general strip and unrestricted Q6.1 remain open.'}
print(json.dumps(report,indent=2,sort_keys=True))
