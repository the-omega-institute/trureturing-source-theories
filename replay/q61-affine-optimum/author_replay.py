"""Standalone exact replay: open two-below chamber optimized value.
Standard library only. Run python3 -B replay.py; no files are written.
All comparisons use rational arithmetic in the positive Q(sqrt(2)) embedding.
Affine coefficients are in order (1,t,r,b,v). The finite certificate is
frozen below; no reachability search or long word enumeration is performed.
"""
from fractions import Fraction as F
from dataclasses import dataclass
from functools import total_ordering
import json
import hashlib
from pathlib import Path
assert __debug__, "Assertions must be enabled"
@total_ordering
@dataclass(frozen=True)
class K:
 a:F=F(0);b:F=F(0)
 def __post_init__(self):object.__setattr__(self,'a',F(self.a));object.__setattr__(self,'b',F(self.b))
 @staticmethod
 def of(x):return x if isinstance(x,K) else K(x)
 def __add__(self,x):x=K.of(x);return K(self.a+x.a,self.b+x.b)
 __radd__=__add__
 def __neg__(self):return K(-self.a,-self.b)
 def __sub__(self,x):return self+-K.of(x)
 def __rsub__(self,x):return K.of(x)+-self
 def __mul__(self,x):x=K.of(x);return K(self.a*x.a+2*self.b*x.b,self.a*x.b+self.b*x.a)
 __rmul__=__mul__
 def __truediv__(self,x):x=K.of(x);n=x.a*x.a-2*x.b*x.b;return K((self.a*x.a-2*self.b*x.b)/n,(self.b*x.a-self.a*x.b)/n)
 def __eq__(self,x):
  if not isinstance(x,(K,int,F)):return False
  x=K.of(x);return self.a==x.a and self.b==x.b
 def __lt__(self,x):
  z=self-K.of(x);a,b=z.a,z.b
  if not a:return b<0
  if not b:return a<0
  if (a<0)==(b<0):return a<0
  return a*a<2*b*b if a>0 else a*a>2*b*b
 def __str__(self):return str(self.a)+'+('+str(self.b)+')sqrt2'
 def approx(self):return float(self.a)+float(self.b)*2**.5
# All affine forms have order (1,t,r,b,v).
def aff(x):return x if isinstance(x,tuple) else (F(x),F(0),F(0),F(0),F(0))
def add(a,b):return tuple(x+y for x,y in zip(aff(a),aff(b)))
def neg(a):return tuple(-x for x in aff(a))
def sub(a,b):return add(a,neg(b))
def scale(a,k):return tuple(x*F(k) for x in aff(a))
z=aff(0);one=aff(1);t=(F(0),F(1),F(0),F(0),F(0));r=(F(0),F(0),F(1),F(0),F(0));b=(F(0),F(0),F(0),F(1),F(0));v=(F(0),F(0),F(0),F(0),F(1))
fixture=(K(1),K(F(1,4),F(2,15)),K(F(1,5)),K(F(1,2),F(1,5)),K(F(1,25)))
def ev(a):return sum((u*x for u,x in zip(aff(a),fixture)),K())
def best(a):return min(a,key=ev)
R=tuple(tuple(aff(x) for x in row) for row in ((0,1,1),(0,0,1),(0,1,0)))
def matrix(theta,toll,minus,swap=False):
 h=sub(theta,minus);c=((z,one if minus else sub(1,theta),one),(sub(theta,1) if minus else z,z,one),(z,neg(toll),z));sh=(scale(h,F(-1,3)),scale(h,F(2,3)),scale(h,F(-1,3)))
 a=tuple(tuple(add(c[i][j],sh[j]) for j in range(3)) for i in range(3))
 if swap:a=tuple(tuple(a[i][j] for j in (0,2,1)) for i in (0,2,1))
 return a
