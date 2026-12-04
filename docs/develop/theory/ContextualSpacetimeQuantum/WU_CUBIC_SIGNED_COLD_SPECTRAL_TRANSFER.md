# Signed cold spectral transfer for Wu's cubic inequality

This volume continues [dimension-free occupation transfer, §§59–64](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md). All logarithms are natural. The source is [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The new estimates below are derived from the signed physical energies and cover finite-dimensional trace-one PSD states. Codex CLI developed and independently checked the estimates and the rational replay. Lean verification is tracked in [requests #1256](https://github.com/the-omega-institute/trureturing-requests/issues/1256).

## 65. The signed cold energy across high and low spectral subspaces

Set $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, and use $J_w=e\otimes I$, $J_c=Z\otimes e$ in warm-first occupation order. The root odds are $(2,16)$, $\gamma=9/(4\cdot4097)$, $\alpha=255/(1456\log2)$, and $\theta=71/156$. Let $\sigma=\operatorname{Tr}_w\rho$, $q=\sigma_{00}$, $s=\lambda_{\min}(\sigma)$, $E=E_2(\rho)$, and $G=E_{16}(\rho;Z\otimes e)-E_{16}(\sigma;e)$. In the cold eigenbasis, order the rare subspace first. Write $S=\sqrt\rho=\left(\begin{smallmatrix}A&C\\C^\ast&B\end{smallmatrix}\right)$, $u=\|C\|_2^2$, $v=u/[s(1-s)]$ for $0<s<1/2$, and $\eta=s-u$. The subscript 2 on norms of matrix blocks denotes Hilbert–Schmidt norm.

**定理 65.1 (Finite signed cold remainder).** For an upper bound $\bar E\ge E$, define
$$
\begin{aligned}
\beta&=\sqrt{1-s-u-\bar E}/3-\sqrt{\bar E},&
\epsilon&=\min\{\sqrt u/(\beta-\sqrt\eta),\sqrt s/\beta\},\\
g&=\epsilon/\sqrt{1-\epsilon^2},&
m&=\beta^2-\eta,&
\kappa&=(1-s-m)/m,\\
\tau_0&=(1+\sqrt8)/3,&
\tau&=\tau_0+\sqrt{2-\tau_0^2}\sqrt{\bar E},&
d&=2(\tau\sqrt{\bar E/2}+s/2)\sqrt{1/m+1/(1-s-\eta-m)} .
\end{aligned}
$$
Assume the radicals are defined, $\beta>\sqrt\eta$, $\epsilon<1$, $m>0$, $\kappa\ge1$, and $1-s-\eta>2m$. Let $\xi=(q-s)/(1-2s)$, $a=\sqrt{\xi(1-\xi)}$, $b=1-\xi$, $c=\xi$, $x=s^{1/3}$ and $y=(1-s)^{1/3}$. Put
$$
\begin{aligned}
O={}&272a\eta+2a(176c+96b)d\sqrt s\\
 &+s\{176(b+c\sqrt\kappa+ag)^2+96(b\sqrt\kappa+c+ag)^2+544a^2\sqrt\kappa-272a^2\},\\
B_d={}&\min(1,b+2a\epsilon+c\epsilon^2),\qquad
C_d=\min(1,c+2a\epsilon+b\epsilon^2),\qquad
L_d=\min(1,a(1+\epsilon^2)+\epsilon),\\
T_c={}&(256\eta^{2/3}+16\eta^{1/3})B_d^2
 +(256\eta^{1/3}+16\eta^{2/3})C_d^2+272\eta L_d^2,\\
M_c={}&(256x^2y+16xy^2)b^2+(256xy^2+16x^2y)c^2.
\end{aligned}
$$
Then $G\ge\gamma(M_c-O-T_c)$.

*Proof.* Write $P$ for the spectral projection of the two largest eigenvalues of $S$ and $Q$ for the dominant cold-coordinate projection. Interlacing against $A$ gives $\ell=\operatorname{Tr}((I-P)\rho)\le\operatorname{Tr}A^2=\eta$. The warm square-root estimate of §45.2 of the preceding volume writes $B=t\sqrt{d_2}+F$ with $t\in[0,1]$, $F$ orthogonal to $\sqrt{d_2}$ in Hilbert–Schmidt norm and $\|F\|_2\le\sqrt{\bar E}$. Therefore $t^2\ge1-s-u-\bar E$ and $B\succeq\beta I$. Min–max gives $S|_P\succeq\beta I$ and $S|_{I-P}\preceq\sqrt\eta I$. For an isometric high eigenframe $\binom{X}{Y}$ with eigenvalue matrix $\Lambda$ the Sylvester equation $X\Lambda-AX=CY$ gives $\|X\|\le\sqrt u/(\beta-\sqrt\eta)$. The rare mass inequality $\beta^2\operatorname{Tr}X^\ast X\le s$ gives the other bound. Thus $\|P-Q\|\le\epsilon$.

Write the high subspace as a graph with isometry $V=\binom{L}{I}N$, $N=(I+L^\ast L)^{-1/2}$ and $\|L\|\le g$. Let $T=V^\ast\rho V$, $H=NTN$ and $p=\operatorname{Tr}HL^\ast L$. The high density has dominant block $H$, rare block $LHL^\ast$ and off-diagonal block $LH$. Thus $p\le s$, $\operatorname{Tr}H=1-\ell-p$ and $H\succeq(\beta^2-\eta)I=mI$. Its condition number is at most $\kappa$. For this last bound, the maximal eigenvalue is at most $\operatorname{Tr}H-m\le1-m$. More precisely $H=B^2+C^\ast C-(\rho_{\rm low})_{11}$ has trace $1-s-u+\|C\|_2^2-\operatorname{Tr}(\rho_{\rm low})_{11}\le1-s$, giving the stated $\kappa$. The vanishing marginal off-diagonal entry gives $|\operatorname{Tr}HL|\le\ell/2$, by positivity of the low marginal.

Put $D_0=ZHZ-H$. Orthogonality of $F$ gives $\operatorname{Tr}B\le\tau$. Also $|B_{01}|\le\sqrt{\bar E/2}$ by the warm off-diagonal square-root bound. Since the off-diagonal entries of $C^\ast C$ and of the dominant low block have modulus at most $u/2$ and $\ell/2$ respectively, $|H_{01}|\le\tau\sqrt{\bar E/2}+s/2$. Therefore $D_0^2=4|H_{01}|^2I$ gives $\operatorname{Tr}(H^{-1}D_0^2)\le d^2$, using the trace lower bound $1-s-\eta$ and eigenvalue floor $m$. Hilbert–Schmidt Cauchy–Schwarz gives $|\operatorname{Tr}D_0 L|\le d\sqrt p$ and the same bound with $L^\ast$.

The cold jump on the two cold coordinates has four blocks $e'_{ij} Z$, where $e'$ is the matrix of $e$ in the cold eigenbasis. Its diagonal entries satisfy $e'_{11}=-e'_{00}$ with modulus $a$. Its off-diagonal moduli are $b,c$ in directions $01,10$. The high compression is $N M N$ with
$$
M=-e'_{00}Z+e'_{01}L^\ast Z+e'_{10}ZL+e'_{00}L^\ast ZL.
$$
Write $F_h=\operatorname{Tr}(T(NMN)(NMN)^\ast)$ and $F'_h=\operatorname{Tr}(T(NMN)^\ast(NMN))$. Since $N^2\preceq I$, these are bounded by $\operatorname{Tr}HMM^\ast$ and $\operatorname{Tr}HM^\ast M$. Weighted arithmetic–geometric mean bounds the high-high mixed sum with weights $256,16$ by $176F_h+96F'_h$.

In the first weighted norm the linear part of $M$ has norm at most $(b+c\sqrt\kappa)\sqrt p$ and in the second at most $(b\sqrt\kappa+c)\sqrt p$. The quadratic part has norm at most $ag\sqrt p$ in each, since $(L^\ast ZL)^2\preceq\|L\|^2 L^\ast L$. The constant–linear cross terms are bounded by $a\ell+2ac d\sqrt p$ and $a\ell+2ab d\sqrt p$. Indeed the terms are traces against $H$ or $ZHZ$, so one can use $\operatorname{Tr}HL$ first and then the bound on $\operatorname{Tr}D_0 L$. The constant–quadratic cross term is at most $2a^2\sqrt\kappa\,p$ in each by weighted Cauchy–Schwarz. The constant part has square $a^2\operatorname{Tr}H$. On substituting $\operatorname{Tr}H=1-\ell-p$, $\ell\le\eta$ and $p\le s$, the resulting high-high bound is $272a^2+O$.

Expanding the physical jump in its four blocks and using $\|P-Q\|\le\epsilon$ bounds the directed norms of $(I-P)J_cP$, $PJ_c(I-P)$, and $(I-P)J_c(I-P)$ by $B_d,C_d,L_d$ respectively. For instance the second block gets an unattenuated contribution from $e'_{10}Z$ and a factor $\epsilon^2$ from $e'_{01}Z$. Schatten Hölder gives $\operatorname{Tr}(U^t D V^{1-t}D^\ast)\le \|D\|^2(\operatorname{Tr}U)^t(\operatorname{Tr}V)^{1-t}$ for PSD $U,V$ and $0<t<1$. With low trace at most $\eta$, the two directions and the low-low term give $T_c$. The two marginal mixed traces are $a^2+x^2y b^2+xy^2c^2$ and $a^2+xy^2b^2+x^2yc^2$. Their weighted sum is $272a^2+M_c$. The linear field is $1+4095q$ both jointly and on the marginal because $Z^2=I$. Subtracting the two energies proves the estimate.

**定理 65.2 (All-energy occupation sectors).** At the same root odds, on $q\in[1/25,17/250]$ the following closed regions hold for every complex PSD physical density.

- On $s\in[1/1250,3/2500]$ and $v\in[19/20,1]$, if $E\le3u$ then $G>1/5000$. For every $E$ in that region the full deficit exceeds $1/50000$.
- On $s\in[3/2500,1/500]$ and $v\in[49/50,1]$, the full deficit exceeds $1/100000$ for every $E$.

*Proof.* In the signed decomposition from §59.2 use $K\le H_s(u)=s h(u/s)+(1-s)h(u/(1-s))$, where $h$ is binary entropy. Set
$$
C_0=1-(\alpha/\gamma)\log(4097/4096)-(1056/273)q
     +272\,[s(1-2q)/(1-2s)+\xi^2].
$$
Theorem 65.1 then gives $\Delta\ge\gamma(C_0-O-T_c)+\theta E+\alpha[h(s)-H_s(u)]$. In the complementary large-energy branch, the unconditional $G\ge0$ from Theorem 46.1 gives $\Delta\ge\gamma(C_0-M_c)+\theta E+\alpha[h(s)-H_s(u)]$. The square-root inequality gives $E\ge2u$ whenever $E\le1/3$. Since $4u<1/3$ in these sectors, it suffices to cover $E/u\in[2,4]$ using the first bound and $E\ge4u$ using the second.

The continuum replay bounds each closed $(s,v,q)$ cell with rational arithmetic rounded outward at denominator $10^{24}$. In the sixteen energy bins between $2u$ and $4u$ it uses the lower endpoint for $\theta E$ and the upper endpoint for $\bar E$ in Theorem 65.1, checking the positive-gap conditions throughout the cell. For the assertion about $G$ it uses $\bar E=3u$. Square and cube root bounds use integer comparisons. Logarithms use range reduction and a geometric tail for the $\operatorname{arctanh}$ series. The $G$ test accepts 53 closed cells, the first deficit test 173, and the extension 1,912. These bounds use only positive powers and remain valid at singular states. The hypothesis $E\le3u$ is realized because the Gibbs flip family of §50 has $v=1$ and $E/u\to9/4$.

### 65.1. Exact rational replay

The following standalone replay prints its exact receipt. The core tests need only Python 3.12 and the standard library.

```python
"""Outward fixed-rational continuum certificate for cold_bound.py.

Only Python's integer arithmetic is used for certificate inequalities.
Run: python3 exact_replay.py
"""
from fractions import Fraction as Q
from math import isqrt
import hashlib
import json
import sys
from pathlib import Path
from functools import lru_cache

sys.dont_write_bytecode=True

SCALE=10**24


def floor_ratio(n,d):
    return n//d


def ceil_ratio(n,d):
    return -((-n)//d)


def icbrt(n):
    assert n>=0
    a,b=0,1 << ((n.bit_length()+2)//3)
    while a+1<b:
        m=(a+b)//2
        if m**3<=n:
            a=m
        else:
            b=m
    return b if b**3<=n else a


class I:
    __slots__=('lo','hi')
    def __init__(self,a,b=None,raw=False):
        if raw:
            self.lo,self.hi=a,b
        else:
            a=Q(a)
            b=a if b is None else Q(b)
            self.lo=floor_ratio(a.numerator*SCALE,a.denominator)
            self.hi=ceil_ratio(b.numerator*SCALE,b.denominator)
        assert self.lo<=self.hi
    @staticmethod
    def lift(x):
        return x if isinstance(x,I) else I(x)
    def __add__(self,y):
        y=I.lift(y)
        return I(self.lo+y.lo,self.hi+y.hi,raw=True)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo,raw=True)
    def __sub__(self,y):
        return self+-I.lift(y)
    def __rsub__(self,y):
        return I.lift(y)+-self
    def __mul__(self,y):
        y=I.lift(y)
        z=[self.lo*y.lo,self.lo*y.hi,self.hi*y.lo,self.hi*y.hi]
        return I(floor_ratio(min(z),SCALE),ceil_ratio(max(z),SCALE),raw=True)
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0 or self.hi<0
        return I(floor_ratio(SCALE*SCALE,self.hi),ceil_ratio(SCALE*SCALE,self.lo),raw=True)
    def __truediv__(self,y):
        return self*I.lift(y).inv()
    def __rtruediv__(self,y):
        return I.lift(y)*self.inv()
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        if n==0:
            return I(1)
        if n==2:
            a,b=self.lo,self.hi
            low=0 if a<=0<=b else min(a*a,b*b)
            return I(floor_ratio(low,SCALE),ceil_ratio(max(a*a,b*b),SCALE),raw=True)
        z=I(1)
        for _ in range(n):
            z=z*self
        return z
    def sqrt(self):
        assert self.lo>=0
        a=isqrt(self.lo*SCALE)
        b=isqrt(self.hi*SCALE)
        return I(a,b+(b*b<self.hi*SCALE),raw=True)
    def cbrt(self):
        assert self.lo>=0
        a=icbrt(self.lo*SCALE*SCALE)
        b=icbrt(self.hi*SCALE*SCALE)
        return I(a,b+(b**3<self.hi*SCALE*SCALE),raw=True)
    def log(self):
        assert self.lo>0
        a=log_point(Q(self.lo,SCALE))
        b=log_point(Q(self.hi,SCALE))
        return I(a[0],b[1])
    def cap(self,upper):
        upper=I.lift(upper)
        return I(min(self.lo,upper.lo),min(self.hi,upper.hi),raw=True)
    def show(self):
        return [str(Q(self.lo,SCALE)),str(Q(self.hi,SCALE))]


def log_series(x):
    z=(x-1)/(x+1)
    z2=z*z
    p=z
    sm=Q(0)
    for j in range(24):
        sm+=2*p/(2*j+1)
        p*=z2
    return sm,sm+2*p/(49*(1-z2))


LOG2=log_series(Q(2))


@lru_cache(maxsize=2048)
def log_point(x):
    j=0
    while x>=2:
        x/=2
        j+=1
    while x<1:
        x*=2
        j-=1
    a,b=log_series(x)
    c,d=LOG2 if j>=0 else LOG2[::-1]
    return a+j*c,b+j*d


LN2=I(*LOG2)
ALPHA=I(Q(255,1456))/LN2
GAMMA=I(Q(9,4*4097))
THETA=I(Q(71,156))
LAM=I(Q(1056,273))
CC=1-ALPHA/GAMMA*I(Q(4097,4096)).log()


@lru_cache(maxsize=2048)
def hpoint(x):
    if x==0 or x==1:
        return I(0)
    x=I(x)
    return -x*x.log()-(1-x)*(1-x).log()


def entropy(x):
    """Range from endpoint concavity/monotonicity, including zero."""
    assert 0<=x.lo<=x.hi<=SCALE
    a,b=Q(x.lo,SCALE),Q(x.hi,SCALE)
    ha,hb=hpoint(a),hpoint(b)
    low=min(ha.lo,hb.lo)
    high=LN2.hi if 2*x.lo<=SCALE<=2*x.hi else max(ha.hi,hb.hi)
    return I(low,high,raw=True)


def cell_bounds(sa,sb,va,vb,qa,qb,ka,kb):
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    Ehi=I(kb)*u
    # Lower and upper energy ratios are independent of the physical variables.
    Elo=I(ka)*u
    ell=s-u
    # s-u = s[1-(1-s)v] has dependency; this form keeps ell nonnegative.
    ell=s*(1-(1-s)*v)
    assert ell.lo>=0
    beta=(1-s-u-Ehi).sqrt()/3-Ehi.sqrt()
    rare=ell.sqrt()
    assert beta.lo>rare.hi
    angle=(u.sqrt()/(beta-rare)).cap(s.sqrt()/beta)
    assert angle.hi<SCALE
    graph=angle/(1-angle**2).sqrt()
    m=beta**2-ell
    assert m.lo>0
    kappa=(1-s-m)/m
    assert kappa.lo>=SCALE
    rootk=kappa.sqrt()
    traceL=(1+I(8).sqrt())/3
    tau=traceL+(2-traceL**2).sqrt()*Ehi.sqrt()
    z=tau*(Ehi/2).sqrt()+s/2
    d=2*z*(1/m+1/(1-s-ell-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<xi.hi<SCALE//2
    a=(xi*(1-xi)).sqrt()
    b,c=1-xi,xi
    coef=(176*(b+c*rootk+a*graph)**2
          +96*(b*rootk+c+a*graph)**2
          +544*a*a*rootk-272*a*a)
    assert coef.lo>0
    over=(272*a*ell+2*a*(176*c+96*b)*d*s.sqrt()+s*coef)
    lhigh=(b+2*a*angle+c*angle**2).cap(1)
    hlow=(c+2*a*angle+b*angle**2).cap(1)
    ll=(a*(1+angle**2)+angle).cap(1)
    eroot=ell.cbrt()
    cross=((256*eroot**2+16*eroot)*lhigh**2
           +(256*eroot+16*eroot**2)*hlow**2+272*ell*ll**2)
    x,y=s.cbrt(),(1-s).cbrt()
    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2
             +(256*x*y*y+16*x*x*y)*xi**2)
    cold=GAMMA*(surplus-over-cross)
    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)
    deficit=GAMMA*(base-over-cross)+THETA*Elo+ALPHA*(entropy(s)-H)
    return cold,deficit


def warm_only(sa,sb,va,vb,qa,qb,k):
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    xi=(q-s)/(1-2*s)
    x,y=s.cbrt(),(1-s).cbrt()
    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2
             +(256*x*y*y+16*x*x*y)*xi**2)
    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)
    return GAMMA*(base-surplus)+THETA*k*s*(1-s)*v+ALPHA*(entropy(s)-H)


def uniform_grid(a,b,n):
    return [a+(b-a)*i/n for i in range(n+1)]


def certify(domain,energy_intervals,cold_target=None,delta_target=None):
    """A partition proves entire closed cells; unsuccessful cells bisect."""
    # The widths normalize bisection, not any analytic estimate.
    widths=[b-a for a,b in domain]
    stack=[tuple(domain)]
    count=0
    mincold=None
    mindelta=None
    mincoldcell=None
    mindeltacell=None
    maxdepth=0
    total_volume=Q(0)
    depths=[0]
    while stack:
        box=stack.pop()
        depth=depths.pop()
        (sa,sb),(va,vb),(qa,qb)=box
        cs=[]
        ds=[]
        for ka,kb in energy_intervals:
            c,d=cell_bounds(sa,sb,va,vb,qa,qb,ka,kb)
            cs.append(c.lo)
            ds.append(d.lo)
        if delta_target is not None:
            ds.append(warm_only(sa,sb,va,vb,qa,qb,energy_intervals[-1][1]).lo)
        cmin,dmin=min(cs),min(ds)
        ok=(cold_target is None or Q(cmin,SCALE)>cold_target)
        ok=ok and (delta_target is None or Q(dmin,SCALE)>delta_target)
        if ok:
            count+=1
            volume=Q(1)
            for aa,bb in box:
                volume*=bb-aa
            total_volume+=volume
            if mincold is None or cmin<mincold:
                mincold,mincoldcell=cmin,box
            if mindelta is None or dmin<mindelta:
                mindelta,mindeltacell=dmin,box
            maxdepth=max(maxdepth,depth)
            continue
        if depth>=24:
            raise AssertionError(('uncertified',box,Q(cmin,SCALE),Q(dmin,SCALE)))
        dim=max(range(3),key=lambda i:(box[i][1]-box[i][0])/widths[i])
        left,right=list(box),list(box)
        a,b=box[dim]
        m=(a+b)/2
        left[dim]=(a,m)
        right[dim]=(m,b)
        stack.extend([tuple(left),tuple(right)])
        depths.extend([depth+1,depth+1])
    domain_volume=Q(1)
    for aa,bb in domain:
        domain_volume*=bb-aa
    assert total_volume==domain_volume
    result=dict(accepted_closed_cells=count,max_bisection_depth=maxdepth,
                exact_partition_volume=str(total_volume))
    if cold_target is not None:
        result.update(min_cold_lower_exact=str(Q(mincold,SCALE)),
                      cold_minimum_cell=[[str(a),str(b)] for a,b in mincoldcell])
    if delta_target is not None:
        result.update(min_deficit_lower_exact=str(Q(mindelta,SCALE)),
                      deficit_minimum_cell=[[str(a),str(b)] for a,b in mindeltacell])
    return result


def main():
    # The cold certificate is non-vacuous: the Gibbs-flip rank-two family
    # has E/u close to 9/4, which lies in this energy interval.
    domain=[(Q(1,1250),Q(3,2500)),(Q(19,20),Q(1)),(Q(1,25),Q(17,250))]
    cold=certify(domain,[(Q(2),Q(3))],cold_target=Q(1,5000))
    print('cold continuous certificate complete',flush=True)
    # These energy bins cover [2u,4u]. Above 4u use G>=0.
    energies=[(Q(2)+Q(i,8),Q(2)+Q(i+1,8)) for i in range(16)]
    full=certify(domain,energies,delta_target=Q(1,50000))
    print('all-energy continuous certificate complete',flush=True)
    extension_domain=[(Q(3,2500),Q(1,500)),(Q(49,50),Q(1)),(Q(1,25),Q(17,250))]
    extension=certify(extension_domain,energies,delta_target=Q(1,100000))
    result=dict(status='PASS',arithmetic='outward integer rational intervals; denominator 10^24',
                root_odds=[2,16],domain_order=['s','v','q'],
                closed_domain=[[str(a),str(b)] for a,b in domain],
                physical_jump='Z tensor |0><1|; arbitrary complex density',
                cold_energy_hypothesis='E_2 <= 3u',cold_strict_margin='1/5000',
                cold_certificate=cold,
                energy_bin_endpoints=[str(energies[0][0])]+[str(b) for a,b in energies],
                deficit_energy_scope='all E_2; [2u,4u] in 16 bins, E_2>=4u by scalar estimate',
                deficit_strict_margin='1/50000',deficit_certificate=full,
                extension_closed_domain=[[str(a),str(b)] for a,b in extension_domain],
                extension_deficit_strict_margin='1/100000',extension_certificate=extension,
                joint_rank_scope=[1,2,3,4],
                verification='analytic matrix proof plus exact rational continuous scalar certificate; no Lean',
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
```

## 追加锚（本行以下为增补区）

## 66. Full occupation fibers from the cold and warm estimates

**定理 66.1 (Full complex PSD occupation range).** At cubic root odds $(2,16)$, every complex trace-one PSD two-mode CAR density with $27/400\le q\le271/4000$ has signed physical deficit $\Delta>10^{-7}$. The result includes every warm energy, joint spectral multiplicity, phase and rank. For every nonzero PSD observable $X$ with $Y=(d_2\otimes d_{16})^{1/6}X(d_2\otimes d_{16})^{1/6}$ and $T=\operatorname{Tr}Y^3$, if the density $Y^3/T$ has the stated occupation, the homogeneous deficit in Wu (3.54) exceeds $T/10^7$. [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

*Proof.* Use the definitions in §65, the signed decomposition of §59.2 in the preceding volume, and the exact cold term $C(s,q)$ from its §59.3. For $s\ge23/1000$ apply its Theorem 45.2. For $s<23/1000$ and $E>1/3$, nonnegative cold and conditional terms and $K\le h(s)$ give $\Delta\ge\theta/3-\alpha h(23/1000)>10^{-7}$. The case $s=0$ has $u=K=0$ by positivity and is covered by the closed cold bound. For $0<s<23/1000$ and $E\le1/3$, put $u=s(1-s)v$, with $0\le v\le1$ by §46.

The exact calculation uses the partition boundaries $s=1/1250,3/2500,1/500$ and $v=19/20,49/50$. A closed tile entirely in either cold sector of Theorem 65.2 has the strict deficit bound of that theorem for every warm energy, since the occupation interval is within $[1/25,17/250]$. On other tiles apply the lower bound from §62 in the preceding volume. It retains the maximum of the §52.1 recovery penalty, the measured Hellinger bound and the measured binary relative entropy bound. When $s\le1/500$ and $v\ge19/20$, its Theorem 64.1 adds $\theta s(1-s)v/50$. On a corresponding closed tile $[a,b]\times[l,r]$, the gain is bounded below by $\theta a(1-a)l/50$.

The rational verification evaluates the cold term with the same monotonicity checks at both occupation endpoints as §62. It first tries the tilted entropy-dual floor. Where it needs coherence subdivision, it bounds the two entropy tangents by their four corner values and encloses each recovery term over the whole tile. The recursion checks the union of the accepted intervals and the exact total area of the spectrum and coherence rectangles. The verification accepts 1,184 spectrum intervals and 21,926 coherence tiles, including 9,458 tiles covered by the two established cold sectors. The exact minimum accepted bound is greater than $11/10^8$. The physical decomposition uses $Z\otimes e$ for the cold jump and positive spectral powers, so singular joint states and complex phases are included.

At the rational occupation $q=27/400$ there is a scalar point for which the previous exact sufficient expression, including the finite warm term and the best of the three recovery penalties, is below $-3\cdot10^{-6}$. The exact replay records both the point and its enclosed value. The point belongs to a cold sector that supplies a strictly positive physical bound. These assertions compare the sufficient inequalities at the same scalar parameters.

### 66.1. Exact rational replay

Use Python 3.12 or later. The replay consumes the two all-energy bounds of Theorem 65.2 on the closed tiles that satisfy their hypotheses.

```python
"""Combined exact closed-fiber certificate for physical cubic signed CAR.

Standalone adaptation of the finite-warm sibling's exact rational tile code.
The completed cold sibling's all-energy theorems are consumed on contained
closed tiles; its compression/energy-bin certificate is not rerun.
Python >=3.12, standard library. Only this file is read for its own digest.
All mathematical admissions use rational arithmetic; floats are displays.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
import sys
import hashlib
from pathlib import Path
import time
import resource

assert sys.version_info >= (3, 12)
Q0 = Q(1351, 20000) if "--requested" in sys.argv else Q(27, 400)
Q1 = Q(271, 4000)
SC = Q(23, 1000)
S_GAIN, V_GAIN = Q(1,500), Q(19,20)
S_WIDTH = SC / 2**14
S_CUTS = [Q(0), Q(1,1250), Q(3,2500), Q(241,200000),
          Q(121,100000), Q(1,800), S_GAIN, SC]
TARGET = Q(1, 10_000_000)
FLOOR = Q(11, 100_000_000)
THETA, GAMMA = Q(71, 156), Q(9, 4*4097)
WARM_GAIN = Q(49,2304)  # Proved in warm sibling, proof.txt (9), before rounding.
EXTRA_GAIN = WARM_GAIN-Q(1,50)
LAMBDA = Q(1056, 273)
CEXP = Q(27254048792, 10**12)
TILT = Q(26, 25)
SCALE = 10**12
V_CUTS = [Q(0), Q(47,50), V_GAIN, Q(97,100), Q(39,40),
          Q(977,1000), Q(489,500), Q(979,1000), Q(1959,2000), Q(49,50),
          Q(197,200), Q(99,100), Q(993,1000), Q(199,200), Q(997,1000), Q(1)]
V_SECTOR_CUTS = [Q(0), V_GAIN, Q(49,50), Q(1)]



def sqrt_up(v):
    """Least multiple of 10^-12 whose square is >= v."""
    assert v >= 0
    n = isqrt(v.numerator*SCALE*SCALE//v.denominator)
    if n*n*v.denominator < v.numerator*SCALE*SCALE:
        n += 1
    ans = Q(n,SCALE)
    assert ans*ans >= v
    assert n == 0 or Q(n-1,SCALE)**2 < v
    return ans


def hellinger_tile(a,b,l,r):
    """Lower bound for weighted measured-recovery Hellinger on a closed tile.

    Uses (p-q)^2/(p+q+2 sqrt(pq)), with factored homogeneous
    complementary terms. All denominators are bounded ABOVE.
    """
    g = min(l*l*(1-l)**2, r*r*(1-r)**2)
    # Row 0, outcome 0: both probabilities increase in s, decrease in v.
    p, q = 1-(1-b)*l, 1-(1-b)*l*(2-l)
    d0 = p+q+2*sqrt_up(p*q)
    # Row 1, outcome 1: both probabilities decrease in s and v.
    p, q = 1-a*l, 1-a*l*(2-l)
    d1 = p+q+2*sqrt_up(p*q)
    # The two other terms combine exactly as
    # 2 s(1-s) v(1-v)^2 / (1+sqrt(2-v))^2.
    h = min(l*(1-l)**2, r*(1-r)**2)
    d2 = (1+sqrt_up(2-l))**2
    return (a*(1-a)**2*g/d0 + a*a*(1-a)*g/d1
            +2*a*(1-a)*h/d2)


def log_series(v):
    assert 1 <= v <= 2
    z = (v-1)/(v+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(16):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(33*(1-z2))


L2, U2 = log_series(Q(2))


@lru_cache(maxsize=512)
def logs(v):
    assert v > 0
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    while v < 1:
        v *= 2
        k -= 1
    lo, hi = log_series(v)
    if k >= 0:
        return lo+k*L2, hi+k*U2
    return lo+k*U2, hi+k*L2


AL, AU = Q(255,1456)/U2, Q(255,1456)/L2
CL = 1-AU/GAMMA*logs(Q(4097,4096))[1]


@lru_cache(maxsize=512)
def cube_up(v):
    assert 0 <= v <= 1
    lo, hi = 0, SCALE
    while lo < hi:
        m = (lo+hi)//2
        if m**3*v.denominator >= v.numerator*SCALE**3:
            hi = m
        else:
            lo = m+1
    ans = Q(lo,SCALE)
    assert ans**3 >= v
    assert lo == 0 or Q(lo-1,SCALE)**3 < v
    return ans


@lru_cache(maxsize=512)
def entropy_lower(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[1]-(1-s)*logs(1-s)[1]


def entropy_upper(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[0]-(1-s)*logs(1-s)[0]


def alpha_lower_times(value):
    return (AL if value >= 0 else AU)*value


def alpha_upper_times(value):
    return (AU if value >= 0 else AL)*value


def cold_cell(a,b):
    """Signed cold nonentropy part, uniformly on [a,b] x [Q0,Q1]."""
    x,y = cube_up(b),cube_up(1-a)
    assert 0 <= x < y <= 1
    A,B = y*y-x*x,y-x
    def f1(v): return (x*x+A*v)*(y-B*v)
    def f2(v): return (x+B*v)*(y*y-A*v)
    def d1(v): return A*y-B*x*x-2*A*B*v
    def d2(v): return B*y*y-A*x-2*A*B*v
    v0,v1 = (Q0-a)/(1-2*a),(Q1-a)/(1-2*a)
    assert 0 <= v0 <= v1 < 1
    assert d1(v1)>0 and d2(v1)>0
    derivative = -LAMBDA+272-(256*d1(v0)+16*d2(v0))/(1-2*a)
    assert derivative > 0
    bound = GAMMA*(CL-LAMBDA*Q0+256*(Q0-f1(v0))+16*(Q0-f2(v0)))
    return bound,derivative


def dual_correction_lower(a):
    """Increasing, analytically cancelled tilted entropy-dual correction."""
    d = CEXP*TILT+(1-CEXP*TILT)*a
    e = 1-(1-1/TILT)*a
    f = -a*logs(d)[1]-(1-a)*logs(e)[1]
    assert f >= 0
    return AL*f


def kl_tile(a,b,l,r):
    # Joint monotonicity of d(p||q) along each ordered coordinate.
    p0, q0 = 1-(1-a)*r, 1-(1-b)*l*(2-l)
    p1, q1 = b*r, a*l*(2-l)
    def lower(p,q):
        return p*logs(p/q)[0]+(1-p)*logs((1-p)/(1-q))[0]
    row0 = lower(p0,q0) if 0<q0<p0<1 else Q(0)
    row1 = lower(p1,q1) if 0<p1<q1<1 else Q(0)
    return a*max(Q(0),row0)+(1-b)*max(Q(0),row1)


def recovery_correction_lower(a,b,l,r):
    """Uniform lower bound for the full entropy/warm cost on a v-cell.

    Two entropy tangents give a function affine in v and concave in s.
    Its four corners suffice. The extra recovery term is bounded below
    on the whole cell, not merely evaluated at its corners.
    """
    assert 0 < a < b <= SC and 0 <= l < r <= 1
    m = (a+b)/2
    anchor = min(r,max(l,Q(994,1000)))
    assert 0 < anchor < 1
    p1,p2 = (1-m)*anchor,m*anchor
    z,w = p1/(1-p1),p2/(1-p2)
    lz = logs(z*w)[0]
    L1,L2v = logs(1+z)[1],logs(1+w)[1]
    # A = 2 theta + alpha log(z*w) >= -4. Then the tangent
    # function has second s-derivative <= -alpha/[s(1-s)]+8 < 0.
    assert 2*THETA+alpha_lower_times(lz) >= -4
    assert AL > Q(1,4) and SC*(1-SC) < Q(1,32)
    corners=[]
    for s in (a,b):
        for v in (l,r):
            u=s*(1-s)*v
            expr=entropy_lower(s)-s*L1-(1-s)*L2v+u*lz
            corners.append(2*THETA*u+alpha_lower_times(expr))
    g=min(l*l*(1-l)*(1-l),r*r*(1-r)*(1-r))
    recovery=AL*max(a*(1-a)*g,hellinger_tile(a,b,l,r),kl_tile(a,b,l,r))
    # Uniform minimum of theta*u/50 on a tile wholly in the gain regime.
    gain = THETA*a*(1-a)*l/50 if b<=S_GAIN and l>=V_GAIN else Q(0)
    return min(corners)+recovery+gain,recovery


def cold_sector(a,b,l,r):
    """Consume a completed strict ALL-ENERGY theorem on a WHOLE closed tile.

    These are hypotheses and margins from the cold sibling, not new
    estimates of its cold remainder. No energy bins are rerun here.
    """
    assert Q(1,25) <= Q0 <= Q1 <= Q(17,250)
    if Q(1,1250) <= a < b <= Q(3,2500) and V_GAIN <= l < r <= 1:
        return 'cold_sector_1', Q(1,50000)
    if Q(3,2500) <= a < b <= S_GAIN and Q(49,50) <= l < r <= 1:
        return 'cold_sector_2', Q(1,100000)
    return None


def tile_cover(a,b,cold,raw):
    """Closed v partition; cold containment takes priority on every tile."""
    cuts = V_SECTOR_CUTS if raw > FLOOR else V_CUTS
    todo=[(l,r,0) for l,r in zip(cuts,cuts[1:])]
    todo.sort(key=lambda x: -abs((x[0]+x[1])/2-Q(979,1000)))
    accepted=[]
    tested=0
    while todo:
        l,r,depth=todo.pop()
        assert r <= V_GAIN or l >= V_GAIN
        assert r <= Q(49,50) or l >= Q(49,50)
        tested+=1
        sector=cold_sector(a,b,l,r)
        if sector is not None:
            mode,value=sector
        elif raw > FLOOR:
            mode,value='tilted_dual',raw
        else:
            correction,_=recovery_correction_lower(a,b,l,r)
            if b<=S_GAIN and l>=V_GAIN:
                # The unchanged primitive already adds theta*u/50. Retain
                # the full proved 49/2304 by adding its rational difference.
                correction+=THETA*a*(1-a)*l*EXTRA_GAIN
            value=cold+correction
            mode=('warm_gain_recovery' if b<=S_GAIN and l>=V_GAIN
                  else 'baseline_recovery')
        if value > FLOOR:
            accepted.append((l,r,value,depth,mode))
        elif depth < 10:
            m=(l+r)/2
            todo.extend([(m,r,depth+1),(l,m,depth+1)])
        else:
            return None,tested
    accepted.sort()
    end=Q(0)
    for l,r,_,_,_ in accepted:
        assert l==end
        end=r
    assert end==1 and sum((r-l for l,r,_,_,_ in accepted),Q(0))==1
    return accepted,tested


def algebra_audit():
    """Exact arithmetic for every finite warm-gain constant and physical CAR."""
    emax=Q(21,10)*S_GAIN
    assert emax==Q(21,5000) < Q(1,3)
    assert emax < Q(13,200)**2
    b2min=1-2*S_GAIN
    t2min=b2min-emax
    assert b2min==Q(249,250) and t2min==Q(4959,5000)
    assert t2min>Q(199,200)**2
    assert Q(199,200)/3-Q(13,200)==Q(4,15)
    amin2=S_GAIN*(1-V_GAIN+S_GAIN*V_GAIN)
    assert amin2==Q(519,5000000) < Q(13,125000) < Q(103,10000)**2
    assert Q(103,10000)+Q(13,200)+Q(1,200) < Q(81,1000)
    gap=Q(4,15)-Q(103,10000)
    assert gap>Q(1,4)
    assert 16*S_GAIN < Q(9,50)**2
    assert 9-18*Q(81,1000)**2 > Q(29,10)**2
    assert Q(189,20)<Q(31,10)**2
    off_floor=Q(29,10)-2*Q(9,50)*Q(31,10)
    assert off_floor==Q(223,125)>Q(7,4)
    assert Q(103,10000)/Q(4,15)<Q(1,25)
    # Cubing 2*(1/25)^(2/3)<1/4 eliminates every irrational.
    assert Q(8,625)<Q(1,64)
    # For 0<=z<=1/2, 2-2z-2z^2-z^3 >=3/8.
    assert 2-2*Q(1,2)-2*Q(1,2)**2-Q(1,2)**3==Q(3,8)>0
    assert Q(1,4)/9==Q(1,36)
    assert Q(1,4)*Q(1,36)==Q(1,144)
    assert Q(1,144)*Q(7,4)**2==Q(49,2304)>Q(1,50)
    assert Q(2)+Q(49,2304)>Q(101,50)

    def poly_mul(a,b):
        out=[Q(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j]+=x*y
        return out
    # 9(1+z)^2(1+z^2)-8(1+z+z^2)^2
    #       = (1-z)^2(1+4z+z^2).
    lhs=[9*x-8*y for x,y in zip(poly_mul([1,2,1],[1,0,1]),
                                       poly_mul([1,1,1],[1,1,1]))]
    assert lhs==poly_mul([1,-2,1],[1,4,1])
    # Difference of numerator and denominator in the second ratio.
    assert [x-y for x,y in zip([1,4,1,0,0],
                               poly_mul([1,1,1],[1,1,1]))]==[0,2,-2,-2,-1]
    # ||Off_Q D||^2 identity: diag coefficients and Re(c00 conj(c11)).
    # m=(c00+sqrt(8)c11)/3; cross coefficients here divide out sqrt(8).
    assert [18-2,18-16,-4]==[16,2,-4]

    jw=[[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]
    jc=[[0,1,0,0],[0,0,0,0],[0,0,0,-1],[0,0,0,0]]
    ident=[[int(i==j) for j in range(4)] for i in range(4)]
    zero=[[0]*4 for _ in range(4)]
    def mm(a,b):
        return [[sum(a[i][k]*b[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    def adj(a): return [list(row) for row in zip(*a)]
    def add(a,b): return [[a[i][j]+b[i][j] for j in range(4)]
                          for i in range(4)]
    for j in (jw,jc):
        assert mm(j,j)==zero
        assert add(mm(j,adj(j)),mm(adj(j),j))==ident
    assert add(mm(jw,jc),mm(jc,jw))==zero
    assert add(mm(jw,adj(jc)),mm(adj(jc),jw))==zero
    d=[Q(1,9*4097),Q(4096,9*4097),Q(8,9*4097),Q(8*4096,9*4097)]
    for jump,t in ((jw,2),(jc,16)):
        for i in range(4):
            for j in range(4):
                if jump[i][j]:
                    assert d[j]==t**3*d[i]
    assert 1-Q(255,1456)/Q(9,28)==THETA
    assert GAMMA==Q(9,4*(1+16**3))
    assert Q(9,4*(1+2**3))==Q(1,4)
    assert Q(8,9)*Q(1,4)==Q(2,9)
    return {'warm_small_energy_cap':str(emax),
            'rare_block_norm_square_upper':str(amin2),
            'spectral_gap_lower':str(gap),
            'crossing_off_norm_coefficient_lower':str(off_floor),
            'proved_energy_gain_coefficient':str(Q(49,2304)),
            'used_energy_gain_coefficient':'1/50',
            'signed_CAR_and_Gibbs_ratios':'PASS',
            'directed_scalar_ratio_identity':'PASS'}


def scalar_witness(q):
    """Upper-enclose both old warm relaxations at the SAME cold-sector point."""
    s,v=Q(233,200000),Q(497,500)
    assert Q0 <= q <= Q1
    assert 0<s<=S_GAIN and V_GAIN<=v<=1
    u=s*(1-s)*v
    xi=(q-s)/(1-2*s)
    xu,yu=cube_up(s),cube_up(1-s)
    xl,yl=max(Q(0),xu-Q(1,SCALE)),max(Q(0),yu-Q(1,SCALE))
    assert xl**3<=s<=xu**3 and yl**3<=1-s<=yu**3
    def mix(x,y):
        return ((x*x+(y*y-x*x)*xi)*(y-(y-x)*xi),
                (x+(y-x)*xi)*(y*y-(y*y-x*x)*xi))
    m1l,m2l=mix(xl,yl)
    m1u,m2u=mix(xu,yu)
    cu=1-AL/GAMMA*logs(Q(4097,4096))[0]
    cold_lo=GAMMA*(CL-LAMBDA*q+256*(q-m1u)+16*(q-m2u))
    cold_hi=GAMMA*(cu-LAMBDA*q+256*(q-m1l)+16*(q-m2l))
    ilo=entropy_lower(s)-s*entropy_upper(u/s)-(1-s)*entropy_upper(u/(1-s))
    ihi=entropy_upper(s)-s*entropy_lower(u/s)-(1-s)*entropy_lower(u/(1-s))
    bare_lo=cold_lo+2*THETA*u+alpha_lower_times(ilo)
    bare_hi=cold_hi+2*THETA*u+alpha_upper_times(ihi)
    old=s*(1-s)*v*v*(1-v)**2
    def h_upper(p,q):
        def term(x,y):
            root_floor=max(Q(0),sqrt_up(x*y)-Q(1,SCALE))
            assert root_floor**2<=x*y
            return (x-y)**2/(x+y+2*root_floor)
        return term(p,q)+term(1-p,1-q)
    def kl_upper(p,q):
        assert 0<p<1 and 0<q<1
        return p*logs(p/q)[1]+(1-p)*logs((1-p)/(1-q))[1]
    p0,q0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,q1=s*v,s*v*(2-v)
    hhi=s*h_upper(p0,q0)+(1-s)*h_upper(p1,q1)
    khi=s*kl_upper(p0,q0)+(1-s)*kl_upper(p1,q1)
    rlo=max(old,hellinger_tile(s,s,v,v),kl_tile(s,s,v,v))
    rhi=max(old,hhi,khi)
    assert 0<=rlo<=rhi
    prior_lo,prior_hi=bare_lo+AL*rlo,bare_hi+AU*rhi
    gain=THETA*u/50
    new_lo,new_hi=prior_lo+gain,prior_hi+gain
    assert prior_lo <= prior_hi and new_lo <= new_hi < -Q(1,1_000_000)
    extra=THETA*u*EXTRA_GAIN
    full_lo,full_hi=new_lo+extra,new_hi+extra
    assert full_lo<=full_hi < -Q(1,1_000_000)
    assert Q(1,1250) <= s <= Q(3,2500) and V_GAIN <= v <= 1
    return {'q':str(q),'s':str(s),'v':str(v),'u':str(u),
            'meaning':'same-point sufficient scalar relaxations, no physical negative state or simultaneous attainability asserted',
            'prior_relaxation':'C+2*theta*u+alpha*(h-H+max(Rold,RH,RKL))',
            'prior_lower_exact':str(prior_lo),'prior_upper_exact':str(prior_hi),
            'prior_upper_display_only':float(prior_hi),
            'exact_added_gain':str(gain),
            'old_finite_warm_relaxation':'prior_relaxation+theta*u/50',
            'old_finite_warm_lower_exact':str(new_lo),
            'old_finite_warm_upper_exact':str(new_hi),
            'old_finite_warm_upper_display_only':float(new_hi),
            'old_finite_warm_upper_less_than':'-1/1000000',
            'full_verified_warm_relaxation':'prior_relaxation+theta*u*(49/2304)',
            'full_verified_warm_lower_exact':str(full_lo),
            'full_verified_warm_upper_exact':str(full_hi),
            'full_verified_warm_upper_display_only':float(full_hi),
            'full_verified_warm_upper_less_than':'-1/1000000',
            'combined_strict_deficit_margin':'1/50000',
            'combined_reason':'point lies in completed cold sector 1, valid at all energies'}


SOURCE_SHA256 = {'cold/proof.txt': '2e423a2058160d28a804e912c858c75c585554e8ca085de06b73edae6e46426b', 'cold/exact_replay.py': '7da821343a044ff013f9580b31e6ad8d9ea79fe7c59ddc4c68cac82329d9a428', 'cold/exact-test.json': 'f121afa6e2b907f5ee49526f90b6d030461e3a8c86db0e96e1bff6f60e67e197', 'warm/proof.txt': '0ab1f517044642af35d9c00b161eacc38100775046d39ad8e08d7f53ffc3baae', 'warm/replay.py': '3dd688fedcd10f9c56ea1720e653ed02701b7d7ad0727fc89d4a17c9a0eca121', 'warm/receipt.json': 'bbc7179dff2786bc6f53d17d0252b9c1db6dc082979af58ecb8c8f8783ea5d1f'}


def main():
    started=time.monotonic()
    audit=algebra_audit()
    assert Q(0)<EXTRA_GAIN and WARM_GAIN<Q(1,10)
    assert Q(1,50)+EXTRA_GAIN==WARM_GAIN
    audit['inherited_primitive_gain_coefficient']=audit['used_energy_gain_coefficient']
    audit['used_energy_gain_coefficient']=str(WARM_GAIN)
    audit['additional_gain_over_inherited_primitive']=str(EXTRA_GAIN)
    audit['large_branch_check']='2+49/2304 < 21/10'
    assert CEXP.numerator**765 * 2**3976 > CEXP.denominator**765
    assert 2*THETA/Q(255,1456)==Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA==272-LAMBDA
    assert 0<CEXP*TILT<1 and TILT>1
    assert CEXP*TILT+(1-CEXP*TILT)*SC<Q(1,16)
    assert L2>Q(1,2) and FLOOR>TARGET
    assert S_GAIN<SC<Q0<Q1<Q(1,5)
    assert Q0<=Q(1351,20000) and Q1==Q(271,4000)
    assert all(a<b for a,b in zip(S_CUTS,S_CUTS[1:]))
    assert all(a<b for a,b in zip(V_CUTS,V_CUTS[1:]))
    assert S_CUTS[0]==0 and S_CUTS[-1]==SC
    assert V_CUTS[0]==0 and V_CUTS[-1]==1
    assert {Q(1,1250),Q(3,2500),S_GAIN} <= set(S_CUTS)
    assert {V_GAIN,Q(49,50)} <= set(V_CUTS)
    roots=list(zip(S_CUTS,S_CUTS[1:]))
    stack=[(a,b,0) for a,b in reversed(roots)]
    counts={k:0 for k in ('cold_sector_1','cold_sector_2','tilted_dual',
                         'warm_gain_recovery','baseline_recovery')}
    areas={k:Q(0) for k in counts}
    minima={k:None for k in counts}
    partition=hashlib.sha256()
    endpoint,total=Q(0),Q(0)
    tested=leaves=v_tested=max_s_depth=max_v_depth=0
    failed_covers=recovery_strips=0
    minimum=min_derivative=min_raw=None
    for_s_cuts=set()
    recovery_hull=None
    while stack:
        a,b,depth=stack.pop()
        tested+=1
        assert all(not a<c<b for c in S_CUTS)
        cold,derivative=cold_cell(a,b)
        raw=cold+dual_correction_lower(a)
        cover=None
        if raw>FLOOR or (a>0 and b-a<=S_WIDTH):
            cover,nt=tile_cover(a,b,cold,raw)
            v_tested+=nt
            if cover is None:
                failed_covers+=1
        if cover is None:
            assert depth<32,(str(a),str(b),str(raw))
            m=(a+b)/2
            stack.extend([(m,b,depth+1),(a,m,depth+1)])
            continue
        assert a==endpoint
        endpoint=b
        total+=b-a
        for_s_cuts.update((a,b))
        leaves+=1
        max_s_depth=max(max_s_depth,depth)
        min_derivative=derivative if min_derivative is None else min(min_derivative,derivative)
        min_raw=raw if min_raw is None else min(min_raw,raw)
        if any('recovery' in t[4] for t in cover):
            recovery_strips+=1
            recovery_hull=([a,b] if recovery_hull is None
                           else [min(a,recovery_hull[0]),max(b,recovery_hull[1])])
        for l,r,value,vd,mode in cover:
            # A consumed cold tile must never silently use a weaker route.
            sector=cold_sector(a,b,l,r)
            assert (sector is None)==(not mode.startswith('cold_sector'))
            if sector is not None:
                assert (mode,value)==sector
            assert value>FLOOR>TARGET
            counts[mode]+=1
            areas[mode]+=(b-a)*(r-l)
            max_v_depth=max(max_v_depth,vd)
            cell=[str(a),str(b),str(l),str(r)]
            partition.update(('|'.join(cell+[mode])+'\n').encode('ascii'))
            item=(value,cell,mode)
            if minima[mode] is None or value<minima[mode][0]:
                minima[mode]=item
            if minimum is None or value<minimum[0]:
                minimum=item
    assert endpoint==SC and total==SC and set(S_CUTS)<=for_s_cuts
    assert tested==2*leaves-len(roots)
    assert sum(areas.values(),Q(0))==SC
    assert areas['cold_sector_1']==Q(1,50000)
    assert areas['cold_sector_2']==Q(1,62500)
    assert counts['warm_gain_recovery']>0 and min_raw<0
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert large_e>FLOOR and large_s>FLOOR
    witnesses=[scalar_witness(Q0)]
    if Q0<Q(1351,20000):
        witnesses.append(scalar_witness(Q(1351,20000)))
    bound,cell,method=minimum
    result={
        'status':'PASS',
        'verification_kind':'analytic physical proof using completed sibling lemmas and an exact rational closed-tile replay; no Lean',
        'replay_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'read_source_sha256':SOURCE_SHA256,
        'root_odds':[2,16],
        'physical_jumps':['|0><1| tensor I','diag(1,-1) tensor |0><1|'],
        'scope':'all complex trace-one PSD states, every warm occupation and energy, all joint phases, multiplicities and ranks 1-4',
        'closed_q_interval':[str(Q0),str(Q1)],
        'requested_closed_q_interval':['1351/20000','271/4000'],
        'strict_physical_margin':str(TARGET),
        'all_accepted_tile_bounds_exceed':str(FLOOR),
        'cold_reuse':[
            {'sector':'cold_sector_1','s':['1/1250','3/2500'],
             'v':['19/20','1'],'q':['1/25','17/250'],
             'strict_all_energy_deficit_margin':'1/50000',
             'source_accepted_cells':173,
             'source_minimum_exact':'10247636115406463313/500000000000000000000000'},
            {'sector':'cold_sector_2','s':['3/2500','1/500'],
             'v':['49/50','1'],'q':['1/25','17/250'],
             'strict_all_energy_deficit_margin':'1/100000',
             'source_accepted_cells':1912,
             'source_minimum_exact':'10039626021932962223/1000000000000000000000000'}
        ],
        'cold_energy_bin_recomputations':0,
        'cold_reuse_admission':'whole closed tile containment, before any warm/recovery evaluation',
        'small_s_interval':['0',str(SC)],
        'initial_s_cuts':[str(x) for x in S_CUTS],
        'initial_v_cuts':[str(x) for x in V_CUTS],
        'raw_dual_v_cuts':[str(x) for x in V_SECTOR_CUTS],
        'accepted_s_cells':leaves,'tested_s_cells':tested,
        'accepted_v_tiles':sum(counts.values()),'tested_v_tiles':v_tested,
        'discarded_partial_v_covers':failed_covers,
        'accepted_tiles_by_method':counts,
        'exact_sv_area_by_method':{k:str(v) for k,v in areas.items()},
        'exact_total_sv_area':str(sum(areas.values(),Q(0))),
        'exact_total_sqv_volume':str(SC*(Q1-Q0)),
        'max_s_bisection_depth_within_root':max_s_depth,
        'max_additional_v_bisection_depth':max_v_depth,
        'recovery_required_s_cells':recovery_strips,
        'recovery_s_hull':[str(x) for x in recovery_hull],
        'exact_s_partition_total_width':str(total),
        'all_required_s_and_v_cuts_respected':True,
        'closed_tile_partition_sha256':partition.hexdigest(),
        'partition_digest_format':'accepted s strips left to right, each accepted v cover left to right; a|b|l|r|method plus newline; bounds reproduced by replay',
        'minimum_bound_exact':str(bound),'minimum_bound_display_only':float(bound),
        'minimum_cell_s_v':cell,'minimum_cell_method':method,
        'minimum_by_method':{
            k:({'lower_exact':str(v[0]),'lower_display_only':float(v[0]),
                's_v_cell':v[1]} if v else None) for k,v in minima.items()},
        'minimum_cold_bracket_derivative_exact':str(min_derivative),
        'minimum_cold_bracket_derivative_display_only':float(min_derivative),
        'lowest_accepted_raw_dual_bound_exact':str(min_raw),
        'lowest_accepted_raw_dual_bound_display_only':float(min_raw),
        'large_energy_lower_bound_exact':str(large_e),
        'inherited_large_s_lower_bound_exact':str(large_s),
        'finite_warm_constant_audit':audit,
        'same_point_old_relaxation_obstructions':witnesses,
        'arithmetic':'Fractions; outward log series and integer-verified root enclosures; no floating admission',
        'implementation':'one process, depth-first s/v partitions, three LRU caches bounded at 512',
        'python_version':sys.version.split()[0],
        'elapsed_seconds_display_only':time.monotonic()-started,
        'maximum_resident_set_size_platform_units':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'resource_platform':sys.platform,
        'publication':'left to user; no Git, network or Lean writes',
    }
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
```

### 66.2. Combined coverage

The remaining complete-fiber interval at these odds is $1/10240<q<27/400$. Theorem 65.2 already settles its two closed sectors down to $q=1/25$. The broader interval includes the Gibbs equality state.

## 追加锚（本行以下为增补区）

## 67. Finite warm gain on a larger coherence interval

**定理 67.1 (Wider region for the finite warm estimate).** The bound $E_2\ge (101/50)u$ holds throughout $0<s\le1/625$ and $17/20\le v\le1$ at warm root odds $2$, for every complex PSD density.

*Proof.* Use the notation and exact matrix identities from Theorem 64.1. If $E_2>(21/10)u$, the conclusion holds. Otherwise $E_2\le21/6250<(29/500)^2$ and $\operatorname{Tr}A^2=s-u\le(1/625)(3/20+1/625)<(39/2500)^2$. In $B=tL+F$, the bounds are $\|F\|_2<29/500$ and $t^2\ge1-2/625-21/6250>(249/250)^2$. Hence $B\succeq (137/500)I$ and $\|A\|_2+\|B-L\|_2<2/25$.

The separated eigenframe yields $\|P-Q\|\le\sqrt u/(137/500-39/2500)<4\sqrt u\le4/25$. The cold trace cancellation then gives $\|\operatorname{Off}_Q(D_1)\|_2^2\ge (9-18(2/25)^2)u>(149/50)^2u$. Using $\|D_1\|_2<(31/10)\sqrt u$ in the difference of the two off-diagonal maps gives $\|\operatorname{Off}_P(D_1)\|_2>(99/50)\sqrt u$.

On a crossing pair, the ratio of low to high eigenvalues of $S$ is below $(39/2500)/(137/500)<57/1000$. In the cubic scalar ratio of Theorem 64.1, $z=\min(\sqrt x,\sqrt y)/\max(\sqrt x,\sqrt y)$ satisfies $z^6<8(57/1000)^2<(11/20)^6$. The polynomial $2-2z-2z^2-z^3$ is decreasing and positive on $[0,11/20]$. The excess ratio over $8/9$ is at least $(1-z)^2/9>9/400$. Summing the crossing gain and the square-root lower bound yields $E_2\ge2u+(1/4)(9/400)(99/50)^2u>(101/50)u$.

**定理 67.2 (Complete occupation fibers on the wider window).** At cubic root odds $(2,16)$, each complex trace-one PSD physical CAR density with $333/5000\le q\le27/400$ has signed normalized deficit $\Delta>10^{-7}$. This includes every warm energy, arbitrary complex phases and all joint ranks. The homogeneous conclusion in the normalization of Wu (3.54) is $\Delta_{\rm Wu}(X)>T/10^7$ for the observables with the stated powered-density occupation, with $T$ as in Theorem 66.1.

*Proof.* Use the complementary scalar floors of Theorem 66.1. In addition to its two closed cold sectors, the replay verifies the all-energy deficit $>10^{-5}$ on the following three closed boxes. The coordinates are $(s,v,q)$.
$$
\begin{aligned}
&[1/1250,3/2500]\times[23/25,1]\times[33/500,17/250],\\
&[1/1250,3/2000]\times[47/50,1]\times[8/125,17/250],\\
&[3/2500,1/625]\times[47/50,1]\times[33/500,17/250].
\end{aligned}
$$
It uses the signed spectral lower bound of Theorem 65.1, the complementary $E\ge4u$ branch of Theorem 65.2, and the exact $E/u$ bins between $2$ and $4$. The respective accepted cold boxes have 56, 392 and 380 cells.

In the full cover, a closed tile entirely inside a certified cold sector uses its all-energy bound. Other tiles use the scalar floor from §62 and a finite warm correction proportional to $\theta s(1-s)v$. Its coefficient is $49/2304$ on the closed region of Theorem 64.1, by its final estimate, and $1/50$ on the additional region of Theorem 67.1. The split endpoints include the boundaries of all four spectrum and coherence conditions. Every tile is checked by exact rational inequalities, including when the gain is zero on complementary tiles. The argument for $s=0$, $s\ge23/1000$ and $E>1/3$ is the one in Theorem 66.1 and has the same margin. The complete calculation covers 1,294 closed spectrum cells and 23,955 coherence tiles.

### 67.1. Exact rational replay

The standard-library replay includes both the three additional cold-sector checks and the complete occupation cover.

```python
"""Exact full-fiber certificate with independently proved wider finite warm gain.

Root odds (2,16), q in [333/5000,27/400], every complex PSD rank/energy.
Merged section 66 rational primitives are retained verbatim. Three supplied
extra cold sectors are replayed with the pinned original interval engine;
the two original cold theorems are consumed. Standard library, one process,
no network/subprocess/file writes. Read only this file for its digest.
Run: python3.12 -B replay.py > receipt.json
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
import sys
import hashlib
from pathlib import Path
import time
import resource

assert sys.version_info >= (3, 12)
sys.dont_write_bytecode = True
Q0, Q1 = Q(333,5000), Q(27,400)
SC = Q(23,1000)
S_GAIN, V_GAIN = Q(1,500), Q(19,20)  # Original section 64 rectangle.
S_WIDE, V_WIDE = Q(1,625), Q(17,20)
S_WIDTH = SC / 2**14
S_CUTS = [Q(0), Q(1,1250), Q(3,2500), Q(3,2000), S_WIDE, S_GAIN, SC]
TARGET, FLOOR = Q(1,10_000_000), Q(11,100_000_000)
THETA, GAMMA = Q(71,156), Q(9,4*4097)
WARM_GAIN, WIDE_GAIN = Q(49,2304), Q(1,50)
EXTRA_GAIN = WARM_GAIN-Q(1,50)
LAMBDA = Q(1056,273)
CEXP, TILT = Q(27254048792,10**12), Q(26,25)
SCALE = 10**12
V_CUTS = [Q(0), V_WIDE, Q(9,10), Q(23,25), Q(47,50), V_GAIN,
          Q(97,100), Q(39,40), Q(977,1000), Q(489,500), Q(979,1000),
          Q(1959,2000), Q(49,50), Q(197,200), Q(99,100), Q(993,1000),
          Q(199,200), Q(997,1000), Q(1)]
V_SECTOR_CUTS = [Q(0), V_WIDE, Q(23,25), Q(47,50), V_GAIN, Q(49,50), Q(1)]

def sqrt_up(v):
    """Least multiple of 10^-12 whose square is >= v."""
    assert v >= 0
    n = isqrt(v.numerator*SCALE*SCALE//v.denominator)
    if n*n*v.denominator < v.numerator*SCALE*SCALE:
        n += 1
    ans = Q(n,SCALE)
    assert ans*ans >= v
    assert n == 0 or Q(n-1,SCALE)**2 < v
    return ans


def hellinger_tile(a,b,l,r):
    """Lower bound for weighted measured-recovery Hellinger on a closed tile.

    Uses (p-q)^2/(p+q+2 sqrt(pq)), with factored homogeneous
    complementary terms. All denominators are bounded ABOVE.
    """
    g = min(l*l*(1-l)**2, r*r*(1-r)**2)
    # Row 0, outcome 0: both probabilities increase in s, decrease in v.
    p, q = 1-(1-b)*l, 1-(1-b)*l*(2-l)
    d0 = p+q+2*sqrt_up(p*q)
    # Row 1, outcome 1: both probabilities decrease in s and v.
    p, q = 1-a*l, 1-a*l*(2-l)
    d1 = p+q+2*sqrt_up(p*q)
    # The two other terms combine exactly as
    # 2 s(1-s) v(1-v)^2 / (1+sqrt(2-v))^2.
    h = min(l*(1-l)**2, r*(1-r)**2)
    d2 = (1+sqrt_up(2-l))**2
    return (a*(1-a)**2*g/d0 + a*a*(1-a)*g/d1
            +2*a*(1-a)*h/d2)


def log_series(v):
    assert 1 <= v <= 2
    z = (v-1)/(v+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(16):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(33*(1-z2))


L2, U2 = log_series(Q(2))


@lru_cache(maxsize=512)
def logs(v):
    assert v > 0
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    while v < 1:
        v *= 2
        k -= 1
    lo, hi = log_series(v)
    if k >= 0:
        return lo+k*L2, hi+k*U2
    return lo+k*U2, hi+k*L2


AL, AU = Q(255,1456)/U2, Q(255,1456)/L2
CL = 1-AU/GAMMA*logs(Q(4097,4096))[1]


@lru_cache(maxsize=512)
def cube_up(v):
    assert 0 <= v <= 1
    lo, hi = 0, SCALE
    while lo < hi:
        m = (lo+hi)//2
        if m**3*v.denominator >= v.numerator*SCALE**3:
            hi = m
        else:
            lo = m+1
    ans = Q(lo,SCALE)
    assert ans**3 >= v
    assert lo == 0 or Q(lo-1,SCALE)**3 < v
    return ans


@lru_cache(maxsize=512)
def entropy_lower(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[1]-(1-s)*logs(1-s)[1]


def entropy_upper(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[0]-(1-s)*logs(1-s)[0]


def alpha_lower_times(value):
    return (AL if value >= 0 else AU)*value


def alpha_upper_times(value):
    return (AU if value >= 0 else AL)*value


def cold_cell(a,b):
    """Signed cold nonentropy part, uniformly on [a,b] x [Q0,Q1]."""
    x,y = cube_up(b),cube_up(1-a)
    assert 0 <= x < y <= 1
    A,B = y*y-x*x,y-x
    def f1(v): return (x*x+A*v)*(y-B*v)
    def f2(v): return (x+B*v)*(y*y-A*v)
    def d1(v): return A*y-B*x*x-2*A*B*v
    def d2(v): return B*y*y-A*x-2*A*B*v
    v0,v1 = (Q0-a)/(1-2*a),(Q1-a)/(1-2*a)
    assert 0 <= v0 <= v1 < 1
    assert d1(v1)>0 and d2(v1)>0
    derivative = -LAMBDA+272-(256*d1(v0)+16*d2(v0))/(1-2*a)
    assert derivative > 0
    bound = GAMMA*(CL-LAMBDA*Q0+256*(Q0-f1(v0))+16*(Q0-f2(v0)))
    return bound,derivative


def dual_correction_lower(a):
    """Increasing, analytically cancelled tilted entropy-dual correction."""
    d = CEXP*TILT+(1-CEXP*TILT)*a
    e = 1-(1-1/TILT)*a
    f = -a*logs(d)[1]-(1-a)*logs(e)[1]
    assert f >= 0
    return AL*f


def kl_tile(a,b,l,r):
    # Joint monotonicity of d(p||q) along each ordered coordinate.
    p0, q0 = 1-(1-a)*r, 1-(1-b)*l*(2-l)
    p1, q1 = b*r, a*l*(2-l)
    def lower(p,q):
        return p*logs(p/q)[0]+(1-p)*logs((1-p)/(1-q))[0]
    row0 = lower(p0,q0) if 0<q0<p0<1 else Q(0)
    row1 = lower(p1,q1) if 0<p1<q1<1 else Q(0)
    return a*max(Q(0),row0)+(1-b)*max(Q(0),row1)


def recovery_correction_lower(a,b,l,r):
    """Uniform lower bound for the full entropy/warm cost on a v-cell.

    Two entropy tangents give a function affine in v and concave in s.
    Its four corners suffice. The extra recovery term is bounded below
    on the whole cell, not merely evaluated at its corners.
    """
    assert 0 < a < b <= SC and 0 <= l < r <= 1
    m = (a+b)/2
    anchor = min(r,max(l,Q(994,1000)))
    assert 0 < anchor < 1
    p1,p2 = (1-m)*anchor,m*anchor
    z,w = p1/(1-p1),p2/(1-p2)
    lz = logs(z*w)[0]
    L1,L2v = logs(1+z)[1],logs(1+w)[1]
    # A = 2 theta + alpha log(z*w) >= -4. Then the tangent
    # function has second s-derivative <= -alpha/[s(1-s)]+8 < 0.
    assert 2*THETA+alpha_lower_times(lz) >= -4
    assert AL > Q(1,4) and SC*(1-SC) < Q(1,32)
    corners=[]
    for s in (a,b):
        for v in (l,r):
            u=s*(1-s)*v
            expr=entropy_lower(s)-s*L1-(1-s)*L2v+u*lz
            corners.append(2*THETA*u+alpha_lower_times(expr))
    g=min(l*l*(1-l)*(1-l),r*r*(1-r)*(1-r))
    recovery=AL*max(a*(1-a)*g,hellinger_tile(a,b,l,r),kl_tile(a,b,l,r))
    # Uniform minimum of theta*u/50 on a tile wholly in the gain regime.
    gain = THETA*a*(1-a)*l/50 if b<=S_GAIN and l>=V_GAIN else Q(0)
    return min(corners)+recovery+gain,recovery


def algebra_audit():
    """Exact arithmetic for every finite warm-gain constant and physical CAR."""
    emax=Q(21,10)*S_GAIN
    assert emax==Q(21,5000) < Q(1,3)
    assert emax < Q(13,200)**2
    b2min=1-2*S_GAIN
    t2min=b2min-emax
    assert b2min==Q(249,250) and t2min==Q(4959,5000)
    assert t2min>Q(199,200)**2
    assert Q(199,200)/3-Q(13,200)==Q(4,15)
    amin2=S_GAIN*(1-V_GAIN+S_GAIN*V_GAIN)
    assert amin2==Q(519,5000000) < Q(13,125000) < Q(103,10000)**2
    assert Q(103,10000)+Q(13,200)+Q(1,200) < Q(81,1000)
    gap=Q(4,15)-Q(103,10000)
    assert gap>Q(1,4)
    assert 16*S_GAIN < Q(9,50)**2
    assert 9-18*Q(81,1000)**2 > Q(29,10)**2
    assert Q(189,20)<Q(31,10)**2
    off_floor=Q(29,10)-2*Q(9,50)*Q(31,10)
    assert off_floor==Q(223,125)>Q(7,4)
    assert Q(103,10000)/Q(4,15)<Q(1,25)
    # Cubing 2*(1/25)^(2/3)<1/4 eliminates every irrational.
    assert Q(8,625)<Q(1,64)
    # For 0<=z<=1/2, 2-2z-2z^2-z^3 >=3/8.
    assert 2-2*Q(1,2)-2*Q(1,2)**2-Q(1,2)**3==Q(3,8)>0
    assert Q(1,4)/9==Q(1,36)
    assert Q(1,4)*Q(1,36)==Q(1,144)
    assert Q(1,144)*Q(7,4)**2==Q(49,2304)>Q(1,50)
    assert Q(2)+Q(49,2304)>Q(101,50)

    def poly_mul(a,b):
        out=[Q(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j]+=x*y
        return out
    # 9(1+z)^2(1+z^2)-8(1+z+z^2)^2
    #       = (1-z)^2(1+4z+z^2).
    lhs=[9*x-8*y for x,y in zip(poly_mul([1,2,1],[1,0,1]),
                                       poly_mul([1,1,1],[1,1,1]))]
    assert lhs==poly_mul([1,-2,1],[1,4,1])
    # Difference of numerator and denominator in the second ratio.
    assert [x-y for x,y in zip([1,4,1,0,0],
                               poly_mul([1,1,1],[1,1,1]))]==[0,2,-2,-2,-1]
    # ||Off_Q D||^2 identity: diag coefficients and Re(c00 conj(c11)).
    # m=(c00+sqrt(8)c11)/3; cross coefficients here divide out sqrt(8).
    assert [18-2,18-16,-4]==[16,2,-4]

    jw=[[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]
    jc=[[0,1,0,0],[0,0,0,0],[0,0,0,-1],[0,0,0,0]]
    ident=[[int(i==j) for j in range(4)] for i in range(4)]
    zero=[[0]*4 for _ in range(4)]
    def mm(a,b):
        return [[sum(a[i][k]*b[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    def adj(a): return [list(row) for row in zip(*a)]
    def add(a,b): return [[a[i][j]+b[i][j] for j in range(4)]
                          for i in range(4)]
    for j in (jw,jc):
        assert mm(j,j)==zero
        assert add(mm(j,adj(j)),mm(adj(j),j))==ident
    assert add(mm(jw,jc),mm(jc,jw))==zero
    assert add(mm(jw,adj(jc)),mm(adj(jc),jw))==zero
    d=[Q(1,9*4097),Q(4096,9*4097),Q(8,9*4097),Q(8*4096,9*4097)]
    for jump,t in ((jw,2),(jc,16)):
        for i in range(4):
            for j in range(4):
                if jump[i][j]:
                    assert d[j]==t**3*d[i]
    assert 1-Q(255,1456)/Q(9,28)==THETA
    assert GAMMA==Q(9,4*(1+16**3))
    assert Q(9,4*(1+2**3))==Q(1,4)
    assert Q(8,9)*Q(1,4)==Q(2,9)
    return {'warm_small_energy_cap':str(emax),
            'rare_block_norm_square_upper':str(amin2),
            'spectral_gap_lower':str(gap),
            'crossing_off_norm_coefficient_lower':str(off_floor),
            'proved_energy_gain_coefficient':str(Q(49,2304)),
            'used_energy_gain_coefficient':'1/50',
            'signed_CAR_and_Gibbs_ratios':'PASS',
            'directed_scalar_ratio_identity':'PASS'}



def wider_warm_audit():
    """Every rational step of the independent complex-matrix proof."""
    emax=Q(21,10)*S_WIDE
    assert emax==Q(21,6250)<Q(29,500)**2 and emax<Q(1,3)
    rare2=S_WIDE*(1-V_WIDE+S_WIDE)
    assert rare2<Q(39,2500)**2
    t2=1-2*S_WIDE-emax
    assert t2>Q(249,250)**2
    assert Q(249,250)/3-Q(29,500)==Q(137,500)
    thermal_error=Q(39,2500)+Q(29,500)+Q(1,250)
    assert thermal_error<Q(2,25)
    gap=Q(137,500)-Q(39,2500)
    assert gap>Q(1,4)
    assert 16*S_WIDE==Q(4,25)**2
    assert 9-18*Q(2,25)**2>Q(149,50)**2
    assert Q(189,20)<Q(31,10)**2
    off=Q(149,50)-2*Q(4,25)*Q(31,10)
    assert off==Q(497,250)>Q(99,50)
    ratio=Q(39,2500)/Q(137,500)
    assert ratio<Q(57,1000)
    assert 8*Q(57,1000)**2<Q(11,20)**6
    z=Q(11,20)
    assert 2-2*z-2*z*z-z**3==Q(1029,8000)>0
    crossing_gap=(1-z)**2/9
    assert crossing_gap==Q(9,400)
    proved=Q(1,4)*crossing_gap*Q(99,50)**2
    assert proved==Q(88209,4000000)>WIDE_GAIN
    assert WIDE_GAIN<WARM_GAIN<Q(1,10)
    return {'small_energy_cap':str(emax),
            'rare_block_norm_square_upper':str(rare2),
            'thermal_t_square_lower':str(t2),
            'high_eigenvalue_lower':'137/500',
            'low_eigenvalue_upper':'39/2500',
            'spectral_gap_lower':str(gap),
            'thermal_error_upper':str(thermal_error),
            'crossing_off_norm_coefficient_lower':str(off),
            'crossing_S_eigenvalue_ratio_upper':str(ratio),
            'directed_scalar_ratio_gap_lower':str(crossing_gap),
            'proved_extra_coefficient':str(proved),
            'used_extra_coefficient':str(WIDE_GAIN),
            'large_energy_branch':'2+1/50 < 21/10',
            'complex_phases':'trace/modulus identity, complex Sylvester equation and unitarily invariant norms',
            'ranks':'zero low eigenvalues admitted; high projection rank two'}


# Priority preserves both original cold sectors; all extra boxes are admitted
# only after the actual exact cold replay below has succeeded.
COLD_SECTORS = [
    ('cold_original_1', Q(1,1250), Q(3,2500), Q(19,20), Q(1),
     Q(1,25), Q(17,250), Q(1,50000)),
    ('cold_original_2', Q(3,2500), Q(1,500), Q(49,50), Q(1),
     Q(1,25), Q(17,250), Q(1,100000)),
    ('cold_extra_56', Q(1,1250), Q(3,2500), Q(23,25), Q(1),
     Q(33,500), Q(17,250), Q(1,100000)),
    ('cold_extra_392', Q(1,1250), Q(3,2000), Q(47,50), Q(1),
     Q(8,125), Q(17,250), Q(1,100000)),
    ('cold_extra_380', Q(3,2500), Q(1,625), Q(47,50), Q(1),
     Q(33,500), Q(17,250), Q(1,100000)),
]


def cold_sector(a,b,l,r):
    for name,sa,sb,va,vb,qa,qb,margin in COLD_SECTORS:
        if sa<=a<b<=sb and va<=l<r<=vb and qa<=Q0<=Q1<=qb:
            return name,margin
    return None


def gain_on_tile(a,b,l,r):
    # Both conclusions hold in the overlap; retain the larger OLD gain there.
    if b<=S_GAIN and l>=V_GAIN:
        return WARM_GAIN,'original_warm_gain_recovery'
    if b<=S_WIDE and l>=V_WIDE:
        return WIDE_GAIN,'wider_warm_gain_recovery'
    return Q(0),'baseline_recovery'


def tile_cover(a,b,cold,raw):
    cuts=V_SECTOR_CUTS if raw>FLOOR else V_CUTS
    todo=[(l,r,0) for l,r in zip(cuts,cuts[1:])]
    todo.sort(key=lambda t:-abs((t[0]+t[1])/2-Q(939,1000)))
    accepted=[]
    tested=0
    while todo:
        l,r,depth=todo.pop()
        assert all(not l<c<r for c in V_SECTOR_CUTS)
        tested+=1
        sector=cold_sector(a,b,l,r)
        if sector is not None:
            mode,value=sector
        elif raw>FLOOR:
            mode,value='tilted_dual',raw
        else:
            correction,_=recovery_correction_lower(a,b,l,r)
            gain,mode=gain_on_tile(a,b,l,r)
            # The inherited primitive ALREADY includes theta*u/50 on the old
            # rectangle. Add only the difference to the selected union gain.
            inherited=Q(1,50) if b<=S_GAIN and l>=V_GAIN else Q(0)
            assert gain>=inherited
            correction+=THETA*a*(1-a)*l*(gain-inherited)
            value=cold+correction
        if value>FLOOR:
            accepted.append((l,r,value,depth,mode))
        elif depth<10:
            m=(l+r)/2
            todo.extend([(m,r,depth+1),(l,m,depth+1)])
        else:
            return None,tested
    accepted.sort()
    end=Q(0)
    for l,r,_,_,_ in accepted:
        assert l==end
        end=r
    assert end==1 and sum((r-l for l,r,_,_,_ in accepted),Q(0))==1
    return accepted,tested



COLD_SOURCE = '"""Outward fixed-rational continuum certificate for cold_bound.py.\n\nOnly Python\'s integer arithmetic is used for certificate inequalities.\nRun: python3 exact_replay.py\n"""\nfrom fractions import Fraction as Q\nfrom math import isqrt\nimport hashlib\nimport json\nimport sys\nfrom pathlib import Path\nfrom functools import lru_cache\n\nsys.dont_write_bytecode=True\n\nSCALE=10**24\n\n\ndef floor_ratio(n,d):\n    return n//d\n\n\ndef ceil_ratio(n,d):\n    return -((-n)//d)\n\n\ndef icbrt(n):\n    assert n>=0\n    a,b=0,1 << ((n.bit_length()+2)//3)\n    while a+1<b:\n        m=(a+b)//2\n        if m**3<=n:\n            a=m\n        else:\n            b=m\n    return b if b**3<=n else a\n\n\nclass I:\n    __slots__=(\'lo\',\'hi\')\n    def __init__(self,a,b=None,raw=False):\n        if raw:\n            self.lo,self.hi=a,b\n        else:\n            a=Q(a)\n            b=a if b is None else Q(b)\n            self.lo=floor_ratio(a.numerator*SCALE,a.denominator)\n            self.hi=ceil_ratio(b.numerator*SCALE,b.denominator)\n        assert self.lo<=self.hi\n    @staticmethod\n    def lift(x):\n        return x if isinstance(x,I) else I(x)\n    def __add__(self,y):\n        y=I.lift(y)\n        return I(self.lo+y.lo,self.hi+y.hi,raw=True)\n    __radd__=__add__\n    def __neg__(self):\n        return I(-self.hi,-self.lo,raw=True)\n    def __sub__(self,y):\n        return self+-I.lift(y)\n    def __rsub__(self,y):\n        return I.lift(y)+-self\n    def __mul__(self,y):\n        y=I.lift(y)\n        z=[self.lo*y.lo,self.lo*y.hi,self.hi*y.lo,self.hi*y.hi]\n        return I(floor_ratio(min(z),SCALE),ceil_ratio(max(z),SCALE),raw=True)\n    __rmul__=__mul__\n    def inv(self):\n        assert self.lo>0 or self.hi<0\n        return I(floor_ratio(SCALE*SCALE,self.hi),ceil_ratio(SCALE*SCALE,self.lo),raw=True)\n    def __truediv__(self,y):\n        return self*I.lift(y).inv()\n    def __rtruediv__(self,y):\n        return I.lift(y)*self.inv()\n    def __pow__(self,n):\n        assert isinstance(n,int) and n>=0\n        if n==0:\n            return I(1)\n        if n==2:\n            a,b=self.lo,self.hi\n            low=0 if a<=0<=b else min(a*a,b*b)\n            return I(floor_ratio(low,SCALE),ceil_ratio(max(a*a,b*b),SCALE),raw=True)\n        z=I(1)\n        for _ in range(n):\n            z=z*self\n        return z\n    def sqrt(self):\n        assert self.lo>=0\n        a=isqrt(self.lo*SCALE)\n        b=isqrt(self.hi*SCALE)\n        return I(a,b+(b*b<self.hi*SCALE),raw=True)\n    def cbrt(self):\n        assert self.lo>=0\n        a=icbrt(self.lo*SCALE*SCALE)\n        b=icbrt(self.hi*SCALE*SCALE)\n        return I(a,b+(b**3<self.hi*SCALE*SCALE),raw=True)\n    def log(self):\n        assert self.lo>0\n        a=log_point(Q(self.lo,SCALE))\n        b=log_point(Q(self.hi,SCALE))\n        return I(a[0],b[1])\n    def cap(self,upper):\n        upper=I.lift(upper)\n        return I(min(self.lo,upper.lo),min(self.hi,upper.hi),raw=True)\n    def show(self):\n        return [str(Q(self.lo,SCALE)),str(Q(self.hi,SCALE))]\n\n\ndef log_series(x):\n    z=(x-1)/(x+1)\n    z2=z*z\n    p=z\n    sm=Q(0)\n    for j in range(24):\n        sm+=2*p/(2*j+1)\n        p*=z2\n    return sm,sm+2*p/(49*(1-z2))\n\n\nLOG2=log_series(Q(2))\n\n\n@lru_cache(maxsize=2048)\ndef log_point(x):\n    j=0\n    while x>=2:\n        x/=2\n        j+=1\n    while x<1:\n        x*=2\n        j-=1\n    a,b=log_series(x)\n    c,d=LOG2 if j>=0 else LOG2[::-1]\n    return a+j*c,b+j*d\n\n\nLN2=I(*LOG2)\nALPHA=I(Q(255,1456))/LN2\nGAMMA=I(Q(9,4*4097))\nTHETA=I(Q(71,156))\nLAM=I(Q(1056,273))\nCC=1-ALPHA/GAMMA*I(Q(4097,4096)).log()\n\n\n@lru_cache(maxsize=2048)\ndef hpoint(x):\n    if x==0 or x==1:\n        return I(0)\n    x=I(x)\n    return -x*x.log()-(1-x)*(1-x).log()\n\n\ndef entropy(x):\n    """Range from endpoint concavity/monotonicity, including zero."""\n    assert 0<=x.lo<=x.hi<=SCALE\n    a,b=Q(x.lo,SCALE),Q(x.hi,SCALE)\n    ha,hb=hpoint(a),hpoint(b)\n    low=min(ha.lo,hb.lo)\n    high=LN2.hi if 2*x.lo<=SCALE<=2*x.hi else max(ha.hi,hb.hi)\n    return I(low,high,raw=True)\n\n\ndef cell_bounds(sa,sb,va,vb,qa,qb,ka,kb):\n    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)\n    u=s*(1-s)*v\n    Ehi=I(kb)*u\n    # Lower and upper energy ratios are independent of the physical variables.\n    Elo=I(ka)*u\n    ell=s-u\n    # s-u = s[1-(1-s)v] has dependency; this form keeps ell nonnegative.\n    ell=s*(1-(1-s)*v)\n    assert ell.lo>=0\n    beta=(1-s-u-Ehi).sqrt()/3-Ehi.sqrt()\n    rare=ell.sqrt()\n    assert beta.lo>rare.hi\n    angle=(u.sqrt()/(beta-rare)).cap(s.sqrt()/beta)\n    assert angle.hi<SCALE\n    graph=angle/(1-angle**2).sqrt()\n    m=beta**2-ell\n    assert m.lo>0\n    kappa=(1-s-m)/m\n    assert kappa.lo>=SCALE\n    rootk=kappa.sqrt()\n    traceL=(1+I(8).sqrt())/3\n    tau=traceL+(2-traceL**2).sqrt()*Ehi.sqrt()\n    z=tau*(Ehi/2).sqrt()+s/2\n    d=2*z*(1/m+1/(1-s-ell-m)).sqrt()\n    xi=(q-s)/(1-2*s)\n    assert 0<xi.lo<xi.hi<SCALE//2\n    a=(xi*(1-xi)).sqrt()\n    b,c=1-xi,xi\n    coef=(176*(b+c*rootk+a*graph)**2\n          +96*(b*rootk+c+a*graph)**2\n          +544*a*a*rootk-272*a*a)\n    assert coef.lo>0\n    over=(272*a*ell+2*a*(176*c+96*b)*d*s.sqrt()+s*coef)\n    lhigh=(b+2*a*angle+c*angle**2).cap(1)\n    hlow=(c+2*a*angle+b*angle**2).cap(1)\n    ll=(a*(1+angle**2)+angle).cap(1)\n    eroot=ell.cbrt()\n    cross=((256*eroot**2+16*eroot)*lhigh**2\n           +(256*eroot+16*eroot**2)*hlow**2+272*ell*ll**2)\n    x,y=s.cbrt(),(1-s).cbrt()\n    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2\n             +(256*x*y*y+16*x*x*y)*xi**2)\n    cold=GAMMA*(surplus-over-cross)\n    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)\n    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)\n    deficit=GAMMA*(base-over-cross)+THETA*Elo+ALPHA*(entropy(s)-H)\n    return cold,deficit\n\n\ndef warm_only(sa,sb,va,vb,qa,qb,k):\n    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)\n    xi=(q-s)/(1-2*s)\n    x,y=s.cbrt(),(1-s).cbrt()\n    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2\n             +(256*x*y*y+16*x*x*y)*xi**2)\n    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)\n    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)\n    return GAMMA*(base-surplus)+THETA*k*s*(1-s)*v+ALPHA*(entropy(s)-H)\n\n\ndef uniform_grid(a,b,n):\n    return [a+(b-a)*i/n for i in range(n+1)]\n\n\ndef certify(domain,energy_intervals,cold_target=None,delta_target=None):\n    """A partition proves entire closed cells; unsuccessful cells bisect."""\n    # The widths normalize bisection, not any analytic estimate.\n    widths=[b-a for a,b in domain]\n    stack=[tuple(domain)]\n    count=0\n    mincold=None\n    mindelta=None\n    mincoldcell=None\n    mindeltacell=None\n    maxdepth=0\n    total_volume=Q(0)\n    depths=[0]\n    while stack:\n        box=stack.pop()\n        depth=depths.pop()\n        (sa,sb),(va,vb),(qa,qb)=box\n        cs=[]\n        ds=[]\n        for ka,kb in energy_intervals:\n            c,d=cell_bounds(sa,sb,va,vb,qa,qb,ka,kb)\n            cs.append(c.lo)\n            ds.append(d.lo)\n        if delta_target is not None:\n            ds.append(warm_only(sa,sb,va,vb,qa,qb,energy_intervals[-1][1]).lo)\n        cmin,dmin=min(cs),min(ds)\n        ok=(cold_target is None or Q(cmin,SCALE)>cold_target)\n        ok=ok and (delta_target is None or Q(dmin,SCALE)>delta_target)\n        if ok:\n            count+=1\n            volume=Q(1)\n            for aa,bb in box:\n                volume*=bb-aa\n            total_volume+=volume\n            if mincold is None or cmin<mincold:\n                mincold,mincoldcell=cmin,box\n            if mindelta is None or dmin<mindelta:\n                mindelta,mindeltacell=dmin,box\n            maxdepth=max(maxdepth,depth)\n            continue\n        if depth>=24:\n            raise AssertionError((\'uncertified\',box,Q(cmin,SCALE),Q(dmin,SCALE)))\n        dim=max(range(3),key=lambda i:(box[i][1]-box[i][0])/widths[i])\n        left,right=list(box),list(box)\n        a,b=box[dim]\n        m=(a+b)/2\n        left[dim]=(a,m)\n        right[dim]=(m,b)\n        stack.extend([tuple(left),tuple(right)])\n        depths.extend([depth+1,depth+1])\n    domain_volume=Q(1)\n    for aa,bb in domain:\n        domain_volume*=bb-aa\n    assert total_volume==domain_volume\n    result=dict(accepted_closed_cells=count,max_bisection_depth=maxdepth,\n                exact_partition_volume=str(total_volume))\n    if cold_target is not None:\n        result.update(min_cold_lower_exact=str(Q(mincold,SCALE)),\n                      cold_minimum_cell=[[str(a),str(b)] for a,b in mincoldcell])\n    if delta_target is not None:\n        result.update(min_deficit_lower_exact=str(Q(mindelta,SCALE)),\n                      deficit_minimum_cell=[[str(a),str(b)] for a,b in mindeltacell])\n    return result\n\n'

SOURCE_SHA256 = {'../next-wu-cold-warm-combined-fibers-20261204/proof.txt': '6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8', '../next-wu-cold-warm-combined-fibers-20261204/replay.py': '36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356', '../next-wu-cold-warm-combined-fibers-20261204/receipt.json': '2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93', '../next-wu-finite-warm-coherence-20261204/proof.txt': '0ab1f517044642af35d9c00b161eacc38100775046d39ad8e08d7f53ffc3baae', '../next-wu-finite-warm-coherence-20261204/replay.py': '3dd688fedcd10f9c56ea1720e653ed02701b7d7ad0727fc89d4a17c9a0eca121', '../next-wu-cold-cross-spectral-gap-20261204/proof.txt': '2e423a2058160d28a804e912c858c75c585554e8ca085de06b73edae6e46426b', '../next-wu-cold-cross-spectral-gap-20261204/exact_replay.py': '7da821343a044ff013f9580b31e6ad8d9ea79fe7c59ddc4c68cac82329d9a428', '../next-wu-cold-cross-spectral-gap-20261204/exact-test.json': 'f121afa6e2b907f5ee49526f90b6d030461e3a8c86db0e96e1bff6f60e67e197', '../next-wu-cold-warm-lower-fibers-20261204/brief.txt': '4f0c36c67cdd357b53ee101b83f5c32a13b6d22d60333db080ee1c9e6e876e4a', '../next-wu-cold-warm-lower-fibers-20261204/wider-warm-bound.txt': '40d57efedcc1437905120eed4ff384d83b31a6a6d9a5530c38bb53832cf3c33e'}

INHERITED_PRIMITIVE_AST_SHA256 = {'sqrt_up': 'ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d', 'hellinger_tile': '211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313', 'log_series': '4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959', 'logs': '4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96', 'cube_up': '9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682', 'entropy_lower': 'aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2', 'entropy_upper': 'ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04', 'alpha_lower_times': '3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4', 'alpha_upper_times': 'e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab', 'cold_cell': '94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148', 'dual_correction_lower': '69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec', 'kl_tile': 'f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996', 'recovery_correction_lower': '634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4', 'algebra_audit': '9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52'}

def replay_extra_cold_sectors():
    ns={'__name__':'pinned_cold_interval_engine'}
    exec(compile(COLD_SOURCE,'<embedded pinned cold interval engine>','exec'),ns)
    energies=[(Q(2)+Q(i,8),Q(2)+Q(i+1,8)) for i in range(16)]
    result=[]
    for sector,expected in zip(COLD_SECTORS[2:],(56,392,380)):
        name,sa,sb,va,vb,qa,qb,margin=sector
        started=time.monotonic()
        cert=ns['certify']([(sa,sb),(va,vb),(qa,qb)],energies,delta_target=margin)
        assert cert['accepted_closed_cells']==expected
        assert Q(cert['min_deficit_lower_exact'])>margin>FLOOR
        result.append({'sector':name,'closed_domain_s_v_q':[
            [str(sa),str(sb)],[str(va),str(vb)],[str(qa),str(qb)]],
            'all_energy_strict_margin':str(margin),
            'energy_ratio_bin_endpoints':[str(energies[0][0])]+[str(b) for _,b in energies],
            'energy_above_4u':'included by unconditional cold nonnegativity and warm_only floor',
            'certificate':cert,
            'elapsed_seconds_display_only':time.monotonic()-started})
        print(name+': exact all-energy PASS ('+str(expected)+' cells)',file=sys.stderr,flush=True)
    return result


def main():
    started=time.monotonic()
    old_audit=algebra_audit()
    wide_audit=wider_warm_audit()
    old_audit['inherited_primitive_gain_coefficient']=old_audit['used_energy_gain_coefficient']
    old_audit['used_energy_gain_coefficient']=str(WARM_GAIN)
    old_audit['additional_gain_over_inherited_primitive']=str(EXTRA_GAIN)
    assert Q(0)<EXTRA_GAIN and Q(1,50)+EXTRA_GAIN==WARM_GAIN
    assert CEXP.numerator**765*2**3976>CEXP.denominator**765
    assert 2*THETA/Q(255,1456)==Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA==272-LAMBDA
    assert 0<CEXP*TILT<1 and TILT>1
    assert CEXP*TILT+(1-CEXP*TILT)*SC<Q(1,16)
    assert L2>Q(1,2) and FLOOR>TARGET
    assert S_WIDE<S_GAIN<SC<Q0<Q1<Q(1,5)
    assert Q0==Q(333,5000) and Q1==Q(27,400)
    assert all(a<b for a,b in zip(S_CUTS,S_CUTS[1:]))
    assert all(a<b for a,b in zip(V_CUTS,V_CUTS[1:]))
    assert all(a<b for a,b in zip(V_SECTOR_CUTS,V_SECTOR_CUTS[1:]))
    assert S_CUTS[0]==0 and S_CUTS[-1]==SC
    assert V_CUTS[0]==0 and V_CUTS[-1]==1
    assert set(V_SECTOR_CUTS)<=set(V_CUTS)
    assert {Q(1,1250),Q(3,2500),Q(3,2000),S_WIDE,S_GAIN}<=set(S_CUTS)
    assert {V_WIDE,Q(23,25),Q(47,50),V_GAIN,Q(49,50)}<=set(V_SECTOR_CUTS)
    extra_cold_certificates=replay_extra_cold_sectors()
    scalar_started=time.monotonic()
    roots=list(zip(S_CUTS,S_CUTS[1:]))
    stack=[(a,b,0) for a,b in reversed(roots)]
    methods=[s[0] for s in COLD_SECTORS]+[
        'tilted_dual','original_warm_gain_recovery','wider_warm_gain_recovery','baseline_recovery']
    counts={k:0 for k in methods}
    areas={k:Q(0) for k in methods}
    minima={k:None for k in methods}
    partition=hashlib.sha256()
    endpoint,total=Q(0),Q(0)
    tested=leaves=v_tested=max_s_depth=max_v_depth=0
    failed_covers=recovery_strips=0
    minimum=min_derivative=min_raw=None
    for_s_cuts=set()
    recovery_hull=None
    while stack:
        a,b,depth=stack.pop()
        tested+=1
        assert all(not a<c<b for c in S_CUTS)
        cold,derivative=cold_cell(a,b)
        raw=cold+dual_correction_lower(a)
        cover=None
        if raw>FLOOR or (a>0 and b-a<=S_WIDTH):
            cover,nt=tile_cover(a,b,cold,raw)
            v_tested+=nt
            if cover is None:
                failed_covers+=1
        if cover is None:
            assert depth<32,(str(a),str(b),str(raw))
            m=(a+b)/2
            stack.extend([(m,b,depth+1),(a,m,depth+1)])
            continue
        assert a==endpoint
        endpoint=b
        total+=b-a
        for_s_cuts.update((a,b))
        leaves+=1
        max_s_depth=max(max_s_depth,depth)
        min_derivative=derivative if min_derivative is None else min(min_derivative,derivative)
        min_raw=raw if min_raw is None else min(min_raw,raw)
        if any('recovery' in t[4] for t in cover):
            recovery_strips+=1
            recovery_hull=([a,b] if recovery_hull is None
                           else [min(a,recovery_hull[0]),max(b,recovery_hull[1])])
        for l,r,value,vd,mode in cover:
            sector=cold_sector(a,b,l,r)
            assert (sector is None)==(not mode.startswith('cold_'))
            if sector is not None:
                assert (mode,value)==sector
            assert value>FLOOR>TARGET
            counts[mode]+=1
            areas[mode]+=(b-a)*(r-l)
            max_v_depth=max(max_v_depth,vd)
            cell=[str(a),str(b),str(l),str(r)]
            partition.update(('|'.join(cell+[mode])+'\n').encode('ascii'))
            item=(value,cell,mode)
            if minima[mode] is None or value<minima[mode][0]:
                minima[mode]=item
            if minimum is None or value<minimum[0]:
                minimum=item
    assert endpoint==SC and total==SC and set(S_CUTS)<=for_s_cuts
    assert tested==2*leaves-len(roots)
    assert sum(areas.values(),Q(0))==SC
    expected_cold_areas={'cold_original_1':Q(1,50000),
        'cold_original_2':Q(1,62500),'cold_extra_56':Q(3,250000),
        'cold_extra_392':Q(3,250000),'cold_extra_380':Q(1,250000)}
    for name,area in expected_cold_areas.items():
        assert areas[name]==area and counts[name]>0
    assert sum(expected_cold_areas.values(),Q(0))==Q(1,15625)
    assert counts['original_warm_gain_recovery']>0
    assert counts['wider_warm_gain_recovery']>0 and min_raw<0
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert large_e>FLOOR and large_s>FLOOR
    bound,cell,method=minimum
    result={
        'status':'PASS',
        'verification_kind':'independent analytic wider warm proof, inherited signed physical lemmas, exact rational continuum replay; no Lean',
        'replay_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'read_source_sha256':SOURCE_SHA256,
        'inherited_primitive_ast_sha256':INHERITED_PRIMITIVE_AST_SHA256,
        'embedded_cold_source_prefix_sha256':hashlib.sha256(COLD_SOURCE.encode()).hexdigest(),
        'root_odds':[2,16],
        'physical_jumps':['|0><1| tensor I','diag(1,-1) tensor |0><1|'],
        'scope':'every complex trace-one PSD state, all warm occupations/energies, complex phases, multiplicities and ranks 1-4',
        'closed_q_interval':[str(Q0),str(Q1)],
        'strict_physical_margin':str(TARGET),
        'all_accepted_tile_bounds_exceed':str(FLOOR),
        'warm_gain_union':[
            {'region':'original section 64','positive_s_at_most':str(S_GAIN),
             'v_at_least':str(V_GAIN),'extra_E_over_2u':str(WARM_GAIN)},
            {'region':'independent wider variant','positive_s_at_most':str(S_WIDE),
             'v_at_least':str(V_WIDE),'extra_E_over_2u':str(WIDE_GAIN)}],
        'gain_overlap_rule':'maximum of available proved coefficients; no double counting',
        'original_warm_constant_audit':old_audit,
        'independent_wider_warm_constant_audit':wide_audit,
        'original_cold_dependencies':[
            {'sector':'cold_original_1','source_accepted_cells':173,
             'source_minimum_exact':'10247636115406463313/500000000000000000000000'},
            {'sector':'cold_original_2','source_accepted_cells':1912,
             'source_minimum_exact':'10039626021932962223/1000000000000000000000000'}],
        'cold_sector_priority':[{'sector':name,'s':[str(sa),str(sb)],
             'v':[str(va),str(vb)],'q':[str(qa),str(qb)],
             'all_energy_strict_margin':str(margin)}
             for name,sa,sb,va,vb,qa,qb,margin in COLD_SECTORS],
        'reproduced_extra_cold_certificates':extra_cold_certificates,
        'cold_admission':'whole closed tile containment, first priority; extra sectors independently replayed before scalar cover',
        'small_s_interval':['0',str(SC)],
        'initial_s_cuts':[str(x) for x in S_CUTS],
        'initial_v_cuts':[str(x) for x in V_CUTS],
        'raw_dual_v_cuts':[str(x) for x in V_SECTOR_CUTS],
        'accepted_s_cells':leaves,'tested_s_cells':tested,
        'accepted_v_tiles':sum(counts.values()),'tested_v_tiles':v_tested,
        'discarded_partial_v_covers':failed_covers,
        'accepted_tiles_by_method':counts,
        'exact_sv_area_by_method':{k:str(v) for k,v in areas.items()},
        'exact_total_cold_sv_area':str(sum(expected_cold_areas.values(),Q(0))),
        'exact_total_sv_area':str(sum(areas.values(),Q(0))),
        'exact_total_sqv_volume':str(SC*(Q1-Q0)),
        'max_s_bisection_depth_within_root':max_s_depth,
        'max_additional_v_bisection_depth':max_v_depth,
        'recovery_required_s_cells':recovery_strips,
        'recovery_s_hull':[str(x) for x in recovery_hull],
        'exact_s_partition_total_width':str(total),
        'all_required_s_and_v_cuts_respected':True,
        'closed_tile_partition_sha256':partition.hexdigest(),
        'partition_digest_format':'accepted s strips left to right, each v cover left to right; a|b|l|r|method plus newline',
        'minimum_bound_exact':str(bound),'minimum_bound_display_only':float(bound),
        'minimum_cell_s_v':cell,'minimum_cell_method':method,
        'minimum_by_method':{
            k:({'lower_exact':str(v[0]),'lower_display_only':float(v[0]),
                's_v_cell':v[1]} if v else None) for k,v in minima.items()},
        'minimum_cold_bracket_derivative_exact':str(min_derivative),
        'minimum_cold_bracket_derivative_display_only':float(min_derivative),
        'lowest_accepted_raw_dual_bound_exact':str(min_raw),
        'lowest_accepted_raw_dual_bound_display_only':float(min_raw),
        'large_energy_lower_bound_exact':str(large_e),
        'inherited_large_s_lower_bound_exact':str(large_s),
        'large_s_dependency':'pinned Theory 45.2: 4071 cells; inherited, not rerun',
        'arithmetic':'integer/Fraction; outward root/log bounds; no floating admission',
        'implementation':'one process; depth-first partitions; bounded LRU caches; no external packages',
        'python_version':sys.version.split()[0],
        'scalar_replay_elapsed_seconds_display_only':time.monotonic()-scalar_started,
        'elapsed_seconds_display_only':time.monotonic()-started,
        'maximum_resident_set_size_platform_units':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'resource_platform':sys.platform,
        'writes':'only requested replay.py, proof.txt, receipt.json; no Lean, worktrees, Git/network writes',
    }
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
```

### 67.2. Combined coverage

The remaining complete occupation-fiber interval at these odds is $1/10240<q<333/5000$.

## 追加锚（本行以下为增补区）

## 68. Lower complete occupation fibers from variable cold sectors

**定理 68.1 (Full complex PSD occupation fibers down to $329/5000$).** At cubic root odds $(2,16)$, every complex trace-one PSD two-mode CAR density with $329/5000\le q\le27/400$ has signed normalized deficit $\Delta>10^{-7}$. All warm energies, joint multiplicities, ranks and complex eigenframes are included. The homogeneous form of Wu (3.54) has deficit greater than $T/10^7$ for nonzero PSD observables whose powered density has the stated occupation, with $T$ from Theorem 66.1. [Wu v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

*Proof.* Use the physical jumps $e\otimes I$ and $Z\otimes e$, including the cold parity sign. For $s\ge23/1000$ or $E_2>1/3$ use the large-spectrum and large-energy branches of Theorem 66.1. At $s=0$ the cold closed-cell estimate applies with $u=K=0$. In the remaining range, retain the cold and entropy lower bound of §62 in the preceding volume and the finite gain $\theta u(49/2304)$ on $s\le1/500$, $v\ge19/20$, from the last estimate of Theorem 64.1.

The new sectors have a variable lower coherence cutoff. The replay lists 78 closed rectangles $[a,b]\times[l,r]$ in $(s,v)$, together with the common cold occupation interval $[329/5000,27/400]$. In each it applies Theorem 65.1, with the split of Theorem 65.2 between $E_2/u\in[2,4]$ and $E_2\ge4u$. The 16 closed bins in the first range use the lower endpoint for $\theta E_2$ and the upper endpoint for the bound on the signed cold remainder. Each cell also verifies the large-energy alternative. The resulting full deficit on those closed boxes is $>1/5000000$. The replay checks additional cold sectors from Theorem 67.2 and uses the two previously proved boxes of Theorem 65.2.

For the full occupation interval, the replay divides $q$ at $33/500$. It checks every closed spectrum and coherence tile throughout the respective occupation slab. A tile wholly contained in a certified cold sector has that sector's all-energy bound. The remaining tiles use the cold scalar term, an entropy dual or the four-corner entropy tangent bounds, and the maximum of the three recovery penalties of Theorem 62.1. The finite warm gain is included when the whole tile satisfies its hypotheses. Each closure uses exact log and root bounds and rational interval arithmetic. The two verified covers have 77,326 and 24,439 coherence tiles. Every accepted floor exceeds $11/10^8$.

The same replay records a rational point at $q=657/10000$, $s=143/100000$, $v=91/100$ where both the previous scalar estimate using the full warm gain and the current cold energy-bin estimate have strictly negative upper enclosures. This identifies a boundary of the sufficient estimates. The unrestricted physical inequality at that occupation remains open.

### 68.1. Exact rational replay

The following script reruns the numerical parts of the proof with rational arithmetic and the Python 3.12 standard library. It checks the three additional rectangular sectors, 78 variable sectors, and both full-fiber occupation covers.

```python
"""Standalone exact lower-full-fiber certificate for physical signed CAR.

Pinned combined warm/recovery primitives and verbatim cold interval code.
The three supplied extra boxes and the new staircase domains are replayed.
All mathematical decisions use integer/rational arithmetic. Standard library,
one process, no network or subprocesses, no file writes; reads only itself.
Run: python3.12 -B replay.py > receipt.json
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
import json
import sys
import hashlib
from pathlib import Path
import time
import resource

assert sys.version_info >= (3, 12)
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--progress',action='store_true')
ARGS=parser.parse_args()
Q0,Q1=Q(329,5000),Q(27,400)
SC = Q(23, 1000)
S_GAIN, V_GAIN = Q(1,500), Q(19,20)
S_WIDTH = SC / 2**14
S_CUTS = [Q(0), Q(1,1250), Q(3,2500), Q(3,2000), Q(1,625), S_GAIN, SC]
TARGET = Q(1, 10_000_000)
FLOOR = Q(11, 100_000_000)
THETA, GAMMA = Q(71, 156), Q(9, 4*4097)
WARM_GAIN = Q(49,2304)  # Proved in warm sibling, proof.txt (9), before rounding.
EXTRA_GAIN = WARM_GAIN-Q(1,50)
LAMBDA = Q(1056, 273)
CEXP = Q(27254048792, 10**12)
TILT = Q(26, 25)
SCALE = 10**12
V_CUTS = [Q(0), Q(4,5), Q(17,20), Q(7,8), Q(89,100), Q(9,10), Q(23,25), Q(47,50), V_GAIN, Q(97,100), Q(39,40),
          Q(977,1000), Q(489,500), Q(979,1000), Q(1959,2000), Q(49,50),
          Q(197,200), Q(99,100), Q(993,1000), Q(199,200), Q(997,1000), Q(1)]
V_SECTOR_CUTS = V_CUTS



def sqrt_up(v):
    """Least multiple of 10^-12 whose square is >= v."""
    assert v >= 0
    n = isqrt(v.numerator*SCALE*SCALE//v.denominator)
    if n*n*v.denominator < v.numerator*SCALE*SCALE:
        n += 1
    ans = Q(n,SCALE)
    assert ans*ans >= v
    assert n == 0 or Q(n-1,SCALE)**2 < v
    return ans


def hellinger_tile(a,b,l,r):
    """Lower bound for weighted measured-recovery Hellinger on a closed tile.

    Uses (p-q)^2/(p+q+2 sqrt(pq)), with factored homogeneous
    complementary terms. All denominators are bounded ABOVE.
    """
    g = min(l*l*(1-l)**2, r*r*(1-r)**2)
    # Row 0, outcome 0: both probabilities increase in s, decrease in v.
    p, q = 1-(1-b)*l, 1-(1-b)*l*(2-l)
    d0 = p+q+2*sqrt_up(p*q)
    # Row 1, outcome 1: both probabilities decrease in s and v.
    p, q = 1-a*l, 1-a*l*(2-l)
    d1 = p+q+2*sqrt_up(p*q)
    # The two other terms combine exactly as
    # 2 s(1-s) v(1-v)^2 / (1+sqrt(2-v))^2.
    h = min(l*(1-l)**2, r*(1-r)**2)
    d2 = (1+sqrt_up(2-l))**2
    return (a*(1-a)**2*g/d0 + a*a*(1-a)*g/d1
            +2*a*(1-a)*h/d2)


def log_series(v):
    assert 1 <= v <= 2
    z = (v-1)/(v+1)
    z2, power, lo = z*z, z, Q(0)
    for j in range(16):
        lo += 2*power/(2*j+1)
        power *= z2
    return lo, lo+2*power/(33*(1-z2))


L2, U2 = log_series(Q(2))


@lru_cache(maxsize=512)
def logs(v):
    assert v > 0
    k = 0
    while v >= 2:
        v /= 2
        k += 1
    while v < 1:
        v *= 2
        k -= 1
    lo, hi = log_series(v)
    if k >= 0:
        return lo+k*L2, hi+k*U2
    return lo+k*U2, hi+k*L2


AL, AU = Q(255,1456)/U2, Q(255,1456)/L2
CL = 1-AU/GAMMA*logs(Q(4097,4096))[1]


@lru_cache(maxsize=512)
def cube_up(v):
    assert 0 <= v <= 1
    lo, hi = 0, SCALE
    while lo < hi:
        m = (lo+hi)//2
        if m**3*v.denominator >= v.numerator*SCALE**3:
            hi = m
        else:
            lo = m+1
    ans = Q(lo,SCALE)
    assert ans**3 >= v
    assert lo == 0 or Q(lo-1,SCALE)**3 < v
    return ans


@lru_cache(maxsize=512)
def entropy_lower(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[1]-(1-s)*logs(1-s)[1]


def entropy_upper(s):
    if s == 0 or s == 1:
        return Q(0)
    return -s*logs(s)[0]-(1-s)*logs(1-s)[0]


def alpha_lower_times(value):
    return (AL if value >= 0 else AU)*value


def alpha_upper_times(value):
    return (AU if value >= 0 else AL)*value


def cold_cell(a,b):
    """Signed cold nonentropy part, uniformly on [a,b] x [Q0,Q1]."""
    x,y = cube_up(b),cube_up(1-a)
    assert 0 <= x < y <= 1
    A,B = y*y-x*x,y-x
    def f1(v): return (x*x+A*v)*(y-B*v)
    def f2(v): return (x+B*v)*(y*y-A*v)
    def d1(v): return A*y-B*x*x-2*A*B*v
    def d2(v): return B*y*y-A*x-2*A*B*v
    v0,v1 = (Q0-a)/(1-2*a),(Q1-a)/(1-2*a)
    assert 0 <= v0 <= v1 < 1
    assert d1(v1)>0 and d2(v1)>0
    derivative = -LAMBDA+272-(256*d1(v0)+16*d2(v0))/(1-2*a)
    assert derivative > 0
    bound = GAMMA*(CL-LAMBDA*Q0+256*(Q0-f1(v0))+16*(Q0-f2(v0)))
    return bound,derivative


def dual_correction_lower(a):
    """Increasing, analytically cancelled tilted entropy-dual correction."""
    d = CEXP*TILT+(1-CEXP*TILT)*a
    e = 1-(1-1/TILT)*a
    f = -a*logs(d)[1]-(1-a)*logs(e)[1]
    assert f >= 0
    return AL*f


def kl_tile(a,b,l,r):
    # Joint monotonicity of d(p||q) along each ordered coordinate.
    p0, q0 = 1-(1-a)*r, 1-(1-b)*l*(2-l)
    p1, q1 = b*r, a*l*(2-l)
    def lower(p,q):
        return p*logs(p/q)[0]+(1-p)*logs((1-p)/(1-q))[0]
    row0 = lower(p0,q0) if 0<q0<p0<1 else Q(0)
    row1 = lower(p1,q1) if 0<p1<q1<1 else Q(0)
    return a*max(Q(0),row0)+(1-b)*max(Q(0),row1)


def recovery_correction_lower(a,b,l,r):
    """Uniform lower bound for the full entropy/warm cost on a v-cell.

    Two entropy tangents give a function affine in v and concave in s.
    Its four corners suffice. The extra recovery term is bounded below
    on the whole cell, not merely evaluated at its corners.
    """
    assert 0 < a < b <= SC and 0 <= l < r <= 1
    m = (a+b)/2
    anchor = min(r,max(l,Q(994,1000)))
    assert 0 < anchor < 1
    p1,p2 = (1-m)*anchor,m*anchor
    z,w = p1/(1-p1),p2/(1-p2)
    lz = logs(z*w)[0]
    L1,L2v = logs(1+z)[1],logs(1+w)[1]
    # A = 2 theta + alpha log(z*w) >= -4. Then the tangent
    # function has second s-derivative <= -alpha/[s(1-s)]+8 < 0.
    assert 2*THETA+alpha_lower_times(lz) >= -4
    assert AL > Q(1,4) and SC*(1-SC) < Q(1,32)
    corners=[]
    for s in (a,b):
        for v in (l,r):
            u=s*(1-s)*v
            expr=entropy_lower(s)-s*L1-(1-s)*L2v+u*lz
            corners.append(2*THETA*u+alpha_lower_times(expr))
    g=min(l*l*(1-l)*(1-l),r*r*(1-r)*(1-r))
    recovery=AL*max(a*(1-a)*g,hellinger_tile(a,b,l,r),kl_tile(a,b,l,r))
    # Uniform minimum of theta*u/50 on a tile wholly in the gain regime.
    gain = THETA*a*(1-a)*l/50 if b<=S_GAIN and l>=V_GAIN else Q(0)
    return min(corners)+recovery+gain,recovery


def cold_sector(a,b,l,r):
    for name,sa,sb,va,vb,qa,qb,margin in COLD_TILES:
        if sa<=a<b<=sb and va<=l<r<=vb and qa<=Q0<=Q1<=qb:
            return name,margin
    return None


def floor24(value):
    return Q(value.numerator*10**24//value.denominator,10**24)


def ceil24(value):
    return -floor24(-value)


def tile_cover(a,b,cold,raw):
    """Closed v partition; cold containment takes priority on every tile."""
    cuts = set(V_CUTS)
    for _,sa,sb,va,vb,qa,qb,_ in COLD_TILES:
        if sa<=a<b<=sb and qa<=Q0<=Q1<=qb:
            cuts.update((va,vb))
    cuts = sorted(cuts)
    todo=[(l,r,0) for l,r in zip(cuts,cuts[1:])]
    todo.sort(key=lambda x: -abs((x[0]+x[1])/2-Q(913,1000)))
    accepted=[]
    tested=0
    while todo:
        l,r,depth=todo.pop()
        assert r <= V_GAIN or l >= V_GAIN
        assert r <= Q(49,50) or l >= Q(49,50)
        tested+=1
        sector=cold_sector(a,b,l,r)
        if sector is not None:
            mode,value=sector
        elif raw > FLOOR:
            mode,value='tilted_dual',raw
        else:
            correction,_=recovery_correction_lower(a,b,l,r)
            if b<=S_GAIN and l>=V_GAIN:
                # The unchanged primitive already adds theta*u/50. Retain
                # the full proved 49/2304 by adding its rational difference.
                correction+=THETA*a*(1-a)*l*EXTRA_GAIN
            value=cold+correction
            mode=('warm_gain_recovery' if b<=S_GAIN and l>=V_GAIN
                  else 'baseline_recovery')
        value=floor24(value)
        if value > FLOOR:
            accepted.append((l,r,value,depth,mode))
        elif depth < 16:
            m=(l+r)/2
            todo.extend([(m,r,depth+1),(l,m,depth+1)])
        else:
            return None,tested
    accepted.sort()
    end=Q(0)
    for l,r,_,_,_ in accepted:
        assert l==end
        end=r
    assert end==1 and sum((r-l for l,r,_,_,_ in accepted),Q(0))==1
    return accepted,tested


def algebra_audit():
    """Exact arithmetic for every finite warm-gain constant and physical CAR."""
    emax=Q(21,10)*S_GAIN
    assert emax==Q(21,5000) < Q(1,3)
    assert emax < Q(13,200)**2
    b2min=1-2*S_GAIN
    t2min=b2min-emax
    assert b2min==Q(249,250) and t2min==Q(4959,5000)
    assert t2min>Q(199,200)**2
    assert Q(199,200)/3-Q(13,200)==Q(4,15)
    amin2=S_GAIN*(1-V_GAIN+S_GAIN*V_GAIN)
    assert amin2==Q(519,5000000) < Q(13,125000) < Q(103,10000)**2
    assert Q(103,10000)+Q(13,200)+Q(1,200) < Q(81,1000)
    gap=Q(4,15)-Q(103,10000)
    assert gap>Q(1,4)
    assert 16*S_GAIN < Q(9,50)**2
    assert 9-18*Q(81,1000)**2 > Q(29,10)**2
    assert Q(189,20)<Q(31,10)**2
    off_floor=Q(29,10)-2*Q(9,50)*Q(31,10)
    assert off_floor==Q(223,125)>Q(7,4)
    assert Q(103,10000)/Q(4,15)<Q(1,25)
    # Cubing 2*(1/25)^(2/3)<1/4 eliminates every irrational.
    assert Q(8,625)<Q(1,64)
    # For 0<=z<=1/2, 2-2z-2z^2-z^3 >=3/8.
    assert 2-2*Q(1,2)-2*Q(1,2)**2-Q(1,2)**3==Q(3,8)>0
    assert Q(1,4)/9==Q(1,36)
    assert Q(1,4)*Q(1,36)==Q(1,144)
    assert Q(1,144)*Q(7,4)**2==Q(49,2304)>Q(1,50)
    assert Q(2)+Q(49,2304)>Q(101,50)

    def poly_mul(a,b):
        out=[Q(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j]+=x*y
        return out
    # 9(1+z)^2(1+z^2)-8(1+z+z^2)^2
    #       = (1-z)^2(1+4z+z^2).
    lhs=[9*x-8*y for x,y in zip(poly_mul([1,2,1],[1,0,1]),
                                       poly_mul([1,1,1],[1,1,1]))]
    assert lhs==poly_mul([1,-2,1],[1,4,1])
    # Difference of numerator and denominator in the second ratio.
    assert [x-y for x,y in zip([1,4,1,0,0],
                               poly_mul([1,1,1],[1,1,1]))]==[0,2,-2,-2,-1]
    # ||Off_Q D||^2 identity: diag coefficients and Re(c00 conj(c11)).
    # m=(c00+sqrt(8)c11)/3; cross coefficients here divide out sqrt(8).
    assert [18-2,18-16,-4]==[16,2,-4]

    jw=[[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]
    jc=[[0,1,0,0],[0,0,0,0],[0,0,0,-1],[0,0,0,0]]
    ident=[[int(i==j) for j in range(4)] for i in range(4)]
    zero=[[0]*4 for _ in range(4)]
    def mm(a,b):
        return [[sum(a[i][k]*b[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]
    def adj(a): return [list(row) for row in zip(*a)]
    def add(a,b): return [[a[i][j]+b[i][j] for j in range(4)]
                          for i in range(4)]
    for j in (jw,jc):
        assert mm(j,j)==zero
        assert add(mm(j,adj(j)),mm(adj(j),j))==ident
    assert add(mm(jw,jc),mm(jc,jw))==zero
    assert add(mm(jw,adj(jc)),mm(adj(jc),jw))==zero
    d=[Q(1,9*4097),Q(4096,9*4097),Q(8,9*4097),Q(8*4096,9*4097)]
    for jump,t in ((jw,2),(jc,16)):
        for i in range(4):
            for j in range(4):
                if jump[i][j]:
                    assert d[j]==t**3*d[i]
    assert 1-Q(255,1456)/Q(9,28)==THETA
    assert GAMMA==Q(9,4*(1+16**3))
    assert Q(9,4*(1+2**3))==Q(1,4)
    assert Q(8,9)*Q(1,4)==Q(2,9)
    return {'warm_small_energy_cap':str(emax),
            'rare_block_norm_square_upper':str(amin2),
            'spectral_gap_lower':str(gap),
            'crossing_off_norm_coefficient_lower':str(off_floor),
            'proved_energy_gain_coefficient':str(Q(49,2304)),
            'used_energy_gain_coefficient':'1/50',
            'signed_CAR_and_Gibbs_ratios':'PASS',
            'directed_scalar_ratio_identity':'PASS'}


def warm_point_enclosures(s,v,q):
    """Two-sided enclosure of the inherited sufficient scalar bound."""
    assert 0<s<SC and 0<v<1 and s<q<1-s
    u=s*(1-s)*v
    xi=(q-s)/(1-2*s)
    xu,yu=cube_up(s),cube_up(1-s)
    xl,yl=max(Q(0),xu-Q(1,SCALE)),max(Q(0),yu-Q(1,SCALE))
    assert xl**3<=s<=xu**3 and yl**3<=1-s<=yu**3
    def mix(x,y):
        return ((x*x+(y*y-x*x)*xi)*(y-(y-x)*xi),
                (x+(y-x)*xi)*(y*y-(y*y-x*x)*xi))
    m1l,m2l=mix(xl,yl)
    m1u,m2u=mix(xu,yu)
    cu=1-AL/GAMMA*logs(Q(4097,4096))[0]
    cold_lo=GAMMA*(CL-LAMBDA*q+256*(q-m1u)+16*(q-m2u))
    cold_hi=GAMMA*(cu-LAMBDA*q+256*(q-m1l)+16*(q-m2l))
    ilo=entropy_lower(s)-s*entropy_upper(u/s)-(1-s)*entropy_upper(u/(1-s))
    ihi=entropy_upper(s)-s*entropy_lower(u/s)-(1-s)*entropy_lower(u/(1-s))
    bare_lo=cold_lo+2*THETA*u+alpha_lower_times(ilo)
    bare_hi=cold_hi+2*THETA*u+alpha_upper_times(ihi)
    old=s*(1-s)*v*v*(1-v)**2
    def h_upper(p,q):
        def term(x,y):
            root_floor=max(Q(0),sqrt_up(x*y)-Q(1,SCALE))
            assert root_floor**2<=x*y
            return (x-y)**2/(x+y+2*root_floor)
        return term(p,q)+term(1-p,1-q)
    def kl_upper(p,q):
        assert 0<p<1 and 0<q<1
        return p*logs(p/q)[1]+(1-p)*logs((1-p)/(1-q))[1]
    p0,q0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,q1=s*v,s*v*(2-v)
    hhi=s*h_upper(p0,q0)+(1-s)*h_upper(p1,q1)
    khi=s*kl_upper(p0,q0)+(1-s)*kl_upper(p1,q1)
    rlo=max(old,hellinger_tile(s,s,v,v),kl_tile(s,s,v,v))
    rhi=max(old,hhi,khi)
    assert 0<=rlo<=rhi
    prior_lo,prior_hi=bare_lo+AL*rlo,bare_hi+AU*rhi
    gain=THETA*u/50 if s<=S_GAIN and v>=V_GAIN else Q(0)
    new_lo,new_hi=prior_lo+gain,prior_hi+gain
    assert prior_lo <= prior_hi and new_lo <= new_hi
    extra=THETA*u*EXTRA_GAIN if s<=S_GAIN and v>=V_GAIN else Q(0)
    full_lo,full_hi=new_lo+extra,new_hi+extra
    assert full_lo<=full_hi
    return full_lo,full_hi


# Verbatim arithmetic and certificate functions from the pinned cold replay.
# Isolated namespace prevents its 10^24 interval scale from shadowing the
# 10^12 root enclosures in the inherited warm/recovery functions.
COLD_SOURCE = r'''
"""Outward fixed-rational continuum certificate for cold_bound.py.

Only Python's integer arithmetic is used for certificate inequalities.
Run: python3 exact_replay.py
"""
from fractions import Fraction as Q
from math import isqrt
import hashlib
import json
import sys
from pathlib import Path
from functools import lru_cache

sys.dont_write_bytecode=True

SCALE=10**24


def floor_ratio(n,d):
    return n//d


def ceil_ratio(n,d):
    return -((-n)//d)


def icbrt(n):
    assert n>=0
    a,b=0,1 << ((n.bit_length()+2)//3)
    while a+1<b:
        m=(a+b)//2
        if m**3<=n:
            a=m
        else:
            b=m
    return b if b**3<=n else a


class I:
    __slots__=('lo','hi')
    def __init__(self,a,b=None,raw=False):
        if raw:
            self.lo,self.hi=a,b
        else:
            a=Q(a)
            b=a if b is None else Q(b)
            self.lo=floor_ratio(a.numerator*SCALE,a.denominator)
            self.hi=ceil_ratio(b.numerator*SCALE,b.denominator)
        assert self.lo<=self.hi
    @staticmethod
    def lift(x):
        return x if isinstance(x,I) else I(x)
    def __add__(self,y):
        y=I.lift(y)
        return I(self.lo+y.lo,self.hi+y.hi,raw=True)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo,raw=True)
    def __sub__(self,y):
        return self+-I.lift(y)
    def __rsub__(self,y):
        return I.lift(y)+-self
    def __mul__(self,y):
        y=I.lift(y)
        z=[self.lo*y.lo,self.lo*y.hi,self.hi*y.lo,self.hi*y.hi]
        return I(floor_ratio(min(z),SCALE),ceil_ratio(max(z),SCALE),raw=True)
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0 or self.hi<0
        return I(floor_ratio(SCALE*SCALE,self.hi),ceil_ratio(SCALE*SCALE,self.lo),raw=True)
    def __truediv__(self,y):
        return self*I.lift(y).inv()
    def __rtruediv__(self,y):
        return I.lift(y)*self.inv()
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        if n==0:
            return I(1)
        if n==2:
            a,b=self.lo,self.hi
            low=0 if a<=0<=b else min(a*a,b*b)
            return I(floor_ratio(low,SCALE),ceil_ratio(max(a*a,b*b),SCALE),raw=True)
        z=I(1)
        for _ in range(n):
            z=z*self
        return z
    def sqrt(self):
        assert self.lo>=0
        a=isqrt(self.lo*SCALE)
        b=isqrt(self.hi*SCALE)
        return I(a,b+(b*b<self.hi*SCALE),raw=True)
    def cbrt(self):
        assert self.lo>=0
        a=icbrt(self.lo*SCALE*SCALE)
        b=icbrt(self.hi*SCALE*SCALE)
        return I(a,b+(b**3<self.hi*SCALE*SCALE),raw=True)
    def log(self):
        assert self.lo>0
        a=log_point(Q(self.lo,SCALE))
        b=log_point(Q(self.hi,SCALE))
        return I(a[0],b[1])
    def cap(self,upper):
        upper=I.lift(upper)
        return I(min(self.lo,upper.lo),min(self.hi,upper.hi),raw=True)
    def show(self):
        return [str(Q(self.lo,SCALE)),str(Q(self.hi,SCALE))]


def log_series(x):
    z=(x-1)/(x+1)
    z2=z*z
    p=z
    sm=Q(0)
    for j in range(24):
        sm+=2*p/(2*j+1)
        p*=z2
    return sm,sm+2*p/(49*(1-z2))


LOG2=log_series(Q(2))


@lru_cache(maxsize=2048)
def log_point(x):
    j=0
    while x>=2:
        x/=2
        j+=1
    while x<1:
        x*=2
        j-=1
    a,b=log_series(x)
    c,d=LOG2 if j>=0 else LOG2[::-1]
    return a+j*c,b+j*d


LN2=I(*LOG2)
ALPHA=I(Q(255,1456))/LN2
GAMMA=I(Q(9,4*4097))
THETA=I(Q(71,156))
LAM=I(Q(1056,273))
CC=1-ALPHA/GAMMA*I(Q(4097,4096)).log()


@lru_cache(maxsize=2048)
def hpoint(x):
    if x==0 or x==1:
        return I(0)
    x=I(x)
    return -x*x.log()-(1-x)*(1-x).log()


def entropy(x):
    """Range from endpoint concavity/monotonicity, including zero."""
    assert 0<=x.lo<=x.hi<=SCALE
    a,b=Q(x.lo,SCALE),Q(x.hi,SCALE)
    ha,hb=hpoint(a),hpoint(b)
    low=min(ha.lo,hb.lo)
    high=LN2.hi if 2*x.lo<=SCALE<=2*x.hi else max(ha.hi,hb.hi)
    return I(low,high,raw=True)


def cell_bounds(sa,sb,va,vb,qa,qb,ka,kb):
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    Ehi=I(kb)*u
    # Lower and upper energy ratios are independent of the physical variables.
    Elo=I(ka)*u
    ell=s-u
    # s-u = s[1-(1-s)v] has dependency; this form keeps ell nonnegative.
    ell=s*(1-(1-s)*v)
    assert ell.lo>=0
    beta=(1-s-u-Ehi).sqrt()/3-Ehi.sqrt()
    rare=ell.sqrt()
    assert beta.lo>rare.hi
    angle=(u.sqrt()/(beta-rare)).cap(s.sqrt()/beta)
    assert angle.hi<SCALE
    graph=angle/(1-angle**2).sqrt()
    m=beta**2-ell
    assert m.lo>0
    kappa=(1-s-m)/m
    assert kappa.lo>=SCALE
    rootk=kappa.sqrt()
    traceL=(1+I(8).sqrt())/3
    tau=traceL+(2-traceL**2).sqrt()*Ehi.sqrt()
    z=tau*(Ehi/2).sqrt()+s/2
    d=2*z*(1/m+1/(1-s-ell-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<xi.hi<SCALE//2
    a=(xi*(1-xi)).sqrt()
    b,c=1-xi,xi
    coef=(176*(b+c*rootk+a*graph)**2
          +96*(b*rootk+c+a*graph)**2
          +544*a*a*rootk-272*a*a)
    assert coef.lo>0
    over=(272*a*ell+2*a*(176*c+96*b)*d*s.sqrt()+s*coef)
    lhigh=(b+2*a*angle+c*angle**2).cap(1)
    hlow=(c+2*a*angle+b*angle**2).cap(1)
    ll=(a*(1+angle**2)+angle).cap(1)
    eroot=ell.cbrt()
    cross=((256*eroot**2+16*eroot)*lhigh**2
           +(256*eroot+16*eroot**2)*hlow**2+272*ell*ll**2)
    x,y=s.cbrt(),(1-s).cbrt()
    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2
             +(256*x*y*y+16*x*x*y)*xi**2)
    cold=GAMMA*(surplus-over-cross)
    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)
    deficit=GAMMA*(base-over-cross)+THETA*Elo+ALPHA*(entropy(s)-H)
    return cold,deficit


def warm_only(sa,sb,va,vb,qa,qb,k):
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    xi=(q-s)/(1-2*s)
    x,y=s.cbrt(),(1-s).cbrt()
    surplus=((256*x*x*y+16*x*y*y)*(1-xi)**2
             +(256*x*y*y+16*x*x*y)*xi**2)
    base=CC-LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    H=s*entropy((1-s)*v)+(1-s)*entropy(s*v)
    return GAMMA*(base-surplus)+THETA*k*s*(1-s)*v+ALPHA*(entropy(s)-H)


def uniform_grid(a,b,n):
    return [a+(b-a)*i/n for i in range(n+1)]


def certify(domain,energy_intervals,cold_target=None,delta_target=None):
    """A partition proves entire closed cells; unsuccessful cells bisect."""
    # The widths normalize bisection, not any analytic estimate.
    widths=[b-a for a,b in domain]
    stack=[tuple(domain)]
    count=0
    mincold=None
    mindelta=None
    mincoldcell=None
    mindeltacell=None
    maxdepth=0
    total_volume=Q(0)
    depths=[0]
    while stack:
        box=stack.pop()
        depth=depths.pop()
        (sa,sb),(va,vb),(qa,qb)=box
        cs=[]
        ds=[]
        for ka,kb in energy_intervals:
            c,d=cell_bounds(sa,sb,va,vb,qa,qb,ka,kb)
            cs.append(c.lo)
            ds.append(d.lo)
        if delta_target is not None:
            ds.append(warm_only(sa,sb,va,vb,qa,qb,energy_intervals[-1][1]).lo)
        cmin,dmin=min(cs),min(ds)
        ok=(cold_target is None or Q(cmin,SCALE)>cold_target)
        ok=ok and (delta_target is None or Q(dmin,SCALE)>delta_target)
        if ok:
            count+=1
            volume=Q(1)
            for aa,bb in box:
                volume*=bb-aa
            total_volume+=volume
            if mincold is None or cmin<mincold:
                mincold,mincoldcell=cmin,box
            if mindelta is None or dmin<mindelta:
                mindelta,mindeltacell=dmin,box
            maxdepth=max(maxdepth,depth)
            continue
        if depth>=24:
            raise AssertionError(('uncertified',box,Q(cmin,SCALE),Q(dmin,SCALE)))
        dim=max(range(3),key=lambda i:(box[i][1]-box[i][0])/widths[i])
        left,right=list(box),list(box)
        a,b=box[dim]
        m=(a+b)/2
        left[dim]=(a,m)
        right[dim]=(m,b)
        stack.extend([tuple(left),tuple(right)])
        depths.extend([depth+1,depth+1])
    domain_volume=Q(1)
    for aa,bb in domain:
        domain_volume*=bb-aa
    assert total_volume==domain_volume
    result=dict(accepted_closed_cells=count,max_bisection_depth=maxdepth,
                exact_partition_volume=str(total_volume))
    if cold_target is not None:
        result.update(min_cold_lower_exact=str(Q(mincold,SCALE)),
                      cold_minimum_cell=[[str(a),str(b)] for a,b in mincoldcell])
    if delta_target is not None:
        result.update(min_deficit_lower_exact=str(Q(mindelta,SCALE)),
                      deficit_minimum_cell=[[str(a),str(b)] for a,b in mindeltacell])
    return result

'''

_cold_namespace={'__name__':'embedded_cold_replay'}
exec(compile(COLD_SOURCE,'<pinned cold exact replay>','exec'),_cold_namespace)
from types import SimpleNamespace
COLD=SimpleNamespace(**_cold_namespace)
ENERGIES=[(Q(2)+Q(i,8),Q(2)+Q(i+1,8)) for i in range(16)]
COLD_TILES=[
 ('cold_original_1',Q(1,1250),Q(3,2500),Q(19,20),Q(1),Q(1,25),Q(17,250),Q(1,50000)),
 ('cold_original_2',Q(3,2500),Q(1,500),Q(49,50),Q(1),Q(1,25),Q(17,250),Q(1,100000)),
 ('cold_extra_A',Q(1,1250),Q(3,2500),Q(23,25),Q(1),Q(33,500),Q(17,250),Q(1,100000)),
 ('cold_extra_B',Q(1,1250),Q(3,2000),Q(47,50),Q(1),Q(8,125),Q(17,250),Q(1,100000)),
 ('cold_extra_C',Q(3,2500),Q(1,625),Q(47,50),Q(1),Q(33,500),Q(17,250),Q(1,100000)),
]
SOURCE_SHA256 = {'../next-wu-cold-warm-combined-fibers-20261204/proof.txt': '6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8', '../next-wu-cold-warm-combined-fibers-20261204/replay.py': '36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356', '../next-wu-cold-warm-combined-fibers-20261204/receipt.json': '2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93', '../next-wu-cold-cross-spectral-gap-20261204/proof.txt': '2e423a2058160d28a804e912c858c75c585554e8ca085de06b73edae6e46426b', '../next-wu-cold-cross-spectral-gap-20261204/exact_replay.py': '7da821343a044ff013f9580b31e6ad8d9ea79fe7c59ddc4c68cac82329d9a428', '../next-wu-cold-cross-spectral-gap-20261204/exact-test.json': 'f121afa6e2b907f5ee49526f90b6d030461e3a8c86db0e96e1bff6f60e67e197'}

INHERITED_FUNCTION_AST_SHA256 = {'sqrt_up': 'ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d', 'hellinger_tile': '211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313', 'log_series': '4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959', 'logs': '4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96', 'cube_up': '9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682', 'entropy_lower': 'aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2', 'entropy_upper': 'ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04', 'alpha_lower_times': '3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4', 'alpha_upper_times': 'e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab', 'cold_cell': '94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148', 'dual_correction_lower': '69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec', 'kl_tile': 'f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996', 'recovery_correction_lower': '634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4', 'algebra_audit': '9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52'}
COLD_PREFIX_AST_SHA256 = '20ca9c3beb3322c15e5c169c418e28f1a45359c4e4cc009472869f172750de2d'

PHYSICAL_DOMAIN_ROWS = [
    (Q('3/4000'), Q('19/25000'), Q('991/1000'), Q('1')),
    (Q('19/25000'), Q('77/100000'), Q('1969/2000'), Q('1')),
    (Q('77/100000'), Q('39/50000'), Q('979/1000'), Q('1')),
    (Q('39/50000'), Q('79/100000'), Q('1949/2000'), Q('1')),
    (Q('79/100000'), Q('1/1250'), Q('97/100'), Q('1')),
    (Q('83/100000'), Q('21/25000'), Q('117/125'), Q('47/50')),
    (Q('21/25000'), Q('17/20000'), Q('933/1000'), Q('47/50')),
    (Q('17/20000'), Q('43/50000'), Q('1859/2000'), Q('47/50')),
    (Q('43/50000'), Q('87/100000'), Q('1853/2000'), Q('47/50')),
    (Q('87/100000'), Q('11/12500'), Q('1847/2000'), Q('47/50')),
    (Q('11/12500'), Q('89/100000'), Q('921/1000'), Q('47/50')),
    (Q('89/100000'), Q('9/10000'), Q('1837/2000'), Q('47/50')),
    (Q('9/10000'), Q('91/100000'), Q('229/250'), Q('47/50')),
    (Q('91/100000'), Q('23/25000'), Q('1827/2000'), Q('47/50')),
    (Q('23/25000'), Q('93/100000'), Q('1823/2000'), Q('47/50')),
    (Q('93/100000'), Q('47/50000'), Q('1819/2000'), Q('47/50')),
    (Q('47/50000'), Q('19/20000'), Q('227/250'), Q('47/50')),
    (Q('19/20000'), Q('3/3125'), Q('453/500'), Q('47/50')),
    (Q('3/3125'), Q('97/100000'), Q('1809/2000'), Q('47/50')),
    (Q('97/100000'), Q('49/50000'), Q('903/1000'), Q('47/50')),
    (Q('49/50000'), Q('99/100000'), Q('1803/2000'), Q('47/50')),
    (Q('99/100000'), Q('1/1000'), Q('1801/2000'), Q('47/50')),
    (Q('1/1000'), Q('101/100000'), Q('899/1000'), Q('47/50')),
    (Q('101/100000'), Q('51/50000'), Q('449/500'), Q('47/50')),
    (Q('51/50000'), Q('103/100000'), Q('897/1000'), Q('47/50')),
    (Q('103/100000'), Q('13/12500'), Q('112/125'), Q('47/50')),
    (Q('13/12500'), Q('21/20000'), Q('1791/2000'), Q('47/50')),
    (Q('21/20000'), Q('53/50000'), Q('1789/2000'), Q('47/50')),
    (Q('53/50000'), Q('107/100000'), Q('447/500'), Q('47/50')),
    (Q('107/100000'), Q('27/25000'), Q('1787/2000'), Q('47/50')),
    (Q('27/25000'), Q('109/100000'), Q('893/1000'), Q('47/50')),
    (Q('109/100000'), Q('111/100000'), Q('357/400'), Q('47/50')),
    (Q('111/100000'), Q('3/2500'), Q('223/250'), Q('47/50')),
    (Q('3/2500'), Q('121/100000'), Q('357/400'), Q('47/50')),
    (Q('121/100000'), Q('123/100000'), Q('893/1000'), Q('47/50')),
    (Q('123/100000'), Q('31/25000'), Q('1787/2000'), Q('47/50')),
    (Q('31/25000'), Q('1/800'), Q('447/500'), Q('47/50')),
    (Q('1/800'), Q('63/50000'), Q('1789/2000'), Q('47/50')),
    (Q('63/50000'), Q('127/100000'), Q('179/200'), Q('47/50')),
    (Q('127/100000'), Q('4/3125'), Q('112/125'), Q('47/50')),
    (Q('4/3125'), Q('129/100000'), Q('1793/2000'), Q('47/50')),
    (Q('129/100000'), Q('13/10000'), Q('897/1000'), Q('47/50')),
    (Q('13/10000'), Q('131/100000'), Q('449/500'), Q('47/50')),
    (Q('131/100000'), Q('33/25000'), Q('899/1000'), Q('47/50')),
    (Q('33/25000'), Q('133/100000'), Q('1799/2000'), Q('47/50')),
    (Q('133/100000'), Q('67/50000'), Q('1801/2000'), Q('47/50')),
    (Q('67/50000'), Q('27/20000'), Q('1803/2000'), Q('47/50')),
    (Q('27/20000'), Q('17/12500'), Q('361/400'), Q('47/50')),
    (Q('17/12500'), Q('137/100000'), Q('1807/2000'), Q('47/50')),
    (Q('137/100000'), Q('69/50000'), Q('1809/2000'), Q('47/50')),
    (Q('69/50000'), Q('139/100000'), Q('453/500'), Q('47/50')),
    (Q('139/100000'), Q('7/5000'), Q('907/1000'), Q('47/50')),
    (Q('7/5000'), Q('141/100000'), Q('227/250'), Q('47/50')),
    (Q('141/100000'), Q('71/50000'), Q('1819/2000'), Q('47/50')),
    (Q('71/50000'), Q('143/100000'), Q('911/1000'), Q('47/50')),
    (Q('143/100000'), Q('9/6250'), Q('114/125'), Q('47/50')),
    (Q('9/6250'), Q('29/20000'), Q('1827/2000'), Q('47/50')),
    (Q('29/20000'), Q('73/50000'), Q('183/200'), Q('47/50')),
    (Q('73/50000'), Q('147/100000'), Q('1833/2000'), Q('47/50')),
    (Q('147/100000'), Q('37/25000'), Q('459/500'), Q('47/50')),
    (Q('37/25000'), Q('149/100000'), Q('1839/2000'), Q('47/50')),
    (Q('149/100000'), Q('3/2000'), Q('921/1000'), Q('47/50')),
    (Q('3/2000'), Q('151/100000'), Q('369/400'), Q('49/50')),
    (Q('151/100000'), Q('19/12500'), Q('231/250'), Q('49/50')),
    (Q('19/12500'), Q('153/100000'), Q('1851/2000'), Q('49/50')),
    (Q('153/100000'), Q('77/50000'), Q('371/400'), Q('49/50')),
    (Q('77/50000'), Q('31/20000'), Q('929/1000'), Q('49/50')),
    (Q('31/20000'), Q('39/25000'), Q('931/1000'), Q('49/50')),
    (Q('39/25000'), Q('157/100000'), Q('373/400'), Q('49/50')),
    (Q('157/100000'), Q('79/50000'), Q('1869/2000'), Q('49/50')),
    (Q('79/50000'), Q('159/100000'), Q('1873/2000'), Q('49/50')),
    (Q('159/100000'), Q('1/625'), Q('1877/2000'), Q('49/50')),
    (Q('1/625'), Q('161/100000'), Q('47/50'), Q('49/50')),
    (Q('161/100000'), Q('81/50000'), Q('471/500'), Q('49/50')),
    (Q('81/50000'), Q('163/100000'), Q('118/125'), Q('49/50')),
    (Q('163/100000'), Q('41/25000'), Q('473/500'), Q('49/50')),
    (Q('41/25000'), Q('33/20000'), Q('237/250'), Q('49/50')),
    (Q('33/20000'), Q('83/50000'), Q('1957/2000'), Q('49/50')),
]


def exact_fiber_cover(qlo,qhi):
    global Q0,Q1
    Q0,Q1=qlo,qhi
    assert SC<Q0<Q1<=Q(27,400)<Q(1,5)
    cuts=sorted(set(S_CUTS)|{x for a,b,_,_ in PHYSICAL_DOMAIN_ROWS for x in (a,b)})
    roots=list(zip(cuts,cuts[1:]))
    stack=[(a,b,0) for a,b in reversed(roots)]
    counts={name:0 for name,*_ in COLD_TILES}
    counts.update(tilted_dual=0,warm_gain_recovery=0,baseline_recovery=0)
    areas={name:Q(0) for name in counts}
    minima={name:None for name in counts}
    digest=hashlib.sha256()
    endpoint=total=Q(0)
    tested=leaves=vtested=maxsd=maxvd=failed=0
    minimum=minderivative=None
    while stack:
        a,b,depth=stack.pop()
        tested+=1
        cold,derivative=cold_cell(a,b)
        raw=cold+dual_correction_lower(a)
        cover=None
        if raw>FLOOR or (a>0 and b-a<=S_WIDTH):
            cover,nt=tile_cover(a,b,cold,raw)
            vtested+=nt
            failed+=cover is None
        if cover is None:
            if depth>=28:
                raise AssertionError(('uncovered s strip',str(Q0),str(a),str(b),str(raw)))
            mid=(a+b)/2
            stack.extend([(mid,b,depth+1),(a,mid,depth+1)])
            continue
        assert a==endpoint
        endpoint=b
        total+=b-a
        leaves+=1
        maxsd=max(maxsd,depth)
        minderivative=derivative if minderivative is None else min(minderivative,derivative)
        for l,r,value,vd,mode in cover:
            sector=cold_sector(a,b,l,r)
            assert (sector is None)==(not mode.startswith('cold_'))
            if sector is not None:
                assert (mode,value)==sector
            assert value>FLOOR>TARGET
            counts[mode]+=1
            areas[mode]+=(b-a)*(r-l)
            maxvd=max(maxvd,vd)
            cell=[str(a),str(b),str(l),str(r)]
            digest.update(('|'.join(cell+[mode])+'\n').encode('ascii'))
            item=(value,cell,mode)
            if minima[mode] is None or value<minima[mode][0]:
                minima[mode]=item
            if minimum is None or value<minimum[0]:
                minimum=item
    assert endpoint==SC and total==SC
    assert tested==2*leaves-len(roots)
    assert sum(areas.values(),Q(0))==SC
    assert areas['cold_original_1']==Q(1,50000)
    assert areas['cold_original_2']==Q(1,62500)
    value,cell,mode=minimum
    return {
        'status':'PASS','closed_q_interval':[str(qlo),str(qhi)],
        'small_s_interval':['0',str(SC)],
        'initial_s_cuts':[str(x) for x in cuts],
        'base_v_cuts':[str(x) for x in V_CUTS],
        'v_cuts_add_applicable_cold_tile_boundaries':True,
        'accepted_s_cells':leaves,'tested_s_cells':tested,
        'accepted_v_tiles':sum(counts.values()),'tested_v_tiles':vtested,
        'discarded_partial_v_covers':failed,
        'accepted_tiles_by_method':counts,
        'exact_sv_area_by_method':{k:str(v) for k,v in areas.items()},
        'exact_total_sv_area':str(sum(areas.values(),Q(0))),
        'exact_total_sqv_volume':str(SC*(qhi-qlo)),
        'max_s_depth':maxsd,'max_additional_v_depth':maxvd,
        'minimum_lower_exact':str(value),'minimum_lower_display_only':float(value),
        'minimum_s_v_cell':cell,'minimum_method':mode,
        'minimum_by_used_method':{
            k:{'lower_exact':str(v[0]),'lower_display_only':float(v[0]),'s_v_cell':v[1]}
            for k,v in minima.items() if v is not None},
        'minimum_cold_q_derivative_exact':str(minderivative),
        'partition_sha256':digest.hexdigest(),
        'partition_digest_format':'a|b|l|r|method, accepted s strips then v tiles left to right, newline',
    }


def certify_new_domains():
    supplied=[]
    for tile,expected in zip(COLD_TILES[2:5],(56,392,380)):
        name,sa,sb,va,vb,qa,qb,margin=tile
        result=COLD.certify([(sa,sb),(va,vb),(qa,qb)],ENERGIES,delta_target=margin)
        assert result['accepted_closed_cells']==expected
        supplied.append({'name':name,'s':[str(sa),str(sb)],'v':[str(va),str(vb)],
                         'q':[str(qa),str(qb)],'strict_margin':str(margin),**result})
        if ARGS.progress:
            print(name,'PASS',result['accepted_closed_cells'],'cells',file=sys.stderr,flush=True)
    qlo,qhi=Q0,Q1
    new=[]
    for i,(sa,sb,va,vb) in enumerate(PHYSICAL_DOMAIN_ROWS):
        name='cold_staircase_%02d'%i
        margin=Q(1,5_000_000)
        result=COLD.certify([(sa,sb),(va,vb),(qlo,qhi)],ENERGIES,delta_target=margin)
        COLD_TILES.append((name,sa,sb,va,vb,qlo,qhi,margin))
        new.append({'name':name,'s':[str(sa),str(sb)],'v':[str(va),str(vb)],
                    'q':[str(qlo),str(qhi)],'strict_margin':str(margin),**result})
        if ARGS.progress and (i%10==9 or i==len(PHYSICAL_DOMAIN_ROWS)-1):
            print('cold staircase',i+1,'of',len(PHYSICAL_DOMAIN_ROWS),'PASS',file=sys.stderr,flush=True)
    return supplied,new


def frontier_witness():
    s,v,q=Q(143,100000),Q(91,100),Q(657,10000)
    lo,hi=warm_point_enclosures(s,v,q)
    cold=COLD.cell_bounds(s,s,v,v,q,q,Q(2),Q(17,8))[1]
    assert hi < -Q(3,10_000_000)
    assert Q(cold.hi,COLD.SCALE)<0
    narrower=COLD.cell_bounds(s,s,v,v,q,q,Q(2),Q(33,16))[1]
    assert narrower.lo>0
    return {
        'q':str(q),'s':str(s),'v':str(v),
        'warm_sufficient_bound_enclosure':[str(floor24(lo)),str(ceil24(hi))],
        'warm_upper_display_only':float(hi),
        'cold_first_16_bin_sufficient_floor_enclosure':cold.show(),
        'cold_bin':['2','17/8'],
        'cold_upper_display_only':cold.hi/COLD.SCALE,
        'interpretation':'obstruction to these warm and 16-bin cold sufficient estimates; no negative physical state or sharp cutoff claim',
        'narrower_bin':['2','33/16'],
        'narrower_bin_cold_sufficient_floor_enclosure':narrower.show(),
        'limitation':'refining energy bins can remove this particular obstruction; no impossibility beyond the delivered interval is asserted',
    }


def provenance_audit():
    import ast
    def digest(node):
        return hashlib.sha256(ast.dump(node,include_attributes=False).encode()).hexdigest()
    own=ast.parse(Path(__file__).read_text())
    actual={node.name:digest(node) for node in own.body
            if isinstance(node,ast.FunctionDef) and node.name in INHERITED_FUNCTION_AST_SHA256}
    assert actual==INHERITED_FUNCTION_AST_SHA256 and len(actual)==14
    assert digest(ast.parse(COLD_SOURCE))==COLD_PREFIX_AST_SHA256
    return {'unchanged_combined_functions':actual,
            'verbatim_cold_prefix_ast_sha256':COLD_PREFIX_AST_SHA256,
            'status':'PASS'}


def main():
    started=time.monotonic()
    provenance=provenance_audit()
    audit=algebra_audit()
    assert WARM_GAIN==Q(1,50)+EXTRA_GAIN and EXTRA_GAIN>0
    audit['inherited_primitive_gain_coefficient']='1/50'
    audit['used_energy_gain_coefficient']=str(WARM_GAIN)
    audit['additional_gain_over_inherited_primitive']=str(EXTRA_GAIN)
    assert CEXP.numerator**765*2**3976>CEXP.denominator**765
    assert 2*THETA/Q(255,1456)==Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA==272-LAMBDA
    assert 0<CEXP*TILT<1 and TILT>1
    assert CEXP*TILT+(1-CEXP*TILT)*SC<Q(1,16)
    assert L2>Q(1,2) and FLOOR>TARGET
    assert Q0==Q(329,5000) and Q1==Q(27,400)
    supplied,new=certify_new_domains()
    # The q=.066 cut retains the literal q ranges of supplied boxes A,C.
    covers=[]
    for qlo,qhi in ((Q(329,5000),Q(33,500)),(Q(33,500),Q(27,400))):
        covers.append(exact_fiber_cover(qlo,qhi))
        if ARGS.progress:
            print('full fibers',str(qlo),str(qhi),'PASS',covers[-1]['accepted_v_tiles'],'tiles',file=sys.stderr,flush=True)
    assert covers[0]['closed_q_interval'][1]==covers[1]['closed_q_interval'][0]
    assert any(covers[1]['accepted_tiles_by_method'][x]>0 for x in ('cold_extra_A','cold_extra_C'))
    assert all(sum(c['accepted_tiles_by_method'][x] for c in covers)>0
               for x in ('cold_extra_A','cold_extra_B','cold_extra_C'))
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert min(large_e,large_s)>FLOOR
    result={
        'status':'PASS',
        'verification':'analytic signed physical proof plus exact rational closed-cell certificates; no Lean',
        'replay_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'read_source_sha256':SOURCE_SHA256,
        'provenance_audit':provenance,
        'root_odds':[2,16],
        'physical_jumps':['|0><1| tensor I','diag(1,-1) tensor |0><1|'],
        'scope':'all complex trace-one PSD states; all warm occupations and energies, phases, multiplicities, joint ranks 1-4',
        'new_closed_q_interval':['329/5000','27/400'],
        'combined_closed_q_interval':['329/5000','271/4000'],
        'upper_interval_dependency':{
            'closed_q_interval':['27/400','271/4000'],
            'source':'../next-wu-cold-warm-combined-fibers-20261204/{proof.txt,replay.py,receipt.json}',
            'status':'inherited completed theorem, not rerun',
            'strict_margin':str(TARGET)},
        'strict_full_fiber_margin':str(TARGET),
        'strict_cold_staircase_margin':'1/5000000',
        'all_full_cover_tile_floors_exceed':str(FLOOR),
        'supplied_extra_cold_certificates_replayed':supplied,
        'new_physical_cold_domains':new,
        'cold_domain_certificate_count':len(supplied)+len(new),
        'cold_accepted_cells_total':sum(d['accepted_closed_cells'] for d in supplied+new),
        'energy_ratio_bin_endpoints':[str(ENERGIES[0][0])]+[str(b) for _,b in ENERGIES],
        'energy_scope':'[2u,4u] in 16 closed bins; E>=4u by warm_only; non-cold complement E<=1/3 by warm comparison, E>1/3 by global bound',
        'full_fiber_covers':covers,
        'cutoff_frontier_witness':frontier_witness(),
        'large_energy_lower_exact':str(large_e),
        'inherited_large_s_lower_exact':str(large_s),
        'finite_warm_constant_audit':audit,
        'arithmetic':'outward fixed rational intervals at 10^-24 for cold; Fractions, rational log and root enclosures for warm; no floating admission',
        'implementation':'one process; bounded LRU caches; embedded pinned cold functions; no external packages, network, subprocesses or file writes',
        'python_version':sys.version.split()[0],
        'elapsed_seconds_display_only':time.monotonic()-started,
        'maximum_resident_set_size_platform_units':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        'resource_platform':sys.platform,
        'publication':'owner handles publication; no Git/network writes, Lean, or worktrees',
    }
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
```

### 68.2. Combined coverage

The remaining complete occupation-fiber interval at these odds is $1/10240<q<329/5000$.

## 追加锚（本行以下为增补区）
