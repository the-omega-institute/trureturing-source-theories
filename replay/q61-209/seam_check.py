#!/usr/bin/env python3
"""Standalone exact audit of the ten-column seam box and eleven-column slice.
Only standard-library arithmetic and static certificates; no discovery code.
"""
from fractions import Fraction as F
from functools import total_ordering
from itertools import product
from pathlib import Path
import json
assert __debug__, 'Run with assertions enabled'

@total_ordering
class K:
    def __init__(self,p=0,q=0):
        if isinstance(p,K):self.p,self.q=p.p,p.q
        else:self.p,self.q=F(p),F(q)
    def __add__(self,x):
        x=K(x);return K(self.p+x.p,self.q+x.q)
    __radd__=__add__
    def __neg__(self):return K(-self.p,-self.q)
    def __sub__(self,x):return self+-K(x)
    def __rsub__(self,x):return K(x)+-self
    def __mul__(self,x):
        x=K(x);return K(self.p*x.p+2*self.q*x.q,self.p*x.q+self.q*x.p)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=K(x);d=x.p*x.p-2*x.q*x.q
        assert d
        return self*K(x.p/d,-x.q/d)
    def __eq__(self,x):
        x=K(x);return self.p==x.p and self.q==x.q
    def __lt__(self,x):
        s=self-K(x);p,q=s.p,s.q
        if p>=0 and q>=0:return False
        if p<=0 and q<=0:return p<0 or q<0
        return p*p>2*q*q if p<0 else p*p<2*q*q
    def rec(self):return [str(self.p),str(self.q)]

R=((0,1,1),(0,0,1),(0,1,0))
PERIOD=(1,4,0,4,1,4)
def critical(u,v,minus,swap):
    h=u-minus
    raw=((0,min(1,1-h),1),(-max(0,-h),0,1),(0,-v,0))
    ix=(0,2,1) if swap else (0,1,2)
    shift=(-h/3,2*h/3,-h/3)
    return [[raw[i][j]+shift[j] for j in ix] for i in ix]
def matrices(t,r,b,a):
    out=[critical(t,r,m,False) for m in (0,1)]+[critical(b,b+a,m,True) for m in (0,1)]
    out += [R,[[-1]*3 for _ in range(3)]]
    out += [[[x-10 for x in row] for row in critical(u,F(-1),m,swap)] for u,swap in ((t,False),(b,True)) for m in (0,1)]
    out += [[[x-10 for x in row] for row in R]]
    return out

def update(s,m):return tuple(min(x+m[i][j] for i,x in enumerate(s) if x is not None) for j in range(3))
def word(s,w,ms):
    for e in w:s=update(s,ms[e])
    return s

def potential(s,cs):return max(min(x+c[i] for i,x in enumerate(s) if x is not None) for c in cs)
def check_native(cs,dom,ms,rho):
    assert cs[0]==[0,0,0] or cs[0]==(0,0,0)
    assert max(x for c in cs for x in c)<=F(1,3)
    assert all(c[2]<0 for c in cs[1:])
    assert potential((0,0,0),cs)==0
    for j,c in enumerate(cs):
        for e in range(4):
            for i in range(3):
                value=min(ms[e][i][k]+R[k][ell]+c[ell] for k,ell in product(range(3),repeat=2))
                assert value<=rho+cs[dom[j][e]][i]
    return 12*len(cs)

# The rational box has angles in (0,1). Thus each literal entry for a fixed
# sign is affine, and every specified whole-path slack is affine, even though
# the unrestricted native minimum need not be affine. Vertex checks prove
# these PATH inequalities throughout the box; the proof uses monotonicity in a.
base=Path(__file__).parent
data=json.loads((base/'seam-box-certificate.json').read_text())
assert data['variables']==['1','t','r','b']
assert data['box']==[['7/10','17/24'],['7/20','3/8'],['471/1000','59/125']]
assert F(data['excess_base'])==F(-1,16)
assert len(data['columns'])==len(data['dominators_and_paths'])==10
verts=list(product(*(tuple(map(F,interval)) for interval in data['box'])))
path_checks=0;native_box_checks=0;fixtures=[]
for t,r,b in verts:
    cs=[[sum(F(coef)*x for coef,x in zip(coord,(1,t,r,b))) for coord in col] for col in data['columns']]
    ms=matrices(t,r,b,F(-1,16));rho=F(2,9)-t/3
    dom=[]
    for j,row in enumerate(data['dominators_and_paths']):
        assert len(row)==4
        dom.append([])
        for e,(target,paths) in enumerate(row):
            assert 0<=target<10 and len(paths)==3
            dom[-1].append(target)
            for i,(k,ell) in enumerate(paths):
                assert k in range(3) and ell in range(3)
                assert ms[e][i][k]+R[k][ell]+cs[j][ell]<=rho+cs[target][i]
                path_checks+=1
    native_box_checks+=check_native(cs,dom,ms,rho)
    fixtures.append((t,r,b,F(-1,16),cs,dom))
