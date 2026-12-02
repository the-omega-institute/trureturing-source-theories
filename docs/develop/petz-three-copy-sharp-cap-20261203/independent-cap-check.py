#!/usr/bin/env python3
"""Independent integer-ring derivation; no SymPy and no supplied-code imports."""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations, combinations
from math import comb
from fractions import Fraction
import hashlib
import json

# Elementary-coordinate polynomials with coefficients in Z[j], j*j=-3.
# The fifth key entry is 0 or 1, the power of j.
ZERO=(0,0,0,0,0)
def clean(a): return {k:v for k,v in a.items() if v}
def const(n): return {ZERO:n} if n else {}
def add(*polys):
    out=defaultdict(int)
    for poly in polys:
        for k,v in poly.items(): out[k]+=v
    return clean(out)
def scale(a,n): return clean({k:v*n for k,v in a.items()})
def mul(a,b):
    out=defaultdict(int)
    for ka,va in a.items():
        for kb,vb in b.items():
            k=tuple(ka[i]+kb[i] for i in range(4))
            jj=ka[4]+kb[4]
            out[k+(jj%2,)]+=va*vb*(-3 if jj==2 else 1)
    return clean(out)
def conjugate(a): return {k:(-v if k[4] else v) for k,v in a.items()}
def real(a): return {k:v for k,v in a.items() if not k[4]}
es=[{tuple(int(i==k) for i in range(4))+(0,):1} for k in range(4)]
j={(0,0,0,0,1):1}

# Remainders of powers of t, built by t^4=e1*t^3-e2*t^2+e3*t-e4.
rem=[[const(int(i==k)) for i in range(4)] for k in range(4)]
for n in range(4,6):
    prior=rem[-1]
    row=[{},prior[0],prior[1],prior[2]]
    for i,coef in enumerate([scale(es[3],-1),es[2],scale(es[1],-1),es[0]]):
        row[i]=add(row[i],mul(prior[3],coef))
    rem.append(row)
def uadd(a,b):
    return [add(a[i] if i<len(a) else {},b[i] if i<len(b) else {}) for i in range(max(len(a),len(b)))]
def umul(a,b):
    out=[{} for _ in range(len(a)+len(b)-1)]
    for i,aa in enumerate(a):
        for k,bb in enumerate(b): out[i+k]=add(out[i+k],mul(aa,bb))
    return out
def reduce(coeff):
    return [add(*(mul(coef,rem[n][i]) for n,coef in enumerate(coeff))) for i in range(4)]
hm=[const(3),scale(j,-2),const(3)]
hp=[const(3),scale(j,2),const(3)]
cols=[hm,[{}]+[scale(a,-3) for a in hp],[{},{}]+[scale(a,3) for a in hm],[{},{},{}]+[scale(a,-1) for a in hp]]
even=umul([j,const(-1)],[const(1),const(2),const(1)])
odd=umul([const(1),j],[const(1),const(2),const(1)])
rhs=reduce(uadd(umul(hm,even),[scale(a,-1) for a in umul(hp,odd)]))
cols=list(map(reduce,cols))
def det(columns):
    out={}
    for perm in permutations(range(4)):
        inversions=sum(perm[i]>perm[k] for i in range(4) for k in range(i+1,4))
        term=const(-1 if inversions%2 else 1)
        for column,row in enumerate(perm): term=mul(term,columns[column][row])
        out=add(out,term)
    return out
d=det(cols)
nums=[]
for index,sign in [(1,-1),(2,1)]:
    replaced=cols.copy(); replaced[index]=rhs
    nums.append(real(mul(add(scale(det(replaced),3),scale(d,sign)),conjugate(d))))
