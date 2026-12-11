#!/usr/bin/env python3
"""Independent exact audit of the proposed Theory V 209.

No supplied checker imports; Fraction coefficient algebra and a separately
expanded quadratic-field physical game. Run with Python 3, assertions enabled.
"""
from fractions import Fraction as F
from itertools import product
from functools import total_ordering
import json

assert __debug__, 'Assertions must be enabled'

# Affine polynomials in (1,t,r,b,a). Only scalar multiplication is used.
class Aff:
    def __init__(self, x=0):
        self.c = x.c if isinstance(x, Aff) else tuple(x) if isinstance(x, tuple) else (F(x),F(0),F(0),F(0),F(0))
    def __add__(self,x): return Aff(tuple(u+v for u,v in zip(self.c,Aff(x).c)))
    __radd__=__add__
    def __neg__(self): return Aff(tuple(-u for u in self.c))
    def __sub__(self,x): return self+-Aff(x)
    def __rsub__(self,x): return Aff(x)+-self
    def __mul__(self,x): return Aff(tuple(u*F(x) for u in self.c))
    __rmul__=__mul__
    def __truediv__(self,x): return self* (1/F(x))
    def val(self,p): return self.c[0]+sum(x*y for x,y in zip(self.c[1:],p))
    def substitute_a(self,x):
        return Aff(self.c[:-1]+(F(0),))+x*self.c[-1]
    def record(self): return [str(x) for x in self.c]

t,r,b,a=(Aff(tuple(F(i==j+1) for i in range(5))) for j in range(4))
vertices=list(product((F(7,10),F(17,24)),(F(7,20),F(3,8)),(F(9,20),F(1,2))))
floors=[2*(t-b)/3-F(1,9),t-F(2,3)]
# Expand separately for h=u and h=u-1; both angles lie strictly in (0,1).
def affine_critical(u,v,minus,swap=False):
    if minus:
        h=u-1
        raw=[[Aff(0),Aff(1),Aff(1)],[h,Aff(0),Aff(1)],[Aff(0),-v,Aff(0)]]
    else:
        h=u
        raw=[[Aff(0),1-u,Aff(1)],[Aff(0),Aff(0),Aff(1)],[Aff(0),-v,Aff(0)]]
    matrix=[[raw[i][j]+h*F((-1,2,-1)[j],3) for j in range(3)] for i in range(3)]
    ix=(0,2,1) if swap else (0,1,2)
    return [[matrix[i][j] for j in ix] for i in ix]

R=[[Aff(z) for z in row] for row in ((0,1,1),(0,0,1),(0,1,0))]
M=[affine_critical(t,r,False),affine_critical(t,r,True),affine_critical(b,b+a,False,True),affine_critical(b,b+a,True,True)]
C=[
 [Aff(0)]*3,
 [Aff(F(1,9)),t-F(8,9),t-r-F(8,9)],
 [F(1,9)+(t-b)/3,(t-b)/3-a-F(8,9),(t+2*b)/3-F(8,9)],
 [Aff(F(2,9)),2*t-F(16,9),2*t-r-F(16,9)],
 [F(2,9)+2*(t-b)/3-a,(2*t+b)/3-a-F(16,9),(2*t+4*b)/3-F(16,9)],
 [Aff(F(1,3)),3*t-F(8,3),3*t-r-F(8,3)]]
D=((0,1,0,2),(0,3,0,3),(0,0,0,4),(0,5,2,0),(0,0,0,0),(0,3,0,0))
P=[s.split() for s in (
 '00/00/00 00/00/10 00/20/00 00/20/00',
 '00/00/22 00/11/11 00/22/22 22/22/22',
 '01/11/11 11/11/11 01/11/01 01/22/22',
 '00/00/22 00/11/11 00/22/22 22/22/22',
 '01/11/11 11/11/11 01/11/01 01/22/22',
 '02/02/22 02/11/11 02/22/22 22/22/22')]
