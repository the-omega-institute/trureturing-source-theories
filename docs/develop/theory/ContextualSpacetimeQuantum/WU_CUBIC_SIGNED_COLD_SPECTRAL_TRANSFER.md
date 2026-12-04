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
