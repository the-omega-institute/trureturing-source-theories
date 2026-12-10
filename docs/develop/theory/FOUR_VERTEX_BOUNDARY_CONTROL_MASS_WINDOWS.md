# Four-vertex boundary control with physical mass windows

This continuation develops the physical four-vertex experiment and its positive metric-graph realization. The original graph and fixed-parameter results appear in [Zero-net control and heat spectral inversion, §§25–34](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md) and [Passive metric-graph diffusion, §§26–30](PASSIVE_METRIC_GRAPH_DIFFUSION.md).

The volume follows `generic-v1`. Published source bytes and existing atom identities are preserved. New material follows the append anchor.

## 1. Scope and provenance

The author developed the explicit physical mass-window branches and the boundary-flux transfer in `control/proof.txt`. An independent Codex CLI worker checked the continuum proof, replayed the author's exact certificates, and derived the separate rational certificates and the continuation presented here. Both workers shared main `d640932c76fbe70fd4672b594d7c2d9818960e0e` and Theory `8cc022cc1f63b6e7f7c0fc8aa52cf8f7f626bd32`. The source audit compared the pinned graph and the prior finite-jet, Chebyshev, Gaussian comparison, and metric lift arguments. Theorems below are ordinary analytic proofs with finite algebra replays. Formal coverage is tracked in the requests repository.

## 2. The native physical experiment

Take M=256, gamma=1, q=sqrt(3)/512, H=1,
e=epsilon0=epsilon1=10^-6 and rho=1/20. In the original vertex order 0,1,2,3,

 L = [[24,-17/2,-7,-17/2],
      [-17/2,12543/512,-4095/512,-8],
      [-7,-4095/512,23,-4097/512],
      [-17/2,-8,-4097/512,12545/512]],
 U=I-(0,1,-2,1)(0,1,-2,1)^T/3,
 L+=L, L-=ULU, b=e0, x=(-3,0,1,2)/sqrt(14).

Both graph Laplacians have strictly negative off-diagonals and kill constants.
U is an orthogonal reflection fixing b,x,1; it is not a positive map. The
literal graph is the pinned main definition of FourVertexPortPulses.laplacian
at the displayed parameters, not an exponential model chosen by fitting.

For 0<=w<=W=10^-4, a native endpoint obeys
 p>=0, m=1^T p in [1-w,1],
 0<=alpha0<=em, 0<=alpha1<=em, |alpha2|<=rho m.
At t in [0,T] the observation is
 Y(t)=b^T exp(-tL_i)p+alpha0+alpha1 t+alpha2 t^2+err(t),
where err is a single Borel curve with |err|<=delta. The complete endpoint,
label and curve are fixed before the independent private seed. A causal
policy may choose arbitrary Borel ages, repeat ages and stop within its
pathwise query cap. Repeats read the same value; there is no fresh noise.
Loss is expected absolute error for x^T p.

Let R_N be minimax risk at cap N, R_all the whole-record infimum, and Q4 the
infimum over deterministic sets of at most four ages with Borel processing.
The latter class is contained in the cap-four causal class, so R4<=Q4.
Use Q+=I,Q-=U as native-to-common coordinate maps. All four ordered native
label pairs are retained in the unknown-label problem.

## 3. Exact two-affine value on a rectangle

For a chord d=Q_i p-Q_j v of endpoint masses m,n and gain differences Dk,
write
 ell0=d0+D0, ell1=-b^T Ld+D1,
 ell2=b^T L^2d/2+D2, ell3=-b^T L^3d/6.
At these same masses ell0=ell1=ell2=0 is physically attainable exactly when
 -em<=d0<=en, -en<=b^T Ld<=em,
 |b^T L^2d/2|<=rho(m+n).
This follows by eliminating the independently attainable differences
D0,D1 in [-en,em] and D2 in [-rho(m+n),rho(m+n)].

Put c=delta/T^3 and C=10^-4. Define raw=(-3,0,1,2) and

 F0(c,w)=3507925831/29491200000+(523322371/18432)w+(2048/3)c,
 F+(c)=25119529160115491/25121980560000000+(35651584/523374595)c,
 F-(c)=25119502454015117/25121685648000000+(31457280/523368451)c.

For 0<=c<=C, 0<=w<=W the maximum raw half-target on the physical chord
set with ell0=ell1=ell2=0 and |ell3|<=64c is
 F^i(c,w)=min(F0(c,w),F_i(c)) for a known native label i,
 F^unknown(c,w)=min(F0(c,w),F-(c)) for the unknown pair.
For x^T p divide these values by sqrt(14).

The physical switching widths are
 w+(c)=(129914945437-100663296000000c)/4186996760000000,
 w-(c)=(129914994589-100663296000000c)/4186947608000000.
Both are strictly between 0 and W on [0,C].

Proof and explicit certificates. With P=I-11^T/4 and b_j=(-L)^jPb/j!,
 raw=beta0 b0+beta1 b1+beta3 b3,
 (beta0,beta1,beta3)=(-523322371/2304,-264437761/24576,64/3).
Thus cancellation of the lower jets gives
 raw*d/2=[-beta0((m-n)/4+D0)-beta1 D1+beta3 ell3]/2<=F0.

Here are attaining native endpoints, expressed compactly but explicitly.
For u>=0 set
 a+(c,u)=129914945437/147456000000-(2048/3)c-(523374595/18432)u,
 a-(c,u)=129914994589/147456000000-(2048/3)c-(523368451/18432)u,
 r+(u)=(17u+67e)/3, r-(u)=5u+65e/3.
In the plus native chart use
 p+=(0,a+,r+,1-a+-r+), v+=(e,1-u-e,0,0).
In the minus native chart use
 p-=(0,a-,0,1-a-), v-=(e,1-u-e-r-,r-,0).
For each label take u=min(w,w_i(c)). These are actual nonnegative native
endpoints of masses 1,1-u. They have d0=-e, b^T Ld=e, ell3=64c.
For u=w their half-target is F0. For u=w_i(c) it is F_i and a_i=0.
In particular the wide minus high endpoint is exactly e3. At w>w_i(c) the
low mass 1-w_i(c) is strictly above the allowed lower bound 1-w.
One physical lift of the gains is alpha0+=alpha1+=e, alpha0-=alpha1-=0,
alpha2+=mD2/(m+n), alpha2-=-nD2/(m+n), D2=-b^T L^2d/2.

For a fully explicit upper certificate for F_i, let z=(p,v) and write
nonnegativity as -z_a<=0. Define M=m, O=-d0-em, S=b^T Ld-em,
J=ell3. The eight rows with the multipliers below sum to raw*(p-v)/2:

 Plus rows: (-p0,-p1,-v2,-v3,M,O,S,J).
 Multipliers:
 (523322371/523374595,523322371/523374595,
  523322371/523374595,523322371/523374595,
  25119529160115491/25121980560000000,
  1046644742/523374595,1022633575/5024396112,557056/523374595).

 Minus rows: (-p0,-p1,-p2,-v3,M,O,S,J).
 Multipliers:
 (523322371/523368451,523322371/523368451,
  523322371/523368451,523322371/523368451,
  25119502454015117/25121685648000000,
  523322371/523368451,3526541309/25121685648,491520/523368451).

All multipliers are positive. Their right sides are zero except M<=1 and
J<=64c, giving exactly F_i(c). Direct rational substitution verifies all
endpoint equations and physical inequalities on the entire two cells:
every projected slack is affine in c,u, so the four rational vertices of
each cell suffice, including its boundary. The quadratic slack is strictly
positive on both labels' entire cells. These certificates involve no
floating-point LP optimality assumption.

For completeness mixed labels cannot enlarge the stated unknown value.
The first row of L gives 3d2=2b^T Ld-65d0+17(m-n), so
|d2|<=(67e+17w)/3 on the zero-lower-jet set. For d=p-Uv and d=Up-v,
respectively, native positivity gives the upper bounds
 2/3+19w/6+41e/3 and 2/3+17w/6+38e/3,
both less than 7/10 on the rectangle. Both also obey F0. Exact fraction
comparison gives F->F+ and F->9/10. If F0<=F-, the minus native pair attains
F0; if F0>F-, it attains F->9/10 and both mixed values are below 7/10.
This proves the unknown-label formula without replacing native cones by a
convex hull.

The normalized mass width of §25 is retained: put
 N=sqrt(1006^2+(3/512^2)(32^2+2)), kappa=3sqrt(2)/(256N), theta=w/kappa.
The original oriented cubic normal satisfies -4b^T n=kappa. Thus theta
ranges up to about 6.07018 here; the unknown switch moves from about 1.88
to about 1.74 as c goes from 0 to C. This is a genuine physical crossover.

## 4. Uniform approximation, first corrections and the scope of four-age optimality

There exist fixed K0,K1<infinity and T0>0 such that for
0<T<T0, 0<=w<=W and K0 T<=c<=C, with either label convention,

 |R_all(T,cT^3,w)-F(c,w)/sqrt(14)|<=K1 T,
 |R_N(T,cT^3,w)-F(c,w)/sqrt(14)|<=K1 T, N>=4,
 |Q4(T,cT^3,w)-F(c,w)/sqrt(14)|<=K1 T.