M={e:matrix(th,to,sg,sw) for e,th,to,sg,sw in [('x',t,r,0,False),('X',t,r,1,False),('y',b,v,0,True),('Y',b,v,1,True)]}
def prod(a,bb):return tuple(tuple(best([add(a[i][k],bb[k][j]) for k in range(3)]) for j in range(3)) for i in range(3))
A={e:prod(a,R) for e,a in M.items()}
def col(a,c):return tuple(best([add(a[i][j],c[j]) for j in range(3)]) for i in range(3))
lam=scale(sub(18,scale(b,23)),F(1,69))
COLUMN_DATA = [[['1/3', '0', '0', '0', '0'], ['-56/3', '0', '0', '23', '-1'], ['-56/3', '0', '0', '23', '0']], [['22/69', '0', '0', '0', '0'], ['-530/69', '0', '0', '9', '-1'], ['-530/69', '0', '0', '9', '0']], [['7/23', '0', '0', '0', '0'], ['-177/23', '0', '0', '9', '-1'], ['-338/23', '0', '0', '18', '0']], [['-172/69', '8/3', '-1', '7/3', '0'], ['-310/69', '14/3', '0', '7/3', '0'], ['-310/69', '14/3', '-1', '7/3', '0']], [['20/69', '0', '0', '0', '0'], ['-256/69', '0', '0', '4', '-1'], ['-256/69', '0', '0', '4', '0']], [['19/69', '0', '0', '0', '0'], ['-533/69', '0', '0', '9', '-1'], ['-740/69', '0', '0', '13', '0']], [['-7/23', '-5/3', '0', '5/3', '0'], ['-76/23', '10/3', '0', '5/3', '0'], ['-76/23', '10/3', '-1', '5/3', '0']], [['6/23', '0', '0', '0', '0'], ['-178/23', '0', '0', '9', '-1'], ['-408/23', '0', '0', '22', '0']], [['17/69', '0', '0', '0', '0'], ['-259/69', '0', '0', '4', '-1'], ['-466/69', '0', '0', '8', '0']], [['16/69', '0', '0', '0', '0'], ['-536/69', '0', '0', '9', '-1'], ['-950/69', '0', '0', '17', '0']], [['-8/69', '-1', '0', '1', '0'], ['-146/69', '2', '0', '1', '0'], ['-146/69', '2', '-1', '1', '0']], [['5/23', '0', '0', '0', '0'], ['-64/23', '0', '0', '3', '-1'], ['-64/23', '0', '0', '3', '0']], [['14/69', '0', '0', '0', '0'], ['-538/69', '0', '0', '9', '-1'], ['-676/69', '0', '0', '12', '0']], [['13/69', '0', '0', '0', '0'], ['-539/69', '0', '0', '9', '-1'], ['-1160/69', '0', '0', '21', '0']], [['5/69', '-1/3', '0', '1/3', '0'], ['-64/69', '2/3', '0', '1/3', '0'], ['-64/69', '2/3', '-1', '1/3', '0']], [['4/23', '0', '0', '0', '0'], ['-88/23', '0', '0', '4', '-1'], ['-134/23', '0', '0', '7', '0']], [['11/69', '0', '0', '0', '0'], ['-541/69', '0', '0', '9', '-1'], ['-886/69', '0', '0', '16', '0']], [['10/69', '0', '0', '0', '0'], ['-128/69', '0', '0', '2', '-1'], ['-128/69', '0', '0', '2', '0']], [['2/69', '-1/3', '0', '1/3', '0'], ['-274/69', '2/3', '0', '13/3', '-1'], ['-274/69', '-1/3', '0', '13/3', '0']], [['3/23', '0', '0', '0', '0'], ['-181/23', '0', '0', '9', '-1'], ['-204/23', '0', '0', '11', '0']], [['-59/23', '3', '-1', '2', '0'], ['-82/23', '4', '0', '2', '0'], ['-82/23', '3', '-1', '2', '0']], [['8/69', '0', '0', '0', '0'], ['-544/69', '0', '0', '9', '-1'], ['-1096/69', '0', '0', '20', '0']], [['7/69', '0', '0', '0', '0'], ['-269/69', '0', '0', '4', '-1'], ['-338/69', '0', '0', '6', '0']], [['2/23', '0', '0', '0', '0'], ['-182/23', '0', '0', '9', '-1'], ['-274/23', '0', '0', '15', '0']], [['-26/69', '-4/3', '0', '4/3', '0'], ['-164/69', '8/3', '0', '4/3', '0'], ['-164/69', '5/3', '-1', '4/3', '0']], [['5/69', '0', '0', '0', '0'], ['-64/69', '0', '0', '1', '-1'], ['-64/69', '0', '0', '1', '0']], [['-1/23', '-1/3', '0', '1/3', '0'], ['-70/23', '2/3', '0', '10/3', '-1'], ['-70/23', '-1/3', '0', '10/3', '0']], [['4/69', '0', '0', '0', '0'], ['-548/69', '0', '0', '9', '-1'], ['-548/69', '0', '0', '10', '0']], [['1/23', '0', '0', '0', '0'], ['-183/23', '0', '0', '9', '-1'], ['-344/23', '0', '0', '19', '0']], [['-13/69', '-2/3', '0', '2/3', '0'], ['-82/69', '4/3', '0', '2/3', '0'], ['-82/69', '1/3', '-1', '2/3', '0']], [['2/69', '0', '0', '0', '0'], ['-274/69', '0', '0', '4', '-1'], ['-274/69', '0', '0', '5', '0']], [['1/69', '0', '0', '0', '0'], ['-551/69', '0', '0', '9', '-1'], ['-758/69', '0', '0', '14', '0']], [['0', '0', '0', '0', '0'], ['0', '0', '0', '0', '0'], ['0', '0', '0', '0', '0']]]
TRANSITION_DATA = [(0, 'x', 14, ['00', '11', '22']), (0, 'X', 0, ['11', '11', '11']), (0, 'y', 27, ['01', '11', '22']), (0, 'Y', 0, ['22', '22', '22']), (1, 'x', 14, ['00', '11', '22']), (1, 'X', 0, ['11', '11', '11']), (1, 'y', 27, ['00', '11', '22']), (1, 'Y', 0, ['22', '22', '22']), (2, 'x', 14, ['00', '11', '22']), (2, 'X', 0, ['11', '11', '11']), (2, 'y', 28, ['00', '11', '22']), (2, 'Y', 0, ['22', '22', '22']), (3, 'x', 18, ['02', '11', '22']), (3, 'X', 0, ['11', '11', '11']), (3, 'y', 17, ['02', '11', '22']), (3, 'Y', 0, ['22', '22', '22']), (4, 'x', 18, ['00', '11', '22']), (4, 'X', 0, ['11', '11', '11']), (4, 'y', 30, ['00', '11', '22']), (4, 'Y', 0, ['22', '22', '22']), (5, 'x', 14, ['00', '11', '22']), (5, 'X', 0, ['11', '11', '11']), (5, 'y', 31, ['00', '11', '22']), (5, 'Y', 0, ['22', '22', '22']), (6, 'x', 20, ['02', '11', '22']), (6, 'X', 0, ['11', '11', '11']), (6, 'y', 25, ['02', '11', '22']), (6, 'Y', 0, ['22', '22', '22']), (7, 'x', 14, ['00', '11', '22']), (7, 'X', 0, ['11', '11', '11']), (7, 'y', 32, ['00', '00', '00']), (7, 'Y', 0, ['00', '22', '22']), (8, 'x', 17, ['00', '11', '22']), (8, 'X', 0, ['11', '11', '11']), (8, 'y', 32, ['00', '11', '00']), (8, 'Y', 1, ['00', '22', '22']), (9, 'x', 10, ['00', '11', '11']), (9, 'X', 0, ['11', '11', '11']), (9, 'y', 31, ['00', '11', '00']), (9, 'Y', 2, ['00', '11', '22']), (10, 'x', 24, ['00', '11', '22']), (10, 'X', 0, ['11', '11', '11']), (10, 'y', 32, ['00', '11', '22']), (10, 'Y', 0, ['22', '22', '22']), (11, 'x', 26, ['00', '11', '22']), (11, 'X', 0, ['11', '11', '11']), (11, 'y', 32, ['00', '11', '00']), (11, 'Y', 4, ['00', '22', '22']), (12, 'x', 10, ['00', '11', '11']), (12, 'X', 0, ['11', '11', '11']), (12, 'y', 30, ['00', '11', '00']), (12, 'Y', 5, ['00', '11', '22']), (13, 'x', 10, ['00', '11', '11']), (13, 'X', 0, ['11', '11', '11']), (13, 'y', 30, ['00', '11', '00']), (13, 'Y', 7, ['00', '11', '22']), (14, 'x', 29, ['00', '11', '22']), (14, 'X', 0, ['11', '11', '11']), (14, 'y', 32, ['00', '11', '00']), (14, 'Y', 0, ['00', '22', '22']), (15, 'x', 14, ['00', '11', '11']), (15, 'X', 0, ['11', '11', '11']), (15, 'y', 28, ['00', '11', '00']), (15, 'Y', 8, ['00', '11', '22']), (16, 'x', 6, ['00', '11', '11']), (16, 'X', 0, ['11', '11', '11']), (16, 'y', 28, ['00', '11', '00']), (16, 'Y', 9, ['00', '11', '22']), (17, 'x', 32, ['00', '11', '22']), (17, 'X', 0, ['11', '11', '11']), (17, 'y', 32, ['00', '11', '00']), (17, 'Y', 11, ['00', '22', '22']), (18, 'x', 32, ['00', '11', '22']), (18, 'X', 1, ['11', '11', '11']), (18, 'y', 25, ['00', '11', '22']), (18, 'Y', 0, ['22', '22', '22']), (19, 'x', 6, ['00', '11', '11']), (19, 'X', 0, ['11', '11', '11']), (19, 'y', 27, ['00', '11', '00']), (19, 'Y', 12, ['00', '11', '22']), (20, 'x', 32, ['00', '00', '22']), (20, 'X', 3, ['00', '11', '11']), (20, 'y', 17, ['00', '11', '22']), (20, 'Y', 0, ['22', '22', '22']), (21, 'x', 6, ['00', '11', '11']), (21, 'X', 0, ['11', '11', '11']), (21, 'y', 25, ['00', '11', '00']), (21, 'Y', 13, ['00', '11', '22']), (22, 'x', 10, ['00', '11', '11']), (22, 'X', 0, ['11', '11', '11']), (22, 'y', 25, ['00', '11', '00']), (22, 'Y', 15, ['00', '11', '22']), (23, 'x', 6, ['00', '11', '11']), (23, 'X', 0, ['11', '11', '11']), (23, 'y', 23, ['00', '11', '00']), (23, 'Y', 16, ['00', '11', '22']), (24, 'x', 32, ['00', '00', '22']), (24, 'X', 6, ['00', '11', '11']), (24, 'y', 25, ['00', '11', '22']), (24, 'Y', 0, ['22', '22', '22']), (25, 'x', 32, ['00', '00', '22']), (25, 'X', 6, ['00', '11', '11']), (25, 'y', 25, ['00', '11', '00']), (25, 'Y', 17, ['00', '22', '22']), (26, 'x', 32, ['00', '00', '22']), (26, 'X', 6, ['00', '11', '11']), (26, 'y', 25, ['00', '11', '00']), (26, 'Y', 18, ['00', '22', '22']), (27, 'x', 3, ['00', '11', '11']), (27, 'X', 0, ['11', '11', '11']), (27, 'y', 22, ['00', '11', '00']), (27, 'Y', 19, ['00', '11', '22']), (28, 'x', 3, ['00', '11', '11']), (28, 'X', 0, ['11', '11', '11']), (28, 'y', 22, ['00', '11', '00']), (28, 'Y', 21, ['00', '11', '22']), (29, 'x', 29, ['00', '00', '22']), (29, 'X', 10, ['00', '11', '11']), (29, 'y', 25, ['00', '11', '00']), (29, 'Y', 0, ['00', '22', '22']), (30, 'x', 6, ['00', '11', '11']), (30, 'X', 0, ['11', '11', '11']), (30, 'y', 21, ['00', '11', '00']), (30, 'Y', 22, ['00', '11', '22']), (31, 'x', 1, ['00', '11', '11']), (31, 'X', 0, ['11', '11', '11']), (31, 'y', 21, ['00', '11', '00']), (31, 'Y', 23, ['00', '11', '22']), (32, 'x', 32, ['00', '00', '00']), (32, 'X', 14, ['00', '00', '10']), (32, 'y', 25, ['00', '00', '00']), (32, 'Y', 25, ['00', '20', '00'])]

