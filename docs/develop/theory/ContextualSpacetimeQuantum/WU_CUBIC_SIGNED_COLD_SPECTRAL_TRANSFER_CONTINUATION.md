# Signed cold spectral transfer for Wu's cubic inequality, continuation

This linked volume continues [the signed cold spectral transfer volume, §§65–69](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md#69-an-explicit-joint-coldwarm-deficit-below-the-former-occupation-cutoff). The predecessor has 4,091 lines; the present proof and its complete replay are 1,627 lines before the audit and receipt, so §70 is published here to keep each theory volume within the 5,000-line capacity. The continuation starts at §70 and does not change any predecessor byte.

The source is Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). All logarithms are natural. The result is an analytic physical proof with an exact rational continuum replay; it is not Lean-kernel verification or an official acceptance claim. The exact signed CAR jumps, all-ranks/all-energy quantifiers, source attribution, machine contract, and independent audit are retained below.

## 70. A residual coupling below the signed-CAR occupation cutoff

**Continuation navigation.** Section 70 extends the full-fiber result from the predecessor slab $[643/10000,271/4000]$ down to the closed slab $[629/10000,643/10000]$ at the same strict margin. Sections 70.1–70.8 reproduce the supplied analytic proof in full. Section 70.9 contains the exact standalone replay source. Section 70.10 records the exact receipt and the independent audit.


### 70.1. Result and physical scope

The exact rational replay accompanying this proof certifies

  629/10000 <= q <= 643/10000  =>  Delta(rho)>1/10000000,      (1)

for EVERY complex trace-one positive semidefinite two-mode density rho.
Here q is the cold empty occupation, rather than Wu's deformation parameter.
The preceding theorem covers [643/10000,271/4000] with the same margin.
Their union therefore covers [629/10000,271/4000]; the lower endpoint
has decreased by 7/5000=.0014. This is a full occupation fiber result:
there is no restriction on warm occupation, warm energy, eigenvectors,
complex phases, multiplicities, or PSD ranks 1--4.

Use warm-first occupation order 00,01,10,11 and ordinary matrix trace:

  e=|0><1|, Z=diag(1,-1), J_w=e tensor I, J_c=Z tensor e,
  d_t=diag(1,t^3)/(1+t^3), D=d_2 tensor d_16,
  gamma_t=9/[4(1+t^3)], gamma=gamma_16=9/(4*4097),
  alpha=255/(1456 log 2), theta=71/156,
  E_t(rho;J)=gamma_t[Tr rho(t^3 JJ*+J*J)
     -t^2 Tr(rho^(2/3)J rho^(1/3)J*)
     -t Tr(rho^(1/3)J rho^(2/3)J*)],
  E=E_2(rho;J_w),
  Delta=E+E_16(rho;J_c)-alpha D_rel(rho||D).

In particular J_c[0,1]=1 and J_c[2,3]=-1 (zero-based). The relative
minus sign is essential. The cold graph estimate used below is the
physical signed estimate of Theorem 65.1, not the unsigned tensor jump.

The new ingredient is an explicit finite coupling between the warm
energy, off-diagonal cold mass, and dominant-block thermal residual.
It strengthens the cold estimate while retaining the predecessor's
variable warm gain and exactly the same recovery term. All coverage
claims in this document refer to the final PASS receipt, not scouting.

### 70.2. Explicit inherited inputs and attribution

Read both theory volumes at the exact dev commit
6c765e0b69787d4144d0c37b71a4c2d802f8f917:

  docs/develop/theory/ContextualSpacetimeQuantum/
    WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md
    WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md

Their SHA-256 hashes and exact byte lengths are embedded in replay.py
and emitted in receipt.json. The signed volume, Sections 65 and 69,
contains the physical cold proof, the variable warm gain, and the joint
cold/recovery floor. Section 69.2's corrected pinching argument is used:
warm occupation pinching contracts cold energy by convexity/covariance;
it does not preserve the whole energy. The two diagonal jumps e,-e
have equal one-qubit energies. Convexity and homogeneity then imply
E_16(rho;J_c)>=E_16(sigma;e), where sigma=Tr_warm rho. Thus the actual
signed cold remainder G is nonnegative.

The predecessor artifacts explicitly supplied for this task are
../next-wu-explicit-cold-warm-deficit-20261204/{proof.txt,replay.py,receipt.json}.
Their hashes are embedded in this replay. Its 14 warm/recovery primitive
function syntax trees, the fixed-rational interval arithmetic, the
variable warm gain, and the cap-derivative rule are retained. The cold
formula is changed only as proved in Sections 3--4 below.

Set s=lambda_min(sigma), S=sqrt(rho). In a cold marginal eigenbasis,
rare coordinate first, write

  S=[[A,C],[C*,B]], u=||C||_HS^2,
  eta=s-u=Tr A^2, Tr B^2=1-s-u,
  v=u/[s(1-s)] in [0,1]   if 0<s<1/2.

Let h be continuous binary entropy with natural logarithms. The physical
entropy/energy decomposition and recovery estimates are inherited:

  Delta=delta_16(sigma)+G+theta E
         +(1-theta)(J_sigma+R_sigma)-alpha K,
  delta_16,G,J_sigma,R_sigma>=0,
  K<=h(s), K<=H_s(u)-R(s,v),
  H_s(u)=s h(u/s)+(1-s)h(u/(1-s)),
  p<=E, and if E<=1/3 then E>=(2/9)||D_w||_HS^2>=p>=2u,
  D_w=sqrt(8) S J_w-J_w S.                                (2)

Here p is the squared Hilbert--Schmidt distance from S to
{sqrt(d_2) tensor T:T=T*}. The max recovery term is UNCHANGED:

  p0=1-(1-s)v, r0=1-(1-s)v(2-v), p1=sv, r1=sv(2-v),
  R_old=s(1-s)v^2(1-v)^2,
  R_H=s H2(p0,r0)+(1-s)H2(p1,r1),
  R_KL=s d(p0||r0)+(1-s)d(p1||r1),
  R=max(R_old,R_H,R_KL),
  H2(p,r)=(sqrt(p)-sqrt(r))^2+(sqrt(1-p)-sqrt(1-r))^2.

H2 has no factor 1/2. The inherited sources are entropy data processing;
Junge--Renner--Sutter--Wilde--Winter, arXiv:1509.07127v3, Theorem 2.1
and Remark 2.2; Sutter--Berta--Tomamichel, arXiv:1604.03023v3,
Corollary 4.2. These are attributed inputs, not new theorems here.

Put x=s^(1/3), y=(1-s)^(1/3), xi=(q-s)/(1-2s),

  M1=(x^2+(y^2-x^2)xi)(y-(y-x)xi),
  M2=(x+(y-x)xi)(y^2-(y^2-x^2)xi),
  c0=1-(alpha/gamma)log(4097/4096), lambda=1056/273,
  C(s,q)=gamma[c0-lambda q+256(q-M1)+16(q-M2)].

The exact marginal identity is delta_16(sigma)=C(s,q)+alpha h(s),
including arbitrary marginal phase. Therefore

  Delta>=C(s,q)+theta E+alpha[h(s)-H_s(u)+R(s,v)].           (3)

The variable gain of Lemma 69.2 is used unchanged: if its whole-tile
hypotheses hold, E>=(2+g)u at EVERY energy. Its exact decreasing ratio is

  f(z)=(1-z)^2(1+4z+z^2)/[9(1+z+z^2)^2],
  f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3<=0 for 0<=z<=1.

Its small-energy cap is 21u/10; its complementary branch proves the
1/10 gain. The replay retains the full inherited 49/2304 gain where
s<=1/500 and v>=19/20. It never counts that gain twice.

Only the following two established all-energy sectors are applicable
throughout the new q slab, and are consumed as inherited theorems:

  s in [1/1250,3/2500], v in [19/20,1],
     q in [1/25,17/250] => Delta>1/50000;
  s in [3/2500,1/500], v in [49/50,1],
     q in [1/25,17/250] => Delta>1/100000.

The extra B sector of Theorem 67.2 starts at q=8/125=.064. Its lower
q endpoint exceeds .0629, so this replay does NOT consume it. Old
sector subdivisions and the large-s theorem are explicit inherited
dependencies, rather than new replay results.

### 70.3. New exact residual coupling

Let L=sqrt(d_2)=diag(1,sqrt8)/3, so ||L||_HS=1. Define

  a=Tr(LA), t=Tr(LB), c=Tr(LC), F=B-tL,
  A_perp=A-aL, Tr(LF)=Tr(L A_perp)=0.

Orthogonal projection onto the thermal subspace in (2) gives the EXACT
identity, for arbitrary complex C,

  p=||A_perp||_HS^2+||F||_HS^2+2u-2|c|^2.                 (4)

Indeed the projected cold 2x2 coefficient matrix is [[a,c],[conj(c),t]],
which is Hermitian. The two off-diagonal blocks contribute
2||C-cL||_HS^2=2u-2|c|^2. The diagonal blocks give the other two terms.
No positivity of a projected low eigenvalue and no inverse is used.

Cold marginal diagonality means Tr(AC+CB)=0, hence

  t c=-Tr((A+F)C).                                        (5)

Also t>=0 because B,L are PSD, and

  t^2=1-s-u-||F||_HS^2, 0<=t<=1.                         (6)

Suppose u>0 and E<=ku<=1/3, with k>=2. Begin with w0=ku, justified
by ||F||^2<=p<=E. For any already proved upper bound ||F||^2<=w_j,
write T_j=sqrt(1-s-u-w_j). Provided T_j>0, (5), (6), and
Hilbert--Schmidt Cauchy--Schwarz imply

  |c|<=(sqrt(eta)+sqrt(w_j))sqrt(u)/T_j.                  (7)

For the initial step the older bound is also valid:

  |c|<=[sqrt(eta)+sqrt(w0)+1-T0]sqrt(u).                  (8)

To see (8), subtract Tr(LC) from Tr((A+B)C)=0 and use
||B-L||<=||F||+1-t<=sqrt(w0)+1-T0.

The implemented explicit three-step recurrence is

  d0=sqrt(eta)+sqrt(w0)+1-T0,
  w_{j+1}=min(w_j,[k-2+2 d_j^2]u),
  T_{j+1}=sqrt(1-s-u-w_{j+1}),
  d_{j+1}=min(d_j,[sqrt(eta)+sqrt(w_{j+1})]/T_{j+1}),
                    j=0,1,2.                            (9)

Induction proves both ||F||^2<=w_j and |c|<=d_j sqrt(u): (4) and
p<=E give ||F||^2<=E-2u+2|c|^2, and (7) gives the next trace bound.
The minimum preserves both upper bounds. This is a FINITE explicit
coupling, not a fixed point assumption or a numerical convergence claim.
Whole-tile interval arithmetic encloses the functions w_j,T_j,d_j;
it does not assume an independently sampled value of the physical F.

### 70.4. Residual-refined signed cold estimate, with the same recovery

For E/u in [ka,kb], use k=kb in (9) and set w=w3. Define

  beta=sqrt(1-s-u-w)/3-sqrt(w),
  eps=min(sqrt(u)/(beta-sqrt(eta)),sqrt(s)/beta),
  gph=eps/sqrt(1-eps^2), m=beta^2-eta,
  kappa=(1-s-m)/m, tau0=(1+sqrt8)/3,
  tau=tau0+sqrt(2-tau0^2)sqrt(w),
  d=2[tau sqrt(w/2)+s/2]sqrt(1/m+1/(1-s-eta-m)).            (10)

Check every radical and reciprocal domain on the entire tile; require
beta>sqrt(eta), eps<1, m>0, kappa>=1, 1-s-eta>2m.

Every appearance of the old Ebar inside beta,tau,d in Theorem 65.1
was solely an upper bound for ||F||^2. This can be checked directly:

  B=tL+F >= [sqrt(1-s-u-w)/3-sqrt(w)] I;
  Tr B=t tau0+Tr F <= tau0+sqrt(2-tau0^2)sqrt(w);
  |B01|=|F01|<=sqrt(w/2).

The middle inequality uses t<=1 and the orthogonal projection of I
away from L; the last uses Hermitian F and diagonal L. In the inherited
high spectral graph proof, these imply the same high eigenvalue floor,
angle bounds, and |H01|<=tau sqrt(w/2)+s/2. They therefore give (10)
and the SAME error formulas, with a=sqrt(xi(1-xi)), b=1-xi, c=xi:

  O=272a eta+2a(176c+96b)d sqrt(s)
      +s[176(b+c sqrt(kappa)+a gph)^2
          +96(b sqrt(kappa)+c+a gph)^2
          +544a^2 sqrt(kappa)-272a^2],
  Bd=min(1,b+2a eps+c eps^2),
  Cd=min(1,c+2a eps+b eps^2),
  Ld=min(1,a(1+eps^2)+eps),
  Tc=(256eta^(2/3)+16eta^(1/3))Bd^2
       +(256eta^(1/3)+16eta^(2/3))Cd^2+272eta Ld^2,
  Mc=(256x^2y+16xy^2)b^2+(256xy^2+16x^2y)c^2,
  Bbase=c0-lambda q+272[s(1-2q)/(1-2s)+xi^2].

It follows from the original phase-sensitive signed graph compression
that G>=gamma(Mc-O-Tc). The proof preserves Z in every block, uses
Tr(H Lgraph) before absolute values, and estimates the two directed
high/low terms separately with weights 256,16. The low spectral mass
is bounded by eta using interlacing, without a dimension factor. Only
a strictly positive high block is inverted. Substituting the sharper
bound for its actual residual changes none of these signed arguments.

Retaining K<=H_s(u)-R(s,v) for the SAME physical state now gives

  Delta>=gamma[Bbase-O(w3)-Tc(w3)]
            +theta ka u+alpha[h(s)-H_s(u)+R(s,v)].          (11)

In particular theta ka u is still TOTAL warm energy. It is not replaced
by a residual energy. No assertion E<=w3 is made. Replacing the total
energy in that positive term would be unjustified; (11) follows directly
from the physical decomposition, (4)--(10), and the inherited cold proof.