The fixed ages 0,T/4,3T/4,T also have risk F/sqrt(14)+O(T). In particular
this is uniform over every moving w in the rectangle and every sequence
T^4<<delta<=C T^3, including w=0 and arbitrarily fast w->0. The statement
is asymptotic; it does not identify an exact finite-T optimal four-age set.

Proof. The rows b3,b4,b5 are independent on 1^perp: their determinant on
(e0-e3,e1-e3,e2-e3) is
 -19213825468058082734612453/1080863910568919040.
With the three gains this gives a fixed zero-temperature-mass right inverse
R of jets zero through five. Reflect its temperature part to implement the
same response in either native label. At mass 1-w/2 the uniform temperature
and gains em/2,em/2,0 have uniform temperature/gain slack for 0<=w<=W.
Contracting any complete endpoints toward this anchor by eta gives slack
>=k eta. All repairs below preserve each endpoint mass, including at w=0.

Taylor's remainder through degree three is uniformly O(T^4). Interpolation
at the four normalized ages has leading weights
(-16/3,32/3,-32/3,16/3), of absolute sum 32. Thus a compatible chord obeys
ell0=O(T^3), ell1=O(T^2), ell2=O(T), |ell3|<=64c+KT.
Contract by AT and use R to set ell0,ell1,ell2 to zero and clip ell3 into
[-64c,64c], preserving jets four and five. This repair costs O(T) uniformly
even at c=0. A sufficiently large fixed A supplies the native slack.
Part B then bounds the compatible half-target by F/sqrt(14)+O(T).
The midpoint of the compatible target range is Borel by compactness and
closed finite-data constraints, giving the deterministic upper bound.

For the lower bound take an attaining native pair from B with its gains,
contract by AT, and clip its cubic coefficient l into
[-64c+KT,64c-KT]. This is nonempty for c>=K0 T. Use R to prescribe its lower
three coefficients so that its polynomial at t=Ts is
 T^3 l C3(2s-1)/32,
 C3(2s-1)/32=s^3-3s^2/2+9s/16-1/32.
All repairs are O(T), and choose K to absorb the uniform fourth remainder.
The entire contrast is then bounded by 2cT^3, with half-target
F/sqrt(14)-O(T). Opposite analytic half-contrast errors make the entire
records identical. Both errors and endpoints are fixed before the seed.
Common-seed induction covers all ages, repeats and stopping, so the lower
bound holds even with the whole record. This proves all displayed bounds.
The essential uniformity improvement is clipping by O(T), rather than using
an amount of contraction proportional to T/c.

For explicit first corrections set B=3507925831/29491200000,
a=523322371/18432 and b3=2048/3. If eta->0, T=o(eta), w/eta->r>=0,
c/eta->s>=0 and c/T->infinity, both R_all and Q4 equal
 B/sqrt(14)+eta(a r+b3 s)/sqrt(14)+o(eta).
At a point 0<c*<C on the unknown-label switch w*=w-(c*), if
w=w*+eta r+o(eta), c=c*+eta s+o(eta), T=o(eta), both equal
 F-(c*)/sqrt(14)
 +eta min(a r+b3 s,(31457280/523368451)s)/sqrt(14)+o(eta).
These equalities mean common expansions, not proved finite-T equality.

## 5. A strict four/five separation below quartic noise

Uniformly for 0<=w<=W and delta=o(T^4),
 R4(T,delta,w)>=B/sqrt(14)-K sqrt(T),
while the deterministic five degree-four Chebyshev extrema have risk
 <=Q/sqrt(14)+K(T+delta/T^4),
 Q=17912045413029134855707/10345594360941380016000000<1/500.
The exact difference is
 B-Q=1241782291045468042120033577/10593888625603973136384000000>1/10.
Thus every randomized Borel causal cap-four policy has larger worst-case
risk than this five-age design for sufficiently small T along each such
sequence, with limiting gap at least (B-Q)/sqrt(14). This compares query
budgets. It asserts neither same-cap randomized advantage nor exact
optimality of Q as a five-query coefficient.

Proof of the lower bound. The c=w=0 native pair from B has first four jets
zero, mass one at both endpoints and half-target B/sqrt(14), so it fits
every moving window. Contract by eta toward the mass-one interior anchor.
At each base endpoint perturb in R e0,...,R e3 by a single coefficient
Z~N(0,b*^2 I4) conditioned on ||Z||<=b*, b*=k eta. With k small every
perturbation is physically feasible. Set err=0. These priors draw their
whole inputs before and independently of the seed; symmetry preserves the
two target means.

The normalized features T^-j G_{R e_j}(Ts) equal s^j+O(T^(6-j)) in C^3,
and the base contrast is O(T^4) in C^3. Successive Newton divided
differences give uniformly invertible interpolation matrices at any four
distinct normalized ages, however close. Extending a shorter list to four
nodes shows an interpolating coefficient shift of norm <=KT. Repeats
impose the same equation. For unconditioned Gaussians, freeze the seed and
numerical prefix. Sequential Gaussian regression gives posterior mean
A^dagger(Y-a_i) and covariance b*^2 proj_ker A. Prefix shifts are projections
of the terminal minimum-norm shift. Nonzero normalized innovations are
orthonormal along a path; hence the KL chain rule, including stopped paths
padded by dummy symbols, is <=K T^2/b*^2. Dependent rows give equal point
masses. Pinsker gives TV<=K T/b*, uniformly over Borel policies.

To pass to the feasible cutoff without a fixed tail loss, append an
independent standard Gaussian G to the terminal transcript. The posterior
reconstructions A^dagger(Y-a_i)+b* proj_ker A G have the correct original
coefficient laws. At a common augmented transcript they differ by at most
KT. Their ball-cutoff events disagree only in a Gaussian radial shell of
width KT around b*, of probability O(T/b*). Restrict the augmented laws,
divide by the common positive cutoff probability Pr(||N(0,I4)||<=1), and
discard G. The conditioned physical transcript laws still differ by
O(T/b*) in TV. Only these comparisons use transcript-dependent interpolants;
the actual input priors have already been fixed before the seed.

Clip the estimate to [-3/sqrt(14),2/sqrt(14)]. The two signed inequalities
for absolute loss give Bayes risk >=(1-eta)B/sqrt(14)-K T/eta. Choosing
eta=sqrt(T) proves the lower bound, in fact for every delta>=0.

For the upper bound use the exact full-vertex identity, valid in every
ordered native chart,
 raw*d/2=-K_s b^T Ld-A3 ell3-A4 ell4,
 K_s=17912045413029134855707/10345594360941380016,
 A3=2231627127386636288/71844405284315139,
 A4=561913117177544704/215533215852945417,
 ell4=b^T L^4d/24.
All constants are positive. Five normalized nodes
(1-cos(j pi/4))/2, j=0,...,4, and the bounded fifth remainder imply
|ell_j|<=K(delta/T^j+T^(5-j)), 0<=j<=4, for compatible chords. Since
b^T Ld=D1-ell1 and D1>=-en>=-e, substitution gives the raw half-target
bound K_s e+K(T+delta/T^4). The compatible midpoint proves the result.

The sharp explicit joint quartic transition c=O(T), i.e. delta/T^4=O(1),
for moving mass windows is not solved here. The existing §§28–29 abstract
fixed-window value V4(a) with |ell4|<=256a and hard-cap limits remain in
force; the missing assertion is its explicit joint uniform coefficient,
not the existence of a pointwise quartic leading-LP theorem.

## 6. Transfer to an actual positive metric-graph diffusion with boundary influx

For a common sufficiently small tau>0 set c*=1/(2tau), d*=1/tau,
 h_tau(nu)=d*(1-cos sqrt(tau nu))
             +c*sin sqrt(tau nu)*tan sqrt(tau nu), B_i=h_tau(L_i).
Use unit core edges of conductivity -(B_i)_{vw}, a loop of conductivity
(d*-(B_i)_{vv})/2 at each core vertex, and a lead of conductivity c* to
each of four degree-one tips. Every conductivity is strictly positive.
Edge heat capacity is tau times conductivity and total capacity is four.
The passive operator is A_i=-tau^-1 partial_r^2, with core Kirchhoff balance
and insulated tips, for the physical form a_i(u,v)=sum_e c_e integral u'v'.

For an L_i eigenvector f of eigenvalue nu set z=sqrt(tau nu), use core
values cos(z)f and sine interpolation along core intervals, and use lead
profile f_v cos((1-r)z). The identity
 cos z [h_tau(nu)+c*(3cos z-2)]=c
verifies the core Kirchhoff equation. Constant extension handles nu=0.
Linear extension gives maps E_i with
 A_iE_i=E_iL_i, Tr_tips E_i=I, E_i1=1,
 integral E_i p dmu_i=1^T p,
 Tr_tips exp(-tA_i)E_i p=exp(-tL_i)p, t>=0.