rho=F(2,9)-t/3
tau=rho/2
slacks=[];counts=[0,0,0];cert=[]
for j in range(6):
    for edge in range(4):
        for i,code in enumerate(P[j][edge].split('/')):
            k,ell=map(int,code)
            s=rho+C[D[j][edge]][i]-M[edge][i][k]-R[k][ell]-C[j][ell]
            assert s.c[-1]>=0
            if s.c[-1]==0:
                assert min(s.val(v+(0,)) for v in vertices)>=0
                support='independent';counts[0]+=1
            else:
                choices=[q for q,f in enumerate(floors) if min(s.substitute_a(f).val(v+(0,)) for v in vertices)>=0]
                assert choices,(j,edge,i,s.record())
                support='f'+str(choices[0]+1);counts[choices[0]+1]+=1
            slacks.append(s)
            cert.append({'column':j,'edge':edge,'source':i,'path':code,'coefficients':s.record(),'support':support})
assert counts==[46,25,1]
assert len(slacks)==72
assert set(s.c[-1] for s in slacks)=={F(0),F(1)}
assert slacks[2*12+2*3].c==(a-floors[0]).c
assert slacks[2*12+2*3+2].c==(a-floors[0]).c
assert slacks[4*12+3*3].c==(a-floors[1]).c
# Check the ancestor margin independently, without importing its affine data.
base=[s.substitute_a(Aff(F(1,15))) for s in slacks]
assert sum(all(c==0 for c in s.c) for s in base)==17
assert min(s.val(v+(0,)) for s in base if any(s.c) for v in vertices)==F(1,360)
# Exact bounds used in the raw-row potential for all unbounded a >= max(f1,f2).
for col in C:
    for x in col:
        assert x.c[-1]<=0
        assert max(x.substitute_a(floors[0]).val(v+(0,)) for v in vertices)<=F(1,3)
assert max(col[2].substitute_a(floors[0]).val(v+(0,)) for col in C[1:] for v in vertices)<0
assert max(f.val(v+(0,)) for f in floors for v in vertices)==F(11,180)
assert min(floors[1].val(v+(0,)) for v in vertices)==F(1,30)
assert all(-1<=tau.val(v+(0,))<=0 for v in vertices)
# At both active facets, all 72 PATH inequalities hold weakly at equality.
# Since each affine slack is increasing in a, the supporting floor proof above
# proves the entire graph of max(f1,f2), including its interior switching line.
facet_records=[]
for v in vertices:
    vals=[f.val(v+(0,)) for f in floors]; floor=max(vals)
    exact=[s.val(v+(floor,)) for s in slacks]
    assert min(exact)>=0
    facet_records.append({'t_r_b':[str(x) for x in v],'a':str(floor),'active_floors':[i+1 for i,x in enumerate(vals) if x==floor],'zero_path_slacks':sum(x==0 for x in exact)})
# Retain all native competitors at every physical eigenperiod edge.
seed=[Aff(0),t-r,Aff(1)]; row=seed[:]
branches=[(0,1,0)]*4+[(0,2,0),(0,1,0)]
physical=[1,4,0,4,1,4]
eigen_checks=0
for edge,branch in zip(physical,branches):
    matrix=R if edge==4 else M[edge]
    out=[]
    for j,i0 in enumerate(branch):
        chosen=row[i0]+matrix[i0][j]
        for i in range(3):
            s=row[i]+matrix[i][j]-chosen
            assert s.c[-1]==0
            assert all(s.val(v+(0,))>=0 for v in vertices)
            eigen_checks+=len(vertices)
        out.append(chosen)
    row=out
assert all((row[i]-seed[i]-6*tau).c==(F(0),)*5 for i in range(3))
assert eigen_checks==432
# All original preparations are bounded and dominated at the same duration.
prep=[]
for ang in (t,b):
    for minus in (False,True):
        prep.append([[x-10 for x in row] for row in affine_critical(ang,Aff(-1),minus,ang is b)])