EPS=F(1,16000)
TAU=scale(lam,F(1,2))
C=tuple(tuple(tuple(F(x) for x in a) for a in row) for row in COLUMN_DATA)
assert len(C)==33 and C[32]==(z,z,z)
checks={}
margin_records=[]
def box_lower(a):
    # The exact minimum of an affine form on the CLOSED L-infinity box.
    return ev(a)-K(EPS*sum(abs(x) for x in a[1:]))
def nonnegative(a,label):
    lower=box_lower(a)
    assert lower>=0,(label,a,str(lower))
    margin_records.append((label,a,lower))
def positive(a,label):
    lower=box_lower(a)
    assert lower>0,(label,a,str(lower))
    margin_records.append((label,a,lower))
# The box lies in the literal strict two-below chamber (213.2), ell=1/3.
ell=aff(F(1,3));d=sub(t,r);e=sub(b,v);c=sub(scale(b,3),2)
h=sub(sub(1,d),e);W=add(c,h);z0=sub(scale(b,2),1)
ineqs={
 'r>0':r,'t>r':sub(t,r),'b>t':sub(b,t),'b<1':sub(1,b),
 'v>0':v,'d>v':sub(d,v),'b>d':sub(b,d),
 'c>0':c,'h>0':h,'ell>0':ell,
 'ell>1-b':sub(ell,sub(1,b)),
 'ell>1-2t+r':sub(ell,add(sub(1,scale(t,2)),r)),
 'ell>2-2b-d':sub(ell,sub(sub(2,scale(b,2)),d)),
 'ell+h<2-2b-v':sub(sub(sub(2,scale(b,2)),v),add(ell,h)),
 'ell+h<3-3b-d':sub(sub(sub(3,scale(b,3)),d),add(ell,h)),
 'ell+W<1-d':sub(sub(1,d),add(ell,W)),
 'd-v<1-b':sub(sub(1,b),sub(d,v)),
 '1-b+d+t<1':sub(1,add(add(sub(1,b),d),t)),
 'b+v<1-b+d+t':sub(add(add(sub(1,b),d),t),add(b,v)),
 't<2b-1':sub(z0,t),'c<2t':sub(scale(t,2),c),
 'ell<z0':sub(z0,ell),'z0<ell+W':sub(add(ell,W),z0),
 'outside upper cone t<1/2':sub(F(1,2),t),
 'outside upper cone v<2b-5/6':sub(sub(scale(b,2),F(5,6)),v),
 'b>18/23':sub(b,F(18,23)),
 'tau>-1/6':add(TAU,F(1,6)),
}
for label,gap in ineqs.items():positive(gap,label)
checks['closed_box_inside_strict_native_chamber']=len(ineqs)
# Bounds min S <= H(S) <= min S+1/3 and H(0)=0, for all finite or
# nonempty singular rows S, H=max_j min_i(S_i+C[j][i]).
for j,cc in enumerate(C):
    for i,x in enumerate(cc):nonnegative(sub(F(1,3),x),f'column bound {j},{i}')
    i=min(range(3),key=lambda i:ev(cc[i]))
    nonnegative(neg(cc[i]),f'H(0) bound {j}')