The full nonnegative cone is preserved by E_i, including its boundary:
the core endpoint map, after factoring the distance s to that endpoint,
is I-(2+s^2)tau L_i/6+O(tau^2), uniformly in s. The lead map at distance
u from its tip is I-u^2 tau L_i/2+O(u^4 tau^2). Strictly negative
off-diagonals of both fixed L_i give nonnegative entries for one sufficiently
small common tau, including endpoint limits; diagonals stay positive.
The mass identity follows by testing positive modes against constants and
using capacity four for the zero mode. These are the positivity and mass
assertions supplied by PASSIVE_METRIC_GRAPH_DIFFUSION §26 in addition to
Post's equilateral spectral reduction.

Start the diffusion from E_i p, use prepared initial mass m for the gain
bounds, and observe tip zero with the same polynomial calibration and the
same fixed bounded Borel error. This is exactly the native experiment.
The target is unchanged, with p the initial tip trace.

There is also genuine, nonzero, mass-balanced boundary actuation preserving
this experiment. Prescribe smooth conormal influx V(t) at tip zero, zero
flux at other tips, with V in C_c^infinity(0,T), |V|<=1 and integral V=0.
For example equal-shaped opposite bumps of equal widths in (T/4,3T/8)
and (5T/8,3T/4) have exactly these properties after amplitude scaling.

To verify the unknown-label transfer, solve the edge elliptic equations.
For Laplace p>0 let z=sqrt(tau p), f=z/sinh z, mu=c*(3cosh z-2).
An interval has conormal matrix k f [[cosh z,-1],[-1,cosh z]]. After adding
the leads the core block is f(B_i+mu I), cross blocks are -f c I and the
tip block is f c cosh z I. Eliminating the cores gives
 S_i(p)=c f [cosh z I-c(B_i+mu I)^-1].
For any eigenvalue lambda>=0 of B_i, its numerator is positive because
 cosh z*(lambda+mu)-c
 =cosh z*lambda+c*(cosh z-1)*(3cosh z+1)>0.
Thus S_i(p) is invertible. Functional calculus gives B_-=UB_+U and
S_-=US_+U; since Ub=b,
 b^T S_-^-1 b=b^T S_+^-1 b.
This inverse-admittance identity shows that the actual Neumann drive has
the same causal tip-zero temperature contribution r_V under both labels.
Subtracting the known r_V preserves the full record and all noise/calibration
quantifiers. Existence with a continuous boundary trace follows by a smooth
spatial lifting supported on the outer lead and homogeneous semigroup
evolution with smooth L^2 forcing; energy uniqueness identifies the response.

Integrating the actual diffusion PDE gives
 integral u_i(T)dmu_i-integral E_i p dmu_i=integral_0^T V(t)dt=0.
Intermediate mass need not be constant. The gain bounds use the prepared
initial mass as stated. If positivity of the entire driven trajectory is
required, use a sufficiently small common positive amplitude: the undriven
solutions have a uniform strictly positive lower bound on [T/4,T] over both
labels and all compact admissible input sets, while the smooth unit-drive
response is bounded. The drive is zero earlier. Scaling preserves nonzero
actuation, any positive absolute-flux budget and exact zero terminal mass
change. The amplitude may depend on T.

The target also has a boundary-work interpretation on this same graph.
Let v_p be harmonic with balanced tip currents Pp and let w_x be harmonic
with tip Dirichlet values x. The weak Neumann equation gives
 x^T p=a_i(v_p,w_x)
      =[a_i(v_p+w_x,v_p+w_x)-a_i(v_p-w_x,v_p-w_x)]/4.
Both fields in the energy difference have balanced terminal currents.
The convention is unnormalized total capacity four. There is no change
of target, no factor-four normalization change, and no claim about arbitrary
PDE initial data or interval null-control costs. The known smooth drive is
subtractable; it is not asserted to solve a new optimal actuation problem.

## 7. Verification and scope

 Exact rational/symbolic certificates are in
exact-replay.py and its native-terminal.txt; the independent audit is
audit.txt. The author replay is also retained byte for byte and was run
natively. These verify finite algebra, not the continuum arguments by
testing. The horizon constants remain qualitative, graph/calibration
parameters are fixed, no degenerating-coupling uniformity is asserted, and
there is no new Lean/kernel acceptance or global novelty certification.

## 追加锚（本行以下为增补区）

## 8. Exact quartic-window risk with physical mass and intercept constraints

Retain the same two positive physical graph labels, native mass window
$0\le w\le 10^{-4}$, $e=10^{-6}$, $\rho=1/20$, and the fixed-before-seed
static error curve as in §§2–6. Write $c=\delta/T^4$, with
$0<c\le 1/6000$ and $T/c\to0$. All constants below are uniform over
this rectangle. The proof uses the five-jet comparison of the original
volume §28 and evaluates the physical optimum explicitly.

For a native ordered chord write $d=Q_i p-Q_jp'$, $r=m-n$,
$v=-b^TLd$, $u=-\ell_4$ whenever its first four jets vanish. Define

$$
\begin{aligned}
R&=\begin{pmatrix}\mathbf1^T\\ b^TL\\-b^TL^3/6\\b^TL^4/24\end{pmatrix},&
\det R&=-\frac{215533215852945417}{35184372088832},\\
A&=\frac{143959172584701955}{2299020969098084448},&
B&=\frac{52776558133248}{2299020969098084448},\\
K&=\frac{17912045413029134855707}{10345594360941380016},&
C&=\frac{561913117177544704}{215533215852945417}.
\end{aligned}
$$

Direct inversion of $R$ gives $d=R^{-1}(r,-v,0,-u)^T$ and
$d_0=r/4-Av-Bu$. The unnormalized half-target is $Kv+Cu$.
The physical offset and slope bounds give $v\le en$ and
$Av+Bu\le em+r/4$.

Set $U=256c$ and define

$$
r_*(U)=\frac{Ae+BU-e}{1/4+Ae},\qquad
V(w,U)=
\begin{cases}
e,&r_*\le0,\\
e(1-r_*),&0\le r_*\le w,\\
(e+w/4-BU)/A,&r_*\ge w.
\end{cases}
$$

**Theorem 8.1.** The exact full-record leading minimax absolute risk
in the quartic window, for either known label or the unknown pair, is

$$G(c,w)=\frac{K V(w,256c)+256 C c}{\sqrt{14}}.$$

Five fixed shifted Chebyshev extrema attain it. The full-record risk,
any causal cap at least five, and the best five deterministic ages
all lie between $G(c,w)-O(T/c)$ and $G(c,w)+O(T)$, uniformly in the
stated parameters. The two switches occur at

$$c_0=\frac{e-Ae}{256B},\qquad
 c_1(w)=\frac{e-Ae+(1/4+Ae)w}{256B}.$$

Proof of the physical optimum. Fix $u\le U$ with the first four jets
zero and retain the two displayed gain inequalities and the mass
window. For $r<0$ the relaxed masses $m=n=1$ improve both right-hand
sides at fixed $v,u$. For $r\in[0,w]$ the best relaxed masses are
$m=1,n=1-r$. Maximize the smaller of $e(1-r)$ and
$(e+r/4-Bu)/A$. The two lines decrease and increase in $r$,
respectively. Clipping their intersection to $[0,w]$ gives $V(w,u)$.
The slopes of $KV(w,u)+Cu$ in $u$ are
$C$, $C-KeB/(1/4+Ae)$, and $C-KB/A$. All are positive by rational
calculation. Therefore $u=U$ is optimal. Every ordered native label
pair obeys the relaxation.

For attainment choose $r$ to be the clipped intersection, and put
$m=1,n=1-r,v=V(w,U),u=U$. The formulas imply $0<v\le en$,
$-e\le d_0\le en$. In the first branch $r=0$ and $d_0\le0$,
and in the other branches $d_0=-e$. The first column of $R^{-1}$
is $\mathbf1/4$. Write $h=d-r\mathbf1/4$ and let $R^{-1}_j$ denote
column $j$ with one-based indices. The exact rational certificates are

$$
\begin{aligned}
&0<e-B(256/6000),\\
&\sum_{i=1}^4\bigl(e|(R^{-1})_{i2}|+(256/6000)|(R^{-1})_{i4}|\bigr)^2
 <1/25,\\
&e|b^TL^2R^{-1}_2/2|+(256/6000)|b^TL^2R^{-1}_4/2|<1/1000.
\end{aligned}
$$

They imply $\|h\|_2<1/5$ and $|b^TL^2d/2|<1/1000$.
The same-label native endpoints $m\mathbf1/4+Q_i^{-1}h/2$
and $n\mathbf1/4-Q_i^{-1}h/2$ are therefore positive in both
charts, since $Q_i$ is orthogonal and fixes $\mathbf1$.
They have exactly the desired masses. The first two gain differences
lie in $[-en,em]$ and can be realized by splitting their positive and
negative parts between the corresponding endpoint gains. Split the
quadratic difference $D_2$ as $mD_2/(m+n)$ and $-nD_2/(m+n)$.
The third bound above implies $|D_2|<\rho(m+n)$.
This lifts all gains to the original physical intervals independently.
Both known-label classes achieve the upper, and hence so does their
unknown-label union.