prep.append([[x-10 for x in row] for row in R])
assert max(x.val(v+(0,)) for matrix in prep for row in matrix for x in row for v in vertices)<-8
assert min(x.val(v+(0,)) for matrix in M[:2] for row in matrix for x in row for v in vertices)>=-1
# Per-preparation two-edge dominance follows directly via R's diagonal.
assert all(R[j][j].c==(F(0),)*5 for j in range(3))
# Primitive adjacency squares, no implicit extra components.
for k in (4,9):
    adj=((1,k),(1,0))
    assert all(sum(adj[i][l]*adj[l][j] for l in range(2))>0 for i in range(2) for j in range(2))

@total_ordering
class Quad:
    """Exact real p + q sqrt(2), independently implemented."""
    def __init__(self,p=0,q=0):
        if isinstance(p,Quad): self.p,self.q=p.p,p.q
        else: self.p,self.q=F(p),F(q)
    def __add__(self,x):
        x=Quad(x);return Quad(self.p+x.p,self.q+x.q)
    __radd__=__add__
    def __neg__(self): return Quad(-self.p,-self.q)
    def __sub__(self,x): return self+-Quad(x)
    def __rsub__(self,x):return Quad(x)+-self
    def __mul__(self,x):
        x=Quad(x);return Quad(self.p*x.p+2*self.q*x.q,self.p*x.q+self.q*x.p)
    __rmul__=__mul__
    def __truediv__(self,x):
        x=Quad(x);den=x.p*x.p-2*x.q*x.q
        assert den!=0
        return self*Quad(x.p/den,-x.q/den)
    def __eq__(self,x):
        x=Quad(x);return (self.p,self.q)==(x.p,x.q)
    def __lt__(self,x):
        z=self-Quad(x);p,q=z.p,z.q
        if p>=0 and q>=0:return False
        if p<=0 and q<=0:return p<0 or q<0
        if p<0:return p*p>2*q*q
        return p*p<2*q*q
    def rec(self):return [str(self.p),str(self.q)]
    def __repr__(self):return str(self.rec())

# Literal matrices expand all nine costs, then permute complete rows/columns.
def game(tv,rv,bv,av):
    def axis(u,v,minus,swap):
        h=u-minus
        raw=[[Quad(0),min(Quad(1),1-h),Quad(1)],[-max(Quad(0),-h),Quad(0),Quad(1)],[Quad(0),-v,Quad(0)]]
        shift=(-h/3,2*h/3,-h/3)
        ix=(0,2,1) if swap else (0,1,2)
        return [[raw[i][j]+shift[j] for j in ix] for i in ix]
    ret=[[Quad(x) for x in row] for row in ((0,1,1),(0,0,1),(0,1,0))]
    mat=[axis(tv,rv,0,False),axis(tv,rv,1,False),axis(bv,bv+av,0,True),axis(bv,bv+av,1,True),ret,[[Quad(-1)]*3 for _ in range(3)]]
    mat.extend([[[x-10 for x in row] for row in axis(u,Quad(-1),minus,swap)] for u,swap in ((tv,False),(bv,True)) for minus in (0,1)])
    mat.append([[x-10 for x in row] for row in ret])
    assert len(mat)==11
    return mat

def step(row,mat):
    return tuple(min(x+mat[i][j] for i,x in enumerate(row) if x is not None) for j in range(3))
def play(row,word,mat):
    for edge in word:row=step(row,mat[edge])
    return row

def columns(tv,rv,bv,av):
    return [tuple(Quad(x.c[0])+x.c[1]*tv+x.c[2]*rv+x.c[3]*bv+x.c[4]*av for x in col) for col in C]
def potential(row,cols):return max(min(x+col[i] for i,x in enumerate(row) if x is not None) for col in cols)
def norm(row):
    s=min(row);return tuple(x-s for x in row),s