checks['potential_column_bounds']=132
# Each table entry specifies a dominator D and three physical two-edge
# paths i -> k -> l. No assumption that those paths minimize is needed.
transition_slacks=[]
for j,label,dom,paths in TRANSITION_DATA:
    assert 0<=j<33 and 0<=dom<33 and len(paths)==3
    for i,path in enumerate(paths):
        k,l=map(int,path)
        slack=sub(add(lam,C[dom][i]),add(add(M[label][i][k],R[k][l]),C[j][l]))
        nonnegative(slack,f'pair witness {j},{label},{i}')
        transition_slacks.append(slack)
assert len(TRANSITION_DATA)==132 and len(set((j,e) for j,e,_,_ in TRANSITION_DATA))==132
checks['whole_pair_path_inequalities']=len(transition_slacks)
# An actual native period Q with 23 pairs, i.e. 46 physical edges.
# Lower-case is plus, upper-case is minus; Y uses the global permutation.
WORD='yYYYyYYYYyYYYyYYYYyYYYY'
assert len(WORD)==23 and WORD.count('y')==5 and WORD.count('Y')==18
S=(z,one,sub(sub(scale(b,9),7),v))
for i,x in enumerate(S):
    nonnegative(x,f'eigenrow nonnegative {i}')
    nonnegative(sub(1,x),f'eigenrow at most one {i}')
