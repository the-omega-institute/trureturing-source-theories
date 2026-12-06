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