Proof of the finite-horizon upper. At the five shifted quartic
Chebyshev extrema, the leading coefficient functional has norm $128$.
Its interpolation weights alternate in sign, and $T_4(2s-1)$ takes
these signs and has leading coefficient $128$. An indistinguishable
physical chord at the five sample ages therefore satisfies
$|\ell_j|=O(T^{4-j})$ for $j\le3$ and
$|\ell_4|\le256c+O(T)$, by uniform Taylor remainder through degree
four. Correct the first four jets to zero at $O(T)$ parameter cost.
For the correction, first mix each native endpoint with a common
mass-one uniform state and strictly interior gains by a sufficiently
large multiple of $T$. The baseline has the same signal in both
labels and supplies positive slack while preserving the mass window.
Use the fixed six-jet right inverse of §4, with the centered
physical temperature input restricted to $\mathbf1^\perp$. In that
space the three rows $-b^TL^3/6$, $b^TL^4/24$, and $-b^TL^5/120$
are linearly independent. They come from the cyclic positive port
rows by composition with the invertible $L^3$ on $\mathbf1^\perp$.
They determine the three centered temperature coordinates from
jets three through five. The three independent gain variations then
set the lower jets. This gives a bounded linear right inverse in
each fixed native label. Apply it to the requested changes in jets
zero through three and zero changes in jets four and five. It has
norm independent of age, mass window and chord, and changes neither
endpoint mass.
Apply the relaxed bound at $u\le256c+O(T)$. It is uniformly Lipschitz,
and the modified quartic and target differ by $O(T)$. The compatible
target midpoint on the five readings proves the asserted upper.

Proof of the full-record lower. Start with the attained physical
maximizing chord. Mix both endpoints with the same baseline by
$\eta=A_0T/c$, where $A_0$ is a sufficiently large fixed constant.
The first four jets stay zero and the quartic shrinks by $1-\eta$.
Adjust the lower jets with the same zero-mass right inverse to give
the normalized coefficients of the shrunken quartic times
$T_4(2s-1)/128$. The absolute adjustment in the $j$th lower jet is
$O(T^{4-j})$, so all adjustments cost $O(T)$ and the introduced
physical slack absorbs them, including at $w=0$. The inverse keeps the quartic jet fixed and the physical Taylor
remainder is $O(T^5)$. The whole real contrast is at most
$2(1-\eta)cT^4+O(T^5)\le2\delta$ in sup norm.
Assign opposite halves of the complete analytic contrast as the
actual error curves. The two physical records are then identical
at every age before the independent private seed. Their half-target
is $G(c,w)-O(T/c)$ from below. This lower holds for the full record
and every causal policy. The same actual metric-graph boundary
observation and smooth balanced flux in §6 realize these instances.

## 9. Exact four-query cost in the quartic window

**Theorem 9.1.** In the same quartic rectangle, the four-query causal
risk and the best four deterministic ages both equal
$F(0,w)/\sqrt{14}+O(\sqrt T)$, where $F$ is the appropriate explicit
unnormalized cubic two-affine expression of §3. The error is uniform
for $0\le\delta\le T^4/6000$. In the quartic window of Theorem 8.1 the
limiting gap to five ages exceeds $1/(200\sqrt{14})$.

Proof. The four-node upper in §4 applies for $\delta/T^3=O(T)$,
and $F$ is uniformly Lipschitz in its noise argument. For the lower
choose the actual maximizing same-label chord at $c_3=0$ in §3,
with its own masses and physical gains. Its first four jets vanish,
and its half-target is $F(0,w)/\sqrt{14}$. The adaptive four-query lemma in §5 applies uniformly to this pair.
For clarity, the four mass-zero nuisance features use the first four
columns of the same fixed six-jet inverse. Their normalized responses
are $s^j+O(T^{6-j})$ in $C^3$ for $0\le j<4$. The base contrast
is $O(T^4)$ in scaled $C^3$, since its first four jets vanish and the
endpoints lie in the same fixed compact set. Newton divided differences
through order three give the uniform interpolation shift of size
$O(T)$ even at coalescing ages. Each turned-on normalized conditional
Gaussian innovation is one of an orthonormal sequence of at most
four. The common shift for each completed transcript bounds the sum
of squared projected shifts by $O(T^2)$. Thus the conditional Gaussian
KL bound is $O(T^2/\eta^2)$, for prior radius proportional to $\eta$.
The posterior-reconstruction and radial-shell argument in §5 retains
$O(T/\eta)$ total variation after restricting each prior to its feasible
ball. These bounds hold on each fixed private seed, with the same
constants, and hence after averaging. Mixing by $\eta=\sqrt T$ and
using the identically zero admissible error curves gives the uniform
Bayes lower $F(0,w)/\sqrt{14}-O(\sqrt T)$.


Finally the unnormalized four-age leading value is at least
$3507925831/29491200000$. The largest possible unnormalized five-age
value in this rectangle is at most $Ke+256C/6000$. Their difference
exceeds $1/200$ by exact rational comparison. The quintic window and
the finite-$T$ optimum of an arbitrary fixed finite age set remain
separate from these quartic asymptotic statements.

## 10. Quartic certificate and audit

The author derived §§8–9 from the independently audited physical
cubic model in §§2–7. The native `control-quartic-check.py` computes
$R^{-1}$, multiplies the raw target and the quadratic port row, and
checks the slope and slack certificates exactly in rational arithmetic.
The isolated Pro audit `6def19c4-27dc-4e15-bf8d-c9ffafe6898f` returned observed
`gpt_6_pro`, effort `pro` and terminal `stop`. It verified the exact
chart and norm estimates, the three affine pieces, the Chebyshev
coefficient norm and the quartic shrink. Its remaining dependencies
are the fixed six-jet mass-zero inverse and the policy-uniform
adaptive lemma in §§4–5. The proofs above identify and use both
explicitly. The earlier independent Codex audit of §§2–7 checked
those two source arguments, including coalescing ages. Formal coverage
is tracked separately.

## 追加锚（本行以下为增补区）

## 11. Pre-seed masking of cubic and quintic heat contrasts

Use the full fixed-parameter native experiment of [Zero-net control and heat spectral inversion](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md), §§38–40. Both permissible label conventions are included, with masses in $[m_0,H]$, $0\le m_0\le H$, and the three gain bounds proportional to the endpoint's own mass. The common center (38.4) is taken in the relative interior when $m_0=H$. Write $R_r$ for the minimax absolute loss with hard cap $r$ and $R_\infty$ for the whole-record value. The adversary can choose a complete deterministic error curve of norm at most $\delta$ at each fixed input before the learner's independent seed. Every repeat returns the same value. In the known-label convention the two endpoints of every lower bound lie in the component $(i_0,i_0)$ for the given label $i_0$. In the unknown-label convention the endpoint labels belong to the hidden input.

**Lemma 11.1 (Residual-dependent transcript comparison).** Let $r\in\{3,5\}$. Fix two base endpoints with their deterministic bounded errors. Suppose the normalized difference $F(s)$ of their two error-perturbed records at $t=Ts$ has $\|F\|_{C^{r-1}[0,1]}\le BT^r z$ for some $z\ge0$. At either endpoint assume the physical nuisance perturbations $\sum_{j<r} Z_j R e_j$ of (38.6), implemented in its native coordinates, are feasible on $\|Z\|\le k\eta$ for fixed $k>0$ and $\eta>0$. For sufficiently small $T>0$, $R_r$ is at least the oriented half-gap of the two base targets minus $CTz/\eta$. Here $C$ depends on the fixed graph, prior scale factor $k$, derivative bound $B$ and target interval.

For the proof, at each endpoint use the Gaussian with covariance $(k\eta)^2 I_r$ restricted to the ball of radius $k\eta$. The errors stay fixed while drawing the latent coefficients. The response directions have $h_j(t)=t^j+t^6u_j(t)$ for fixed analytic $u_j$, shared by both labels through the native reflection. For a list of at most $r$ distinct normalized ages, extend it to $r$ distinct nodes and apply the Newton divided differences of orders $0,\ldots,r-1$. The scaled columns differ from $s^j$ by $O(T^{6-j})$ in $C^{r-1}[0,1]$. Their Newton matrix therefore differs uniformly by $O(T)$ from the divided-difference matrix of the powers $s^j$. That matrix is upper triangular with diagonal one and uniformly bounded entries. The norm of the divided-difference vector of $F$ is $O(T^r z)$ by the derivative bound, even for clustered nodes. Undoing the scaling gives an interpolating coefficient shift of norm at most $CTz$. The minimum-norm solution on the original list obeys the same bound.

For the unconditioned Gaussians, fix the seed and a numerical prefix. Write $A$ for the preceding nuisance rows, $y$ for the readings and $g_i$ for their error-perturbed base values in endpoint $i\in\{0,1\}$. The latent posterior has mean $A^\dagger(y-g_i)$ and covariance $(k\eta)^2 P_{\ker A}$. This follows by induction by conditioning on one row, which is deterministic given the seed and prefix. Let $a^\top$ be the next row and let $d$ interpolate the differences of the two error-perturbed bases on the current prefix and this next age. Thus $Ad=g_0-g_1$, and the base difference at the next age is $a^\top d$. The predictive mean difference is

$$
a^\top d-a^\top A^\dagger Ad=a^\top P_{\ker A}d.
$$