s=S
prefix_rows=[S]
phase_paths=[]
for step,label in enumerate(WORD):
    for edge,a in ((label,M[label]),('R',R)):
        ss=[];paths=[]
        for j in range(3):
            candidates=[add(s[i],a[i][j]) for i in range(3)]
            i=min(range(3),key=lambda i:ev(candidates[i]));chosen=candidates[i]
            for k,other in enumerate(candidates):
                nonnegative(sub(other,chosen),f'period rival {len(prefix_rows)},{j},{k}')
            ss.append(chosen);paths.append(i)
        s=tuple(ss);prefix_rows.append(s);phase_paths.append(paths)
assert s==tuple(add(x,scale(lam,23)) for x in S)
assert len(prefix_rows)==47
# Every partial physical period has centered score at least -1. This is
# the uniform finite-horizon lower bound, without waiting for endpoints.
for j,ss in enumerate(prefix_rows):
    for i,x in enumerate(ss):nonnegative(add(sub(x,scale(TAU,j)),1),f'partial period lower {j},{i}')
checks['period_physical_edges']=46
checks['period_rival_inequalities']=46*9
checks['partial_period_coordinate_bounds']=47*3
# Preparations: retain every one of their 45 entries, and compare their
# literal original products to LL. This is same-duration domination only.
U={}
for label,theta,toll,sg,sw in [('x',t,r,0,False),('X',t,r,1,False),('y',b,v,0,True),('Y',b,v,1,True)]:
    a=[list(row) for row in M[label]]
    coupling=(2,1) if not sw else (1,2)
    i,j=coupling
    a[i][j]=add(a[i][j],add(1,toll))
    U['U'+label]=tuple(tuple(sub(x,10) for x in row) for row in a)