def horizons(mat,start,full,maxn):
    roots=[(Quad(0),)*3]+[tuple(Quad(0) if i==h else None for i in range(3)) for h in range(3)]
    best=[[None]*4 for _ in range(maxn+1)];words=0
    def dfs(vertex,rows,n):
        nonlocal words
        words+=1
        for h,row in enumerate(rows):
            score=min(x for x in row if x is not None)
            if best[n][h] is None or best[n][h]<score:best[n][h]=score
        if n==maxn:return
        for edge in ([0,1,2,3,5]+(list(range(6,11)) if full else [])) if vertex==0 else [4]:
            dfs(0 if edge in (4,5) else 1,[step(row,mat[edge]) for row in rows],n+1)
    dfs(start,roots,0)
    return best,words

# Every rational box corner at closed toll threshold; a switching-line fixture;
# both active affine facets; an unbounded-toll stress case; original K fixture;
# and a dense K fixture exactly ON the larger floor.
fixtures=[]
for v in vertices:
    fixtures.append(tuple(Quad(x) for x in v+(max(f.val(v+(0,)) for f in floors),)))
# f1=f2 iff 3t+6b=5. This is an interior point on that contact.
fixtures.append(tuple(Quad(x) for x in (F(141,200),F(37,100),F(577,1200),F(23,600))))
fixtures.append(tuple(Quad(x) for x in (F(7,10),F(7,20),F(9,20),F(100))))
root=Quad(0,1)
fixtures.append((root/2,root/4,root/3,Quad(F(1,8))))
dense=(root/2,Quad(F(37,100)),Quad(F(23,50)),root/3-F(94,225))
fixtures.append(dense)
whole_path_checks=0;word_count=0;horizon_count=0;density_records=[];contact_checks=0
for idx,(tv,rv,bv,av) in enumerate(fixtures):
    floor=max(2*(tv-bv)/3-F(1,9),tv-F(2,3))
    assert av>=floor
    vv=F(1,9)-tv/6
    mat=game(tv,rv,bv,av);cols=columns(tv,rv,bv,av)
    for prep_matrix in mat[6:]:
        assert all(x<=-8 for row in prep_matrix for x in row)
        assert all(min(prep_matrix[i][k]+mat[4][k][j] for k in range(3))<=-2
                   for i,j in product(range(3),repeat=2))
    assert all(x<=F(1,3) for col in cols for x in col)
    assert all(col[2]<0 for col in cols[1:])
    assert potential((Quad(0),)*3,cols)==0
    # Actual native minima independently check each column inequality.
    for j,col in enumerate(cols):
        for edge in range(4):
            for i in range(3):
                assert min(mat[edge][i][k]+mat[4][k][ell]+col[ell] for k,ell in product(range(3),repeat=2))<=2*vv+cols[D[j][edge]][i]
    seedv=(Quad(0),tv-rv,Quad(1))
    assert play(seedv,physical,mat)==tuple(x+6*vv for x in seedv)
    # Direct enumeration of ENTIRE Bob paths, independent of row recursion.
    costs=[[None]*3 for _ in range(3)]
    for path in product(range(3),repeat=7):
        score=sum((mat[edge][path[k]][path[k+1]] for k,edge in enumerate(physical)),Quad(0))
        i,j=path[0],path[-1]
        assert score>=6*vv+seedv[j]-seedv[i]
        if costs[i][j] is None or score<costs[i][j]:costs[i][j]=score
        whole_path_checks+=1
    assert tuple(min(seedv[i]+costs[i][j] for i in range(3)) for j in range(3))==tuple(x+6*vv for x in seedv)
    hs=[]
    for ast in (0,1):
        c,nc=horizons(mat,ast,False,5);o,no=horizons(mat,ast,True,5)
        assert c==o
        word_count+=nc+no;hs.append(o)
    hs.append([[max(hs[0][n][h],hs[1][n][h]) for h in range(4)] for n in range(6)])
    for start in hs:
        for n,values in enumerate(start):
            for x in values:
                assert n*vv-5<=x<=n*vv+F(1,2)
                horizon_count+=1
    # Literal resets and all fragments of 8 attaining periods, all starts.
    for bob in [(Quad(0),)*3]+[tuple(Quad(0) if i==h else None for i in range(3)) for h in range(3)]:
        for ast,prefix in ((0,[5]),(1,[4,5])):
            assert play(bob,prefix,mat)==(Quad(-1),)*3
            row=bob
            for n,edge in enumerate(prefix+physical*8,1):
                row=step(row,mat[edge])
                assert n*vv-5<=min(row)<=n*vv+F(1,2)
    ev=tv-rv-av;qv=1-tv
    if 0<ev<qv:
        # Both physical macro words at their contact, keeping 1 and t distinct.
        for z in (av,1-ev):
            output,gain=norm(play((Quad(0),z,z-av),[0,4,2,4],mat))
            assert output==(Quad(0),z+ev,z+ev-av) and gain==-(tv+bv)/3
            contact_checks+=1
        for z in (1-ev,Quad(1)):
            output,gain=norm(play((Quad(0),z,z-av),[1,4,0,4,2,4],mat))
            assert output==(Quad(0),z+ev-qv,z+ev-qv-av) and gain==(qv-tv-bv)/3
            contact_checks+=1
    if idx==len(fixtures)-1 or idx==len(fixtures)-2:
        assert 0<ev<qv and bv>=ev
        ratio=ev/qv;assert ratio.q!=0
        row,g=norm(play((Quad(0),)*3,[2,4],mat));z=av
        assert row==(Quad(0),z,z-av)
        entries=0
        while z<tv:
            row,g=norm(play(row,[0,4,2,4],mat));z+=ev;entries+=1
            assert row==(Quad(0),z,z-av)
            assert g==-(tv+bv)/3
        for _ in range(96):
            islong=z>=1-ev
            word=[1,4,0,4,2,4] if islong else [0,4,2,4]
            row,g=norm(play(row,word,mat))
            z+=ev-(qv if islong else 0)
            assert tv<=z<1 and row==(Quad(0),z,z-av)
            assert g==-(tv+bv)/3+(qv/3 if islong else 0)
        density_records.append({'fixture':idx,'at_toll_floor':av==floor,'ratio':ratio.rec(),'entry_macros':entries,'subsequent_macros':96})
    if idx==len(fixtures)-1:
        assert av==floor and ev/qv==Quad(F(193,450),F(343,900))