The common predictive variance is $(k\eta)^2\|P_{\ker A} a\|^2$. A dependent row gives the same point mass, including at a repeated age. At an independent row the conditional relative entropy of the two Gaussian readings is at most $\|d\|^2/(2(k\eta)^2)\le C(Tz/\eta)^2$. The bound is uniform over all numerical prefixes and the Borel rule for the next age. With at most $r$ rows, the entropy chain rule and Pinsker's inequality give total variation at most $CTz/\eta$ including the common independent seed. A stopping decision is deterministic given this seed and prefix, so the same argument applies with dummy symbols after stopping.

Append an independent standard Gaussian vector to each terminal transcript. Under either law, reconstruct the latent coefficients by adding the minimum-norm conditional mean to $k\eta$ times that vector projected onto the terminal null space. At a common augmented transcript the reconstructions differ by the terminal coefficient shift. Their cutoff indicators can disagree only when the norm of the first reconstruction lies within $CTz$ of $k\eta$. The unconditional first reconstruction has the original Gaussian law, so the shell probability is at most $CTz/\eta$ by the bounded density of the normalized radius. Restricting both augmented measures to their respective cutoffs thus costs at most the unconditioned variation bound plus this shell bound. Dividing by the common constant cutoff probability and discarding the appended vector gives the same order of variation for the physical priors.

Under the centered truncated laws let $\theta_i$ denote the random target, with mean equal to the base target $\theta_i^0$. Clip the output $W$ into the common target interval of length $M_x$. If $\theta_0^0\ge\theta_1^0$, use $|W-\theta_0|\ge\theta_0-W$ and $|W-\theta_1|\ge W-\theta_1$ in the two respective expectations. Their half-sum is at least

$$
\frac{\theta_0^0-\theta_1^0}{2}
-\frac{\mathbb E_0 W-\mathbb E_1 W}{2}
\ \ge\ \frac{\theta_0^0-\theta_1^0}{2}-\frac{M_x}{2}\operatorname{TV}.
$$

The supremum over individual physical inputs dominates this average. $\square$

For both applications, write $G$ for the unperturbed base contrast on $[0,T]$. Use opposite errors $-\lambda G/2,+\lambda G/2$ with $\lambda=\min\{1,2\delta/\|G\|_\infty\}$, taking $\lambda=1$ when $G=0$. These analytic errors have norm at most $\delta$ and give contrast $(1-\lambda)G$. They are functions fixed by the base pair and horizon, independently of the Gaussian coefficients and the sampling policy.

## 12. The three-query gap near cubic saturation

**Theorem 12.1 (Cubic saturation approach).** In the notation of (38.9) and (38.14), suppose $c_{\rm sat}>0$. Choose $\varepsilon_0>0$ and $\Lambda>0$ from (38.15). Put $\varepsilon=c_{\rm sat}-\delta/T^3\in[0,\varepsilon_0]$, with $\varepsilon_0<c_{\rm sat}/2$. Uniformly for small $T>0$,

$$
D-C\bigl(T+\sqrt{T(\varepsilon+T)}\bigr)\le R_3(T,\delta)\le D+CT .
$$

For $B=R_\infty(T,\delta)$ or $B=\mathcal R_{S_4}(T,\delta)$ with $S_4=\{0,T/4,3T/4,T\}$, the gap satisfies
$$
\Lambda\varepsilon-C\bigl(T+\sqrt{T(\varepsilon+T)}\bigr)
 \le R_3(T,\delta)-B\le \Lambda\varepsilon+CT .
$$
In particular the gap is asymptotic to $\Lambda\varepsilon$ whenever $\varepsilon/T\to\infty$.

Choose the maximizing native endpoint pair with oriented half-gap $D$, three vanishing lower jets and $|\ell_3|=64c_{\rm sat}$, which exists by (38.14) and the native gain intervals of (38.8). Mix both endpoints toward the common center by $AT+\eta$. With $l$ the contracted cubic jet, use the zero-mass right inverse at one endpoint to prescribe the Taylor polynomial in (38.12), $T^3 l C_3(2s-1)/32$. Only the lower three jets change and their changes have sizes $O(T^3),O(T^2),O(T)$. Each nonconstant native affine inequality gains at least $a(AT+\eta)$ slack for a fixed $a>0$, by taking the minimum slack of the common center. The fixed linear inverse bounds the repair's change to each inequality by $bT$ with $b$ independent of $A$ while $AT+\eta\le1$. Taking $Aa\ge b$ leaves at least $a\eta$ slack at both endpoints, which contains the nuisance ball for small fixed $k$. The inverse directions preserve mass, so this works also at fixed mass. All quantities are uniformly controlled in the given compact physical parameter polytopes. The half-target gap is at least $D-C(T+\eta)$.

Analytic Taylor bounds in normalized time give $\|G(T\,\cdot)\|_{C^2}=O(T^3)$ and $\|G\|_\infty\le 2c_{\rm sat}T^3+O(T^4)$. If the residual after masking is nonzero, its multiplier is bounded by $(\|G\|_\infty-2\delta)/(2\delta)\le C(\varepsilon+T)$ since $\delta/T^3\ge c_{\rm sat}/2$. The zero residual obeys the same $C^2$ bound. Apply Lemma 11.1 with $z=\varepsilon+T$ and $\eta=\sqrt{T(\varepsilon+T)}$. This proves the stated lower bound. The upper bounds and affine gap then follow from (38.10) and (38.15). $\square$

## 13. The five-query gap at the physical six-contact threshold

**Theorem 13.1 (Quintic saturation approach).** Use the actual physical reach $\delta_{\rm phys}(T)$ and six-contact weights $\nu_T$ of §39. For $0\le\delta\le\delta_{\rm phys}(T)$ let $\xi=(\delta_{\rm phys}(T)-\delta)/T^5$. Uniformly for small $T>0$,
$$
\begin{aligned}
T^5\|\nu_T\|_{\rm TV}\xi-C\sqrt{T\xi}
 &\le R_5(T,\delta)-R_6(T,\delta)\\
 &\le T^5\|\nu_T\|_{\rm TV}\xi+CT .
\end{aligned}
$$
Here $R_6=R_\infty=\delta\|\nu_T\|_{\rm TV}$, and the gap is asymptotic to $512\kappa\,\xi$ whenever $\xi/T\to\infty$.

At the physical reach an attaining native pair has contrast $2\delta_{\rm phys}(T)\widehat r_T$ and oriented half-target gap $\delta_{\rm phys}(T)\|\nu_T\|_{\rm TV}$. Equations (39.7)–(39.10) give the normalized $C^4$ bound on $\widehat r_T(Ts)$, with supremum norm one. Contract the complete pair by $\eta>0$ and mask its signal. The remaining contrast is
$$
2\big[(1-\eta)\delta_{\rm phys}(T)-\delta\big]_+\,\widehat r_T .
$$
It has normalized $C^4$ norm at most $CT^5\xi$. Contraction provides the required nuisance slack without any jet correction. Its target loss is $O(\eta)$ by (39.2) and (39.13). Since $0\le\xi\le c_5+O(T)$ by (39.13), the contraction $\eta=\sqrt{T\xi}$ is less than one for small $T$. For $\xi>0$, Lemma 11.1 with this choice proves the lower bound after subtracting the exact six-age risk. At $\xi=0$ monotonicity under an increased cap gives the zero lower bound.

For the upper bound choose five distinct fixed fractions of $[0,T]$. A compatible native chord has values bounded by $2\delta=O(T^5)$ at all five points. Taylor expansion at zero and inversion of the fixed normalized Vandermonde matrix bound jets $j=0,\ldots,4$ by $O(T^{5-j})$. Contract the endpoints by $AT$ and correct all five jets to zero with the zero-mass inverse, at cost $O(T)$ to the target and within the native slack. Equation (39.12) bounds the repaired half-gap by $D_5$. Hence the five-age compatible-range midpoint has risk at most $D_5+O(T)$. The identity $\delta_{\rm phys}(T)\|\nu_T\|_{\rm TV}=D_5+O(T)$ follows from (39.2) and (39.13), giving the claimed upper bound. $\square$

## 14. Boundary heat observations with balanced influx

**Corollary 14.1 (Transfer to prepared metric-graph states).** For the graph and positive lift in §§2 and 6 of this volume, the conclusions of Theorems 12.1 and 13.1 apply to observations at the driven tip on the prepared nonnegative states $E_i p$, with the same native gain bounds and target $a_i(v_p,w_x)=x^\top p$. The drive may be smooth, nonzero and of zero integrated conormal influx.

The lift intertwines the passive diffusion with the finite heat flow on every prepared state and preserves its mass. The common inverse admittance of §6 gives the same known response $r_V$ at the observed tip in both labels. For any Borel stopped sampling rule, adding or subtracting $r_V$ age by age gives a policy in the other experiment with identical target loss, query cap and randomization. Each pre-seed error curve is unchanged under the correspondence, and repeat readings still agree. The integrated mass identity gives zero terminal mass change from the drive. Thus the comparisons and attaining designs transfer with the same risks. $\square$

The author proof refines the fixed-parameter estimates of the parent volume, §§38–40. An independent GPT Pro review checked the two scaling calculations and requested explicit prefix-wise Gaussian conditioning and quantitative native slack, given in §§11–12. The $O(T)$ windows around the normalized thresholds remain open in general. Formal coverage is pending.