U['UI']=tuple(tuple(sub(x,10) for x in row) for row in R)
for label,a in U.items():
    for i in range(3):
        for j in range(3):
            nonnegative(sub(-1,a[i][j]),f'final preparation {label},{i},{j}')
            opts=[add(a[i][k],R[k][j]) for k in range(3)]
            chosen=best(opts)
            nonnegative(sub(-2,chosen),f'preparation return {label},{i},{j}')
checks['preparation_entrywise_replacements']=90
nonnegative(sub(TAU,-1),'loop physical slope')
for adj in (((1,9),(1,0)),((1,4),(1,0))):
    assert all(sum(adj[i][k]*adj[k][j] for k in range(2))>0 for i in range(2) for j in range(2))
checks['primitive_graphs']=True
# A separate exact field computation reconstructs the complete 3x3 product.
def kmat(a):return tuple(tuple(ev(x) for x in row) for row in a)
def krow(s,a):return tuple(min(s[i]+a[i][j] for i in range(3) if s[i] is not None) for j in range(3))
def kprod(a,bb):return tuple(krow(row,bb) for row in a)
KM={e:kmat(a) for e,a in M.items()};KR=kmat(R);KS=tuple(map(ev,S))
Q=None
for label in WORD:
    for a in (KM[label],KR):Q=a if Q is None else kprod(Q,a)