All new residual bounds depend only on s,v,kb. The q derivative algebra
of the predecessor is consequently unchanged. The replay encloses
exactly gamma[Bbase'-O'-Tc'] over the ENTIRE [.0629,.0643] interval,
not at isolated q values. The capped directed norms use derivative 0
above their cap, the uncapped derivative below it, and the convex hull
at cap crossings. These are Lipschitz functions on the checked domain;
a strictly positive a.e. derivative proves monotonicity on the full
closed interval. Only after checking that positive lower bound does
the replay use (11) at q=.0629. If a domain or derivative test fails,
the cold bound is not used. The inherited cold_cell similarly checks
the exact directed-root derivative signs for (3) on the full q interval.

### 70.5. Exhaustive exact cover and all endpoints

The algorithm retains the predecessor's closed s,v partitions, entropy
tangents, recovery rectangles, and energy subdivision. All mathematical
admission decisions use integers and rationals. For s in [0,23/1000],
it first tries the entropy-dual floor global in v. Otherwise it splits
s and covers v in [0,1], preserving gain and inherited-sector boundaries.
The entropy-tangent floor is affine in v and concave in s; all four
corner bounds therefore apply throughout a rectangle. Recovery has
separate whole-rectangle Hellinger/KL/old lower bounds.

On each tile not consumed by an applicable all-energy sector, the
original variable gain gives E>=(2+g)u when E<=1/3. Adaptive closed bins
cover [2+g,4]. A whole bin passes by (3) at its lower energy endpoint,
or by (11), whose residual uses its upper energy endpoint kb. The
unbounded tail E>=4u passes by (3). A v tile is accepted only when
every bin and the entire tail pass. A full s strip is accepted only
when every v tile passes. Failed tentative partial covers are discarded.
The original primitive's fixed 1/50 gain is subtracted before the full
energy cost is added, avoiding any double counting.

Every accepted energy partition checks exact adjacency from 2+g to 4;
every v partition checks adjacency from 0 to 1 and total width 1;
the s forest checks adjacency from 0 to 23/1000 and its exact binary
node count. Method areas sum to 23/1000. Their product with the entire
q width 7/5000 is 161/5000000. These volume checks supplement, rather
than replace, interval bounds and adjacency checks. Every accepted
floor strictly exceeds 11/100000000>1/10000000.

If E>1/3 and s<=23/1000, the physical decomposition and K<=h(s) give

  Delta>theta/3-alpha h(s)
    >=theta/3-AU*(23/1000)[1+U(1000/23)]>11/100000000.      (12)

AU is the exact upper bracket of alpha, U an exact upper log bound.
For s>=23/1000 the inherited Theorem 45.2 applies: 2<=r<=4, R>=16,
and q<=1/5. Its established 4071-cell result gives

  Delta>gamma*256/1000=72/512125>11/100000000.              (13)

At s=0, positivity forces support in warm tensor supp(sigma), hence
u=K=0 and Delta>=C(0,q). The raw-dual first strip includes this endpoint
without dividing by s. At s>0,u=0 use (3) directly, nondecreasing in E;
no division by u is needed. The refined cold branch is used on positive
v tiles with certified domains. Singular joint states require no negative
spectral power, and repeated high eigenvalues are allowed in the graph
and Sylvester arguments. Equations (2),(12),(13), applicable inherited
sectors, and the exhaustive replay therefore prove (1) for all ranks,
energies, occupations, and complex phases.

### 70.6. Source normalization, replay, and limits

The original source is Jinsong Wu, Sharp Logarithmic Sobolev Inequalities
for q-Araki-Woods Ornstein-Uhlenbeck Semigroups, arXiv:2610.33686v1,
(3.54)--(3.55). Original-source normalization and attribution are inherited
from the supplied proof and the pinned Section 69.6. At cubic exponent,
cap beta=12 log 2, actual Gibbs odds 8 and 4096, the coefficient is
alpha=255/(1456 log 2). For nonzero PSD X, put Y=D^(1/6) X D^(1/6),
T=Tr Y^3>0, rho=Y^3/T. Then the original homogeneous deficit is exactly

  (9/8)Tr[Y^2 D^(1/6)L(X)D^(1/6)]-alpha H_D(Y)=T Delta(rho).

Thus (1) also gives deficit >T/10000000 on the stated powered-density
occupations. This fixed two-mode result proves neither arbitrary finite
signed-spin LSI nor the full hypercontractivity conjecture. The already
known Gibbs equality is unaffected and is not a new contribution here.

Run:

  python3.12 -B replay.py > receipt.json

The standalone replay uses the standard library, one process and bounded
caches. It reads only its own source, with no network, subprocess calls,
or file writes. The shell redirects its exact result into receipt.json.
Outward cold intervals have denominator 10^24. Square/cube roots use
integer comparisons; log bounds use a 24-term positive arctanh series
with explicit geometric tail and range reduction. Warm/recovery
primitives use exact Fractions, integer-checked 10^-12 root brackets,
and 16-term log bounds with tails. Products by alpha choose brackets
according to sign. Elapsed time and memory are observational fields only.

The input hashes and AST checks document inherited provenance. The
new recurrence is finite, every min is interval enclosed, and the
q derivative covers the full slab. This is an analytic physical proof
with an exact rational continuum replay, conditional on the explicitly
inherited physical theorems; it is not a Lean or official acceptance claim.

No Lean, Git writes, new worktree, build cache, or external mutation was
performed. All new artifacts belong to this directory only. Final exact
execution, witness, and cleanup results are recorded below.

### 70.7. A uniform exact improvement witness

The replay additionally verifies a closed-rectangle comparison at

  s in [14999/10000000,15001/10000000],
  v in [8999/10000,9001/10000], q=629/10000,
  E/u in [51/25,41/20].

Both sufficient bin-floor expressions use the SAME full recovery
maximum, enclosed directly with outward square roots and logarithms.
Their two-sided enclosures prove

  old joint floor <= -12867557232336621027/10^24 < -1/100000,
  new joint floor >= 606899721489589604817/10^24 > 3/5000.

The entire rectangle also satisfies the residual upper bound

  w3/u <= 50871024992296505016503/10^24 < 51/1000.

Thus a total energy cap 41u/20 gives a dominant thermal residual below
51u/1000 there. This is the quantitative coupling used by (11), not an
assumption about separate simultaneous minimizers. The exact q derivative
of the refined cold floor throughout [.0629,.0643] exceeds 1/80 on this
rectangle. The comparison concerns sufficient scalar bin-floor functions;
it asserts neither physical attainment of the bin nor a negative state.

A separate read-only mathematical reviewer checked the projection identity,
finite induction, physical substitution in beta,tau,d, unchanged total
energy cost, q derivative, and all-rank/complex-phase scope. That reviewer
independently reproduced the exact witness. The full cover is owned and
executed by this process only, without duplicate monitoring or execution.

### 70.8. Final exact execution and cleanup

The final standalone replay exited 0 with status PASS under Python 3.12.13.
It certifies the single WHOLE closed q slab [629/10000,643/10000].
Accepted s strips: 1893; tested: 3779.
Accepted v tiles: 21780; tested: 26523.
Discarded tentative partial covers: 0.
Maximum s/v depths: 14/4.
Accepted finite energy bins: 20629; refined cold bins: 10615.
Maximum energy bisection depth: 11.

Accepted v tiles by method:
  tilted_dual: 549
  variable_warm: 8930
  joint_energy: 10381
  cold_original_1: 1024
  cold_original_2: 896

The exact per-method sv areas in receipt.json sum to 23/1000;
the full sqv volume is 161/5000000.

The least accepted EXACT TILE FLOOR, rather than the physical minimum, is

  11038925794959623/100000000000000000000000

on s,v cell ['9263/4096000', '37073/16384000', '0', '4/5'],
using {'method': 'tilted_dual'}. It strictly exceeds
11/100000000>1/10000000.

The least lower enclosure of a used refined cold q derivative is

  1533080831485586124253/250000000000000000000000>0.

The partition SHA-256 is
  3988ba38ecceb64a8fc53361d285fe079f4af1fe9028c514a4002b55117a3ec1
The standalone replay SHA-256 is
  a1c4c2c2833ac445293a0b7093e1f645462e6212b9d706225c5a7aa241bc5830

The exploratory successful run and final run have exactly identical
partition hash, coverage counts, method areas, least floor, and derivative
floor. The final run additionally certifies the residual witness and
additional unchanged-function AST hashes. The independent mathematical
review passed; the full replay was not duplicated by that reviewer.

Owned trial receipts and progress files have been removed after the
final PASS and matching source-hash check. No worktree, package download,
build tree, or external artifact was created. The final proof.txt,
replay.py, and receipt.json remain in this directory as the persistent
deliverable. No Lean, Git write, or external mutation occurred.

### 70.9. Self-contained exact rational replay

Save the following code block byte-for-byte as `replay.py`, including its final newline, and run `python3.12 -B replay.py > receipt.json`. The supplied source hash is `a1c4c2c2833ac445293a0b7093e1f645462e6212b9d706225c5a7aa241bc5830`. The program uses only Python's standard library, one process and bounded caches; it reads only itself and makes no network calls, subprocess calls or file writes. Its output is the exact machine receipt reproduced in §70.10. Observational elapsed time and resident memory fields do not enter any mathematical decision.

```python
"""Exact residual-coupled full fibers for physical signed CAR, q>=.0629.

Pinned variable warm gain, recovery primitives and cold interval arithmetic.
New finite thermal-residual coupling refines signed cold/recovery bins.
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
Q0,Q1=Q(629,10000),Q(643,10000)
SC = Q(23, 1000)
S_GAIN, V_GAIN = Q(1,500), Q(19,20)
S_WIDTH = SC / 2**14
S_CUTS = [Q(0), Q(1,2000), Q(1,1250), Q(3,2500), Q(3,2000), Q(1,625), S_GAIN, SC]
TARGET = Q(1, 10_000_000)
FLOOR = Q(11, 100_000_000)
THETA, GAMMA = Q(71, 156), Q(9, 4*4097)
WARM_GAIN = Q(49,2304)  # Proved in warm sibling, proof.txt (9), before rounding.
EXTRA_GAIN = WARM_GAIN-Q(1,50)
LAMBDA = Q(1056, 273)
CEXP = Q(27254048792, 10**12)
TILT = Q(26, 25)
SCALE = 10**12
V_CUTS=[Q(0),Q(4,5),Q(17,20),Q(22,25),Q(9,10),Q(23,25),Q(47,50),Q(19,20),Q(49,50),Q(1)]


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



def floor24(value):
    return Q(value.numerator*10**24//value.denominator,10**24)

def ceil24(value):
    return -floor24(-value)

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

INHERITED_FUNCTION_AST_SHA256 = {'sqrt_up': 'ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d', 'hellinger_tile': '211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313', 'log_series': '4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959', 'logs': '4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96', 'cube_up': '9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682', 'entropy_lower': 'aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2', 'entropy_upper': 'ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04', 'alpha_lower_times': '3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4', 'alpha_upper_times': 'e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab', 'cold_cell': '94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148', 'dual_correction_lower': '69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec', 'kl_tile': 'f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996', 'recovery_correction_lower': '634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4', 'algebra_audit': '9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52'}

COLD_PREFIX_AST_SHA256 = '20ca9c3beb3322c15e5c169c418e28f1a45359c4e4cc009472869f172750de2d'

_cold_namespace={'__name__':'embedded_cold_replay'}
exec(compile(COLD_SOURCE,'<pinned cold exact replay>','exec'),_cold_namespace)
from types import SimpleNamespace
COLD=SimpleNamespace(**_cold_namespace)
I=COLD.I


def variable_warm_gain(a,b,l,r):
    """Proved finite coefficient g with E >= (2+g)u on a whole tile.

    The small-energy branch is E<=21u/10; its complementary branch
    gives g=1/10. The directed cubic spectral-ratio gap decreases in z.
    No sample or floating value enters the coefficient.
    """
    assert 0<a<=b<=SC and 0<=l<=r<=1
    fixed=WARM_GAIN if b<=S_GAIN and l>=V_GAIN else Q(0)
    if b>Q(1,500) or l<Q(4,5):
        return fixed
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    cap=I(Q(21,10))*u
    assert 3*cap.hi<COLD.SCALE
    amin=eta.sqrt()
    tmin=(1-s-u-cap).sqrt()
    beta=tmin/3-cap.sqrt()
    if beta.lo<=amin.hi:
        return fixed
    eps=(u.sqrt()/(beta-amin)).cap(s.sqrt()/beta)
    if eps.hi>=COLD.SCALE:
        return fixed
    delta=amin+cap.sqrt()+1-tmin
    offsq=9-18*delta**2
    if offsq.lo<=0:
        return fixed
    off=offsq.sqrt()-2*eps*I(Q(189,20)).sqrt()
    z=I(2).sqrt()*(amin/beta).cbrt()
    if off.lo<=0 or z.hi>=COLD.SCALE:
        return fixed
    # f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3 <= 0 on [0,1].
    zu=I(Q(z.hi,COLD.SCALE))
    gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
    gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
    # Round down to keep all subsequent energy endpoints small rationals.
    rounded=Q(gain.lo*10**6//COLD.SCALE,10**6)
    return max(fixed,min(Q(1,10),rounded))



def coupled_thermal_residual(s,v,k,rounds=3):
    """Upper bound for the dominant-block thermal residual, at E<=k*u.

    The exact projection identity gives F^2 <= (k-2+2*delta^2)*u.
    Each finite update uses only a previously proved trace bound delta.
    The returned intervals enclose the pointwise bound functions.
    """
    assert k>=2 and rounds>=0
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    fbar=I(k)*u
    assert 3*fbar.hi<=COLD.SCALE
    tmin=(1-s-u-fbar).sqrt()
    assert tmin.lo>0
    delta=eta.sqrt()+fbar.sqrt()+1-tmin
    for _ in range(rounds):
        fbar=fbar.cap((I(k-2)+2*delta**2)*u)
        tmin=(1-s-u-fbar).sqrt()
        assert tmin.lo>0
        delta=delta.cap((eta.sqrt()+fbar.sqrt())/tmin)
    return fbar,tmin,delta

def cap_derivative(value,derivative):
    """Interval for the a.e. derivative of min(1,value)."""
    if value.hi<=COLD.SCALE:
        return derivative
    if value.lo>=COLD.SCALE:
        return I(0)
    return I(min(0,derivative.lo),max(0,derivative.hi),raw=True)


def cold_formula(sa,sb,va,vb,qa,qb,ka,kb,derivative=False):
    """Residual-refined physical signed deficit floor, plus q derivative.

    The q derivative is that of the same explicit sufficient expression,
    with the coupled thermal residual from E<=kb*u; theta*ka*u stays total energy. It proves continuum
    monotonicity when used over [Q0,Q1]; no derivative of rho is taken.
    """
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    ebar,tmin,_=coupled_thermal_residual(s,v,kb)
    beta=tmin/3-ebar.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert eps.hi<COLD.SCALE
    g=eps/(1-eps**2).sqrt()
    m=beta**2-eta
    assert m.lo>0
    kap=(1-s-m)/m
    assert kap.lo>=COLD.SCALE
    assert (1-s-eta-2*m).lo>0
    rootk=kap.sqrt()
    tau0=(1+I(8).sqrt())/3
    tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()
    zz=tau*(ebar/2).sqrt()+s/2
    d=2*zz*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<COLD.SCALE//2
    aa=(xi*(1-xi)).sqrt()
    bb,cc=1-xi,xi
    f1=bb+cc*rootk+aa*g
    f2=bb*rootk+cc+aa*g
    over=272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2)
    bd=bb+2*aa*eps+cc*eps**2
    cd=cc+2*aa*eps+bb*eps**2
    ld=aa*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt()
    cb,ccross=256*er**2+16*er,256*er+16*er**2
    cross=cb*B**2+ccross*C**2+272*eta*L**2
    base=COLD.CC-COLD.LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    if not derivative:
        H=s*COLD.entropy((1-s)*v)+(1-s)*COLD.entropy(s*v)
        return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)
    dx=1/(1-2*s)
    da=dx*(1-2*xi)/(2*aa)
    df1=-dx+dx*rootk+da*g
    df2=-dx*rootk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*bb)+80*aa*dx)+s*(352*f1*df1+192*f2*df2+(1088*rootk-544)*aa*da)
    dB=cap_derivative(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_derivative(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_derivative(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*ccross*C*dC+544*eta*L*dL
    dbase=-COLD.LAM+544*(xi-s)/(1-2*s)
    return COLD.GAMMA*(dbase-dover-dcross)


def predecessor_cold_formula(sa,sb,va,vb,qa,qb,ka,kb,derivative=False):
    """Theorem 65.1's actual signed deficit floor, plus q derivative.

    The q derivative is that of the same explicit sufficient expression,
    with Ebar=kb*u and the energy cost theta*ka*u. It proves continuum
    monotonicity when used over [Q0,Q1]; no derivative of rho is taken.
    """
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    ebar=I(kb)*u
    beta=(1-s-u-ebar).sqrt()/3-ebar.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert eps.hi<COLD.SCALE
    g=eps/(1-eps**2).sqrt()
    m=beta**2-eta
    assert m.lo>0
    kap=(1-s-m)/m
    assert kap.lo>=COLD.SCALE
    assert (1-s-eta-2*m).lo>0
    rootk=kap.sqrt()
    tau0=(1+I(8).sqrt())/3
    tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()
    zz=tau*(ebar/2).sqrt()+s/2
    d=2*zz*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<COLD.SCALE//2
    aa=(xi*(1-xi)).sqrt()
    bb,cc=1-xi,xi
    f1=bb+cc*rootk+aa*g
    f2=bb*rootk+cc+aa*g
    over=272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2)
    bd=bb+2*aa*eps+cc*eps**2
    cd=cc+2*aa*eps+bb*eps**2
    ld=aa*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt()
    cb,ccross=256*er**2+16*er,256*er+16*er**2
    cross=cb*B**2+ccross*C**2+272*eta*L**2
    base=COLD.CC-COLD.LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    if not derivative:
        H=s*COLD.entropy((1-s)*v)+(1-s)*COLD.entropy(s*v)
        return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)
    dx=1/(1-2*s)
    da=dx*(1-2*xi)/(2*aa)
    df1=-dx+dx*rootk+da*g
    df2=-dx*rootk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*bb)+80*aa*dx)+s*(352*f1*df1+192*f2*df2+(1088*rootk-544)*aa*da)
    dB=cap_derivative(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_derivative(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_derivative(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*ccross*C*dC+544*eta*L*dL
    dbase=-COLD.LAM+544*(xi-s)/(1-2*s)
    return COLD.GAMMA*(dbase-dover-dcross)


SECTORS=[
 ('cold_original_1',Q(1,1250),Q(3,2500),Q(19,20),Q(1),Q(1,25),Q(17,250),Q(1,50000)),
 ('cold_original_2',Q(3,2500),Q(1,500),Q(49,50),Q(1),Q(1,25),Q(17,250),Q(1,100000)),
 ('cold_extra_B',Q(1,1250),Q(3,2000),Q(47,50),Q(1),Q(8,125),Q(17,250),Q(1,100000)),
]


def sector(a,b,l,r):
    for name,sa,sb,vl,vr,ql,qr,margin in SECTORS:
        if sa<=a<b<=sb and vl<=l<r<=vr and ql<=Q0<=Q1<=qr:
            return name,margin
    return None


def entropy_warm_lower(a,b,l,r):
    value,recovery=recovery_correction_lower(a,b,l,r)
    # Remove the inherited primitive's fixed gain; all energy is accounted
    # by ka in the calling code, using the newly proved variable floor.
    if b<=S_GAIN and l>=V_GAIN:
        value-=THETA*a*(1-a)*l/50
    return value,recovery


def energy_cover(a,b,l,r,cold,correction,recovery,gain):
    """Exact closed energy-ratio cover with an unbounded warm tail."""
    ulow=a*(1-a)*l
    start=2+gain
    baseline=cold+correction
    def warm(k):
        return baseline+THETA*(k-2)*ulow
    if warm(start)>FLOOR:
        return floor24(warm(start)),dict(method='variable_warm',gain=str(gain))
    if warm(Q(4))<=FLOOR:
        return None
    todo=[(start,Q(4),0)]
    accepted=[]
    minimum=None
    md=None
    while todo:
        ka,kb,depth=todo.pop()
        value=warm(ka)
        method='warm_energy'
        deriv=None
        if value<=FLOOR:
            try:
                # All q dependence of the cold expression is monotone,
                # proved with the exact derivative on this whole q slab.
                deriv=cold_formula(a,b,l,r,Q0,Q1,ka,kb,True)
                if deriv.lo>0:
                    bound=cold_formula(a,b,l,r,Q0,Q0,ka,kb)
                    cv=Q(bound.lo,COLD.SCALE)+recovery
                    if cv>value:
                        value=cv
                        method='joint_cold_recovery'
            except (AssertionError,ZeroDivisionError):
                pass
        if value>FLOOR:
            value=floor24(value)
            if value<=FLOOR:
                return None
            accepted.append((ka,kb,value,method,depth))
            minimum=value if minimum is None else min(minimum,value)
            if method=='joint_cold_recovery':
                dl=Q(deriv.lo,COLD.SCALE)
                md=dl if md is None else min(md,dl)
        elif depth<11:
            m=(ka+kb)/2
            todo.extend([(m,kb,depth+1),(ka,m,depth+1)])
        else:
            return None
    accepted.sort()
    end=start
    for ka,kb,value,method,depth in accepted:
        assert ka==end and value>FLOOR
        end=kb
    assert end==4
    minimum=min(minimum,floor24(warm(Q(4))))
    return minimum,dict(method='joint_energy',gain=str(gain),energy_cells=len(accepted),
                        max_energy_depth=max(t[4] for t in accepted),
                        cold_energy_cells=sum(t[3]=='joint_cold_recovery' for t in accepted),
                        q_derivative_lower=str(md),
                        energy_partition_sha256=hashlib.sha256(repr(accepted).encode()).hexdigest())


def tile_cover(a,b,cold,raw):
    todo=[(l,r,0) for l,r in zip(V_CUTS,V_CUTS[1:])]
    todo.sort(key=lambda x:-abs((x[0]+x[1])/2-Q(179,200)))
    accepted=[]
    tested=0
    while todo:
        l,r,depth=todo.pop()
        tested+=1
        sec=sector(a,b,l,r)
        if sec:
            name,value=sec
            details=dict(method=name)
        elif raw>FLOOR:
            value,details=raw,dict(method='tilted_dual')
        else:
            correction,recovery=entropy_warm_lower(a,b,l,r)
            gain=variable_warm_gain(a,b,l,r)
            result=energy_cover(a,b,l,r,cold,correction,recovery,gain)
            value,details=(Q(-1),{}) if result is None else result
        value=floor24(value)
        if value>FLOOR:
            accepted.append((l,r,value,depth,details))
        elif depth<11:
            mid=(l+r)/2
            todo.extend([(mid,r,depth+1),(l,mid,depth+1)])
        else:
            return None,tested
    accepted.sort()
    end=Q(0)
    for l,r,_,_,_ in accepted:
        assert l==end
        end=r
    assert end==1
    assert sum(r-l for l,r,_,_,_ in accepted)==1
    return accepted,tested


def full_cover():
    roots=list(zip(S_CUTS,S_CUTS[1:]))
    stack=[(a,b,0) for a,b in reversed(roots)]
    endpoint=Q(0)
    tested=leaves=vtested=maxsd=maxvd=failed=0
    counts={};areas={};minima={};gain_range=[]
    energy_cells=cold_energy_cells=max_energy_depth=0
    mind=None
    minimum=None
    digest=hashlib.sha256()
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
            assert depth<26,('uncovered s strip',str(a),str(b))
            mid=(a+b)/2
            stack.extend([(mid,b,depth+1),(a,mid,depth+1)])
            continue
        assert a==endpoint
        endpoint=b
        leaves+=1
        maxsd=max(maxsd,depth)
        for l,r,value,vd,detail in cover:
            method=detail['method']
            counts[method]=counts.get(method,0)+1
            areas[method]=areas.get(method,Q(0))+(b-a)*(r-l)
            if method not in minima or value<minima[method][0]:
                minima[method]=(value,[str(x) for x in (a,b,l,r)])
            maxvd=max(maxvd,vd)
            if minimum is None or value<minimum[0]:
                minimum=(value,[str(x) for x in (a,b,l,r)],detail)
            if 'gain' in detail:
                gain_range.append(Q(detail['gain']))
            if method=='joint_energy':
                energy_cells+=detail['energy_cells']
                cold_energy_cells+=detail['cold_energy_cells']
                max_energy_depth=max(max_energy_depth,detail['max_energy_depth'])
                if detail['q_derivative_lower']!='None':
                    dl=Q(detail['q_derivative_lower'])
                    mind=dl if mind is None else min(mind,dl)
            digest.update(json.dumps([*[str(x) for x in (a,b,l,r,value)],detail],sort_keys=True).encode()+b'\n')
        if ARGS.progress and leaves%100==0:
            print('accepted s',leaves,'endpoint',str(endpoint),'v tiles',sum(counts.values()),file=sys.stderr,flush=True)
    assert endpoint==SC
    assert tested==2*leaves-len(roots)
    assert sum(areas.values(),Q(0))==SC
    assert areas['cold_original_1']==Q(1,50000)
    assert areas['cold_original_2']==Q(1,62500)
    assert areas.get('cold_extra_B',Q(0))==0
    value,cell,detail=minimum
    assert value>FLOOR>TARGET
    return dict(status='PASS',closed_q_interval=[str(Q0),str(Q1)],
                accepted_s_cells=leaves,tested_s_cells=tested,
                accepted_v_tiles=sum(counts.values()),tested_v_tiles=vtested,
                discarded_partial_v_covers=failed,
                max_s_depth=maxsd,max_v_depth=maxvd,
                accepted_tiles_by_method=counts,
                exact_sv_area_by_method={k:str(v) for k,v in areas.items()},
                exact_total_sv_area=str(SC),exact_total_sqv_volume=str(SC*(Q1-Q0)),
                minimum_lower_exact=str(value),minimum_s_v_cell=cell,minimum_detail=detail,
                minimum_by_method={k:dict(lower_exact=str(v[0]),s_v_cell=v[1]) for k,v in minima.items()},
                gain_range=[str(min(gain_range)),str(max(gain_range))],
                energy_cells=energy_cells,cold_energy_cells=cold_energy_cells,
                max_energy_depth=max_energy_depth,minimum_cold_q_derivative_exact=str(mind),
                partition_sha256=digest.hexdigest())


SOURCE_AUDIT = {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '6c765e0b69787d4144d0c37b71a4c2d802f8f917', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '6c765e0b69787d4144d0c37b71a4c2d802f8f917', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 196420, 'sha256': '8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5', 'working_file_equal_to_pin': True}], 'predecessor_artifacts': {'../next-wu-explicit-cold-warm-deficit-20261204/proof.txt': 'a72a7b448fbb98f1561790345a467e2ba3e9573279014604266cbf11c3a2d341', '../next-wu-explicit-cold-warm-deficit-20261204/replay.py': 'c3a577dd35fb5b4d825036b86a927ca5761cd7af284fb38c8bc32aad9600322e', '../next-wu-explicit-cold-warm-deficit-20261204/receipt.json': 'd8381d931e4784328e83b31800fab71881c7ceac7298d48a66d08bba3f5f32db'}, 'inherited_source_read_audit': {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '48ffab4addfefa3f160ee6b6b9448a857b72efcd', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '48ffab4addfefa3f160ee6b6b9448a857b72efcd', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 130406, 'sha256': 'cecc4f68ee933eca57a6402a8b881800ca19395c278f99fe287170beb05beccb', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing', 'pin': '215ec50cd34bbfafe3a88b03651ff473afb5e2ad', 'path': 'D5/S3/Quantum/Semigroups/TwistedTwoModeOUComparison.lean', 'bytes': 6232, 'sha256': 'c4666606e3304a2a1009214ef36ee7ae5efddeae417b92a5e75f954ab7a9422b', 'working_file_equal_to_pin': True}], 'artifact_sha256': {'../next-wu-cold-warm-lower-fibers-20261204/proof.txt': '64bff000199398577ba05d0c587b367fd2f6f673417923d100e5a365502de12f', '../next-wu-cold-warm-lower-fibers-20261204/replay.py': '7c0302f7993127fdbbbc1a40b480a71516bc52129fef705a3ee145a900499e9c', '../next-wu-cold-warm-lower-fibers-20261204/receipt.json': '569e0571ab83de2d5fdf6e4a442993b340cc953ce3e0841e00e00ad66a7b6da4', '../next-wu-cold-warm-combined-fibers-20261204/proof.txt': '6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8', '../next-wu-cold-warm-combined-fibers-20261204/replay.py': '36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356', '../next-wu-cold-warm-combined-fibers-20261204/receipt.json': '2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93', '../next-wu-conditional-power-ancilla-obstruction-20261203/audit/wu-v1-Arakiv2_copy.tex': 'c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c'}, 'paper': {'author': 'Jinsong Wu', 'title': 'Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups', 'version': 'arXiv:2610.33686v1', 'url': 'https://arxiv.org/html/2610.33686v1#S3.E54', 'checked_tex_labels': ['qubit:entropy', 'qubit:energy', 'qubit:main-theorem', 'spin:relations', 'spin:state', 'spin:Sblocks', 'spin:factor', 'con:hyper', 'same:spin-lsi', 'same:alpha'], 'scope': 'Cubic exponent s=3, cap beta=12 log 2, two CAR signs -1, root odds 2 and 16; not the deformation q in the paper title. The finite signed-spin LSI is a sufficient condition for Conjecture 3.14, not the full conjecture.'}}}


ADDITIONAL_UNCHANGED_AST_SHA256 = {'variable_warm_gain': '22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e', 'cap_derivative': '9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe', 'entropy_warm_lower': 'f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da', 'energy_cover': '6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557', 'tile_cover': '5422b750e4e8e885597fda612ad2c21a521781212bbb76543cc13ef37020a168', 'predecessor_cold_formula': '346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6'}

def provenance_audit():
    import ast
    def digest(node):
        return hashlib.sha256(ast.dump(node,include_attributes=False).encode()).hexdigest()
    own=ast.parse(Path(__file__).read_text())
    actual={node.name:digest(node) for node in own.body
            if isinstance(node,ast.FunctionDef) and node.name in INHERITED_FUNCTION_AST_SHA256}
    assert actual==INHERITED_FUNCTION_AST_SHA256 and len(actual)==14
    assert digest(ast.parse(COLD_SOURCE))==COLD_PREFIX_AST_SHA256
    extra={node.name:digest(node) for node in own.body
        if isinstance(node,ast.FunctionDef) and node.name in ADDITIONAL_UNCHANGED_AST_SHA256}
    assert extra==ADDITIONAL_UNCHANGED_AST_SHA256
    return dict(status='PASS',unchanged_inherited_functions=actual,
                verbatim_cold_prefix_ast_sha256=COLD_PREFIX_AST_SHA256,additional_unchanged_functions=extra)


def analytic_audit():
    # The original entropy-dual hypotheses, unchanged from the predecessor.
    assert CEXP.numerator**765*2**3976>CEXP.denominator**765
    assert 2*THETA/Q(255,1456)==Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA==272-LAMBDA
    assert 0<CEXP*TILT<1 and TILT>1
    assert CEXP*TILT+(1-CEXP*TILT)*SC<Q(1,16)
    assert L2>Q(1,2) and FLOOR>TARGET
    assert Q0==Q(629,10000) and Q1==Q(643,10000)
    def mul(a,b):
        z=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                z[i+j]+=x*y
        return z
    def diff(a):
        return [i*a[i] for i in range(1,len(a))]
    p=mul([1,-2,1],[1,4,1])
    den=[1,1,1]
    lhs=mul(diff(p),den)
    rhs=mul(p,diff(den))
    assert [x-2*y for x,y in zip(lhs,rhs)]==[0,-18,0,18,0,0]
    # This identity proves f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3.
    box=[Q(7,5000),Q(3,2000),Q(22,25),Q(47,50)]
    box_gain=variable_warm_gain(*box)
    assert box_gain==Q(15463,500000)>Q(3,100)
    s,v,q=Q(143,100000),Q(91,100),Q(657,10000)
    oldlo,oldhi=warm_point_enclosures(s,v,q)
    coldold=COLD.cell_bounds(s,s,v,v,q,q,Q(2),Q(17,8))[1]
    gain=variable_warm_gain(s,s,v,v)
    assert gain==Q(36651,1000000)
    newlo,newhi=oldlo+THETA*gain*s*(1-s)*v,oldhi+THETA*gain*s*(1-s)*v
    assert oldhi<-Q(3,10_000_000) and coldold.hi<0
    assert newlo>Q(1,50000)
    return dict(status='PASS',directed_spectral_gap_derivative_identity='PASS',
                entropy_dual_hypotheses='PASS',
                uniform_warm_gain=dict(s=[str(x) for x in box[:2]],v=[str(x) for x in box[2:]],
                    exact_gain=str(box_gain),simple_proved_energy_coefficient='203/100',
                    all_warm_energies=True),
                same_point_improvement=dict(q=str(q),s=str(s),v=str(v),
                    old_warm_enclosure=[str(floor24(oldlo)),str(ceil24(oldhi))],
                    old_16_bin_cold_floor_enclosure=coldold.show(),
                    new_gain=str(gain),
                    new_warm_enclosure=[str(floor24(newlo)),str(ceil24(newhi))],
                    new_strict_floor='1/50000',
                    interpretation='sufficient estimates at the same coordinates, not physical attainment or a negative state'))



def direct_recovery_interval(s,v):
    """Two-sided enclosure of the unchanged complete recovery maximum.

    Used only for the uniform analytic improvement witness, interior to
    the probability domain. The full cover retains the inherited tile
    lower bounds, which also handle all its boundary cases.
    """
    p0,r0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,r1=s*v,s*v*(2-v)
    def H(p,r):
        return (p.sqrt()-r.sqrt())**2+((1-p).sqrt()-(1-r).sqrt())**2
    def KL(p,r):
        return p*(p/r).log()+(1-p)*((1-p)/(1-r)).log()
    old=s*(1-s)*v**2*(1-v)**2
    hel=s*H(p0,r0)+(1-s)*H(p1,r1)
    kl=s*KL(p0,r0)+(1-s)*KL(p1,r1)
    return I(max(old.lo,hel.lo,kl.lo),max(old.hi,hel.hi,kl.hi),raw=True)


def coupling_audit():
    sa,sb,vl,vr=Q(14999,10**7),Q(15001,10**7),Q(8999,10**4),Q(9001,10**4)
    ka,kb=Q(51,25),Q(41,20)
    s,v=I(sa,sb),I(vl,vr)
    u=s*(1-s)*v
    recovery=COLD.ALPHA*direct_recovery_interval(s,v)
    old=predecessor_cold_formula(sa,sb,vl,vr,Q0,Q0,ka,kb)+recovery
    new=cold_formula(sa,sb,vl,vr,Q0,Q0,ka,kb)+recovery
    residual,tmin,trace=coupled_thermal_residual(s,v,kb)
    residual_ratio=residual/u
    derivative=cold_formula(sa,sb,vl,vr,Q0,Q1,ka,kb,True)
    assert Q(old.hi,COLD.SCALE)<-Q(1,100000)
    assert Q(new.lo,COLD.SCALE)>Q(3,5000)
    assert Q(residual_ratio.hi,COLD.SCALE)<Q(51,1000)
    assert Q(derivative.lo,COLD.SCALE)>Q(1,80)
    # The witness is separated from boundary/domain ambiguity on its
    # entire closed rectangle, not merely evaluated at a midpoint.
    assert sa<sb and vl<vr and ka<kb and Q0<Q1
    return dict(status='PASS',finite_residual_updates=3,
        projection_identity='p=||A_perp||^2+||F||^2+2u-2|Tr(LC)|^2',
        trace_identity='t Tr(LC)=-Tr((A+F)C)',
        witness=dict(s=[str(sa),str(sb)],v=[str(vl),str(vr)],
            q=str(Q0),energy_ratio=[str(ka),str(kb)],
            old_joint_enclosure=old.show(),new_joint_enclosure=new.show(),
            identical_complete_recovery_enclosure=recovery.show(),
            refined_residual_ratio_enclosure=residual_ratio.show(),
            refined_cold_q_derivative_enclosure=derivative.show(),
            old_upper_less_than='-1/100000',new_lower_greater_than='3/5000',
            residual_ratio_upper_less_than='51/1000',
            q_derivative_lower_greater_than='1/80',
            interpretation='uniform sufficient bin-floor comparisons; no physical attainment or negative state asserted'),
        residual_usage='only cold beta,tau,d; positive theta*ka*u remains total energy',
        variable_warm_gain='unchanged predecessor',recovery='unchanged max of old,Hellinger,KL')


def main():
    started=time.monotonic()
    provenance=provenance_audit()
    analytic=analytic_audit()
    audit=algebra_audit()
    audit['used_energy_gain_coefficient']='unchanged predecessor variable coefficient and full 49/2304 where eligible'
    coupling=coupling_audit()
    result=full_cover()
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert min(large_e,large_s)>FLOOR
    result.update(strict_full_fiber_margin=str(TARGET),
                  verification='analytic physical signed proof plus exact rational interval replay; no Lean or official acceptance claim',
                  root_odds=[2,16],physical_jumps=['|0><1| tensor I','diag(1,-1) tensor |0><1|'],
                  scope='all complex trace-one PSD two-mode densities; all warm occupations and energies, joint multiplicities, phases and ranks 1-4',
                  predecessor_closed_q_interval=['643/10000','271/4000'],
                  predecessor_strict_margin=str(TARGET),
                  combined_closed_q_interval=['629/10000','271/4000'],
                  lower_endpoint_extension='7/5000',
                  provenance_audit=provenance,source_read_audit=SOURCE_AUDIT,
                  inherited_all_energy_sectors=[dict(name=n,s=[str(a),str(b)],v=[str(l),str(r)],q=[str(ql),str(qr)],strict_margin=str(m)) for n,a,b,l,r,ql,qr,m in SECTORS if ql<=Q0<=Q1<=qr],
                  inherited_sector_certificates_newly_replayed=False,
                  excluded_sector='cold_extra_B: q>=8/125 does not contain the new whole q slab',
                  inherited_variable_gain_audit=analytic,new_residual_coupling_audit=coupling,
                  all_tile_floors_exceed=str(FLOOR),
                  large_energy_lower_exact=str(large_e),
                  inherited_large_s_lower_exact=str(large_s),
                  literal_CAR_audit=audit,
                  elapsed_seconds_display_only=time.monotonic()-started,
                  python_version=sys.version.split()[0],
                  maximum_resident_set_size_platform_units=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  resource_platform=sys.platform,
                  arithmetic='integer and rational outward intervals, roots and logarithm series; no floating mathematical decisions',
                  implementation='standalone standard library; one process; bounded caches; reads only itself; no network, subprocesses or file writes',
                  replay_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
```

### 70.10. Exact receipt and independent audit

The supplied final receipt has SHA-256 `1cd70a9ff406bbb92efed8c950d39703e908210d3c326cd1d6d9426eb676dcd9` and the supplied proof has SHA-256 `f2f6c3205a13748350899d0ceb6f82915d2e7d6b8d3f5340222bf7f53c3ae229`. The independent audit has SHA-256 `6a02ec5798b28be39569cdf4148ae0894057a6829879f152ca0540af36fd21f7`. The replay source and receipt are retained as exact machine contracts: rerunning the code under Python 3.12.13 produces `status: PASS`, the whole closed slab `[629/10000,643/10000]`, and the exact rational coverage and provenance fields below.

The key non-observational receipt fields are: accepted/tested $s$ cells `1893/3779`; accepted/tested $v$ tiles `21780/26523`; maximum subdivision depths `14/4`; finite energy bins `20629`; refined cold bins `10615`; maximum energy depth `11`; exact $sv$ area `23/1000`; exact $sqv$ volume `161/5000000`; least accepted tile floor `11038925794959623/100000000000000000000000`, on `['9263/4096000','37073/16384000',0,4/5]`; least used refined cold derivative lower enclosure `1533080831485586124253/250000000000000000000000`; and partition SHA-256 `3988ba38ecceb64a8fc53361d285fe079f4af1fe9028c514a4002b55117a3ec1`. The exact method counts are `tilted_dual: 549`, `variable_warm: 8930`, `joint_energy: 10381`, `cold_original_1: 1024`, `cold_original_2: 896`.

#### Supplied `receipt.json` (exact JSON)

```json
{
  "status": "PASS",
  "closed_q_interval": [
    "629/10000",
    "643/10000"
  ],
  "accepted_s_cells": 1893,
  "tested_s_cells": 3779,
  "accepted_v_tiles": 21780,
  "tested_v_tiles": 26523,
  "discarded_partial_v_covers": 0,
  "max_s_depth": 14,
  "max_v_depth": 4,
  "accepted_tiles_by_method": {
    "tilted_dual": 549,
    "variable_warm": 8930,
    "joint_energy": 10381,
    "cold_original_1": 1024,
    "cold_original_2": 896
  },
  "exact_sv_area_by_method": {
    "tilted_dual": "435829/20480000",
    "variable_warm": "11609871/8192000000",
    "joint_energy": "2179617/8192000000",
    "cold_original_1": "1/50000",
    "cold_original_2": "1/62500"
  },
  "exact_total_sv_area": "23/1000",
  "exact_total_sqv_volume": "161/5000000",
  "minimum_lower_exact": "11038925794959623/100000000000000000000000",
  "minimum_s_v_cell": [
    "9263/4096000",
    "37073/16384000",
    "0",
    "4/5"
  ],
  "minimum_detail": {
    "method": "tilted_dual"
  },
  "minimum_by_method": {
    "tilted_dual": {
      "lower_exact": "11038925794959623/100000000000000000000000",
      "s_v_cell": [
        "9263/4096000",
        "37073/16384000",
        "0",
        "4/5"
      ]
    },
    "variable_warm": {
      "lower_exact": "114686199582101353/1000000000000000000000000",
      "s_v_cell": [
        "2273/1280000",
        "1137/640000",
        "17/20",
        "22/25"
      ]
    },
    "joint_energy": {
      "lower_exact": "123565465810673789/1000000000000000000000000",
      "s_v_cell": [
        "1211/1280000",
        "303/320000",
        "7/10",
        "4/5"
      ]
    },
    "cold_original_1": {
      "lower_exact": "1/50000",
      "s_v_cell": [
        "1/1250",
        "41/51200",
        "19/20",
        "49/50"
      ]
    },
    "cold_original_2": {
      "lower_exact": "1/100000",
      "s_v_cell": [
        "3/2500",
        "123/102400",
        "49/50",
        "1"
      ]
    }
  },
  "gain_range": [
    "0",
    "97033/1000000"
  ],
  "energy_cells": 20629,
  "cold_energy_cells": 10615,
  "max_energy_depth": 11,
  "minimum_cold_q_derivative_exact": "1533080831485586124253/250000000000000000000000",
  "partition_sha256": "3988ba38ecceb64a8fc53361d285fe079f4af1fe9028c514a4002b55117a3ec1",
  "strict_full_fiber_margin": "1/10000000",
  "verification": "analytic physical signed proof plus exact rational interval replay; no Lean or official acceptance claim",
  "root_odds": [
    2,
    16
  ],
  "physical_jumps": [
    "|0><1| tensor I",
    "diag(1,-1) tensor |0><1|"
  ],
  "scope": "all complex trace-one PSD two-mode densities; all warm occupations and energies, joint multiplicities, phases and ranks 1-4",
  "predecessor_closed_q_interval": [
    "643/10000",
    "271/4000"
  ],
  "predecessor_strict_margin": "1/10000000",
  "combined_closed_q_interval": [
    "629/10000",
    "271/4000"
  ],
  "lower_endpoint_extension": "7/5000",
  "provenance_audit": {
    "status": "PASS",
    "unchanged_inherited_functions": {
      "sqrt_up": "ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d",
      "hellinger_tile": "211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313",
      "log_series": "4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959",
      "logs": "4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96",
      "cube_up": "9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682",
      "entropy_lower": "aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2",
      "entropy_upper": "ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04",
      "alpha_lower_times": "3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4",
      "alpha_upper_times": "e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab",
      "cold_cell": "94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148",
      "dual_correction_lower": "69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec",
      "kl_tile": "f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996",
      "recovery_correction_lower": "634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4",
      "algebra_audit": "9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52"
    },
    "verbatim_cold_prefix_ast_sha256": "20ca9c3beb3322c15e5c169c418e28f1a45359c4e4cc009472869f172750de2d",
    "additional_unchanged_functions": {
      "variable_warm_gain": "22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e",
      "cap_derivative": "9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe",
      "predecessor_cold_formula": "346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6",
      "entropy_warm_lower": "f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da",
      "energy_cover": "6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557",
      "tile_cover": "5422b750e4e8e885597fda612ad2c21a521781212bbb76543cc13ef37020a168"
    }
  },
  "source_read_audit": {
    "versioned_read_checks": [
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "6c765e0b69787d4144d0c37b71a4c2d802f8f917",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
        "bytes": 304582,
        "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
        "working_file_equal_to_pin": true
      },
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "6c765e0b69787d4144d0c37b71a4c2d802f8f917",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
        "bytes": 196420,
        "sha256": "8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5",
        "working_file_equal_to_pin": true
      }
    ],
    "predecessor_artifacts": {
      "../next-wu-explicit-cold-warm-deficit-20261204/proof.txt": "a72a7b448fbb98f1561790345a467e2ba3e9573279014604266cbf11c3a2d341",
      "../next-wu-explicit-cold-warm-deficit-20261204/replay.py": "c3a577dd35fb5b4d825036b86a927ca5761cd7af284fb38c8bc32aad9600322e",
      "../next-wu-explicit-cold-warm-deficit-20261204/receipt.json": "d8381d931e4784328e83b31800fab71881c7ceac7298d48a66d08bba3f5f32db"
    },
    "inherited_source_read_audit": {
      "versioned_read_checks": [
        {
          "repository": "/Users/macstudio/omega/trureturing-source-theories",
          "pin": "48ffab4addfefa3f160ee6b6b9448a857b72efcd",
          "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
          "bytes": 304582,
          "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
          "working_file_equal_to_pin": true
        },
        {
          "repository": "/Users/macstudio/omega/trureturing-source-theories",
          "pin": "48ffab4addfefa3f160ee6b6b9448a857b72efcd",
          "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
          "bytes": 130406,
          "sha256": "cecc4f68ee933eca57a6402a8b881800ca19395c278f99fe287170beb05beccb",
          "working_file_equal_to_pin": true
        },
        {
          "repository": "/Users/macstudio/omega/trureturing",
          "pin": "215ec50cd34bbfafe3a88b03651ff473afb5e2ad",
          "path": "D5/S3/Quantum/Semigroups/TwistedTwoModeOUComparison.lean",
          "bytes": 6232,
          "sha256": "c4666606e3304a2a1009214ef36ee7ae5efddeae417b92a5e75f954ab7a9422b",
          "working_file_equal_to_pin": true
        }
      ],
      "artifact_sha256": {
        "../next-wu-cold-warm-lower-fibers-20261204/proof.txt": "64bff000199398577ba05d0c587b367fd2f6f673417923d100e5a365502de12f",
        "../next-wu-cold-warm-lower-fibers-20261204/replay.py": "7c0302f7993127fdbbbc1a40b480a71516bc52129fef705a3ee145a900499e9c",
        "../next-wu-cold-warm-lower-fibers-20261204/receipt.json": "569e0571ab83de2d5fdf6e4a442993b340cc953ce3e0841e00e00ad66a7b6da4",
        "../next-wu-cold-warm-combined-fibers-20261204/proof.txt": "6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8",
        "../next-wu-cold-warm-combined-fibers-20261204/replay.py": "36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356",
        "../next-wu-cold-warm-combined-fibers-20261204/receipt.json": "2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93",
        "../next-wu-conditional-power-ancilla-obstruction-20261203/audit/wu-v1-Arakiv2_copy.tex": "c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c"
      },
      "paper": {
        "author": "Jinsong Wu",
        "title": "Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups",
        "version": "arXiv:2610.33686v1",
        "url": "https://arxiv.org/html/2610.33686v1#S3.E54",
        "checked_tex_labels": [
          "qubit:entropy",
          "qubit:energy",
          "qubit:main-theorem",
          "spin:relations",
          "spin:state",
          "spin:Sblocks",
          "spin:factor",
          "con:hyper",
          "same:spin-lsi",
          "same:alpha"
        ],
        "scope": "Cubic exponent s=3, cap beta=12 log 2, two CAR signs -1, root odds 2 and 16; not the deformation q in the paper title. The finite signed-spin LSI is a sufficient condition for Conjecture 3.14, not the full conjecture."
      }
    }
  },
  "inherited_all_energy_sectors": [
    {
      "name": "cold_original_1",
      "s": [
        "1/1250",
        "3/2500"
      ],
      "v": [
        "19/20",
        "1"
      ],
      "q": [
        "1/25",
        "17/250"
      ],
      "strict_margin": "1/50000"
    },
    {
      "name": "cold_original_2",
      "s": [
        "3/2500",
        "1/500"
      ],
      "v": [
        "49/50",
        "1"
      ],
      "q": [
        "1/25",
        "17/250"
      ],
      "strict_margin": "1/100000"
    }
  ],
  "inherited_sector_certificates_newly_replayed": false,
  "excluded_sector": "cold_extra_B: q>=8/125 does not contain the new whole q slab",
  "inherited_variable_gain_audit": {
    "status": "PASS",
    "directed_spectral_gap_derivative_identity": "PASS",
    "entropy_dual_hypotheses": "PASS",
    "uniform_warm_gain": {
      "s": [
        "7/5000",
        "3/2000"
      ],
      "v": [
        "22/25",
        "47/50"
      ],
      "exact_gain": "15463/500000",
      "simple_proved_energy_coefficient": "203/100",
      "all_warm_energies": true
    },
    "same_point_improvement": {
      "q": "657/10000",
      "s": "143/100000",
      "v": "91/100",
      "old_warm_enclosure": [
        "-170302271022411889/500000000000000000000000",
        "-340604475278751953/1000000000000000000000000"
      ],
      "old_16_bin_cold_floor_enclosure": [
        "-77929415606711911/200000000000000000000000",
        "-389647078033559547/1000000000000000000000000"
      ],
      "new_gain": "36651/1000000",
      "new_warm_enclosure": [
        "10667607411452463111/500000000000000000000000",
        "21335214889670998047/1000000000000000000000000"
      ],
      "new_strict_floor": "1/50000",
      "interpretation": "sufficient estimates at the same coordinates, not physical attainment or a negative state"
    }
  },
  "new_residual_coupling_audit": {
    "status": "PASS",
    "finite_residual_updates": 3,
    "projection_identity": "p=||A_perp||^2+||F||^2+2u-2|Tr(LC)|^2",
    "trace_identity": "t Tr(LC)=-Tr((A+F)C)",
    "witness": {
      "s": [
        "14999/10000000",
        "15001/10000000"
      ],
      "v": [
        "8999/10000",
        "9001/10000"
      ],
      "q": "629/10000",
      "energy_ratio": [
        "51/25",
        "41/20"
      ],
      "old_joint_enclosure": [
        "-18522066477783976633/1000000000000000000000000",
        "-12867557232336621027/1000000000000000000000000"
      ],
      "new_joint_enclosure": [
        "606899721489589604817/1000000000000000000000000",
        "612331786142775091531/1000000000000000000000000"
      ],
      "identical_complete_recovery_enclosure": [
        "25783311546471016753/500000000000000000000000",
        "27004790924246810913/500000000000000000000000"
      ],
      "refined_residual_ratio_enclosure": [
        "6354204807240266791693/125000000000000000000000",
        "50871024992296505016503/1000000000000000000000000"
      ],
      "refined_cold_q_derivative_enclosure": [
        "3135332061830651166567/250000000000000000000000",
        "13081178293224741309031/1000000000000000000000000"
      ],
      "old_upper_less_than": "-1/100000",
      "new_lower_greater_than": "3/5000",
      "residual_ratio_upper_less_than": "51/1000",
      "q_derivative_lower_greater_than": "1/80",
      "interpretation": "uniform sufficient bin-floor comparisons; no physical attainment or negative state asserted"
    },
    "residual_usage": "only cold beta,tau,d; positive theta*ka*u remains total energy",
    "variable_warm_gain": "unchanged predecessor",
    "recovery": "unchanged max of old,Hellinger,KL"
  },
  "all_tile_floors_exceed": "11/100000000",
  "large_energy_lower_exact": "9670111263242165365441011055109339941385927337040893055007828612973622818898931153223349385340156636833/77999954655794602930843151235620560102873068398502700782871662594826209224997848746773513139605553152000",
  "inherited_large_s_lower_exact": "72/512125",
  "literal_CAR_audit": {
    "warm_small_energy_cap": "21/5000",
    "rare_block_norm_square_upper": "519/5000000",
    "spectral_gap_lower": "7691/30000",
    "crossing_off_norm_coefficient_lower": "223/125",
    "proved_energy_gain_coefficient": "49/2304",
    "used_energy_gain_coefficient": "unchanged predecessor variable coefficient and full 49/2304 where eligible",
    "signed_CAR_and_Gibbs_ratios": "PASS",
    "directed_scalar_ratio_identity": "PASS"
  },
  "elapsed_seconds_display_only": 84.66362287499942,
  "python_version": "3.12.13",
  "maximum_resident_set_size_platform_units": 47185920,
  "resource_platform": "darwin",
  "arithmetic": "integer and rational outward intervals, roots and logarithm series; no floating mathematical decisions",
  "implementation": "standalone standard library; one process; bounded caches; reads only itself; no network, subprocesses or file writes",
  "replay_sha256": "a1c4c2c2833ac445293a0b7093e1f645462e6212b9d706225c5a7aa241bc5830"
}
```

#### Independent audit (verbatim supplied evidence)

```text
Independent audit, 4 December 2026

VERDICT: PASS for the new analytic residual coupling and exact continuum
replay, conditional on the explicitly attributed inherited physical
theorems. No mathematical discrepancy was found. The complete replay was
executed once in a fresh Python process; every non-observational receipt
field agrees exactly. This is not Lean verification or official acceptance.

Inputs and execution

Audited ../proof.txt, ../replay.py and ../receipt.json. Their SHA-256 hashes
were checked before execution and again after the audit calculations:

proof.txt, 19124 bytes:
  f2f6c3205a13748350899d0ceb6f82915d2e7d6b8d3f5340222bf7f53c3ae229
replay.py, 48814 bytes:
  a1c4c2c2833ac445293a0b7093e1f645462e6212b9d706225c5a7aa241bc5830
receipt.json, 14421 bytes:
  1cd70a9ff406bbb92efed8c950d39703e908210d3c326cd1d6d9426eb676dcd9

Working directory was this independent/ directory. Exact command:
  python3.12 -B ../replay.py > replay-receipt.json 2> replay-stderr.txt

Interpreter: /opt/homebrew/bin/python3.12, Python 3.12.13, darwin.
Assertions enabled; optimization level 0. Execution started immediately
after the input-hash check at 2026-12-04T05:04:03.123087+00:00.
The process exited 0; stderr was empty. The receipt reports elapsed time
84.52882333402522 seconds and peak resident set size 47202304 platform
units (bytes on darwin). No predecessor replay or inherited sector replay
was executed, and no second full-cover monitoring process was started.

Receipt comparison

Compared the complete recursively nested JSON objects, including all
keys, container contents, exact rational strings, integers, booleans,
hashes, domain descriptions and inherited-dependency declarations.
All 46 non-observational top-level fields, comprising 233 scalar leaves,
are identical. There are no missing, additional or differing mathematical
or provenance fields. receipt-comparison.json records every matched leaf
path and all observational values. Of the four observational fields,
python_version and resource_platform also match. The only differences:

  elapsed_seconds_display_only:
    supplied 84.66362287499942; independent 84.52882333402522
  maximum_resident_set_size_platform_units:
    supplied 47185920; independent 47202304

These observations do not enter any mathematical admission decision.

The matching results include:
  closed q slab [629/10000,643/10000]
  accepted/tested s cells 1893/3779, maximum s depth 14
  accepted/tested v tiles 21780/26523, maximum v depth 4
  discarded partial v covers 0
  finite energy bins 20629, refined cold bins 10615, maximum depth 11
  method counts tilted_dual 549, variable_warm 8930, joint_energy 10381,
    cold_original_1 1024, cold_original_2 896
  exact sv method areas respectively
    435829/20480000, 11609871/8192000000, 2179617/8192000000,
    1/50000, 1/62500
  total sv area 23/1000; total sqv volume 161/5000000
  minimum accepted tile floor
    11038925794959623/100000000000000000000000
  its s,v cell [9263/4096000,37073/16384000,0,4/5], tilted_dual
  minimum used refined cold q-derivative lower enclosure
    1533080831485586124253/250000000000000000000000
  partition SHA-256
    3988ba38ecceb64a8fc53361d285fe079f4af1fe9028c514a4002b55117a3ec1

All per-method minima, gain bounds, analytic/algebra audits, witness
enclosures, large-energy and large-s rational bounds, scope fields,
source records and source/function hashes also agree exactly. Additional
independent Fraction checks confirmed the area sum, slab volume, count
sum, binary-forest identity 3779=2*1893-7, positive derivative, and strict
ordering of the least tile floor above 11/100000000 above 1/10000000.
The tile floor is a certified lower bound, not the physical infimum.

Physical projection and finite residual induction

The warm/cold ordering and cold change of eigenbasis leave the warm
thermal matrix L=diag(1,sqrt(8))/3 unchanged. Its Hilbert--Schmidt norm
is one. For Hermitian A,B and arbitrary complex C, the orthogonal
projection coefficients are a=Tr(LA), t=Tr(LB), c=Tr(LC). The projected
cold coefficient matrix [[a,c],[conj(c),t]] is Hermitian. Consequently

  p=||A-aL||^2+||B-tL||^2+2u-2|c|^2

is exactly the squared distance to the stated thermal subspace. There
is no restriction that C or c be real and no requirement that this
orthogonal projection be positive. Setting F=B-tL, positivity of B gives
t>=0, and orthogonality gives t^2=1-s-u-||F||^2 and t<=1.

The off-diagonal entry of the cold marginal is Tr(AC+CB)=0. Trace
cyclicity therefore gives t*c=-Tr((A+F)C), also for complex C. Absolute
Hilbert--Schmidt Cauchy--Schwarz gives the quotient trace bound (7).
For the initial bound use
  |c|=|Tr((L-A-B)C)|
      <= (sqrt(eta)+sqrt(w0)+1-T0)*sqrt(u),
since ||B-L|| <= ||F||+1-t and t>=T0>0.

Start with ||F||^2<=p<=E<=k*u=w0. If the old trace bound is
|c|<=d_j*sqrt(u), the exact projection identity gives
  ||F||^2 <= (k-2+2*d_j^2)*u.
Taking its minimum with w_j preserves an upper bound. The new positive
T_{j+1} then gives the next trace bound through the trace identity.
This proves each of the three updates in (9) by finite induction.
There is no fixed-point assumption, contraction assumption, or assumption
that scalar minimizers correspond to the same physical state.

Substitution into the signed cold proof

Checked the proof of the pinned Theorem 65.1, not merely its statement.
Its uses of the old energy cap in beta,tau,d are bounds on F, and can
therefore use any certified w>=||F||^2:
  B >= (sqrt(1-s-u-w)/3-sqrt(w))*I;
  Tr B <= tau0+sqrt(2-tau0^2)*sqrt(w);
  |B01|=|F01| <= sqrt(w/2).
For the trace inequality, project I orthogonally away from L. Its squared
norm is 2-tau0^2=1-4*sqrt(2)/9>0 (32<81 proves the radical's domain).
The entry bound uses both off-diagonal entries of Hermitian F, explaining
the factor 1/2. In the dominant density block,
  H=B^2+C* C-(rho_low)11,
and |(B^2)01|=(Tr B)|B01|. The other two off-diagonal contributions
are at most u/2 and eta/2, so |H01|<=tau*sqrt(w/2)+s/2.
These are exactly the substitutions used in d and the graph estimate.

The high/low spectral argument retains interlacing low mass <=eta,
the positive high-block floor, and the original directed weights 256,16.
Its Z-dependent commutator and phase-sensitive Tr(H Lgraph) cancellation
remain present. No estimate of E<=w3 is used. In code and equation (11),
the positive energy contribution is still theta*ka*u, the TOTAL warm
energy lower bound. The unchanged recovery lower bound is added for the
same state. The old 1/50 gain is removed from the warm primitive before
the full energy increment is added, so there is no double counting.

Domains and derivatives

Reviewed the fixed-rational interval operations, rounding directions,
signed products, reciprocals, min/cap, roots and logarithm tails. Integer
root comparisons and positive arctanh-series tails enclose their true
values. Negative products with alpha choose the opposite bracket as
required. Function minima are enclosed as minima of endpoint bounds;
they are not independently sampled physical residuals.

All refined calls check k>=2, k*u<=1/3, positive T at every residual
update, beta>sqrt(eta), eps<1, m>0, kappa>=1 and 1-s-eta>2m.
These imply the high-block inverses and graph square roots are defined;
sqrt and reciprocal primitives also assert their own full-interval
domains. The q derivative additionally has 0<xi<1/2 and 1-2s>0,
so its division by 2*sqrt(xi*(1-xi)) is safe.

Differentiated the actual refined expressions: residual w3 depends on
s,v,kb and is independent of q. The code's base, O, and directed cross
derivatives agree with their displayed formulas. In particular the
coefficient 80 comes from (176*c+96*b)'=80/(1-2s), and the base derivative
is -lambda+544*(xi-s)/(1-2s). Below a cap the uncapped derivative is used,
above it zero, and at a crossing their convex hull. These continuous
functions are Lipschitz on each certified compact q domain. A positive
a.e. derivative therefore justifies using q=629/10000 for the entire
closed q slab. Derivative and domain failures cannot admit a cold bin:
the code falls back to the warm bound or subdivides. The inherited
cold_cell checks its directed-root derivative signs over the whole slab.

Cover, boundary states and signs

Reviewed exact adjacency checks for all accepted energy partitions,
the entire unbounded E>=4u tail, v partitions from 0 to 1, and s forest
from 0 to 23/1000. A strip is counted only after its complete v cover
passes; failed partial covers are discarded. Entropy tangent bounds are
affine in v and concave in s, so all four corners suffice. Recovery uses
whole-rectangle Hellinger/KL/old bounds rather than recovery corner
sampling. Hellinger has no extra factor 1/2. Per-method areas alone are
not treated as proof of coverage.

The normalized domain v<=1 is valid for all states: with P the rare cold
projection, eta=Tr(sqrt(rho) P sqrt(rho) P). Cauchy--Schwarz applied to
rho^(1/4) P rho^(1/4) and rho^(1/2) gives eta>=s^2, hence
u=s-eta<=s(1-s). No real-state assumption is involved.

At s=0 positivity restricts support and gives u=K=0; the first raw-dual
strip contains this endpoint without dividing by s. At u=0 the warm
bound is nondecreasing in E and needs no division by u. Large energy
E>1/3 has the separate rational floor in (12). Large s>=23/1000 uses
the explicitly inherited Theorem 45.2, giving 72/512125. The two retained
old all-energy sectors contain the WHOLE new q slab. Sector B starts at
8/125 and is correctly excluded; it is not extrapolated to q=.0629.

The literal jumps are Jw[0,2]=Jw[1,3]=1 and
Jc[0,1]=1, Jc[2,3]=-1. The exact matrix checks verify nilpotency, the
CAR anticommutators and Gibbs edge ratios 8,4096. Both signed directed
energies use the physical normalization gamma_t=9/[4(1+t^3)]. A global
negative jump gives the same energy, but removing the relative minus
sign does not. The new reasoning preserves arbitrary complex phases,
singular states and repeated high eigenvalues; it uses only positive
spectral powers and certified positive high-block inverses.

Uniform improvement witness

On the complete witness rectangle s=[14999/10000000,15001/10000000],
v=[8999/10000,9001/10000], q=629/10000 and energy ratio [51/25,41/20],
the independently executed replay reproduces exactly:
  old sufficient floor upper = -12867557232336621027/10^24 < -1/100000
  new sufficient floor lower = 606899721489589604817/10^24 > 3/5000
  w3/u upper = 50871024992296505016503/10^24 < 51/1000
  refined q derivative lower = 3135332061830651166567/(250000000000000000000000)
                            > 1/80.
All corresponding two-sided endpoints and the identical complete
max(old,Hellinger,KL) recovery enclosure match the supplied receipt.
These compare sufficient scalar floor functions on an entire rectangle;
they do not establish bin attainability, a negative physical state, or
that the true deficit equals either sufficient bound.

Provenance and actual extent

Independently read the two current theory files and their exact pinned
Git objects at 6c765e0b69787d4144d0c37b71a4c2d802f8f917. Read-only
git show used GIT_NO_LAZY_FETCH=1 and GIT_OPTIONAL_LOCKS=0. Working bytes
equal pinned bytes, with the claimed lengths and SHA-256 hashes:
  dimension-free occupation volume: 304582 bytes,
    63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6
  signed cold spectral volume: 196420 bytes,
    8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5
Read Sections 65 and 69 of the signed volume and the large-s theorem and
coherence inputs in the preceding volume. The corrected pinching argument
contracts signed cold energy, rather than asserting energy preservation.
Its diagonal jumps e,-e have identical energies, and convexity/homogeneity
give the required nonnegative cold remainder.

All three explicitly supplied predecessor artifact hashes were checked
against actual files and match. Compared actual predecessor ASTs with
the current source: all 14 primitive functions, all six additional
functions (renaming predecessor_cold_formula back to cold_formula), and
the embedded cold source agree. This checks actual inheritance beyond
the replay's self-contained expected-hash assertions. The predecessor
receipt confirms the claimed [643/10000,271/4000] interval and margin.

The standalone replay does NOT reopen the cited source files or establish
historical provenance records at runtime: SOURCE_AUDIT is embedded data.
The current pins and direct predecessor checks above were performed by
this audit. Historical source-read assertions remain attributed records.
The old all-energy sector certificates, the large-s 4071-cell result,
one-qubit inequality, entropy/recovery theorems and original Wu
normalization remain explicit inherited theorem inputs. Their complete
numerical certificates were not rerun in this audit.

The new verified result is Delta(rho)>1/10000000 on the full closed
occupation fiber 629/10000<=q<=643/10000 at fixed cubic root odds (2,16),
ordinary trace and the physical signed jumps, for every complex trace-one
PSD two-mode density. Together with the explicitly inherited predecessor
theorem this gives [629/10000,271/4000], a downward extension of 7/5000.
It imposes no warm occupation/energy, rank 1--4, phase or multiplicity
restriction. Here q is cold empty occupation, not Wu's deformation
parameter. The homogeneous observable statement follows conditionally
from the inherited normalization by multiplication by T=Tr(Y^3)>0.
This does not prove arbitrary signed-spin LSI or the full hypercontractivity
conjecture and does not supply a negative physical counterexample. The
known Gibbs equality q=1/4097 is outside the new slab.

Evidence and cleanup

Retained only the requested audit and useful independent replay evidence
created here: audit.txt, replay-receipt.json and receipt-comparison.json.
The empty stderr and redundant exit-status file were removed after their
results were preserved above. Existing brief.txt was not changed. No
worktree, package download, build tree or bytecode cache was created.
No Lean process, Git write, network operation or external mutation was
performed. The three audited parent artifacts were left unchanged.

Independent replay receipt SHA-256:
  987a09538b306779b59dca0f335276005364ba0438715593697bc66720191d8a
Field comparison SHA-256:
  ebc4fde547fb1bda56cca38a11e1fec1a5ff9b5a33127a39617aa386ac0936bf
```

## 追加锚（本行以下为增补区）

## 71. Residual and orthogonal-crossing warm gains on the lower signed-CAR slab

This batch appends to §70 of [the signed cold spectral transfer continuation](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION.md#70-a-residual-coupling-below-the-signed-car-occupation-cutoff), initially committed on `theory/wu-full-slab-629-20261204` at `7d04c9b22e62feff5e2561f8e8ecf3112412a92f`. It extends the lower occupation endpoint from $629/10000$ to $3/50$. Existing sections and their claims retain their bytes and numbering. Sections 71.1–71.5 give the mathematical argument and its dependencies; §§71.6–71.8 preserve the complete author proof, executable source, and original receipt; §71.9 records the later independent review.

### 71.1. Physical normalization and full-fiber statement

Use warm-first order $00,01,10,11$, ordinary matrix trace, and natural logarithms. Set

$$
\begin{aligned}
e&=|0\rangle\langle1|,& Z&=\operatorname{diag}(1,-1),&
J_w&=e\otimes I,& J_c&=Z\otimes e,\\
d_t&=\frac{\operatorname{diag}(1,t^3)}{1+t^3},&D&=d_2\otimes d_{16},&
\gamma_t&=\frac9{4(1+t^3)},&\gamma&=\gamma_{16},\\
\alpha&=\frac{255}{1456\log2},&\theta&=\frac{71}{156}.
\end{aligned}
$$

For every complex trace-one positive semidefinite $4\times4$ matrix $\rho$, define

$$
\begin{aligned}
E_t(\rho;J)&=\gamma_t\bigl[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
-t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\bigr],\\
E&=E_2(\rho;J_w),\qquad \sigma=\operatorname{Tr}_w\rho,\qquad q=\sigma_{00},\\
D_{\rm rel}(\rho\Vert D)&=\operatorname{Tr}\rho(\log\rho-\log D),\\
\Delta(\rho)&=E+E_{16}(\rho;J_c)-\alpha D_{\rm rel}(\rho\Vert D).
\end{aligned}
$$

The zero-eigenvalue entropy terms use their continuous values. In particular, the physical jump has $J_c[0,1]=1$, $J_c[2,3]=-1$; its relative sign remains present in the cold estimate. The occupation $q$ is distinct from Wu's deformation parameter.

**Theorem 71.1 (lower complete signed-CAR occupation slab).** Relative to the inherited physical inequalities and certificates specified below, every such $\rho$ satisfies

$$
\frac3{50}\le q\le\frac{629}{10000}
\quad\Longrightarrow\quad
\Delta(\rho)>\frac1{10000000}.
$$

The quantifiers include arbitrary warm occupation and energy, all complex phases and joint eigenframes, repeated eigenvalues, and PSD ranks $1$–$4$. Together with §70 and its predecessors, the same strict margin holds on $[3/50,271/4000]$.

The proof is given in §§71.2–71.4, with its complete source and arithmetic certificate in §§71.6–71.8.

### 71.2. Finite residual coupling and the new crossing estimate

Put $s=\lambda_{\min}(\sigma)$ and $S=\sqrt\rho$. In a cold marginal eigenbasis with rare coordinate first, write

$$
S=\begin{pmatrix}A&C\\C^*&B\end{pmatrix},\quad
u=\|C\|_{\rm HS}^2,\quad \eta=s-u=\operatorname{Tr}A^2,\quad
\operatorname{Tr}B^2=1-s-u,\quad v=\frac{u}{s(1-s)}.
$$

All unmarked matrix norms below are Hilbert–Schmidt norms. Hilbert–Schmidt Cauchy–Schwarz applied to $\rho^{1/4}P_{\rm rare}\rho^{1/4}$ and $\rho^{1/2}$ gives $\eta\ge s^2$, hence $0\le v\le1$ whenever $s>0$ on this slab. Let $L=\sqrt{d_2}=\operatorname{diag}(1,\sqrt8)/3$, $a=\operatorname{Tr}(LA)$, $t=\operatorname{Tr}(LB)$, $c=\operatorname{Tr}(LC)$, and $F=B-tL$. Let $p$ be the squared Hilbert–Schmidt distance from $S$ to $\{L\otimes T:T=T^*\}$ in warm-first order. The inherited bounds are $p\le E$ and, when $E\le1/3$, $(2/9)\|D_w\|^2\ge p\ge2u$. The thermal projection identity and marginal diagonality give

$$
\begin{aligned}
p&=\|A-aL\|^2+\|F\|^2+2u-2|c|^2,\\
tc&=-\operatorname{Tr}((A+F)C),\qquad t^2=1-s-u-\|F\|^2,\qquad 0\le t\le1.
\end{aligned}
$$

For $E\le K_0u\le1/3$, start with $w_0=K_0u$, $T_0=\sqrt{1-s-u-w_0}$, $\delta_0=\sqrt\eta+\sqrt{w_0}+1-T_0$ and perform exactly three updates:

$$
\begin{aligned}
w_{j+1}&=\min\{w_j,(K_0-2+2\delta_j^2)u\},\\
T_{j+1}&=\sqrt{1-s-u-w_{j+1}},\\
\delta_{j+1}&=\min\{\delta_j,(\sqrt\eta+\sqrt{w_{j+1}})/T_{j+1}\}.
\end{aligned}
$$

The checked $T_j>0$ and the two identities imply by finite induction $\|F\|^2\le w_j$ and $|c|\le\delta_j\sqrt u$. This works for arbitrary complex $C$ and uses no limiting iteration. Use $w=w_3$, $T=T_3$, $\delta=\delta_3$ below.

**Lemma 71.2 (orthogonal crossing).** For an orthogonal projection $W$, let $\mathcal O_W X=WX(I-W)+(I-W)XW$. If $\|P-Q\|_{\rm op}\le\epsilon<1/2$, then every complex matrix $X$ satisfies

$$
\|\mathcal O_P X\|_{\rm HS}\ge
\sqrt{1-4\epsilon^2}\,\|\mathcal O_Q X\|_{\rm HS}
-2\epsilon\,\|(I-\mathcal O_Q)X\|_{\rm HS}.
$$

Proof. The reflection formula $\mathcal O_WX=[X-(2W-I)X(2W-I)]/2$ gives $\|\mathcal O_P-\mathcal O_Q\|\le2\epsilon$. These are orthogonal projections on the complex Hilbert–Schmidt space. For $X_1=\mathcal O_QX$, orthogonality yields $\|\mathcal O_PX_1\|^2\ge(1-4\epsilon^2)\|X_1\|^2$; for $X_0=(I-\mathcal O_Q)X$, $\|\mathcal O_PX_0\|\le2\epsilon\|X_0\|$. The reverse triangle inequality proves the claim.

Take $Q$ to project on the dominant cold coordinate and $P$ on the two largest eigenvalues of $S$. With

$$
\beta=T/3-\sqrt w>\sqrt\eta,\qquad
\epsilon=\min\left\{\frac{\sqrt u}{\beta-\sqrt\eta},\frac{\sqrt s}{\beta}\right\},\qquad
D_w=\sqrt8\,SJ_w-J_wS,
$$

the inherited Sylvester/min–max argument supplies $\|P-Q\|_{\rm op}\le\epsilon$. Only a positive high/low gap is inverted. For Hermitian $H=\begin{pmatrix}a&z\\\bar z&b\end{pmatrix}$,

$$
\|\sqrt8\,He-eH\|^2=9|z|^2+(\sqrt8a-b)^2.
$$

Its upper bound is $9\|H\|^2$ in general and $8\|H\|^2$ for PSD $H$. Apply the latter to $A$, the former to $F$, and use $\sqrt8Le-eL=0$. The exact directed off-block identity then gives

$$
\begin{aligned}
\|(I-\mathcal O_Q)D_w\|^2&\le8\eta+9w,\\
\|\mathcal O_QD_w\|^2&=9u+9(|C_{00}|^2+|C_{11}|^2)-18|c|^2
\ge(9-18\delta^2)u.
\end{aligned}
$$

Thus $\|\mathcal O_PD_w\|\ge\omega\sqrt u$, for any positive certified lower bound on the maximum of

$$
\begin{aligned}
\omega_{\rm orth}&=\sqrt{1-4\epsilon^2}\sqrt{9-18\delta^2}
-2\epsilon\sqrt{(8\eta+9w)/u},\\
\omega_{\rm total}&=\sqrt{9-18\delta^2}-2\epsilon\sqrt{9K_0/2}.
\end{aligned}
$$

Every domain and radical is checked on the whole tile. A failed domain contributes no new gain.

### 71.3. An energy gain valid at every warm budget

**Lemma 71.3 (residual-assisted warm gain).** For $u>0$, a rational $K_0\ge2$, $K_0u\le1/3$, and the checked domains above, put

$$
z=\sqrt2\,(\sqrt\eta/\beta)^{1/3}<1,\qquad
f(z)=\frac{(1-z)^2(1+4z+z^2)}{9(1+z+z^2)^2},\qquad
g(K_0)=\min\{K_0-2,f(z)\omega^2/4\}.
$$

Then $E\ge(2+g(K_0))u$ at every energy.

Proof. If $E>K_0u$, use $g\le K_0-2$. Otherwise the residual bounds hold. In Lemma 69.2's directed cubic expansion, the universal spectral ratio is $8/9$ and every $P$-crossing cell has excess at least $f(z)$. The underlying identities are

$$
\begin{aligned}
9(a+b)^2(a^2+b^2)-8(a^2+ab+b^2)^2&=(a-b)^2(a^2+4ab+b^2),\\
f'(z)&=\frac{2z(z-1)(z+1)}{(z^2+z+1)^3}\le0\quad(0\le z\le1).
\end{aligned}
$$

Consequently

$$
E\ge\frac29\|D_w\|^2+\frac{f(z)}4\|\mathcal O_PD_w\|^2
\ge2u+\frac{f(z)\omega^2}4u.
$$

Zero spectral cells are interpreted continuously. Repeated eigenvalues within the separated groups are allowed, and no low eigenvalue is inverted. Taking the maximum of certified gains over $K_0\in\{41/20,21/10,11/5\}$, the inherited variable gain, and the applicable $49/2304$ gain preserves validity. These gains are never added. The implementation rounds new constants down to multiples of $10^{-6}$.

### 71.4. Signed cold/recovery combination and exhaustive coverage

Proof of Theorem 71.1. Keep the physical decomposition and recovery inputs of §§69.2 and 70.2. With binary entropy $h$, let $H_s(u)=s h(u/s)+(1-s)h(u/(1-s))$. The recovery correction is $R=\max(R_{\rm old},R_H,R_{\rm KL})$ for the same state; squared Hellinger distance has no factor $1/2$. The explicit marginal identity in the source proof below yields

$$
\Delta\ge C(s,q)+\theta E+\alpha[h(s)-H_s(u)+R(s,v)].
$$

Theorem 65.1's signed cold graph floor remains valid with $w_3$ as the upper bound for $\|F\|^2$ in its $\beta,\tau,d$ expressions. In each closed bin $E/u\in[k_a,k_b]$, the residual uses $K_0=k_b$ while the positive energy term is $\theta k_a u$. This bounds the total energy contribution once. It retains the relative signed jump, distinct directed weights $256,16$, low mass at most $\eta$, and inversion only of the checked positive high block. The full formula and its exact capped derivative are in `cold_formula` below and §70.4.

For $0\le s\le23/1000$, the forest first tries the inherited entropy-dual floor. Otherwise it covers the complete $v$ interval $[0,1]$ and every energy bin from $2+g$ to $4$, followed by the unbounded tail $E\ge4u$. The inherited fixed $1/50$ gain is removed before using the new energy endpoint. Every used cold bin has a strictly positive derivative enclosure throughout $q\in[3/50,629/10000]$, so evaluation at $q=3/50$ is valid. Capped crossings include both derivative branches; local Lipschitz continuity justifies the a.e. derivative argument. Domain or derivative failure requires another valid bound or subdivision.

The only inherited all-energy sectors are $(s,v)\in[1/1250,3/2500]\times[19/20,1]$ with margin $1/50000$, and $[3/2500,1/500]\times[49/50,1]$ with margin $1/100000$. Both hold on $q\in[1/25,17/250]$, containing this whole slab. Sector B, requiring $q\ge8/125$, is excluded. The old sector certificates and the large-$s$ certificate are inherited rather than rerun.

Exact adjacency checks cover each energy interval, then $v\in[0,1]$, then $s\in[0,23/1000]$; the forest also checks its binary node count. Method areas sum to $23/1000$ and the $sqv$ volume is $667/10000000$. These area identities supplement the adjacency and whole-tile inequalities. All admitted floors strictly exceed $11/100000000>1/10000000$.

For $E>1/3$, $s\le23/1000$, the inherited nonnegative remainders and $K\le h(s)$ give $\Delta>\theta/3-\alpha h(s)$, whose exact lower bracket exceeds $11/100000000$. For $s\ge23/1000$, Theorem 45.2's inherited 4,071-cell result applies at root odds $2,16$ and $q\le1/5$, giving $\Delta>72/512125$. At $s=0$, positivity forces $u=K=0$ and the first raw strip covers the endpoint without division. At $s>0,u=0$, the warm floor is nondecreasing in $E$; no energy-ratio division is needed. These cases complete the proof for all stated ranks and energies.

On the whole rectangle $s\in[14999/10000000,15001/10000000]$, $v\in[8999/10000,9001/10000]$, comparison cap $21/10$ gives original scalar gain $<17/500$, residual-only gain $>21/500$, orthogonal-crossing gain $>11/200$, and orthogonal minus original $>21/1000$. The implemented rounded gain is $55047/1000000$, so $E\ge(411/200)u$ uniformly there. These compare sufficient expressions for the same physical state; they make no attainment or negative-state claim.

### 71.5. Attribution, inheritance, and verification boundary

The original source remains Jinsong Wu, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1, equations (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). Recovery inputs retain their attribution to entropy data processing; Junge–Renner–Sutter–Wilde–Winter, arXiv:1509.07127v3, Theorem 2.1 and Remark 2.2; Sutter–Berta–Tomamichel, arXiv:1604.03023v3, Corollary 4.2. The new residual-assisted and orthogonal-crossing gain is a continuation of the repository argument, without a claim that it is a theorem of those external papers or a literature novelty claim.

The source proof reads the dimension-free occupation and signed cold volumes at `6c765e0b69787d4144d0c37b71a4c2d802f8f917`; their SHA-256 digests are respectively `63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6` and `8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5`. The inherited sharp one-qubit inequality, physical entropy/coherence bounds, recovery results, old sectors, Theorem 45.2, and Wu normalization remain explicit dependencies.

For nonzero PSD $X$, put $Y=D^{1/6}XD^{1/6}$, $T=\operatorname{Tr}Y^3>0$, $\rho=Y^3/T$. At cubic exponent $3$, cap $\beta=12\log2$, and Gibbs odds $8,4096$, the inherited normalization identifies the original homogeneous deficit with $T\Delta(\rho)$. The new slab therefore gives margin $T/10000000$. It does not establish arbitrary finite signed-spin LSI or the entire hypercontractivity conjecture. Gibbs equality at $q=1/4097$ is outside the slab.

The mathematical delivery is an analytic matrix proof with an exact rational continuum certificate, conditional on the inherited inputs. The author and the subsequent independent reviewer each obtained exact replay `PASS`; neither is Lean/kernel verification or official acceptance. This preparation reformats and packages the supplied work; it introduces no additional independent proof reviewer or fresh full-cover execution.

### 71.6. Verbatim author proof and historical provenance

The following block preserves `proof.txt` byte for byte, including its original date, attribution and author-stage execution record. Its statements that no independent review of this continuation yet exists describe the earlier author stage. They are superseded, as a review-status record, by the later independent APPROVE/PASS summarized in §71.9; the source bytes remain intact. Local directory strings in this block and in the executable's embedded provenance record historical reads only. They are not runtime dependencies.

<!-- BEGIN EXACT PROOF 71 -->
```text
Residual and orthogonal-crossing warm gains for the signed cubic CAR fiber
4 December 2026

1. Physical normalization and scope.

Use warm-first order 00,01,10,11 and ordinary matrix trace. Write
 e=|0><1|, Z=diag(1,-1), J_w=e tensor I, J_c=Z tensor e,
 d_t=diag(1,t^3)/(1+t^3), D=d_2 tensor d_16,
 gamma_t=9/[4(1+t^3)], gamma=gamma_16,
 alpha=255/(1456 log 2), theta=71/156,
 E_t(rho;J)=gamma_t[Tr rho(t^3 JJ*+J*J)
  -t^2 Tr(rho^(2/3)J rho^(1/3)J*)
  -t Tr(rho^(1/3)J rho^(2/3)J*)],
 E=E_2(rho;J_w), Delta=E+E_16(rho;J_c)-alpha D_rel(rho||D).
Here q=(Tr_w rho)00 is cold empty occupation, not Wu's deformation q.
The relative cold sign J_c[0,1]=1, J_c[2,3]=-1 is retained throughout.

This proof concerns every complex trace-one positive semidefinite 4x4
rho, without restrictions on warm occupation or energy, phases, joint
multiplicities, or ranks 1--4. The new exact theorem is
 3/50<=q<=629/10000  =>  Delta(rho)>1/10000000.
Its final exact execution results are recorded in Section 9.

2. Inherited inputs and provenance.

The explicitly supplied antecedent is
 ../next-wu-full-slab-629-20261204/{proof.txt,replay.py,receipt.json}
with independent/audit.txt and independent/replay-receipt.json. Its exact
closed slab [629/10000,643/10000] and the preceding results together prove
Delta>1/10000000 on [629/10000,271/4000]. The independent audit was PASS;
it is an inherited audit, not an independent review of this new work.

The two theory volumes, read at pinned source SHA
6c765e0b69787d4144d0c37b71a4c2d802f8f917 in the shared read-only repository
/Users/macstudio/omega/trureturing-source-theories, are
 docs/develop/theory/ContextualSpacetimeQuantum/
  WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md
  WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md.
The pinned bytes equal working bytes. Their SHA-256 hashes respectively are
 63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6
 8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5
and their byte lengths are 304582 and 196420. The SHA belongs to this
source repository; it is not a tree in the main implementation repository.
No source checkout, fetch, write or build was used.

Let sigma=Tr_w rho, s=lambda_min(sigma), S=sqrt(rho). In a cold marginal
eigenbasis with rare coordinate first, put
 S=[[A,C],[C*,B]], u=||C||_HS^2, eta=s-u=Tr A^2,
 Tr B^2=1-s-u, v=u/[s(1-s)].
For 0<s<1/2, 0<=v<=1. Indeed s^2<=Tr(S P S P)=eta by HS Cauchy--Schwarz
applied to rho^(1/4) P rho^(1/4) and rho^(1/2), for rare projection P.

Inherited physical inputs (signed volume Sections 65 and 69) are
 Delta=delta_16(sigma)+G+theta E
       +(1-theta)(J_sigma+R_sigma)-alpha K,
 delta_16,G,J_sigma,R_sigma>=0, K<=h(s),
 K<=H_s(u)-R(s,v), H_s(u)=s h(u/s)+(1-s)h(u/(1-s)),
 E>=(2/9)||D_w||_HS^2, p<=E, and E<=1/3 implies
 (2/9)||D_w||_HS^2>=p>=2u,
 D_w=sqrt(8) S J_w-J_w S.
Here p is squared distance to {sqrt(d_2) tensor T:T=T*}, h is continuous
binary entropy with natural logarithms, and
 p0=1-(1-s)v, r0=1-(1-s)v(2-v), p1=sv, r1=sv(2-v),
 R_old=s(1-s)v^2(1-v)^2,
 R_H=s H2(p0,r0)+(1-s)H2(p1,r1),
 R_KL=s d(p0||r0)+(1-s)d(p1||r1), R=max(R_old,R_H,R_KL),
 H2(p,r)=(sqrt(p)-sqrt(r))^2+(sqrt(1-p)-sqrt(1-r))^2.
There is no factor 1/2 in H2. All these recovery terms refer to the SAME
physical state. Their original attribution is entropy data processing;
Junge--Renner--Sutter--Wilde--Winter, arXiv:1509.07127v3, Theorem 2.1
and Remark 2.2; Sutter--Berta--Tomamichel, arXiv:1604.03023v3,
Corollary 4.2. They are retained inputs, not newly established here.

G>=0 is the physical signed inequality. Warm occupation pinching
contracts cold energy by convexity and covariance; the two diagonal
jumps e,-e have equal energies, and convexity/homogeneity give the
marginal lower bound. Pinching does not preserve the whole energy.

3. Finite thermal-residual coupling, inherited and reused.

Let L=sqrt(d_2)=diag(1,sqrt8)/3, a=Tr(LA), t=Tr(LB), c=Tr(LC),
F=B-tL. Then ||L||_HS=1, F is Hermitian and Tr(LF)=0, and
 p=||A-aL||_HS^2+||F||_HS^2+2u-2|c|^2,
 t*c=-Tr((A+F)C), t>=0, t^2=1-s-u-||F||_HS^2, t<=1.
The trace identity uses marginal diagonality Tr((A+B)C)=0 and holds
for arbitrary complex C. For E<=K0 u<=1/3, begin with
 w0=K0 u, T0=sqrt(1-s-u-w0),
 delta0=sqrt(eta)+sqrt(w0)+1-T0.
Use exactly three finite updates
 w_{j+1}=min(w_j,(K0-2+2 delta_j^2)u),
 T_{j+1}=sqrt(1-s-u-w_{j+1}),
 delta_{j+1}=min(delta_j,(sqrt(eta)+sqrt(w_{j+1}))/T_{j+1}).
Every T is required positive. Induction from the projection identity and
HS Cauchy--Schwarz proves ||F||^2<=w_j and |c|<=delta_j sqrt(u).
There is no infinite iteration, fixed-point or attainability assumption.
The antecedent used this bound only in its signed cold estimates. The
new step is to use it also in the warm directed spectral gain below.

4. New orthogonal-crossing estimate.

For any orthogonal projection W on the underlying Hilbert space, define
 O_W X=W X(I-W)+(I-W)X W.
This is an orthogonal projection on complex Hilbert--Schmidt matrices.
If ||P-Q||_op<=epsilon, then ||O_P-O_Q||_{HS->HS}<=2epsilon:
write O_W X=[X-(2W-I)X(2W-I)]/2, expand the difference and use unitary
invariance of HS norm. Put h0=2epsilon<1. For X=O_Q D and
Y=(I-O_Q)D, orthogonality gives
 ||O_P X||^2=||X||^2-||(I-O_P)X||^2 >=(1-h0^2)||X||^2,
 ||O_P Y||<=h0||Y||.
The triangle inequality proves, for every complex matrix D,
 ||O_P D|| >=sqrt(1-4epsilon^2)||O_Q D||
               -2epsilon||(I-O_Q)D||.                    (A)

Here Q projects on the dominant cold coordinate and P on the two largest
S eigenvalues. Take w=w3, T=T3, delta=delta3 and set
 beta=T/3-sqrt(w), a0=sqrt(eta),
 epsilon=min(sqrt(u)/(beta-a0),sqrt(s)/beta).
If beta>a0, the inherited Sylvester/min--max argument gives
 ||P-Q||<=epsilon. Only a positive high/low gap is inverted.
Repeated high eigenvalues and zero low eigenvalues are allowed.

The diagonal blocks of D_w are D(A) and D(B), where
 D(H)=sqrt8 H e-eH, and D(B)=D(F) since D(L)=0.
For a Hermitian H=[[a,z],[conj(z),b]], direct multiplication gives
 ||D(H)||^2=9|z|^2+(sqrt8 a-b)^2.
Thus ||D(F)||^2<=9||F||^2. Since A is PSD, a,b>=0, also
 ||D(A)||^2<=8||A||^2: the difference equals
 7b^2+7|z|^2+2sqrt8 ab>=0.
Consequently
 ||(I-O_Q)D_w||^2<=8eta+9w.                              (B)
The unchanged exact off-diagonal identity is
 ||O_Q D_w||^2=9u+9(|C00|^2+|C11|^2)-18|c|^2
               >=(9-18delta^2)u.                        (C)
Combining (A)--(C) gives
 ||O_P D_w||>=omega_orth sqrt(u),
 omega_orth=sqrt(1-4epsilon^2)sqrt(9-18delta^2)
              -2epsilon sqrt((8eta+9w)/u).               (D)
All radicals are checked on the entire tile. This improves the old
projection loss, whose linear epsilon term multiplied the whole D_w.
It now multiplies only its controlled diagonal part.

The old total-norm estimate remains simultaneously valid with the
refined delta and epsilon:
 omega_total=sqrt(9-18delta^2)-2epsilon sqrt((9/2)K0).
Use any positive certified lower bound for
 omega=max(omega_total,omega_orth); failure of a domain test contributes
no new gain. This is a maximum of valid bounds on the same actual norm.

5. New all-energy warm relative gain.

For any fixed rational K0>=2 with K0 u<=1/3 and all the checked domains
above, let
 z=sqrt2 (sqrt(eta)/beta)^(1/3)<1,
 f(z)=(1-z)^2(1+4z+z^2)/[9(1+z+z^2)^2],
 g(K0)=min(K0-2,f(z)omega^2/4).
Then, at EVERY warm energy,
 E>=(2+g(K0))u.                                          (E)
If E>K0 u this follows from g<=K0-2. Otherwise the previous sections
apply. In the directed spectral expansion of Lemma 69.2 the universal
ratio is 8/9; every P-crossing cell has additional ratio at least f(z).
The exact polynomial identity behind that ratio is
 9(a+b)^2(a^2+b^2)-8(a^2+ab+b^2)^2
  =(a-b)^2(a^2+4ab+b^2).
Since f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3<=0 for 0<=z<=1, both directed
crossing ratios have the stated bound. Summing yields
 E>=(2/9)||D_w||^2+(f(z)/4)||O_P D_w||^2
   >=2u+(f(z)omega^2/4)u.
This proves (E), including singular states by continuity of the positive
powers (or direct zero-cell interpretation). No low eigenvalue is inverted.

For a finite list of K0 the maximum of the certified g(K0) and the
inherited variable gain and applicable 49/2304 gain is again valid at
every energy. This does not add gains or assume simultaneous scalar
minimizers. All final constants are rounded down to multiples of 10^-6.

6. Signed cold/recovery combination and exhaustive certificate.

The replay is self-contained standard-library Python 3.12. It retains
verbatim all fourteen arithmetic/warm/recovery primitives, the embedded
cold interval arithmetic, variable_warm_gain, cap_derivative,
entropy_warm_lower, energy_cover, and the older cold formula. Their AST
hashes are checked. The antecedent's coupled_thermal_residual and refined
cold_formula are unchanged; new warm gain logic is inserted in tile_cover.
No subtraction or duplication of recovery or gain is introduced.

The inherited marginal identity is delta_16(sigma)=C(s,q)+alpha h(s),
where x=s^(1/3), y=(1-s)^(1/3), xi=(q-s)/(1-2s),
 M1=(x^2+(y^2-x^2)xi)(y-(y-x)xi),
 M2=(x+(y-x)xi)(y^2-(y^2-x^2)xi),
 c0=1-(alpha/gamma)log(4097/4096), lambda=1056/273,
 C=gamma[c0-lambda q+256(q-M1)+16(q-M2)].
Consequently, for the same physical state,
 Delta>=C+theta E+alpha[h(s)-H_s(u)+R(s,v)].                (F)

The signed cold graph estimate of Theorem 65.1 remains available with
w3 in place of its residual upper bound. Specifically use
 beta=sqrt(1-s-u-w3)/3-sqrt(w3),
 tau=(1+sqrt8)/3+sqrt(2-((1+sqrt8)/3)^2)sqrt(w3)
in its beta,tau,d expressions, exactly as in the antecedent proof
Sections 3--4 and the unchanged cold_formula here. For each ratio bin
E/u in [ka,kb], w3 uses K0=kb, whereas the positive warm contribution
is theta*ka*u, still the TOTAL energy lower bound. This gives
 Delta>=gamma[Bbase-O(w3)-Tc(w3)]
           +theta ka u+alpha[h(s)-H_s(u)+R(s,v)],           (G)
 Bbase=c0-lambda q+272[s(1-2q)/(1-2s)+xi^2].
The O,Tc functions are the displayed phase-sensitive directed formulas
in the antecedent proof and the verbatim cold_formula in this replay.
They retain the signed Z, different weights 256 and 16, low spectral
mass <=eta, and an inverse only of a checked positive high block.
They do not use E<=w3. The new warm bound and (G) hold simultaneously
for the original state, regardless of whether any scalar extremizer
is physically attainable.

For 0<=s<=23/1000 the s forest first tries the inherited entropy-dual
bound, uniform in v. Otherwise it covers all v in [0,1], with closed
rectangles and inherited entropy tangents and whole-rectangle recovery
bounds. The new energy lower endpoint is 2+g, where g is the maximum
certified gain over caps 41/20,21/10,11/5 and the applicable inherited
bounds. Each cap uses three residual updates. Every scalar admission
uses exact integers/rationals. The algorithm uses (F) or (G) over
closed energy bins from 2+g to 4 and uses (F) for the whole unbounded
tail E>=4u. It accepts a v tile only after every energy bin and the tail
pass, and an s strip only after its full v cover passes. Old fixed
1/50 gain is first removed from the inherited primitive before the
full new energy endpoint is used. Gains are never added together.

For (F), cold_cell verifies its monotonicity on the entire q slab.
For (G), the exact derivative of the same explicit floor, including
capped directed norms, is enclosed throughout q in [3/50,629/10000].
w3, g, and the energy endpoints do not depend on q. Every used cold
bin has strictly positive certified q derivative, justifying evaluation
at q=3/50. At a cap crossing the derivative interval contains both the
uncapped derivative and zero. The functions are locally Lipschitz on
the checked compact domains, so the a.e. derivative proves monotonicity
on the whole closed interval. Domain/derivative failures cannot admit
a cold bin: they use another valid bound or trigger subdivision.

The only inherited all-energy sectors used are
 s in [1/1250,3/2500], v in [19/20,1], q in [1/25,17/250],
      Delta>1/50000;
 s in [3/2500,1/500], v in [49/50,1], q in [1/25,17/250],
      Delta>1/100000.
They contain the WHOLE new q slab. Sector B requires q>=8/125 and is
excluded. The old sector certificates themselves are not rerun.

All accepted energy bins have exact adjacency from 2+g to 4; all v
partitions have exact adjacency from 0 to 1 and width 1; the s forest
has exact adjacency from 0 to 23/1000, with its binary-tree node count.
Exact method areas sum to 23/1000. These checks supplement the interval
inequalities; area equality alone is not a coverage argument. All used
floors strictly exceed 11/100000000>1/10000000.

For E>1/3 and s<=23/1000, inherited nonnegative remainders and K<=h(s)
give Delta>theta/3-alpha h(s). The exact log brackets verify
 theta/3-AU*(23/1000)[1+U(1000/23)]>11/100000000.
For s>=23/1000, inherited Theorem 45.2 (4071-cell result, not rerun)
applies since root odds are 2,16 and q<=1/5, giving
 Delta>gamma*256/1000=72/512125>11/100000000.
At s=0 positivity forces support in warm tensor supp(sigma), so u=K=0;
the raw first strip includes this endpoint without dividing by s.
At s>0,u=0, (F) is nondecreasing in E, and the energy-ratio division is
unnecessary. The refined branches are used only with positive u and
checked domains. These cases exhaust all complex PSD ranks, including
singular states and repeated spectral values, at arbitrary warm budget.

7. Uniform exact improvement witness.

On the entire closed rectangle
 s in [14999/10000000,15001/10000000],
 v in [8999/10000,9001/10000],
with the single comparison cap K0=21/10, the exact outward replay proves
 original scalar gain expression <17/500=.034,
 residual-only scalar gain expression >21/500=.042,
 orthogonal-crossing scalar gain expression >11/200=.055.
It also proves new minus original >21/1000=.021 throughout the rectangle.
The full interval endpoints and intermediate cap records are in the
new_relative_gain_audit receipt field. The implemented whole-tile rounded
gain is 55047/1000000>11/200, proving for every physical state in that
rectangle and every warm budget
 E >= (411/200)u.
These are comparisons of sufficient expressions for the SAME physical
norm and energy. No negative physical state, state attainment of any
bin, or equality of a sufficient floor and the true deficit is claimed.

8. Arithmetic, source attribution, and limits.

The exact interval denominator for the cold and new gain calculations
is 10^24. Products, reciprocals, min and max enclose whole intervals.
Square/cube roots use integer comparisons. Logarithms use range-reduced
positive arctanh series of 24 terms with explicit tails; inherited
warm/recovery Fractions use 16-term log bounds and checked 10^-12 roots.
Products by alpha choose brackets according to the sign. No floating
point number participates in a mathematical admission decision.
Elapsed time and memory are observational only. The hard per-process
CPU limit is 240 seconds; structural budgets bound tested s/v cells
at 12000/250000, and s/v/energy bisection depths at 26/11/11.
An exhausted budget aborts rather than emitting PASS.

The replay reads only itself. Source-read and antecedent hash records
are embedded provenance from the actual read-only checks, not runtime
reopening of those sources. The old sector certificates, large-s result,
one-qubit inequality, entropy/recovery theorems and Wu normalization
remain explicitly inherited inputs. This is an analytic matrix proof
plus exact rational continuum certificate, conditional on those inputs.
It is neither Lean/kernel verification nor official acceptance. The new
continuation has no separate independent reviewer; the earlier PASS is
only the antecedent's supplied independent audit.

The original source attribution remains Jinsong Wu, Sharp Logarithmic
Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups,
arXiv:2610.33686v1, equations (3.54)--(3.55). The cubic exponent is 3,
cap beta=12 log 2, and Gibbs odds are 8 and 4096. For nonzero PSD X,
Y=D^(1/6) X D^(1/6), T=Tr Y^3>0, rho=Y^3/T, the inherited normalization
identifies the original homogeneous deficit exactly with T Delta(rho).
Thus a certified full-fiber margin gives the corresponding margin times
T at these powered-density occupations. This does not prove arbitrary
finite signed-spin LSI or the whole hypercontractivity conjecture. The
known Gibbs equality at q=1/4097 is outside the certified slab.

9. Final mathematical verdict, exact execution and cleanup.

VERDICT: PROVED, relative to the explicitly inherited physical theorems.
For EVERY complex trace-one PSD physical signed two-mode CAR density,

  3/50 <= q <= 629/10000  =>  Delta(rho)>1/10000000.

Combined with the supplied antecedent and its preceding results, the
same margin holds on the closed interval [3/50,271/4000]. The lower
endpoint decreases from 629/10000 by 29/10000=.0029. The new slab is a
continuum result with arbitrary warm energy, all phases, multiplicities
and ranks 1--4. It is not a numerical sample claim.

Final exact command (one process):
 python3.12 -B -u replay.py --progress > receipt.json.tmp 2> replay-progress.txt
The final process exited 0 and receipt status is PASS, under Python 3.12.13.
After checking the source SHA and all result fields, receipt.json.tmp was
renamed to receipt.json. The optional --progress affects only stderr;
 python3.12 -B replay.py > receipt.json
reproduces the same mathematical receipt fields. CPU and memory fields
may differ; no such field enters a mathematical admission decision.

Final counts:
 accepted/tested s strips: 2200/4393, maximum s depth 14;
 accepted/tested v tiles: 27772/35744, maximum v depth 5;
 discarded tentative partial v covers: 0;
 accepted finite energy bins: 35300, signed cold/recovery bins: 16753;
 maximum energy depth: 11.
By method: tilted_dual 504, variable_warm 11483, joint_energy 13865,
 cold_original_1 1024, cold_original_2 896.
Exact sv method areas, in the same order:
 342501/16384000, 13867169/8192000000, 3003419/8192000000,
 1/50000, 1/62500.
They sum to 23/1000. The whole-slab sqv volume is 667/10000000.

The least accepted exact tile lower bound (NOT the physical infimum) is
 111672020318141217/10^24 >11/100000000>1/10000000,
on s in [571/640000,1143/1280000], v in [7/10,4/5], using joint_energy
with gain 22653/500000 and 82 energy bins. The least used refined cold
q-derivative lower enclosure is
 5111134231102457320529/10^24>0.
The certified gain range on tiles that record an energy gain is
 [0,63501/500000]. No gain is imposed on tiles where it is unneeded.

The accepted partition SHA-256 is
 192eaf99b48694be8b4a06401bc6217281bd3011a98ae7d94f2a61ce29ee3fc3.
The final standalone replay SHA-256 is
 e7a2f43e4db2174578aaaf00f9e4577a330d1e45bee910fb6cce3e7bc83f2685.
Observed final elapsed time was 155.12396912497934 seconds; peak resident
set size was 49987584 bytes on Darwin. The hard CPU limit was 240 seconds.
No claim of an independent audit of this continuation is made.

The supplied independent antecedent receipt was compared directly with
its original: every non-observational field agrees. Direct AST comparison
with the actual antecedent additionally checked 21 unchanged functions,
including coupled_thermal_residual, cold_formula, energy_cover and all
fourteen pinned primitives; this is stronger than self-hash checks alone.
Antecedent proof/replay/receipt/audit hashes were checked before work and
after final execution and are unchanged. Source checks and mathematical
counts were checked without rerunning the complete final cover a second
time. An earlier residual-only candidate also passed the same whole slab;
its redundant receipt/progress were removed after the stronger final PASS.

Cleanup: only proof.txt, replay.py and receipt.json are retained as new
mathematical deliverables in this dedicated persistent directory. Trial
receipts and progress files were removed after verification. The supplied
brief.txt and flight.json are untouched. No worktree, download, build
cache, bytecode cache, Lean process, Git write, network operation, publish
action or external service mutation was created. The runner envelope and
completion sentinel are separately written only at their explicitly
requested attempt paths, using temporary files and atomic renames.
```
<!-- END EXACT PROOF 71 -->

### 71.7. Complete runnable exact replay

Save the entire Python block below, without the Markdown fences, as `replay.py` in any writable directory. Use standard-library Python 3.12 or later on a platform providing `resource`; do not disable assertions. Run:

```sh
python3.12 -B replay.py > receipt.json
```

The optional `--progress` writes progress only to stderr. The program uses one process, reads only its own extracted source through `__file__`, and makes no network calls, subprocesses, or file writes; the shell redirection creates the receipt. Its hard CPU limit is 240 seconds and its structural budgets abort on exhaustion. No ancestor file or local source checkout is reopened. The absolute and relative paths inside `SOURCE_AUDIT` and `ANTECEDENT_ARTIFACT_AUDIT` are inert historical provenance strings. Preserve them with the rest of the source to retain its exact hash.

The exact executable is 55,008 bytes, 1,330 lines, SHA-256 `e7a2f43e4db2174578aaaf00f9e4577a330d1e45bee910fb6cce3e7bc83f2685`. It includes the embedded cold interval code, all inherited primitives, the finite residual updates, both new gain formulas, witness checks, source/AST checks, partition checks, literal signed CAR checks, and complementary regimes. Cold/gain intervals use denominator $10^{24}$; inherited roots use checked $10^{-12}$ brackets. Logarithms use 24-term or inherited 16-term range-reduced positive arctanh series with explicit tails. Admission decisions use integers and Fractions throughout.

<!-- BEGIN EXACT REPLAY 71 -->
```python
"""Exact residual-coupled full fibers for physical signed CAR, q>=.0600, with residual and orthogonal-crossing warm gains.

Pinned variable warm gain, recovery primitives and cold interval arithmetic.
New residual-assisted and orthogonal-crossing warm gains; inherited cold bins.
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
Q0,Q1=Q(3,50),Q(629,10000)
SC = Q(23, 1000)
S_GAIN, V_GAIN = Q(1,500), Q(19,20)
S_WIDTH = SC / 2**14
S_CUTS = [Q(0), Q(1,2000), Q(1,1250), Q(3,2500), Q(3,2000), Q(1,625), S_GAIN, SC]
TARGET = Q(1, 10_000_000)
FLOOR = Q(11, 100_000_000)
THETA, GAMMA = Q(71, 156), Q(9, 4*4097)
WARM_GAIN = Q(49,2304)  # Proved in warm sibling, proof.txt (9), before rounding.
EXTRA_GAIN = WARM_GAIN-Q(1,50)
LAMBDA = Q(1056, 273)
CEXP = Q(27254048792, 10**12)
TILT = Q(26, 25)
SCALE = 10**12
V_CUTS=[Q(0),Q(4,5),Q(17,20),Q(22,25),Q(9,10),Q(23,25),Q(47,50),Q(19,20),Q(49,50),Q(1)]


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



def floor24(value):
    return Q(value.numerator*10**24//value.denominator,10**24)

def ceil24(value):
    return -floor24(-value)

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

INHERITED_FUNCTION_AST_SHA256 = {'sqrt_up': 'ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d', 'hellinger_tile': '211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313', 'log_series': '4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959', 'logs': '4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96', 'cube_up': '9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682', 'entropy_lower': 'aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2', 'entropy_upper': 'ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04', 'alpha_lower_times': '3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4', 'alpha_upper_times': 'e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab', 'cold_cell': '94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148', 'dual_correction_lower': '69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec', 'kl_tile': 'f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996', 'recovery_correction_lower': '634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4', 'algebra_audit': '9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52'}

COLD_PREFIX_AST_SHA256 = '20ca9c3beb3322c15e5c169c418e28f1a45359c4e4cc009472869f172750de2d'

_cold_namespace={'__name__':'embedded_cold_replay'}
exec(compile(COLD_SOURCE,'<pinned cold exact replay>','exec'),_cold_namespace)
from types import SimpleNamespace
COLD=SimpleNamespace(**_cold_namespace)
I=COLD.I


def variable_warm_gain(a,b,l,r):
    """Proved finite coefficient g with E >= (2+g)u on a whole tile.

    The small-energy branch is E<=21u/10; its complementary branch
    gives g=1/10. The directed cubic spectral-ratio gap decreases in z.
    No sample or floating value enters the coefficient.
    """
    assert 0<a<=b<=SC and 0<=l<=r<=1
    fixed=WARM_GAIN if b<=S_GAIN and l>=V_GAIN else Q(0)
    if b>Q(1,500) or l<Q(4,5):
        return fixed
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    cap=I(Q(21,10))*u
    assert 3*cap.hi<COLD.SCALE
    amin=eta.sqrt()
    tmin=(1-s-u-cap).sqrt()
    beta=tmin/3-cap.sqrt()
    if beta.lo<=amin.hi:
        return fixed
    eps=(u.sqrt()/(beta-amin)).cap(s.sqrt()/beta)
    if eps.hi>=COLD.SCALE:
        return fixed
    delta=amin+cap.sqrt()+1-tmin
    offsq=9-18*delta**2
    if offsq.lo<=0:
        return fixed
    off=offsq.sqrt()-2*eps*I(Q(189,20)).sqrt()
    z=I(2).sqrt()*(amin/beta).cbrt()
    if off.lo<=0 or z.hi>=COLD.SCALE:
        return fixed
    # f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3 <= 0 on [0,1].
    zu=I(Q(z.hi,COLD.SCALE))
    gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
    gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
    # Round down to keep all subsequent energy endpoints small rationals.
    rounded=Q(gain.lo*10**6//COLD.SCALE,10**6)
    return max(fixed,min(Q(1,10),rounded))



def coupled_thermal_residual(s,v,k,rounds=3):
    """Upper bound for the dominant-block thermal residual, at E<=k*u.

    The exact projection identity gives F^2 <= (k-2+2*delta^2)*u.
    Each finite update uses only a previously proved trace bound delta.
    The returned intervals enclose the pointwise bound functions.
    """
    assert k>=2 and rounds>=0
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    fbar=I(k)*u
    assert 3*fbar.hi<=COLD.SCALE
    tmin=(1-s-u-fbar).sqrt()
    assert tmin.lo>0
    delta=eta.sqrt()+fbar.sqrt()+1-tmin
    for _ in range(rounds):
        fbar=fbar.cap((I(k-2)+2*delta**2)*u)
        tmin=(1-s-u-fbar).sqrt()
        assert tmin.lo>0
        delta=delta.cap((eta.sqrt()+fbar.sqrt())/tmin)
    return fbar,tmin,delta

def residual_warm_gain(a,b,l,r,details=False):
    """All-energy gain from a finite residual upper bound in a low-energy branch.

    Every candidate cap K is considered independently: E>K*u implies
    gain K-2; E<=K*u supplies coupled_thermal_residual, a sharper high
    eigenvalue floor, and a smaller trace obstruction. Orthogonal HS splitting further reduces
    the crossing loss, using only the diagonal residual. The proof of the
    directed relative gain is otherwise exactly Lemma 69.2.
    """
    inherited=variable_warm_gain(a,b,l,r)
    best=inherited
    records=[]
    if a<=0 or l<=0:
        return (best,records) if details else best
    s,v=I(a,b),I(l,r)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    amin=eta.sqrt()
    for cap in (Q(41,20),Q(21,10),Q(11,5)):
        try:
            w,t,delta=coupled_thermal_residual(s,v,cap)
            beta=t/3-w.sqrt()
            assert beta.lo>amin.hi
            eps=(u.sqrt()/(beta-amin)).cap(s.sqrt()/beta)
            assert eps.hi<COLD.SCALE
            offsq=9-18*delta**2
            assert offsq.lo>0
            total_off=offsq.sqrt()-2*eps*(I(Q(9,2)*cap)).sqrt()
            orth_off=None
            if 2*eps.hi<COLD.SCALE:
                orth_off=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*((8*eta+9*w)/u).sqrt()
            offlower=total_off.lo if orth_off is None else max(total_off.lo,orth_off.lo)
            off=I(Q(offlower,COLD.SCALE))
            z=I(2).sqrt()*(amin/beta).cbrt()
            assert off.lo>0 and z.hi<COLD.SCALE
            zu=I(Q(z.hi,COLD.SCALE))
            gap=(1-zu)**2*(1+4*zu+zu**2)/(9*(1+zu+zu**2)**2)
            gain=gap*I(Q(off.lo,COLD.SCALE))**2/4
            rounded=Q(gain.lo*10**6//COLD.SCALE,10**6)
            accepted=max(Q(0),min(cap-2,rounded))
            best=max(best,accepted)
            records.append(dict(cap=str(cap),gain=str(accepted),
                residual_ratio=(w/u).show(),trace_ratio=delta.show(),
                beta=beta.show(),epsilon=eps.show(),z=z.show(),
                crossing_norm_lower=off.show(),total_crossing_enclosure=total_off.show(),
                orthogonal_crossing_enclosure=None if orth_off is None else orth_off.show(),
                gap=gap.show()))
        except (AssertionError,ZeroDivisionError):
            records.append(dict(cap=str(cap),gain='0',domain_certified=False))
    return (best,records) if details else best


def cap_derivative(value,derivative):
    """Interval for the a.e. derivative of min(1,value)."""
    if value.hi<=COLD.SCALE:
        return derivative
    if value.lo>=COLD.SCALE:
        return I(0)
    return I(min(0,derivative.lo),max(0,derivative.hi),raw=True)


def cold_formula(sa,sb,va,vb,qa,qb,ka,kb,derivative=False):
    """Residual-refined physical signed deficit floor, plus q derivative.

    The q derivative is that of the same explicit sufficient expression,
    with the coupled thermal residual from E<=kb*u; theta*ka*u stays total energy. It proves continuum
    monotonicity when used over [Q0,Q1]; no derivative of rho is taken.
    """
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    ebar,tmin,_=coupled_thermal_residual(s,v,kb)
    beta=tmin/3-ebar.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert eps.hi<COLD.SCALE
    g=eps/(1-eps**2).sqrt()
    m=beta**2-eta
    assert m.lo>0
    kap=(1-s-m)/m
    assert kap.lo>=COLD.SCALE
    assert (1-s-eta-2*m).lo>0
    rootk=kap.sqrt()
    tau0=(1+I(8).sqrt())/3
    tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()
    zz=tau*(ebar/2).sqrt()+s/2
    d=2*zz*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<COLD.SCALE//2
    aa=(xi*(1-xi)).sqrt()
    bb,cc=1-xi,xi
    f1=bb+cc*rootk+aa*g
    f2=bb*rootk+cc+aa*g
    over=272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2)
    bd=bb+2*aa*eps+cc*eps**2
    cd=cc+2*aa*eps+bb*eps**2
    ld=aa*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt()
    cb,ccross=256*er**2+16*er,256*er+16*er**2
    cross=cb*B**2+ccross*C**2+272*eta*L**2
    base=COLD.CC-COLD.LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    if not derivative:
        H=s*COLD.entropy((1-s)*v)+(1-s)*COLD.entropy(s*v)
        return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)
    dx=1/(1-2*s)
    da=dx*(1-2*xi)/(2*aa)
    df1=-dx+dx*rootk+da*g
    df2=-dx*rootk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*bb)+80*aa*dx)+s*(352*f1*df1+192*f2*df2+(1088*rootk-544)*aa*da)
    dB=cap_derivative(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_derivative(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_derivative(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*ccross*C*dC+544*eta*L*dL
    dbase=-COLD.LAM+544*(xi-s)/(1-2*s)
    return COLD.GAMMA*(dbase-dover-dcross)


def predecessor_cold_formula(sa,sb,va,vb,qa,qb,ka,kb,derivative=False):
    """Theorem 65.1's actual signed deficit floor, plus q derivative.

    The q derivative is that of the same explicit sufficient expression,
    with Ebar=kb*u and the energy cost theta*ka*u. It proves continuum
    monotonicity when used over [Q0,Q1]; no derivative of rho is taken.
    """
    s,v,q=I(sa,sb),I(va,vb),I(qa,qb)
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    ebar=I(kb)*u
    beta=(1-s-u-ebar).sqrt()/3-ebar.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert eps.hi<COLD.SCALE
    g=eps/(1-eps**2).sqrt()
    m=beta**2-eta
    assert m.lo>0
    kap=(1-s-m)/m
    assert kap.lo>=COLD.SCALE
    assert (1-s-eta-2*m).lo>0
    rootk=kap.sqrt()
    tau0=(1+I(8).sqrt())/3
    tau=tau0+(2-tau0**2).sqrt()*ebar.sqrt()
    zz=tau*(ebar/2).sqrt()+s/2
    d=2*zz*(1/m+1/(1-s-eta-m)).sqrt()
    xi=(q-s)/(1-2*s)
    assert 0<xi.lo<=xi.hi<COLD.SCALE//2
    aa=(xi*(1-xi)).sqrt()
    bb,cc=1-xi,xi
    f1=bb+cc*rootk+aa*g
    f2=bb*rootk+cc+aa*g
    over=272*aa*eta+2*aa*(176*cc+96*bb)*d*s.sqrt()+s*(176*f1**2+96*f2**2+544*aa**2*rootk-272*aa**2)
    bd=bb+2*aa*eps+cc*eps**2
    cd=cc+2*aa*eps+bb*eps**2
    ld=aa*(1+eps**2)+eps
    B,C,L=bd.cap(1),cd.cap(1),ld.cap(1)
    er=eta.cbrt()
    cb,ccross=256*er**2+16*er,256*er+16*er**2
    cross=cb*B**2+ccross*C**2+272*eta*L**2
    base=COLD.CC-COLD.LAM*q+272*(s*(1-2*q)/(1-2*s)+xi**2)
    if not derivative:
        H=s*COLD.entropy((1-s)*v)+(1-s)*COLD.entropy(s*v)
        return COLD.GAMMA*(base-over-cross)+COLD.THETA*I(ka)*u+COLD.ALPHA*(COLD.entropy(s)-H)
    dx=1/(1-2*s)
    da=dx*(1-2*xi)/(2*aa)
    df1=-dx+dx*rootk+da*g
    df2=-dx*rootk+dx+da*g
    dover=272*da*eta+2*d*s.sqrt()*(da*(176*cc+96*bb)+80*aa*dx)+s*(352*f1*df1+192*f2*df2+(1088*rootk-544)*aa*da)
    dB=cap_derivative(bd,-dx+2*da*eps+dx*eps**2)
    dC=cap_derivative(cd,dx+2*da*eps-dx*eps**2)
    dL=cap_derivative(ld,da*(1+eps**2))
    dcross=2*cb*B*dB+2*ccross*C*dC+544*eta*L*dL
    dbase=-COLD.LAM+544*(xi-s)/(1-2*s)
    return COLD.GAMMA*(dbase-dover-dcross)


SECTORS=[
 ('cold_original_1',Q(1,1250),Q(3,2500),Q(19,20),Q(1),Q(1,25),Q(17,250),Q(1,50000)),
 ('cold_original_2',Q(3,2500),Q(1,500),Q(49,50),Q(1),Q(1,25),Q(17,250),Q(1,100000)),
 ('cold_extra_B',Q(1,1250),Q(3,2000),Q(47,50),Q(1),Q(8,125),Q(17,250),Q(1,100000)),
]


def sector(a,b,l,r):
    for name,sa,sb,vl,vr,ql,qr,margin in SECTORS:
        if sa<=a<b<=sb and vl<=l<r<=vr and ql<=Q0<=Q1<=qr:
            return name,margin
    return None


def entropy_warm_lower(a,b,l,r):
    value,recovery=recovery_correction_lower(a,b,l,r)
    # Remove the inherited primitive's fixed gain; all energy is accounted
    # by ka in the calling code, using the newly proved variable floor.
    if b<=S_GAIN and l>=V_GAIN:
        value-=THETA*a*(1-a)*l/50
    return value,recovery


def energy_cover(a,b,l,r,cold,correction,recovery,gain):
    """Exact closed energy-ratio cover with an unbounded warm tail."""
    ulow=a*(1-a)*l
    start=2+gain
    baseline=cold+correction
    def warm(k):
        return baseline+THETA*(k-2)*ulow
    if warm(start)>FLOOR:
        return floor24(warm(start)),dict(method='variable_warm',gain=str(gain))
    if warm(Q(4))<=FLOOR:
        return None
    todo=[(start,Q(4),0)]
    accepted=[]
    minimum=None
    md=None
    while todo:
        ka,kb,depth=todo.pop()
        value=warm(ka)
        method='warm_energy'
        deriv=None
        if value<=FLOOR:
            try:
                # All q dependence of the cold expression is monotone,
                # proved with the exact derivative on this whole q slab.
                deriv=cold_formula(a,b,l,r,Q0,Q1,ka,kb,True)
                if deriv.lo>0:
                    bound=cold_formula(a,b,l,r,Q0,Q0,ka,kb)
                    cv=Q(bound.lo,COLD.SCALE)+recovery
                    if cv>value:
                        value=cv
                        method='joint_cold_recovery'
            except (AssertionError,ZeroDivisionError):
                pass
        if value>FLOOR:
            value=floor24(value)
            if value<=FLOOR:
                return None
            accepted.append((ka,kb,value,method,depth))
            minimum=value if minimum is None else min(minimum,value)
            if method=='joint_cold_recovery':
                dl=Q(deriv.lo,COLD.SCALE)
                md=dl if md is None else min(md,dl)
        elif depth<11:
            m=(ka+kb)/2
            todo.extend([(m,kb,depth+1),(ka,m,depth+1)])
        else:
            return None
    accepted.sort()
    end=start
    for ka,kb,value,method,depth in accepted:
        assert ka==end and value>FLOOR
        end=kb
    assert end==4
    minimum=min(minimum,floor24(warm(Q(4))))
    return minimum,dict(method='joint_energy',gain=str(gain),energy_cells=len(accepted),
                        max_energy_depth=max(t[4] for t in accepted),
                        cold_energy_cells=sum(t[3]=='joint_cold_recovery' for t in accepted),
                        q_derivative_lower=str(md),
                        energy_partition_sha256=hashlib.sha256(repr(accepted).encode()).hexdigest())


def tile_cover(a,b,cold,raw):
    todo=[(l,r,0) for l,r in zip(V_CUTS,V_CUTS[1:])]
    todo.sort(key=lambda x:-abs((x[0]+x[1])/2-Q(179,200)))
    accepted=[]
    tested=0
    while todo:
        l,r,depth=todo.pop()
        tested+=1
        sec=sector(a,b,l,r)
        if sec:
            name,value=sec
            details=dict(method=name)
        elif raw>FLOOR:
            value,details=raw,dict(method='tilted_dual')
        else:
            correction,recovery=entropy_warm_lower(a,b,l,r)
            gain=residual_warm_gain(a,b,l,r)
            result=energy_cover(a,b,l,r,cold,correction,recovery,gain)
            value,details=(Q(-1),{}) if result is None else result
        value=floor24(value)
        if value>FLOOR:
            accepted.append((l,r,value,depth,details))
        elif depth<11:
            mid=(l+r)/2
            todo.extend([(mid,r,depth+1),(l,mid,depth+1)])
        else:
            return None,tested
    accepted.sort()
    end=Q(0)
    for l,r,_,_,_ in accepted:
        assert l==end
        end=r
    assert end==1
    assert sum(r-l for l,r,_,_,_ in accepted)==1
    return accepted,tested


def full_cover():
    roots=list(zip(S_CUTS,S_CUTS[1:]))
    stack=[(a,b,0) for a,b in reversed(roots)]
    endpoint=Q(0)
    tested=leaves=vtested=maxsd=maxvd=failed=0
    counts={};areas={};minima={};gain_range=[]
    energy_cells=cold_energy_cells=max_energy_depth=0
    mind=None
    minimum=None
    digest=hashlib.sha256()
    while stack:
        a,b,depth=stack.pop()
        tested+=1
        assert tested<=12000, 'bounded s-cell budget exhausted'
        cold,derivative=cold_cell(a,b)
        raw=cold+dual_correction_lower(a)
        cover=None
        if raw>FLOOR or (a>0 and b-a<=S_WIDTH):
            cover,nt=tile_cover(a,b,cold,raw)
            vtested+=nt
            assert vtested<=250000, 'bounded v-cell budget exhausted'
            failed+=cover is None
        if cover is None:
            assert depth<26,('uncovered s strip',str(a),str(b))
            mid=(a+b)/2
            stack.extend([(mid,b,depth+1),(a,mid,depth+1)])
            continue
        assert a==endpoint
        endpoint=b
        leaves+=1
        maxsd=max(maxsd,depth)
        for l,r,value,vd,detail in cover:
            method=detail['method']
            counts[method]=counts.get(method,0)+1
            areas[method]=areas.get(method,Q(0))+(b-a)*(r-l)
            if method not in minima or value<minima[method][0]:
                minima[method]=(value,[str(x) for x in (a,b,l,r)])
            maxvd=max(maxvd,vd)
            if minimum is None or value<minimum[0]:
                minimum=(value,[str(x) for x in (a,b,l,r)],detail)
            if 'gain' in detail:
                gain_range.append(Q(detail['gain']))
            if method=='joint_energy':
                energy_cells+=detail['energy_cells']
                cold_energy_cells+=detail['cold_energy_cells']
                max_energy_depth=max(max_energy_depth,detail['max_energy_depth'])
                if detail['q_derivative_lower']!='None':
                    dl=Q(detail['q_derivative_lower'])
                    mind=dl if mind is None else min(mind,dl)
            digest.update(json.dumps([*[str(x) for x in (a,b,l,r,value)],detail],sort_keys=True).encode()+b'\n')
        if ARGS.progress and leaves%100==0:
            print('accepted s',leaves,'endpoint',str(endpoint),'v tiles',sum(counts.values()),file=sys.stderr,flush=True)
    assert endpoint==SC
    assert tested==2*leaves-len(roots)
    assert sum(areas.values(),Q(0))==SC
    assert areas['cold_original_1']==Q(1,50000)
    assert areas['cold_original_2']==Q(1,62500)
    assert areas.get('cold_extra_B',Q(0))==0
    value,cell,detail=minimum
    assert value>FLOOR>TARGET
    return dict(status='PASS',closed_q_interval=[str(Q0),str(Q1)],
                accepted_s_cells=leaves,tested_s_cells=tested,
                accepted_v_tiles=sum(counts.values()),tested_v_tiles=vtested,
                discarded_partial_v_covers=failed,
                max_s_depth=maxsd,max_v_depth=maxvd,
                accepted_tiles_by_method=counts,
                exact_sv_area_by_method={k:str(v) for k,v in areas.items()},
                exact_total_sv_area=str(SC),exact_total_sqv_volume=str(SC*(Q1-Q0)),
                minimum_lower_exact=str(value),minimum_s_v_cell=cell,minimum_detail=detail,
                minimum_by_method={k:dict(lower_exact=str(v[0]),s_v_cell=v[1]) for k,v in minima.items()},
                gain_range=[str(min(gain_range)),str(max(gain_range))],
                energy_cells=energy_cells,cold_energy_cells=cold_energy_cells,
                max_energy_depth=max_energy_depth,minimum_cold_q_derivative_exact=str(mind),
                partition_sha256=digest.hexdigest())


SOURCE_AUDIT = {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '6c765e0b69787d4144d0c37b71a4c2d802f8f917', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '6c765e0b69787d4144d0c37b71a4c2d802f8f917', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 196420, 'sha256': '8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5', 'working_file_equal_to_pin': True}], 'predecessor_artifacts': {'../next-wu-explicit-cold-warm-deficit-20261204/proof.txt': 'a72a7b448fbb98f1561790345a467e2ba3e9573279014604266cbf11c3a2d341', '../next-wu-explicit-cold-warm-deficit-20261204/replay.py': 'c3a577dd35fb5b4d825036b86a927ca5761cd7af284fb38c8bc32aad9600322e', '../next-wu-explicit-cold-warm-deficit-20261204/receipt.json': 'd8381d931e4784328e83b31800fab71881c7ceac7298d48a66d08bba3f5f32db'}, 'inherited_source_read_audit': {'versioned_read_checks': [{'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '48ffab4addfefa3f160ee6b6b9448a857b72efcd', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md', 'bytes': 304582, 'sha256': '63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing-source-theories', 'pin': '48ffab4addfefa3f160ee6b6b9448a857b72efcd', 'path': 'docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md', 'bytes': 130406, 'sha256': 'cecc4f68ee933eca57a6402a8b881800ca19395c278f99fe287170beb05beccb', 'working_file_equal_to_pin': True}, {'repository': '/Users/macstudio/omega/trureturing', 'pin': '215ec50cd34bbfafe3a88b03651ff473afb5e2ad', 'path': 'D5/S3/Quantum/Semigroups/TwistedTwoModeOUComparison.lean', 'bytes': 6232, 'sha256': 'c4666606e3304a2a1009214ef36ee7ae5efddeae417b92a5e75f954ab7a9422b', 'working_file_equal_to_pin': True}], 'artifact_sha256': {'../next-wu-cold-warm-lower-fibers-20261204/proof.txt': '64bff000199398577ba05d0c587b367fd2f6f673417923d100e5a365502de12f', '../next-wu-cold-warm-lower-fibers-20261204/replay.py': '7c0302f7993127fdbbbc1a40b480a71516bc52129fef705a3ee145a900499e9c', '../next-wu-cold-warm-lower-fibers-20261204/receipt.json': '569e0571ab83de2d5fdf6e4a442993b340cc953ce3e0841e00e00ad66a7b6da4', '../next-wu-cold-warm-combined-fibers-20261204/proof.txt': '6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8', '../next-wu-cold-warm-combined-fibers-20261204/replay.py': '36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356', '../next-wu-cold-warm-combined-fibers-20261204/receipt.json': '2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93', '../next-wu-conditional-power-ancilla-obstruction-20261203/audit/wu-v1-Arakiv2_copy.tex': 'c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c'}, 'paper': {'author': 'Jinsong Wu', 'title': 'Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups', 'version': 'arXiv:2610.33686v1', 'url': 'https://arxiv.org/html/2610.33686v1#S3.E54', 'checked_tex_labels': ['qubit:entropy', 'qubit:energy', 'qubit:main-theorem', 'spin:relations', 'spin:state', 'spin:Sblocks', 'spin:factor', 'con:hyper', 'same:spin-lsi', 'same:alpha'], 'scope': 'Cubic exponent s=3, cap beta=12 log 2, two CAR signs -1, root odds 2 and 16; not the deformation q in the paper title. The finite signed-spin LSI is a sufficient condition for Conjecture 3.14, not the full conjecture.'}}}


ADDITIONAL_UNCHANGED_AST_SHA256 = {'variable_warm_gain': '22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e', 'cap_derivative': '9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe', 'entropy_warm_lower': 'f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da', 'energy_cover': '6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557', 'predecessor_cold_formula': '346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6'}

def provenance_audit():
    import ast
    def digest(node):
        return hashlib.sha256(ast.dump(node,include_attributes=False).encode()).hexdigest()
    own=ast.parse(Path(__file__).read_text())
    actual={node.name:digest(node) for node in own.body
            if isinstance(node,ast.FunctionDef) and node.name in INHERITED_FUNCTION_AST_SHA256}
    assert actual==INHERITED_FUNCTION_AST_SHA256 and len(actual)==14
    assert digest(ast.parse(COLD_SOURCE))==COLD_PREFIX_AST_SHA256
    extra={node.name:digest(node) for node in own.body
        if isinstance(node,ast.FunctionDef) and node.name in ADDITIONAL_UNCHANGED_AST_SHA256}
    assert extra==ADDITIONAL_UNCHANGED_AST_SHA256
    return dict(status='PASS',unchanged_inherited_functions=actual,
                verbatim_cold_prefix_ast_sha256=COLD_PREFIX_AST_SHA256,additional_unchanged_functions=extra)


def analytic_audit():
    # The original entropy-dual hypotheses, unchanged from the predecessor.
    assert CEXP.numerator**765*2**3976>CEXP.denominator**765
    assert 2*THETA/Q(255,1456)==Q(3976,765)
    assert 4095-12*Q(255,1456)/GAMMA==272-LAMBDA
    assert 0<CEXP*TILT<1 and TILT>1
    assert CEXP*TILT+(1-CEXP*TILT)*SC<Q(1,16)
    assert L2>Q(1,2) and FLOOR>TARGET
    assert Q0<Q1<=Q(629,10000)
    def mul(a,b):
        z=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                z[i+j]+=x*y
        return z
    def diff(a):
        return [i*a[i] for i in range(1,len(a))]
    p=mul([1,-2,1],[1,4,1])
    den=[1,1,1]
    lhs=mul(diff(p),den)
    rhs=mul(p,diff(den))
    assert [x-2*y for x,y in zip(lhs,rhs)]==[0,-18,0,18,0,0]
    # This identity proves f'(z)=2z(z-1)(z+1)/(z^2+z+1)^3.
    box=[Q(7,5000),Q(3,2000),Q(22,25),Q(47,50)]
    box_gain=variable_warm_gain(*box)
    assert box_gain==Q(15463,500000)>Q(3,100)
    s,v,q=Q(143,100000),Q(91,100),Q(657,10000)
    oldlo,oldhi=warm_point_enclosures(s,v,q)
    coldold=COLD.cell_bounds(s,s,v,v,q,q,Q(2),Q(17,8))[1]
    gain=variable_warm_gain(s,s,v,v)
    assert gain==Q(36651,1000000)
    newlo,newhi=oldlo+THETA*gain*s*(1-s)*v,oldhi+THETA*gain*s*(1-s)*v
    assert oldhi<-Q(3,10_000_000) and coldold.hi<0
    assert newlo>Q(1,50000)
    return dict(status='PASS',directed_spectral_gap_derivative_identity='PASS',
                entropy_dual_hypotheses='PASS',
                uniform_warm_gain=dict(s=[str(x) for x in box[:2]],v=[str(x) for x in box[2:]],
                    exact_gain=str(box_gain),simple_proved_energy_coefficient='203/100',
                    all_warm_energies=True),
                same_point_improvement=dict(q=str(q),s=str(s),v=str(v),
                    old_warm_enclosure=[str(floor24(oldlo)),str(ceil24(oldhi))],
                    old_16_bin_cold_floor_enclosure=coldold.show(),
                    new_gain=str(gain),
                    new_warm_enclosure=[str(floor24(newlo)),str(ceil24(newhi))],
                    new_strict_floor='1/50000',
                    interpretation='sufficient estimates at the same coordinates, not physical attainment or a negative state'))



def direct_recovery_interval(s,v):
    """Two-sided enclosure of the unchanged complete recovery maximum.

    Used only for the uniform analytic improvement witness, interior to
    the probability domain. The full cover retains the inherited tile
    lower bounds, which also handle all its boundary cases.
    """
    p0,r0=1-(1-s)*v,1-(1-s)*v*(2-v)
    p1,r1=s*v,s*v*(2-v)
    def H(p,r):
        return (p.sqrt()-r.sqrt())**2+((1-p).sqrt()-(1-r).sqrt())**2
    def KL(p,r):
        return p*(p/r).log()+(1-p)*((1-p)/(1-r)).log()
    old=s*(1-s)*v**2*(1-v)**2
    hel=s*H(p0,r0)+(1-s)*H(p1,r1)
    kl=s*KL(p0,r0)+(1-s)*KL(p1,r1)
    return I(max(old.lo,hel.lo,kl.lo),max(old.hi,hel.hi,kl.hi),raw=True)


def coupling_audit():
    Q0,Q1=Q(629,10000),Q(643,10000)
    sa,sb,vl,vr=Q(14999,10**7),Q(15001,10**7),Q(8999,10**4),Q(9001,10**4)
    ka,kb=Q(51,25),Q(41,20)
    s,v=I(sa,sb),I(vl,vr)
    u=s*(1-s)*v
    recovery=COLD.ALPHA*direct_recovery_interval(s,v)
    old=predecessor_cold_formula(sa,sb,vl,vr,Q0,Q0,ka,kb)+recovery
    new=cold_formula(sa,sb,vl,vr,Q0,Q0,ka,kb)+recovery
    residual,tmin,trace=coupled_thermal_residual(s,v,kb)
    residual_ratio=residual/u
    derivative=cold_formula(sa,sb,vl,vr,Q0,Q1,ka,kb,True)
    assert Q(old.hi,COLD.SCALE)<-Q(1,100000)
    assert Q(new.lo,COLD.SCALE)>Q(3,5000)
    assert Q(residual_ratio.hi,COLD.SCALE)<Q(51,1000)
    assert Q(derivative.lo,COLD.SCALE)>Q(1,80)
    # The witness is separated from boundary/domain ambiguity on its
    # entire closed rectangle, not merely evaluated at a midpoint.
    assert sa<sb and vl<vr and ka<kb and Q0<Q1
    return dict(status='PASS',finite_residual_updates=3,
        projection_identity='p=||A_perp||^2+||F||^2+2u-2|Tr(LC)|^2',
        trace_identity='t Tr(LC)=-Tr((A+F)C)',
        witness=dict(s=[str(sa),str(sb)],v=[str(vl),str(vr)],
            q=str(Q0),energy_ratio=[str(ka),str(kb)],
            old_joint_enclosure=old.show(),new_joint_enclosure=new.show(),
            identical_complete_recovery_enclosure=recovery.show(),
            refined_residual_ratio_enclosure=residual_ratio.show(),
            refined_cold_q_derivative_enclosure=derivative.show(),
            old_upper_less_than='-1/100000',new_lower_greater_than='3/5000',
            residual_ratio_upper_less_than='51/1000',
            q_derivative_lower_greater_than='1/80',
            interpretation='uniform sufficient bin-floor comparisons; no physical attainment or negative state asserted'),
        residual_usage='only cold beta,tau,d; positive theta*ka*u remains total energy',
        variable_warm_gain='unchanged predecessor',recovery='unchanged max of old,Hellinger,KL')


ANTECEDENT_ARTIFACT_AUDIT = {
    'directory':'../next-wu-full-slab-629-20261204',
    'proof.txt':'f2f6c3205a13748350899d0ceb6f82915d2e7d6b8d3f5340222bf7f53c3ae229',
    'replay.py':'a1c4c2c2833ac445293a0b7093e1f645462e6212b9d706225c5a7aa241bc5830',
    'receipt.json':'1cd70a9ff406bbb92efed8c950d39703e908210d3c326cd1d6d9426eb676dcd9',
    'independent/audit.txt':'6a02ec5798b28be39569cdf4148ae0894057a6829879f152ca0540af36fd21f7',
    'independent/replay-receipt.json':'987a09538b306779b59dca0f335276005364ba0438715593697bc66720191d8a',
    'actual_pre_run_hash_checks':'PASS',
    'scope':'antecedent independently audited PASS; no independent audit claimed for this continuation',
    'runtime':'embedded provenance record; replay reads only itself'}


def relative_gain_expression(s,v,cap,kind):
    """Two-sided interval for the explicit scalar sufficient gain function.

    Used for a uniform witness only. The cover uses certified rounded
    constant gains and independently checked whole-tile domains.
    """
    u=s*(1-s)*v
    eta=s*(1-(1-s)*v)
    if kind=='original':
        w=I(cap)*u
        t=(1-s-u-w).sqrt()
        delta=eta.sqrt()+w.sqrt()+1-t
    else:
        w,t,delta=coupled_thermal_residual(s,v,cap)
    beta=t/3-w.sqrt()
    assert beta.lo>eta.sqrt().hi
    eps=(u.sqrt()/(beta-eta.sqrt())).cap(s.sqrt()/beta)
    assert 2*eps.hi<COLD.SCALE
    offsq=9-18*delta**2
    assert offsq.lo>0
    off=offsq.sqrt()-2*eps*I(Q(9,2)*cap).sqrt()
    if kind=='orthogonal':
        orth=(1-4*eps**2).sqrt()*offsq.sqrt()-2*eps*((8*eta+9*w)/u).sqrt()
        off=I(max(off.lo,orth.lo),max(off.hi,orth.hi),raw=True)
    assert off.lo>0
    z=I(2).sqrt()*(eta.sqrt()/beta).cbrt()
    assert z.hi<COLD.SCALE
    f=(1-z)**2*(1+4*z+z**2)/(9*(1+z+z**2)**2)
    return (f*off**2/4).cap(cap-2)


def new_gain_audit():
    sa,sb=Q(14999,10**7),Q(15001,10**7)
    va,vb=Q(8999,10**4),Q(9001,10**4)
    s,v=I(sa,sb),I(va,vb)
    cap=Q(21,10)
    old=relative_gain_expression(s,v,cap,'original')
    residual=relative_gain_expression(s,v,cap,'residual')
    orth=relative_gain_expression(s,v,cap,'orthogonal')
    assert Q(old.hi,COLD.SCALE)<Q(17,500)
    assert Q(residual.lo,COLD.SCALE)>Q(21,500)
    assert Q(orth.lo,COLD.SCALE)>Q(11,200)
    assert Q(orth.lo-old.hi,COLD.SCALE)>Q(21,1000)
    gain,records=residual_warm_gain(sa,sb,va,vb,details=True)
    assert gain>Q(11,200)
    return dict(status='PASS',s=[str(sa),str(sb)],v=[str(va),str(vb)],
        comparison_cap=str(cap),original_gain_expression=old.show(),
        residual_gain_expression=residual.show(),orthogonal_gain_expression=orth.show(),
        original_gain_upper_less_than='17/500',residual_gain_lower_greater_than='21/500',
        orthogonal_gain_lower_greater_than='11/200',
        orthogonal_minus_original_lower_greater_than='21/1000',
        rounded_all_energy_gain=str(gain),proved_simple_energy_floor='E >= (411/200) u',
        finite_cap_records=records,
        new_inequality='||Off_P D|| >= sqrt(1-4 eps^2)||Off_Q D|| - 2 eps||Diag_Q D||',
        diagonal_residual_bound='||Diag_Q D_w||^2 <= 8 eta + 9 w3',
        interpretation='uniform sufficient gain expressions; no state attainability or negative physical state asserted')


def main():
    resource.setrlimit(resource.RLIMIT_CPU,(240,240))
    started=time.monotonic()
    provenance=provenance_audit()
    analytic=analytic_audit()
    audit=algebra_audit()
    audit['used_energy_gain_coefficient']='maximum of inherited and new residual/orthogonal-crossing certified gains'
    coupling=coupling_audit()
    new_gain=new_gain_audit()
    result=full_cover()
    large_e=THETA/3-AU*SC*(1+logs(1/SC)[1])
    large_s=GAMMA*Q(256,1000)
    assert min(large_e,large_s)>FLOOR
    result.update(strict_full_fiber_margin=str(TARGET),
                  verification='analytic physical signed proof plus exact rational interval replay; no Lean or official acceptance claim',
                  root_odds=[2,16],physical_jumps=['|0><1| tensor I','diag(1,-1) tensor |0><1|'],
                  scope='all complex trace-one PSD two-mode densities; all warm occupations and energies, joint multiplicities, phases and ranks 1-4',
                  predecessor_closed_q_interval=['629/10000','271/4000'],
                  predecessor_strict_margin=str(TARGET),
                  combined_closed_q_interval=[str(Q0),'271/4000'],
                  lower_endpoint_extension=str(Q(629,10000)-Q0),
                  provenance_audit=provenance,source_read_audit=SOURCE_AUDIT,
                  inherited_all_energy_sectors=[dict(name=n,s=[str(a),str(b)],v=[str(l),str(r)],q=[str(ql),str(qr)],strict_margin=str(m)) for n,a,b,l,r,ql,qr,m in SECTORS if ql<=Q0<=Q1<=qr],
                  inherited_sector_certificates_newly_replayed=False,
                  excluded_sector='cold_extra_B: q>=8/125 does not contain the new whole q slab',
                  inherited_variable_gain_audit=analytic,inherited_residual_coupling_audit=coupling,
                  new_relative_gain_audit=new_gain,antecedent_artifact_audit=ANTECEDENT_ARTIFACT_AUDIT,
                  new_gain_caps=['41/20','21/10','11/5'],
                  computational_budget=dict(cpu_seconds_hard_limit=240,max_tested_s_cells=12000,max_tested_v_tiles=250000,
                    max_s_depth=26,max_v_depth=11,max_energy_depth=11),
                  all_tile_floors_exceed=str(FLOOR),
                  large_energy_lower_exact=str(large_e),
                  inherited_large_s_lower_exact=str(large_s),
                  literal_CAR_audit=audit,
                  elapsed_seconds_display_only=time.monotonic()-started,
                  python_version=sys.version.split()[0],
                  maximum_resident_set_size_platform_units=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  resource_platform=sys.platform,
                  arithmetic='integer and rational outward intervals, roots and logarithm series; no floating mathematical decisions',
                  implementation='standalone standard library; one process; bounded caches; reads only itself; no network, subprocesses or file writes',
                  replay_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
```
<!-- END EXACT REPLAY 71 -->

### 71.8. Complete original exact receipt

The following is the complete original `receipt.json`, preserved byte for byte. Both supplied executions exited 0 with `status: PASS` under Python 3.12.13. The independently produced receipt has identical keys and agrees recursively in all 50 non-observational fields; the interpreter and platform also agree. Only `elapsed_seconds_display_only` and `maximum_resident_set_size_platform_units` differ. Those observations participate in no mathematical decision.

The accepted partition digest is `192eaf99b48694be8b4a06401bc6217281bd3011a98ae7d94f2a61ce29ee3fc3`. The least accepted tile floor, a sufficient bound rather than the physical infimum, is

$$
\frac{111672020318141217}{10^{24}}>\frac{11}{100000000}>\frac1{10000000}.
$$

It occurs at $s\in[571/640000,1143/1280000]$, $v\in[7/10,4/5]$, with joint-energy gain $22653/500000$ and 82 energy bins. The least used cold derivative lower enclosure is $5111134231102457320529/10^{24}>0$. There are 2,200/4,393 accepted/tested $s$ cells, 27,772/35,744 accepted/tested $v$ tiles, 35,300 finite energy bins, 16,753 cold/recovery bins, maximum depths $14,5,11$, and no discarded partial $v$ cover. The exact method areas and all detailed witness enclosures follow.

<!-- BEGIN EXACT RECEIPT 71 -->
```json
{
  "status": "PASS",
  "closed_q_interval": [
    "3/50",
    "629/10000"
  ],
  "accepted_s_cells": 2200,
  "tested_s_cells": 4393,
  "accepted_v_tiles": 27772,
  "tested_v_tiles": 35744,
  "discarded_partial_v_covers": 0,
  "max_s_depth": 14,
  "max_v_depth": 5,
  "accepted_tiles_by_method": {
    "tilted_dual": 504,
    "variable_warm": 11483,
    "joint_energy": 13865,
    "cold_original_1": 1024,
    "cold_original_2": 896
  },
  "exact_sv_area_by_method": {
    "tilted_dual": "342501/16384000",
    "variable_warm": "13867169/8192000000",
    "joint_energy": "3003419/8192000000",
    "cold_original_1": "1/50000",
    "cold_original_2": "1/62500"
  },
  "exact_total_sv_area": "23/1000",
  "exact_total_sqv_volume": "667/10000000",
  "minimum_lower_exact": "111672020318141217/1000000000000000000000000",
  "minimum_s_v_cell": [
    "571/640000",
    "1143/1280000",
    "7/10",
    "4/5"
  ],
  "minimum_detail": {
    "method": "joint_energy",
    "gain": "22653/500000",
    "energy_cells": 82,
    "max_energy_depth": 11,
    "cold_energy_cells": 78,
    "q_derivative_lower": "3144670837468130874963/250000000000000000000000",
    "energy_partition_sha256": "067273ce3afafe70976886d51ba099ba72891d797a9645d77034bdbdcc9c736f"
  },
  "minimum_by_method": {
    "tilted_dual": {
      "lower_exact": "15095877727238361/100000000000000000000000",
      "s_v_cell": [
        "20773/8192000",
        "10397/4096000",
        "0",
        "4/5"
      ]
    },
    "variable_warm": {
      "lower_exact": "16360177964437909/125000000000000000000000",
      "s_v_cell": [
        "2177/1280000",
        "1089/640000",
        "31/40",
        "4/5"
      ]
    },
    "joint_energy": {
      "lower_exact": "111672020318141217/1000000000000000000000000",
      "s_v_cell": [
        "571/640000",
        "1143/1280000",
        "7/10",
        "4/5"
      ]
    },
    "cold_original_1": {
      "lower_exact": "1/50000",
      "s_v_cell": [
        "1/1250",
        "41/51200",
        "19/20",
        "49/50"
      ]
    },
    "cold_original_2": {
      "lower_exact": "1/100000",
      "s_v_cell": [
        "3/2500",
        "123/102400",
        "49/50",
        "1"
      ]
    }
  },
  "gain_range": [
    "0",
    "63501/500000"
  ],
  "energy_cells": 35300,
  "cold_energy_cells": 16753,
  "max_energy_depth": 11,
  "minimum_cold_q_derivative_exact": "5111134231102457320529/1000000000000000000000000",
  "partition_sha256": "192eaf99b48694be8b4a06401bc6217281bd3011a98ae7d94f2a61ce29ee3fc3",
  "strict_full_fiber_margin": "1/10000000",
  "verification": "analytic physical signed proof plus exact rational interval replay; no Lean or official acceptance claim",
  "root_odds": [
    2,
    16
  ],
  "physical_jumps": [
    "|0><1| tensor I",
    "diag(1,-1) tensor |0><1|"
  ],
  "scope": "all complex trace-one PSD two-mode densities; all warm occupations and energies, joint multiplicities, phases and ranks 1-4",
  "predecessor_closed_q_interval": [
    "629/10000",
    "271/4000"
  ],
  "predecessor_strict_margin": "1/10000000",
  "combined_closed_q_interval": [
    "3/50",
    "271/4000"
  ],
  "lower_endpoint_extension": "29/10000",
  "provenance_audit": {
    "status": "PASS",
    "unchanged_inherited_functions": {
      "sqrt_up": "ad37d5e3a10a30bd97416a19de43b42a66e89b77e9feb0bea52c01ef9f1cdc5d",
      "hellinger_tile": "211f04efb0ff21382cd2938df4ce330b660f0ad8cf23539e08a08bae94334313",
      "log_series": "4476bbda94c1703000c4497ee8a77ddb773a28ef4e2a30f1b6c807b58a3dc959",
      "logs": "4d789439896522f0fd56059151ff958960e980bdc14878003ce544b7b2afdb96",
      "cube_up": "9435db487e09005677ce263ee74abb5c667c1ea94b2183bd5a0cc9d045f51682",
      "entropy_lower": "aac1fc3b615ebe204210a0515fb3d0cfa4620d99788c8d35b800292f372a48d2",
      "entropy_upper": "ebf89f91e87dd0e9401b45ab445c3671284824db98ff0448f8b834158a29dd04",
      "alpha_lower_times": "3b3ae2cfd02f1c09a6a5e7e709a1f123e41bdd6f5da3e6991ef89dd41b0564b4",
      "alpha_upper_times": "e86b03dc94b40c9bcc2ffe18eccf9bd10e65db9fa814dbc62ab36bf5525f54ab",
      "cold_cell": "94185a4173b14e8da501abb263032442db80303bdfa2901186e09e98ebd3b148",
      "dual_correction_lower": "69846d631169ae972cfefa0d57f4bbe114d781d80302f45d5e8d24d7482426ec",
      "kl_tile": "f5980c65109415c6f04ab3009cd8815c6379cd0c613132c7652571aca54ea996",
      "recovery_correction_lower": "634c3f5774bd5abff65b89b453c74f176ecfe065a82ed4c1b02468e8dd2aa3e4",
      "algebra_audit": "9689129a46378f9112c304cc1e866d5eb44841f18556b60bdce780258a47dd52"
    },
    "verbatim_cold_prefix_ast_sha256": "20ca9c3beb3322c15e5c169c418e28f1a45359c4e4cc009472869f172750de2d",
    "additional_unchanged_functions": {
      "variable_warm_gain": "22a964a96013dd5eb707a25cb322982a3ed78904fab191dd5b4a99ed05cb620e",
      "cap_derivative": "9f5357c2e322587d64ebd6f6e202e00c1786ecd620d98b9818c4b634233698fe",
      "predecessor_cold_formula": "346057467c59b6f3119e4bf1ecfc485a9ce377473131c2ab65431962ad47eab6",
      "entropy_warm_lower": "f5a71d4841312484e776a103eb28205f02f930d06ca44b02c478818bbb6a78da",
      "energy_cover": "6b11e6821e5d9b638d346c77748e64f4fbf9c57b59338dfd8fdec92292e3d557"
    }
  },
  "source_read_audit": {
    "versioned_read_checks": [
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "6c765e0b69787d4144d0c37b71a4c2d802f8f917",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
        "bytes": 304582,
        "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
        "working_file_equal_to_pin": true
      },
      {
        "repository": "/Users/macstudio/omega/trureturing-source-theories",
        "pin": "6c765e0b69787d4144d0c37b71a4c2d802f8f917",
        "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
        "bytes": 196420,
        "sha256": "8aedff959bbee8831d5d6244d22fcca65750cbd3b90408926965524f8081e6f5",
        "working_file_equal_to_pin": true
      }
    ],
    "predecessor_artifacts": {
      "../next-wu-explicit-cold-warm-deficit-20261204/proof.txt": "a72a7b448fbb98f1561790345a467e2ba3e9573279014604266cbf11c3a2d341",
      "../next-wu-explicit-cold-warm-deficit-20261204/replay.py": "c3a577dd35fb5b4d825036b86a927ca5761cd7af284fb38c8bc32aad9600322e",
      "../next-wu-explicit-cold-warm-deficit-20261204/receipt.json": "d8381d931e4784328e83b31800fab71881c7ceac7298d48a66d08bba3f5f32db"
    },
    "inherited_source_read_audit": {
      "versioned_read_checks": [
        {
          "repository": "/Users/macstudio/omega/trureturing-source-theories",
          "pin": "48ffab4addfefa3f160ee6b6b9448a857b72efcd",
          "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md",
          "bytes": 304582,
          "sha256": "63e42a31ee4b8dd33af09f532dbcb5520a6015f956c7d7189a049d78d3bdecd6",
          "working_file_equal_to_pin": true
        },
        {
          "repository": "/Users/macstudio/omega/trureturing-source-theories",
          "pin": "48ffab4addfefa3f160ee6b6b9448a857b72efcd",
          "path": "docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER.md",
          "bytes": 130406,
          "sha256": "cecc4f68ee933eca57a6402a8b881800ca19395c278f99fe287170beb05beccb",
          "working_file_equal_to_pin": true
        },
        {
          "repository": "/Users/macstudio/omega/trureturing",
          "pin": "215ec50cd34bbfafe3a88b03651ff473afb5e2ad",
          "path": "D5/S3/Quantum/Semigroups/TwistedTwoModeOUComparison.lean",
          "bytes": 6232,
          "sha256": "c4666606e3304a2a1009214ef36ee7ae5efddeae417b92a5e75f954ab7a9422b",
          "working_file_equal_to_pin": true
        }
      ],
      "artifact_sha256": {
        "../next-wu-cold-warm-lower-fibers-20261204/proof.txt": "64bff000199398577ba05d0c587b367fd2f6f673417923d100e5a365502de12f",
        "../next-wu-cold-warm-lower-fibers-20261204/replay.py": "7c0302f7993127fdbbbc1a40b480a71516bc52129fef705a3ee145a900499e9c",
        "../next-wu-cold-warm-lower-fibers-20261204/receipt.json": "569e0571ab83de2d5fdf6e4a442993b340cc953ce3e0841e00e00ad66a7b6da4",
        "../next-wu-cold-warm-combined-fibers-20261204/proof.txt": "6ae7d67f2dbf4526df6824e8683c5bd467af4f82dc01a0ba9cbfa9c42f5ce9d8",
        "../next-wu-cold-warm-combined-fibers-20261204/replay.py": "36acc97ce4b86c97627f23894b96411e5ff7720d8f87da5c8c8c72a57bf44356",
        "../next-wu-cold-warm-combined-fibers-20261204/receipt.json": "2c685c19c6823771d91375069711b923d9bddeb44e1f917267802d5156aade93",
        "../next-wu-conditional-power-ancilla-obstruction-20261203/audit/wu-v1-Arakiv2_copy.tex": "c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c"
      },
      "paper": {
        "author": "Jinsong Wu",
        "title": "Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups",
        "version": "arXiv:2610.33686v1",
        "url": "https://arxiv.org/html/2610.33686v1#S3.E54",
        "checked_tex_labels": [
          "qubit:entropy",
          "qubit:energy",
          "qubit:main-theorem",
          "spin:relations",
          "spin:state",
          "spin:Sblocks",
          "spin:factor",
          "con:hyper",
          "same:spin-lsi",
          "same:alpha"
        ],
        "scope": "Cubic exponent s=3, cap beta=12 log 2, two CAR signs -1, root odds 2 and 16; not the deformation q in the paper title. The finite signed-spin LSI is a sufficient condition for Conjecture 3.14, not the full conjecture."
      }
    }
  },
  "inherited_all_energy_sectors": [
    {
      "name": "cold_original_1",
      "s": [
        "1/1250",
        "3/2500"
      ],
      "v": [
        "19/20",
        "1"
      ],
      "q": [
        "1/25",
        "17/250"
      ],
      "strict_margin": "1/50000"
    },
    {
      "name": "cold_original_2",
      "s": [
        "3/2500",
        "1/500"
      ],
      "v": [
        "49/50",
        "1"
      ],
      "q": [
        "1/25",
        "17/250"
      ],
      "strict_margin": "1/100000"
    }
  ],
  "inherited_sector_certificates_newly_replayed": false,
  "excluded_sector": "cold_extra_B: q>=8/125 does not contain the new whole q slab",
  "inherited_variable_gain_audit": {
    "status": "PASS",
    "directed_spectral_gap_derivative_identity": "PASS",
    "entropy_dual_hypotheses": "PASS",
    "uniform_warm_gain": {
      "s": [
        "7/5000",
        "3/2000"
      ],
      "v": [
        "22/25",
        "47/50"
      ],
      "exact_gain": "15463/500000",
      "simple_proved_energy_coefficient": "203/100",
      "all_warm_energies": true
    },
    "same_point_improvement": {
      "q": "657/10000",
      "s": "143/100000",
      "v": "91/100",
      "old_warm_enclosure": [
        "-170302271022411889/500000000000000000000000",
        "-340604475278751953/1000000000000000000000000"
      ],
      "old_16_bin_cold_floor_enclosure": [
        "-77929415606711911/200000000000000000000000",
        "-389647078033559547/1000000000000000000000000"
      ],
      "new_gain": "36651/1000000",
      "new_warm_enclosure": [
        "10667607411452463111/500000000000000000000000",
        "21335214889670998047/1000000000000000000000000"
      ],
      "new_strict_floor": "1/50000",
      "interpretation": "sufficient estimates at the same coordinates, not physical attainment or a negative state"
    }
  },
  "inherited_residual_coupling_audit": {
    "status": "PASS",
    "finite_residual_updates": 3,
    "projection_identity": "p=||A_perp||^2+||F||^2+2u-2|Tr(LC)|^2",
    "trace_identity": "t Tr(LC)=-Tr((A+F)C)",
    "witness": {
      "s": [
        "14999/10000000",
        "15001/10000000"
      ],
      "v": [
        "8999/10000",
        "9001/10000"
      ],
      "q": "629/10000",
      "energy_ratio": [
        "51/25",
        "41/20"
      ],
      "old_joint_enclosure": [
        "-18522066477783976633/1000000000000000000000000",
        "-12867557232336621027/1000000000000000000000000"
      ],
      "new_joint_enclosure": [
        "606899721489589604817/1000000000000000000000000",
        "612331786142775091531/1000000000000000000000000"
      ],
      "identical_complete_recovery_enclosure": [
        "25783311546471016753/500000000000000000000000",
        "27004790924246810913/500000000000000000000000"
      ],
      "refined_residual_ratio_enclosure": [
        "6354204807240266791693/125000000000000000000000",
        "50871024992296505016503/1000000000000000000000000"
      ],
      "refined_cold_q_derivative_enclosure": [
        "3135332061830651166567/250000000000000000000000",
        "13081178293224741309031/1000000000000000000000000"
      ],
      "old_upper_less_than": "-1/100000",
      "new_lower_greater_than": "3/5000",
      "residual_ratio_upper_less_than": "51/1000",
      "q_derivative_lower_greater_than": "1/80",
      "interpretation": "uniform sufficient bin-floor comparisons; no physical attainment or negative state asserted"
    },
    "residual_usage": "only cold beta,tau,d; positive theta*ka*u remains total energy",
    "variable_warm_gain": "unchanged predecessor",
    "recovery": "unchanged max of old,Hellinger,KL"
  },
  "new_relative_gain_audit": {
    "status": "PASS",
    "s": [
      "14999/10000000",
      "15001/10000000"
    ],
    "v": [
      "8999/10000",
      "9001/10000"
    ],
    "comparison_cap": "21/10",
    "original_gain_expression": [
      "33741645666708366627293/1000000000000000000000000",
      "33796852421023306941687/1000000000000000000000000"
    ],
    "residual_gain_expression": [
      "21053781215514991509489/500000000000000000000000",
      "21084243367192582232599/500000000000000000000000"
    ],
    "orthogonal_gain_expression": [
      "13758129824569119043793/250000000000000000000000",
      "2755982625090657473659/50000000000000000000000"
    ],
    "original_gain_upper_less_than": "17/500",
    "residual_gain_lower_greater_than": "21/500",
    "orthogonal_gain_lower_greater_than": "11/200",
    "orthogonal_minus_original_lower_greater_than": "21/1000",
    "rounded_all_energy_gain": "55047/1000000",
    "proved_simple_energy_floor": "E >= (411/200) u",
    "finite_cap_records": [
      {
        "cap": "41/20",
        "gain": "1/20",
        "residual_ratio": [
          "6354204807240266791693/125000000000000000000000",
          "50871024992296505016503/1000000000000000000000000"
        ],
        "trace_ratio": [
          "10316011039782444061201/500000000000000000000000",
          "20646601713196470467883/1000000000000000000000000"
        ],
        "beta": [
          "81141673788079789343673/250000000000000000000000",
          "324568383685274726849353/1000000000000000000000000"
        ],
        "epsilon": [
          "58786385279756722804881/500000000000000000000000",
          "29399802666333951939541/250000000000000000000000"
        ],
        "z": [
          "475323397422083893382889/1000000000000000000000000",
          "475491050920444646829579/1000000000000000000000000"
        ],
        "crossing_norm_lower": [
          "330024071946915474643973/125000000000000000000000",
          "330024071946915474643973/125000000000000000000000"
        ],
        "total_crossing_enclosure": [
          "571090030545975124440623/250000000000000000000000",
          "2284522539836743405212127/1000000000000000000000000"
        ],
        "orthogonal_crossing_enclosure": [
          "330024071946915474643973/125000000000000000000000",
          "2640552207699835936447321/1000000000000000000000000"
        ],
        "gap": [
          "16512074608376729657901/500000000000000000000000",
          "8256037304188364828951/250000000000000000000000"
        ]
      },
      {
        "cap": "21/10",
        "gain": "55047/1000000",
        "residual_ratio": [
          "101119662593514241228259/1000000000000000000000000",
          "101193096308545647310557/1000000000000000000000000"
        ],
        "trace_ratio": [
          "4807065038995169573567/200000000000000000000000",
          "12025249152748577008117/500000000000000000000000"
        ],
        "beta": [
          "160578631569722635847523/500000000000000000000000",
          "64231909271736593749103/200000000000000000000000"
        ],
        "epsilon": [
          "59435251012001262420871/500000000000000000000000",
          "59448762289671223931937/500000000000000000000000"
        ],
        "z": [
          "476999201051797516714133/1000000000000000000000000",
          "47716774893667475957937/100000000000000000000000"
        ],
        "crossing_norm_lower": [
          "1295989116593352156894929/500000000000000000000000",
          "1295989116593352156894929/500000000000000000000000"
        ],
        "total_crossing_enclosure": [
          "1133630985051051876617143/500000000000000000000000",
          "113371514973975493579219/50000000000000000000000"
        ],
        "orthogonal_crossing_enclosure": [
          "1295989116593352156894929/500000000000000000000000",
          "648086808749598596731939/250000000000000000000000"
        ],
        "gap": [
          "3277421710083475899733/100000000000000000000000",
          "8193554275208689749333/250000000000000000000000"
        ]
      },
      {
        "cap": "11/5",
        "gain": "5107/100000",
        "residual_ratio": [
          "100796805280562612832991/500000000000000000000000",
          "201738948924422050666821/1000000000000000000000000"
        ],
        "trace_ratio": [
          "28854490072719024661897/1000000000000000000000000",
          "28870515067659332884729/1000000000000000000000000"
        ],
        "beta": [
          "79080946146155085180563/250000000000000000000000",
          "158163461502050838861493/500000000000000000000000"
        ],
        "epsilon": [
          "120760138909922504896791/1000000000000000000000000",
          "15098503217857537268731/125000000000000000000000"
        ],
        "z": [
          "119854005668656968239439/250000000000000000000000",
          "239792937051481977905577/500000000000000000000000"
        ],
        "crossing_norm_lower": [
          "627593441128582339845347/250000000000000000000000",
          "627593441128582339845347/250000000000000000000000"
        ],
        "total_crossing_enclosure": [
          "447479427239401255129291/200000000000000000000000",
          "89503016055329809601499/40000000000000000000000"
        ],
        "orthogonal_crossing_enclosure": [
          "627593441128582339845347/250000000000000000000000",
          "251076855025421114401277/100000000000000000000000"
        ],
        "gap": [
          "32415665715911650998369/1000000000000000000000000",
          "32415665715911650998371/1000000000000000000000000"
        ]
      }
    ],
    "new_inequality": "||Off_P D|| >= sqrt(1-4 eps^2)||Off_Q D|| - 2 eps||Diag_Q D||",
    "diagonal_residual_bound": "||Diag_Q D_w||^2 <= 8 eta + 9 w3",
    "interpretation": "uniform sufficient gain expressions; no state attainability or negative physical state asserted"
  },
  "antecedent_artifact_audit": {
    "directory": "../next-wu-full-slab-629-20261204",
    "proof.txt": "f2f6c3205a13748350899d0ceb6f82915d2e7d6b8d3f5340222bf7f53c3ae229",
    "replay.py": "a1c4c2c2833ac445293a0b7093e1f645462e6212b9d706225c5a7aa241bc5830",
    "receipt.json": "1cd70a9ff406bbb92efed8c950d39703e908210d3c326cd1d6d9426eb676dcd9",
    "independent/audit.txt": "6a02ec5798b28be39569cdf4148ae0894057a6829879f152ca0540af36fd21f7",
    "independent/replay-receipt.json": "987a09538b306779b59dca0f335276005364ba0438715593697bc66720191d8a",
    "actual_pre_run_hash_checks": "PASS",
    "scope": "antecedent independently audited PASS; no independent audit claimed for this continuation",
    "runtime": "embedded provenance record; replay reads only itself"
  },
  "new_gain_caps": [
    "41/20",
    "21/10",
    "11/5"
  ],
  "computational_budget": {
    "cpu_seconds_hard_limit": 240,
    "max_tested_s_cells": 12000,
    "max_tested_v_tiles": 250000,
    "max_s_depth": 26,
    "max_v_depth": 11,
    "max_energy_depth": 11
  },
  "all_tile_floors_exceed": "11/100000000",
  "large_energy_lower_exact": "9670111263242165365441011055109339941385927337040893055007828612973622818898931153223349385340156636833/77999954655794602930843151235620560102873068398502700782871662594826209224997848746773513139605553152000",
  "inherited_large_s_lower_exact": "72/512125",
  "literal_CAR_audit": {
    "warm_small_energy_cap": "21/5000",
    "rare_block_norm_square_upper": "519/5000000",
    "spectral_gap_lower": "7691/30000",
    "crossing_off_norm_coefficient_lower": "223/125",
    "proved_energy_gain_coefficient": "49/2304",
    "used_energy_gain_coefficient": "maximum of inherited and new residual/orthogonal-crossing certified gains",
    "signed_CAR_and_Gibbs_ratios": "PASS",
    "directed_scalar_ratio_identity": "PASS"
  },
  "elapsed_seconds_display_only": 155.12396912497934,
  "python_version": "3.12.13",
  "maximum_resident_set_size_platform_units": 49987584,
  "resource_platform": "darwin",
  "arithmetic": "integer and rational outward intervals, roots and logarithm series; no floating mathematical decisions",
  "implementation": "standalone standard library; one process; bounded caches; reads only itself; no network, subprocesses or file writes",
  "replay_sha256": "e7a2f43e4db2174578aaaf00f9e4577a330d1e45bee910fb6cce3e7bc83f2685"
}
```
<!-- END EXACT RECEIPT 71 -->

### 71.9. Independent review, essential certificate, and source integrity

The supplied independent audit, dated 4 December 2026, returned **APPROVE**, mathematical **PASS** conditional on the stated inherited physical theorems, and arithmetic **PASS**. It found no mathematical or arithmetic discrepancy. Its one fresh single-process exact replay exited 0 with no stderr. The audit directly checked the supplied and antecedent artifacts and relevant physical proofs, actual complex-block identities, all 21 unchanged function ASTs and the embedded cold source, the new directed ratios and gains, signed cold graph and capped derivatives, recovery accounting, adjacency, singular endpoints and high-energy cases. It independently checked the count, area, volume, strict-margin and witness identities using Fractions. It did not newly rerun the ancestor sectors or the 4,071-cell large-$s$ certificate.

The two complete 54-field receipts have identical key sets. Removing the four observational fields (`elapsed_seconds_display_only`, `maximum_resident_set_size_platform_units`, `python_version`, `resource_platform`) leaves 50 fields with 337 scalar leaves, all equal recursively. The latter two observational fields themselves agree. Parent observations were 155.12396912497934 seconds and 49,987,584 bytes peak RSS on Darwin; independent observations were 147.7451793330256 seconds and 52,903,936 bytes. Only the supplied executions are reported here.

For integrity, the exact source artifacts used for this appendix have these SHA-256 digests:

- Author proof, 20,247 bytes: `07d804e2f6c75e189e4f479d406e0917b6638ebfd82960854c446cc19fc80261`.
- Complete replay, 55,008 bytes: `e7a2f43e4db2174578aaaf00f9e4577a330d1e45bee910fb6cce3e7bc83f2685`.
- Original receipt, 21,546 bytes: `71081b9e83ddb8c5349e4b25ebe1decab264694045e4b71dbb5e7518f10daf3f`.
- Independent audit, 17,279 bytes: `316c7416c624ad95363ab6aecfb71ce902a458ca163f84a641cee12fd4082472`.
- Independent replay receipt, 21,545 bytes: `fad7ffb623edee8e945e630840e1d870a154c7b5305d83595493e8a2fc84dc4a`.

The full primary receipt and executable preserve the essential certificate without requiring access to either audit directory. The independent receipt differs only in the two observations already identified. Historical `scope` and `residual_usage` strings in inherited audit records describe those earlier audits; the current warm use is given by Lemma 71.3 and the new gain fields. No inherited source, author identity, or license is replaced by this appendix.

The pinned §70 continuation has 2,301 lines and SHA-256 `2b5548a4d1f2c237688f42a24987814fa5b71b69f948b9b9e9710e86da9475e0`. Append this batch after its existing append anchor, preserving all preceding bytes. This artifact is a manuscript batch only: it does not claim ingestion, ledger coverage, freezing, publication, or a change to any prior atom.

## 追加锚（本行以下为增补区）