## 追加锚（本行以下为增补区）

## 15. Critical relative windows for a known four-vertex label


Fix a known label in the native experiment of [Zero-net control and heat spectral inversion](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md), §§38–39. All graph and physical bounds are
fixed. Thus

$$

 \mathcal A=\{(p,\alpha):p\geq0,\ m=\mathbf1^\top p\in[m_0,H],\quad
 0\leq\alpha_j\leq\epsilon_jm\ (j=0,1),\quad |\alpha_2|\leq\rho m\},

$$

where $H>0$, $0\leq m_0\leq H$, and all three gain widths are positive.
The signal is $f_\theta(t)=e_0^\top e^{-tL}p+ \alpha_0+\alpha_1t+\alpha_2t^2$ and the target is
$X(\theta)=(-3,0,1,2)p/\sqrt{14}$. Each complete Borel error curve of
norm at most $\delta$ is fixed before the independent private seed.
Every query age lies in $[0,T]$, and repeats return the same value.
Write $R_5^{\rm fix}$ for the infimum over deterministic sets of at most
five ages, chosen before that seed, with arbitrary Borel processing.
Write $R_5$ for arbitrary Borel causal policies of pathwise cap five,
including private randomization, repeats and stopping.

Use the exact threshold and alternant from §39:

$$

 \delta_* =\delta_{\rm phys}(T),\quad
 D_* =\delta_*\|\nu_T\|_{\mathrm{TV}}=D_5+O(T),\quad
 a=1-\delta/\delta_*\in[0,1].

$$

Here $R_\infty=(1-a)D_*$ and $D_5>0$ is the native first-five-jet
width, not a width in an unrestricted calibration model.

### 15.1. Uniform fixed-design critical coefficient

**Theorem 15.1 (Uniform fixed-design critical coefficient).**
There are $C,T_0>0$, depending only on the fixed native parameters,
such that, for $0<T<T_0$ and $0\leq a\leq1$,

$$

 a(D_*-CT)\leq R_5^{\rm fix}-R_\infty\leq aD_* .             \tag{15.1}

$$

The lower bound holds for every deterministic design with at most five
ages, with the same constant, including clustered and repeated ages.
Consequently, whenever $a(T)/T\to\lambda\in[0,\infty)$,

$$

 \frac{R_5^{\rm fix}-R_\infty}{T}\longrightarrow\lambda D_5. \tag{15.2}

$$

For $a\leq\Lambda T$ the error from $aD_*$ in (15.1) is $O_\Lambda(T^2)$.
For all sufficiently small $T$, the infimum is strictly separated from
the whole-record value at every $\delta<\delta_*$.

Proof.
Let $J$ denote the six Taylor coefficients, $K=J(\mathcal A-\mathcal A)$,
and $\mathcal L$ the target functional in these coordinates. The native
zero-mass inverse gives $h_j(t)=t^j+O(t^6)$, with
$\mathcal L(h_0)=\mathcal L(h_1)=\mathcal L(h_2)=0$ and
$\mathcal L(h_5)=\kappa>0$. The normalized functions
$T^{-j}h_j(Ts)$ converge to $s^j$ in every fixed derivative norm.
Evaluation at six fixed fractions therefore gives the uniform bound

$$

 \|g(T\,\cdot)\|_{C^4[0,1]}\leq C\|g\|_{[0,T]}
 \qquad(g\in\mathcal S).                                  \tag{15.3}

$$

For any at most five distinct ages, extend the list to five distinct
nodes and apply Newton divided differences of orders zero through four
to the first five normalized columns. The limiting matrix is triangular
with unit diagonal and a uniformly bounded inverse, even as nodes
coalesce. Derivative bounds control its perturbation uniformly. Thus
the signal $2c\delta_*G_T$, where $G_T$ is the unit alternant, can be
interpolated there by a native zero-mass perturbation of norm

$$

                         O(T|c|).                         \tag{15.4}

$$

Repeated nodes impose no additional equation.

Choose native radial endpoints with contrast $2\delta_*G_T$ and
half-target gap $D_*$. Contract both toward the common native
relative-interior reference by $\eta=ATa$. Every nonconstant defining
inequality gains at least $c_0\eta$ slack; mass equalities are retained.
By (15.4), a perturbation at one endpoint of norm $O(Ta)$ changes the
contrast on the prescribed ages by $-2\delta_*(a-\eta)G_T$.
A fixed sufficiently large $A$ makes this perturbation physical.
The resulting sampled contrast is $2\delta G_T$ and its half-target
gap is at least $D_*-CTa$. Assign the complete analytic errors
$-\delta G_T,+\delta G_T$. The sampled records coincide, independently
of every processing seed. This proves the lower bound in (15.1).

For completeness, the known-label threshold estimator admits a useful
quantitative refinement. Write the facets of $K$ as $g_lz\leq h_l$,
$h_l>0$, and set $z_T=J(2\delta_*G_T)$. Since
$z_T\to\omega e_5$, $\omega=2D_5/\kappa>0$, every facet active for
small $T$ has $g_{l5}>0$, uniformly bounded away from zero among the
finite possible facets. Represent one such $g$ by its unique measure
$\nu_g$ on the six contacts. Uniformly over these choices,

$$

 (\nu_T)_i=\kappa T^{-5}v_i+O(T^{-4}),\qquad
 (\nu_g)_i=g_5T^{-5}v_i+O(T^{-4}),\qquad
 v_i=\prod_{k\ne i}(s_i(0)-s_k(0))^{-1}.

$$

All $v_i\ne0$. Hence

$$

 \alpha=\min_i\frac{(\nu_T)_i}{(\nu_g)_i}
       =\frac\kappa{g_5}+O(T),\qquad
 \mu=\nu_T-\alpha\nu_g

$$

has the retained alternant signs, at most five atoms, and
$\|\mu\|_{\mathrm{TV}}=O(T^{-4})$. Add the midpoint of the residual
$\alpha g$ over the absolute native signal set to $\int Y\,d\mu$.
The width of that residual is $\alpha h_K(g)$, so its error is at most

$$

 \delta\|\mu\|_{\mathrm{TV}}+\frac\alpha2h_K(g)
       =D_*-a\delta_*\|\mu\|_{\mathrm{TV}}\leq D_* .              \tag{15.5}

$$

This is one fixed contact deletion, with possibly further zero weights.
Subtracting $R_\infty$ proves (15.1); (15.2) and strictness follow.
$\square$

The upper bound $R_5\leq D_*$ also follows directly from the inherited
known-label threshold equality and monotonicity in $\delta$. The
$O(T^{-4})$ remaining measure in (15.5) identifies its smaller noise
sensitivity. In particular, without any face reserve,

$$

                  0\leq R_5-R_\infty\leq aD_* .           \tag{15.6}

$$

### 15.2. Native tangent coefficient for separated limiting nodes

**Theorem 15.2 (Native tangent coefficient for separated limiting nodes).**
Let $t_r(T)/T\to s_r$, $r=1,\ldots,5$, with distinct limiting fractions.
Let $g_lz\leq h_l$ range over the actual facets of $K$ active at
$\omega e_5$, and put

$$

 \beta_l=\frac{\lambda_4-\kappa g_{l4}/g_{l5}}2,\qquad
 \phi(b)=\min_l\beta_l b,\qquad
 W_4=\sum_r\left|\prod_{v\ne r}(s_r-s_v)\right|^{-1},

$$



$$

 I_S=\left[-\omega\sum_rs_r-\frac{\omega W_4}{512},
            -\omega\sum_rs_r+\frac{\omega W_4}{512}\right],\qquad
 B_S=\max_{b\in I_S}\phi(b).

$$

Here $\lambda_4=\mathcal L(h_4)$. If $a(T)=\lambda T+o(T)$ with
finite $\lambda\geq0$, the fixed-design risk satisfies

$$

 \mathcal R_S=D_5+TB_S+o(T),\qquad
 \frac{\mathcal R_S-R_\infty}{T}
       \longrightarrow B_S-d_1+\lambda D_5,                \tag{15.7}

$$

where $D_*=D_5+Td_1+O(T^2)$ and
$d_1=\phi(-5\omega/2)$. Only convergence of the node fractions is required.

Proof.
An equivalent native endpoint LP makes attainability explicit. Let

$$

 F=\{w=(\theta_+,\theta_-)\in\mathcal A^2:
             J(w)=\omega e_5\},

$$

and let $C$ be the tangent cone of $\mathcal A^2$ at a relative-interior
point $\bar w$ of $F$. Thus $C$ imposes exactly the native inequalities
active throughout $F$, together with native affine equalities. Then

$$

 B_S=\max\left\{\frac{\lambda_4b+\kappa c}{2}:
 v\in C,\ J_0(v)=\cdots=J_3(v)=0,\ J_4(v)=b,\ J_5(v)=c,
 b\in I_S\right\}.                                      \tag{15.8}

$$

Polyhedral tangent projection gives precisely
$g_{l4}b+g_{l5}c\leq0$, proving the facet form above.

