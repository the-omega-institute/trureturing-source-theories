#!/usr/bin/env python3
"""Full four-coordinate compact Petz certificate; exact outward integers only.
Interval primitives adapted from pinned Theory section 1129.3.
See result.txt. Run python3 -B replay.py; --verify checks certificate.json.
"""
import json
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb
import sys
from pathlib import Path
from functools import lru_cache

assert __debug__, 'Assertions must be enabled'

BITS = 160
SCALE = 1 << BITS


def ceildiv(a, b):
    return -((-a)//b)


class I:
    def __init__(self, x=0, hi=None, raw=False):
        if raw:
            self.lo, self.hi = x, hi
        elif isinstance(x, I):
            self.lo, self.hi = x.lo, x.hi
        else:
            assert not isinstance(x,float), 'Floating point is not accepted'
            q = F(x)
            self.lo = q.numerator*SCALE//q.denominator
            self.hi = ceildiv(q.numerator*SCALE, q.denominator)
        assert self.lo <= self.hi

    def __add__(self, other):
        y = I(other)
        return I(self.lo+y.lo, self.hi+y.hi, raw=True)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo, raw=True)

    def __sub__(self, other):
        return self + (-I(other))

    def __rsub__(self, other):
        return I(other) + (-self)

    def __mul__(self, other):
        y = I(other)
        vals = [self.lo*y.lo, self.lo*y.hi, self.hi*y.lo, self.hi*y.hi]
        return I(min(vals)//SCALE, ceildiv(max(vals), SCALE), raw=True)

    __rmul__ = __mul__

    def reciprocal(self):
        assert self.lo*self.hi > 0
        return I(SCALE*SCALE//self.hi, ceildiv(SCALE*SCALE, self.lo), raw=True)

    def __truediv__(self, other):
        return self*I(other).reciprocal()

    def __rtruediv__(self, other):
        return I(other)*self.reciprocal()

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = I(1); base = self
        while n:
            if n % 2: out = out*base
            base = base*base; n //= 2
        return out


def atanh_series(z, count=70):
    """0 <= z <= 1/3; sum through power 2*count-1, bound the tail."""
    assert 0 <= z.lo and 3*z.hi <= SCALE+3
    power = z; z2 = z*z; total = I(0)
    for k in range(count):
        total = total + power/F(2*k+1)
        power = power*z2
    tail = power/(F(2*count+1)*(1-z2))
    return I(total.lo, total.hi+tail.hi, raw=True)


LOG2 = 2*atanh_series(I(F(1,3)))


def log_endpoint(q):
    """An exact rational interval for log(q), for any positive Fraction."""
    q = F(q); assert q > 0
    k = q.numerator.bit_length()-q.denominator.bit_length()
    unit = F(2)**k
    while q < unit: k -= 1; unit /= 2
    while q >= 2*unit: k += 1; unit *= 2
    v = q/unit
    z = I((v-1)/(v+1))
    return k*LOG2+2*atanh_series(z)


def exp_interval(t):
    """0 <= t <= 64.  Taylor at t/128, then seven exact squarings."""
    assert t.lo >= 0 and t.hi <= 64*SCALE
    z = t/128; term = I(1); total = term
    for k in range(1, 41):
        term = term*z/k
        total = total+term
    nextterm = term*z/41
    tail = nextterm/(1-z/42)
    out = I(total.lo, total.hi+tail.hi, raw=True)
    for _ in range(7): out = out*out
    return out


def mean_endpoint(u, v):
    """m(u,v) at positive rational endpoints; the equality case is exact."""
    u, v = F(u), F(v)
    assert u > 0 and v > 0
    if u == v: return I(u)
    if u < v: u, v = v, u
    return I(u-v)/log_endpoint(u/v)


def mean_interval(u, v):
    """The logarithmic mean increases separately in both inputs."""
    low = mean_endpoint(F(u.lo, SCALE), F(v.lo, SCALE))
    high = mean_endpoint(F(u.hi, SCALE), F(v.hi, SCALE))
    return I(low.lo, high.hi, raw=True)


def log_interval(v):
    low=log_endpoint(F(v.lo,SCALE));high=log_endpoint(F(v.hi,SCALE))
    return I(low.lo,high.hi,raw=True)


def box(lo, hi):
    return I(I(lo).lo, I(hi).hi, raw=True)


class P:
    """Power polynomial in u with outward interval coefficients."""
    def __init__(self, value=0):
        self.c = value.c if isinstance(value, P) else (
            list(value) if isinstance(value, (list, tuple)) else [I(value)])

    def __add__(self, other):
        b=P(other).c
        return P([(self.c[k] if k<len(self.c) else I(0)) +
                  (b[k] if k<len(b) else I(0))
                  for k in range(max(len(self.c),len(b)))])
    __radd__=__add__

    def __neg__(self): return P([-x for x in self.c])
    def __sub__(self, other): return self+-P(other)
    def __rsub__(self, other): return P(other)+-self

    def __mul__(self, other):
        b=P(other).c
        out=[I(0) for _ in range(len(self.c)+len(b)-1)]
        for j,x in enumerate(self.c):
            for k,y in enumerate(b): out[j+k]=out[j+k]+x*y
        return P(out)
    __rmul__=__mul__

    def __pow__(self, n):
        out=P(1)
        for _ in range(n): out=out*self
        return out


ROWS=tuple(range(4))


def permutation_sign(p):
    return -1 if sum(p[i]>p[j] for i in range(len(p))
                    for j in range(i+1,len(p)))%2 else 1


def determinant(m):
    n=len(m)
    return sum((permutation_sign(p)*product(m[i][p[i]] for i in range(n))
                for p in permutations(range(n))), P(0))


def product(values):
    out=P(1)
    for value in values: out=out*value
    return out


def rank_fast(T,wedge,S,wrap=P):
    """Exact complementary-minor formula; cross theta factors give S**k."""
    t0,t1,t2,t3=[T[i][i] for i in ROWS]; c=T[0][3]
    J=t0*t3-c*c
    out=wrap(0); k=len(next(iter(wedge)))
    for size in range(3):
        for cross in combinations((1,2),size):
            l=k-size
            if not 0<=l<=2: continue
            crossfactor=wrap(1)
            for i in (1,2):
                if i not in cross: crossfactor=crossfactor*T[i][i]
            crossfactor=crossfactor*S**size
            if l==0:
                w=wedge.get(cross,wrap(0)); term=J*w*w
            elif l==1:
                w=wedge.get(tuple(sorted((0,)+cross)),wrap(0))
                z=wedge.get(tuple(sorted((3,)+cross)),wrap(0))
                term=t3*w*w+t0*z*z+c*w*z*(2*(-1)**(size+1))
            else:
                w=wedge.get(tuple(sorted((0,3)+cross)),wrap(0)); term=w*w
            out=out+crossfactor*term
    return out


def wedges(A,B,r,a,U,V,p,q,gamma,wrap=P):
    f={(0,):U*A,(1,):wrap(A),(2,):wrap(B),(3,):V*B}
    g={(0,):U*A,(1,):wrap(B),(2,):wrap(A),(3,):V*B}
    rr={(0,):a*A,(1,):wrap(p),(2,):wrap(q),(3,):a*B}
    fg={(0,1):-U*(A*r),(0,2):U*(A*r),(1,2):wrap(r),
        (1,3):V*(B*r),(2,3):-V*(B*r)}
    def with_r(c1,c2):
        return {(0,1):(U*p-a*c1)*A,(0,2):(U*q-a*c2)*A,
                (0,3):a*(2*U-1)*(A*B), (1,2):wrap(c1*q-c2*p),
                (1,3):(a*c1-V*p)*B,(2,3):(a*c2-V*q)*B}
    fgr={(0,1,2):(a-U*gamma)*(A*r),
         (0,1,3):-a*(2*U-1)*(A*B*r),
         (0,2,3):a*(2*U-1)*(A*B*r),
         (1,2,3):(a-V*gamma)*(B*r)}
    return f,g,rr,fg,with_r(A,B),with_r(B,A),fgr


@lru_cache(maxsize=256)
def scalars(rlo,rhi,elo,ehi):
    r=box(rlo,rhi); A=(1+r)/2; B=(1-r)/2
    lam=log_interval(A/B); m=r/lam
    bp=4*(A-m)/lam; bm=4*(m-B)/lam
    rc=(rlo+rhi)/2; half=(rhi-rlo)/2
    lc=log_endpoint((1+rc)/(1-rc)); mc=rc/lc
    lp=2/(1-r*r); mp=(lam-r*lp)/(lam*lam)
    dbp=4*((F(1,2)-mp)/lam-(A-m)*lp/(lam*lam))
    dbm=4*((mp+F(1,2))/lam-(m-B)*lp/(lam*lam))
    bpc=4*((1+rc)/2-mc)/lc; bmc=4*(mc-(1-rc)/2)/lc
    bp_taylor=bpc+dbp*box(-half,half); bm_taylor=bmc+dbm*box(-half,half)
    bp=I(max(bp.lo,bp_taylor.lo),min(bp.hi,bp_taylor.hi),raw=True)
    bm=I(max(bm.lo,bm_taylor.lo),min(bm.hi,bm_taylor.hi),raw=True)
    def at(e):
        ex=exp_interval(I(e))
        xx=box(F(ex.lo,SCALE+ex.lo),F(ex.hi,SCALE+ex.hi)); yy=1-xx
        hh=(2*xx-1)/e
        return xx,hh,mean_interval(A*xx,B*yy)/hh,mean_interval(B*xx,A*yy)/hh
    xl,hl,npl,nml=at(elo); xh,hh,nph,nmh=at(ehi)
    x=I(xl.lo,xh.hi,raw=True); y=1-x
    h=I(hh.lo,hl.hi,raw=True)
    # Exponential tilting makes n+ increasing and n- decreasing in eta.
    np=I(npl.lo,nph.hi,raw=True); nm=I(nmh.lo,nml.hi,raw=True)
    gamma=1-np-nm
    gamma=I(max(0,gamma.lo),min(SCALE,gamma.hi),raw=True)
    root=exp_interval(box(elo,ehi)/2)
    tanh=box(F(root.lo-SCALE,root.lo+SCALE),F(root.hi-SCALE,root.hi+SCALE))
    fp=(1+r*tanh)/2; fm=(1-r*tanh)/2
    return r,A,B,bp,bm,x,y,h,np,nm,gamma,fp-np,fm-nm


def coefficients(rlo,rhi,elo,ehi,ulo=F(0),uhi=F(1)):
    U=P([I(ulo),I(uhi-ulo)]); V=1-U; S=U*V
    r,A,B,bp,bm,x,y,h,np,nm,gamma,p,q=scalars(rlo,rhi,elo,ehi)
    a=P(B)+U*r
    reserve=V*(2*B*r)
    base=[bp-4*h*A*B, x*bp+y*bm-4*h*np,
          x*bm+y*bp-4*h*nm,bm-4*h*A*B]
    T=[[P(0) for _ in ROWS] for _ in ROWS]
    for i in ROWS: T[i][i]=a*base[i]+reserve
    T[0][3]=T[3][0]=a*(4*h*A*B)
    # Exact stripped minors of [F,G], [F,R], [G,R], [F,G,R].
    f,g,rr,fg,fr,gr,fgr=wedges(A,B,r,a,U,V,p,q,gamma)
    d=a*a+S*gamma
    pos=determinant(T)+rank_fast(T,f,S)*(4*x)+rank_fast(T,g,S)*(4*y)+rank_fast(T,fg,S)*(16*x*y)
    neg=rank_fast(T,rr,S)+rank_fast(T,fr,S)*(4*x)+rank_fast(T,gr,S)*(4*y)+rank_fast(T,fgr,S)*(16*x*y)
    cleared=d*pos-a*neg*(4*h)
    assert len(cleared.c)<=9, len(cleared.c)
    return cleared.c


def bernstein(c):
    n=len(c)-1
    return [sum((c[j]*F(comb(k,j),comb(n,j)) for j in range(k+1)),I(0))
            for k in range(n+1)]


def split_bernstein(b):
    left=[b[0]]; right=[b[-1]]
    while len(b)>1:
        b=[(b[j]+b[j+1])/2 for j in range(len(b)-1)]
        left.append(b[0]); right.append(b[-1])
    return left,list(reversed(right))


def orientation_bound(c,depth=12):
    stack=[(bernstein(c),0)]; margin=SCALE; used=0; maxdepth=0
    while stack:
        b,k=stack.pop()
        if min(v.lo for v in b)>0:
            margin=min(margin,min(v.lo for v in b)); used+=1; maxdepth=max(maxdepth,k)
        elif k==depth: return None
        else:
            l,r=split_bernstein(b); stack.extend([(r,k+1),(l,k+1)])
    return margin,used,maxdepth


class E:
    """Sparse exact integer polynomial used only for universal identities.

    Variables map to z**(8**j). Individual degrees below 8 make this
    Kronecker substitution injective; no point sampling is involved.
    """
    def __init__(self,v=0):
        self.c=v.c if isinstance(v,E) else (v if isinstance(v,dict) else ({0:v} if v else {}))
    def __add__(self,v):
        c=dict(self.c)
        for j,b in E(v).c.items(): c[j]=c.get(j,0)+b
        return E({j:b for j,b in c.items() if b})
    __radd__=__add__
    def __neg__(self): return E({j:-b for j,b in self.c.items()})
    def __sub__(self,v): return self+-E(v)
    def __rsub__(self,v): return E(v)+-self
    def __mul__(self,v):
        c={}
        for i,a in self.c.items():
            for j,b in E(v).c.items(): c[i+j]=c.get(i+j,0)+a*b
        return E({j:b for j,b in c.items() if b})
    __rmul__=__mul__
    def __pow__(self,n):
        out=E(1)
        for _ in range(n): out=out*self
        return out
    def __eq__(self,v): return self.c==E(v).c


def exact_det(M):
    out=E(0)
    for perm in permutations(range(len(M))):
        term=E(permutation_sign(perm))
        for i,j in enumerate(perm): term=term*M[i][j]
        out=out+term
    return out


def algebra_check():
    # The special F,G,R minors: individual degrees <= 6 < 8.
    A,a,u,p,q=[E({8**j:1}) for j in range(5)]
    B=1-A; r=A-B; v=1-u
    ws=wedges(A,B,r,a,u,v,p,q,p+q,E)
    raw=[[A*u,A*u,A*a],[A,B,p],[B,A,q],[B*v,B*v,B*a]]
    columns=[(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]
    for cols,w in zip(columns,ws):
        for rows in combinations(ROWS,len(cols)):
            assert exact_det([[raw[i][j] for j in cols] for i in rows])==w.get(rows,E(0))
    # An independent direct 4x4 determinant with arbitrary three rank
    # vectors and arbitrary update coefficients. Individual degrees:
    # t_i<=1,c<=2,theta<=4,z_i<=4,v_ij<=2, all below 8.
    var=[E({8**j:1}) for j in range(21)]
    t0,t1,t2,t3,c,theta=var[:6]
    z=var[6:9]; vv=[var[9+4*j:13+4*j] for j in range(3)]
    T=[[E(0) for _ in ROWS] for _ in ROWS]
    for i,t in enumerate((t0,t1,t2,t3)): T[i][i]=t
    T[0][3]=T[3][0]=c
    full=[[T[i][j]+sum((z[k]*vv[k][i]*vv[k][j]*
           theta**(int(i in (1,2))+int(j in (1,2))) for k in range(3)),E(0))
           for j in ROWS] for i in ROWS]
    rhs=exact_det(T)
    for size in (1,2,3):
        for cols in combinations(range(3),size):
            w={rows:exact_det([[vv[j][i] for j in cols] for i in rows])
               for rows in combinations(ROWS,size)}
            mult=E(1)
            for j in cols: mult=mult*z[j]
            rhs=rhs+mult*rank_fast(T,w,theta*theta,E)
    assert exact_det(full)==rhs
    print('PASS: universal exact wedge and three-update determinant identities',flush=True)


PIN='b60c382267a0c59f46b34fef0d3574097a77049d'
SOURCES={
    'ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XX.md':
        '8f46946bd0079af337ba758dd2a133d2e2a02e348c7486490e6e61f40d584d22',
    'ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XXI.md':
        'c484b366c15bde3759dd9244eec8c4c8d7ce089cfc1f17d3e1d3a601c06b8545'}
DOMAIN=(F(11,20),F(13,20),F(2),F(8),F(0),F(1))
CERT=Path(__file__).with_name('certificate.json')


def children(bounds,axis):
    lo,hi=bounds[2*axis:2*axis+2]; mid=(lo+hi)/2
    left=list(bounds); right=list(bounds)
    left[2*axis+1]=mid; right[2*axis]=mid
    return tuple(left),tuple(right)


def choose_axis(b):
    r0,r1,e0,e1,u0,u1=b
    if u1-u0>F(1,8): return 2
    return 0 if (r1-r0)*10>e1-e0 else 1


def generate():
    stack=[DOMAIN]; tree=[]; margin=SCALE; leaves=0; tried=0; orient=0; depth=0
    while stack:
        b=stack.pop(); tried+=1
        c=coefficients(*b)
        positive=orientation_bound(c,3)
        if positive:
            tree.append('0'); leaves+=1
            margin=min(margin,positive[0]); orient+=positive[1]; depth=max(depth,positive[2])
        else:
            axis=choose_axis(b)
            assert b[2*axis+1]-b[2*axis]>F(1,1<<24),b
            tree.append(str(axis+1)); l,r=children(b,axis); stack.extend((r,l))
        if tried%2000==0:
            print('evaluations',tried,'certified boxes',leaves,'pending',len(stack),flush=True)
    cert=dict(theory_revision=PIN,source_sha256=SOURCES,bits=BITS,domain=list(map(str,DOMAIN)),
              polynomial='d det(a M)',degree_bound=8,
              tree=''.join(tree),boxes=leaves,orientation_bernstein_leaves=orient,
              orientation_max_depth=depth,
              determinant_lower_numerator=str(margin),denominator=str(SCALE))
    CERT.write_text(json.dumps(cert,indent=2)+'\n')
    print(json.dumps({k:v for k,v in cert.items() if k!='tree'},indent=2))


def verify():
    cert=json.loads(CERT.read_text())
    assert cert['theory_revision']==PIN and cert['bits']==BITS
    assert cert['source_sha256']==SOURCES and cert['polynomial']=='d det(a M)'
    assert cert['domain']==list(map(str,DOMAIN)) and cert['degree_bound']==8
    assert cert['denominator']==str(SCALE)
    stack=[DOMAIN]; leaves=0; margin=SCALE; orient=0; depth=0
    for code in cert['tree']:
        assert stack,'extra tree nodes'
        b=stack.pop()
        if code=='0':
            out=orientation_bound(coefficients(*b),3)
            assert out is not None,('not certified',b)
            leaves+=1; margin=min(margin,out[0]); orient+=out[1]; depth=max(depth,out[2])
        else:
            assert code in '123'
            axis=int(code)-1; l,r=children(b,axis); stack.extend((r,l))
    assert not stack,'incomplete cover'
    assert leaves==cert['boxes'] and orient==cert['orientation_bernstein_leaves']
    assert depth==cert['orientation_max_depth']
    assert margin==int(cert['determinant_lower_numerator']) and margin>0
    assert margin*4000000>SCALE
    # Theorem 1133.1's uniform analytic tail on this radius interval.
    assert log_endpoint(F(33,7)).hi<I(F(25,16)).lo
    print('PASS:',leaves,'closed boxes;',orient,'Bernstein leaves; degree <= 8')
    print('r in [11/20,13/20], 2 <= |eta| <= 8, 0 <= u <= 1; all phases')
    print('d det(a M) >=',str(F(margin,SCALE)),flush=True)
    print('In particular d det(a M) > 1/4000000.')
    print('Theorem 1133.1 also covers |eta| >= 41 on this radius interval.')


if __name__=='__main__':
    args=sys.argv[1:]
    algebra_check()
    if args and args[0]=='--probe':
        vals=list(map(F,args[1:]))
        c=coefficients(*vals)
        print('degree',len(c)-1,'orientation',orientation_bound(c))
        print('Bernstein lower:',[str(F(v.lo,SCALE)) for v in bernstein(c)])
    elif args==['--verify']: verify()
    elif not args: generate()
    else: raise SystemExit('usage: replay.py [--verify | --probe rlo rhi elo ehi [ulo uhi]]')



