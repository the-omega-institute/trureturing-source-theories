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

## 16. Exact four-read recovery on a native positivity and mass face

This append uses a new fixed parameter window in the original physical
four-vertex quadratic-calibration experiment. Its immutable baseline is
Theory `013b719c03379627d4afb6152c666f40ed6ed67f`, specifically
[parent §§27–29 and §§38–40](https://github.com/the-omega-institute/trureturing-source-theories/blob/013b719c03379627d4afb6152c666f40ed6ed67f/docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md).
All earlier sections of this volume keep their own parameter conventions.
The present face has both masses at their upper bound and temperatures
on native positivity boundaries. It is outside the strict reserve of
parent §27. The cubic limits and the pre-seed Gaussian method are inherited;
the addition is an attained exact finite-time certificate on this face.

Write $b=e_0$, $x=(-3,0,1,2)^\top/\sqrt{14}$,
$u=(0,1,-2,1)^\top/\sqrt6$ and $U=I-2uu^\top$. The plus graph is the
original unit-capacity graph with $M=256$, $\gamma=1$ and
$q=\sqrt3/1024$; its explicit Laplacian is (18.1) below, and
$L_-=UL_+U$. The reflection fixes $b,x,\mathbf1$ and need not preserve
nonnegative coordinates. A native input in label $i$ consists of

$$
\begin{gathered}
p\ge0,\qquad m=\mathbf1^\top p\in[m_0,1],\qquad
0\le\alpha_0\le m/20,\qquad
0\le\alpha_1\le m/10000,\qquad |\alpha_2|\le m/20,\\
Y(t)=b^\top e^{-tL_i}p+\alpha_0+\alpha_1t+\alpha_2t^2+e(t),
\quad 0\le t\le T,\quad e\text{ Borel},\quad |e(t)|\le\delta.
\tag{16.1}
\end{gathered}
$$

For $\ell=+$ the label is known to be plus; for $\ell=?$ it is unknown
in $\{+,-\}$. Let $R_N^\ell$ be the infimum, over all jointly Borel
causal policies with pathwise query cap $N$ and Borel terminal estimates,
of the supremum over fixed admissible inputs in (16.1) of expected
absolute error for $x^\top p$. Expectation is over the policy's independent
private seed, which includes any terminal randomization. Ages in $[0,T]$
may depend on the seed and preceding replies; repetitions and early
stopping are allowed. A repeat returns the same record value. The
complete native parameter, label and single error curve are fixed before
the seed. There is no fresh independent observation noise. Let
$R_\infty^\ell$ denote the corresponding whole-record risk; the proofs
give explicit finite-data upper bounds and indistinguishable whole
records, so need no extra convention for uncountable record access.

**Theorem 16.1 (Exact native four-read value and private-seed cap-three gap).**
For the actual experiment (16.1), put

$$
I=[1/20000,1/10000],\qquad
B(c)=\frac{104857600c}{2093347843}
       +\frac{2009552547934699}{2009613929280000},\qquad
g=\frac{262144}{52333696075\sqrt{14}}>0.
\tag{16.2}
$$

There exist $T_0>0$ and $C<\infty$ such that, simultaneously for every
$m_0\in[0,1]$, $c\in I$, $0<T<T_0$, $\delta=cT^3$ and integer $N\ge4$,

$$
\begin{aligned}
R_N^+(T,\delta)=R_\infty^+(T,\delta)
 &=R_N^?(T,\delta)=R_\infty^?(T,\delta)=r(T,c),\\
\left|\sqrt{14}\,r(T,c)-B(c)\right|&\le CT,\\
R_3^\ell(T,cT^3)-r(T,c)&\ge g-C\sqrt T,
\qquad \ell\in\{+,?\}.
\tag{16.3}
\end{aligned}
$$

The exact $r(T,c)$ is specified by the attained native chord and dual
in (19.1)–(19.4). Four deterministic ages
$(0,Ts_1(T,c),Ts_2(T,c),T)$ attain it, with
$(s_1,s_2)=(1/4,3/4)+O(T)$ uniformly in $c$. After reducing $T_0$ if
necessary, every causal policy of cap at most three has strictly larger
worst-fixed-input expected loss, including all private randomized Borel
policies with repeats and stopping. Thus four is the minimum hard cap.
The whole-record lower alternatives and their complete analytic error
curves are chosen before the seed. Every finite deterministic design
omitting one of the four contacts has strictly larger risk. This includes,
for small $T$, designs whose normalized ages tend to the six degree-five
Chebyshev extrema. No numerical value of $T_0$ is asserted.

Proof. Sections 17–20 construct and certify the exact value. Section 21
proves the uniform lower bound for the actual private-seed policy class.
All upper bounds hold on the largest mass slab $m_0=0$, while all lower
pairs and priors have mass one and therefore remain admissible at
$m_0=1$. This proves the stated common uniformity in the mass bound.

## 17. A regular physical-face continuation criterion

Use the six-dimensional signal space $\mathcal S$ and target functional
$\mathcal L$ of pinned parent §38. Thus $\ell_j$ is the $j$th Taylor
coefficient and
$\mathcal S=\operatorname{span}\{1,t,t^2,e^{-\mu_1t},e^{-\mu_2t},e^{-\mu_3t}\}$,
with three distinct positive physical rates. For a known label let $K$
be its actual compact convex signal chord polytope, retaining all native
mass-dependent calibration constraints. It is full dimensional in
$\mathcal S$, including at fixed mass, by the zero-mass six-jet inverse.

**Proposition 17.1 (Continuation from a regular exposed cubic face).**
Suppose $F$ is a four-dimensional exposed face of $K$ with the following
properties. The first-four-jet map is an isomorphism on its tangent
space. For every $c$ in a compact positive interval $I$, the unique
$g_c\in\operatorname{aff}F$ with jets $(0,0,0,64c)$ belongs to
$\operatorname{relint}F$. On the tangent write
$\mathcal L=\sum_{j=0}^3a_j\ell_j$, where $a_3>0$, and suppose
$n_0=\mathcal L-\sum_{j=0}^3a_j\ell_j$ lies in
$\operatorname{relint}N_K(F)$. Then for all sufficiently small $T>0$,
uniformly in $c\in I$, four fixed ages near
$(0,T/4,3T/4,T)$ attain the exact whole-record minimax risk at
$\delta=cT^3$. Every fixed finite design missing a contact is strictly
suboptimal. All relative interiors use the actual affine spans.

Proof. Let $H_j$ be the four tangent signals with first-four-jet vectors
$e_j$, and let $g_{\rm ref}\in\operatorname{aff}F$ have those jets zero.
Set $G_j(T,s)=T^{-j}H_j(Ts)$ and
$Q(T,c,s)=g_{\rm ref}(Ts)/(2cT^3)$. These extend smoothly through zero,
with $G_j=s^j+O(T^{4-j})$ and $Q=O(T)$ in every fixed $C^k[0,1]$ norm.
Solve for $q_0,\ldots,q_3,s_1,s_2$ in

$$
\begin{gathered}
r(s)=Q(T,c,s)+\sum_{j=0}^3q_jG_j(T,s),\\
(r(0),r(s_1),r(s_2),r(1))=(-1,1,-1,1),\qquad
r'(s_1)=r'(s_2)=0.
\tag{17.1}
\end{gathered}
$$

At $T=0$, use $32s^3-48s^2+18s-1$ and $(s_1,s_2)=(1/4,3/4)$.
The value-equation coefficient block is Vandermonde, its age block is
zero, and the derivative-equation age block has diagonal $(-48,48)$.
The Jacobian is invertible. The implicit function theorem and compactness
give a uniform branch. Uniform $C^2$ convergence makes $r'$ nonzero away
from the two limiting roots and strictly monotone near each. Thus these
are its only interior stationary points; its norm is one and its entire
contact set is the four specified ages. The physical signal

$$
g_T=g_{\rm ref}+2c\sum_{j=0}^3T^{3-j}q_jH_j=g_c+O(T)
\tag{17.2}
$$

lies in $\operatorname{relint}F$. There are unique contact weights with
$\sum_i\nu_iG_j(T,s_i)=a_jT^{-j}$, and

$$
T^3(\nu_0,\nu_1,\nu_2,\nu_3)
\longrightarrow a_3(-16/3,32/3,-32/3,16/3).
\tag{17.3}
$$

Their signs match the contacts. The residual
$n_T=\mathcal L-\sum_i\nu_i\operatorname{ev}_{Ts_i}$ annihilates the
tangent exactly. Taylor's formula and $\|\nu\|_{\rm TV}=O(T^{-3})$
give $n_T=n_0+O(T)$ in the full dual of $\mathcal S$: the integrated
fourth-order remainder is $O(T^4\|\nu\|_{\rm TV})=O(T)$.
The normal cone has full relative dimension in the tangent annihilator,
so $n_T\in N_K(F)$ for small $T$. Consequently

$$
\mathcal L(g_T)=2\delta\|\nu\|_{\rm TV}+h_K(n_T).
\tag{17.4}
$$

The weighted-data estimator plus the midpoint of the residual target
range attains half this bound. Realize the physical endpoints of $g_T$
and use errors $-g_T/2,+g_T/2$ on the entire interval. These fixed
analytic curves give identical records before any seed is drawn and
supply the matching lower bound for every causal policy. For a finite
design attaining equality, finite LP dual attainment evaluated at $g_T$
forces all nonzero data multipliers onto its contacts. Physical normals
at a relative-interior point of $F$ annihilate its tangent. The four
evaluation rows on that tangent are independent and all four weights
in (17.3) are nonzero, so a missing contact cannot attain equality.
This fixed-design assertion alone does not prove the randomized
cap-three claim; §21 gives that separate argument.

## 18. Exact native verification of the positivity face

The vertex and centered matrices are

$$
\begin{gathered}
L_+=\begin{pmatrix}
24&-17/2&-7&-17/2\\
-17/2&25087/1024&-8191/1024&-8\\
-7&-8191/1024&23&-8193/1024\\
-17/2&-8&-8193/1024&25089/1024
\end{pmatrix},\\
J=\begin{pmatrix}32&-\sqrt2&0\\-\sqrt2&63/2&\sqrt3/1024\\
0&\sqrt3/1024&65/2\end{pmatrix}.
\tag{18.1}
\end{gathered}
$$

The centered orthonormal basis is
$((3,-1,-1,-1)/\sqrt{12},u,(0,-1,0,1)/\sqrt2)$.
Direct multiplication gives the first matrix from the second. Both
vertex Laplacians have strictly negative off-diagonals and kill
$\mathbf1$; the Sylvester minors of $J$ are positive. Also
$0<q<\gamma^2/M$. These are the actual positive conservative physical
graphs. The heat flow preserves nonnegativity and mass.

Temporarily use starred targets $X^*=\sqrt{14}\,X$. Put
$\epsilon=1/10000$ and $k_j(t)=b^\top e^{-tL_+}e_j$. The affine family is

$$
\begin{aligned}
g(t;z)&=k_3(t)-k_1(t)+z_0(k_0(t)-k_3(t))
 +z_2(k_2(t)-k_3(t))+D_0+\epsilon t+D_2t^2,\\
p^+&=(z_0,0,z_2,1-z_0-z_2)^\top,\qquad p^-=e_1,
\qquad z=(z_0,z_2,D_0,D_2).
\tag{18.2}
\end{aligned}
$$

Both masses are one. Take $\alpha_1^+=\epsilon$, $\alpha_1^-=0$ and
$\alpha_0^\pm=1/40\pm D_0/2$, $\alpha_2^\pm=\pm D_2/2$.
These are strict native offset and quadratic lifts whenever
$|D_0|<1/20$, $|D_2|<1/10$. All bounds use the same endpoint masses.
Let $b_j^\top=b^\top(-L_+)^j/j!$ and

$$
A=\left[b_j^\top(e_0-e_3),\ b_j^\top(e_2-e_3),\
\mathbf1_{j=0},\ \mathbf1_{j=2}\right]_{j=0}^3,
\qquad \det A=-\frac{2093347843}{131072}\ne0.
\tag{18.3}
$$

The unique point with first four jets $(0,0,0,64c)$ is

$$
\begin{aligned}
z_0(c)&=\frac{12582912c}{2093347843}
       +\frac{224231427}{669871309760000},\\
z_2(c)&=\frac{119399219197}{2009613929280000}
       -\frac{272629760c}{2093347843},\qquad D_0(c)=-z_0(c),\\
D_2(c)&=\frac{6329395200c}{2093347843}
       -\frac{84609066084987}{54875857695539200}.
\tag{18.4}
\end{aligned}
$$

At both ends of $I$, and also at $c'=1/5000$, exact rational inequalities
give $z_0,z_2,1-z_0-z_2>0$, $|D_0|<1/20$, $|D_2|<1/10$.
Affineness proves these strict inequalities throughout $I$. The small
positive temperature margins are retained. The starred target on this
family is $2-5z_0-z_2$, and its tangent jet coefficients are

$$
(a_0,a_1,a_2,a_3)=
\left(0,-\frac{12346654699}{100480696464},0,
\frac{3276800}{2093347843}\right).
\tag{18.5}
$$

Subtracting $a_1\ell_1+a_3\ell_3$ from the starred target gives spatial
row $(r,-3r,r,r)$, where $r=2093271043/4186695686>0$, and calibration
row $(0,-a_1,0)$. Its maximum on an absolute native set is
$r-\epsilon a_1$, and its minimum is $-3r$. Both occur at mass one
for every $m_0\in[0,1]$. The maximizing temperature has $p_1=0$,
the minimizing temperature is $e_1$, and the two slopes have their stated
extreme values. Offset and quadratic coefficients remain free. All
unused spatial, mass and slope directions have strict support gaps.
Thus (18.2) with these strict inequalities is the relative interior of
an exposed four-dimensional signal face and the normal is in the
relative interior of its normal cone. Equations (18.3)–(18.5) verify
Proposition 17.1. Finally
$2B(c)=4r-\epsilon a_1+64ca_3$, which gives (16.2).
For $m_0=1/2$, the old parent §27 baseline already has
$J=117231905935427/2949120000>1$ at $c=0$; its strict reserve cannot
certify this new face.

## 19. Exact finite-time chord, estimator and nonnegative native dual

Set $z_{\rm ref}=z(0)$ and $g_{\rm ref}=g(\cdot;z_{\rm ref})$.
Use the tangent signals from the columns of $A^{-1}$, so $H_0=1$ and
$H_2=t^2$. Solve (17.1) on its uniform implicit-function branch and set

$$
z_T=z_{\rm ref}+2cA^{-1}(T^3q_0,T^2q_1,Tq_2,q_3)^\top,
\qquad g_T=g(\cdot;z_T).
\tag{19.1}
$$

The native lift in §18 gives its actual physical endpoints. Its norm
is $2\delta$, and its four contacts have signs $(-,+,-,+)$.
The unique starred weights at $t_i=(0,Ts_1,Ts_2,T)$ satisfy

$$
\sum_i\nu_i(k_0-k_3)(t_i)=-5,\quad
\sum_i\nu_i(k_2-k_3)(t_i)=-1,\quad
\mu_0=\sum_i\nu_i=0,\quad \mu_2=\sum_i\nu_it_i^2=0.
\tag{19.2}
$$

The matrix is invertible by tangent-jet and Vandermonde scaling. All
weights have their contact signs, with the limit (17.3). Put
$\mu_1=\sum_i\nu_it_i$ and
$v_T=(-3,0,1,2)^\top-\sum_i\nu_i e^{-t_iL_+}b$.
Exactly $(v_T)_0=(v_T)_2=(v_T)_3=:r_T$ and $(v_T)_1=:s_T$.
As $T\downarrow0$, $\mu_1\to a_1<0$, $r_T\to r>0$ and
$s_T\to-3r<0$. The exact value and plus-label estimator are

$$
\begin{aligned}
r(T,c)&=\frac{\delta\sum_i|\nu_i|+(r_T-s_T-\epsilon\mu_1)/2}{\sqrt{14}}
       =\frac{2-5(z_T)_0-(z_T)_2}{2\sqrt{14}},\\
\widehat X_+&=\frac{\sum_i\nu_iY(t_i)+(s_T+r_T-\epsilon\mu_1)/2}{\sqrt{14}}.
\tag{19.3}
\end{aligned}
$$

Indeed the residual starred target on an absolute native parameter is
$v_T^\top p-\mu_1\alpha_1$, whose exact range is
$[s_T,r_T-\epsilon\mu_1]$. The signs of both supports force mass one,
so this range is valid simultaneously for all lower mass bounds.
There is also an explicit nonnegative native dual before division by
two: put $|\nu_i|$ on each active signed data inequality and write
$a=-\mu_1>0$, $d=r_T-s_T>0$. At the high and low endpoints use

$$
\begin{aligned}
&(r_T-\epsilon\mu_1)\nabla(m-1)
 +a\nabla(\alpha_1-\epsilon m)+d\nabla(-p_1),\\
&(-s_T)\nabla(m-1)+a\nabla(-\alpha_1)
 +d\sum_{k\in\{0,2,3\}}\nabla(-p_k).
\tag{19.4}
\end{aligned}
$$

Expansion gives respectively $(v_T,0,-\mu_1,0)$ and its negative.
Every coefficient is strictly positive for small $T$ and every listed
inequality is active. Integration of $g_T$ on its signed contacts
therefore proves equality in (19.3), not merely an upper bound.
Assign the complete errors $-g_T/2,+g_T/2$. They are analytic, bounded
by $\delta$ on the whole interval, and fixed along with the native
endpoints before the seed. The records agree identically. Coupling
the same seed yields the same ages, repeated replies, stopping decisions
and terminal output. The triangle inequality proves the matching lower
half-gap against every causal budget and whole-record access.

## 20. Strict native component dominance for unknown labels

Let $Q_+=I$, $Q_-=U$. In ordered component $(i,j)$ use native nonnegative
$p,v$ and $d=Q_ip-Q_jv$, keeping each endpoint's own mass-dependent
gain box. Under $\ell_0=\ell_1=\ell_2=0$, $|\ell_3|\le64c$, exact
starred half-gap upper bounds are

$$
\begin{aligned}
B_{++}(c)&=B(c),\\
B_{+-}(c)&=\frac{100663296000000c+1339705814174699}{2009613929280000},\\
B_{-+}(c)&=\frac{5959267123200c+53589755728487}{80377243353600},\\
B_{--}(c)&=\frac{12079595520000c+251193671835197}{251201372520000}.
\tag{20.1}
\end{aligned}
$$

To verify each bound, subtract $A_1\ell_1+A_3\ell_3$ from the starred
target with the following coefficient pairs:

$$
\begin{aligned}
++,\,+-:&\quad (A_1,A_3)=
\left(-\frac{12346654699}{100480696464},\frac{3276800}{2093347843}\right),\\
-+:&\quad (A_1,A_3)=
\left(\frac{50425692175}{100471554192},-\frac{4849664}{2093157379}\right),\\
--:&\quad (A_1,A_3)=
\left(-\frac{1146675197}{12560068626},\frac{3145728}{2093344771}\right).
\tag{20.2}
\end{aligned}
$$

The native spatial rows at the two endpoints are
$X^*-A_1b_1^\top Q_i-A_3b_3^\top Q_i$ and
$-X^*+A_1b_1^\top Q_j+A_3b_3^\top Q_j$, respectively, where here
$X^*=(-3,0,1,2)$ is a row. Their slope coefficients are $-A_1,A_1$;
offset and quadratic coefficients vanish. Each absolute support is
its largest spatial coefficient plus $\epsilon$ times the positive
part of its slope coefficient. These maxima are positive, so mass one
attains them for all $m_0$. Add both supports and $64c|A_3|$, then
divide by two to obtain (20.1). The compact replay performs these
comparisons with rational arithmetic in each native chart.

The plus bound is attained by (18.4). Subtracting every other bound
and checking both ends of $I$ gives the uniform strict separation

$$
\min_{c\in I,\,(i,j)\ne(+,+)}[B(c)-B_{ij}(c)]
=\frac{296936092763047939}{1402271603529017264960000}>0.
\tag{20.3}
$$

This is also a finite-time assertion. At the exact four contact ages,
the normalized nodes differ from cubic extrema by $O(T)$. Uniformly
over compact physical endpoint pairs, the heat tail is $O(T^4)$.
Cubic interpolation of a compatible contrast gives
$\ell_0=O(T^3)$, $\ell_1=O(T^2)$, $\ell_2=O(T)$ and
$|\ell_3|\le64c+O(T)$; the limiting leading-coefficient weights have
absolute sum $32$. Applying (20.2) gives competing finite-data half-gap
bounds $B_{ij}(c)+O(T)$. The plus component has exact value
$B(c)+O(T)$, so (20.3) makes it the strict finite-time maximizer for
small $T$. The finite-data compatible-target midpoint over the two
actual native sets is Borel: compactness gives a closed feasible data
set and semicontinuous extrema; extend arbitrarily off that set.
Together with the within-plus whole-record pair, it proves the unknown
equalities in (16.3). This argument uses neither a convex hull of the
component union nor the plus affine estimator for both labels.

## 21. Pre-seed physical priors and the strict cap-three bound

**Proposition 21.1 (Causal lower bound on the mass-one slice).**
For the native experiment of §16 and every $\delta\ge0$,
there are $C<\infty$ and $T_0>0$ such that
$R_3^\ell(T,\delta)\ge B(1/5000)/\sqrt{14}-C\sqrt T$ for
$0<T<T_0$, simultaneously for all $m_0\in[0,1]$ and
$\ell\in\{+,?\}$. The bound covers every jointly Borel private
randomized causal policy of cap three, repetitions and stopping,
with all complete physical inputs selected before the seed.

Proof. The exact rational point (18.4) at $c'=1/5000$ is a physical
mass-one chord with its first three observed jets zero and starred
half-target $B(c')$. Contract both complete endpoints by fraction
$\eta$ toward the same uniform mass-one temperature and midpoint
calibrations $(1/40,\epsilon/2,0)$. Every calibration inequality has
slack at least a fixed positive multiple of $\eta$. At each sign draw
$Z\sim N(0,b_*^2I_3)$ conditioned on $\|Z\|\le b_*$, with
$b_*=k\eta$ and a sufficiently small fixed $k>0$, and add $Z$ to the
three calibration coefficients. Set $e=0$. These are complete
admissible native input laws independent of the policy seed. Their
target values are unchanged by calibration perturbations; their
target gap is $2(1-\eta)B(c')/\sqrt{14}$.

The base contrast at $t=Ts$ is $O(T^3)$ in $C^2[0,1]$. At any list
of at most three distinct ages it can be interpolated by a quadratic
calibration shift of physical coefficient norm at most $KT$, uniformly
even for arbitrarily clustered ages. Extend to three nodes and use
Newton divided differences: the normalized monomial matrix is
triangular with unit diagonal and bounded entries, the contrast
differences are $O(T^3)$, and undoing column scalings costs at most
$T^{-2}$. Repeats add no equation.

For the unconditioned priors, freeze a seed and a numerical prefix.
The age rules along that prefix are fixed. Sequential one-row Gaussian
conditioning gives covariance $b_*^2P_{\ker A}$ and mean
$A^\dagger(y-f_\pm)$ for preceding nuisance-row matrix $A$ and base
replies $f_\pm$. This induction allows arbitrary discontinuous Borel
rules. At a common terminal transcript let $d_*$ be the minimum-norm
interpolating shift, $\|d_*\|\le KT$. Each prefix shift is its
projection onto the prefix row span. A new orthogonal innovation row
$v$ has predictive mean discrepancy $v^\top d_*$ up to sign and
common variance $b_*^2\|v\|^2$; dependent rows have equal point masses.
The normalized nonzero innovations are orthonormal, so the sum of
conditional Gaussian relative entropies is at most
$\|d_*\|^2/(2b_*^2)\le K^2T^2/(2b_*^2)$ pathwise. Include the common
seed and pad stopped paths by dummy symbols. The KL chain rule and
Pinsker give transcript total variation $O(T/b_*)$.

The cutoff does not incur a constant tail loss. Append an independent
standard Gaussian vector to each transcript, project it onto the
terminal row null space, multiply by $b_*$ and add the appropriate
posterior mean. These reconstructions have their respective original
Gaussian coefficient marginals and differ at a common augmented
transcript by $d_*$. Their radius-$b_*$ cutoff indicators can disagree
only in a shell of width $KT$, whose Gaussian probability is $O(T/b_*)$.
Augmented total variation plus this mismatch bounds the difference of
the restricted measures. Divide by the same fixed positive cutoff
probability and forget the extra vector. The physically conditioned
transcript laws therefore still have variation $O(T/b_*)$.

Clip any estimate $W$ to $[-3/\sqrt{14},2/\sqrt{14}]$. Average the
two inequalities $|W-X_+|\ge X_+-W$ and $|W-X_-|\ge W-X_-$.
The equal-prior Bayes risk is at least
$(1-\eta)B(c')/\sqrt{14}-CT/\eta$. Take $\eta=\sqrt T$.
The supremum over fixed admissible inputs dominates this Bayes average.
All priors were drawn before the seed; transcript-dependent interpolants
only compare conditional laws. Since $e=0$ is admissible at every noise
radius and all masses equal one, the bound has precisely the asserted
noise, mass and private-seed scope.

Finally $B(c')-B(c)\ge262144/52333696075$ for $c\in I$.
Subtract (19.3), whose uniform leading value is $B(c)/\sqrt{14}+O(T)$,
and absorb $O(T)$ into $O(\sqrt T)$ to obtain the last line of (16.3).
The fixed-design contact argument of §17 gives the remaining assertion
of Theorem 16.1; the six degree-five extrema omit the two interior
cubic contacts for all sufficiently small $T$.

## 22. Authored artifacts, audit and compact exact replay

The ordinary proof was developed by the research author on 11 December
2026 and independently audited by a separate Codex mathematical-audit
run before this publication conversion. No additional multi-view or
Pro consensus is claimed. The audit verified the native face, both
calibration lifts, full dual normal, component separation and the actual
pre-seed prior comparison against the immutable parent pin. This append
retains its scope and adds the audit's explicit full-space normal estimate
and the equivalent calibration-only implementation of the §40 priors.
The additions are repository-derived ordinary mathematics. Neither the
new statistical claims nor the replay are represented as Lean/kernel
verification; formalization remains open in the existing
[request #1246](https://github.com/the-omega-institute/trureturing-requests/issues/1246).

The [author's proof](../four-vertex-exact-positivity-face-20261211/author/proof.txt)
is preserved byte-for-byte with SHA-256
`a72b0bfb265cdd27f366012ae86650c8d967120f864e8b608fdacff86cee8af9`.
Its [native replay](../four-vertex-exact-positivity-face-20261211/author/replay.py),
[source receipt](../four-vertex-exact-positivity-face-20261211/author/sources.json)
and [verification](../four-vertex-exact-positivity-face-20261211/author/verification.json)
are likewise unchanged. The [independent audit](../four-vertex-exact-positivity-face-20261211/audit.txt)
and [independent verification](../four-vertex-exact-positivity-face-20261211/independent-verification.json)
retain their actual evidence. The audit's only operational correction
was that the original replay labels its pin without enforcing pinned
source bytes. The saved [pinned-byte receipt](../four-vertex-exact-positivity-face-20261211/source-pin.json)
independently verified the six tracked antecedents against the actual
Git commit objects. The author replay's machine-specific source paths
are retained as historical provenance, rather than silently rewritten.

For a portable exact premise replay, run
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B docs/develop/four-vertex-exact-positivity-face-20261211/exact_replay.py`
with SymPy installed. This compact extraction retains the native rational
checks from the authored replay, reads no repository or external file,
writes no file and prints its exact receipt. It checks the graph,
tangent determinant, every displayed leading parameter, strict native
margins, all component supports and positive gaps, the native dual
gradient identities, and failure of the old reserve.

The full native replay passed six 100-digit heat diagnostics at
$T=2^{-24},2^{-32},2^{-48}$ and both ends of $I$; its saved output was
reproduced byte-for-byte. A separate direct spectral calculation at
110 digits checked six instances at $T=2^{-32},2^{-40}$ and the endpoints
and midpoint of $I$, cross-checking matrix exponentials, native margins,
contact signs, calibration moments, primal/dual equality and finite-time
mixed-label dual separation. The largest saved identity/contact defect
was below $1.34\cdot10^{-71}$. At $T=2^{-32}$ the two endpoint risks are
approximately $0.26725374809263005$ and $0.26725441745994636$.
These floating roots are diagnostics, not certified enclosures or a
numerical uniform horizon. The continuum norm, exact existence,
uniformity and arbitrary-causal lower bounds follow from §§17–21.
Tied components, singular tangent restrictions, saturation boundary
layers, $c\to0$ and varying graph parameters remain outside this append.
The finer-noise regimes in parent §§28–29 are retained.

## 追加锚（本行以下为增补区）

## 23. Singular continuation of the positivity-face four-read solution

This append retains the experiment, literal graph, target and positive metric
lift of §§16–22, at $q=\sqrt3/1024$, $\epsilon_0=\rho=1/20$ and
$\epsilon_1=\epsilon=1/10000$. The known label below is **plus**; the
unknown-label problem retains both native nonnegative cones. Every mass
window is $[m_0(T),1]$, $0\le m_0(T)\le1$. A complete physical input and
one bounded Borel error curve are fixed before the independent private
seed; repeats return the same value. Write $X^*=\sqrt{14}X$ and multiply
risks by $\sqrt{14}$ when using starred units. All horizons are existential.

Use $a_1,a_3,r$ from (18.5) and its residual row, and put

$$
\begin{aligned}
B_0&=\frac{2009552547934699}{2009613929280000},&
b&=32a_3=\frac{104857600}{2093347843},\\
k_4&=-\frac{4456982046460854859959799}{17262452207687313653760000},&
K&=-a_3k_4=\frac{4456982046460854859959799}{11027928800614265764026777600}.
\end{aligned}
\tag{23.1}
$$

**Theorem 23.1 (Uniform vanishing-cubic continuation).** There are
$T_0,\eta_0>0$ such that, for $0<T<T_0$, $0<c=\delta/T^3\le1/10000$
and $\eta=T/c\le\eta_0$, four fixed contact ages attain

$$
R_N^+=R_\infty^+=R_N^?=R_\infty^?=r(T,c),\qquad N\ge4,
\qquad
\sqrt{14}\,r(T,c)=B_0+bc+KT+O(cT+T^2/c).
\tag{23.2}
$$

The constants and remainders are uniform in $c,m_0(T)$ in this region.
For $T^4\ll\delta\ll T^3$ the last remainder is $o(T)$. Moreover, for
either label convention,

$$
R_3-r(T,c)\ge\frac{262144}{52333696075\sqrt{14}}-C\sqrt T.
\tag{23.3}
$$

Thus four is the minimum hard cap attaining this exact value for all
sufficiently small $T$ in the displayed region.

Proof. Continue (18.4) to $c=0$; the three used spatial coordinates,
offset and quadratic margins remain strictly positive on
$[0,1/10000]$, and at $c'=1/5000$. Denote its $c=0$ signal by
$g_{\rm ref}$; its lower four jets vanish and $\ell_4(g_{\rm ref})=k_4$.
Let $A$ be (18.3), and $H_j$ its tangent signals with lower jets $e_j$,
$0\le j\le3$. In particular $H_0=1$, $H_2=t^2$ and
$H_j=t^j+O(t^4)$. Instead of dividing an uncontrolled remainder by $c$,
use the smooth functions

$$
Q(T,\eta,s)=\frac\eta2\frac{g_{\rm ref}(Ts)}{T^4},\qquad
G_j(T,s)=T^{-j}H_j(Ts).
\tag{23.4}
$$

At $T=0$, these are $\eta k_4s^4/2$ and $s^j$. Impose contact values
$(-1,1,-1,1)$ at $0,s_1,s_2,1$ and zero derivatives at $s_1,s_2$ on
$Q+\sum q_jG_j$. At $(T,\eta)=(0,0)$ the solution is
$C_3(2s-1)=32s^3-48s^2+18s-1$, with $s_1=1/4,s_2=3/4$.
The value block is Vandermonde, its node block is zero, and the
derivative/node diagonal is $(-48,48)$; the full determinant is $-81/2$.
The implicit function theorem gives a single smooth branch on a fixed
rectangle, with $q-q^0,s_i-s_i^0=O(T+\eta)$. Uniform $C^2$ proximity
excludes other stationary points: the derivative is bounded away from
zero outside two neighborhoods and strictly monotone inside each.
Consequently the entire interval norm is one, with exactly four contacts.

Set $g_T=g_{\rm ref}+2c\sum_{j=0}^3T^{3-j}q_jH_j$. Its native
coordinate is $z(c)+O(T)$, since $c\eta=T$; hence the original physical
lift remains feasible uniformly. The four unique dual weights of (19.2)
have norm $O(T^{-3})$ and signs $(-,+,-,+)$. Subtracting the tangent-jet
expansion of any full native signal leaves $O(t^4)$; integrating gives
$O(T^4)O(T^{-3})=O(T)$ in the full finite-dimensional dual, uniformly
even as $\eta\to0$. Thus $\mu_0=\mu_2=0$ exactly,
$\mu_1=a_1+O(T)<0$, and the residual spatial row is
$(r_T,s_T,r_T,r_T)=(r,-3r,r,r)+O(T)$. Its exact native range is
$[s_T,r_T-\epsilon\mu_1]$, at mass one. Formula (19.3), its nonnegative
native multipliers, and the contact signs give an exact upper radius
equal to $(2-5(z_T)_0-(z_T)_2)/(2\sqrt{14})$. Opposite entire errors
$\mp g_T/2$ give identical records and the same lower half-gap, before
the seed, for all causal procedures and whole-record access.

For unknown labels, the three other component bounds (20.1), continued
to $c=0$, lie below $B_0+bc$ by at least

$$
\gamma_0=\frac{22351293003317541}{200324514789859609280000}>0.
\tag{23.5}
$$

At the perturbed nodes cubic interpolation gives lower-jet defects
$O(cT^3+T^4),O(cT^2+T^3),O(cT+T^2)$ and
$|\ell_3|\le64c+O(T)$. The extraction norm is $32+O(T+\eta)$,
and $c\eta=T$. Applying the native component duals therefore adds only
$O(T)$; the strict gap persists. The midpoint of the compatible target
range over the two compact native sets is Borel and gives the exact
unknown-label upper bound. No reflected positive cone is substituted.

For the correction coefficient, $\ell_4(H_3)=h_{43}$, where
$h_{43}=-3269107463694429/274379288477696$. The first-order forcing is
$vs^4$, $v=k_4\eta/2+32h_{43}T$. The polynomial
$P=s(s-1/4)(s-3/4)(s-1)=s^4-2s^3+19s^2/16-3s/16$ vanishes at all
four contacts. The linearized value equations give $dq_3=-2v$, and
the derivative equations give both node shifts $v/512$. Thus
$q_3=32-k_4\eta-64h_{43}T+O((T+\eta)^2)$. The exact starred half-target
$B_0+c(a_1T^2q_1+a_3q_3)$ is
$B_0+bc-a_3k_4T-64a_3h_{43}cT+O(T^2/c)$, proving (23.2).
At fixed positive $c$, the $cT$ term also contributes to the first
time correction; the isolated coefficient $K$ applies to the stated
vanishing-cubic regime. Finally §21's $c'=1/5000$ pre-seed mass-one
prior gives $R_3\ge(B_0+bc')/\sqrt{14}-C\sqrt T$. Subtract (23.2)
and use $b(c'-1/10000)=262144/52333696075$ to obtain (23.3).

## 24. Explicit quartic threshold and the pre-seed cap-four gap

**Theorem 24.1 (Quartic saturation, including limiting equality).** Let
$F$ be the closed four-dimensional face (18.2), with fixed slope
difference $\epsilon$, and let $\delta_F(T)=\tfrac12\min_{g\in F}\|g\|_\infty$.
Then

$$
\delta_F(T)=d_4T^4+O(T^5),\qquad
d_4=\frac{|k_4|}{256}
=\frac{4456982046460854859959799}{4419187765167952295362560000}.
\tag{24.1}
$$

For a fixed mass interval, define $W_4(d)$ as the largest starred
half-target over its actual ordered native chord components with
$\ell_0=\cdots=\ell_3=0$, $|\ell_4|\le256d$. For known plus retain
only $++$. For every fixed $d>0$, this is the whole-record and
cap-$N$, $N\ge5$, leading value. In both label conventions,
$W_4(d)=B_0$ if and only if $d\ge d_4$. The minimum leading cap is
five for $0<d<d_4$ and four for $d\ge d_4$.

Proof. Since $g_{\rm ref}\in\operatorname{relint}F$, change its lower
four jets by $O(T)$ native corrections to match
$k_4T^4 C_4(2s-1)/128$. Its fourth jet changes by $O(T)$, giving the
upper bound in (24.1). For a minimizing signal, fixed-node interpolation
forces $\ell_j=O(T^{4-j})$, $j<4$; invertibility of $A$ then gives
$z=z_{\rm ref}+O(T)$ and $\ell_4=k_4+O(T)$. Leading-coefficient
extraction at the five quartic extrema has weights
$(16,-32,32,-32,16)$, of absolute sum $128$. The fifth-order remainder
gives the matching lower norm bound; the two-error band supplies the
additional factor two in $256$.

The leading LP identification is the existing finite-jet/Chebyshev
argument of the parent volume §§28–29. Explicitly, five-node interpolation
gives its upper bound by compactness. For the lower bound contract an
optimizing pair a fixed small fraction toward a common admissible state
with interior temperatures and gains, then use the existing zero-mass six-jet
right inverse to set the lower four Chebyshev jets, preserving the fourth
and fifth. This costs $O(T)$ and fits inside the contraction slack and
strict band margin for fixed $d>0$. Opposite analytic errors agree on
the whole record before the seed. First let $T\to0$, then let the
contraction fraction tend to zero. This also works at mass exactly one.

On the four-jet kernel the $++$ normal bounds the half-target by $B_0$;
equality forces $F$. Its only zero-lower-jet signal is $g_{\rm ref}$.
Other label components are at most $B_0-\gamma_0$. Therefore equality
in the LP occurs precisely when $|k_4|\le256d$. At $d=d_4$, contract
the mass-one $g_{\rm ref}$ pair first to create a strict band margin
before the $O(T)$ repair. This proves limiting equality, irrespective
of the unknown sign of the $O(T^5)$ term in (24.1). No finite-time
endpoint attainment follows. Four-node upper bounds tend to $B_0$ at
fixed $d$, and the cap-three prior of §23 supplies their strict gap.
The next proposition supplies the strict cap-four gap below threshold.

**Proposition 24.2 (Uniform deficit and causal separation).** Put

$$
\begin{aligned}
h&=\frac{1146391813892147697399799}{1726245220768731365376}>0,&
r_4&=-\frac{3448531492259069961}{71926884198697140224},\\
s_4&=-3r_4,& C_F&=\frac{h}{-a_1}
=\frac{1146391813892147697399799}{212113912588838895616},\\
\mathfrak h(d)&=\min\!\left\{\gamma_0,
\frac{|k_4|-256d}{2C_F}\right\},&&0\le d\le d_4.
\end{aligned}
\tag{24.2}
$$

For known plus the minimum with $\gamma_0$ may be omitted. Uniformly
over this $d$ interval and every $m_0(T)$,

$$
\begin{aligned}
\sqrt{14}R_5(T,dT^4)&\le B_0-\mathfrak h(d)+CT,\\
\sqrt{14}R_4(T,\delta)&\ge B_0-C\sqrt T\quad(\delta\ge0),\\
R_4-R_\infty&\ge\mathfrak h(d)/\sqrt{14}-C\sqrt T,\\
R_4-R_5&\ge\mathfrak h(d)/\sqrt{14}-C\sqrt T.
\end{aligned}
\tag{24.3}
$$

Here $\mathfrak h(d)=\gamma_0$ for unknown label on $[0,d_4/2]$.
At $d=0$ these are separations from a particular five-read estimator;
five-read equality with the whole record is not asserted.

Proof. The residual row of $\ell_4-h\ell_1-h_{43}\ell_3$ is
$(r_4,s_4,r_4,r_4)$ with slope coefficient $-h$. For a $++$ chord
let $m,n$ be its masses, $a,b_-$ its slopes,
$S=\epsilon m-a\ge0$, $Z=p_{H,1}+p_{L,0}+p_{L,2}+p_{L,3}\ge0$.
The exact identities are

$$
\begin{aligned}
L_0&=2B_0-X^*+a_1\ell_1+a_3\ell_3\\
&=(r-\epsilon a_1)(1-m)+3r(1-n)-a_1(S+b_-)+4rZ,\\
E_4&=k_4-\ell_4+h\ell_1+h_{43}\ell_3\\
&=(r_4-\epsilon h)(1-m)-s_4(1-n)-h(S+b_-)+(r_4-s_4)Z.
\end{aligned}
\tag{24.4}
$$

The largest ratio of absolute coefficients of $E_4$ to coefficients
of $L_0$ is exactly $C_F$, attained by the slope-slack coefficient.
Thus $|E_4|\le C_FL_0$. The first-four-jet kernel and
$|\ell_4|\le256d$ give a $++$ half-gap deficit at least
$(|k_4|-256d)/(2C_F)$; apply (23.5) to the other components.
At the five fixed quartic extrema, interpolation gives
$\ell_j=O(T^{4-j})$, $j<4$, and $|\ell_4|\le256d+O(T)$ uniformly
even at $d=0$. Apply (24.4) and the component duals, and take the Borel
compatible-range midpoint. This proves the first bound. Exact arithmetic
also gives $|k_4|/(4C_F)>\gamma_0$.

For the second bound use the rank-four prior method already proved in
**this volume §§5 and 9 for the distinct earlier fixture**
($q=\sqrt3/512$, $\epsilon_0=\epsilon_1=10^{-6}$). Its numerical
constants are not transferred. Here start from $g_{\rm ref}$'s mass-one
pair, contract both complete parameters by $\eta_p$ toward the common
uniform mass-one state and midpoint gains, and perturb each with
$\sum_{j=0}^3Z_jH_j$, where $Z\sim N(0,b_p^2I_4)$ conditioned on
$\|Z\|\le b_p$, $b_p=k\eta_p$. The temperature directions have zero
mass; small fixed $k$ keeps every draw native. Set the entire error to
zero. These two complete input laws are fixed before and independently
of the seed; symmetry preserves their mean target half-gap
$(1-\eta_p)B_0/\sqrt{14}$.

For clarity, the statistical comparison does not choose an adversary
after the ages. Newton divided differences bound the minimum-norm shift
interpolating the $O(T^4)$ base contrast at any at-most-four ages by
$CT$, uniformly for clustered nodes; repeats add no equation. At a
frozen seed and numerical prefix the unconditioned Gaussian conditional
law has mean $A^\dagger(y-f_i)$ and covariance $b_p^2P_{\ker A}$.
All prefix shifts are projections of the terminal shift. Normalized
innovation rows are orthonormal, so the conditional entropy-chain sum
is at most $C T^2/b_p^2$; dependent rows predict identical point masses.
Stopping is padded by dummy symbols. Pinsker gives transcript variation
$O(T/b_p)$. Append an independent Gaussian and reconstruct coefficients
using their posterior mean and null-space covariance. At a common
augmented transcript the reconstructions differ by $O(T)$; their cutoff
indicators differ only in a radial shell of probability $O(T/b_p)$.
Division by the same fixed positive cutoff probability preserves this
variation bound for the physical conditioned priors. Clip estimates to
the physical target interval and average the two signed lower bounds
on absolute loss. The result is
$(1-\eta_p)B_0/\sqrt{14}-CT/\eta_p$. Taking $\eta_p=\sqrt T$ proves
the bound for every private randomized Borel policy, including repeats
and stopping. All masses are one and zero error is admissible for
every $\delta$. Subtraction proves the remaining inequalities.

## 25. Five exact contacts on the first quartic face

**Theorem 25.1 (Interior finite-time five-read attainment).** Define

$$
\begin{aligned}
u_*&=\frac{24914603}{3525946030000},&
d_*&=\frac{|k_4|-hu_*}{256}
=\frac{2303346771004751875}{2326091195337374957568},\\
u_{\rm mix}&=\frac{2\gamma_0}{-a_1}
=\frac{67053879009952623}{36922578647848898470000},&
d_{\rm mix}&=\frac{|k_4|-hu_{\rm mix}}{256}.
\end{aligned}
\tag{25.1}
$$

Then $0<d_*<d_{\rm mix}<d_4$. For every compact interval
$J\subset(d_*,d_4)$ there is $T_0(J)>0$ such that, uniformly in
$d\in J$, $m_0(T)\in[0,1]$ and $0<T<T_0(J)$, five fixed ages attain
the **known-plus** exact finite-time whole-record minimax value at
$\delta=dT^4$. Five is the minimum hard cap attaining it. The same
assertions hold for **unknown label only on compact intervals**
$J\subset(d_{\rm mix},d_4)$. In either applicable window, for $N\ge5$,

$$
R_N=R_\infty=r_5(T,d),\qquad
\sqrt{14}\,r_5(T,d)=W_4(d)+O(T),\qquad
W_4(d)=B_0+\frac{a_1}{2h}(|k_4|-256d).
\tag{25.2}
$$

The leading formula holds also on $[d_*,d_4]$ for known plus and
$[d_{\rm mix},d_4]$ for unknown label. These closed-endpoint statements
concern leading values only. No exact finite-time assertion is made
at $d_*$, $d_{\rm mix}$ or $d_4$.

Proof. Enlarge (18.2) by freeing the slope difference $D_1$ and write
$u=\epsilon-D_1$. Solving the lower four zero-jet equations gives

$$
\begin{aligned}
z_0&=\frac{224231427}{669871309760000}
     -\frac{3173351427}{66987130976}u,\\
z_2&=\frac{119399219197}{2009613929280000}
     +\frac{72293580803}{200961392928}u,\qquad D_0=-z_0,\\
D_2&=-\frac{84609066084987}{54875857695539200}
     +\frac{1086730885404675}{137189644238848}u,\qquad
\ell_4=k_4+hu.
\end{aligned}
\tag{25.3}
$$

Here $z_0>0$ for $0\le u<u_*$ and vanishes at $u_*$. At both ends
of $[0,u_*]$, $z_2,1-z_0-z_2>0$, $|D_0|<1/20$, $|D_2|<1/10$;
affinity proves these inequalities throughout. Also $0<u_*<\epsilon$.
Take $p_H=(z_0,0,z_2,1-z_0-z_2)$, $p_L=e_1$ and
$\alpha_0^{H,L}=1/40\pm D_0/2$,
$\alpha_1^{H,L}=\epsilon/2\pm D_1/2$,
$\alpha_2^{H,L}=\pm D_2/2$. These are native mass-one endpoints,
with all gains strictly interior for $0<u\le u_*$. Their half-target
is $B_0+a_1u/2$. With $u=(|k_4|-256d)/h$, (24.4) gives the matching
global $++$ upper bound since $C_F=h/(-a_1)$. Other components are
bounded by $B_0-\gamma_0$; thus the same leading formula holds for
$u\le u_{\rm mix}<u_*$. This establishes the claimed closed LP formulas.

In coordinates $(z_0,z_2,D_0,D_1,D_2)$ the lower-five-jet tangent matrix
$A_5$ has rows
$((b_j)_0-(b_j)_3,(b_j)_2-(b_j)_3,\mathbf1_{j=0},
\mathbf1_{j=1},\mathbf1_{j=2})$, where $b_j=e_0^\top(-L_+)^j/j!$.
Direct calculation gives

$$
\det A_5=-\frac{1146391813892147697399799}{108086391056891904}\ne0.
\tag{25.4}
$$

Let $\widetilde H_j$, $0\le j\le4$, be the tangent signals with
these five jets $e_j$. They satisfy $\widetilde H_j=t^j+O(t^5)$;
the first three are exactly $1,t,t^2$. Let $g_{\rm base}$ be the
unique affine signal with its first five jets zero, without imposing
physical inequalities. The expression

$$
F(T,d,s)=\frac{g_{\rm base}(Ts)}{2dT^4}
       +\sum_{j=0}^4q_jT^{-j}\widetilde H_j(Ts)
\tag{25.5}
$$

is smooth at $T=0$ in every fixed $C^k$ norm, uniformly for $d\in J$.
Impose values $(-1,1,-1,1,-1)$ at the two endpoints and three interior
nodes, and zero derivatives at the latter. At $T=0$ the solution is
$-C_4(2s-1)=-128s^4+256s^3-160s^2+32s-1$, with nodes
$0,(1-1/\sqrt2)/2,1/2,(1+1/\sqrt2)/2,1$.
The value block is Vandermonde, its node block vanishes, and the
derivative/node diagonal is $(-128,64,-128)$. In this row/variable
ordering the full determinant is $256\sqrt2\ne0$. The implicit
function theorem gives uniform $O(T)$ perturbations on $J$; local
branches agree by uniqueness. Uniform $C^2$ control proves there are
exactly three interior stationary points and the entire norm is one.

The actual signal
$g_T=g_{\rm base}+2d\sum_{j=0}^4T^{4-j}q_j\widetilde H_j$
has jets $(0,0,0,0,-256d)+O(T)$. Inverting $A_5$ puts its native
coordinates within $O(T)$ of (25.3). A compact $J\subset(d_*,d_4)$
keeps $0<u<u_*$, giving uniform strict spatial and gain reserves.
The prescribed zero spatial coordinates and exact endpoint masses are
unchanged. Hence it is a physical chord of norm $2dT^4$ whose opposite
analytic errors give identical whole records before any private seed.

It remains to prove a matching finite-time upper bound, rather than
infer it from leading interpolation. On the enlarged tangent, the
starred target differential is exactly

$$
\beta_4\ell_4+\beta_3\ell_3,
\qquad\beta_4=\frac{a_1}{h}<0,\quad
\beta_3=a_3-\frac{a_1h_{43}}h.
\tag{25.6}
$$

For the original fixed-slope tangent this follows from
$\ell_4=h\ell_1+h_{43}\ell_3$; both sides also vanish on pure slope
calibration. Define the unique weights $\nu_i$ at the five exact ages
to represent (25.6) on every $\widetilde H_j$. Vandermonde scaling gives

$$
T^4\nu\longrightarrow\frac{a_1}{h}(16,-32,32,-32,16),
\qquad \|\nu\|_1=O(T^{-4}).
\tag{25.7}
$$

Every limiting weight is nonzero and its sign is the contact sign.
All three calibration moments vanish **exactly**, since $1,t,t^2$
are tangent signals with zero target differential. The residual target
has spatial row $(r_T,s_T,r_T,r_T)$ by the two spatial tangent directions.
For any full native row, subtract $\sum_{j=0}^4\ell_j\widetilde H_j$.
Its signal remainder is $O(t^5)$ times the row norm, so integration
against $\nu$ is $O(T^5)O(T^{-4})=O(T)$ in the full dual. Consequently

$$
r_T\to r'=r-\frac{a_1r_4}{h}
=\frac{573164707946037315623963}{1146391813892147697399799}>0,
\qquad s_T=-3r_T<0.
\tag{25.8}
$$

The identity for $s_T$ is exact: the residual annihilates the constant
spatial vector because $\sum\nu_i=0$. Its exact native support range
on every mass window is $[s_T,r_T]$, attained by the constructed
mass-one endpoints. The affine known-plus estimator is
$[\sum\nu_iY(t_i)+(r_T+s_T)/2]/\sqrt{14}$. Its radius is

$$
r_5(T,d)=\frac{dT^4\|\nu\|_1+(r_T-s_T)/2}{\sqrt{14}}
=\frac{2-5(z_T)_0-(z_T)_2}{2\sqrt{14}}.
\tag{25.9}
$$

Indeed the contact signs give equality with the physical chord
half-gap. The residual support certificate may also be written using
positive native multipliers: high $r_T\nabla(m-1)+(r_T-s_T)\nabla(-p_1)$,
low $(-s_T)\nabla(m-1)+(r_T-s_T)\sum_{j=0,2,3}\nabla(-p_j)$.
No gain-bound multiplier is needed. This proves exact known-plus
equality with whole-record access, including randomized causal policies.

For unknown label restrict $J\subset(d_{\rm mix},d_4)$. Any compatible
chord of other ordered labels at these five ages has
$\ell_j=O(T^{4-j})$, $j<4$, by bounded fifth-order heat remainder
and uniformly separated normalized nodes. The native component duals
of §20 therefore bound its starred half-target by
$B_0-\gamma_0+O(T)$. The plus value is
$B_0+a_1u/2+O(T)$, larger by a uniform positive amount since
$u<u_{\rm mix}$. The midpoint of the compatible target range over
both compact native label sets is Borel: the feasible data set is
closed and its extrema are semicontinuous. This gives the same exact
unknown-label value. The plus affine estimator alone is not asserted
to work for both labels. Every upper bound used the largest window
$[0,1]$, and every lower pair used mass one, proving uniformity in
arbitrary $m_0(T)$ for these particular formulas.

Finally $B_0-W_4(d)$ has a strictly positive infimum on each applicable
$J$. The pre-seed cap-four bound (24.3) and (25.2) imply a strict
$R_4-r_5$ gap for small $T$, uniformly on $J$. Hence five is the
minimum hard cap attaining the exact whole-record value there.

## 26. Attribution, replay and precise formalization targets

The four-read singular continuation, exact $K$, explicit $d_4$ and
quantified native cap-four application were authored on 12 December
2026 in the supplied `four-vertex-mass-windows/proof.txt` and approved
by its separate independent mathematical audit. The five-contact
extension was supplied in `four-vertex-finite-quartic/proof.txt` and
independently checked in this preparation. Repository priors were
exposed. This is ordinary repository-derived mathematics, without
Pro consensus, Lean/kernel verification or a numerical certified horizon.
The physical lift, all-scale leading LP and Gaussian conditional-fibre
method remain attributed to their antecedents; in particular §§5,9
already contain the rank-four prior method for the earlier fixture.

The companion preparation artifacts are `audit.txt` and `replay.py`, proposed
for `docs/develop/four-vertex-quartic-continuation-20261212/`.
With Python and SymPy installed, `python3 -B replay.py` performs offline
exact arithmetic without source reads or writes: literal Taylor rows,
both tangent determinants, the five-jet target differential, affine
endpoints and gain reserves, $u_*,u_{\rm mix},d_*,d_{\rm mix},d_4$,
native slack identities and coefficient ratios, all four component
supports, both contact Jacobians, polynomial variations, extraction
weights and dual signs. Its optional `--source-root` mode checks the
six specified immutable prior files and virtual append capacity.
The continuum norm, uniformity, exact minimax and causal assertions
follow from the analytic proofs, not from finite arithmetic tests.

For owner-approved continuation of the same open
[Requests #1246](https://github.com/the-omega-institute/trureturing-requests/issues/1246)
cited by [Theory PR #1224](https://github.com/the-omega-institute/trureturing-source-theories/pull/1224),
the exact additional formalization targets are Theorem 23.1
((23.2)–(23.3), including the $K$ coefficient), Theorem 24.1
((24.1), the native quartic LP and its saturation including leading
threshold equality), Proposition 24.2 ((24.2)–(24.4), full pre-seed
randomized/stopped cap-four scope), and Theorem 25.1
((25.1)–(25.9), known-plus interior $J\subset(d_*,d_4)$ and
unknown-label interior $J\subset(d_{\rm mix},d_4)$). These are proposed
additional targets, not claims that the original reserve-restricted
request or its existing formal coverage already includes this extension.

General quartic LP limits away from the explicit branch still use fixed
mass intervals; an arbitrary oscillating lower mass bound need not give
one common LP limit. The explicit branch and all finite-time inequalities
here are uniform for arbitrary $m_0(T)$. Known-minus equality, finite-time
endpoint attainment, the boundary layers at the displayed thresholds,
other native faces and graph/gain variation remain unproved here. No
global novelty claim, acceptance or publication decision is made.

## 追加锚（本行以下为增补区）

## 27. Exact finite fixed-age attainment at every horizon

Use the graph pair, nonnegative initial states, physical mass interval and
mass-proportional calibration of §2. The entire bounded Borel error curve is
fixed with the physical endpoint before any private seed, and loss is expected
absolute error for the same target $x^\top p$.

**Theorem 27.1 (Fixed-age attainment of the whole-record risk).** For every
$T>0$, every noise radius $\delta\geq0$ and every admitted mass interval,
including fixed mass, a known label admits a deterministic design of at most
six ages attaining the whole-record minimax risk. With unknown labels a common
design of at most eighteen ages attains that risk. At zero noise, a common
six-age design recovers the target exactly under either label. These
conclusions also hold on the prepared positive metric graphs of §6 with the
same known balanced boundary drive.

**Proof.** In the orientation chart $Q_+=I$, $Q_-=U$, the common-coordinate
parameter is $(Q_i p,\alpha)$ for native label $i$. Both observation and
target are restrictions of common linear maps,
$$
G(d,\alpha)(t)=b^\top e^{-tL}d+\alpha_0+\alpha_1t+\alpha_2t^2,
\qquad \ell(d,\alpha)=x^\top d.
$$
The identities follow from $Ub=b$ and $Ux=x$. The signal space $\mathcal H_T$
is spanned by $1,t,t^2$ and the exponentials of the three positive
eigenvalues, and carries the supremum norm on $[0,T]$.

For each allowed ordered label pair $(i,j)$, let $C_{ij}$ be the compact convex
set of parameter differences from the two respective native physical sets in
the common chart. The common equilibrium with mass one and zero calibration
gives $0\in C_{ij}$, including for fixed mass. Put $\varepsilon=2\delta$ and
$$
V_{ij}=\max\{\ell(z):z\in C_{ij},\ \|Gz\|_\infty\leq\varepsilon\},
\qquad V=\max_{i,j}V_{ij}.
$$
Each feasible chord gives two fixed endpoints with identical full records.
Assign the opposite errors $-Gz/2$ and $Gz/2$ to the first and second endpoint,
respectively. Coupling the private seed gives identical output laws for the
two worlds even with full access. The triangle inequality gives the lower
bound $V/2$.

For positive noise, fix a component $C=C_{ij}$. On the convex domain
$G(C)+\varepsilon B$, where $B$ is the unit ball of $\mathcal H_T$, set
$$
w(v)=\max\{\ell(z):z\in C,\ \|Gz-v\|_\infty\leq\varepsilon\}.
$$
This finite function is concave by convex combinations of feasible chords.
Zero is interior to its domain because $0\in G(C)$ and $\varepsilon>0$.
A supporting supergradient $\eta$ at zero exists by finite-dimensional
concavity. Applied at $v=Gz-u$ for each $z\in C$ and
$\|u\|_\infty\leq\varepsilon$, its inequality gives
$$
\ell(z)-\eta(Gz)+\eta(u)\leq w(0).
$$
Taking both independent maxima and using the reverse bound from norm duality
for primal feasible chords gives the exact attained identity
$$
V_{ij}=h_C(\ell-\eta G)+\varepsilon\|\eta\|,
$$
where $h_C$ is the support function of $C$.

The dual unit ball is the compact convex hull of signed time evaluations, by
polarity. For $\eta\ne0$, represent $\eta/\|\eta\|$ in this hull. If $z_*$ is
a primal maximizer, the two inequalities in
$$
\ell(z_*)\leq h_C(\ell-\eta G)+\eta(Gz_*)
\leq h_C(\ell-\eta G)+\varepsilon\|\eta\|=\ell(z_*)
$$
are equalities. Every signed evaluation with positive weight in the
representation therefore has value $\varepsilon$ on $Gz_*$.

The actual heat port rules out constant optimal contrasts in positive noise.
For the integer matrix $A=512L$ of §2,
$$
\det[b,Ab,A^2b,A^3b]=1294147161629392896,
\qquad
\det[b,Lb,L^2b,L^3b]=\frac{2410536933}{33554432}.
$$
Indeed the last three columns of the first determinant are
$(12288,-4352,-3584,-4352)^\top$,
$(201719808,-75562240,-50593792,-75563776)^\top$ and
$(3317761572864,-1308970976000,-699744123392,-1309046473472)^\top$.
The nonzero determinant and symmetry of $L$ give four distinct eigenvalues
with a nonzero projection of $b$ at each. If $Gz$ is constant, its three
positive-mode coefficients vanish by uniqueness of the exponential-polynomial
expansion, so the initial-state difference is constant. Then $\ell(z)=0$.
On the other hand, for every ordered pair, start at the common mass-one
equilibrium with zero calibrations and perturb the first native endpoint
by a small positive multiple of $x$. This preserves mass and positivity,
has a positive target contrast, and has signal norm below $\varepsilon$
for sufficiently small perturbation. Thus $V_{ij}>0$, and $Gz_*$ is
nonconstant.

The derivative of $Gz_*$ belongs to the five-dimensional span of $1,t$ and
the same three positive-mode exponentials. A nonzero real exponential
polynomial with distinct real exponent blocks of total multiplicity $d$
has at most $d-1$ zeros, counted with multiplicity on a compact interval.
To see this, divide by the exponential of one block and differentiate.
This reduces that block's multiplicity by one and leaves the remaining
degrees bounded by their previous values. If the derivative is nonzero,
induction and Rolle's theorem with multiplicities give the bound. If it
vanishes identically, the original function is a nonzero exponential and has
no zeros. This gives at most four interior critical points for $Gz_*$.
Every interior signed contact has zero derivative, so each component uses
at most four interior ages and the two endpoints. Combining evaluations at
the same age gives coefficients $c_a$ with
$\eta=\sum_a c_a\operatorname{ev}_{t_a}$ and
$\sum_a|c_a|\leq\|\eta\|$. For $\eta=0$ no read is needed for the component.
If a chord from that component satisfies $|Gz(t_a)|\leq\varepsilon$ at the
chosen ages, the dual identity gives $\ell(z)\leq V_{ij}$.

Use the union of the component ages. The endpoints are common, so one
component needs at most six reads and four components together need at
most $2+4\cdot4=18$. Given the finite record, take the midpoint of the
target range of all compatible native endpoints, with compatibility defined
by the original noise bound at those ages. Each actual endpoint is
compatible, and any ordered pair of compatible endpoints obeys both
endpoints' noise constraints and its component certificate. The compatible
target diameter is at most $V$. Compactness of the native sets implies
the feasible records form a closed set. Along convergent feasible records,
taking convergent subsequences of maximizing or minimizing endpoints proves
upper semicontinuity of the largest target and lower semicontinuity of the
smallest target. The midpoint with a fixed value off the feasible set is
Borel and attains risk at most $V/2$.

At zero noise select six evaluations spanning $\mathcal H_T^*$. They exist
because all evaluations together separate its functions. Agreement at these
ages makes a contrast identically zero, so the cyclicity argument gives zero
target contrast for all compatible pairs, including across labels. The same
Borel midpoint recovers the target.

For the prepared diffusion, subtract the common known tip response to the
drive of §6 at each selected age and use the same estimator. For the
lower bound, add that response to the common full record of the two fixed
worlds. The intertwining of the physical positive lift preserves the initial
mass and target, and the integrated boundary drive has zero terminal
mass change. This gives the same exact risks and read budgets.

## 28. Provenance and remaining query bounds

The finite-dimensional duality and signed-evaluation representation are
standard convex support arguments. Their combination here with the cyclic
native port and its finite number of contacts gives the all-horizon
attainment statement for this physical model. The explicit shape of the risk
and the designs on the analytic faces in §§16–25 continue to apply on their
respective windows. The strict cap-five gap of §13 makes the known-label
six-age guarantee sharp as a uniform guarantee. The smallest uniform budget
for the unknown-label experiment and the exact cap-five shrinking-window risk
remain open here. The formalization targets are the component dual support
identity, the contact count, and the finite compatible midpoint on the
original physical parameter space.

## 追加锚（本行以下为增补区）

## 29. An exact one-read range on the original heat port

**Theorem 29.1 (A one-read minimax value at every horizon).** Use the exact
graph and gain fixture of §§2 and 27, and write $a=10^{-6}$,
$\varepsilon=2\delta$ and $\theta=\min(1,\varepsilon+a)$. If
$\theta\ge 9/401408$, then at every $T>0$ and every admitted mass window,
including fixed mass one, the whole-record minimax risk for either known
label or the unknown-label experiment is
$$
R_{\mathrm{all}}=R_1=\frac{2+3\theta}{2\sqrt{14}} .
$$
The single fixed age $0$ attains it. Over this range one query is necessary
until $\varepsilon=1-a$. The full-record risk equals the zero-query risk
exactly for $\varepsilon\ge1-a$. The same values and budgets apply to the
prepared metric-graph experiment with the known common balanced drive of §6.

**Proof.** Put $X^*=\sqrt{14}x=(-3,0,1,2)$. Two native endpoints $p,v$
compatible with a common age-zero reading, possibly at different labels,
satisfy $v_0\le p_0+\varepsilon+a$. Positivity and the mass upper bound
give
$$
(X^*)^\top(p-v)\le 2-5p_0+3v_0\le 2+3(\varepsilon+a).
$$
The full target range also bounds the contrast in starred units by $5$.
The Borel compatible-range midpoint from §27 therefore achieves risk at
most $(2+3\theta)/(2\sqrt{14})$ using one read.

For either fixed physical label $i$, take mass-one endpoints $e_3$ and
$\theta e_0+(1-\theta)e_1$, with intercepts $a$ and $0$ and other gains zero.
Their target gap is $(2+3\theta)/\sqrt{14}$. The ideal record contrast is
$a+f_i(t)$, where
$$
f_i(t)=b^\top e^{-tL_i}\big((e_3-e_1)-\theta(e_0-e_1)\big).
$$
It suffices to show $-\theta\le f_i\le\theta/2$ for all $t\ge0$.
Indeed $\theta\ge9/401408>4a$, so these inequalities imply
$|a+f_i|\le\theta-a\le\varepsilon$.

Let $P$ be orthogonal projection onto the zero-sum subspace and set
$B_i=L_i-28P$. The minimum edge weight of $L_+$ is $7$. The minus edge
weights in order $01,02,03,12,13,23$ are
$15/2,9,15/2,11779/1536,26/3,11773/1536$.
Thus $B_i$ is a symmetric Laplacian with nonnegative rates, degree $3$ at
vertex zero, and the same constant kernel vector. The heat semigroup on
zero-sum inputs is $e^{-28t}e^{-tB_i}$.

Let $R$ swap vertices $1$ and $3$ and put
$S_i=(B_i+RB_iR)/2$ and $D_i=(B_i-RB_iR)/2$. The symmetric Laplacian $S_i$
commutes with $R$. For $d=e_3-e_1$, evenness of $b$ and oddness of $d$
give $b^\top e^{-tS_i}d=0$. The only nonzero block of $512D_+$ is the block
on vertices $1,2,3$ with rows $(-1,1,0)$, $(1,0,-1)$ and $(0,-1,1)$.
Its eigenvalues are $0,\pm\sqrt3$. Since $U$ commutes with $R$ and fixes
$b$, $D_-=UD_+U$, $D_ib=0$ and $\|D_i\|=\sqrt3/512$. The columns $B_i b$
are $(3,-3/2,0,-3/2)^\top$ and $(3,-1/2,-2,-1/2)^\top$, respectively.
They are $R$-even, so $\|S_i b\|=3\sqrt6/2$.

By Duhamel's formula, the contraction of the two Laplacian semigroups, and
$D_i b=0$,
$$
\left|b^\top e^{-tB_i}d\right|
\le \int_0^t(t-s)\|S_i b\|\,\|D_i\|\,\|d\|\,ds
= \frac{9}{1024}t^2.
$$
Write $P'_i(t)=e^{-tB_i}$. This matrix is stochastic and
$P'_i(t)_{00}\ge e^{-3t}$ from the no-jump term at vertex zero. It follows
that $1-6t\le P'_i(t)_{00}-P'_i(t)_{01}\le1$. With $C=9/1024$ we obtain
$$
-e^{-28t}(\theta+Ct^2)
\le f_i(t)\le e^{-28t}(-\theta+6\theta t+Ct^2).
$$
The hypothesis gives $C\le392\theta$. The left side is at least
$-\theta$ by $e^{28t}\ge1+392t^2$. Maximizing the two positive terms on
the right individually gives an upper bound
$\theta(6/(28e)+2e^{-2})<\theta/2$. This proves the asserted contrast bound.

The two endpoints with opposite analytic half-contrast errors give the
same full record. They and their entire errors are fixed before any private
seed. Their target half-gap gives the required minimax lower bound. Both
labels separately yield this lower bound, and the one-read upper bound
allows both labels at once.

Without queries the target interval gives risk $5/(2\sqrt{14})$ with its
two mass-one extremal endpoints. For $\varepsilon<1-a$, the one-read upper
bound is strictly smaller. At and above $1-a$, the just-proved lower bound
reaches the zero-query value. On the metric graph, the prepared diffusion
and subtraction of the common drive preserve the one-read estimator,
full-record masking and boundary-work target as in §27.

The threshold $9/401408$ follows from the uniform second-order bound on the
semigroup. Determining the exact earliest one-read threshold remains open.
The independent Codex CLI audit checked the two literal Laplacians,
semigroup constants, native estimator, fixed-world lower bound and the §6
transfer. That transfer uses prepared nonnegative initial data. If a
nonnegative trajectory is required, §6 supplies a sufficiently small common
drive amplitude.

## 追加锚（本行以下为增补区）

## 30. Complete quartic phase diagram for the second physical fixture

This batch continues §§16–26, after the reserved §29. It determines the
remaining quartic faces and extends exact finite-read attainment for that
second fixture. The all-horizon result in §33 transfers Theory #1281,
Theorem 27.1, to this fixture. It does not change the original-fixture
statements in §§2–10 and 27–29 or any earlier theorem's stated scope.
Write $Z$ for `ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION`.

Use exactly $L=L_+$ in (18.1), $L_-=ULU$, $b=e_0$,
$U=I-uu^\top/3$, $u=(0,1,-2,1)^\top$, and
$h=(-3,0,1,2)=\sqrt{14}x^\top$. The native constraints remain
$p\ge0$, $m=\mathbf1^\top p\in[m_0(T),1]$,
$0\le\alpha_0\le m/20$, $0\le\alpha_1\le\epsilon m$,
$|\alpha_2|\le m/20$, with $\epsilon=1/10000$. In particular,
calibration widths remain coupled to their own endpoint masses.
The record is

$$
Y(t)=b^\top e^{-tL_i}p+\alpha_0+\alpha_1t+\alpha_2t^2+e(t),
\qquad X=x^\top p,\quad 0\le t\le T.
$$

The label, native parameters and complete Borel error curve
$\|e\|_\infty\le\delta$ are fixed before the independent private seed;
repeated ages read the same curve. Every causal-policy assertion includes
arbitrary Borel ages, stopping and private randomization under a pathwise
hard cap. Write $R_N$ for its minimax absolute risk and $R_\infty$ for the
whole-record risk; a star multiplies risk by $\sqrt{14}$.
For an ordered native pair $(i,j)$ put $Q_+=I$, $Q_-=U$,
$z=Q_ip-Q_jv$, $D=\alpha-\beta$, and

$$
b_k=b^\top(-L)^k/k!,\qquad
\ell_k=b_kz+D_k\ (k=0,1,2),\qquad \ell_k=b_kz\ (k\ge3).
$$

These are Taylor coefficients. Since $hU=h$, the starred target contrast
is $h(p-v)=hz$. All four ordered components are retained.

**Theorem 30.1 (Full native quartic value and uniform leading risk).** Put

$$
\begin{gathered}
A=573164707946037315623963,\quad
H_{+1}=1146391813892147697399799,\quad
H_{-1}=573192451925917341572087,\\
H_{+2}=573206272006543370083337,\quad
H_{-2}=1146405633972773725911049,\quad
B_0=\frac{2009552547934699}{2009613929280000},\\
V_{+1}(d)=\frac{2A+27150580811371378638848d}{H_{+1}},\qquad
V_{-1}(d)=\frac{A+10086261699070683774976d}{H_{-1}},\\
V_{+2}(d)=\frac{A+24042376525530705952768d}{H_{+2}},\qquad
V_{-2}(d)=\frac{2A+41106695637831400816640d}{H_{-2}},\\
V_0(d)=\frac{A+2209512817790683478753280000d}{1655295116284353581280000},\\
d_2=\frac{2164184598595933436648951}{4419200735534879122391040000},\qquad
d_*=\frac{2303346771004751875}{2326091195337374957568},\qquad
d_4=\frac{4456982046460854859959799}{4419187765167952295362560000}.
\end{gathered}
$$

For every $m_0\in[0,1]$ and every $d\ge0$, the maximum starred
half-target on the native component union with
$\ell_0=\ell_1=\ell_2=\ell_3=0$, $|\ell_4|\le256d$ is

$$
W(d)=\begin{cases}
V_0(d),&0\le d\le d_2,\\
V_{-2}(d),&d_2\le d\le d_*,\\
V_{+1}(d),&d_*\le d\le d_4,\\
B_0,&d\ge d_4.
\end{cases}
\tag{30.1}
$$

All junctions agree. For every $0<a<d_4$ there are $C_a,T_a>0$ such
that for every $0<T<T_a$, $d\in[a,d_4]$, $m_0(T)\in[0,1]$ and
integer $N\ge5$,

$$
|R_\infty^*(T,dT^4,m_0(T))-W(d)|\le C_aT,\qquad
|R_N^*(T,dT^4,m_0(T))-W(d)|\le C_aT.
\tag{30.2}
$$

Thus the assertion includes arbitrarily growing, shrinking, oscillating
and exact-mass-one windows, even when they move concurrently with either
transition. The nonzero $W(0)$ is a jet-LP endpoint, not the zero-error
whole-record risk, which is zero by six exact reads.

**Proof.** We give exact native primal and dual certificates. For
$y=(p_0,p_1,p_2,p_3,v_0,v_1,v_2,v_3)^\top$, let
$C_{ij}=(Q_i,-Q_j)$ and $m_p=(1,1,1,1,0,0,0,0)$,
$m_v=(0,0,0,0,1,1,1,1)$. Define each affine chord by the invertible
rational eight-equation system

$$
m_py=m_vy=1,\quad b_3C_{ij}y=0,\quad
b_4C_{ij}y=-256d,\quad y_k=0\ (k\in Z_f),
\tag{30.3}
$$

where the face data $(f,ij,Z_f)$ are

$$
(+1,++,(1,4,6,7)),\quad(-1,--,(1,2,4,7)),\quad
(+2,++,(0,1,6,7)),\quad(-2,--,(0,1,2,7)).
$$

This specifies the exact physical endpoints without expanded coordinate
lists. Set $D_k=-b_kC_{ij}y$ for $k=0,1,2$, and realize the gains by

$$
\alpha_0,\beta_0=\frac1{40}\pm\frac{D_0}2,\qquad
\alpha_1,\beta_1=\frac\epsilon2\pm\frac{D_1}2,\qquad
\alpha_2,\beta_2=\pm\frac{D_2}2.
\tag{30.4}
$$

The $+1,+2,-2$ chords are nonnegative and satisfy
$|D_0|<1/20$, $|D_2|<1/10$, $|D_1|\le\epsilon$ respectively on
$[d_*,d_4]$, $[d_{2+},d_*]$, $[d_2,d_*]$, where

$$
d_{2+}=\frac{1082088844277810211196663}{2209603610359171267952640000}
<d_2.
$$

Their nonprescribed coordinates and slope reserves are strict on the
open intervals. The $-1$ chord has these properties only on
$[d_*,d_{4-}]$, where

$$
d_{4-}=\frac{318355366887181560407441}{315655805713177777274880000}
<d_4,\qquad
\frac{48(4603313833317175918592d_{4-}-3448531492259069961)}{H_{-1}}
=\epsilon.
$$

Its dual bound below remains valid beyond this physical endpoint. No
plus-label slope reserve is transferred to that minus chord. Substitution
in (30.3) gives half-target $V_f(d)$ for all four faces. All reserves
follow by rational inequalities at the endpoints of these affine chords.

For each same-label face let $r_f=A/(2H_f)$. The complete native dual is

$$
\frac h2-a_{3f}b_3Q_i-a_{4f}b_4Q_i=r_fw_f,
\tag{30.5}
$$

with exact tuples $(w_f,H_fa_{3f},H_fa_{4f})$

$$
\begin{aligned}
+1:&\ ((1,-3,1,1),-366375394087106772992,-106056956294419447808),\\
-1:&\ ((1,-1,-1,1),-38750641921122631680,-39399459761994858496),\\
+2:&\ ((-1,-1,1,1),-616498862410845650944,-93915533302854320128),\\
-2:&\ ((-1,-1,-1,3),-944123614576829792256,-160573029835278909440).
\end{aligned}
$$

Both coefficients in each row are negative. The high/low support groups
are respectively $(\{0,2,3\},\{1\})$, $(\{0,3\},\{1,2\})$,
$(\{2,3\},\{0,1\})$, $(\{3\},\{0,1,2\})$; every omitted vertex
has a strict coefficient gap. Since $\max w_f>0>\min w_f$, both native
supports are attained at mass one for every lower mass bound. There is
no gain residual. Thus the half-target is at most
$r_f(\max w_f-\min w_f)+256|a_{4f}|d=V_f(d)$ independently of primal
feasibility. This uses the full native mass geometry.

Put $P=2303346771004751875$, $Q=2326091195337374957568$. Direct subtraction
gives the two exact switch certificates

$$
\begin{aligned}
V_{+1}-V_{-1}
&=\frac{3A(Qd-P)}{657103134672640049045617226107160603776817810513},\\
V_{+2}-V_{-2}
&=\frac{3A(Qd-P)}{657126899656831533257728635632631624691379090513}.
\end{aligned}
\tag{30.6}
$$

The denominators are positive. Hence minus dominates immediately below
$d_*$ and plus immediately above it in the leading jet LP. The relevant
vertex-zero coordinate in (30.3) vanishes there. The earlier $d_{\rm mix}$
was a sufficient dominance bound, not this switch. Equation (30.6) does
not locate the crossing at positive time.

For the remaining slope face define a common-coordinate temperature
contrast $z(d)$ by

$$
\mathbf1^\top z=0,\quad b_1z=\epsilon,\quad b_3z=0,\quad b_4z=-256d.
\tag{30.7}
$$

Its native minus contrast $n=Uz$ has $n_0,n_1,n_2<0<n_3\le1$ on
$[0,d_2]$, with $n_3=1$ only at $d_2$. Taking componentwise positive
and negative parts, the exact realization is

$$
p=n^++(1-n_3)\mathbf1/4,\qquad
v=n^-+(1-n_3)\mathbf1/4.
\tag{30.8}
$$

Both masses are one and all eight coordinates are positive if $d<d_2$.
Use $D_1=-\epsilon$, $\alpha_1=0$, $\beta_1=\epsilon$ and (30.4)'s
interior offset/quadratic splitting; rational endpoint substitution gives
$|D_0|<1/20$, $|D_2|<1/10$ on the closed interval. The common-coordinate
identity is

$$
\begin{gathered}
\frac h2=\gamma_1b_1+\gamma_3b_3+\gamma_4b_4,\\
\gamma_1=\frac{A}{165529511628435358128}>0,\quad
\gamma_3=-\frac{71411222521191989248}{1149510497419689987},\quad
\gamma_4=-\frac{17981061342697619456}{3448531492259069961}<0.
\end{gathered}
\tag{30.9}
$$

On the lower-jet kernel $hz/2=-\gamma_1D_1+\gamma_4\ell_4$.
For every ordered component, the actual boxes give
$D_1\ge-\epsilon m_v\ge-\epsilon$. Therefore (30.9) bounds the entire
union by $\gamma_1\epsilon+256|\gamma_4|d=V_0(d)$, attained by (30.7)–(30.8).
It remains valid when labels tie and needs no component separation.

For the mixed components, the inherited support certificates (20.1) at
$c=0$ give the exact half-target bounds

$$
B_{+-}(0)=\frac{1339705814174699}{2009613929280000}<\frac7{10},\qquad
B_{-+}(0)=\frac{53589755728487}{80377243353600}<\frac7{10}.
$$

These follow from the native spatial and coupled slope supports of
(20.2), not enlarged independent gain boxes. Rational comparison gives
$V_{-2}(d_2)>7/10$ and $V_{+1}(d_*)>7/10$. On $[d_2,d_*]$, (30.5)
for $-2$ and $+2$, together with (30.6), bounds every component by the
attained $V_{-2}$; on $[d_*,d_4]$ use $+1$ and $-1$. Below $d_2$ use
(30.9). All junction identities hold by substitution. The plateau is
Theorem 24.1: its upper bound uses the largest window and its lower
pair has mass one. This proves (30.1).

For (30.2), at the five fixed quartic Chebyshev ages, interpolation of a
compatible chord and the uniformly bounded fifth heat remainder gives
$\ell_j=O(T^{4-j})$ for $j<4$ and $|\ell_4|\le256d+O(T)$.
Apply the appropriate certificate above, using (30.6), (30.9) and the
mixed bounds for competitors. This proves an upper bound $W(d)+C_aT$
through both ties. The finite-data compatible-target midpoint is Borel:
compact native parameter sets give a closed feasible data set and
semicontinuous extrema; extend it arbitrarily off that set.

For the matching lower bound, start with the relevant mass-one pair
(30.3) or (30.8), and contract both complete parameters by $A_0T$ toward
a uniform mass-one relative-interior anchor. The zero-mass six-jet
inverse of $Z$, §38, prescribes the four lower jets of the signed quartic
Chebyshev polynomial while preserving jets four and five. The correction
costs $O(T)$. A sufficiently large fixed $A_0$ supplies native slack and,
because $d\ge a>0$, an $O(T^5)$ strict band margin absorbing the fifth
remainder. The resulting half-target loses only $O(T)$, uniformly over
the finitely many closed branches. Opposite complete analytic half-contrast
errors give identical whole records before the seed. Their target half-gap
bounds every procedure, including randomized ones. Upper bounds hold on
$[0,1]$ and lower pairs have mass one, proving the stated uniformity. No
infinite-data measurability interchange is used.

## 31. Exact five-read continuation on all three open quartic phases

**Theorem 31.1 (Unknown-label attainment and minimum hard cap).** For every
compact $J$ contained in any one of $(0,d_2)$, $(d_2,d_*)$, $(d_*,d_4)$,
there is $T_0(J)>0$ such that for all $d\in J$, $0<T<T_0(J)$ and every
$m_0(T)\in[0,1]$, five deterministic ages in $[0,T]$, depending only on $(T,d)$ and fixed
before seeing data, attain $R_\infty(T,dT^4,m_0(T))$. Every cap $N\ge5$ has that exact
value, and five is the minimum hard cap for sufficiently small $T$.
The attaining components are respectively minus slope, minus second,
and plus first. On the slope phase one affine dual estimator serves both
labels, even if components tie. No five-read assertion is made at the
three phase boundaries themselves.

**Proof.** Here is an exact implicit design and its native estimator.
In common coordinates the five tangent signals come from the temperature
directions and calibration directions

$$
\begin{aligned}
+1:&\ e_0-e_3,\ e_2-e_3;\quad 1,t,t^2,\\
-2:&\ U(e_1-e_0),\ U(e_1-e_2);\quad 1,t,t^2,\\
\mathrm{slope}:&\ e_0-e_3,\ e_1-e_3,\ e_2-e_3;\quad 1,t^2.
\end{aligned}
$$

All temperature directions have zero mass. The affine bases are
$e_3-e_1$, $U(e_3-e_1)$ with zero gains, and zero temperature with fixed
$D_1=-\epsilon$, respectively. The lower-five-jet determinants in the
orders displayed are

$$
-\frac{H_{+1}}{108086391056891904},\qquad
\frac{H_{-2}}{108086391056891904},\qquad
\frac{3448531492259069961}{1125899906842624}.
\tag{31.1}
$$

Let $H_j(t)$, $0\le j\le4$, be the unique tangent signals whose first
five Taylor coefficients are the standard basis, and $g_b$ the unique
signal in the affine span with those five coefficients zero. Thus
$H_j(t)=t^j+O(t^5)$ and $g_b(t)=O(t^5)$. Set

$$
G_j(T,s)=T^{-j}H_j(Ts),\qquad
F(T,d,s)=\frac{g_b(Ts)}{2dT^4}+\sum_{j=0}^4q_jG_j(T,s).
\tag{31.2}
$$

The contact equations prescribe values $(-1,1,-1,1,-1)$ at
$0,s_1,s_2,s_3,1$, and $\partial_sF=0$ at the three interior nodes.
At $T=0$ their solution is

$$
F=-C_4(2s-1)=-1+32s-160s^2+256s^3-128s^4,\quad
(s_1,s_2,s_3)=\left(\frac{1-1/\sqrt2}{2},\frac12,
\frac{1+1/\sqrt2}{2}\right).
$$

The eight-equation Jacobian has a Vandermonde value block, zero
value/node block and derivative/node diagonal $(-128,64,-128)$; its
exact determinant is $256\sqrt2$. Uniform implicit continuation on $J$
gives $q-q^0,s-s^0=O(T)$. Uniform $C^2$ control makes $\partial_sF$
nonzero away from the three node neighborhoods and strictly monotone
inside each. These are its only three interior zeros. Consequently
$|F|\le1$ on the entire interval, rather than merely at the contacts.

The actual chord is

$$
g_T(t)=g_b(t)+2d\sum_{j=0}^4T^{4-j}q_jH_j(t),
\qquad t_i=Ts_i\in[0,T].
\tag{31.3}
$$

Its lower-five-jet vector is $(0,0,0,0,-256d)+O(T)$.
For $+1,-2$, the endpoint supports, zeros and masses in (30.3) persist;
the strict reserves on $J$ make the continued endpoints physical. For
the slope chart, the sign pattern of (30.7) persists with $n_3<1$
uniformly, so (30.8) gives positive mass-one endpoints. Its fixed slope
bounds remain exact and other gains interior. Errors $-g_T/2,+g_T/2$
are admissible analytic complete curves fixed before the seed. They
produce the same whole record and the continued target half-gap is a
lower bound for every allowed policy.

For the upper bound, let $a_j$ be the full starred target of the
temperature part of $H_j$. The unique sample weights satisfy

$$
\sum_{i=0}^4\nu_iH_j(Ts_i)=a_j\quad(0\le j\le4),\qquad
T^4\nu\longrightarrow a_4(16,-32,32,-32,16),\quad
\|\nu\|_1=O(T^{-4}).
\tag{31.4}
$$

Here $a_4<0$, so each weight has its contact's sign. Write the full
common-coordinate residual target row as
$(\rho_T,-\mu_0,-\mu_1,-\mu_2)$ after subtracting the sample functional.
For any complete parameter, removing its first five jets with the $H_j$
leaves $O(t^5)$. Applying the weights makes this $O(T)$ uniformly over
the full native set, so the residual converges to twice (30.5) or (30.9).

On $+1,-2$, all three calibrations are tangent and
$\mu_0=\mu_1=\mu_2=0$ exactly. The two spatial tangent equalities and
$\rho_T\mathbf1=0$ force the appropriate native spatial row to equal
$r_Tw_f$ exactly, with $r_T=2r_f+O(T)>0$. Its full native range is
$[r_T\min w_f,r_T\max w_f]$ for every mass window. Thus the affine
known-label estimator and its exact starred radius are

$$
\widehat X_f=\frac{\sum_i\nu_iY(Ts_i)+r_T(\max w_f+\min w_f)/2}{\sqrt{14}},
\qquad
r_f^*(T,d)=\delta\|\nu\|_1+\frac{r_T(\max w_f-\min w_f)}2.
\tag{31.5}
$$

Support equality and the weight signs identify this radius with
$h(p_T-v_T)/2$, the whole-record lower bound.

On the slope chart all zero-mass temperature directions are tangent,
$\mu_0=\mu_2=0$ exactly, and $\rho_T$ is constant with zero sum, hence
zero. This holds in both labels. Also $\mu_1=2\gamma_1+O(T)>0$.
The actual coupled box gives residual range $[-\epsilon\mu_1,0]$;
both extremes are attained at mass one. The single estimator serving
every label is therefore

$$
\widehat X_0=\frac{\sum_i\nu_iY(Ts_i)-\epsilon\mu_1/2}{\sqrt{14}},
\qquad
r_0^*(T,d)=\delta\|\nu\|_1+\frac{\epsilon\mu_1}2
=\frac{h(p_T-v_T)}2.
\tag{31.6}
$$

For $+1$, interpolation at these same five ages applies the $-1$
certificate to give competing $--$ half-gap $V_{-1}(d)+O(T)$.
Equation (30.6) gives a uniform strict gap on $J\subset(d_*,d_4)$;
the mixed bounds stay below $7/10+O(T)$. The compatible-range midpoint
over both native labels consequently has exactly (31.5)'s radius.
For $-2$ use $+2$, the second identity in (30.6), and the same mixed
bounds on $J\subset(d_2,d_*)$. Compactness again makes this midpoint
Borel. The label-specific affine estimator (31.5) itself is not asserted
to serve both labels. On the slope face (31.6) already proves the union
upper bound without a strict gap.

Every upper bound holds on $[0,1]$ and every lower pair has mass one,
proving uniformity for all moving windows. Finally the inherited
pre-seed physical-prior bound (24.3) gives
$R_4^*\ge B_0-C\sqrt T$ against arbitrary randomized, clustered,
repeated and stopped causal queries. On each stated compact $J$,
$W(d)$ is uniformly strictly below $B_0$, whereas the exact radius
above is $W(d)+O(T)$. Thus $R_4>R_5$ for small $T$.
This cap lower bound relies on those inherited physical priors; contact
counting alone would not prove it.

## 32. Uniform singular continuation toward the quintic scale

**Theorem 32.1 (Five reads and the next time coefficient).** For every
$0<\bar d<d_2$ there exist $T_0,\eta_0>0$ such that exact unknown-label
five-read attainment, the same exact value for every cap $N\ge5$, and
minimum hard cap five hold uniformly for every moving $m_0(T)\in[0,1]$ on

$$
0<T<T_0,\qquad 0<d=\delta/T^4\le\bar d,\qquad \eta=T/d\le\eta_0.
\tag{32.1}
$$

The exact unstarred radius $r_5=R_5=R_\infty$ satisfies

$$
\sqrt{14}\,r_5(T,d)=V_0(d)+K_5T+O(dT+T^2/d),\qquad
K_5=\frac{73486349869160416903168}{19427061449406873616875}>0.
\tag{32.2}
$$

In particular, along every regime $T^5\ll\delta\ll T^4$,

$$
R_\infty^*=\gamma_1\epsilon+256|\gamma_4|\frac\delta{T^4}
+K_5T+o(T),
\tag{32.3}
$$

with exact five-read attainment and minimum hard cap five. This does not
include $d=0$ or the fixed-ratio quintic transition. The inherited
strictly subcritical quintic range still requires six reads.

**Proof.** In the slope chart the first five jets of $g_b$ vanish, and

$$
k_5=\ell_5(g_b)=\frac{1147790301823959049}{3955342753382400000}>0.
$$

Replace the forcing in (31.2) by
$\eta[g_b(Ts)/T^5]/2$, which is smooth in independent $(T,\eta)$ at
$(0,0)$. The same nonsingular contact equations give
$q-q^0,s-s^0=O(T+\eta)$. The unnormalized native perturbation in (31.3)
is $O(dT+d\eta)=O(T)$ because $d\eta=T$. The entire closed interval
$[0,\bar d]$ has uniform native reserves in (30.8) and in the free gains.
Thus the continued pair stays physical as $d\downarrow0$. At the
separated nearby ages, $\|\nu\|_1=O(T^{-4})$; the full-space residual
remains $O(T)$, with $\mu_1=2\gamma_1+O(T)>0$ and exactly zero spatial
residual. Equation (31.6), the identical-whole-record pair and (24.3)
prove (32.1), including the minimum cap.

For the coefficient, put $h_{54}=\ell_5(H_4)$. First-order forcing is
$v s^5$ with $v=k_5\eta/2-128h_{54}T$. The monic polynomial $P_5$
vanishing at the five limiting contacts has $s^4$ coefficient $-5/2$.
Interior contact motion contributes zero in the linearized value equations
because those contacts are stationary. Interpolating $s^5-P_5$ therefore
gives

$$
q_4=-128-\frac52v+O((T+\eta)^2)
=-128-\frac54k_5\eta+320h_{54}T+O((T+\eta)^2).
$$

The exact starred half-target is

$$
\gamma_1\epsilon+d(a_1T^3q_1+a_3Tq_3+a_4q_4),\qquad
(a_1,a_3,a_4)=2(\gamma_1,\gamma_3,\gamma_4).
$$

Its leading part is $V_0(d)$. The remaining singular first-order term is
$-5a_4k_5d\eta/4=K_5T$, since
$K_5=-5\gamma_4k_5/2$. Other first-order terms are $O(dT)$ and the
quadratic remainder is $O(T^2/d)$ uniformly on (32.1), proving (32.2).
When $d\to0$ and $T/d\to0$, both errors are $o(T)$, proving (32.3).

## 33. Transfer of the all-horizon finite-read theorem to the second fixture

**Theorem 33.1 (Eighteen-age guarantee, including ties).** For the entire
native experiment of §§16–26, every $T>0$, $\delta>0$ and
$m_0\in[0,1]$ admit a deterministic fixed design of at most eighteen
actual ages in $[0,T]$ attaining the unknown-label whole-record minimax
value. A known label needs at most six ages. At $\delta=0$, any six
distinct ages in $[0,T]$ suffice for exact recovery even with unknown
label. These statements apply at each $T$ to arbitrary moving windows,
without regular-face or small-time assumptions. Eighteen is an upper
bound, not a minimum. In particular finite attainment holds at $d_2,d_*$,
$d_4$ and their positive-time boundary layers, without asserting that
five ages suffice there or specifying any positive-time transition curve.

**Proof.** This is the transfer of Theory #1281, Theorem 27.1, from its
original §2 graph and gain fixture to the distinct second fixture, rather
than a new general eighteen-read principle. We check the required signal
space and native cones here.

The shared space from $Z$, (38.5)–(38.6), is

$$
\mathcal S=\operatorname{span}\{1,t,t^2,e^{-\lambda_1t},
e^{-\lambda_2t},e^{-\lambda_3t}\},\qquad \dim\mathcal S=6,
$$

with distinct positive physical rates. On zero-mass temperature directions
$e_0-e_3,e_1-e_3,e_2-e_3$ followed by calibration directions $1,t,t^2$,
the first-six-jet determinant for the literal (18.1) matrix is

$$
\det J_6=\frac{1229684860946055183924101093}{138350580552821637120}\ne0.
$$

Constants plus these zero-mass directions cover all parameters; a constant
temperature can be canceled by an offset and has zero target. Thus six
zero jets force zero centered temperature and zero target. Consequently
$\Lambda(g)=hz$ is a well-defined common functional on $\mathcal S$,
independent of native label. Each ordered component has a compact convex
signal polytope $K_{ij}$ with zero in its interior in $\mathcal S$:
use the six-jet inverse at a common native relative-interior anchor, with
mass one if the window is exactly one. This verifies the physical
hypotheses of the transferred argument.

For a component maximize $\Lambda(g)$ over
$K_{ij}\cap\{\|g\|_{[0,T]}\le2\delta\}$ and let $g_{ij}$ be an optimizer.
It is nonconstant: constants have zero target, whereas interiority at
zero supplies a small strictly feasible signal with positive target.
Both convex constraints have a common strict interior point. In this
six-dimensional space the normal-cone sum rule gives

$$
\Lambda=n+\sum_{t\in C_{ij}}u_t\operatorname{sign}(g_{ij}(t))\,
\operatorname{ev}_t,\qquad
n\in N_{K_{ij}}(g_{ij}),\quad u_t\ge0,\qquad
C_{ij}=\{t:|g_{ij}(t)|=2\delta\}.
\tag{33.1}
$$

Indeed the interval-norm ball is the intersection of signed evaluation
half-spaces; its normal cone is generated by the active signed evaluations.
The active set is compact and a strict inward direction makes this cone
closed; separation proves the identity. If the optimizer is interior to
the norm ball the sum is empty. This uses finite-dimensional separation,
not infinite-dimensional dual attainment.

A nonconstant $g\in\mathcal S$ has derivative in the five-dimensional
extended Chebyshev space spanned by $1,t,e^{-\lambda_1t},
e^{-\lambda_2t},e^{-\lambda_3t}$. A nonzero member has at most four
zeros counting multiplicities. To see the zero bound directly, induct on
the number of real exponential roots, allowing the repeated zero root:
divide by a positive exponential and differentiate to remove one root,
then apply Rolle with multiplicities. Every interior contact is a zero
of $g'$. Hence $C_{ij}$ has at most four interior ages and the two
possible endpoints. For any $f\in K_{ij}$ satisfying the band just at
these contacts, (33.1) gives

$$
\Lambda(f)\le h_{K_{ij}}(n)+2\delta\sum_tu_t=\Lambda(g_{ij}).
$$

Thus at most six ages preserve that component's continuum optimum.
Take the union of the four component designs. Shared endpoints give at
most $4\cdot4+2=18$ ages, and each component's finite-data maximum
half-gap equals its continuum maximum half-gap. Their union's maximum is
the maximum of these four values. The Borel compatible-target midpoint
attains that radius. A maximizing continuum pair, with opposite analytic
half-contrast errors fixed before the seed, has identical whole records
and supplies the matching lower bound for every causal or whole-record
procedure with private randomness. Tied components and singular native
faces are included. The unknown-label sets are kept as a union; taking
their convex hull before imposing the band is not justified.

At zero noise the same extended Chebyshev bound makes any six distinct
evaluations unisolvent in $\mathcal S$. Equal six readings therefore give
identical signals and common target, so a finite-data Borel estimator
recovers it. For a known label only its one component is needed.

The argument also gives an implicit finite optimization: optimize over
each compact six-dimensional polytope with the norm tested at $0,T$ and
the at most four interior roots of $g'$, then use an optimizer's contacts.
It does not provide elementary positive-time phase formulas or numerical
certificates for them.

## 34. Provenance, exact replay and formalization scope of this batch

The author proof and separate independent Codex CLI audit are the supplied
`quartic/proof.txt` and `quartic/audit.txt`, at Theory pin
`68c58f89f8ff752eed829672d93f76b2945c5a8a`. This preparation used the
`theory-volume-template` skill to edit that supplied research into an
append; it was not another independent mathematical audit. The author
and audit were separate Codex workers, not asserted to be different model
families or Pro/sshx seats. The audit was serial to the author proof and
approved the stated mathematical scope, with the attribution correction
now explicit in §33. It independently replayed the rational calculations
without their writing entry points, checked native formulas and dual rows,
and reran all five 160-digit finite-time diagnostics. Preparation checked
the standard-library exact replay separately.

The mathematical status is ordinary repository-derived proof. The
all-scale jet framework and six-jet right inverse remain attributed to
$Z$, §§28–29 and 38–40; the passive lift to its existing sources; the
saturation and pre-seed cap-four prior to §§23–24; the exposed-face
continuation method to §17; and the all-horizon finite-read principle to
Theory #1281, Theorem 27.1. The new content is the complete explicit
second-fixture quartic formula, its native label switch and remaining
faces, their finite-time and singular five-read continuation, and the
verification of the all-horizon principle's hypotheses for this fixture.
No external-literature priority claim is made.

For portable finite algebra checking, the sole required input is the
companion `portable_replay.py`; run `python3 -B portable_replay.py`.
It uses only Python's standard library, with exact rational arithmetic and
exact arithmetic in $\mathbb Q(\sqrt2)$, and has no source, network or
file input/output. It reconstructs (18.1), all four affine endpoint
systems, physical reserves and omitted-vertex gaps, the native duals,
phase identities, mixed supports, six-jet inverse and target, tangent
determinants, contact Jacobian, extraction weights and $K_5$. The analytic
proofs above, rather than that finite replay, establish uniform implicit
existence, whole-interval norms and minimax/cap statements. The supplied
`verification.json` records the original exact checks; its author checker
uses SymPy and is not needed for this portable replay.

The separate supplied `finite-verification.json` records five 160-digit
mpmath diagnostics: a plus instance below the prior sufficient
$d_{\rm mix}$, a minus-second instance, a slope instance and two singular
$d=\sqrt T$ instances. The independent audit reran them, including direct
matrix-exponential contact checks. They are diagnostics, not interval
enclosures, numerical $T_0$ bounds or substitutes for whole-interval proof.
Neither those numerical outputs nor exploratory LP scripts are duplicated
in this append or required for the exact standard-library replay.

For the same owner-approved continuation associated with Requests #1246,
the additional proposed formalization targets are Theorem 30.1, including
the full coupled native LP, all four ordered components, exact thresholds,
leading-only switch and arbitrary-window quantifiers in (30.1)–(30.2);
Theorem 31.1, including exact finite-time contact existence, native support
identities and Borel union midpoint, uniform attainment on all three open
phases and the inherited randomized/stopped cap-four separation;
Theorem 32.1, including the two-parameter domain, uniform physical
realization, exact $K_5$, remainder and strict intermediate-scale
quantifiers; and Theorem 33.1, including well-defined common target,
component normal cones, extended Chebyshev contact bound, finite Borel
midpoint, pre-seed masking and zero-noise unisolvence for the second
fixture. These are proposed targets, not existing coverage or Lean/kernel
verification claims. The earlier targets in §26 remain attributed there.

Both literal Laplacians are symmetric conservative connected graph
Laplacians with strictly negative off-diagonals, and $U$ fixes the port,
constant vector and target; $U$ is not a positive map. The accepted fixed
small positive metric-graph lift $E_i$ is positive, mass-preserving and
has actual tip-zero trace $e^{-tL_i}p$. It therefore transfers every
construction here with the same ages, native gains, errors, targets and
transcripts. This is passive diffusion with zero applied injection; the
previously established common balanced drive may also be subtracted.
No signed native temperature, positive-reflection assumption, replacement
by a driven-current observation or extrapolated age is used.

The exact positive-time locations and minimum budgets in the boundary
layers at $d_2,d_*,d_4$ remain open here; §33 supplies an upper cap of
eighteen there, not minimum eighteen or boundary five-read attainment.
The construction of §32 excludes zero ratio and the fixed-ratio quintic
transition. Other graph/gain fixtures and active mass-boundary phases are
not settled: mass-one extremizers explain the uniform moving-window
values here, rather than a new active mass switch. No build, formalization,
repository publication or formal acceptance is claimed by this batch.

## 追加锚（本行以下为增补区）