The five separated evaluations imply $J_j=O(T^{5-j})$ for $j<5$.
An active radial facet bounds $J_5\leq\omega+O(T)$, while the first
theorem bounds the optimizing target below by $D_5+O(T)$. Thus
$J_5=\omega+O(T)$. A polyhedral error bound for the fiber $F$ puts an
optimizing endpoint pair within $O(T)$ of $F$. Its bounded difference
quotient belongs, along subsequences, to $C$. The normalized limiting
signal is

$$

 P(s)=\omega s^5+bs^4+\sum_{j=0}^3c_js^j,\qquad
                         |P(s_r)|\leq\omega/512 .         \tag{15.9}

$$

Its fourth divided difference is $\omega\sum_rs_r+b$. The image of
the five independent value intervals in (15.9) is exactly
$[-\omega W_4/512,\omega W_4/512]$. This yields (15.8) as an upper bound.

Conversely fix a feasible $v$ in (15.8) and a polynomial in (15.9).
The pair $\bar w+Tv$ is physical for small $T$. Set

$$

 d(T)=\max_r|t_r(T)/T-s_r|,\qquad
                   \eta(T)=T\sqrt{T+d(T)}=o(T).

$$

Contract this pair toward the common native reference by $\eta(T)$.
It gains physical slack of order $\eta(T)$. Prescribe the lower jets
$T^{5-j}c_j$ for $j<4$. At the actual nodes prescribe values
$2\delta P(s_r)/(\omega/512)$, which obey the exact sample constraints.
Interpolation using jets zero through four corrects the discrepancies
at native cost

$$

 O\bigl(T(T+d(T))+T\eta(T)\bigr)=o(\eta(T)).

$$

All corrections preserve mass and cost $o(T)$ in target. This realizes
every feasible LP value to first order, including boundary value
constraints in (15.9). The compatible-range formula (38.7) proves (15.7).
Finally, the radial alternant has first-order fourth jet
$-5\omega/2$, since its leading coefficients are $512,-1280$.
The radial function of a fixed polytope is a finite minimum of analytic
facet quotients along this analytic ray. It has a one-sided analytic
branch for small positive $T$, giving the stated expansion and $d_1$.
$\square$

For the Chebyshev contacts with $T$ deleted,
$I_S=[-5\omega/2,-3\omega/2]$; with zero deleted,
$I_S=[-7\omega/2,-5\omega/2]$. An interior deletion puts
$-5\omega/2$ strictly inside $I_S$. Therefore deletion has no first-order
penalty exactly when $\max_{I_S}\phi=\phi(-5\omega/2)$. For a unique
active facet with $\beta<0$, deleting $T$ passes this test and every
interior deletion has positive penalty. It is also an exact threshold
deletion for small $T$: the contact ratios obey

$$

 \frac{(\nu_T)_i}{(\nu_g)_i}
 =\frac\kappa{g_5}+\frac{2\beta}{g_5}T(s_i(0)-3)+O(T^2),

$$

so their unique minimum is at $s_5=1$. A vanishing $\beta$ requires
higher-order analysis.

### 15.3. Causal coefficient under a uniform physical face reserve

**Theorem 15.3 (Causal coefficient under a uniform physical face reserve).**
Suppose radial endpoints can be chosen with native linear maps
$B_+,B_-:\mathbb R^5\to\mathbb R^7$ such that, uniformly for small $T$,
both $\theta_\sigma+B_\sigma Z$ are physical for $\|Z\|\leq r_*>0$,
and their signal increments are the same
$\sum_{j=0}^4Z_jH_j(t)$. Assume the first five jets of the $H_j$ are
the identity, $H_j(t)=t^j+O(t^5)$, with uniformly bounded analytic
remainders and native maps. The radius $r_*$ is independent of $T$.
Then for some fixed $K$,

$$

 a(D_*-KT)\leq R_5-R_\infty\leq aD_* .                   \tag{15.10}

$$

Hence (15.2) and strict separation for every $\delta<\delta_*$ hold for
the full private-seed causal class under this reserve hypothesis.

Proof.
At the uncontracted endpoints fix errors $\mp\delta G_T$ and draw
$Z\sim N(0,r_*^2I_5)$ conditioned on $\|Z\|\leq r_*$. These are complete
physical input laws independent of the policy seed. Their base observed
contrast is $2a\delta_*G_T$, whose normalized $C^4$ norm is $O(aT^5)$.
The divided-difference argument gives, on every at most five-age list,
an interpolating common-nuisance shift of norm at most $CaT$.

First omit the cutoff. At a fixed seed and numerical prefix let $A$ be
the preceding nuisance-row matrix. Sequential Gaussian conditioning
gives covariance $r_*^2P_{\ker A}$ and mean $A^\dagger(y-f_\sigma)$.
For the next row $v$, interpolate the base contrast on this prefix and
this next age by $d$, $\|d\|\leq CaT$. The predictive mean discrepancy
is $vP_{\ker A}d$ and the common variance is
$r_*^2\|vP_{\ker A}\|^2$. A dependent row gives equal point masses.
The entropy chain rule over at most five innovations gives transcript
variation $O(aT/r_*)$, also including the independent seed. Stopped
paths are padded with dummy symbols. Only past numerical responses
determine a next age; no future conditioning is used.

For truncation append an independent standard Gaussian vector $\xi$.
The posterior reconstructions
$A^\dagger(y-f_\sigma)+r_*P_{\ker A}\xi$ have their original Gaussian
marginals and differ on a common augmented transcript by at most $CaT$.
Their radius-$r_*$ cutoff events can disagree only in a Gaussian radial
shell of width $CaT$, of probability $O(aT/r_*)$. Restrict and divide
by the common fixed positive cutoff probability, then discard $\xi$.
The same variation bound holds for the physical priors, without a
constant tail loss.

Clip any output $W$ to $[-3H/\sqrt{14},2H/\sqrt{14}]$. Centering of
the cutoff preserves the two base target means. The inequalities
$|W-X_+|\geq X_+-W$, $|W-X_-|\geq W-X_-$ bound equal-prior risk below
by $D_*$ minus half the target interval length times transcript
variation. Hence $R_5\geq D_*-KaT$. Combine with (15.6).
No actual input or error is chosen after observing the seed.
$\square$

### 15.4. Physical reserve and its opposite positivity face

**Proposition 15.4 (Physical reserve and its opposite positivity face).**
Take the actual plus graph with $M=256$, $\gamma=1$, $q=1/256$,
$H=m_0=1$, and $\epsilon_1=\rho=1/20$. Let $R$ be the native centered
six-jet inverse and $y_5$ its fifth temperature column in vertex
coordinates. The following two regimes occur.

(i) If $\epsilon_0=10^{-6}$, the unique limiting radial facet is
$\Delta\alpha_0\leq\epsilon_0$. Both temperatures can be strictly
positive with all other gain constraints strict. Fixing mass and offset
leaves the same five directions at both endpoints: three centered
temperatures, slope and quadratic gain. Their first-five-jet determinant
is exactly

$$

                 -\frac{26992344809373697\sqrt3}{211106232532992}\ne0.

$$

Thus a fixed physical radius exists and (15.10) applies. Here
$D_5\simeq0.00639977647295$ and $\beta\simeq-0.456510335601$.

(ii) If $\epsilon_0=1/20$, the unique limiting radial facet is
$d_2+d_3\leq1$. The temperatures are exactly
$p_+=\omega y_5^+$ and $p_-=\omega y_5^-$, supported respectively on
$\{2,3\}$ and $\{0,1\}$; all gain facets may be strict. Each minimal
native endpoint face has dimension four. Their analytic signal tangent
spaces have intersection exactly the three calibration polynomials.
Here $D_5\simeq0.267216493197$ and
$\beta\simeq-0.0000437809644093$. The fixed-design coefficient still
holds and $T$ is exactly deletable at the threshold for small $T$.

Proof.
At fixed mass one the exact chord inequalities are
$\sum_{i\in S}d_i\leq1$ for every nonempty proper vertex subset,
$|\Delta\alpha_0|\leq\epsilon_0$,
$|\Delta\alpha_1|\leq1/20$, $|\Delta\alpha_2|\leq1/10$.
Their converse lift is
$p_+=d^++r\mathbf1$, $p_-=d^-+r\mathbf1$,
$r=(1-\sum d_i^+)/4$, with gains in their original intervals.
Substitution of the algebraic inverse of (38.1), (38.5) gives the stated
unique facets, strict remaining inequalities, determinant and slope
signs. All these comparisons are exact algebraic signs in the accompanying
replay; their strictness persists for small $T$.

In (ii), each temperature tangent has dimension one. Equality of two
face signal increments forces their heat difference to be a quadratic
polynomial. Independence of the three positive exponential modes and
the calibration polynomials forces the centered temperature difference
to vanish. The disjoint support tangents then intersect only at zero.
Both signal face spaces have rank four, their union rank five, and
their intersection rank three. More generally, a physical law with
mean at either endpoint is supported in every active face: each
nonnegative affine slack has expectation zero. Therefore a centered,
mean-preserving physical prior there cannot supply five common nuisance
directions, even if it is nonsymmetric.
$\square$

### 15.5. A genuine positive-width mass slab with the same causal reserve