G=ev(scale(lam,23));rate=ev(TAU)
assert krow(KS,Q)==tuple(x+G for x in KS)
# For a finite 3x3 min-plus matrix its eigenvalue is the minimum simple
# cycle mean. Enumerate only the eight simple cycles (up to cyclic shift).
cycles=[Q[i][i] for i in range(3)]
cycles += [(Q[i][j]+Q[j][i])/2 for i in range(3) for j in range(i+1,3)]
cycles += [(Q[0][1]+Q[1][2]+Q[2][0])/3,(Q[0][2]+Q[2][1]+Q[1][0])/3]
assert min(cycles)==G
checks['full_product_eigenrow_and_cycle_mean']=True
# Literal actual lower words, with no virtual initial phase or preparation.
# Check all four Bob starts and both prescribed Alice starts, plus free.
start_count=0
for alice in ('A','B','free'):
    for bob in (0,1,2,'free'):
        s=tuple(K(0) if bob=='free' or i==bob else None for i in range(3))
        actual_alice='A' if alice=='free' else alice
        prefix=('R','L') if actual_alice=='B' else ('L',)
        edges=list(prefix)+[e for _ in range(2) for label in WORD for e in (label,'R')]
        s0=s
        for n,label in enumerate(edges,1):
            a=KR if label=='R' else ((K(-1),)*3,)*3 if label=='L' else KM[label]
            s=krow(s,a)
            assert min(s)>=n*rate-3,(alice,bob,n)
        start_count+=1
checks['all_independent_start_conventions_replayed']=start_count
# Explicit central value and closed threshold including equality.
assert rate==K(F(65,1380),F(-1,30))
assert ev(lam)==2*rate and rate<0
for threshold,relation in [(rate,0),(rate+K(F(1,100000)), -1),(rate-K(F(1,100000)),1)]:
    comparison=(rate>threshold)-(rate<threshold)
    assert comparison==relation
checks['three_closed_threshold_cases']=True
# Irrational return ratio at the center remains the old dense native
# reachability obstruction, coexisting with this optimized-value theorem.
alpha=ev(c)/ev(W)
assert alpha.b!=0
# Smallest positive closed-box margins, recorded exactly as rational pairs.
positive_margins=[q for _,_,q in margin_records if q>0]
min_margin=min(positive_margins)
def field_data(x):return [str(x.a),str(x.b)]
result={
 'status':'PASS',
 'theory_pin':'f7793740bb84fe42c7b0242c5f57b55d00445f38',
 'source_game':'arXiv:2603.21449v1, displayed offline max/min (6), Q6.1',
 'box_center':dict(zip(('t','r','b','v'),[field_data(x) for x in fixture[1:]])),
 'closed_linf_radius':str(EPS),
 'all_box_value_formula':'(18-23*b)/138',
 'central_value':field_data(rate),
 'central_decimal_for_orientation_only':rate.approx(),
 'physical_period':[e for label in WORD for e in (label,'R')],
 'physical_period_length':46,
 'eigenrow': [field_data(ev(x)) for x in S],
 'central_period_gain':field_data(G),
 'central_full_min_plus_product':[[field_data(x) for x in row] for row in Q],
 'finite_horizon_bound':'n*tau-3 <= H_n <= n*tau+1/2, all n and all starts; tau=(18-23*b)/138',
 'full_pair_bound':'F(w;S) <= pair_count*(18-23*b)/69 + H(S)',
 'minimum_positive_closed_box_margin':field_data(min_margin),
 'path_slacks_identically_zero':sum(x==z for x in transition_slacks),
 'path_slacks_strict_on_closed_box':sum(x!=z for x in transition_slacks),
 'checks':checks,
 'downstream':'Same actual 11-edge offline-score partition: zero-temperature upper and lower pressure both equal tau; error <= log((1+sqrt(37))/2)/beta.',
 'remaining':'No arbitrary primitive-graph Q6.1 decision or field-membership result; no finite quotient for individual word scores, or assertion H_n=n*tau exactly.',
 'replay_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
print(json.dumps(result,indent=2))