assert path_checks==960
# The slice certificate is verified with its fixed, static dominator table.
sl=json.loads((base/'seam-slice-certificate.json').read_text())
cs=[[K(*coord) for coord in col] for col in sl['columns']]
assert len(cs)==len(sl['dominators'])==11 and F(sl['base_excess'])==F(-1,8)
sqrt2=K(0,1);t,r,b=sqrt2/2,sqrt2/4,sqrt2/3
rho=K(F(2,9))-t/3
slice_checks=check_native(cs,sl['dominators'],matrices(t,r,b,K(F(-1,8))),rho)
for a in (K(F(-1,8)),K(F(-1,16)),K(0),K(F(1,8)),K(10)):
    fixtures.append((t,r,b,a,cs,sl['dominators']))
# A negative excess gives r_Y<b but r_Y>0. No above-angle map is used.
# Full literal game, potential and whole-period response checks use original
# costs directly; upper bounds do not rely on a>=0 or a finite core quotient.
horizon_comparisons=0;whole_paths=0
for t,r,b,a,cs,dom in fixtures:
    ms=matrices(t,r,b,a);tau=F(1,9)-t/6
    assert b+a>0
    check_native(cs,dom,ms,2*tau)
    seed=(0,t-r,1)
    assert word(seed,PERIOD,ms)==tuple(x+6*tau for x in seed)
    for path in product(range(3),repeat=7):
        score=sum(ms[e][path[k]][path[k+1]] for k,e in enumerate(PERIOD))
        assert score>=6*tau+seed[path[-1]]-seed[path[0]]
        whole_paths+=1
    for prep in ms[6:]:
        assert all(x<=-8 for row in prep for x in row)
        assert all(min(prep[i][k]+R[k][j] for k in range(3))<=-2 for i,j in product(range(3),repeat=2))
    roots=[(0,0,0)]+[tuple(0 if i==h else None for i in range(3)) for h in range(3)]
    def horizons(start,full):
        result=[[None]*4 for _ in range(6)]
        def visit(vertex,rows,n):
            for h,s in enumerate(rows):
                value=min(x for x in s if x is not None)
                if result[n][h] is None or value>result[n][h]:result[n][h]=value
            if n==5:return
            edges=([0,1,2,3,5]+list(range(6,11)) if full else [0,1,2,3,5]) if vertex==0 else [4]
            for e in edges:visit(0 if e in (4,5) else 1,[update(s,ms[e]) for s in rows],n+1)
        visit(start,roots,0);return result
    both=[]
    for start in (0,1):
        core=horizons(start,False);original=horizons(start,True)
        assert core==original;both.append(original)
    both.append([[max(both[0][n][h],both[1][n][h]) for h in range(4)] for n in range(6)])
    for result in both:
        for n,values in enumerate(result):
            for value in values:
                assert n*tau-5<=value<=n*tau+F(1,2)
                horizon_comparisons+=1
    for s in roots:
        assert 0<=potential(s,cs)<=F(1,3)
        for prefix in ([5],[4,5]):
            assert word(s,prefix,ms)==(-1,-1,-1)
            row=s
            for n,e in enumerate(tuple(prefix)+PERIOD*5,1):
                row=update(row,ms[e]);assert n*tau-5<=min(row)<=n*tau+F(1,2)
# The a=0 density uses 208.3's ORIGINAL hypotheses; positive density uses
# all of 208.4. Verify actual diagonal macros at both seam contacts.
d=t-r
assert d.q!=0 and 0<d<=b<1
ms=matrices(t,r,b,K(0))
seam_contacts=0
for x in (K(0),1-d):
    result=word((K(0),x,x),(0,4,2,4),ms);gain=-(t+b)/3
    assert result==tuple(y+gain for y in (K(0),x+d,x+d));seam_contacts+=1
for x in (1-d,K(1)):
    result=word((K(0),x,x),(1,4,2,4),ms);gain=(1-t-b)/3
    assert result==tuple(y+gain for y in (K(0),x+d-1,x+d-1));seam_contacts+=1
print(json.dumps({'status':'PASS','box_affine_path_vertex_checks':path_checks,'box_native_coordinate_checks':native_box_checks,
 'slice_pair_inequalities':44,'slice_coordinate_checks':slice_checks,'fixtures':len(fixtures),
 'whole_Bob_period_paths':whole_paths,'all_start_horizon_comparisons':horizon_comparisons,
 'seam_contact_checks':seam_contacts,'negative_excess_endpoints':['-1/16','-1/8'],
 'scope':'value and horizons on closed regions; density only under original 208.3 or all 208.4 hypotheses'},indent=2))