Keep the actual plus graph of Proposition 15.4, $H=1$,
$\epsilon_0=10^{-6}$ and $\epsilon_1=\rho=1/20$, and set exactly

$$

m_0=\frac{999999}{1000000}<H,\qquad w=H-m_0=10^{-6}.

$$

The jet normal $g(z)=(Rz)_{\mathrm{gain},0}$ reads
$m/4+\alpha_0$ on an individual absolute signal. Its exact global
support over the native chord set is therefore

$$

h_K(g)=H(1/4+\epsilon_0)-m_0/4
      =w/4+\epsilon_0H=\frac{1}{800000}.\tag{15.11}

$$

At zero horizon put $\omega=h_K(g)/(D_5^{\mathrm{gain}})_0$,
where $D_5^{\mathrm{gain}}=R_{\mathrm{gain}}e_5$ is the gain part
of the inverse's fifth column, distinct from the scalar minimax width $D_5$.
At positive $T$ put $u_T=T^5J(G_T)$ and take the scaled radial amplitude
$h_K(g)/(g^\top u_T)$. For the resulting ray jet vector $z$, write
$y=B(Rz)_{\mathrm{temp}}$, $\Delta_1=(Rz)_{\mathrm{gain},1}$,
and $\Delta_2=(Rz)_{\mathrm{gain},2}$. Here $B$ is the centered
orthonormal vertex basis of the native plus graph. The global supporting
bound is attained by the following native endpoints:

$$

\begin{aligned}
p_+&=H\mathbf1/4+y/2,&p_-&=m_0\mathbf1/4-y/2,\\
\alpha_0^+&=\epsilon_0H,&\alpha_0^-&=0,\\
\alpha_1^+&=\epsilon_1m_0/2+\Delta_1/2,
&\alpha_1^-&=\epsilon_1m_0/2-\Delta_1/2,\\
\alpha_2^+&=\Delta_2/2,&\alpha_2^-&=-\Delta_2/2.
\end{aligned}\tag{15.12}

$$

Their masses are exactly $H$ and $m_0$. The actual offset difference is
$(Rz)_{\mathrm{gain},0}-w/4=\epsilon_0H$, as required by those unequal
masses. All temperatures, slope bounds and quadratic bounds have strict
limiting slack, by substitution in the exact native inverse. Continuity
retains it for small positive $T$. Thus (15.11)–(15.12) attain the global
supporting bound and certify the actual radial optimum; no free offset
budget or relaxed projected polytope is used.

At each endpoint keep its own mass and offset fixed and vary centered
temperature, slope and quadratic coefficient. These are the same five
signal directions as in Proposition 15.4(i), with the same nonsingular
first-five-jet matrix. Their other native slacks have positive limits,
so they contain a uniform positive native ball. Theorem 15.3 therefore
applies to arbitrary private-seed causal policies in this genuine mass
interval. Here $D_5$ is exactly $5/4$ of its value in Proposition 15.4(i),
approximately $0.00799972059118$. The low endpoint's slope and quadratic
budgets are $\epsilon_1m_0$ and $\rho m_0$; the high endpoint's larger
budgets are not substituted for them.

### 15.6. Transfer, provenance and the remaining causal scope

These results concern bounded ages and uniform physical radii for fixed
positive graph parameters. Without the stated reserve, the general
known-label causal conclusion at $a/T\to\lambda$ is only

$$

 0\leq\liminf\frac{R_5-R_\infty}{T}
 \leq\limsup\frac{R_5-R_\infty}{T}\leq\lambda D_5.

$$

The opposite positivity face obstructs this prior construction; it does
not disprove a general causal critical coefficient. Unknown-label
nonconvex chord unions and queries outside $[0,T]$ are not covered.

For prepared positive metric-graph experiments to which §14 applies,
its exact policy correspondence transfers these known-label results:
adding or subtracting the same known response at every queried age
preserves target loss, query cap, private randomization, stopping,
the complete pre-seed error curves and repeated readings. The native
physical parameter set and each endpoint's mass-coupled gain bounds
are retained. The face-reserve hypothesis is retained whenever the
arbitrary-causal coefficient is transferred.

The author supplied the proof and native physical examples, including
the exact unequal-mass lift in §15.5. An independent mathematical audit
checked the uniform fixed-age estimates, slow-node tangent attainability,
prefix-wise Gaussian conditioning and truncation, and physical face
ranks, and supplied the publication section converted here from TeX.
The audited Theory pin was `932f45733072b5bcb6d5e967d68369e893883c43`;
both parent manuscripts are byte-identical at
`fcf90aeb295cc0872ced612515756ed21bfa6052`. The native model, alternant, threshold, compatible-range
formula and Gaussian comparison machinery are inherited from parent
§§38–39 and this volume §§11–14. The additions are the uniform
fixed-design critical estimate, quantitative normal cancellation,
native tangent LP and reserve-conditional causal specialization.
Exact algebraic and high-precision finite diagnostics corroborate
the fixtures; the continuum and arbitrary-causal quantifiers follow
from the ordinary proofs. No Lean/kernel or official formal acceptance
is asserted.

### 15.7. Portable exact algebra for the physical examples

This is the exact algebraic-sign function of the audited native replay,
unchanged, with only imports, assertion helper and output wrapper.
Run with Python 3 and SymPy. It checks the physical radial facets,
strict remaining inequalities, both tangent-slope signs, the common
five-jet determinant and the unequal-mass native slack. It does not
certify continuum or arbitrary-causal quantifiers; the preceding
ordinary proofs supply those. No repository or external file is read
and no file is written. The exact matrices $J$ and $B$ are also the
definitions of the centered plus graph $L=BJB^	op$ used above.

```python
import itertools
import json

def check(condition, label):
    assert condition, label

def exact_algebra():
    import sympy as s
    rt=s.sqrt
    J=s.Matrix([[32,-rt(2),0],[-rt(2),s.Rational(63,2),s.Rational(1,256)],
                [0,s.Rational(1,256),s.Rational(65,2)]])
    B=s.Matrix([[3/rt(12),0,0],[-1/rt(12),1/rt(6),-1/rt(2)],
                [-1/rt(12),-2/rt(6),0],[-1/rt(12),1/rt(6),1/rt(2)]])
    jet=s.zeros(6)
    for j in range(6):
        jet[j,:3]=rt(3)/2*((-J)**j)[0,:]/s.factorial(j)
        if j<3:jet[j,j+3]=1
    R=jet.inv()
    x=s.Matrix([-3,0,1,2])/rt(14)
    target=x.T*B*R[:3,:]
    yo=B*R[:3,5]
    g=(B[2,:]+B[3,:])*R[:3,:]
    beta=s.simplify((target[4]-target[5]*g[4]/g[5])/2)
    bo=s.simplify((target[4]-target[5]*R[3,4]/R[3,5])/2)
    W=jet[:5,:3].row_join(s.Matrix([[0,0],[1,0],[0,1],[0,0],[0,0]]))
    determinant=s.simplify(W.det())
    check(beta.is_negative is True,'exact positivity-facet tangent slope sign')
    check(bo.is_negative is True,'exact offset-facet tangent slope sign')
    check(determinant.is_negative is True,'exact common-five-direction jet determinant')
    # Exact algebraic comparisons establish which original native facet is first.
    for eps0,kind in [(s.Rational(1,20),'positivity'),(s.Rational(1,10**6),'offset')]:
        if kind=='positivity': omega=s.simplify(1/(yo[2]+yo[3]))
        else: omega=s.simplify(eps0/R[3,5])
        for S in itertools.chain.from_iterable(itertools.combinations(range(4),n) for n in range(1,4)):
            slack=s.simplify(1-omega*sum(yo[i] for i in S))
            if kind=='positivity' and S==(2,3):
                check(slack==0,'exact active positivity facet')
            else:
                check(slack.is_positive is True,'exact strict native temperature facet')
        for j,width in [(3,eps0),(4,s.Rational(1,20)),(5,s.Rational(1,10))]:
            slack=s.simplify(width-omega*s.Abs(R[j,5]))
            if kind=='offset' and j==3:
                check(slack==0,'exact active offset facet')
            else:
                check(slack.is_positive is True,'exact strict original gain widths')
    slab_m0=s.Rational(999999,10**6)
    slab_eps0=s.Rational(1,10**6)
    slab_omega=s.simplify(((1-slab_m0)/4+slab_eps0)/R[3,5])
    for sign,mass in [(1,s.Integer(1)),(-1,slab_m0)]:
        for yi in yo:
            check(s.simplify(mass/4+sign*slab_omega*yi/2).is_positive is True,
                  'exact strictly positive temperatures in genuine mass slab')
    for j,width in [(4,slab_m0/s.Integer(20)),(5,slab_m0/s.Integer(10))]:
        check(s.simplify(width-slab_omega*s.Abs(R[j,5])).is_positive is True,
              'exact strict mass-coupled slab gain slack')
    return {'status':'passed','method':'exact SymPy algebraic signs, no floating comparison',
            'positivity_beta_exact':str(beta),'offset_beta_exact':str(bo),
            'common_five_direction_jet_determinant_exact':str(determinant)}


print(json.dumps(exact_algebra(), indent=2))
```

## 追加锚（本行以下为增补区）