# A counterexample to blindly inheriting the ancestor's automatic dense range:
bad=(F(17,24),F(7,20),F(1,2));badfloor=max(f.val(bad+(0,)) for f in floors)
assert badfloor==F(1,24)
assert bad[0]-bad[1]-badfloor-(1-bad[0])==F(1,40)
# Exact closed value threshold comparisons, including equal algebraic input.
v=F(1,9)-root/12
assert v>=v and not v>=v+F(1,1000000) and v>=v-F(1,1000000)
tv,rv,bv,av=fixtures[-2]
ev=tv-rv-av;qv=1-tv
rotation=-(tv+bv-ev)/(3*(4+2*ev/qv))
assert rotation==Quad(F(5,918),F(-3,68))
assert v-rotation==Quad(F(97,918),F(-2,51)) and v>rotation
print(json.dumps({'status':'PASS','arithmetic':'exact Fraction coefficients and ordered Q(sqrt(2)); no supplied checker imports',
 'affine_path_slacks':72,'a_slope_classes':counts,'ancestor_nonzero_slack_floor':'1/360',
 'closed_floor_facets':facet_records,'physical_eigenperiod_vertex_comparisons':eigen_checks,
 'fixtures':len(fixtures),'whole_six_edge_Bob_paths':whole_path_checks,
 'original_core_horizons_per_fixture':[0,1,2,3,4,5],'all_start_horizon_bounds_checked':horizon_count,
 'Alice_prefixes_enumerated':word_count,'dense_fixtures':density_records,
 'literal_macro_endpoint_checks':contact_checks,
 'density_caveat':{'t_r_b':[str(x) for x in bad],'a':str(badfloor),'e_minus_q':'1/40'},
 'path_slack_certificate':cert},indent=2))