fscaled=add(mul(es[0],nums[0]),scale(mul(es[2],nums[1]),-1))
assert all(v%19683==0 and k[4]==0 for k,v in fscaled.items())
fe={k[:4]:v//19683 for k,v in fscaled.items()}
print('F elementary terms',len(fe),'D cleared terms',len(d),flush=True)

# An independent ordinary real multivariate integer polynomial implementation.
z=(0,0,0,0)
def padd(a,b):
    out=defaultdict(int,a)
    for k,v in b.items(): out[k]+=v
    return clean(out)
def pmul(a,b):
    out=defaultdict(int)
    for k,v in a.items():
        for l,w in b.items(): out[tuple(x+y for x,y in zip(k,l))]+=v*w
    return clean(out)
root_es=[]
for degree in range(1,5):
    root_es.append({tuple(int(i in group) for i in range(4)):1 for group in combinations(range(4),degree)})
@lru_cache(None)
def epow(index,n):
    return {z:1} if n==0 else pmul(epow(index,n-1),root_es[index])
f={}
for powers,value in fe.items():
    term={z:value}
    for i,power in enumerate(powers): term=pmul(term,epow(i,power))
    f=padd(f,term)
assert max(max(k) for k in f)==5
assert f=={tuple(5-v for v in k):c for k,c in f.items()}
for perm in permutations(range(4)):
    assert f=={tuple(k[i] for i in perm):c for k,c in f.items()}
assert sum(f.values())==458752
serialize=lambda p: json.dumps(sorted(p.items()),separators=(',',':'))
print('F root terms',len(f),'coefficient min/max',min(f.values()),max(f.values()),'sum',sum(f.values()),flush=True)
print('F root coefficient digest',hashlib.sha256(serialize(f).encode()).hexdigest(),flush=True)

# Cover ALL 16 reciprocal subsets, without relying on the reciprocity shortcut.
def chart(below):
    out=f
    for index in range(4):
        new=defaultdict(int)
        for powers,c in out.items():
            degree=(5-powers[index]) if index in below else powers[index]
            for k in range(degree+1):
                key=powers[:index]+(k,)+powers[index+1:]
                new[key]+=c*comb(degree,k)
        out=clean(new)
    return out

# Substitute ordered deviations via four cumulative gaps by four shear maps.
# If order=(i0,i1,i2,i3), the required map is a_i_r = sum_(s<=r) g_s.
def ordered(poly,order):
    renamed={tuple(powers[i] for i in order):c for powers,c in poly.items()}
    # Apply a_3 -> a_3+a_2, a_2 -> a_2+a_1, a_1 -> a_1+a_0.
    # Descending order propagates the preceding additions to all later gaps.
    out=renamed
    for index in (3,2,1):
        new=defaultdict(int)
        for powers,c in out.items():
            degree=powers[index]
            for k in range(degree+1):
                key=list(powers); key[index]=k; key[index-1]+=degree-k
                new[tuple(key)]+=c*comb(degree,k)
        out=clean(new)
    return out

def check(label,poly):
    assert min(poly.values())>0
    assert poly[z]==458752
    print(label,'nonzero',len(poly),'min',min(poly.values()),'constant',poly[z],flush=True)

for degree in range(5):
    for subset in combinations(range(4),degree):
        poly=chart(subset)
        if degree!=2:
            check('reciprocal '+str(subset),poly)
        else:
            ordinary=tuple(i for i in range(4) if i not in subset)
            # All 6 interleavings, within-group permutation handled by symmetry.
            for slots in combinations(range(4),2):
                order=[]; lo=iter(subset); hi=iter(ordinary)
                for index in range(4): order.append(next(lo) if index in slots else next(hi))
                check('reciprocal '+str(subset)+' order '+str(order),ordered(poly,order))

# Independent exact evaluation of Cramer's formula from the original nodes.
def ceval(poly,values):
    a=b=Fraction(0)
    for powers,c in poly.items():
        v=Fraction(c)
        for p,t in zip(powers[:4],values): v*=t**p
        if powers[4]: b+=v
        else: a+=v
    return a,b

def qmul(a,b): return a[0]*b[0]-3*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def qdiv(a,b):
    den=b[0]*b[0]+3*b[1]*b[1]
    return tuple(v/den for v in qmul(a,(b[0],-b[1])))
def node_row(t):
    hm=(1+t*t,-2*t/3); hp=(1+t*t,2*t/3)
    return [hm,tuple(-3*t*v for v in hp),tuple(3*t*t*v for v in hm),tuple(-t**3*v for v in hp)]
for nodes in [(1,2,3,4),(Fraction(1,5),Fraction(1,2),2,7),(1,1,1,1)]:
    ts=list(map(Fraction,nodes))
    esv=[sum((__import__('math').prod(group) for group in combinations(ts,n)),Fraction(0)) for n in range(1,5)]
    dv=ceval(d,esv); assert dv!=(0,0)
    vv=[]
    for index in (1,2):
        replaced=cols.copy();replaced[index]=rhs
        vv.append(qdiv(ceval(det(replaced),esv),dv))
    fval=sum(Fraction(v)*__import__('math').prod(t**p for t,p in zip(ts,k)) for k,v in f.items())
    norm=(dv[0]**2+3*dv[1]**2)/81**2
    assert fval/norm==esv[0]*(vv[0][0]-Fraction(1,3))-esv[2]*(vv[1][0]+Fraction(1,3))
    print('exact Cramer test',str(nodes),'F',str(fval),'Re v1,v2',str(vv[0][0]),str(vv[1][0]),flush=True)
print('INDEPENDENT_INTEGER_CERTIFICATE_PASSED',flush=True)
