# Zero-net control and heat spectral inversion, continuation III

Author: The Omega Institute
License: CC-BY-4.0

> This volume uses the native `generic-v1` atomizer. Published source bytes,
> numbering and atoms are immutable; additions and linked corrections follow
> the final append anchor. These are ordinary analytical proofs, not Lean/kernel
> verification or frozen coverage.

## 90. Scope, physical model and earlier results

This volume continues [Continuation II §§87–89](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_II.md#87-exact-minimax-dc-recovery-at-prescribed-heat-ages), published in [Theory #1301](https://github.com/the-omega-institute/trureturing-source-theories/pull/1301), without changing that 4,974-line source. The exact comparison revision is `3472de2ad6214a9a769b006ce3b4c710349bfa9a`. Use precisely the positive complete-network realization, fixed masses, fixed port frame, known matrix terms and exact physical normalization of II §87 equations (6)–(10). The active law has at most $q$ unknown nodes in $[a,a+\epsilon]$ and positive probability weights, with $a>0$ fixed. A full noiseless heat matrix at physical age $t$ is equivalent to the scalar $F(s)=\int e^{-sx}\,d\nu(x)$ at $s=\epsilon t$, where $\nu$ is the rescaled law on $[0,1]$. The normalized target is $R_\epsilon=\int(a+\epsilon x)^{-1}\,d\nu(x)$.

Throughout, intersect the analytic small-$\epsilon$ range with the physical positivity cutoff II (7), namely $\epsilon<(a/2)\min_{i<j}\sqrt{m_i m_j}/\sum_i m_i$. The scalar analytic constants can depend on $a,q$; the physical permissible range and loss factors also depend on the fixed masses, ports and chosen norm. Centered-response matrix loss has the fixed nonzero factor $\|V\|$. Nonzero balanced-current dissipation requires at least two ports and has the factor $\beta^2$ of II (10). The scalar lower bounds apply to arbitrary matrix estimates by a norming linear functional, and upper bounds by the affine response formula.

A strategy is jointly measurable, uses a private seed independent of the input, chooses positive finite ages causally, may repeat ages or stop early, and has an arbitrary terminal estimator. All algorithmic coins may be included in the seed. The risk is $\sup_\nu\mathbb E_\xi|\widehat R-R_\epsilon|$, with the input fixed before the seed. The lower bounds below are stronger common-prior bounds after conditioning on the entire seed. Exact data retain every exponentially small contribution at every finite age.

[Continuation I §68](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md#68-the-sharp-private-randomized-causal-constant-on-the-positive-spectral-ball) already gives unrestricted-age private causal results with a sharp constant on a different, known-pole affine weight ball. II §§87–88 give fixed and optimized deterministic nonreactive schedules for the present unknown-node family. Neither implication supplies the new common-prior bounds here. Literature status is `repo-derived` relative to these pinned results and their existing references; no external priority, new quadrature method or first private-causal heat bound is claimed.

## 91. Private adaptive order at a fixed small normalized-age cutoff

**theorem 91.1 (common-prior private adaptive heat lower bound).** Fix $a>0$ and an integer $q\geq1$ in the physical family of §90, and put $m=2q-2$ and $D=2m+1=4q-3$. There exist $c,C,S,\epsilon_0>0$ such that, for $0<\epsilon<\epsilon_0$ in the physical realization range, the minimax expected absolute error using at most $m$ causal noiseless heat reads with every normalized age in $(0,S]$ lies between $c\epsilon^D$ and $C\epsilon^D$, allowing arbitrary independent private randomness, measurable age selection, repetitions and early stopping. One probability prior on actual positive $q$-atomic laws, chosen independently of the policy and seed (and rescaled to the physical spectral interval), proves the lower bound for every fixed seed. Physical ages may grow at order $1/\epsilon$. This is an order theorem, with no matching leading constant asserted.

Proof. The complete supplied argument follows in its original portable notation. Its physical range and normalization are those fixed in §90.

```text
Private adaptive heat-age lower bound on the positive unknown-pole family

Use the original rank-one visible positive complete-network family of
Theory II §§87–88, accepted #1301 at Theory
3472de2ad6214a9a769b006ce3b4c710349bfa9a. Fix a>0, q>=1 and the physical
masses and port setup there. The active law is an arbitrary probability
law on at most q points in [a,a+epsilon]. A full noiseless heat matrix
at physical age t gives exactly F(epsilon t)=integral exp(-epsilon*t*x)
dnu(x), after subtracting the known matrix terms and the known factor
exp(-at). Here nu is the active probability law rescaled to [0,1].
The target is R_epsilon=integral (a+epsilon*x)^(-1) dnu(x).
Write m=2q-2, d=m+1 and D=2m+1.

Theorem. There are constants c>0, S>0 and epsilon_0>0 (depending
on a,q) such that the following holds for 0<epsilon<epsilon_0.
Any causal strategy with at most m noiseless heat queries and
arbitrary private randomness, whose positive ages satisfy
epsilon*t<=S, has worst expected absolute risk at least c epsilon^D.
In particular the ages may grow at order 1/epsilon. The same
deterministic schedule upper bound of §88 gives O(epsilon^D)
in this class, so the minimax order is exactly epsilon^D.
The lower bound uses ONE prior on the actual q-point positive laws,
independent of the policy and its seed. It bounds the Bayesian risk
even after conditioning on the entire seed and for arbitrary
jointly measurable causal choices of ages and estimators. The
adversary need not observe any time, query outcome or seed. The
normalization in §87 transfers the lower bound to its physical
balanced-port DC scalar and centered response in a fixed norm.
The bound is an order result for this normalized-age range.

1. An actual smooth positive spectral chart and its prior.

For q>=2 let J be a real symmetric q by q tridiagonal Jacobi matrix,
with positive off-diagonals b_1,...,b_(q-1) and diagonal entries
a_1,...,a_q. Start for instance at the diagonal 1/2 and all
off-diagonals 1/8. Its spectrum lies strictly inside (0,1), by an
operator norm row bound. In a small open neighborhood all spectra
remain interior. A Jacobi matrix with positive off-diagonals has
simple eigenvalues and each normalized eigenvector has nonzero
first coordinate: the eigenvalue equation determines all other
coordinates from that coordinate by recursion, so its eigenspace
has dimension at most one. Thus its spectral law at e_1 is a
probability law on exactly q distinct nodes, with all residues
strictly positive. Every such law in the neighborhood is a physical
network by equation (87.6) or the fixed-frame construction of §87.

Use variables M_j=<e_1,J^j e_1>, 1<=j<=m, and kappa=a_q.
These are smooth local coordinates. Indeed paths along the
tridiagonal matrix show that the first appearance of a_i is in
M_(2i-1), with strictly positive coefficient prod_(l<i)b_l^2,
and the first appearance of b_i is in M_(2i), as
(prod_(l<i)b_l^2) b_i^2. They do not depend at those first lengths
on subsequent entries. In the order a_1,b_1,a_2,b_2,...,a_q
the Jacobian is triangular with nonzero diagonal. Restrict the
coordinate neighborhood to one small closed product box
B=I_1 times ... times I_m times K, with nonempty interior every
factor. Choose the uniform prior on this box. It is chosen
before any policy or seed, and has supports separated from
spectral endpoints and zero residues.

At each fixed first m moments, lower Jacobi entries are fixed.
For j=0,...,m, the moment M_(d+j) as a function of kappa is
a real polynomial of degree j+1 with leading coefficient
prod_(l<q)b_l^2. To see this, a walk contributing to the moment
that uses the diagonal at site q needs at least q-1 steps out
and q-1 back. The highest possible power of kappa therefore has
degree (d+j)-2(q-1)=j+1. Its unique contributing type has exactly
the monotone outgoing and returning paths and all its intervening
stays at q, so its coefficient is as claimed. All coefficient
functions are smooth on the box. In particular the functions
1, M_d,...,M_D at fixed first moments are independent on K.

2. Sequential changes of variables under adaptive ages.

For fixed seed a policy is deterministic, with the next age
measurable in past observations. Queries can be padded to exactly
m distinct positive ages while preserving an existing estimator:
when a planned time repeats, its answer is already determined;
make an unused age query, ignore it when simulating the old
policy, and retain it as extra observation. Similarly complete
any early-stopping branch. There is a measurable unused age
choice, e.g. the first member of a fixed countable distinct
list in (0,S] outside the previous choices. A lower bound for
policies seeing the extra observations implies the same lower
bound for the old policies. Thus assume m distinct ages also
distinct from 0. The t bound is on actual requested ages.

At stage j use output coordinate
 Y_j=(-1)^j j! F[0,s_1,...,s_j],   s_i=epsilon t_i.
This is the ordinary divided difference in the argument s,
using F(0)=1. It is triangular in the observed data, with a
nonzero newest coefficient since the times are distinct.
Given the seed, the old observations and ages can be recovered
recursively from these coordinates. Thus for fixed earlier
Y, the time of the current query is fixed, with no smoothness
of policy needed. For fixed past and current ages, regard Y_j
as a function on the full prior parameter chart.

For all lists in [0,S], Y_j=M_j+O(S) in C^1 on the fixed box,
uniformly in lists and collisions. One way to see this is the
Hermite–Genocchi integral of F^(j) over the normalized simplex
with convex-combination ages. Since
(-1)^j F^(j) of s equals <e_1,J^j exp(-s J)e_1>, analytic
functional calculus on a compact finite-matrix neighborhood
matches its jth moment to C^1 accuracy O(S). The exact constants
may depend on the finite dimension and the fixed box.

Fix a smaller product of intervals I'_1,...,I'_m within the
interiors of I_j. For every seed and every history
y=(y_1,...,y_m) in this product, and for every kappa in K,
there is a preimage in the box with first moment coordinates
M_j=y_j+O(S). Moreover iterated change of variables on that
subregion gives prior integration density with respect to
dy_1 ... dy_m d kappa bounded below by a positive constant
independent of all ages, policy and seed.

Here are details for this statement. With future moment variables
and kappa fixed, first solve Y_1=y_1 for M_1; its derivative in
M_1 lies between 1-CS and 1+CS and the endpoint range covers I'_1.
Its solution differs from y_1 by O(S), and its derivatives in
future variables and kappa are O(S) by implicit differentiation.
Inductively fix y_1,...,y_(j-1) and the previous ages they determine.
Use the previously solved smooth functions M_i of as-yet-unsolved
variables. The new Y_j is M_j+O(S) after substitution and its
partial derivative in M_j is 1+O(S); its other derivatives with
respect to future variables and kappa are O(S). Hence the same
endpoint range and implicit derivative conclusions hold. There
are finitely many stages, so a single S>0 ensures these uniform
claims, for example with each derivative in [1/2,2].
At each change of variables hold previously transformed
coordinates fixed, so the chosen age is merely a fixed
parameter of that change. Fubini's theorem and the one-variable
Jacobian formula give the product density bounded below by
2^(-m) divided by the original box volume. Measurability of the
inverse at fixed times follows from strictly monotone continuous
inversion, jointly continuous in its numerical parameters on
this domain (with divided differences extended through collisions).
Thus no differentiation of discontinuous or measurable policies
is involved. Restricting to the displayed product subregion
is enough for a lower bound.

3. A uniformly visible residual on every conditioned fibre.

Fix one such y history and a seed, so all queried s_i are fixed.
On the normalized interval x in [0,1] put f_epsilon(x)=1/(a+epsilon*x).
Let h be the unique function in span(1,exp(-s_i x)) whose derivatives
at x=0 of orders 0,...,m agree with f_epsilon. Its existence
follows from the nonsingular distinct-age Vandermonde matrix.
The integral of h is constant on the exact observed fibre.
Let r=f_epsilon-h and L=prod_(i=0)^m (partial_x+s_i), s_0=0.
Then Lr=Lf_epsilon, with zero initial derivatives to order m.
Write L=sum_(j=1)^d A_j partial_x^j, A_d=1. Exactly
 Lf_epsilon(x)=P(x)/(a+epsilon*x)^(d+1),
 P(x)=sum_(j=1)^d A_j(-1)^j j! epsilon^j (a+epsilon*x)^(d-j).
The polynomial P has degree at most m. At x=-a/epsilon it takes
the nonzero value (-1)^d d! epsilon^d. If N is the largest
absolute monomial coefficient of P, evaluation there (for epsilon
small at fixed a) gives
  N >= c_0 epsilon^(d+m)=c_0 epsilon^D.
This estimate holds even for coincident or escaping ages, provided
the differential expression is defined. No finite-difference
coefficient of h is bounded or used.

For each s>=0 let
 (J_s g)(x)=integral_0^x exp(-s(x-u))g(u)du.
Solving Lr with zero jets yields r=J_(s_0)...J_(s_m) Lf_epsilon.
This follows from (D+s)J_s=id, commutativity of Volterra convolution,
and the d-fold vanishing at x=0. On [0,1] the operator norms of
J_s are <=1, and ||J_s-J_0||<=s by the elementary exponential bound.
Thus for s_i<=S, replacing all J_s by J_0 makes uniform error
O(S)N. Also replacing (a+epsilon*x)^(-d-1) by a^(-d-1)
has uniform error O(epsilon)N. Consequently if P=sum_(l=0)^m p_l x^l,
  r(x)=a^(-d-1) sum_(l=0)^m p_l l!/(l+d)! x^(l+d)
          + O((S+epsilon)N) in the sup norm.                      (A)
The constants are uniform in all allowed ages and epsilon.

Now integrate (A) on the actual prior fibres parameterized by kappa.
Their first m moment coordinates differ from y by O(S), uniformly.
Smoothness of the Jacobi moment functions on the fixed box
lets us replace the moments M_d,...,M_D by those at the literal
moment coordinates y and at kappa, with additional error O(S)N.
At those coordinates they are the triangular independent
polynomials of part 1. On K their linear combination with the
coefficients p_l l!/(l+d)! times a^(-d-1) has L1-distance from
constants at least c_1 N, uniformly over y in the compact
inner product box. For rigor normalize the largest coefficient
to one. The (compact) set of pairs of y and normalized
coefficient vectors maps continuously into polynomials modulo
constants. At every pair the L1 quotient norm is positive
by triangular independence and the nonzero leading coefficients.
Its minimum is therefore positive. Taking S and epsilon_0
small enough, the uniform error term in (A) leaves at least
c_1 N/2 L1-distance from constants on every such fibre.

The estimator at fixed seed and y is a constant on the fibre,
and the integral of h is also constant there. The remaining
integrated absolute error over kappa is >=c_2 epsilon^D.
The iterated integration density from part 2 and the positive
inner y volume give the same order for expected error under
the one prior, for EVERY seed. Averaging over the independent
seed yields the Bayesian lower bound, hence the required
minimax lower. At q=1 there are no reads and the two endpoint
laws give (1/a-1/(a+epsilon))/2, of order epsilon. The upper
order for q>=2 is already attained by the fixed bounded
Radau schedule, which fits epsilon*t<=S for small epsilon.

This uses the same physical graph family for an unknown spectral
law and a prior chosen before random ages. Theory Continuation I
§68 concerns its different known-node affine Euclidean weight
ball. Theory II §§87–88 concerns deterministic fixed or tuned
nonreactive age lists in this unknown-node family. The new
conclusion is causal and privately randomized with a common prior,
including ages diverging at order 1/epsilon in the stated
small normalized range. It makes no assertion of a matching
leading constant or of a lower bound for policies choosing
large normalized ages outside this range.
```

## 92. The unrestricted-age two-atom private adaptive order

**theorem 92.1 (arbitrary positive ages for two unknown atoms).** In the same physical family with $q=2$, there exist $c,C,\epsilon_0>0$ such that, for $0<\epsilon<\epsilon_0$ in the physical realization range, the minimax expected absolute error over all strategies using at most two causal noiseless full heat matrices at arbitrary positive finite ages is between $c\epsilon^5$ and $C\epsilon^5$. There is no normalized-age cutoff. Arbitrary independent private randomness in ages, estimation and stopping is allowed. One mixture of two fixed interior physical priors, chosen before the policy and independent seed and rescaled for each $\epsilon$, proves the lower bound for every fixed seed. The deterministic upper bound is II §88. The proof uses §91; references to `proof.txt` in the retained author text mean the complete §91 proof above.

Proof. The complete supplied extension follows. It uses exact finite observations throughout the colliding and escaping age limits. In its notation, if $V_{\mathrm{box}}$ is the prior box volume, the integration density after the two forward changes is $\rho=\Gamma/[V_{\mathrm{box}}(h_{s_-}-h_{s_+})]$, uniformly bounded below. The quotient norm on the fixed gap interval $I_d$ is $Q_{I_d}(f)=\inf_b\int_{I_d}|f(d)-b|\,dd$; density bounds, rather than a uniform conditional law, justify its use. The logarithmic difference called $H$ in part 1 and the centered heat value called $H$ in part 3 are separate quantities.

```text
The full private adaptive two-atom heat sampling order, with no age bound

Use the physical two-atom positive-network family of Theory II §87
at 3472de2ad6214a9a769b006ce3b4c710349bfa9a. Both masses and port
frame are fixed, and the unknown rescaled law is any two-atom
probability law on [0,1]. The exact normalized heat observation at
any normalized age s=epsilon t>0 is F(s)=integral exp(-s x)dnu(x).
The target is R_epsilon=integral (a+epsilon*x)^(-1)dnu, a>0 fixed.

Theorem. With at most two privately randomized causal queries,
there is no restriction on either positive age, and the minimax
expected absolute error is of order epsilon^5. One fixed prior
on actual positive two-atom laws each epsilon proves the lower
bound, independent of the seed and the strategy. The upper bound
is the deterministic two-age construction of §88. Private
randomness may affect the ages, estimator and stopping rule.
The laws are physical with the fixed masses, graph, and strictly
positive lower bounds on conductances and spectral gap of §87.
Unit-balanced DC and its nonzero matrix direction have the
corresponding order by the exact physical scaling there.

We prove below the new age portion and combine it with the
small-normalized-age proof in proof.txt. Both priors used below
are fixed before the private seed; one mixture of them gives
the result for arbitrary switching between the two portions.

1. A uniform two-step change of variables for arbitrary ages.

Use nu=p delta_l+(1-p)delta_(l+d), where p is the LOWER-node
mass. Choose a small box in (l,d,p) in the interior of
0<l<l+d<1, d>0, 1/2<p<1. Start with a uniform prior on that box;
all laws have two distinct nodes and positive weights. Let
  B_s(d,p)= -log(p+(1-p)e^(-sd))/s,  s>0,     B_0=(1-p)d.
Then the first observed transformed coordinate is
  z=l+B_s(d,p).
This is a bijective transform of the exact first heat value.
Its derivative in l equals 1. Define
 k_s=partial_d B_s=(1-p)e^(-sd)/(p+(1-p)e^(-sd)),
 h_s=-partial_p B_s=(1-e^(-sd))/(s(p+(1-p)e^(-sd))).
Use their continuous values k_0=1-p,h_0=d. Both are bounded
on the compact d,p ranges, for every s>=0. Thus by choosing
the width of the d,p box small relative to the l width, there
is a first-history interval of fixed positive length centered
at l_*+B_s(d_*,p_*), with the same length for all s, over
which l follows uniquely in the original l interval for
ALL d,p in the chosen box. This statement is uniform in
the seed, since the first age is fixed at that seed.

Fix one such z and its chosen second age. We may assume both
ages distinct by padding as in proof.txt, retaining all
originally observed information. Write their sorted values
s_-<s_+. Regardless of time order, the second novel coordinate
is the difference H(d,p)=B_(s_+)(d,p)-B_(s_-)(d,p), known
from the two exact transformed values. For d∈[d0,d1], p in a
compact subinterval of (1/2,1), set
  Gamma(s_-,s_+)= integral_(s_- to s_+) integral_(0 to d0)
                              v exp(-r*v) dv dr >0.
The derivatives of H satisfy, uniformly,
  c Gamma <= partial_p H=h_(s_-)-h_(s_+)<=C Gamma,
  |partial_d H|=k_(s_-)-k_(s_+)<=C Gamma.                  (1)
Indeed h_s=integral_0^d exp(-sv)/(p+(1-p)e^(-sv))^2 dv.
Thus
 -partial_s h_s=
    integral_0^d v exp(-sv)
       [p-(1-p)e^(-sv)]/[p+(1-p)e^(-sv)]^3 dv
is comparable above and below to integral_0^d v exp(-sv)dv.
The comparison is uniform because p is in a compact subinterval
of (1/2,1). The latter integral is within fixed factors of
the same integral with d0 instead of d, by rescaling v.
Also -partial_s k_s=d p(1-p)e^(-sd)/(p+(1-p)e^(-sd))^2
is bounded by a constant times that same integral because
integral_0^d v exp(-sv)dv >= d^2 exp(-sd)/2. Integration in s
proves (1), including arbitrarily close or large ages.

Make the d interval still narrower if needed, keeping positive
length and a fixed nonempty p interval. After subtracting
H(d_*,p_*) and dividing by Gamma, the range of the second
coordinate y contains a fixed inner interval about zero for
every d in that interval. This follows from its uniform
positive p derivative and uniformly bounded d derivative.
For every such (z,y,d), p is uniquely determined in the box
by the second read, with |dp/dd| uniformly bounded by (1).
The density of (z,y,d) from the physical prior is bounded below
on the product of the first history interval, the fixed y
interval, and this fixed d interval. In fact first change l to z,
then at fixed z (so both ages fixed) change p to y. The
Jacobian factors are 1 and partial_p H/Gamma. Time ordering
only changes the calculable sign convention. This is an
iterated one-variable formula and needs no smooth policy.
Globally all quantities are measurable by monotone inversion.

2. Late normalized ages with both ages away from zero.

Let M_1=l+(1-p)d. Along a two-data fibre we may use
l=z_- - B_(s_-), where z_- is its fixed observed value at
the smaller age. Holding the second coordinate fixed gives
dp/dd=(k_(s_-)-k_(s_+))/(h_(s_-)-h_(s_+)). Thus
  dM_1/dd=(k_0-k_(s_-))
     -(h_0-h_(s_-))*(k_(s_-)-k_(s_+))/(h_(s_-)-h_(s_+)).   (2)

The quotient R(s)=(-partial_s k_s)/(-partial_s h_s)
is strictly decreasing in s>=0 for every d,p here.
To see this, write phi(x)=exp(-x)/(p+(1-p)e^(-x))^2
and gamma(x)=[p-(1-p)e^(-x)]/[p+(1-p)e^(-x)].
Then gamma is positive increasing, (log phi)'=-gamma,
and
  R(s)=d p(1-p) /
          integral_0^d v [phi(sv)/phi(sd)] gamma(sv) dv.
For 0<v<d the ratio increases strictly with s because
its derivative in logarithms is d gamma(sd)-v gamma(sv)>0.
The other factor gamma(sv) is nondecreasing. Thus the
denominator increases strictly. Write the two ratios in
(2) as averages of R with positive measure
(-partial_s h_s)ds over [0,s_-] and [s_-,s_+].
For any fixed A>0, if s_->=A, their difference in (2) after
multiplying by h_0-h_(s_-) is bounded below by
  integral_0^(A/2) (-partial_s h_s)[R(A/2)-R(A)] ds.
It is positive with a uniform minimum on the compact d,p box,
by strict monotonicity and continuity. Thus M_1 varies with
bounded-below slope on the fixed-length d fibre. The target
equals 1/a-epsilon M_1/a^2+O(epsilon^2) uniformly on the
physical box. Its L1 distance to constants on that fibre
is >=c(A) epsilon for epsilon small, using the positive length
and the slope bound (or two fixed separated d subintervals).
This applies even if both ages escape, with no approximation
of the actual observations.

3. One early and one late normalized age.

Fix S>0. We show there are eta>0 and c>0 such that for
s_-<=eta, s_+>=S, and small epsilon, the L1 distance of
R_epsilon to constants on EACH interior fibre above is
at least c epsilon^3. We first prove the required uniform
independence of the second and third moments along fibres
as s_- tends to zero.

In any sequence s_-->0, s_+>=S, pass to a subsequence on
which s_+ tends to r∈[S,infinity], and z_-,y tend to limits
in compact intervals. Both histories are bounded here: z_-
is between l and l+d, and y is in the fixed inner box.
If r<infinity, B_s and the normalized difference-derivative
data converge uniformly on d,p compacta to those at (0,r).
If r=infinity, B_(s_+) tends uniformly to zero, since p is
bounded away from zero. Gamma has positive finite limit:
the integral at r from 0 to infinity is d0 by interchanging
two nonnegative integrals. In either case the limiting
normalized difference preserves strict monotonicity in p by
(1), and all fibre functions converge uniformly by uniform
inversion. Along the limit fibre the mean is fixed by z_-.
For finite r its rth heat value is fixed, while for r=infinity
the lower node l is fixed. The fibre still has its fixed d
interval. These conclusions identify limit fibres without
replacing exact reads in the preceding lower bound.

For r=infinity write the centered law as nodes -A,B with
A=(1-p)d and B=p d. Then A=mean-l is fixed positive,
B=d-A varies, and the central moments of orders two and
three, AB and AB(B-A), are independent modulo constants
on the d interval. For finite r the fixed centered heat
value is H>1, with
  H=(B e^(rA)+A e^(-rB))/(A+B).
For fixed A>0 this expression increases strictly in B>0
from 1 to e^(rA): the derivative has sign
e^(rA)-e^(-rB)(1+r(A+B))>0. Thus at any A>A_0=log(H)/r>0
there is a unique real-analytic B=B(A)>0, with B tending
to infinity as A decreases to A_0 (otherwise the limiting
expression would be strictly below e^(rA_0)=H). On our
d interval, A varies, since constant A would force constant
B and hence constant d. If a linear combination of AB
and AB(B-A) were constant on that interval, analytic
continuation on A>A_0 would force the same there.
As A approaches A_0 and B tends to infinity, quadratic
growth first forces the coefficient of AB(B-A) to vanish,
and linear growth then forces that of AB to vanish.
This proves independence also in the finite-r case.
Raw moments M_2,M_3 are obtained by adjoining the fixed
mean, so are independent modulo constants in both cases.

In particular for all sufficiently small s_- and all s_+>=S,
the L1 norm on their d interval modulo constants of
u M_2+v M_3 is bounded below by c max(|u|,|v|).
Otherwise a sequence with s_-->0 and normalized coefficients
would contradict the just proved limit independence, using
compactness and uniform convergence of the fibre functions.
This proof needs only a positive lower bound for s_+, not
an upper bound.

To apply the independence use the exact one-age exponential
jet interpolant
  g(x)=1/a + [epsilon/(a^2 s_-)](exp(-s_- x)-1).
Its integral is known from the exact early read and it fixes
the first two jets of f(x)=1/(a+epsilon*x) at zero. Their
uniform difference on [0,1] is
  f-g=U x^2+V x^3+O(epsilon^4+epsilon*s_-^3),
  U=epsilon^2/a^3-epsilon*s_-/(2a^2),
  V=-epsilon^3/a^4+epsilon*s_-^2/(6a^2).
Along sequences epsilon->0,s_->0 the remainder is
o(max(|U|,|V|)), and max(|U|,|V|)>=c epsilon^3.
If s_-/epsilon escapes, U is comparable to epsilon*s_-
and dominates. If the ratio stays bounded, possible
cancellation of U at order epsilon^2 requires that ratio
to approach 2/a, in which case V/epsilon^3 tends to
-1/(3a^4). All bounds are uniform for sufficiently small
eta and epsilon (otherwise use sequences tending to zero
and split their ratios in the same way). Integrate over
the actual fibre, use the uniform independence, and
subtract any estimator constant and the observed integral
of g. This proves the claimed lower bound there. If s_-
is bounded below by eta, part 2 supplies a stronger bound.

4. Combining the two priors without any seed dependence.

Pick S to be the small positive constant of the small-age
theorem in proof.txt for q=2. Use as prior the equally
weighted mixture of the Jacobi box prior from that proof
and the (l,d,p) box prior above. Choose both fixed before
the private seed and before the strategy. The branches
having both s_i<=S are addressed by the first prior; those
with some s_i>S by the second. To show these yield a
uniform total risk, we must compare the mass of branches
under the two priors (which are not assumed comparable).
Choose both boxes around the SAME interior two-atom law
with p>1/2, possible in the Jacobi proof by choosing that
law as the initial point instead of the symmetric example.
Their smooth coordinate maps have nonsingular local
Jacobians. Choose the first-history inner interval in
BOTH proofs so they contain a common interval of fixed
positive length in the normalized first coordinate
z=l+B_s (for S sufficiently small), with the same center
given by the common two-atom law. In detail for first
s<=S the Jacobi coordinate Y_1=(1-exp(-s z))/s
is a monotone diffeomorphism with derivative exp(-s z)
bounded above and below on the physical interval. The
ideal moment at the common point and its actual Y_1
differ by O(S). The two proof-specific centered interior
intervals therefore share a fixed-width interval about the
common-point output, after shrinking S if needed. The
other axes and conditional inner boxes stay of fixed
positive size. The density lower bounds persist after
transforming Y_1 to z.

For a fixed seed whose first s>S, all branches are handled
by parts 1–3 on their whole first-history subinterval,
giving an integrated lower c epsilon^3. For first s<=S,
partition the COMMON z interval according as the second
chosen age is <=S or >S. That measurable partition uses
only the observed first value at the fixed seed, hence is
the SAME for both priors. On each small-age branch the
Jacobi proof provides a uniform integrated error lower
c epsilon^5 after integrating the remaining coordinate
and moment fibre. On every late branch in that common
z interval parts 1–3 give c epsilon^3. Integrate the
appropriate terms over their two complementary measurable
parts, using their fixed total length and the two mixture
weights. The resulting risk is >= c' epsilon^5 for every
seed, even with discontinuous branching. Averaging over
independent private seeds proves the assertion.

This proves the arbitrary-age two-atomic case with a genuinely
pre-seed physical adversary. For q>2 proof.txt covers all
small normalized ages and the unrestricted-age case remains
open. The Pro discussion motivated checking the escaping-age
geometry but supplied no lower bound. The new uniform
change of variables, fibre analysis and two-prior
combination above supply it for q=2, without discarding
any exponentially small exact measurement.
```

## 93. Attribution, independent decisions and unresolved scope

The research author supplied both proofs in the root heat research line on 12 December 2026. The publication seat preserves their exact text above. The supplied GPT Pro advisory discussion identified the common-prior and escaping-age obligations and explicitly left the unrestricted-age proof open. It did not supply either theorem's lower bound; the Jacobi residual proof and two-atom exact-fibre proof are the subsequent research author's work. Independent ordinary-mathematical review approved each supplied proof without a source repair. The general-q decision is retained at `dec12-private-heat-and-recovery/heat-audit/audit.txt`, SHA-256 `634a24dd7cfc9fb0e1633dd57b56f931ddf7b8e9109966b2cd9f19ed19bd7c36`. The q2-all-ages decision is retained at `dec12-private-heat-and-recovery/all-ages-audit/audit.txt`, SHA-256 `3a02c1547f4b8a3a30a91a699344d8733946b59aaf6e43caf8efabdcee081117`. The general-$q$ review clarifies the inherited physical realization range and setup-dependent loss factors, stated in §90. The exact general-$q$ author source `proof.txt` has SHA-256 `9beb4f715a4d88177275a506013c59694150c1161f4b94c0be84462f9625aee4`. The exact two-atom author source `two-atom-all-ages.txt` has SHA-256 `34d1130aee2bfcc537c09c599081f0bf82f1ace501cfd0271d1dea7aed5f709a`. The supplied Pro advisory text has SHA-256 `0a7beae492aaec63f5ba898bcc61f35418aae0b83adfdc8c92b027f347da32b5`; its observed `gpt_6_pro` receipt has SHA-256 `e0b84995780dba79606df720b2f82139f4b7b9cd89f63f3cc6165c37cce29442`. Neither is an independent approval of the subsequent root proofs.

Unrestricted normalized ages for $q>2$ and sharp adaptive leading constants remain open here. This volume does not resolve the separate ordinary-Petz coherent-head problem in the generic research brief. Publication and native intake are not Lean/kernel acceptance or frozen coverage. Formalization targets are additive to existing [Requests #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943), preserving its earlier targets and the distinction from the Kirchhoff-cable and Hodge families.

## 追加锚（本行以下为增补区）

## 94. Gaussian observation noise in the same unknown-node positive-network family

Use exactly §90's physical rank-one visible positive complete-network family, fixed masses and port frame, normalized centered DC functional $Q_\mu$, physical realization range and fixed nonzero visibility matrix $V$. The exact-data lower bounds are §§91–92; the bounded affine upper design is II §88. This is a same-family noise corollary, with `repo-derived` literature status. The earlier known-node Euclidean weight-ball Gaussian constant in I §69 concerns a different parameter set. I Theorem 70.1 and §70.7 also supply the antecedent causal Gaussian testing and noise-saturation order argument on that different known-pole family; the present corollary applies it to the unknown-node family with absolute loss.

**corollary 94.1 (same-family Gaussian heat minimax order).** Fix $a>0$, $q\ge2$, $m=2q-2$, and $D=2m+1=4q-3$. Each causal query at a positive physical age observes the complete matrix $H_\mu(t)+\sigma Z$, where $Z$ is a fresh standard Gaussian in the real symmetric port-matrix space with its Frobenius inner product, all noises and the private seed are independent, and $\sigma\ge0$ is known. The worst expected absolute error for normalized centered DC, minimized over all measurable privately randomized adaptive strategies of at most $m$ queries, is uniformly

$$
\operatorname{Risk}(\epsilon,\sigma)=\Theta\bigl(\epsilon^D+\min(\epsilon,\sigma)\bigr)
$$

as $\epsilon\downarrow0$, either for $q=2$ at arbitrary positive finite ages, or for any fixed $q\ge2$ with each normalized age $\epsilon t\le S$, where $S$ is the sufficiently small fixed cutoff in §91. Precisely, $\operatorname{Risk}=\inf_A\sup_\mu\mathbb E_{\xi,Z}|\widehat Q_A-Q_\mu|$, where $A$ ranges over the stated causal policies and each input is fixed before seed and noises. Constants depend on the fixed physical data, $q$ and the fixed cutoff and are uniform in $\sigma$. This conclusion uses the separately proved exact-data lower bound in §91 or §92 in its respective age class. The upper bound is attained by the specified designs; it is not an upper bound for every policy. The corresponding balanced-port scalar and nonzero centered matrix direction inherit the fixed physical scalings of II §87. No sharp unknown-node adaptive Gaussian constant is asserted.

Proof. The complete concise author proof follows. Its `proof.txt` and `two-atom-all-ages.txt` antecedents are the exact-data proofs already retained in §§91–92.

```text
Actual Gaussian measurement noise in the same positive-network experiment

Continue the physical rank-one visible family of Theory II §§87–88 and the
adaptive exact-data lower bounds in proof.txt and two-atom-all-ages.txt.
Use m=2q-2, q>=2, D=2m+1 and fixed a, masses and port frame. At each
chosen physical age t>0 observe the complete matrix
  Y=H_mu(t)+sigma Z,
where Z is a fresh standard Gaussian in the finite real symmetric
port matrix space with its Frobenius inner product and sigma>=0
is the known noise standard deviation. All noises and the private seed
are independent and the strategy is causal. Measure worst expected
absolute error for the normalized centered DC quantity Q_mu.

Theorem. For an arbitrary privately randomized adaptive strategy of
at most m queries, the minimax risk satisfies
  Risk(epsilon,sigma) = Theta(epsilon^D + min(epsilon,sigma)),
uniformly in sigma>=0 as epsilon goes to zero, in either of these
two actual classes:
  (i) q=2 and ages arbitrary positive;
  (ii) any fixed q>=2 and ages satisfying epsilon*t<=S,
where S is the fixed small positive constant from proof.txt.
The constants depend on the fixed physical parameters and on q.
The balanced-port scalar and nonzero centered matrix direction
inherit the order by the fixed scalings of §87.

First, the exact-data risk is a lower bound on the noisy risk.
From any exact read one can add a fresh independent private
Gaussian to simulate the noisy policy. All future choices
including stopping have precisely their stipulated law and the
same age constraints. The independent noises can be included in
the private seed of an exact-read policy. Therefore proof.txt
or two-atom-all-ages.txt gives the structural epsilon^D term.

For the noise term choose one fixed q-node law in the interior
of [0,1] with mutually distinct nodes and strictly positive weights.
In the physical scale [a,a+epsilon] translate every node by the
same positive delta, with delta<=c_0 epsilon, so both laws remain
in the actual interval. Take delta=c_1 min(epsilon,sigma) for
sigma>0, with the constant c_1 sufficiently small as stated
below. These two actual laws and graphs are fixed before the
strategy's private seed. The DC separation is
  |Q_mu-Q_mu'|=sum_j w_j delta/(lambda_j(lambda_j+delta))
              >= delta/(a+epsilon)^2.
Their physical full-heat difference has Frobenius norm bounded
by ||V||_F delta/(ea), uniformly over ALL ages, by the scalar mean
value bound
  |exp(-t lambda)-exp(-t(lambda+delta))|<=delta t exp(-at)
                                        <=delta/(ea).
Here V is the physical nonzero rank-one visibility matrix of §87.
For a fixed seed and past data the two conditional Gaussian laws have
equal covariance; their KL is at most ||V||_F^2 delta^2/(2 e^2 a^2
sigma^2), uniformly in the causal age choice. The KL chain rule,
including the common independent seed and any padded ignored reads,
gives this bound times m for the entire data transcript. Taking c_1
small enough fixes that KL below 1/8, uniformly. Pinsker gives total
variation at most 1/4. Any absolute-error estimator has maximum risk
at least separation times (1-TV)/4, by thresholding at the midpoint
to form a test. This proves a positive multiple of min(epsilon,sigma)
for the same physical family. For sigma=0 the term is zero.

For the upper bound, use the deterministic tuned Radau design of
§88. Its ages converge to a fixed finite positive list and its
coefficients, in the form of a constant plus a linear combination
of the actual unnormalized heat readings, are uniformly bounded.
Indeed the Radau moment construction gives coefficients b_j in
exp(-t_j(lambda-a)) converging to finite weights at bounded ages.
The coefficients for the actual readings are b_j exp(a t_j).
Project each observed matrix onto V after subtracting the known
fixed terms; that scalar observation has exact mean f_mu(t_j)
and Gaussian noise standard deviation sigma/||V||_F. The error
of the affine estimator is bounded in expectation by its uniform
bias O(epsilon^D) plus C sigma. The ages fit the small normalized
age requirement for sufficiently small epsilon. Alternatively, the
no-query interval midpoint has error O(epsilon) uniformly
because Q_mu is between 1/(a+epsilon) and 1/a. Use the first
estimator when sigma<=epsilon and the second otherwise. This proves
the stated upper, and the two lower bounds combine by max>=sum/2.

This establishes the order, including the transition at noise
scale epsilon^D for the actual same unknown-node network family.
It uses fresh Gaussian matrix observations and absolute error.
The known-node Euclidean weight-ball Gaussian constant in Theory I
§69 is an antecedent with different physical parameter set. No
leading constant for unknown-node adaptive Gaussian risk is asserted.
```

## 95. Gaussian attribution and verification boundary

The root heat research author supplied this noise corollary after the exact-data results. The structural lower bound uses independent Gaussian simulation from exact data. The noise lower bound uses two actual translated interior node laws chosen before the private seed and a KL chain bound uniform over all causal ages. The upper bound uses the bounded physical Radau coefficients and the no-query midpoint when noise exceeds the interval width. General $q$ retains the small normalized-age cutoff; unrestricted ages are proved only at $q=2$. The crossover at $\sigmasymp\epsilon^D$ is an order statement, and no sharp leading constant, external priority, Lean/kernel or frozen acceptance is claimed. This supplements the same-family targets in [Requests #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943), retaining the earlier exact-data, cable and Hodge distinctions.

Author/replay input `gaussian-risk.txt`: SHA-256 `988dddb28b79820fe8aadae27e19d72cafb25bdfb24c048e296eff41874f52f0`.

Independent ordinary-mathematical audit `other-audit/gaussian-audit.txt`: SHA-256 `396a07fcfef33bc774b023ecac4e11ed14cf70e7347287e440da707ca908c44e`. The audit approves its stated conditional scope and requires preservation of the displayed hypotheses.

The Gaussian audit is conditional on the separately audited exact-data bounds. Its two requested clarifications are applied in the formal statement and attribution above: the infimum-over-policies risk quantifier and the I §70 methodological antecedent. The exact-data publication receipt separately verifies delivery and approval of §§91–92.

## 追加锚（本行以下为增补区）

## 96. Notation correction to the Gaussian crossover sentence

The final provenance paragraph of §95 contains a publication-generator control-character escape where the LaTeX command `\asymp` was intended. Its structural-to-noise crossover sentence is to be read as follows: the crossover occurs at $\sigma\asymp\epsilon^D$, where $D=4q-3$, and the risk saturates at order $\epsilon$ when $\sigma$ reaches order $\epsilon$. This is the direct comparison of the two terms in Corollary 94.1. The corollary's displayed risk formula, hypotheses and complete proof in §94 are correct. This appended notation correction preserves every previously published source and atom byte. It is an editorial correction by the publication seat; it introduces no new mathematical theorem or independent-review claim.

## 追加锚（本行以下为增补区）

## 97. Arbitrary-age Gaussian recovery at every fixed exponential noise rate

Continue the same positive complete-network family, fixed masses and port frame of II §§87–88 and III §90. The active probability law $\mu$ has at most $q$ unknown nodes in $[a,a+\epsilon]$, $a>0$, and

$$
H_\mu(t)=B_0(t)+Vf_\mu(t),\qquad f_\mu(t)=\int e^{-t\lambda}\,d\mu(\lambda),\qquad Q_\mu=\int\lambda^{-1}\,d\mu(\lambda),
$$

where $B_0(t)$ is known and $V\ne0$ is fixed. Keep §90's physical positivity cutoff. At each positive finite age the observation is the raw matrix $Y=H_\mu(t)+\sigma Z$, with fresh standard Gaussian $Z$ in the real symmetric port-matrix space for the Frobenius inner product. The known $\sigma$, independent private seed and independent noises have exactly §94's meaning. Let $\mathcal R(\epsilon,\sigma)=\inf_A\sup_\mu\mathbb E|\widehat Q_A-Q_\mu|$, where $A$ ranges over jointly measurable causal policies with at most $m$ queries, repetitions and early stopping allowed, and the input is fixed before the seed and noises. Ages now have no upper bound.

**theorem 97.1 (positive-noise arbitrary-age bounds).** Fix $q\ge2$, $m=2q-2$ and $D=2m+1=4q-3$. Let $S>0$ be a fixed cutoff admitted by the common-prior exact-data theorem 91.1. There are $c,C,\epsilon_0>0$, depending only on the fixed physical data, $q,a,S$, such that for $0<\epsilon<\epsilon_0$ and every $\sigma>0$, putting

$$
h=\min\left\{\epsilon,\frac{aS}{1+\max\{0,\log(1/\sigma)\}}\right\},
$$

one has

$$
c\bigl[h^D+\min\{\epsilon,\sigma\}\bigr]\le\mathcal R(\epsilon,\sigma)\le C\bigl[\epsilon^D+\min\{\epsilon,\sigma\}\bigr].
$$

Moreover, for every fixed $K>0$ there are positive constants $c_K,C_K,\epsilon_K$ such that, uniformly for $0<\epsilon<\epsilon_K$ and $\sigma\ge K e^{-aS/\epsilon}$,

$$
c_K\bigl[\epsilon^D+\min\{\epsilon,\sigma\}\bigr]\le\mathcal R(\epsilon,\sigma)\le C_K\bigl[\epsilon^D+\min\{\epsilon,\sigma\}\bigr].
$$

Proof. First prove the structural lower bound in the latter range. Fix any policy and estimator; pad early stopping with ignored reads at a fixed early age. Use the physical prior $\Pi_\epsilon$ of theorem 91.1, independent of policy and seed. Compare the actual experiment $P_\mu$ with a reference $Q_\mu$ running the same policy and seed: at an early age $\epsilon t\le S$ retain the actual mean, and at a late age $t>S/\epsilon$ replace it by $B_0(t)$. Every covariance remains $\sigma^2 I$. At the same seed and observed history both experiments choose the same next age, even for discontinuous policies. Their joint density ratio is therefore the product of conditional Gaussian ratios; early factors equal one. In the reference generative representation the increments $Z_j$ are independent standard Gaussians. A late factor is

$$
\exp\left(\langle u_j,Z_j\rangle_F-\tfrac12\|u_j\|_F^2\right),\qquad u_j=\frac{Vf_\mu(t_j)}{\sigma},\qquad \|u_j\|_F\le L:=\frac{\|V\|_F}{K},
$$

because $f_\mu(t)\le e^{-at}$. On $E=\{\|Z_j\|_F\le1\text{ for all }j\le m\}$ the ratio is at least $\eta=\exp[-m(L+L^2/2)]$. In this generative representation $p_E=Q_\mu(E)>0$ depends only on $m$ and matrix dimension, independently of $\mu$, policy, $\epsilon$ and $\sigma$.

Conditioned on $E$, the reference is a valid randomized simulation using at most $m$ early exact reads. Presample the private seed and truncated Gaussian increments independently of $\mu$. At an internally selected early age, query the exact heat matrix and add its presampled increment; at a late age supply $B_0(t)+\sigma Z_j$ without an oracle call. Subsequent real queries remain measurable functions of this enlarged seed and earlier exact answers, and all satisfy $\epsilon t\le S$. Theorem 91.1 gives conditional integrated risk at least $c_0\epsilon^D$. Apply the likelihood lower bound separately for each $\mu$ and then integrate:

$$
\int\mathbb E_{P_\mu}|\widehat Q-Q_\mu|\,d\Pi_\epsilon(\mu)\ge\eta\int\mathbb E_{Q_\mu}\bigl[|\widehat Q-Q_\mu|\mathbf1_E\bigr]\,d\Pi_\epsilon(\mu)\ge\eta p_Ec_0\epsilon^D.
$$

The transcript representation of $E$ may depend on $\mu$; the comparison is pointwise in $\mu$, while its generative seed law is independent of the input. No independence of the selected late ages is assumed. Equality $\epsilon t=S$ is early, and equality at the positive noise threshold is included.

The separate noise test is uniform over all ages. Translate a fixed interior positive node law by $\delta=c_1\min\{\epsilon,\sigma\}$, with $c_1>0$ small, keeping both laws in $[a,a+\epsilon]$ before the seed is drawn. Their $Q$ separation is at least $\delta/(a+\epsilon)^2$, while their raw heat separation is at most $\|V\|_F\delta/(ea)$ at every $t>0$. The conditional Gaussian KL chain bound is at most $m\|V\|_F^2\delta^2/(2e^2a^2\sigma^2)$. Choose $c_1$ to make it at most $1/8$; Pinsker and the two-point absolute-loss test give $c\min\{\epsilon,\sigma\}$. Combining the two lower bounds by $\max(x,y)\ge(x+y)/2$ proves the threshold-range lower bound.

For the upper bound, project raw readings onto $V$ after subtracting $B_0(t)$ and use II §88's tuned bounded-age Radau estimator. Its physical-reading coefficients $b_j e^{at_j}$ are uniformly bounded, so its expected error is at most $C(\epsilon^D+\sigma)$. When $\sigma>\epsilon$, instead use the no-query midpoint of $[1/(a+\epsilon),1/a]$, with error $O(\epsilon)$. This proves the upper bound for every $\sigma\ge0$; it asserts existence of these designs, not an upper bound for every policy.

For arbitrary positive $\sigma$, the width-$h$ family is a subclass of the width-$\epsilon$ family in the same fixed frame: replace each physical normalized offset $u_j$ by $(h/\epsilon)u_j$. Known stationary and inactive terms and the baseline $aP_0$ are unchanged. Writing $\ell=\max\{0,\log(1/\sigma)\}$ gives $aS/h\ge1+\ell$ and hence $e^{-aS/h}\le e^{-1-\ell}\le\sigma$. Apply the proved threshold bound with width $h$ and $K=1$ to obtain $c h^D$, with constants uniform in $h$. Combine this with the full-width translation test, which supplies $c\min\{\epsilon,\sigma\}$ rather than merely $c\min\{h,\sigma\}$. This proves the first display. The subinterval prior may depend on the known $\epsilon,\sigma$ and remains independent of policy and seed. $\square$

**corollary 97.2 (uniform matching at every fixed exponential rate).** For every fixed finite $B>0$, there are $c_B,C_B,\epsilon_B>0$ such that for every $0<\epsilon<\epsilon_B$ and every $\sigma\ge e^{-B/\epsilon}$,

$$
c_B\bigl[\epsilon^D+\min\{\epsilon,\sigma\}\bigr]\le\mathcal R(\epsilon,\sigma)\le C_B\bigl[\epsilon^D+\min\{\epsilon,\sigma\}\bigr].
$$

Proof. For $\epsilon\le1$, $\ell\le B/\epsilon$, so $h\ge\epsilon\min\{1,aS/(B+1)\}$. Apply theorem 97.1. Constants may depend on $B$; no uniformity as $B\to\infty$ is claimed. This covers algebraic, subexponential and every fixed-rate exponential noise scale, retaining the crossover $\sigma\asymp\epsilon^D$ and saturation at $\sigma\ge\epsilon$. $\square$

## 98. Sources and scope of the arbitrary-age extension

This is a compact editorial rendering of the heat research author's proof, with literature status `repo-derived`. The Omega Institute's positive realization and normalization in II §§87–88, common-prior theorem 91.1 and scoped Gaussian corollary 94.1 are antecedents. Classical approximation/quadrature attribution, including Tobias Jawecki, arXiv:2410.04885, remains as in II §87; I Theorem 70.1 and §70.7 supply the earlier causal Gaussian testing and saturation method on a different known-pole family. The new inference is the late-reading likelihood comparison and its same-frame subinterval consequence. No external priority is asserted.

The accepted scoped Gaussian antecedent is Theory #1306, revision `c524fee8f4ccad7b4a11046f2b61bab92905e453`; its linked notation correction is §96, Theory #1307, revision `7428d8cc3cdcf3c3c3c1be4e5fd2ae76a867b74b`. Their accepted text and provenance remain byte-preserved. The exact-data publication is Theory #1303, revision `0426a68cd63b4b301734ef87c8cc21b75a0b5f1f`; II §§87–88 are read at `3472de2ad6214a9a769b006ce3b4c710349bfa9a` (II manuscript SHA-256 `9ac94f11f04e1ba1cd7494a17f567dbaa9ae8f4a53bda24256962d370fb2a2d2`). Persistent author source `heat/gaussian-unrestricted-ages.txt`: SHA-256 `e45323a3a36c4c4717996e480fae2f1e9bbe9b2b6a7cb18ce13fd917d1955243`; companion `heat/gaussian-risk.txt`: `988dddb28b79820fe8aadae27e19d72cafb25bdfb24c048e296eff41874f52f0`; exact-data `heat/proof.txt`: `9beb4f715a4d88177275a506013c59694150c1161f4b94c0be84462f9625aee4`. Independent ordinary-mathematical audit `gaussian-unrestricted-audit/audit.txt`: `6bf1485e84be26e17c62d29fd74be9482feae01c834814d4511a5645dcdd4a3f`, verdict APPROVE, including the subinterval consequence.

The $h^D$ lower bound remains valid at genuinely superexponentially small positive noise, but for $q>2$ matching $\epsilon^D$ order there and unrestricted exact data $\sigma=0$ remain open. The $q=2$ all-noise result remains theorem 92.1 and corollary 94.1. Physical balanced-port dissipation and the nonzero centered response direction inherit only II §87's fixed factors, with its balanced-current hypotheses; no general-port Kron scaling is added. These are ordinary analytical order bounds, without a sharp adaptive leading constant, Lean/kernel verification or frozen coverage. This supplements [Requests #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943).

## 追加锚（本行以下为增补区）

## 99. Exact adaptive heat: the fixed positive network and quantifiers

This append continues §§90–98, read at `78bdcf5b00ffd914a49cd967eeb58b8adf86266c`, and [II §87](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_II.md#87-exact-minimax-dc-recovery-at-prescribed-heat-ages). Fix $a>0$. For a probability law $\nu=\sum_{i=0}^{q-1}p_i\delta_{x_i}$ with $0<x_0<\cdots<x_{q-1}<1$ and $p_i>0$, write

$$
F(s)=\int e^{-sx}\,d\nu(x),\qquad R_\epsilon=\int\frac{d\nu(x)}{a+\epsilon x},\qquad m=2q-2,\quad D=2m+1=4q-3.
$$

The original physical realization is retained explicitly. Fix $p$ labelled ports, $q$ hidden vertices, positive masses $m_i$, $H=\sum_i m_i$, $M=\operatorname{diag}(m_i)$, $z=M^{1/2}\mathbf1/\sqrt H$, $P_0=I-zz^T$, and $B=M^{-1/2}J_{\rm port}$. Fix a unit $e\in\operatorname{ran}(P_0B)$ and an orthonormal $q$-frame $E$ whose first column is $e$ and whose remaining columns lie in $z^\perp\cap\operatorname{ran}(P_0B)^\perp$. For $v=(\sqrt{p_i})$, take the symmetric orthogonal Householder matrix $Ue_1=v$ of II §87, and put

$$
L_\nu=aP_0+\epsilon EU\operatorname{diag}(x_i)U^TE^T,
\qquad c_{ij}=-\sqrt{m_im_j}(L_\nu)_{ij}\quad(i\ne j).
$$

Every network has the same complete topology, labelled vertices, masses and frame. For

$$
0<\epsilon<\frac a2\min_{i<j}\frac{\sqrt{m_im_j}}H,
$$

all $c_{ij}>am_im_j/(2H)>0$, and the centered spectral gap is at least $a$. With $V=B^Tee^TB\ne0$, $C=B^TP_0B-V$ and $H_{\rm stat}=\mathbf1_p\mathbf1_p^T/H$, the actual data and target are exactly

$$
H_\nu(t)=H_{\rm stat}+e^{-at}C+Ve^{-at}F(\epsilon t),
\qquad R_{\rm phys}=C/a+VR_\epsilon. \tag{99.1}
$$

Thus every full noiseless matrix at finite physical age $t$ gives exactly $F(s)$, $s=\epsilon t$, including every nonzero exponentially small term. Centered matrix loss in a fixed norm transfers using a norming functional for $V$. For $p\ge2$ and a prescribed nonzero balanced current $j$, choose $e=Bj/\|Bj\|$; the physical steady dissipation is $\|Bj\|^2R_\epsilon$. These are the original loss factors and balanced-current hypotheses.

A policy and terminal estimate are jointly measurable; its private seed is independent of the input and contains all algorithmic randomness. Each positive finite age is chosen causally from that seed and earlier exact answers; numerical ages need not increase. Repeated ages and early stopping are allowed. Risk means $\sup_\nu\mathbb E_\xi|\widehat R-R_\epsilon|$, with the physical law fixed before the seed. Each common prior below is chosen in normalized law coordinates before the policy, seed and $\epsilon$, then pushed through the displayed physical realization at the known $\epsilon$. Every prior stays in an interior positive-law neighborhood with fixed positive lower bounds on weights, node gaps and distances from $0,1$. Constants may depend on $a,q$, the fixed prior boxes, and the physical data and loss factors, but never on policy, seed, chosen ages or their separations.

## 100. Three genuine positive-law charts under one prior

**lemma 100.1 (anchored Jacobi fibres with triangular higher moments).** For $q\ge3$ there is one interior $q$-atomic law and three local product charts indexed by $\ell=0,1,2$. Put $k=m-\ell$. Their coordinates are respectively

$$
(M_1,\ldots,M_m,\kappa_0),\qquad
(M_1,\ldots,M_{m-1},l,\kappa_1),\qquad
(M_1,\ldots,M_{m-2},l,A,\kappa_2), \tag{100.1}
$$

where $M_j=\int x^j\,d\nu$, $l=x_0$ and $A=\log\nu(\{l\})$. On each chart, with the moments and anchors fixed, $M_{k+1+h}$ is a polynomial of degree $h+1$ in $\kappa_\ell$, with strictly positive leading coefficient, for $0\le h\le k$. One probability prior has smooth densities bounded above and below by positive constants on all three chart boxes. Common strictly inner intervals $I_j$ for each occurring moment, $L_1$ for $l$, and $L_2$ for $A$ can be chosen, together with fixed nondegenerate fibre intervals $K_\ell$.

Proof. Let $r=q-1$, choose $l_*\in(0,1/4)$, and let $\tau_*$ be the spectral law at the first vector of an irreducible $r\times r$ Jacobi matrix with spectrum in $(1/2,3/4)$. For small $H_*>0$, assign each upper node weight $H_*\tau_*(\{x\})/(x-l_*)$ and give $l_*$ the remaining mass $p_*>1/2$. This is the common central law.

Gram–Schmidt of $1,x,\ldots,x^{q-1}$ in $L^2(\nu)$, with positive leading coefficients, gives its smooth Jacobi representation. Nondegenerate Hankel forms ensure smoothness. In the order $a_1,b_1^2,a_2,b_2^2,\ldots,a_q$, the first occurrence of $a_i$ in the moments is in $M_{2i-1}$ with coefficient $\prod_{h<i}b_h^2$, and the first occurrence of $b_i^2$ is in $M_{2i}$ with that coefficient. The triangular Jacobian is nonzero. Taking $\kappa_0=a_q$ gives the first chart. A walk from site $1$ to $q$ and back needs $2q-2$ steps; hence the maximal power of $a_q$ in $M_{2q-1+h}$ is $h+1$, attained by the monotone outward and return paths with all intervening stays at $q$, with coefficient $\prod_{h<q}b_h^2>0$.

For one anchor put $H_0=M_1-l$ and form the normalized upper Christoffel law

$$
\tau(dx)=\frac{x-l}{H_0}\nu(dx)\quad(x>l),\qquad
T_j=\frac{M_{j+1}-lM_j}{H_0},\qquad M_{n+1}=lM_n+H_0T_n. \tag{100.2}
$$

The moments $M_1,\ldots,M_{2r-1}$ and $l$ determine $H_0,T_1,\ldots,T_{2r-2}$. Add the last diagonal $\kappa_1$ of the $r$-node Jacobi matrix. Conversely recover the upper weights as $H_0\tau(\{x\})/(x-l)$ and the lower weight as $1-H_0\int(x-l)^{-1}d\tau$. Positivity holds locally. The walk argument gives degree $h+1$ and leading coefficient $B_1=\prod_{j<r}b_j^2$ for $T_{2r-1+h}$. Recursion (100.2) gives the same degree for $M_{k+1+h}$, with leading coefficient $H_0B_1$; $lM_{k+h}$ has lower degree.

For two anchors write $p=e^A$ and $\nu=p\delta_l+(1-p)\tau$, now with the ordinary normalized upper law. Its first $2r-2$ moments are $T_j=(M_j-pl^j)/(1-p)$. These and its last Jacobi diagonal $\kappa_2$ recover $\tau$ smoothly and positively. The walk argument for $T_{2r-1+h}$ gives degree $h+1$ for $M_{k+1+h}$ with leading coefficient $(1-p)B_2>0$.

Restrict each chart to a closed nondegenerate product box about this same law. Enclose them in one compact interior box $C_*$ in ordered-node and independent-weight coordinates and choose the uniform probability prior $\pi$ in $C_*$. Its densities in all three boxes are smooth and bounded above and below. It is not assumed uniform in the incompatible charts. Shrink common inner moment and anchor intervals around the same central values, keeping margins and the $K_\ell$ intervals. Compactness bounds the leading coefficients away from zero. $\square$

## 101. Exact online coordinates at two arbitrarily late ages

**lemma 101.1 (uniform causal scalar substitutions).** On the boxes of lemma 100.1, for small ages $0<s_i\le S$ and late ages $r,t\ge T$, the following exact outputs, indexed within their own type in chronological query order, are invertible triangular transformations of the raw answers:

$$
Y_j=(-1)^jj!F[0,s_1,\ldots,s_j],\quad
Z_r=-\log F(r)/r,\quad
W_{r,t}=\frac{rt}{t-r}(Z_t-Z_r). \tag{101.1}
$$

Here $F(0)=1$ is free and $r\ne t$. Uniformly over all these ages, with no upper bound or lower bound on their separations,

$$
Y_j=M_j+O(S),\qquad Z_r=l+O(1/T),\qquad
W_{r,t}=\log p+O(e^{-cT})\quad\hbox{in }C^1 \tag{101.2}
$$

in law coordinates. For $S+1/T$ small enough, every full numerical history in the common inner output intervals, of any fixed interleaving with $k=m-\ell$ small and $\ell\le2$ late reads, has an exact preimage for every $\kappa\in K_\ell$. Its moments and anchors differ from those outputs by $O(S+1/T)$. Under the same prior $\pi$, sequential integration has density bounded above and below in these output coordinates and $d\kappa$, uniformly for every seed and every measurable causal age rule. Branch indicators depend on the numerical history and seed, and are constant on each such fibre.

Proof. Distinct small ages and $0$ make each divided difference affine with a nonzero newest-answer coefficient. Hermite–Genocchi writes $Y_j$ as a normalized simplex average of $\int x^je^{-ux}d\nu$ with $0\le u\le S$. This proves its $C^1$ estimate uniformly through collisions, including in every smooth chart.

Write $g_i=x_i-l\ge g_*>0$ for the upper nodes. Exactly,

$$
Z_s=l-\frac1s(\log p+v_s),\qquad
v_s=\log\left(1+\sum_{i\ge1}(p_i/p)e^{-sg_i}\right).
$$

The log-mass term and its coordinate derivatives are $O(1/T)$ after division by $s$. Differentiated exponentials are bounded uniformly by the fixed gap. Moreover

$$
\|v_s\|_{C^1}+\|\partial_sv_s\|_{C^1}\le C(1+s)e^{-g_*s}.
$$

For $t>r$ the exact identity

$$
W_{r,t}-\log p=v_r-r\frac{v_t-v_r}{t-r}
=v_r-r\int_0^1\partial_sv_{r+u(t-r)}du \tag{101.3}
$$

bounds its $C^1$ norm by $C(1+r)^2e^{-g_*r}\le Ce^{-cT}$. The expression is symmetric in the two ages, so interchange them for $t<r$. This also controls the continuous collision limit; the actual queried ages remain finite and distinct. No exponential term has been discarded.

For sequential inversion fix a seed and previous transformed outputs. Triangular reconstruction gives the previous raw answers and therefore the next age as a fixed numerical parameter. Each next output is its corresponding input coordinate plus a $C^1$ error $O(\delta)$, $\delta=S+1/T$. Solve for that input coordinate while holding future coordinates and $\kappa$ fixed. Its derivative is $1+O(\delta)$, its inverse differs from the output by $O(\delta)$, and its derivatives in remaining coordinates are $O(\delta)$. Substitution preserves these facts at the next step. Fixed inner margins and finitely many steps, charts and type orders permit one $\delta$ making each scalar derivative lie in $[1/2,2]$ and covering every inner interval for every $\kappa\in K_\ell$. Apply one-variable substitution with the past fixed, then Fubini. The prior's two-sided density bounds give the asserted integration bounds. No derivative of a policy is taken. Strictly monotone inversion gives measurable inverse maps when composed with measurable policies.

For each type pattern insert the indicator that the reconstructed past selects that pattern. Raw answers reconstruct without $\kappa$, so this indicator is fibre-constant. Distinct patterns have disjoint physical preimages and may be integrated under the single $\pi$. $\square$

## 102. Exact orders, arbitrary switching and its quantitative penalty

**theorem 102.1 (one or two arbitrary late reads and two-band minimax).** Fix $q\ge3$. There exist $0<S<T<\infty$ and $c,C,\epsilon_0>0$ such that the following hold for $0<\epsilon<\epsilon_0$ within §99's positivity cutoff. For $\ell=1,2$, $k=m-\ell$, policies with at most $k$ reads in $(0,S]$ and at most $\ell$ reads in $[T,\infty)$, and no other reads, have minimax expected absolute error

$$
\Theta(\epsilon^{2k+1})=\Theta(\epsilon^{4q-3-2\ell}). \tag{102.1}
$$

The same order holds when exactly those counts are mandatory and all late ages must exceed any prescribed finite lower function $L(\epsilon)\to\infty$. For $q=3$ the exponents are $7$ and $5$. If instead at most $m$ total reads are allowed in the two bands and at most two are late, the minimax order is $\Theta(\epsilon^D)$. The same prior $\pi$ of lemma 100.1 proves all lower bounds for every fixed private seed. For the latter class there are measurable numerical-history volumes $\alpha_\ell(\xi)\ge0$, $\sum_{\ell=0}^2\alpha_\ell=1$, such that every policy satisfies

$$
\int|\widehat R_\xi-R_\epsilon|d\pi
\ge c\left(\alpha_0(\xi)\epsilon^D+\alpha_1(\xi)\epsilon^{D-2}
+\alpha_2(\xi)\epsilon^{D-4}\right). \tag{102.2}
$$

Consequently Bayes risk at most $C_0\epsilon^D$ implies $\mathbb E_\xi\alpha_1\le C_1\epsilon^2$ and $\mathbb E_\xi\alpha_2\le C_1\epsilon^4$. These volumes are defined in the proof; they are not the full physical probabilities of late-read events. There is no age regularity, numerical ordering, maximum age or minimum separation assumption beyond measurable causality and membership in the stated bands.

Proof. First remove repeats and stops without depriving the estimator of any original information. Simulate a repeated request from its stored exact answer, query an unused age in that band and ignore its answer for the old simulation. After stopping, pad to the prescribed counts. Measurably choose unused ages from fixed countable lists, using lists above the prescribed finite lower bound if necessary. In the total-budget class preserve the original late count and pad only with small reads until there are $m$ distinct ages. Make the rule band- and budget-respecting on all numerical histories by a deterministic fallback on illegal histories. Lower bounds for these more informative augmented policies imply those for the originals.

Fix seed and a full transcript of type $\ell$ and $k=m-\ell$ small ages, so all ages are fixed. Set $n=k+1$, $f(x)=(a+\epsilon x)^{-1}$. Let $h\in\operatorname{span}(1,e^{-s_1x},\ldots,e^{-s_kx})$ match the jets of $f$ at $0$ through order $k$; the distinct-age Vandermonde is invertible. The integral of $h$ is constant on the full exact transcript fibre, including its late constraints. With $\partial=\partial_x$ write

$$
\mathcal L=\partial\prod_{i=1}^k(\partial+s_i)=\sum_{j=1}^n A_j\partial^j,\quad A_n=1,
\qquad \mathcal Lf=\frac{P(x)}{(a+\epsilon x)^{n+1}},
$$

$$
P(x)=\sum_{j=1}^n A_j(-1)^jj!\epsilon^j(a+\epsilon x)^{n-j}
=\sum_{h=0}^kp_hx^h.
$$

Exactly $P(-a/\epsilon)=(-1)^nn!\epsilon^n$. Thus $N=\max_h|p_h|\ge c\epsilon^{n+k}=c\epsilon^{2k+1}$. This evaluates a polynomial, not an input law outside its physical interval. For $J_sg(x)=\int_0^xe^{-s(x-u)}g(u)du$, the residual has zero first $n$ initial jets and satisfies

$$
f-h=J_0\prod_iJ_{s_i}\mathcal Lf
=a^{-n-1}\sum_{h=0}^kp_h\frac{h!}{(h+n)!}x^{h+n}
+O((S+\epsilon)N). \tag{102.3}
$$

Indeed the commuting Volterra factors have norms at most $1$, and $\|J_s-J_0\|\le s$ on $C[0,1]$. Telescoping costs $O(SN)$; replacing the denominator by $a^{-n-1}$ costs $O(\epsilon N)$. The bounds are uniform in colliding small ages and do not bound interpolation coefficients.

At ideal moment and anchor coordinates $y,A$ equal to the inner numerical outputs, the integral of the polynomial part is

$$
G_{y,A,p}(\kappa)=a^{-n-1}\sum_{h=0}^kp_h\frac{h!}{(h+n)!}M_{h+n}(y,A,\kappa).
$$

Lemma 100.1 makes the highest nonzero indexed summand have the uniquely highest degree in $\kappa$, with nonzero leading coefficient. Hence the combination is nonconstant. The distance to constants in $L^1(K_\ell)$ is continuous in the compact parameters $y,A$ and coefficient vectors normalized by $N=1$. Its minimum is strictly positive:

$$
\inf_b\int_{K_\ell}|G_{y,A,p}(\kappa)-b|d\kappa\ge c_*N. \tag{102.4}
$$

On the actual exact fibre of lemma 101.1, moments and anchors differ by $O(S+1/T)$ from the ideal ones, with the same $\kappa$. Smoothness of higher moments changes this integral by at most $C(S+1/T)N$. The remainder in (102.3) costs $C(S+\epsilon)N$ in $L^1$. Choose $S$ small, then $T$ large, then $\epsilon_0$ small so the combined error is at most $c_*N/2$, in all three charts. The estimate and $\int h\,d\nu$ are constants on the exact fibre. Its integrated absolute error is therefore at least $cN\ge c\epsilon^{2k+1}$. Lemma 101.1 gives the same lower bound integrated on any measurable subset of the inner output box, times that subset's numerical volume. Errors are relative to $N$, so there is no hidden relation between $\epsilon$, late ages or their gaps.

Here is common-prior branch accounting for arbitrary discontinuous switching. Feed $u\in[0,1]^m$ recursively to the padded policy at fixed seed. At stage $j$, let the policy select its age from the reconstructed exact past. If this is the $i$th small read, assign its $Y_i$ by affine parametrization of $I_i$ using $u_j$; assign the first late $Z$ from $L_1$ and the second late $W$ from $L_2$. Invert (101.1) to recover the new raw answer and continue. This measurable simulation partitions the cube into finitely many type sets $A_\sigma$. Each is a parametrization of genuine exact histories for every $\kappa\in K_\ell$ in its own chart, by lemma 101.1. On each pattern the affine output-volume factor is a positive constant, uniformly bounded below over the finitely many patterns. Set

$$
\alpha_\ell(\xi)=\left|\bigcup_{\sigma:\,\ell\ {\rm late}}A_\sigma\right|.
$$

The physical preimages for distinct patterns are disjoint; their densities all come from the same $\pi$. Summing the preceding fibre lower bounds proves (102.2), since $2k+1=D-2\ell$. Tonelli averages over any independent seed. In the fixed-count classes every augmented pattern has that $\ell$, proving (102.1)'s lower bounds. In the total-budget class the right side is at least $c\epsilon^D$. The volume penalties follow directly from (102.2). Only selected chart subregions are integrated; the rest of the actual risk is nonnegative. Their prior masses are comparable to their numerical volumes, without identifying these volumes with probabilities for the whole experiment.

For matching uppers use positive Radau quadrature, valid for every integer $k\ge0$, including odd $k$. Let $P_k$ be monic and orthogonal for $te^{-at}dt$ on $[0,\infty)$. Its roots $t_1,\ldots,t_k$ are distinct and positive: fewer than $k$ sign-changing roots in the support would yield a lower-degree product whose product with $P_k$ has fixed nonzero sign, contradicting orthogonality. Add $t_0=0$. Interpolation and division by $tP_k$ show exactness through degree $2k$. Each weight is positive by applying exactness to the square of its degree-$k$ Lagrange cardinal polynomial. For $k=0$, take only $t_0=0,w_0=1/a$. Since

$$
R_\epsilon=\int_0^\infty e^{-at}F(\epsilon t)dt,
$$

the estimator $\sum_{i=0}^kw_iF(\epsilon t_i)$ has uniform error $O(\epsilon^{2k+1})$. Expand $e^{-\epsilon tx}$ through degree $2k$; for $t,x\ge0$ the remainder is at most $(\epsilon tx)^{2k+1}/(2k+1)!$. The required weighted moment is finite and the quadrature has fixed nodes. For small $\epsilon$ its $k$ queried normalized ages lie in $(0,S]$. Ask any mandatory late reads at distinct finite ages beyond $\max\{T,L(\epsilon)\}$ tending to infinity, and ignore their answers. In the total-budget class choose $k=m$ and no late reads. This proves all uppers on all laws with at most $q$ nodes in $[0,1]$, while the lower witnesses are genuine interior $q$-node physical laws. $\square$

## 103. Quantitative paired exponential determinant for an unbounded late cone

**lemma 103.1 (paired divided-difference matrix without an age-gap denominator).** Let $m=2n$, $0\le t_1<\cdots<t_m\le M$, and let $h(x)$ be the vector whose $j$th component is $[t_1,\ldots,t_j]e^{-tx}$. For ordered $n$ nodes $x_i$ in a fixed compact interior box in $(0,1)$, with fixed positive inter-node gaps, put $L_0=(h(x_i),h'(x_i))_{i=1}^n$. There are constants independent of $M$ and of the time gaps such that

$$
|\det L_0|\ge c e^{-mM},\qquad
\|L_0^{-1}\|\le B(M):=C(1+M)^{m-1}e^{mM}. \tag{103.1}
$$

These estimates include confluent time limits. Also $\|h^{(j)}(x)\|\le C_j(1+M)^j$ for $j=0,1,2$ on the box.

Proof. Hermite–Genocchi represents the $j$th divided difference by an integral of $(-x)^{j-1}e^{-tx}$ on a simplex. This gives the derivative estimates and continuous extension through all time collisions.

First take $m$ distinct column nodes $x$. In the evaluation determinant factor $e^{-t_j}$ from each row and put $u=1-x$, reordering the $u$ columns increasingly and retaining absolute value. Expand $e^{tu}$ in its nonnegative power series. Finite Cauchy–Binet expansions have nonnegative terms: generalized monomial Vandermondes on positive increasing nodes have positive determinants. Their sign follows from their Chebyshev zero count and the confluent Wronskian sign, which is the positive Vandermonde in the increasing integer exponents times a positive power of the confluent node. Zero nodes follow by continuity. Passing finite truncations to the limit leaves at least the powers $0,\ldots,m-1$, namely

$$
e^{-\sum_jt_j}\frac{V(t)V(u)}{\prod_{j=0}^{m-1}j!}.
$$

Successive row divided differences cancel $V(t)$. Confluence of column pairs to $h(x_i),h'(x_i)$ cancels precisely the within-pair column gaps, leaving $\prod_{i<j}(x_j-x_i)^4$, bounded below on the node box. Since $e^{-\sum_jt_j}\ge e^{-mM}$ this proves the determinant bound, including confluent times by continuity. Entries in a value column are bounded and in a derivative column are $O(1+M)$, so the cofactor formula gives the stated, possibly nonsharp, inverse bound. No inverse time separation occurs. $\square$

## 104. The exact late-cluster and relative late-cone theorem

**theorem 104.1 (pre-seed common-prior late-cone lower bound).** Fix $q\ge2$, $m=2q-2$ and the physical family of §99. For each fixed finite diameter $M_0>0$, there are $S_0,c,C,\epsilon_0>0$ and one prior on an interior box of genuine positive $q$-node laws, independent in normalized coordinates of policy, seed and $\epsilon$, such that every measurable causal policy of at most $m$ exact reads, all lying on every transcript in some $[S,S+M_0]$ with $S\ge S_0$, has Bayes expected absolute error at least $c\epsilon$. The minimax order is $\Theta(\epsilon)$. The interval may depend on the transcript, with no upper bound on $S$ and no minimum age separation.

The same conclusions hold for a fixed sufficiently small relative cone

$$
s_{\min}\ge S_0,\qquad s_{\max}\le(1+\eta)s_{\min}. \tag{104.1}
$$

In particular one may take $0<\eta\le g/(8m)$ for the fixed box gap $g$ defined below. The diameter may diverge linearly in $s_{\min}$. In a general policy, the Bayes-error contribution on good cluster or cone transcripts is at least $c\epsilon$ times the prior-and-seed probability of the good event together with the fixed early-coordinate interior condition specified in the proof. The latter condition cannot be omitted. Each lower bound holds for every fixed private seed before averaging it.

Proof. Write the law as earlier nodes $x_1<\cdots<x_n<b$, $n=q-1$, with weights $w_i$ and last mass $1-\sum_iw_i$. Choose a compact rectangular box in $(w_i,x_i,b)$ inside $(0,1)$ with all masses and node gaps bounded below. Choose it so $g=b_--x_+>0$, where $b_-$ is the lower endpoint of the final-node interval and $x_+$ the largest possible earlier node. Use the uniform box prior. Fix a smaller early-coordinate product box strictly inside it, leaving a positive boundary margin; the full final-node interval remains available. This is the early-coordinate interior condition.

Simulate repeats from stored answers, padding with distinct unused ages after the old policy if needed. On a good cluster history fillers can be chosen from $[s_{\min},s_{\min}+M_0]$; on a cone history use $[s_{\min},(1+\eta)s_{\min}]$. Countable dense lists give measurable unused choices. For no original reads choose a fixed legal interval. Exactly $m$ distinct reads therefore suffice; the original estimator may ignore extras. A good event determined by the original transcript stays observable in the padded transcript.

We first justify conditioning under merely measurable adaptation. For every fixed distinct age list, every prefix observation map has full row rank on the positive-law parameter box. To see this add the mass row and allow unnormalized weights and all $q$ node locations. A row relation gives an exponential polynomial with the corresponding distinct exponents, including zero, having double zeros at all $q$ nodes. A nonzero sum of $r$ distinct exponentials has at most $r-1$ zeros counted with multiplicity: divide by its first exponential, differentiate and induct using Rolle. The claimed relation is impossible. Restricting to mass one removes exactly the mass row.

Fix a seed. Coarea first disintegrates the prior onto the first observation fibre. On each fixed past the next age is fixed; apply coarea on that previous smooth fibre. Gram–Schmidt identifies the product of successive inverse tangential Jacobians with the inverse normal Jacobian of the fixed final list. Intermediate normalizing factors depend only on that history and cancel from final conditional density ratios. These conditional kernels are measurable: use a countable parameterized submersion atlas with the fixed-time list as an additional Euclidean parameter, integrate Borel densities, and patch on a disjoint Borel refinement. Consequently, for almost every transcript, in any graph chart solving for the $m$ earlier coordinates and leaving $b$, the conditional density in $b$ is proportional to

$$
\frac{\text{prior density}}{|\det D_{(w,x)}(F(s_1),\ldots,F(s_m))|}. \tag{104.2}
$$

The graph surface factor cancels the corresponding coarea factor. A fixed-age invertible divided-difference output transformation multiplies this determinant by a fibre-constant factor. This argument takes no derivative of the age-selection rule and makes no pointwise assertion about conditioning on a null transcript.

Fix a good padded transcript with an actual point in the smaller earlier-coordinate box. Put $S=\min_j s_j$, sort $t_j=s_j-S\in[0,M]$, and transform the readings to the successive divided differences of $F(S+t)$. With $h$ of lemma 103.1 these outputs are

$$
\sum_iw_ie^{-Sx_i}h(x_i)+(1-\sum_iw_i)e^{-Sb}h(b).
$$

Denote the interior point by $(w^0,x^0,b^0)$, and put $A_i^0=w_i^0e^{-Sx_i^0}$. Use scaled coordinates

$$
y_i=w_ie^{-Sx_i}-A_i^0,\qquad v_i=A_i^0(x_i-x_i^0).
$$

The exact output at arbitrary $b$ is

$$
\sum_i(A_i^0+y_i)h(x_i^0+v_i/A_i^0)
+e^{-Sb}\left[1-\sum_i(A_i^0+y_i)e^{S(x_i^0+v_i/A_i^0)}\right]h(b). \tag{104.3}
$$

For bounded $M\le M_0$, lemma 103.1 gives a uniformly invertible paired derivative matrix $L_0=(h(x_i^0),h'(x_i^0))$. In a ball $\|(y,v)\|\le C'e^{-Sb_-}$ the relative increments are $O(e^{-Sg})$. The early derivative differs from $L_0$ by $O(e^{-Sg})$, and the tail derivative is $O((1+S)e^{-Sg})$. The residual at zero after changing $b^0$ to any $b$ in its full interval is $O(e^{-Sb_-})$. Multiplying by $L_0^{-1}$ gives a contraction in that ball, for $C'$ large and then $S_0$ large. The margin of the smaller box ensures that all solutions stay inside the original earlier-coordinate box. The exact fibre graph therefore exists throughout the full $b$ interval. Its scaled $b$ derivative is $O((1+S)e^{-Sb_-})$, and its physical coordinate derivatives are $O((1+S)^2e^{-Sg})$.

For the relative cone let $M\le\eta S$ and use instead the ball of radius $C'B(M)e^{-Sb_-}$. Relative increments are $O(B(M)e^{-Sg})$. The early derivative error is bounded by $C(1+M)^2B(M)e^{-Sg}$ and the tail derivative by $C(1+S)e^{-Sg}$, since $SB(M)e^{-Sg}$ is small. After multiplication by $L_0^{-1}$ the errors are bounded by a polynomial in $S,M$ times

$$
e^{-Sg+2mM}\le e^{-3Sg/4}\quad\text{if }\eta\le g/(8m).
$$

The center residual is still $O(e^{-Sb_-})$ because $h$ is bounded. The same contraction works for all large $S$, uniformly in the age gaps. Its scaled derivative in $b$ is bounded by $CB(M)(1+S+M)e^{-Sb_-}$; in physical coordinates it is bounded by

$$
CB(M)(1+S+M)^2e^{-Sg}, \tag{104.4}
$$

still exponentially small. Thus this graph exists in both cases.

It is the complete prior fibre. At any fixed $b$, subtract two candidate laws: their difference is supported on at most $2(q-1)+1=m+1$ nodes and annihilates mass and all $m$ exponentials. The Chebyshev evaluation matrix on those nodes is full column rank, by the same zero count (or by adding nodes to a square matrix). Thus the two laws coincide. There is exactly the graph already constructed, with no missing distant branch.

For conditional mass compare determinants along this graph. The Jacobian from physical earlier coordinates to $(y,v)$ has exact absolute determinant

$$
\prod_i A_i^0e^{-Sx_i}.
$$

The normalized matrix $L_0^{-1}D_{(y,v)}$ of (104.3) stays within a fixed small neighborhood of the identity. Its determinant has bounded ratios on the graph. The factor $\det L_0$, although possibly tiny, cancels from ratios. So do the fixed $A_i^0$, while $S|x_i-x_i^0|$ is uniformly small, also in the cone by (104.4). Thus the physical determinant in (104.2) has bounded ratios. Under the uniform prior the conditional density of $b$ is bounded above and below by fixed multiples of uniform density on its full interval. In particular two fixed separated subintervals each carry conditional probability bounded below.

Let $f_\epsilon(x)=(a+\epsilon x)^{-1}$. Along the graph,

$$
\frac{dR_\epsilon}{db}
=-\frac{\epsilon(1-\sum_iw_i)}{(a+\epsilon b)^2}
+\sum_iw_i'[f_\epsilon(x_i)-f_\epsilon(b)]
+\sum_iw_ix_i'f_\epsilon'(x_i). \tag{104.5}
$$

Normalization is essential: every weight term has the difference in brackets and hence an $\epsilon$ factor. By (104.4), or its bounded-diameter version, the corrections are $\epsilon$ times an exponentially small polynomial factor. Increase $S_0$ so they are less than half the uniformly negative direct tail derivative. The target then differs by at least $c\epsilon$ across the two separated $b$ intervals. Pairing their positive conditional masses shows that any transcript-based real estimate has conditional expected absolute error at least $c'\epsilon$.

This holds on every good transcript whose fibre contains an early-coordinate interior point, for almost every transcript in the conditional sense above. Integrating gives at least $c\epsilon$ times the probability of the good event together with the actual early-coordinate interior condition; the event of a fibre having such a point contains that joint event. In the restricted experiment every transcript is good, so this probability is the fixed positive prior mass of the smaller early box. Average over the independent seed. Finally the no-query midpoint of $[1/(a+\epsilon),1/a]$ gives uniform $O(\epsilon)$ error on the entire physical family, proving the matching upper and the stated minimax order. All readings in (104.3) remain exact. $\square$

## 105. Attribution, accepted scope and the remaining exact-age problem

This is a compact complete rendering of the heat research author's two proofs, with literature status `repo-derived`. The antecedents are the original positive complete-network realization and deterministic approximation in II §§87–88, the common-prior small-age theorem 91.1 and unrestricted two-atom theorem 92.1. Classical quadrature and Chebyshev-system attribution remains as in II §87, including Tobias Jawecki, arXiv:2410.04885. The new inferences are the Christoffel and ordinary upper-law anchored charts, uniform exact two-late online coordinates, common-prior measurable switching penalty, and exact late-cone fibre theorem with quantitative paired determinant. No external priority is asserted. Publication rendering preserves the author statements and approved scope; the independent ordinary mathematical audits approve the two exact inputs below.

The read-only Theory pin is `78bdcf5b00ffd914a49cd967eeb58b8adf86266c`; Heat III before this append has 714 lines, 52,731 bytes and SHA-256 `1f4b21b02a8579be18ae85e384a92554ad2e216441a3507ad3532e2e39b2671b`. Persistent input `dec12-arbitrary-clocks-and-entropy/heat/proof.txt` has SHA-256 `d4b840e2eee2a65017d8a4159dab393638effec5f2ea4eebb84f8f49bd98c2a3`. Its independent APPROVE is `heat-audit/heat-audit.txt`; the companion `late-cluster.txt` has SHA-256 `df28290ee1637227d9bc80970b5f0f6a6c29153ca7a7ab401fcfa626b0eaf6ff` and independent APPROVE `heat-audit/cluster-audit.txt`. Audit digests are retained in the publication receipt. Both full author proofs and both audit reports remain in the persistent research workspace. This supplements [Requests #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943).

For $q\ge3$, theorem 102.1 covers the two bands with at most two late reads; theorem 104.1 separately covers all reads in one sufficiently late fixed-width cluster or a sufficiently narrow relative cone, for every $q\ge2$. Neither covers arbitrary mixed intermediate ages in $(S,T)$, three or more widely arranged late reads outside the cone, or several diverging late clusters. The unrestricted exact common-prior $\Omega(\epsilon^{4q-3})$ problem for all positive finite ages and $q\ge3$ therefore remains open here. The arbitrary-age deterministic result II §88 alone does not prove it. There is no sharp adaptive leading constant, new general-port Kron factor, Gaussian approximation to exact data, Lean/kernel verification or frozen coverage in this append. The conditional contribution in theorem 104.1 retains its interior-coordinate condition, and the penalties in (102.2) concern numerical-history volumes.

## 追加锚（本行以下为增补区）

## 106. Exact separated late reads in the original positive network

This append continues accepted Theory #1314, §§99–105, from shared read pin `083131d03947731637f8a985caae1ae197795992`. It uses exactly II §87 and III §99's positive complete-network experiment. In normalized coordinates the unknown law and target are

$$
\nu=w\delta_l+v\delta_z+p\delta_b,\quad0<l<z<b<1,\quad w,v,p>0,\quad w+v+p=1,
$$

$$
F(t)=we^{-lt}+ve^{-zt}+pe^{-bt},\qquad R_\epsilon=\int(a+\epsilon x)^{-1}\,d\nu(x),\qquad a>0\text{ fixed}.
$$

Normalized age $t$ means physical age $t/\epsilon$. The full physical heat matrix is exactly equivalent to $F(t)$, retaining every exponentially small term. Intersect the small-$\epsilon$ range with the physical positivity cutoff (99.1). The fixed matrix and balanced-current loss factors remain unchanged.

Fix any $\eta>0$. Constants below may depend on $a,\eta$, fixed chart boxes and realization factors, but are uniform in the policy, private seed, $\epsilon$ and all legal finite ages, gaps and ratios. Numerical age order does not prescribe causal query order. These are separated query classes, not the unrestricted arbitrary-late-age problem.

## 107. A fixed pre-seed prior and uniform exact deflation

**lemma 107.1 (exact separated-pair charts).** One explicit prior on genuine interior three-node laws admits the two product charts below. The four-answer transformations for sorted ages $r<s<T<U$, $T\ge(1+\eta)s$, approach the A-chart in $C^1$ at rate $Ce^{-cr}$. For one early age $0<\sigma\le s_0$ and late ages $r<T<U$, $T\ge(1+\eta)r$, the transformation approaches the B-chart at rate $C(\sigma+1/r)$. These are invertible exact offline transformations of raw answers, uniform under arbitrarily small positive within-pair gaps and unbounded ratios, including unbounded $U/T$.

Proof. Set $h=1/100$. Let $\pi$ be uniform in independent coordinates $(l,z,b,w,v)$ on

$$
|l-1/8|,\ |z-1/2|,\ |b-7/8|,\ |w-1/2|,\ |v-1/3|\le h,\qquad p=1-w-v.
\tag{107.1}
$$

This prior is fixed before the policy, seed and $\epsilon$. All weights, node gaps and endpoint distances have fixed positive lower bounds. Inside it take product boxes with common free-coordinate interval $\mathcal B=[7/8-h/4,7/8+h/4]$ and radius $d=10^{-5}$ in each of the four other coordinates, centered at

$$
\begin{aligned}
\text{A: }\theta&=(l,A,z,\Gamma),&\theta_*&=(1/8,\log(1/2),1/2,\log(1/3)),&A&=\log w,\ \Gamma=\log v;\\
\text{B: }\theta&=(\mu,l,A,z),&\theta_*&=(3/8,1/8,\log(1/2),1/2),&\mu&=M_1.
\end{aligned}
$$

In B put $W_0=1-e^A$, $H_0=\mu-e^Al$; reconstruct

$$
v=(W_0b-H_0)/(b-z),\qquad p=(H_0-W_0z)/(b-z). \tag{107.2}
$$

Both boxes lie inside (107.1). At B's central $\theta$, $p=(1/16)/(b-1/2)$, so varying $b$ by $h/4$ changes $v$ by less than $.0012$; the four radius-$d$ variations contribute less than $.0001$, leaving the $.01$ prior margins. Other inequalities have larger margins. The A weight Jacobian is $wv\ne0$; B has factor $-1/(b-z)$ in $\mu$ and $w=e^A$. Thus the prior densities in both charts are smooth and bounded above and below. We can restrict $\pi$ to either box as a submeasure; no identical chart-uniform densities are assumed.

For $0<T<U$ set the exact high-pair chord outputs

$$
L_0=\frac{\log F(T)-\log F(U)}{U-T},\qquad A_0=\log F(T)+TL_0.
$$

With $D_0=z-l>0$,

$$
\log F(t)=\log w-lt+V(t),\qquad
V(t)=\log[1+(v/w)e^{-D_0t}+(p/w)e^{-(b-l)t}].
$$

Direct differentiation for $j=0,1$ bounds the value and first law derivatives of $\partial_t^jV(t)$ by $C(1+t)^K e^{-D_0t}$ for a fixed integer $K$. The denominator is at least one; keep the same law's exponent $D_0$ before taking uniform bounds. Integral divided differences give

$$
\frac{V(U)-V(T)}{U-T}=\int_0^1V'(T+u(U-T))\,du,
$$

and $\sup_{t\ge T}(1+t)^Ke^{-D_0t}\le C'(1+T)^Ke^{-D_0T}$. Consequently the errors $L_0-l$, $A_0-\log w$ and their first law derivatives are bounded by $C(1+T)^{K+1}e^{-D_0T}$, uniformly even as $U-T\downarrow0$ or $U/T\to\infty$. Including the log-mass correction is essential; $-\log F(T)/T$ alone has a $1/T$ location error.

For $0\le t\le T/(1+\eta)$ define the exact residual

$$
G(t)=F(t)-e^{A_0-L_0t},\qquad B_0=A_0-\log w,\quad D_1=L_0-l.
$$

Then

$$
\frac{G(t)}{ve^{-zt}}=1+(p/v)e^{-(b-z)t}+E(t),\qquad
E(t)=(w/v)e^{D_0t}[1-e^{B_0-tD_1}].
$$

For large $T$, $|B_0-tD_1|$ is small throughout this range. Differentiating once in time and once in law coordinates adds only bounded coefficients and polynomial factors in $T,t$. Keeping the same $D_0$ in the preceding error estimate yields

$$
|E(t)|+|\partial_tE(t)|\text{ and their first law derivatives}
\le C(1+T)^Ke^{-(T-t)D_0}\le C(1+T)^Ke^{-c_\eta T}=:\Delta(T).
$$

No upper bound on $U$ enters. In particular $G(t)>0$ for large $T$, since its bracket is at least $1-|E(t)|\ge3/4$. For $V_1(t)=\log[1+(p/v)e^{-(b-z)t}+E(t)]$, its value and first law derivatives after zero or one time derivative are bounded by $C(1+t)^Ke^{-(b-z)t}+C\Delta(T)$.

For $r<s\le T/(1+\eta)$ take

$$
L_1=\frac{\log G(r)-\log G(s)}{s-r},\qquad A_1=\log G(r)+rL_1.
$$

The same integral divided difference, with $r\le T$, gives

$$
(L_0,A_0,L_1,A_1)=(l,\log w,z,\log v)+E_A,\qquad\|E_A\|_{C^1}\le Ce^{-cr}.
\tag{107.3}
$$

Indeed the ordinary upper tail is at most $C(1+r)^{K+1}e^{-gr}$, and contamination at most $C(1+T)^{K+1}e^{-c_\eta T}$. Absorb polynomials into smaller positive exponents and use $T\ge r$.

For a single lower late read instead take $Z_1=-\log G(r)/r$. The same bounds and bounded $\log v$ give $(L_0,A_0,Z_1)=(l,\log w,z)+E_3$, $\|E_3\|_{C^1}\le C/r$. The exact early output $Y=(1-F(\sigma))/\sigma$ obeys $Y=M_1+O(\sigma)$ in $C^1$ by the integral/Taylor remainder formula. Thus

$$
(Y,L_0,A_0,Z_1)=(\mu,l,A,z)+E_B,\qquad\|E_B\|_{C^1}\le C(\sigma+1/r).
\tag{107.4}
$$

The free-$b$ derivative is included. These are exact coordinates, not truncated experiments. At fixed ages reconstruct high answers as $e^{A_0-L_0t}$ and lower A answers as $e^{A_0-L_0t}+e^{A_1-L_1t}$. In B reconstruct the early answer as $1-\sigma Y$ and the low late answer as $e^{A_0-L_0r}+e^{-rZ_1}$. All output Jacobians are nonzero at distinct positive ages; no quantitative lower bound on their sizes is needed. This is offline inversion for a fixed final list, not knowledge of future policy choices. $\square$

## 108. Exact fibres under arbitrary measurable causal selection

**lemma 108.1 (pre-seed common-prior conditioning).** For all sufficiently small $s_0$ and sufficiently large $S_0$, the two restricted-prior charts of §107 give a fixed positive-mass event of full exact transcripts whose conditional free-$b$ density is uniformly comparable to uniform measure on the entire $\mathcal B$. This holds for every fixed private seed and every measurable causal policy in the respective separated classes. No differentiability of time selection, bounded ratios or lower bound on within-pair gaps is required.

Proof. Fix the full private seed. Each age selection is now deterministic and measurable. At every fixed distinct positive age prefix of length $j\le4$, the $j$ observation gradients have full row rank on the interior three-law manifold. Otherwise a relation, after adjoining the mass row, gives a nonzero exponential polynomial in $1$ and these $j$ exponentials with double zeros at all three distinct nodes. Such a sum of $j+1$ distinct exponentials has at most $j$ zeros with multiplicity: divide by its first exponential, differentiate, and induct using Rolle. Six zeros are impossible. Thus the mass-one restriction preserves full rank.

Apply the sequential coarea/disintegration of §104 to the prior restricted to either product box. At each fixed past the next age is a fixed numerical parameter. Coarea on the previous smooth fibre and Gram–Schmidt multiply the inverse tangential Jacobians to the inverse normal Jacobian of the fixed final age list. Intermediate normalizations depend only on that past and cancel in final density ratios. A countable parameterized submersion atlas, with ages as additional Euclidean parameters and disjoint Borel refinement, supplies measurable kernels without differentiating the policy.

For almost every full transcript $\tau$, on a graph $\theta=\theta_\tau(b)$, the conditional density in $b$ is proportional to

$$
\frac{\rho_{\rm prior}(\theta_\tau(b),b)}{|\det D_\theta Q_t(\theta_\tau(b),b)|}, \tag{108.1}
$$

where $Q_t$ is the raw four-answer map at that transcript's fixed ages. The graph-length surface factor cancels the same factor in the normal Jacobian, as in (104.2). This is almost-everywhere disintegration, not pointwise conditioning on a null event.

Write either transformed map as $H_t(\theta,b)=\theta+E_t(\theta,b)$. Choose $s_0,S_0$ so that the uniform $C^1$ error is small compared with the box margins and $\|D_\theta E_t\|<1/4$. For every $y$ in a fixed inner output box and every $b\in\mathcal B$, the equation $\theta=y-E_t(\theta,b)$ is a contraction on a uniformly small closed ball about $y$. It has a solution, and the Lipschitz bound gives uniqueness throughout the full box. Differentiation in $b$ gives

$$
|\theta_\tau(b)-y|+|\theta'_\tau(b)|\le C\delta,
\quad \delta=Ce^{-cS_0}\text{ in A},\quad\delta=C(s_0+1/S_0)\text{ in B}.
\tag{108.2}
$$

Invertibility of the fixed-age output transform makes this the complete raw-answer fibre within the restricted box. Every point on it triggers the same chronological ages and answers, by induction on the causal policy, including lower numerical ages requested after higher ones. No branch indicator is omitted.

In (108.1), replace $Q_t$ by $H_t$. The output-transform determinant is constant on the conditioned fibre because both raw answers and ages are fixed, and cancels in density ratios, however large or small it is. The determinant of $D_\theta H_t$ stays between fixed positive bounds, as does the prior density. This gives uniform two-sided bounds for the conditional $b$ density on the whole interval.

Finally a further fixed inner $\theta$ box has positive prior mass. Uniform closeness to $\theta$ puts the transformed output of every actual input in that inner box into the preceding inner output box for every legal final list. This yields positive mass independent of policy and seed. We condition on the full transcript, not just the offline $y$, which may depend on future ages. $\square$

## 109. The two separated exact orders, repeats and early stops

**theorem 109.1 (precise separated query classes).** Fix $\eta>0$. There exist $s_0>0$, $S_0>s_0$, $\epsilon_0,c,C>0$ such that the single explicit pre-seed prior (107.1) works for both classes below for every $0<\epsilon<\epsilon_0$.

Class A consists of policies making exactly four distinct finite normalized reads whose sorted list on every transcript obeys $S_0\le r<s<T<U$, $T\ge(1+\eta)s$. For every fixed seed, $\int|\widehat R-R_\epsilon|\,d\pi\ge c\epsilon$, and the minimax order is $\Theta(\epsilon)$.

Class B consists of exactly four distinct finite reads in any causal order: one $0<\sigma\le s_0$ and three sorted late ages $S_0\le r<T<U$, $T\ge(1+\eta)r$. For every fixed seed, the same prior gives error at least $c\epsilon^3$, and minimax order $\Theta(\epsilon^3)$. All three late ages may exceed any prescribed finite $L(\epsilon)\to\infty$.

In either class the seed is arbitrary and independent of the law, feedback and final estimate are arbitrary measurable functions, and the input is chosen before the seed. There is no bound on maximum age or ratios and no positive lower bound on within-pair gaps. Policies may depend on known $\epsilon$. Constants need not be uniform as $\eta\downarrow0$.

For any finite band boundaries $L>S_0$ and $H\ge(1+\eta)L$, possibly depending on $\epsilon$ but not seed or input, the same respective orders and common-prior bounds hold with at most two reads in $[S_0,L]$ and at most two in $[H,\infty)$, or with at most one in $(0,s_0]$, one in $[S_0,L]$, and two in $[H,\infty)$. No other reads are allowed in these band classes; repetitions and early stopping are allowed.

Proof. In A, (108.2) makes $l,\log w,z,\log v$ have $b$ derivatives $O(\delta)$. With $f_\epsilon(x)=(a+\epsilon x)^{-1}$, normalization gives exactly

$$
\frac{dR_\epsilon}{db}=pf'_\epsilon(b)+w'[f_\epsilon(l)-f_\epsilon(b)]+v'[f_\epsilon(z)-f_\epsilon(b)]
+wl'f'_\epsilon(l)+vz'f'_\epsilon(z).
$$

The direct term is at most $-c_0\epsilon$, and every correction is $O(\epsilon\delta)$, because both derivatives and differences of $f_\epsilon$ are $O(\epsilon)$. Choose $S_0$ large to retain magnitude at least $c_0\epsilon/2$ with negative sign. Two fixed separated $b$ subintervals then have target separation at least $c_1\epsilon$ and conditional masses bounded below by §108. The triangle inequality gives the conditional lower bound for every transcript-measurable estimate. Integrate over the fixed positive-mass event and then the chart submeasure to get the bound under $\pi$. Tonelli averages it over any independent seed distribution; worst-input expected risk is at least the prior average. The midpoint of $[1/(a+\epsilon),1/a]$ has uniform $O(\epsilon)$ error on every probability law on $[0,1]$, and can ignore any legal four reads. This proves A's matching upper.

For B, set $K_0=H_0-W_0z=\mu-wl-(1-w)z>0$, with central value $1/16$ and a positive lower bound on the boxes. Equation (107.2) gives, for each integer $j\ge1$,

$$
M_j=wl^j+W_0z^j+K_0\sum_{i=0}^{j-1}b^{j-1-i}z^i.
$$

Thus $M_2$ is affine in $b$ with slope $K_0$, and $M_3$ quadratic with leading coefficient $K_0$. This is a three-anchor chart, extending the one/two-anchor setup of §100.

Fix the full transcript, including its early $\sigma$ and exact answer. Let $h_\sigma\in\operatorname{span}(1,e^{-\sigma x})$ match $f_\epsilon,f'_\epsilon$ at zero. Its law integral is fixed on the entire exact fibre by mass and the early answer. For $\mathcal A=\partial_x(\partial_x+\sigma)$,

$$
\mathcal A f_\epsilon=\frac{p_0+p_1x}{(a+\epsilon x)^3},\quad
p_0=2\epsilon^2-a\sigma\epsilon,\quad p_1=-\sigma\epsilon^2,\quad N=\max(|p_0|,|p_1|).
$$

Polynomial evaluation at $-a/\epsilon$ gives $N(1+a/\epsilon)\ge2\epsilon^2$, hence $N\ge c_a\epsilon^3$ for small $\epsilon$. This is a polynomial identity, not a nonphysical input. With $J_tg(x)=\int_0^xe^{-t(x-u)}g(u)du$, the zero initial jets imply exactly $f_\epsilon-h_\sigma=J_0J_\sigma\mathcal A f_\epsilon$. Bounded Volterra norms, $\|J_\sigma-J_0\|\le C\sigma$ and the denominator replacement yield uniformly

$$
f_\epsilon-h_\sigma=a^{-3}(p_0x^2/2+p_1x^3/6)+O((\sigma+\epsilon)N).
$$

No bound on the possibly large interpolation coefficients is needed as $\sigma\downarrow0$. At ideal $\theta=y$, define $Q_{y,p}(b)=a^{-3}[p_0M_2(y,b)/2+p_1M_3(y,b)/6]$. If $p_1\ne0$, this quadratic has nonzero leading coefficient $a^{-3}K_0p_1/6$; if $p_1=0$, $N>0$ makes it affine of nonzero slope $a^{-3}K_0p_0/2$. It is never constant for normalized nonzero $(p_0,p_1)$. Compactness of $y$ in the inner box and $\max(|p_0|,|p_1|)=1$, and continuity of distance from constants, give

$$
\inf_c\int_{\mathcal B}|Q_{y,p}(b)-c|\,db\ge c_*N,\qquad c_*>0.
$$

Moving to the actual fibre $\theta_\tau(b)=y+O(\delta)$ costs $C\delta N$, and the Volterra remainder costs $C(s_0+\epsilon)N$. Choose $s_0$ small, then $S_0$ large, then $\epsilon_0$ small so these cost less than half the fixed $L^1$ margin. Both the estimate and the integral of $h_\sigma$ are constant on the full transcript fibre. Its density lower bound therefore gives conditional loss at least $cN\ge c'\epsilon^3$. Integrate over the positive-mass event, then over any independent seed, as in A. No adversary waits for a seed or chosen ages.

For B's matching upper choose normalized $\sigma=2\epsilon/a$ and $\widehat R=[1+F(2\epsilon/a)]/(2a)$. Expansion through degree two agrees with $R_\epsilon$ on the constant, $M_1$ and $M_2$ terms, leaving uniform $O(\epsilon^3)$ error on all laws on $[0,1]$. This is also the one-positive-node Radau rule with fixed zero node for $e^{-at}dt$. For small $\epsilon$, $\sigma\le s_0$; choose any three additional legal late ages, all above the prescribed finite lower function, and ignore them. Thus the upper holds for all at-most-three-node laws, while the lower uses interior three-node laws in the same network.

For the band corollary, simulate any repeated read using the stored exact answer, spend an unused extra read in the same band and ignore it in the simulation. After stopping, pad to the displayed per-band counts. Fixed countable dense lists provide measurable distinct unused choices in each nondegenerate band. The augmented policies are more informative, still obey the numerical middle separation, and lie in A or B. Their lower bounds imply those for the original policies. The midpoint and early-rule upper estimators are legal under the at-most counts. $\square$

## 110. Attribution, approval and the exact remaining frontier

Existing Theory author The Omega Institute and CC-BY-4.0 license remain. II §87 supplies the physical realization and minimax loss; III §§90–91 supply the common-prior setup, §§99–102 the positive charts and one/two arbitrary late proofs, and §§103–105 the paired determinant, late-cone theorem and measurable causal coarea argument. The inherited classical Chebyshev/Rolle and Radau attribution, including the pinned reference to Tobias Jawecki arXiv:2410.04885 for approximation context, is retained. New here are the exact deflation estimates (107.3)–(107.4), the explicit three-anchor $M_2,M_3$ chart, and their separated-class common-prior consequences. Integral divided differences, rather than inverse-gap bounds, handle within-pair collisions and unbounded maximum ages.

Compact publication of the retained research source `heat/proof.txt` (SHA-256 `4f8b6799a2522a34c3c73e389104edd84995a0e912a43231f1bd2e56024a455f`), independently reviewed in `heat-audit/audit.txt` (SHA-256 `7425d7f5418fa06ef4bd81c9ae6b486b67d512e9fb112206df3e775bdb6b5bd2`). The caller marker pins these exact files before publication. The long source and audit remain byte-retained; the compact source preserves their physical inputs, entropy subtractions, loss and output quantifiers.

Class A includes $(L,L^2,L^3,L^4)$ for all sufficiently large $L$, which may depend arbitrarily on $\epsilon$. It need not include $(L,L^2,L^2+1,L^4)$ at fixed $\eta$. The exactly-four-distinct-read assertions and the separately stated at-most-band assertions retain their precise restrictions. No theorem here covers all four arbitrary late reads, all three arbitrary late reads with early reads, mixed intermediate ages, or unrestricted $q\ge3$ common-prior $\epsilon^{4q-3}$ order. It does not remove §104's interior-coordinate caveat, round away tiny exact contributions, claim a Gaussian surrogate, sharp adaptive leading constant or general-port Kron factor. No external priority, Lean/kernel or frozen coverage is asserted. Original proof and audit bytes remain in persistent research storage; publication uses one serial native writer and no Lean, Oracle or additional agent.

## 追加锚（本行以下为增补区）

## 111. One small read and three arbitrary finite late reads

**theorem 111.1 (exact arbitrary late triples on the physical three-node family).** Use the fixed positive-network realization and losses of §99 with $q=3$, and the single prior (107.1). There exist $s_0,S_0,c,C,\epsilon_0>0$, with $s_0<S_0$, such that every jointly measurable causal policy and estimator with at most one normalized age in $(0,s_0]$, at most three finite normalized ages in $[S_0,\infty)$, and no other reads has prior expected error at least $c\epsilon^3$ for every fixed private seed. Here $0<\epsilon<\epsilon_0$ also satisfies the physical positivity cutoff. The minimax order is $\Theta(\epsilon^3)$, including when all four distinct reads are mandatory and the three late ages must exceed any prescribed finite lower function of $\epsilon$. No lower bound on differences or upper bound on ratios of distinct late ages is needed. The exact centered response matrix and the fixed nonzero balanced-current dissipation have the same order with their respective fixed factors.

Proof. The following argument gives the exact output coordinates, causal disintegration, residual estimate and attaining order. The logarithmic curvature coordinate extends the Class B proof of §109 from separated to arbitrary finite late triples.

```text
ONE SMALL AND THREE ARBITRARY EXACT LATE READS FOR q=3
An ordinary mathematical proof; proposed extension after Theory #1321
Date: 2026-12-12

1. Exact source, attribution, and newly settled condition

Only the shared read-only checkout
  /Users/macstudio/omega/trureturing-source-theories
at HEAD 68de81b4275c9cbc3232c24d5fa666ec93ff3500 was used.
No repository mutation, build, worktree, additional agent, or Oracle was used.
The inherited sources are by The Omega Institute, CC-BY-4.0:

[II] docs/develop/theory/
     ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_II.md,
     sections 87-89, especially (6)-(10) in section 87.
     SHA256 9ac94f11f04e1ba1cd7494a17f567dbaa9ae8f4a53bda24256962d370fb2a2d2.
[III] docs/develop/theory/
      ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_III.md.
      SHA256 aae73e752682770e8b8cb62c38e9fc50389665df4aff32ae526392e62f2359aa.

Read first: [III] sections 103-105 (bounded cluster/relative cone inverse)
and 106-110 (separated-pair exact inverse). Precise inherited ingredients:
  * sections 90,99 and [II] 87: physical positive-network model and loss;
  * section 107, (107.1)-(107.2): explicit prior and B product chart;
  * sections 104,108: causal sequential-coarea disintegration;
  * section 109, Class B: early-answer residual polynomial argument and
    one-node Radau upper estimator.
The classical Chebyshev/Rolle, Hermite-Genocchi and Radau ingredients retain
their inherited attribution; the pinned approximation reference is Tobias
Jawecki, arXiv:2410.04885. No external priority is asserted.

NEW HERE: an exact normalized logarithmic-curvature coordinate, with a
uniform C^1 estimate for EVERY sorted triple of finite late ages r<T<U.
It removes T >= (1+eta)r from section 109 Class B altogether. Thus it covers
one small read plus three arbitrary late reads, including triples in a
single cluster and two lower late reads followed by a single outlier.
There is no upper-age, ratio, diameter, or positive separation restriction.
This proof does not assert a theorem for four arbitrary late reads, or for
an early read at an arbitrary intermediate normalized age.

2. Complete theorem and physical quantifiers

Fix a>0 and the fixed masses, labelled ports, frame, and norm of [III] 99
with q=3 hidden vertices. In normalized law coordinates write
  nu = w delta_l + v delta_z + p delta_b,
  0<l<z<b<1, w,v,p>0, w+v+p=1,
  F(t)=w exp(-lt)+v exp(-zt)+p exp(-bt),
  R_epsilon(nu)=integral (a+epsilon x)^(-1) dnu(x).
The upper bound will hold for all probability laws on at most three nodes
in [0,1]; the lower prior uses strictly interior three-node laws.

There exist s0>0, S0>max(1,s0), epsilon0>0, c,C>0 such that for every
0<epsilon<epsilon0 within the physical positivity cutoff, every jointly
measurable causal policy and estimator with one small read
  0<sigma<=s0
and three distinct late reads whose sorted values satisfy only
  S0<=r<T<U<infinity
obeys, FOR EVERY FIXED PRIVATE SEED xi,
  integral |Rhat_xi(nu)-R_epsilon(nu)| dpi(nu) >= c epsilon^3.       (2.1)
Here pi is exactly the single normalized-coordinate prior (107.1) of [III]:
uniform in independent coordinates (l,z,b,w,v) with
  |l-1/8|, |z-1/2|, |b-7/8|, |w-1/2|, |v-1/3| <= h=1/100,
  p=1-w-v.
This prior is fixed before policy, seed, and epsilon. For each known epsilon
it is pushed through the ORIGINAL positive-network realization. The
algorithm may depend on epsilon, and all of its coins are in an independent
seed. The numerical order r<T<U does not prescribe causal query order;
the small read can occur anywhere in that order.

The same lower bound holds for policies with AT MOST one read in (0,s0]
and AT MOST three reads in [S0,infinity), and no other reads, including
repetitions and early stopping. Both experiments have minimax risk
  inf_policy sup_nu E_xi |Rhat-R_epsilon(nu)| = Theta(epsilon^3).    (2.2)
The assertion also holds if every late read must exceed any prescribed
finite L(epsilon), in particular any L(epsilon)->infinity. Constants do
not depend on L, policy, seed, epsilon, ages, gaps, or ratios. They can
depend on a, the fixed boxes, and fixed physical loss factors.

For clarity the preserved physical realization is as follows. Let H be
total mass, M the diagonal mass matrix, z_stat=M^(1/2)1/sqrt(H),
P0=I-z_stat z_stat^T, and B=M^(-1/2)J_port. Take the fixed frame E with
first column e in ran(P0 B), and the Householder U_nu from [II] 87 mapping
the first coordinate vector to (sqrt(w),sqrt(v),sqrt(p)). Set
  L_nu=aP0+epsilon E U_nu diag(l,z,b) U_nu^T E^T,
  c_ij=-sqrt(m_i m_j)(L_nu)_ij.
For epsilon<(a/2) min_(i<j) sqrt(m_i m_j)/H, every c_ij is strictly
positive, with the same complete topology, labels, and masses. Put
  V=B^T e e^T B !=0, C_phys=B^T P0 B-V.
Then the full actual matrix at physical age t/epsilon is exactly
  H_stat+exp(-at/epsilon) C_phys
        +V exp(-at/epsilon) F(t),
and the centered DC target is C_phys/a+V R_epsilon. Every finite exact
matrix read is equivalent to F(t), including every exponentially small
term. Nothing below replaces, truncates, or adds noise to this experiment.
The centered matrix minimax order transfers by a norming functional for V
and by the affine upper estimator. For at least two ports and a prescribed
nonzero balanced current j, choose e=Bj/||Bj|| as in the source; dissipation
equals ||Bj||^2 R_epsilon, so the same order has that fixed loss factor.

3. A simplex kernel whose logarithmic derivative is uniformly bounded

For u=T-r>0, v_age=U-r>u, define the fixed known kernel
  Delta={(alpha,beta):alpha,beta>=0, alpha+beta<=1},
  d(alpha,beta)=u alpha+v_age beta,
  K_D(u,v_age)=2 integral_Delta exp(-D d(alpha,beta)) d alpha d beta.
It is strictly positive for every finite triple, including continuous
time-collision limits. Fix the reference D_*=3/8 and let K_*=K_(D_*).

For every u,v_age>=0 and D>0, define E_D using probability density
2 exp(-D d)/K_D on Delta. Then
  partial_D log K_D=-E_D d,       0<=E_D d<=2/D.                  (3.1)
Proof: the first identity is differentiation of a finite integral. Apply
the divergence theorem on Delta to
  (alpha,beta) exp(-D d(alpha,beta)).
Its divergence is (2-D d)exp(-D d). Flux through the coordinate faces is
zero and flux through alpha+beta=1 is nonnegative. Consequently
  2 integral exp(-D d)-D integral d exp(-D d)>=0,
which proves (3.1). This also covers zero offsets by continuity.
In particular, for D in any fixed compact subinterval of (0,infinity),
  |log(K_D/K_*)| <= 2 |log(D/D_*)| <= C,
  |partial_D log K_D| <= C.                                      (3.2)
There is NO dependence on either age offset. This is the main estimate
that replaces the separated-pair requirement.

4. Exact three-late coordinates, uniform in all time configurations

In this section all C^1 norms refer to law coordinates with times held
fixed. All estimates hold on the full compact prior box, hence in the B
chart below, with fixed positive gaps and weights. Write
  A=log w, D=z-l, E_gap=b-z, B_gap=b-l, alpha_0=v/w, beta_0=p/w,
  L(t)=log F(t)=A-lt+V_tail(t),
  V_tail(t)=log(1+alpha_0 exp(-Dt)+beta_0 exp(-B_gap t)).
Fix any r<T<U. Define exactly from the THREE RAW ANSWERS
  L0=(L(T)-L(U))/(U-T),
  A0=L(T)+T L0,
  C2=2 L[r,T,U],
  Z=L0-(1/r) log(C2/K_*(T-r,U-r)).                              (4.1)
The brackets denote the usual second divided difference. In particular
  L[r,T,U]=((L(U)-L(T))/(U-T)-(L(T)-L(r))/(T-r))/(U-r).
Strict convexity of log F gives C2>0, so this definition is valid for every
interior three-node law and every distinct finite triple.

We claim uniformly for r sufficiently large,
  ||(L0,A0,Z)-(l,log w,z)||_(C^1) <= C/r.                       (4.2)
No time gaps enter the constant.

First, integral divided differences give
  L0-l=-integral_0^1 V_tail'(T+q(U-T)) dq,
  A0-A=V_tail(T)+T(L0-l).
The value and first law derivatives of V_tail and V_tail' are bounded
by a fixed polynomial in t times exp(-g t), where g>0 is a fixed lower
bound on D and E_gap. Taking the supremum for t>=T proves
  ||L0-l||_(C^1)+||A0-A||_(C^1) <= C exp(-cT).                  (4.3)
This estimates a divided difference by an integral, not by inverse gaps;
it also has no upper-U restriction.

For the curvature use the following exact identity:
  L''(t)=(v/w)D^2 exp(-Dt) [1+e(t)],
  1+e(t)=
    [1+(p/v)(B_gap^2/D^2)exp(-E_gap t)
       +(p/w)(E_gap^2/D^2)exp(-B_gap t)]
    /[1+(v/w)exp(-Dt)+(p/w)exp(-B_gap t)]^2.                    (4.4)
It follows either by differentiating log F or from the tilted-variance
formula. All three atoms appear in (4.4). On the fixed box,
  |e(t)|+|nabla_law e(t)| <= C(1+t)^k exp(-g t)
for a fixed integer k, and therefore their supremum over t>=r is at most
C exp(-c r). The same bounds hold after smooth conversion to B coordinates.

Hermite-Genocchi, with its area-1/2 simplex normalization, gives exactly
  C2=2 integral_Delta L''(r+d) d alpha d beta
     =(v/w)D^2 exp(-Dr) K_D [1+e_bar],                         (4.5)
where e_bar=E_D[e(r+d)]. It satisfies
  ||e_bar||_(C^1)<=C exp(-c r).                                (4.6)
Indeed the value is bounded by the supremum of e. Differentiating its
normalized weighted average, for each law coordinate j, gives
  partial_j e_bar=E_D[partial_j e(r+d)]
                 -(partial_j D) Cov_D(d,e(r+d)).
The covariance has absolute value at most 2(E_D d) sup|e|, and (3.1)
bounds it uniformly, even when U/r is unbounded. This proves (4.6).

Taking logarithms in the exact factorization (4.5), for large r,
  log(C2/K_*)=log(v/w)+2log D-Dr+log(K_D/K_*)+log(1+e_bar).
The expression other than -Dr has uniformly bounded C^1 norm by (3.2),
(4.6), and compactness of the law box. Consequently
  Z=z+(L0-l)
       -[log(v/w)+2log D+log(K_D/K_*)+log(1+e_bar)]/r.
This and (4.3) prove (4.2). We have bounded the exact map's approximation
error; we have not replaced its data by the leading curvature term.

At every fixed distinct triple (4.1) is an invertible transformation of
the raw answers on its image. Given (L0,A0,Z), recover
  L(T)=A0-T L0, L(U)=A0-U L0,
  C2=K_* exp(r(L0-Z)),
  L(r)=L(T)+(T-r)[L0+(U-r)C2/2],
and then exponentiate all three logs. These formulae verify signs and all
factors of 2. The transformation's Jacobian is nonzero, however small its
entries might be. In particular it remains invertible for arbitrarily
small positive within-triple gaps. The kernel integral is known from the
times and D_* alone, not from the unknown law.

5. The inherited B chart and a uniform exact product inverse

As in [III] 107, set theta=(mu,l,A,z), mu=M1, A=log w, and leave b free.
Set W0=1-exp(A), H0=mu-exp(A)l, and reconstruct
  v=(W0 b-H0)/(b-z), p=(H0-W0 z)/(b-z).                         (5.1)
Use the product box
  theta_*=(3/8,1/8,log(1/2),1/2),
  ||theta-theta_*||_infinity<=d0=10^(-5),
  b in calB=[7/8-h/4,7/8+h/4].
This box lies strictly inside the prior box. To check the only tight
weight margin, at theta_* one has p=(1/16)/(b-1/2); moving b by h/4
changes v by less than .0012, and the four radius-d0 changes add less
than .0001. All other margins are larger. The prior density in this chart
is a fixed positive constant times exp(A)/(b-z), bounded above and below.
Restriction to this box is a submeasure of the SAME pi; a different prior
is not selected after seeing the seed or transcript.

The exact early coordinate Y=(1-F(sigma))/sigma obeys
  ||Y-mu||_(C^1)<=C sigma
uniformly for 0<sigma<=s0, including sigma tending to zero. This follows
directly by integrating x integral_0^1 exp(-sigma u x)du against the law.
Thus for EVERY fixed legal four-age list the exact offline output map
  H_t(theta,b)=(Y,L0,A0,Z)=theta+E_t(theta,b)
satisfies on the entire box
  ||E_t||_(C^1)<=C(s0+1/S0)=:delta.                            (5.2)
The output map and its inverse use ALL four original answers.

Choose s0 small and S0 large so this error is small compared to the fixed
box margins and ||D_theta E_t||<1/4. For every y in the fixed inner output
box ||y-theta_*||_infinity<=d0/2 and every b in calB, solve
  theta=y-E_t(theta,b).
The contraction mapping theorem on a small closed ball about y gives a
solution. It is unique throughout the full theta box, since the map's
theta Lipschitz constant is less than one. The complete fixed-answer
fibre in this restricted box is therefore the graph theta=theta_t,y(b),
for every b in calB, and
  |theta_t,y(b)-y|+|partial_b theta_t,y(b)| <= C delta.            (5.3)
Its theta Jacobian determinant is bounded above and below by fixed positive
constants. An actual input in the further inner theta box of radius d0/4
has H_t output in this inner y box for EVERY legal age list. This input
set has fixed positive prior mass, independent of policy and seed.

6. Why arbitrary measurable causal feedback preserves these fibres

Here we spell out the inherited [III] 104/108 disintegration mechanism to
specify what is conditioned on. Fix the entire private seed. At any smooth
law and any list of k<=4 distinct positive ages, the k raw observation
gradients have full row rank on the mass-one three-node law manifold.
To see this, adjoin the mass row in independent unnormalized weights and
node coordinates. A row relation would give a nonzero function in the
span of 1 and k distinct exponentials having a double zero at all three
nodes: value zero from weight derivatives and derivative zero from the
node derivatives, as all weights are positive. Such an exponential
polynomial has at most k<=4 zeros with multiplicity, by divide/differentiate
and Rolle induction, whereas here it would have six. Restricting back to
mass one removes precisely the mass row, proving the assertion.

Disintegrate the restricted prior successively by coarea. On a fibre of
the earlier answers the next age is a fixed numerical parameter, even
when the policy is merely measurable. Its new observation is a smooth
submersion on that previous fibre. Gram-Schmidt of the successive rows
shows that the product of the tangential Jacobians is the normal Jacobian
of the full raw-answer map with that full list held fixed. The intermediate
conditioning normalizers depend only on that past and hence are constant
on the final transcript. On a graph theta=theta_tau(b), the graph surface
factor cancels the same factor in coarea. Thus for almost every full
transcript tau the conditional b density is proportional to
  rho(theta_tau(b),b) / |det D_theta Q_t(theta_tau(b),b)|,          (6.1)
where Q_t is the four-raw-answer map at the full transcript's fixed list.
This is an almost-everywhere conditional-measure assertion, not pointwise
conditioning on a null transcript. Measurable kernels follow by a countable
parameterized submersion atlas with the times as additional parameters,
ordinary Borel integration in each chart, and a disjoint Borel refinement.
This construction never differentiates the policy.

For inner-output transcripts, the inverse (5.3) is the COMPLETE restricted
prior fibre, since H_t is an invertible output transform and its theta
solution is unique on the full box. Every point on that graph has the same
chronological transcript: induct on the policy's queries, using the same
seed and already matched raw answers to get the same next age. This covers
lower numerical ages requested after higher ones as well as any interleaving
of the early read. Offline use of sorted ages does not condition away any
causal branch indicator.

Replace Q_t by H_t in (6.1). The determinant of the fixed-age output
transformation is constant on the full fibre, because both times and all
raw answers there are fixed. It cancels from density ratios, even if very
large or very small. The density rho and |det D_theta H_t| are bounded
above and below by positive constants. Hence the normalized conditional
density on the ENTIRE calB satisfies
  c_b <= f_tau(b) <= C_b,                                       (6.2)
uniformly in the legal ages, policy, and seed. The set of full transcripts
for which this holds has probability bounded below uniformly: it contains
all transcripts produced by inputs in the fixed further inner theta box,
by (5.2). Restricting pi to the chart box costs only its fixed positive mass.

7. Target separation at the epsilon^3 scale

The rest is the section 109 Class B argument, included to retain its
quantifiers and its crucial residual-relative error control. Write
  f_epsilon(x)=1/(a+epsilon x),
  h_sigma(x)=1/a+[epsilon/(a^2 sigma)](exp(-sigma x)-1).
This h is in span(1,exp(-sigma x)) and matches f,f' at zero. Its integral
is fixed on a full exact fibre because the early raw answer is fixed.
For A_op=partial_x(partial_x+sigma), exactly
  A_op f=(p0+p1 x)/(a+epsilon x)^3,
  p0=2epsilon^2-a sigma epsilon, p1=-sigma epsilon^2,
  N=max(|p0|,|p1|)>0.
Evaluating this polynomial at -a/epsilon yields
  2epsilon^2<=N(1+a/epsilon),
  N>=2epsilon^3/(a+epsilon)>=c_a epsilon^3.                     (7.1)
This is an identity of a polynomial, not an input outside the physical
interval. It is valid uniformly even near cancellation of p0.

Define J_s g(x)=integral_0^x exp(-s(x-u))g(u)du. The zero initial jets give
  f-h_sigma=J_0 J_sigma A_op f
           =a^(-3)[p0 x^2/2+p1 x^3/6]
             +O((sigma+epsilon)N) in C[0,1].                    (7.2)
Indeed ||J_s||<=1, ||J_sigma-J_0||<=C sigma, and replacing the denominator
by a^(-3) costs C epsilon N. No estimate on h_sigma's potentially large
individual coefficients is used.

In the ideal B chart with theta fixed, put
  K0=mu-exp(A)l-(1-exp(A))z >0.
Its central value is 1/16, so it has a fixed positive lower bound. Formula
(5.1) gives exactly
  M2=w l^2+W0 z^2+K0(b+z),
  M3=w l^3+W0 z^3+K0(b^2+bz+z^2).
Thus M2 is affine in b with slope K0, and M3 is quadratic with leading
coefficient K0. For y in the compact inner output box set
  P_(y,p)(b)=a^(-3)[p0 M2(y,b)/2+p1 M3(y,b)/6].
If p1!=0 it is a nonconstant quadratic. If p1=0 and N>0, it is a nonconstant
affine polynomial. Compactness in y and in the coefficient vectors with
max(|p0|,|p1|)=1, and continuity of L1 distance from constants, imply
  inf_c integral_calB |P_(y,p)(b)-c| db >= c_* N, c_*>0.           (7.3)
The distance is positive at every normalized coefficient vector since its
polynomial is nonconstant; compactness makes the bound uniform.

Fix a full inner-output transcript tau. Its sigma and answers are fixed.
Along its exact graph (5.3), the moments differ from their ideal y values
by at most C delta. Combining this with (7.2) gives
  R_epsilon(nu_tau(b))-integral h_sigma dnu_tau(b)
      =P_(y,p)(b)+e_target(b),
  sup_b |e_target(b)| <= C(delta+s0+epsilon)N.                    (7.4)
Every error is relative to N. Choose s0 sufficiently small, then S0
sufficiently large, and then epsilon0 sufficiently small so the L1 error
in (7.4) is at most c_*N/2. These choices also ensure all chart inversions
and positivity assumptions above. They are independent of the policy,
late ages, their gaps, epsilon, and private seed.

Both the estimator and integral h_sigma dnu are constant on the full
transcript fibre. Equations (6.2)-(7.4) therefore give conditional expected
loss at least c N>=c'epsilon^3 for EVERY estimate. Integrate over the
uniformly positive-probability inner-output event under the chart submeasure.
All omitted risk is nonnegative. This proves (2.1) under the single pi,
for every fixed seed. Tonelli then averages over ANY independent seed law,
and supremum over a physical input chosen before that seed is at least the
prior average. No adversary sees the seed or the selected age list.

8. Upper bound, repeated queries, early stops, and late lower functions

For the upper bound query sigma=2epsilon/a and use
  Rhat=[1+F(2epsilon/a)]/(2a).
Expansion through degree two matches the constant, M1 and M2 terms of
R_epsilon. Taylor remainders on [0,1] give uniform O(epsilon^3) error on
ALL laws on at most three nodes there (indeed on every probability law
there). For epsilon sufficiently small, sigma<=s0. Ask any three distinct
finite late ages above max(S0,L(epsilon)) if they are mandatory. Their
exact replies remain in the transcript; this particular estimator ignores
them. The lower bound allowed the estimator to use all of them.

For at-most counts, simulate a repeated request from its stored exact
answer, spend an unused distinct actual query in that same band, and omit
the extra answer only from the old policy simulation. After its stopping
time, pad to exactly one small and three distinct late reads. Fixed
countable dense lists in each legal band supply measurable unused choices;
when needed choose the late list above max(S0,L(epsilon)). This makes a
more informative experiment respecting both quotas. Lower bounds for it
imply those for the original policy with unchanged original estimate.
The upper strategy respects the at-most quotas as well. This proves all
theorem variants and the claimed minimax order.

9. Precise outcome and verification boundary

Newly settled original condition: the one-small/three-late common-prior
Theta(epsilon^3) result now quantifies over ALL finite triples r<T<U
above S0, with no middle or other relative gap. For example it includes
  (sigma,L,L+1,L^4),
  (sigma,L,L+exp(-L^2),L+2exp(-L^2)),
and (sigma,L,L^2,L^3) for large L, including arbitrary epsilon-dependent L.
The first two are not in section 109 Class B for any fixed positive eta.
All extremely late exact contributions and measurable causal feedback are
preserved. The unchanged pre-seed prior is explicitly (107.1).

The full four-late arbitrary-age minimax question remains open in this
artifact; no conclusion is drawn about it from a technical obstruction.
This is a proposed ordinary proof with a separate numerical consistency
replay, not an independent review, external priority claim, Lean/kernel
verification, official acceptance, or publication.
```

$\square$

## 112. Attribution and verified scope for the late-triple extension

The common prior and physical realization are those of §§99 and 107. The causal coarea and residual-relative target arguments continue §§104, 108 and 109. The new step is a normalized logarithmic divided difference with a uniform first-derivative estimate, including almost confluent times. References and attribution for the classical Chebyshev, Hermite–Genocchi and Radau ingredients are in the proof. The input proof SHA-256 is `7b968bf2b4f66a589463539a44b3d885edb8c6bf02878f9e038e5b4c69e740f8` and its independent mathematical audit SHA-256 is `d134a623bde9a4c1f6c7b4e2c3c760d0e3014751611082070b826501d5ee5b68`. Four arbitrary late reads and reads in the intermediate normalized-age band are separate questions.

## 追加锚（本行以下为增补区）

## 113. Four exact late reads at arbitrary finite ages

**theorem 113.1 (four exact late reads at arbitrary finite ages).** Use the $q=3$ positive-network realization and losses of §99, with the single prior (107.1). For sufficiently small $\epsilon>0$ within the physical positivity cutoff, every measurable causal policy making at most four reads at arbitrary finite normalized ages at least $S_0$ has prior expected absolute DC error at least $c\epsilon$ for every fixed private seed. The minimax error is $\Theta(\epsilon)$ with constants uniform over gaps, ratios and every prescribed finite lower function of $\epsilon$ for the ages. Exact centered matrix and fixed nonzero balanced-current losses have the same order.

Proof. The proof replaces the Class A separation condition of §109 using the ratio of overlapping logarithmic-curvature divided differences, with a uniform estimate for the derivative of the ratio. The physical reduction and coarea arguments retain the attribution of §§99, 104, 107 and 111.

```text
FOUR ARBITRARY EXACT LATE HEAT READS FOR q=3

Source: Theory exact pin 68de81b4275c9cbc3232c24d5fa666ec93ff3500,
ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_III,
Sections 104, 107–109, and physical realization of Continuation II
Section 87. The accompanying heat/proof.txt establishes uniform coordinates
with one small and three arbitrary late ages. This argument removes the
relative gap requirement from the four-late experiment (109 Class A).

Theorem. In the original q=3 strictly positive network realization with
fixed masses and ports, use the fixed pre-seed prior (107.1) of the cited
Theory. There are S0, c, C, epsilon0 > 0 such that for every
0 < epsilon < epsilon0, every fixed private seed and every measurable
causal policy making at most four exact late observations, each at an
arbitrary finite normalized age at least S0, the prior averaged absolute
error in the DC resolvent scalar is at least c epsilon. The minimax
error is Theta(epsilon). The lower bound holds even when all observations
are required above an arbitrarily prescribed finite epsilon-dependent
floor, with the same constants. The exact physical matrix and fixed
nonzero balanced-current loss versions follow by the same norming
functional and quadratic form as in the cited realization. There is
no relative gap condition, upper-age bound or rounding of exact data.

1. Curvature representation and the two tilted distributions.

Write the normalized law as w delta_l + v delta_z + p delta_b on the
fixed interior prior box, with l<z<b, w,v,p>0 and w+v+p=1. Put
D=z-l, A=log w, B0=log(v/w), L(t)=log F(t), and
F(t)=w exp(-lt)+v exp(-zt)+p exp(-bt). The exact tilted variance gives

 L''(t)=exp(B0) D^2 exp(-Dt) [1+e(t)],

where for r large the absolute values of e, its first law derivatives,
its time derivative and the mixed time/law derivatives, on t>=r, are
bounded by eta_r=C exp(-c r). This is immediate from (4.4) in the
companion proof. All positive gaps and weights are bounded away from
zero on the box. The same estimates hold in any fixed smooth chart.

Sort four distinct late ages r<s<T<U. Denote by k1,k2 the probability
densities of the uniform simplex combinations of the triples (r,s,T)
and (s,T,U). For generic triple x<y<z the density is triangular, equal
to 2(t-x)/[(y-x)(z-x)] on [x,y] and 2(z-t)/[(z-y)(z-x)] on [y,z].
Indeed on each exterior interval its sublevel or superlevel set in the
simplex is a triangle whose relative area follows by the two linear
edge fractions, and differentiation gives the density. In their
overlap (s,T), k1 is proportional to T-t and k2 to t-s. Therefore

 W(x,y)=k1(x) k2(y)-k1(y) k2(x)>=0 for x<y.

This includes the parts outside the overlap by their ordered supports.
For any common strictly positive multiplier f, normalize the two
densities f k_i, and write E_(i,f) for their expectations. Their
difference on a function g is exactly

 E_(2,f) g-E_(1,f) g =
  integral_(x<y) [g(y)-g(x)] f(x) f(y) W(x,y) dx dy /
  [(integral f k1)(integral f k2)].                            (1)

In particular the second distribution stochastically dominates the
first, with a strictly positive difference of means. For any Lipschitz
g the absolute difference is bounded by Lip(g) times the difference
of means. If f is multiplied by 1+e with |e|<=eta<1/2, the two mean
differences have ratio 1+O(eta) by the nonnegative formula (1), uniformly
over all four ages.

2. Uniform logarithmic derivative of the mean difference.

For D in a fixed positive compact interval containing all D and their
sufficiently small perturbations define Z_i(D)=integral exp(-Dt) k_i(t)dt,
mu_i(D)=E_(i,exp(-D .)) t, d(D)=mu_2(D)-mu_1(D)>0. Then

 |partial_D log d(D)|<=C                                      (2)

uniformly in r<s<T<U. First, for a triangular distribution tilted by
exp(-Dt), the mean and variance of its time relative to its smallest
knot are bounded uniformly. In simplex coordinates the time offset
u(alpha,beta) is nonnegative linear. The divergence theorem applied
to (alpha,beta) u^j exp(-D u) on the simplex, with nonnegative outward
flux, gives D E[u^(j+1)] <= (2+j) E[u^j] for j=0,1. This also bounds
the ratio E[u^2]/E[u] when E[u]>0. Since d'(D) is a difference of two
signed variances, |d'|<=C. If s-r is larger than twice the first mean
offset bound plus one, then d(D)>=(s-r)/2 and (2) follows.

For the remaining case let A1=s-r be bounded, B1=T-s, C1=U-T.
Let E_* be expectation on x<y with nonnegative density proportional
to (y-x) exp(-D(x+y)) W(x,y). Differentiating (1) with g(t)=t gives
partial_D log d = mu_1+mu_2-E_*(x+y). We prove E_*[x+y-2s] is
bounded in absolute value. The negative part is bounded by A1.
For the positive part consider the following three pieces.

(I) x<s and y>=s. Here W=k1(x)k2(y). Conditional on x, the weighting
of the shifted y distribution is A1-(x-r)+(y-s), a sum of a
nonnegative constant and y-s. Its mean offset is bounded by the
larger of E[y-s] and E[(y-s)^2]/E[y-s] under the original tilted k2.
The simplex estimate above is uniform, and x-s<=0.

(II) s<x<y<T. Put u=x-s, v'=y-s. Then W is a positive constant
times B1(v'-u), since k1(t)=a1(T-t), k2(t)=a2(t-s) on this overlap.
The density is proportional to (v'-u)^2 exp(-D(u+v')).
The divergence theorem on 0<u<v'<B1 with radial vector (u,v')
bounds its mean u+v' by 4/D. The vector field is tangent to the
two radial faces, and the remaining flux is nonnegative.

(III) s<x<T<y. Put u=x-s, v'=y-T. Here W=k1(x)k2(y),
k1(x)=a1(B1-u) and k2(y)=a2 B1 (1-v'/C1). Conditional on u, the
density in v' is proportional to (1-v'/C1)(B1-u+v') exp(-D v')
on [0,C1]. The first decreasing cutoff, extended by zero, can
only decrease means under the exponential and the shape-two
gamma distributions. Their mixture has mean at most 2/D.
If B1<=1, the claim on this piece follows from u<=B1. If B1>=1,
its total first offset moment is at most a constant times
a1 a2 exp(-2Ds) B1^2(1+B1)^2 exp(-D B1). To see this, bound
B1-u by B1, 1-v'/C1 by one, B1-u+v' by B1+v' and the offset
u+B1+v' by 2B1+v'. Integrate the exponentials in u,v' over
[0,infinity). The total mass of (II) is at least a constant times
a1 a2 exp(-2Ds) B1, by integrating on 0<u<1/4, 1/2<v'<3/4.
Thus the contribution of (III) divided by the entire mass is
uniform because D is bounded below.

These pieces exhaust the support up to null sets, and each bound
is independent of the time gaps. Also mu_1+mu_2-2s is bounded in the
present case, by the first bound and A1 bounded. This proves (2).

3. An exact inverse coordinate for the middle rate.

From the exact raw values form the positive curvatures
C_i=2 L[triple i], where brackets are second divided differences.
Hermite–Genocchi gives C_i=integral k_i(t) L''(t) dt. Set
R=log(C2/C1), R0(D')=log[Z_2(D')/Z_1(D')]. Its D' derivative is -d(D'),
so it is strictly decreasing for all D'>0. Define Dhat as the unique
solution R0(Dhat)=R. On the prior box it exists at sufficiently large r.
Indeed the ratio L''(t)/exp(-(D+delta)t) is increasing and the
ratio with exp(-(D-delta)t) is decreasing for
delta=sup_(t>=r)|partial_t log(1+e(t))|. Apply stochastic dominance
from (1) to these ratios to obtain
R0(D+delta)<=R<=R0(D-delta). Thus |Dhat-D|<=C eta_r.

For each smooth law parameter j, write hat E_i for the normalization
by exp(-Dt)(1+e(t)), and hat d for the resulting difference of means.
An exact derivative of the ratio is

 partial_j R = -(partial_j D) hat d +
            (hat E_2-hat E_1) [partial_j e/(1+e)].

The time Lipschitz constant of the function in brackets is O(eta_r).
Formula (1) therefore bounds the last term by C eta_r hat d, while
hat d/d(D)=1+O(eta_r) by the same formula. Estimate (2) and the already
established |Dhat-D| bound give d(Dhat)/d(D)=1+O(eta_r). Differentiate
the exact implicit equation, whose derivative never vanishes, to get

 ||Dhat-D||_(C^1) <= C eta_r.                                 (3)

The rate law is kept relative to its mean-difference derivative,
so nearly coalescing queries do not introduce inverse-gap constants.

4. Exact coordinate for amplitude and the full inverse.

Set lhat=[L(T)-L(U)]/(U-T), Ahat=L(T)+T lhat, zhat=lhat+Dhat,
and Bhat=log C1-log Z_1(Dhat)-2 log Dhat. The first two coordinates
are exponentially close to l,A in C^1 by the secant estimates in
the companion proof. From the variance identity,

 Bhat-B0=2(log D-log Dhat)+log Z_1(D)-log Z_1(Dhat)
         + log(1+E_(1,exp(-D .)) e).

The last logarithm is O(eta_r) in C^1 by differentiating the tilted
mean. Its covariance with t equals the covariance with t-r and hence
has absolute value <=2 eta_r E(t-r)<=C eta_r. The first logarithmic
difference is O(eta_r) in C^1. For the Z_1 term, partial_D log Z_1
is -mu_1=-r+O(1), and its second derivative is the uniformly
bounded variance. Thus the term has C^1 norm O((1+r) eta_r), which
is exponentially small, with a possibly smaller positive exponent.
We have proved uniformly in all four ages

 ||(lhat,Ahat,zhat,Bhat)-(l,A,z,B0)||_(C^1) <= C exp(-c' r).    (4)

This is an exact transformation of the four raw readings on its image.
Given the four estimated coordinates, obtain Dhat=zhat-lhat,
C1=exp(Bhat) Dhat^2 Z_1(Dhat), C2=C1 Z_2(Dhat)/Z_1(Dhat).
Recover L(T),L(U) from the secant data, then L(s) from C2 and
L(r) from C1 by solving the second divided differences. Explicitly,
L(s)=L(T)+(T-s)[lhat+(U-s) C2/2], and
L(r)=L(s)+(s-r)[(L(s)-L(T))/(T-s)+(T-r) C1/2].
All steps are smooth and invertible locally, with no quantitative
lower bound on the raw output Jacobian required. The exact Jacobian
factor of this transformation cancels on fixed-raw-answer fibres.

5. Causal prior bound and target variation.

Use theta=(l,A,z,B0), with b free. Then w=exp A, v=exp(A+B0),
p=1-w-v. The original uniform box prior on (l,z,b,w,v) has positive
smooth density in the new chart, bounded above and below on a
fixed small product theta-box and b-interval centered at the
prior's interior central point. In that box p has a fixed positive
lower bound. Its restricted mass is a positive fixed part of the
same pre-seed prior. Equation (4) makes the four-output coordinate
map theta+E(theta,b), with uniform C^1 error tending to zero as
S0 increases. For every fixed list and every y in the half-radius
output box it has the complete fibre theta=theta_y(b) over the
whole b-interval, by contraction. Its theta Jacobian determinant
is bounded above and below, ||theta_y-y||=O(exp(-c' S0)), and
||partial_b theta_y||=O(exp(-c' S0)). Inputs in the quarter-radius
theta-box reach the inner output box for every legal list.

At a fixed seed use sequential coarea for the exact causal queries,
as in Theory Sections 104,108 and companion proof Section 6. Mass and
any k<=4 distinct exponential readings are submersive on the
interior three-node chart by the exponential-polynomial double-zero
argument. Earlier answers fix the next age even for a merely
measurable policy. The product of successive coarea Jacobians is
the fixed-list normal Jacobian by Gram–Schmidt. Every point on the
exact graph yields the same chronological transcript, inductively
from its raw answers. On that graph the determined output
transformation Jacobian depends only on the fixed raw answers
and ages. It cancels in the normalized conditional density of b,
which is bounded above and below on the whole b-interval.
The set of such transcripts has fixed positive probability from
the quarter-radius set. This establishes the conditional-density
statement almost everywhere, for each fixed seed. The prior
itself is independent of the policy, seed and epsilon.

The first moment mu=w l+v z+p b has derivative p at fixed theta.
On the exact graph, the first derivatives of mu on the compact
box and the small derivative of theta_y show d mu/db >= p_min/2
for S0 sufficiently large. The exact target
R_epsilon=integral (a+epsilon x)^(-1) dnu(x) has the expansion
1/a-epsilon mu/a^2+O(epsilon^2) in C^1 on the compact chart.
Along the exact graph its derivative in b has absolute value
at least c epsilon and fixed sign at sufficiently small epsilon.
The conditional density bounds then imply error at least
c' epsilon for any constant-on-transcript report. For example,
compare the first and last quarters of the fixed b interval,
using their fixed positive masses and target gap c'' epsilon.
Average over the inner-output transcripts and restricted prior.
The original physical matrix and dissipation transfers are the
same as in the companion theorem's Section 2.

Repeated readings are replayed from their previous exact values
and add no information. A policy with repeats or early stopping
can be simulated and padded by distinct ages from a fixed
countable list of legal late times. The lower bound for exactly
four distinct reads therefore applies to at-most policies.
The constant report 1/a gives upper error C epsilon on all
probability laws on [0,1]. Every lower-bound step used uniform
constants for all r>=S0, so a higher prescribed finite lower
floor for the ages preserves the result.

Scope: arbitrary four late ages in the same q=3 model. The full
four arbitrary mixed early/intermediate/late question still
requires a common treatment across its time windows. This draft
requires independent checking before theory publication.
```

$\square$

## 114. Source and scope of the append

The proof replaces the Class A separation condition of §109 using the ratio of overlapping logarithmic-curvature divided differences, with a uniform estimate for the derivative of the ratio. The physical reduction and coarea arguments retain the attribution of §§99, 104, 107 and 111.

The mathematical proof and its independent audit have SHA-256 digests `f126b2c3d8cc7b0ecd136442a54f7c7511f33bb406628183de84800029894299` and `ff538ea7303afa6de656d58c22612acc23baa2d908ad412798f93f2080ea5e2a`. Arbitrary early and intermediate mixed ages remain a separate research target.

## 追加锚（本行以下为增补区）

## 115. One bounded age and three arbitrary late ages

**theorem 115.1 (one bounded age and three arbitrary late ages).** In the same physical $q=3$ network with prior (107.1), fix any finite $M>0$. One bounded normalized age in $(0,M]$ and three arbitrary finite late ages above a sufficiently large fixed $S>M$ give minimax order $\Theta(\epsilon^3)$. If the bounded age is required in $[\sigma_-,M]$ for a fixed $\sigma_->0$, the order is $\Theta(\epsilon)$. Both lower bounds use the same pre-seed prior for every fixed seed and arbitrary measurable causal order. The exact matrix and balanced-current target versions, repeat and stop variants, and any finite additional floor for the late ages remain valid.

Proof. The proof uses §111 for gap-free late triples. The exact fixed-positive-age constraint gives a strictly monotone first moment along the remaining physical fibre.

```text
ONE BOUNDED EXACT AGE AND THREE ARBITRARY LATE AGES

Use the physical q=3 network, target R_epsilon, and explicit pre-seed prior
(107.1) of Theory ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_III
at 68de81b4275c9cbc3232c24d5fa666ec93ff3500. Use the gap-free three-late
coordinates of heat/proof.txt, with ordinary fixed-time C^1 convergence
to (l,A,z), A=log w, on the original positive-law prior box.

Claim. Fix any finite M>0. For a sufficiently large late floor S>M,
one bounded normalized age sigma in (0,M] and three distinct finite
ages in [S,infinity) have minimax order Theta(epsilon^3) for the DC
target, with arbitrary measurable causal order and a common-prior
lower bound for every fixed private seed. If the bounded age is
required in [sigma_-,M], for any fixed 0<sigma_-<=M, the minimax
order is instead Theta(epsilon). The constants can depend on M,
sigma_-, and the fixed physical parameters. Late ages may exceed
any prescribed finite lower function of epsilon. These results allow
repeats and stops in the relevant at-most band quotas, and transfer
to the physical centered matrix and balanced-current target.

Proof. The small-age part is the common-prior Theta(epsilon^3) result
of heat/proof.txt with cutoff s0. We give the positive-compact
bounded-age part, then prove the adaptive switch. For any sigma in
a compact [sigma_-,M] with sigma_->0, keep b as the free node and
set ideal coordinates theta_sigma=(l,A,z,F(sigma)). In these
coordinates w=exp A, p=1-w-v, and

 v = [F(sigma)-w exp(-sigma l)-(1-w) exp(-sigma b)] /
     [exp(-sigma z)-exp(-sigma b)].

The denominator is uniformly positive on the input box and compact
age interval. The Jacobian in the weight v is this same denominator,
so the common prior has densities bounded above and below on uniform
product boxes in the charts. Use the same central physical law as
(107.1). The theta_sigma centers vary continuously with sigma.
Choose one b interval and a uniformly small theta_sigma radius so
that every such product box stays in the original prior interior
with all weights positive. All inverse chart derivatives are uniformly
bounded by the displayed formula and compactness.

At fixed sigma and distinct late list the exact four-observation
coordinate map consists of the three exact transformed late values
and the raw F(sigma). It is theta_sigma plus an error of uniform C^1
norm O(1/r), with r the smallest late age, by heat/proof.txt Section 4.
The exact fibre in each product box is a graph theta_sigma(b) on the
entire b interval for every inner transcript. The exact map's theta derivative
matrix has determinant bounded above and below and the derivative of
theta_sigma(b) is O(1/r). These follow by contraction as in Sections
5–6 of that proof. A fixed open neighborhood W of the central law
lies in all the quarter-radius domains by compactness and the uniform
derivative of the forward chart. Thus the inner-transcript condition
holds for every allowed age list at every input in W.

At fixed ideal theta_sigma, set d=b-z>0. Differentiation of the
preserved raw value F(sigma), with w,l,z fixed, gives

 dv/db = p sigma/(exp(sigma d)-1),
 dM_1/db = p[1-sigma d/(exp(sigma d)-1)],

where M_1=w l+v z+p b. The bracket is strictly positive, uniformly
over the compact sigma interval and the fixed chart boxes. Here all
solutions stay inside the physical prior box. On the exact graph,
the variation of the other chart coordinates contributes O(1/r) to this
derivative by the bounded chart derivatives and the graph estimate.
Choose S sufficiently large that dM_1/db is bounded below by a
positive constant. The uniform expansion R_epsilon=1/a-epsilon
M_1/a^2+O(epsilon^2) in C^1 shows strictly monotone variation at
speed at least c epsilon in the exact fibre.

At a fixed seed, chronological coarea applies to all four exact raw
reads at their final transcript list. All prefixes are submersive
on the positive-law manifold by the double-zero argument, and all
points on one fixed-list fibre give the same transcript by induction.
The query age sigma is determined by the transcript. The invertible
fixed-list output normalization carries a fibre-constant Jacobian
factor. Hence on the graph in its restricted prior box the conditional
density of b is bounded above and below as before. Two separated
subintervals then yield conditional absolute error at least c epsilon.
The event is supplied by the fixed positive prior mass of W, not by
a choice of a law informed by the private seed. The constant estimator
1/a gives the matching upper order.

For an unrestricted bounded read with sigma in (0,M], if M<=s0
the small-age result suffices. Otherwise distinguish the transcript
events sigma<=s0 and sigma>s0. For the latter use compact interval
[s0,M] as above with S large enough for both regimes. Restrict the
original prior to the small-age product box in the first event and
to the sigma-dependent product boxes in the second. More explicitly,
use original-prior conditional coarea densities on each transcript.
Their unnormalized restrictions to the designated graph intervals
have bounded density ratios on those intervals. The total contribution
of such an interval is weighted by its fibre mass. This conditional
weighting is valid when the chart changes with sigma, since sigma is
the same along the fixed transcript. Intersect the fixed quarter-radius
neighborhood from the small-age chart with W for the compact-age
charts, producing a positive prior mass neighborhood W0 inside all
applicable domains. At each transcript produced by W0, the designated
graph interval contains every preimage in W0. The integrated graph
interval masses over the two transcript events therefore sum to at
least pi(W0), for every fixed seed. The small-age conditional error
is at least c epsilon^3 and the other is at least c epsilon, each
times its graph interval mass. For epsilon<=1 the sum is at least
c' epsilon^3. For an explicit mixed-policy bound the two separate
weights may be retained. They are joint prior masses of measurable
fibre-interior events, without identifying them with the unrestricted
probability of either age regime.

The upper strategy sigma=2epsilon/a estimates [1+F(sigma)]/(2a) and
achieves O(epsilon^3), uniformly over at-most-three-node laws, for
epsilon small enough that sigma<=M. Simulate repeats from stored
exact values and pad within each permitted band. If the compact
bounded interval is a singleton, its one slot is used at that age.
A fixed countable list of legal late times supplies distinct finite
fillers. The proof's estimates are uniform as the late floor increases.
The physical transfers and positivity range are the same as in the
source theorem. This establishes the stated bounded-plus-late regime.

Scope: the bounded-age cutoff M is arbitrary but fixed. The required
late floor can depend on M. The proof keeps the original exact system
and arbitrary chronological selection. It leaves fully mixed counts of
intermediate ages and the all-positive-age four-query problem unresolved.
```

$\square$

## 116. Source and scope of the append

The proof uses §111 for gap-free late triples. The exact fixed-positive-age constraint gives a strictly monotone first moment along the remaining physical fibre.

The mathematical proof and its independent audit have SHA-256 digests `c5edc4f5113362d659bce686aa862ea4d53f50f48c06df1398791d3a1e7fca74` and `b266b893f9accba750a01d12853662470766f748931efe248ca9d92610748aab`. The late floor depends on the fixed bounded-age cutoff. General mixed-age four-query policies remain open.

## 追加锚（本行以下为增补区）

## 117. One common prior for every two-band query count

**theorem 117.1 (one common prior for every two-band query count).** In the original physical $q=3$ network, there are fixed small and late bands and one prior with an open interior event $W$ of positive mass. Every measurable causal strategy using at most four exact reads in those bands has expected absolute DC error at least $c\sum_{j=0}^4\epsilon^{9-2j}\pi(W\cap\{L=j\})$ at each fixed private seed, where $L$ counts distinct late queries. The fixed-count orders are $\Theta(\epsilon^{9-2j})$, with the full two-band minimax order $\Theta(\epsilon^9)$. The result includes repeats, stopping and arbitrary finite late floors, with the fixed physical loss factors.

Proof. The physical family and prior are those of §§99 and 107. The proof uses the Jacobi charts of §§100–102 and the gap-free late inverses of §§111 and 113.

```text
ALL FIVE TWO-BAND AGE COUNTS WITH ONE PHYSICAL PRIOR FOR q=3

Use the exact positive-network q=3 family, rescaled target R_epsilon,
and physical losses of Theory III §99. The original common prior is
the uniform ordered-node and independent-weight box (107.1).
Immutable source anchor: Theory 447b7fb7794c1998a9d5bae7332890e5719159de,
which contains the gap-free arbitrary late triple and quadruple proofs
(Theory #1323 and #1326). Early moments, Jacobi coordinates, and the
residual argument are from §§100–102 at that revision.

Theorem. There exist 0<S<T, c,C>0, epsilon0>0 and a fixed open
interior prior neighborhood W of positive mass such that the following
holds. A policy may make at most four exact queries of finite positive
normalized ages, each in (0,S] or [T,infinity), with arbitrary
jointly measurable causal order, repetitions and stopping. Simulate
repeats from their stored replies without making a new query.
After stopping, pad to four distinct ages with unused small reads.
Any finite prescribed floor applies to each actual late query.
Let L be the number of
distinct late queries in the original transcript, which is the late
count of the padded distinct list. For every fixed private seed,

  E_pi |Rhat-R_epsilon|
     >= c sum_(j=0)^4 pi{nu in W and L=j} epsilon^(9-2j).        (1)

The expectation uses the original same prior, fixed before the seed,
policy and epsilon. In particular the minimax rate for the unrestricted
two-band count is Theta(epsilon^9). In each fixed-count class, the
rate is Theta(epsilon^(9-2j)) when j late and 4-j small distinct
queries are mandatory. The same result and the same constants hold
when all late ages must exceed any prescribed finite lower function
of epsilon. For the at-most version of a fixed-count class, repeats
and stops may be padded within the separate quotas, followed by the
same fixed-count lower bound. All assertions are inside the physical
positivity range and have the usual fixed physical matrix and
balanced-current factors.

Proof. Let nu_* be the central ordered three-node law of (107.1).
All five ideal product charts below can be centered at this same
law, with their own free-coordinate intervals. Use a fixed sufficiently
small product box in each chart, contained in the prior interior,
and take W to be an open neighborhood of nu_* contained in all the
quarter-radius product domains. The prior density in each chart
is bounded above and below by positive constants. In particular,
there is no need to use the explicit particular central law in §100.

For j<=2 use (100.1). The proof of the three charts and moment
identities there is local about any strictly interior simple
three-node law with positive weights. An irreducible Jacobi matrix
with positive off-diagonals is recovered by Gram–Schmidt from that
law. At j=1 its Christoffel upper law has positive normalized
weights and distinct nodes for every such starting law. At j=2
the ordinary normalized upper law does also. Triangular moment
Jacobian and positive last-diagonal coefficients follow verbatim
from the walk argument of §100. This verifies that exactly these
charts and estimates apply at nu_*, including its w=1/2.

For j=3 the ideal coordinates are M_1,l,A,z and the last free
node b, as in §111. At fixed ideal coordinates, M_2 is affine
and M_3 quadratic in b with positive leading coefficient
M_1-w l-(1-w)z. For j=4 the ideal coordinates are l,A,z,log(v/w)
and the last free node b, as in §113. At fixed ideal coordinates,
M_1 is affine in b with positive coefficient p=1-w-v.

For each final fixed list, the exact observation transformation is
the small-age divided differences and late coordinates from §101
when j<=2, and the transformations of §§111, 113 for j=3,4.
All are exactly invertible on the range, with smooth nonsingular
raw-answer Jacobians. Their transformed map differs from its
four ideal coordinates by a uniform small C^1 term as S becomes
small and T large, with constants independent of all gaps and ratios.
The domains and chart radii are fixed first. Each exact map is
therefore invertible in those four coordinates for every value
of its free coordinate, over a common inner output domain in the
given chart. This follows by the fixed-point contraction applied to
identity plus an error with derivative norm less than 1/4, used in
§111. The solution on the whole free-coordinate interval is unique
inside the corresponding full box and has uniformly bounded
Jacobian ratios. Every law in W produces an inner output for every
legal fixed list of its type.

Fix the entire private seed. Readings can be reordered offline to
form these coordinates. Sequential coarea works for the chronological
raw answers, since every list of at most four distinct ages has
independent derivative rows on the three-node manifold by the
double-zero argument in §104. The next age on every earlier
answer-fibre is a fixed numerical parameter, even for a merely
measurable policy. Every point on a final fixed-list fibre with
those exact raw answers has the recorded chronological transcript,
by induction. The final normalized conditional density in the
chosen chart, restricted to its full graph interval, is bounded
above and below relative to Lebesgue there. In detail, the product
of tangential coarea factors is the fixed-list normal Jacobian,
the graph surface factor cancels, and the only remaining factor
after replacing raw observations with the transformed observations
is constant in the free coordinate. This is a statement about
almost-everywhere conditional distributions. It applies to one
fixed prior on the full box, so the graph interval's normalized
density is subsequently weighted by its true conditional mass.

For j<=2 subtract from f_epsilon(x)=(a+epsilon x)^(-1) the preserved
combination of its k=4-j small exponentials and 1 matching its
first k+1 jets at zero. Equation (102.3) gives the residual as a
linear combination of x^(k+1),...,x^(2k+1) with maximum coefficient
scale N>=c epsilon^(2k+1), and an error of order (S+epsilon)N.
On each ideal chart the integrated polynomial residual is
nonconstant in the free Jacobi coordinate: the highest-index
nonzero moment has uniquely highest degree and positive leading
coefficient. Compactness of the normalized coefficient sphere
gives uniform distance to constants at least cN. The exact chart's
uniform error costs a small multiple of N, as in §102.
Thus conditional loss on the entire graph interval is at least
c epsilon^(9-2j). For j=3 apply the identical residual argument
with k=1 and the M_2/M_3 degrees from §111. For j=4 its k=0
version uses the constant 1/a and the positive slope of M_1
in b from §113, giving conditional loss at least c epsilon.

For each actual transcript of type j with at least one preimage in W,
use its graph interval in chart j. The graph interval contains every
preimage in W, as every one of them belongs to the appropriate
product box and all their raw answers agree. Multiplying the
conditional bound by that interval's mass, then averaging over
all transcripts, gives at least the right side of (1). In terms of
measurable kernels, for any transcript outside the coarea
exceptional set one may use its graph if its transformed output
is inner, and use zero bound otherwise. The inner condition is a
Borel function of the transcript and all inputs in W satisfy it.
The integrated conditional mass of W of any type equals
pi{nu in W and L=j}. This yields (1) with those actual physical
prior masses. The argument neither fixes the query order in advance
nor takes a derivative of the selecting policy.

For epsilon<=1 all coefficients epsilon^(9-2j) are at least epsilon^9,
and the five joint prior masses sum to pi(W). This gives the two-band
lower rate for every seed and hence after averaging the independent
seed. Apply the Radau construction of §102 with k small queries to
give the upper bound for each fixed-count class, or use k=4 to achieve
the best two-band rate for a total budget. The finitely many late
fillers are measurable choices from fixed countable age lists
(shifted by any required floor). In a fixed-count at-most class,
cache repeats and supplement any missing distinct observations
within both bands until both quotas are achieved. This is a more
informative experiment. Physical port readout and dissipation
transfer are exactly those of §99. This proves the theorem.

For example, Bayes error O(epsilon^9) forces the seed-averaged
physical prior masses pi{W and L=1,2,3,4} to be respectively
O(epsilon^2), O(epsilon^4), O(epsilon^6), O(epsilon^8).
The band thresholds are fixed and the intervening positive age
window remains a separate problem. This proof is a new extension
of the preceding two-band switching analysis and is for independent
mathematical review before publication.
```

$\square$

## 118. Source and scope of the append

The physical family and prior are those of §§99 and 107. The proof uses the Jacobi charts of §§100–102 and the gap-free late inverses of §§111 and 113.

The mathematical proof and its independent audit have SHA-256 digests `3a78e80f258051f08bcc8629ea3be04af8ea5e891575d569fdf6ee2211218d7f` and `fb669d58578d6234a0ce9601e64d0c61760c7c9e5733bb6174f291c120fef689`. The original mixed-age problem with arbitrary intermediate windows remains open.

## 追加锚（本行以下为增补区）

## 119. Unrestricted exact causal four-age heat inversion

**theorem 119.1 (unrestricted positive-age minimax order).** In the original positive $q=3$ network and fixed physical prior (107.1), use at most four exact reads at arbitrary finite positive normalized ages. For every fixed private seed and every jointly measurable causal strategy the prior absolute DC error is at least $c\epsilon^9$ for sufficiently small $\epsilon$ in the physical positivity range. The minimax order is $\Theta(\epsilon^9)$. For each $\delta>0$ there is a fixed interior event $W$ of positive prior mass such that the same prior error is at least $c_\delta\sum_{j=0}^4\epsilon^{9-2j}\pi(W\cap\{J=j\})$, with $J$ the number of distinct original ages at least $\delta$. The minimax order is $\Theta(\epsilon)$ when every allowed age is at least $\delta$. Repeated queries, early stopping, and the exact centered matrix and fixed nonzero balanced-current target versions are included.

Proof. The physical readout, prior, and late coordinates come from §§99, 101, 107, 111 and 113. The proof uses a local exact fibre for each limit of the sorted age list. Analytic continuation of the largest node certifies variation along that fibre.

```text
UNRESTRICTED EXACT CAUSAL FOUR-AGE HEAT INVERSION IN THE ORIGINAL q=3 NETWORK

The physical setting, target and prior are exactly Theory III §§99 and
107.1 at immutable 8a6bc2931828defef1987185b4e2f15b878c2f7f, source
docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_III.md.
The finite separated and two-band antecedents are §§101–104, 109 and
111–118. The result uses the exact late-age coordinates of §§101,111,113
and retains their original physical interpretation. The new ingredients
are unrestricted compactification of all sorted ages and a Chebyshev
continuation argument for the moment variation on every limiting fibre.

Theorem. In the original positive q=3 network with known scale
epsilon>0, consider every jointly measurable causal policy using at
most four exact reads at arbitrary positive finite normalized ages,
with private randomness fixed independently of the law. One fixed
physical prior pi, exactly (107.1), gives expected absolute DC error
at least c epsilon^9 at each fixed seed for all sufficiently small
epsilon in the original positivity range. The minimax error is
Theta(epsilon^9). The constants do not impose any upper bound,
separation, ordering of causal choices, or lower cutoff on the ages.

More precisely, fix any delta>0, and let J be the number of distinct
original ages at least delta. There is a fixed prior-interior open
neighborhood W, pi(W)>0, such that for each private seed
  integral |Rhat-R_epsilon| d pi >= c_delta sum_{j=0}^4
                     epsilon^(9-2j) pi(W intersect {J=j}).
Here W and the constants can depend on delta and the original fixed
physical data. In particular the minimax order with all allowed ages
at least delta is Theta(epsilon). Repeat/stop policies and the exact
centered matrix and fixed nonzero balanced-current losses are included.

1. Positive-law coordinates and limiting readouts.

The ordered physical law is nu=w delta_l+v delta_z+p delta_b,
p=1-w-v>0, 0<l<z<b<1. The probabilities and all gaps have positive
lower bounds on the interior prior boxes used below. Let A=log w,
B=log(v/w), and F(t)=integral exp(-tx) dnu(x). The exact physical
observable at normalized age t is equivalent to this raw F(t)
by §99's known rescaling and terms. The scalar target is
R_epsilon=integral (a+epsilon x)^(-1) dnu(x), with fixed a>0.

Take a base sorted age quadruple in the compact space
Q={0<=t_1<=t_2<=t_3<=t_4<=infinity}, with k initial zeros, m
strictly positive finite entries (counting multiplicity), and ell
terminal infinities, k+m+ell=4. We associate a limiting four-output
map on the physical laws. The zero coordinates are moments M_1,...,M_k.
The finite positive coordinates are the consecutive Newton divided
differences in the positive list, applied to F, with the continuous
confluent convention. Taken together with mass, these coordinates
fix integrals of the functions
  1,x,...,x^k, x^i exp(-tx) for each distinct t>0 in the base
quadruple, 0<=i<multiplicity(t). The equality of spans follows by
Newton–Hermite interpolation in the time variable. For each additional
copy of a knot the highest new derivative there has a nonzero
coefficient in the corresponding divided difference. The factors
(-1)^i converting derivatives in time to polynomial times an
exponential are also nonzero.

The late limiting coordinates for ell=0,1,2,3,4 are respectively
(), (l), (l,A), (l,A,z), and (l,A,z,B). At an actual nearby list
of four distinct finite positive ages use
(a) the divided differences with the included free value F(0)=1
as in §101 on the k earliest slots,
(b) the positive-list divided differences on the next m slots,
(c) the exact late transforms of §101 for ell<=2, §111 for ell=3
and §113 for ell=4 on the last ell slots. Reorder late coordinates
to agree with the displayed order. Every part is exactly invertible
on raw answers near its actual image, with a nonsingular Jacobian.
Each part uses disjoint slots. In particular the two late coordinates
of §101 solve two independent secant equations, and the three- and
four-late inverse formulas are explicit in §§111 and 113.

On any fixed small physical box, as an actual sorted distinct list
tends to the base list, its transformed output approaches the limiting
one in C^1 on laws. For early and finite slots this follows from
the simplex divided-difference integral, with its law derivatives
continuous even at coincident times. For the late sets this is the
rank of estimates of §§101,111,113: the errors tend to zero with the
smallest age in the selected late set and are uniform in all gaps
and ratios. The transformed coordinate map never replaces the precise
physical reads by their limiting values.

2. An elementary property of exponential polynomials.

A real space spanned by x^i exp(lambda x) for finitely many distinct
real lambda and 0<=i<multiplicity(lambda) is an extended Chebyshev
space on every real interval. Indeed, divide by exp(lambda_0 x)
and differentiate. This kills the constant term in the chosen
polynomial block, reduces that block by one dimension, and keeps
the other full blocks because lambda-lambda_0 is nonzero. Rolle's
theorem with multiplicity gives induction on the dimension. If the
derivative vanishes identically the original nonzero function is
a single nonvanishing exponential. Thus a nonzero function in
dimension n has at most n-1 zeros with multiplicities. In particular
the n-by-n evaluation matrix at any increasing n real nodes is
nonsingular, and its determinant has constant sign on the connected
set of increasing lists. Columns at any <=n distinct nodes have
full rank (extend the list to n). If a nonzero signed array on n+1
increasing nodes annihilates this space, its signs strictly alternate:
its one-dimensional kernel is the alternating vector of maximal
minors, and all those minors have the same nonzero sign.

3. An analytic fibre extends to arbitrarily large b.

Fix any interior physical law and a base list as in Section 1. Hold
the ideal outputs fixed. Removing any frozen lower atoms gives the
following unknown parts. Mass is included as a constraint in every
row. A fixed left node in the table has variable weight.

 ell   frozen atoms           fixed left   free interior   right  n
  0    none                   none         l,z             b      5
  1    none                   l            z               b      4
  2    w delta_l              none         z               b      3
  3    w delta_l              z            none            b      2
  4    w delta_l + v delta_z  none         none            b      1

For ell=2 or 3 the anchor w is fixed, and for ell=3 z is fixed.
For ell=4 both remaining anchor values fix w,v. For the unknown part
of the law impose n=1+k+m exact constraints of Section 1, after
subtracting the frozen atoms' contributions. The total remaining
mass is positive and fixed. If there are i free interior locations
and f shared fixed-left locations (f=0 or 1), the unknown measure
has r=i+f+1 atoms, and n=r+i=2i+f+1.

For fixed b, the constraint Jacobian in the r weights and i free
interior locations is invertible. A left null relation would be an
exponential polynomial in the n-dimensional space with a value
zero at each unknown atom and a derivative zero at each of the i
interior atoms, as every weight is positive. These are n zeros
with multiplicities, impossible by Section 2. The law obtained by
also letting b vary is analytic locally by the analytic inverse
function theorem. This computation with mass included proves that
the limiting four-output law map plus the original largest-node
coordinate is a local analytic coordinate map in the mass-one law
manifold. To see this directly, hold the anchor coordinate outputs
fixed first and use the displayed nonsingular constraint system for
the other parameters with mass. The anchored lower atoms are recovered
from these anchor outputs as listed in the table.

Here is an elementary continuation proof, which avoids assuming a
global parametrization for generalized quadratures. Fix a reference
value b0 at an interior law and increase the right endpoint b beyond
b0 in the analytic fibre. There is at most one possible solution at
each b among positive measures of the designated form. Indeed two
competing node sets share the right endpoint, and also the fixed left
endpoint if present. The total support has at most 2r-1-f=n nodes,
so equality of their n moments forces equality of the measures.
The branch therefore continues uniquely wherever it stays positive
and its nodes stay distinct.

Compare any solution at b>b0 to the original one. Their difference
annihilates the n constraints, is nonzero because the endpoint b
has positive mass, and has at most 2r-f=n+1 nodes. Hence the support
of the difference has exactly n+1 nodes and their signs alternate,
ending with positive sign at b. When f=1 its sign at the fixed
left endpoint is positive because n is even in that case. After that
possible left endpoint, the signs are old, new, old, new, ending
with b0 and then b. Thus the new interior nodes are strictly
interlaced with the old ones and are below b0. For f=1 the weight at
the shared left node strictly increases from its reference value.

This branch cannot terminate at a finite maximal b*=sup b>b0.
All weights and all earlier nodes are bounded so there is a limit
along a subsequence from below. Earlier nodes cannot coalesce.
Compare with the original reference at b0 to bound the earlier
node of any adjacent pair above by the next interior node of the
reference. Compare with a second fixed branch value b1 in (b0,b*)
to bound the later node below by its strictly larger value at b1.
The last interior node stays below b0<b*. A fixed left node and the
first interior node have a positive gap as well. The common left
weight, when present, stays positive. If any other weight were
zero in the limit, the surviving unknown part would have at most
r-1 nodes. The support of its difference from the original would
have at most (r-1)+r-f=n nodes, and hence matching moments would
force the two measures to coincide. This is impossible since the
original has r positive masses. Thus every weight stays positive
at the limiting law. The nonsingular fixed-endpoint Jacobian there
gives an analytic branch across b*, which is the same branch on
their overlap by uniqueness. This contradicts maximality. For r=1
all these statements hold directly, with the positive remaining mass
at b being constant. The frozen atoms stay fixed throughout. The
continuation here is an analytic argument about the limiting moment
constraints. The lower bound will use only the original prior laws.

We claim liminf_{b->infinity} p(b) b^k>0 for the right-endpoint
mass. If it failed, along a sequence its contributions to all
constraint functions would vanish, since the only polynomial
constraints have degree <=k and the positive-rate exponential
polynomial functions decay. The earlier nodes stay bounded, their
weights have subsequential limits, and any common left weight stays
positive. The limiting measure excluding the right node would have
at most r-1 nodes and the same n specified moments. The same support
rank contradiction applies. Thus the liminf is positive. For any
nonzero polynomial combination P of the monomials x^(k+1),...,
x^(2k+1), the integral of P along the analytic fibre is unbounded
in magnitude as b tends to infinity. Its leading term from the
right node grows at least like b^(degree(P)-k), and the other
node contributions are bounded. By analyticity, the integral of P
is nonconstant on every nondegenerate local interval of b about any
interior physical law. This proves the desired variation for
arbitrary limiting positive finite and confluent ages.

4. Uniform exact local charts by compactness.

Fix the central three-node law nu_* of (107.1). For each base list
choose coordinates (y,b) given by its limiting outputs y from
Section 1 and the largest node b, near nu_*. By Section 3 one can
choose a closed product box around the central point inside the
original prior. Choose it small enough that the local inverse and
its derivatives extend smoothly to an open neighborhood. The prior
density in these coordinates is positive and bounded above and
below. For any y fixed in the box and normalized coefficients
max_i |p_i|=1, Section 3 gives positive distance from constants in
L^1 of the b interval for the function
  b -> sum_{i=0}^k p_i a^(-k-2) i!/(i+k+1)! M_(i+k+1)(y,b).
Distance to constants is continuous in y and those coefficients.
Compactness gives a positive uniform lower bound for that distance.

For actual age lists sufficiently close to the base list, the
exact transformed map is y plus a C^1-small error on this box
with b free, as shown in Section 1. Choose the neighborhood small
enough for the following properties. Every raw transcript whose
transformed value is in a fixed inner y box has an exact graph
y=y(b) over the whole b interval within the full box. Its y
coordinate differs from the recorded inner value by the small
uniform error and its transformed y Jacobian is uniformly
invertible, with determinant bounded above and below. These
properties follow by applying the contraction map y -> recorded
value minus the error term on a closed ball about that value and
using the error's derivative norm less than 1/4 for uniqueness
on the full product box. Every law in a smaller neighborhood of
nu_* produces an inner output for every such nearby actual list.

There is one such open age neighborhood of each base point, and
the sorted age space is compact after adding 0 and infinity.
This gives a finite cover by these patches. Intersect the smaller
law neighborhoods of nu_* for this finite cover to get one fixed
open W in the original prior. All constants needed below are made
uniform by taking the corresponding finite extrema. When the
strengthened assertion for delta is desired, use also a finite
cover of each closed subspace Q_j defined by at least j entries
>=delta, for j=0,...,4. Its base points have k<=4-j zeros. Include
all of these patches in the finite list before choosing W. One
can choose the first available patch in the cover of Q_j on the
event J=j, as a deterministic Borel function of the actual list.
The chosen chart and transformed outputs are then defined on each
recorded transcript. This does not condition on unobserved data.

5. Residual target and arbitrary causal strategies.

For the k small slots of a chosen patch let s_1,...,s_k be their
actual distinct positive times. In addition to their exact readings
use known mass. Match the first k+1 initial jets of
f_epsilon(x)=(a+epsilon x)^(-1) by a function h in the span of
1 and these k exponentials, which is possible by the nonsingular
initial jet Vandermonde. Its integral is constant on the exact
fibre. The calculation of (102.3), rephrased here, is exact.
Write n=k+1 and L=d/dx times prod_i (d/dx+s_i). Its application
to f_epsilon has form P(x)/(a+epsilon x)^(n+1), where P is a
polynomial of degree at most k, with
P(-a/epsilon)=(-1)^n n! epsilon^n. For its monomial coefficients
p_i, N=max_i |p_i| therefore satisfies N>=c_a epsilon^(2k+1)
for small epsilon. The zero initial jets of f_epsilon-h give the
factorization by the Volterra integrals
J_s g(x)=integral_0^x exp(-s(x-u))g(u)du. On [0,1] these have
operator norm at most one and ||J_s-J_0||<=s. Consequently
  f_epsilon - h
    = a^(-n-1) sum_{i=0}^k p_i i!/(i+n)! x^(i+n)
          + O((max_i s_i + epsilon) N)
in uniform norm. When k=0 h=1/a, the maximum of the empty small
list is zero and the same calculation holds.

The polynomial part has distance at least c_patch N from constants
along every ideal local fibre in the product box by Section 4.
The replacement of its ideal output by the exact graph costs at
most C_patch times the coordinate error times N in this distance.
The uniform-norm Volterra error likewise costs at most a constant
times (max s_i+epsilon)N. The patch neighborhoods in Section 4 can
be taken small enough, prior to extracting finite covers, that
their small ages and exact coordinate errors make the total
non-epsilon error at most a quarter of c_patch N. Choose epsilon
small at the end for the finite collection of boxes. Thus on the
whole b interval of each valid exact graph the target has distance
at least c'_patch N from any constant report, after adding back
the constant integral of h. The density comparison below converts
this to conditional absolute risk at least c epsilon^(2k+1) under
the normalized restriction to that graph.

For completeness, fix all private randomness. Simulate repeats
from stored replies and after stopping pad to exactly four
distinct finite positive ages, which loses no information. For
the penalty associated with delta, choose the padding ages below
delta from a fixed countable list so that the number of distinct
ages at least delta remains J. Each next choice in the augmented
policy is still a jointly measurable causal function. Every
prefix of distinct raw reads is a submersion on the interior
law manifold. The rank argument, adding the mass row, is the
double-zero proof in §104, or the exponential-polynomial proof
of Section 2 on the at most five functions 1 and exp(-t_i x).
The rank test uses values and derivatives at all three nodes.

Use the successive coarea disintegration of §§104,108 under the
original prior. Earlier answers fix each next time before its
row is differentiated. The product of normal Jacobians of the
successive restrictions is the normal Jacobian of the fixed
final list by Gram–Schmidt. A law on a fixed-list fibre with
the recorded raw answers gives the same chronological transcript
by induction, so this is a statement about actual conditional
distributions for the policy. The smooth change of coordinates
from raw answers to transformed values on that list has a
Jacobian that is constant on the fibre and cancels from relative
conditional densities. In the selected product chart the surface
factor of the graph cancels the corresponding coarea factor,
as in (104.2), yielding a density proportional to the smooth
prior density divided by the transformed four-by-four y
Jacobian. After restricting to the full b interval just proved,
this normalized density is bounded above and below uniformly
in each selected patch. These statements apply almost everywhere.
The patch selection by recorded times preserves the conditional
density calculation. Parameterized local submersion charts and
the measurable conditioning argument of §104 apply, and there
are only finitely many patch selection rules.

Multiply the conditional risk bound on each graph by its
actual conditional prior mass and integrate over transcripts.
Whenever a law lies in W its chosen outputs are inner, and on
such a transcript the graph covers every prior preimage in W
within the corresponding product chart. It follows that the
sum of these masses at J=j is at least pi(W intersect {J=j}).
Also k<=4-j in the cover for Q_j, so for 0<epsilon<=1
epsilon^(2k+1)>=epsilon^(9-2j). This proves the claimed penalty.
Without any age restriction the bound is at least c epsilon^9
because the sum of the masses is pi(W)>0. With all ages at
least delta, for at-most budgets pad instead above delta and
use the cover for Q_4. This gives c_delta epsilon, including
stopping and repetition. These padding choices impose no condition
on the original policy.

Finally, the positive Radau estimator of §102 with four small
queries gives uniform error O(epsilon^9) on every at-most-three-node
law for the unrestricted age class. For the away-zero class,
the constant estimator 1/a gives O(epsilon) uniformly. The same
centered matrix and balanced-current physical transfers of §99
apply, with the positivity restriction unchanged. Every witness
in the Bayes lower bound lies in the original fixed prior, even
though the analytic continuation used to verify variation in
Section 3 went outside its support. This proves both minimax
orders and the uniform fixed-seed inequality.

Scope. The result concerns the original exact q=3 network and
its positive spectral law model. The extension to arbitrary q
at arbitrarily divergent ages requires further late coordinates.
```

$\square$

## 120. Provenance and scope of the unrestricted age result

The prior (107.1) stays fixed before the policy and its seed. A repeated query uses its stored exact answer. Only the distinct augmented list is transformed. A coincident age in the compactification supplies a limit of divided differences from distinct lists. The continuation beyond the prior is used to prove nonconstancy, and the conditional lower bound is integrated entirely on the original physical prior.

The proof SHA-256 is `7ebb13e901fb5a3ec4a7d1369c0dd1a6a5e3c46516b1e56b051d58a0f9b5f17d`. The independently checked source receipt records `0bbb798796d094172285d2e2da8074857203c2818b70ba685a79f189141ff00b`. The higher-node model with five or more independently diverging ages and noisy observations remain separate problems.

## 追加锚（本行以下为增补区）

## 121. Higher-node exact heat and fractional Green targets

**theorem 121.1 (higher-node exact heat and fractional green targets).** In the original fixed $q$-node positive network, use at most $d=2q-2$ exact causal positive-age reads, at most four distinct ages above a fixed $M>0$. The fixed-seed prior lower bound and minimax order are $\Theta(\epsilon^{4q-3})$. The threshold penalty and away-zero order of the proof hold for the actual DC and fractional Green targets of each fixed positive order.

Proof. The argument retains the original physical model and the quantified bounds below.

```text
THE EXACT CAUSAL ORDER FOR q ATOMS WITH UP TO FOUR UNBOUNDED AGES

Use the original positive network and exact heat readings of Theory III §99
at 8a6bc2931828defef1987185b4e2f15b878c2f7f. This proof also uses the
Chebyshev continuation and compactified causal chart argument in
unrestricted-heat-proof.txt, with the changes proved below. All atoms,
weights, time/scale conversions, and DC targets are those of the original
q-dimensional positive spectral-law submodel.

Theorem. Fix q>=2 and M>0, put d=2q-2 and D=2d+1=4q-3.
Consider measurable causal strategies with at most d exact reads at
arbitrary positive finite normalized ages, at most four distinct ages
being greater than M, with all randomness independent of the physical
law. In the actual q-node model the minimax absolute DC error is
Theta(epsilon^D), allowing repeats and stopping. The lower bound uses a
single uniform box prior in physical ordered nodes and independent
weights, fixed before the seed, and holds for every fixed seed. Its
center can be any strictly interior positive q-node law. In particular,
for q=2 or 3 the age class is unrestricted. Here epsilon is small
within the same original positivity range. The error orders transfer
to the original centered matrix and fixed nonzero balanced-current
losses.

Fix any delta>0 and let J count distinct ages at least delta. For the
same prior there is a fixed interior neighborhood W of the center,
of positive mass, such that the prior error for each fixed seed is at
least c_delta sum_{j=0}^d epsilon^(D-2j) pi(W intersect {J=j}).
If 0<delta<M and all ages are restricted to [delta,infty) inside the
same age class, the minimax order is Theta(epsilon).

Proof. Work in a fixed small physical box around the interior law, with
strict uniform lower bounds on masses, node gaps and endpoint gaps.
Write x_1=l, x_2=z, w_1=w, w_2=v. The first and second late coordinates
of §101 apply with exactly the same estimates for every fixed q.
For three and four late ages the proofs of §§111 and 113 use the
dominant curvature of L(t)=log F(t). The exact formula for q atoms is

 L''(t) = sum_{i<j} w_i w_j (x_j-x_i)^2 exp(-(x_i+x_j)t) / F(t)^2.

Factor out w^2 exp(-2lt) from the denominator and the (i,j)=(1,2) term
from the numerator. We obtain
 L''(t) = (v/w)(z-l)^2 exp(-(z-l)t)(1+e(t)).
The e term and its first law and time derivatives, including the
time/law mixed derivatives, are uniformly exponentially small
as t increases, with a possibly smaller decay exponent. Indeed the
normalized denominator is (1+sum_{i>=2}(w_i/w)exp(-(x_i-l)t))^2,
bounded below by one. Every other numerator pair has extra rate at
least a fixed positive gap, and a first law or time derivative only
adds a uniformly bounded polynomial in t. Also L(t)=log w-lt plus
an exponentially small tail with the same derivative properties.
The normalized simplex curvature and adjacent-triple ratio constructions
and their exact inverses in §§111 and 113 use exactly these properties
of L. Their estimates are uniform for all gaps and age ratios,
including the compact-chart law derivatives. Thus the four limiting
anchor lists are again (l), (l,log w), (l,log w,z), and
(l,log w,z,log(v/w)). This establishes the required late-coordinate
extension without taking a spectral limit of the actual measurements.

Use the compact sorted d-tuple age space subject to at least d-4
entries <=M (a vacuous restriction if d<=4). At most four entries
can be infinity. Its base list may have k zeros, m finite positive
entries with multiplicity, and ell infinities. Take the same exact
separate divided differences and late transforms as in Section 1 of
the companion proof. The C^1 limiting map in the physical box is
the k polynomial moments, m confluent exponential-polynomial readings,
and the ell anchor list above. Include the one free variable b=x_q.
For ell=0,1,2,3,4 the numbers of unknown atoms r, unknown interior
locations i, and common fixed-left locations f are respectively

    ell   r      i      f
      0   q      q-1    0
      1   q      q-2    1
      2   q-1    q-2    0
      3   q-1    q-3    1
      4   q-2    q-3    0.

Only feasible ell<=d are used. In particular r=1 is permitted.
The removed atoms and any common fixed-left location are precisely
those in the three-node argument, with the later nodes remaining
movable. The mass constraint and k+m moments give n=1+k+m
=2q-1-ell=r+i=2i+f+1 constraints. At each fixed b, the r weight columns
and the i interior derivative columns are linearly independent by the
same value-and-double-zero argument for the extended Chebyshev space
of dimension n. The analytic inverse and uniqueness at a common b
are unchanged.

The continuation proof in Section 3 uses only r=i+f+1, f=0 or 1,
and n=r+i. For clarity, two different largest endpoints give at most
n+1 distinct nodes of the unknown signed difference, with strictly
alternating signs because the constraint matrix has all increasing
maximal minors of one nonzero sign. Thus the i interior locations
strictly interlace and stay below an earlier right endpoint. The
possibly shared left node has increasing weight since n is even
when f=1. A bounded continuation endpoint cannot have a collision
by comparison with two fixed prior endpoint parameters, and cannot
lose a positive weight by support rank, since the union of an old
r-atom law and an (r-1)-atom limit sharing its fixed left has at
most n nodes. This proves analytic extension to b->infinity.
The same support rank argument implies liminf p(b)b^k>0, as all
nonpolynomial constraints are exponentially decaying and the fixed
polynomial degrees are at most k. Therefore each nonzero polynomial
combination of x^(k+1),...,x^(2k+1) has nonconstant integral on
every local ideal fibre. The earlier nodes stay bounded and its
largest-node term grows in absolute value, proving nonconstancy
by analyticity. Only the original prior box is used in any causal
risk calculation.

Apply Sections 4–5 of the companion proof with d instead of four.
The exact transformed nearby map is C^1-close to the limiting
coordinates in each of a finite cover of the compact age space.
The L1 target-polynomial variation is uniformly positive on each
inner chart by compactness of normalized coefficients. The Volterra
residual after matching k+1 jets with the k earliest exact readings
has scale N>=c epsilon^(2k+1) and error O((epsilon+max small ages)N),
independently of d. The patches can be shrunk before taking the cover.
Every prefix of exact raw reads is a submersion by the 2q value and
derivative zeros against at most d+1=2q-1 constraints. Thus fixed-seed
successive coarea, invariant transcript fibres and the transformation
Jacobian cancellation apply word for word, with a d-by-d y Jacobian.
At-most policies can be padded after simulation of repeats by new
small ages below min(delta,M), preserving the count J and the number
strictly greater than M. For the away-zero problem choose fillers in
(delta,M). Each closed compact subspace with at least j age entries
>=delta has base lists with k<=d-j. A finite cover for each of those
subspaces and the common intersection of all inner prior boxes give
the displayed penalty, using the original joint prior mass on W and
on each recorded count. The constant upper estimate suffices for
the away-zero case. For unrestricted ages the positive Radau rule
of §102 uses d small ages, which gives an admissible estimator with
error O(epsilon^(2d+1)) on all at-most-q-atom laws. This proves the
matching bounds and the physical transfers as in §99.

Scope. For q>=4 this proof allows at most four distinct ages
beyond any fixed M. Handling more than four independently diverging
ages calls for additional late coordinates or a different uniform
fibre argument.

Downstream corollary: fractional Green targets on the same network.

For each fixed real nu>0 replace the scalar target by
R_(epsilon,nu)=integral (a+epsilon x)^(-nu) d mu(x).
This is the centered physical port observable for the fractional
inverse on the orthogonal complement of the zero mode. The unchanged
spectral realization of §99 gives the same fixed active matrix weight
and known inactive term a^(-nu) instead of a^(-1). The stated
balanced-current quadratic form of the fractional inverse has the
same fixed physical factor. For these targets all conclusions of the
theorem, including the threshold count penalty, have the same orders.

Indeed, for n=k+1 and f=(a+epsilon x)^(-nu), write
L= D prod_i(D+s_i)=sum_j A_j D^j, A_n=1. Then
 L f = [sum_j A_j (-1)^j (nu)_j epsilon^j (a+epsilon x)^(n-j)]
                                         / (a+epsilon x)^(nu+n).
Its numerator has degree at most k and value
(-1)^n (nu)_n epsilon^n at -a/epsilon, where (nu)_n is the positive
rising factorial. Therefore N>=c epsilon^(2k+1) as before.
Replace the denominator by a^(nu+n) at cost O(epsilon N) on [0,1]
and apply the same uniform Volterra inversion and prior fibre argument.
For the upper bound use the exact Laplace mixture
 (a+epsilon x)^(-nu)=Gamma(nu)^(-1)
                      integral_0^infinity t^(nu-1) exp(-at) exp(-epsilon tx) dt.
Positive Radau quadrature with free node zero and d positive nodes is
exact on t-polynomials through degree 2d. It is constructed exactly
as in §102, now using the degree-d monic orthogonal polynomial for
t^nu exp(-at)dt for the positive nodes. Its error is O(epsilon^(2d+1))
by the same Taylor remainder, whose (2d+1)-st moment under the new
positive density is finite. All nodes are fixed beforehand, so the
d positive normalized ages eventually lie below M. The constant upper
a^(-nu) is O(epsilon) for the away-zero problem. This proves the claimed
downstream transfer for the same observations and physical prior.
```

$\square$

## 122. Provenance and scope

The original q-node experiment has matching exact causal bounds when at most four distinct ages exceed any fixed cutoff. The same proof and prior apply to fractional Green observables.

For q>=4, more than four independently diverging ages remain open.

The proof and independent audit SHA-256 digests are `46d194d42411b1c04ea250ad6945a4df718c74611d95cf31828a1ea35eb3667f` and `7c5ad5c12822d2cb815dbab4e8337d8659439d7b5014457e171a1120cc4a8973`.

## 追加锚（本行以下为增补区）

## 123. Gap-free late Hermite interpolation

**theorem 123.1 (gap-free late hermite interpolation).** For any fixed positive node separation, any fixed $r\ge1$, any distinct finite list of $2r$ late ages, and any fixed outlying-node derivative order, the exact Hermite coordinates satisfy the age-gap-free bounds below. In the positive $q>r$ model, the exact late data have a unique positive $r$-atom exponential fit with unrestricted mass, and its locations and weights approximate the first $r$ physical modes at uniform rate $O((1+S)e^{-cS})$ as the minimum age $S$ grows.

Proof. The argument retains the original physical model and the quantified bounds below.

```text
GAP-FREE LATE EXPONENTIAL INTERPOLATION VIA THE UNITARY ORBITAL INTEGRAL

This is a mathematical continuation of the positive exact heat
inversion work at Theory 8a6bc2931828defef1987185b4e2f15b878c2f7f,
particularly Continuation III §§103–104, 111 and 113. It proves a
uniform Hermite tail estimate and an exact reconstruction of the
first r modes from any 2r distinct late reads up to an exponentially
small error in the minimum age. This draft is for independent review.

Setup. Fix r>=1, m>=0 an integer, and g>0. Let
0<=x_1<...<x_r<b<=1 with every x gap and b-x_r at least g.
Let 0<=S<=t_1<...<t_(2r)<infinity and define the column
V(x)=(exp(-t_i x))_i. There are unique coordinates for V^(m)(b)
in the paired columns V(x_j), V'(x_j), and they satisfy
  V^(m)(b)=sum_j [A_j V(x_j)+B_j V'(x_j)],
  |A_j|+|B_j| <= C_(r,m,g) (1+S)^(m+1) exp(-S(b-x_j)).
The constants are independent of the entire list of age gaps and
of the largest age. This estimate holds for finite distinct ages.

Proof. First subtract the minimum row shift S, writing
W(x)=exp(Sx)V(x). For the nonnegative shifted times t_i-S and
u=1-x, factor exp(-(t_i-S)) from each row. The resulting value
matrix has entries exp(lambda_i u_j), lambda_i=t_i-S>=0.
Use the standard Harish-Chandra–Itzykson–Zuber unitary integral
formula in dimension 2r. With a positive factor depending on
the lambda_i alone,
  det exp(lambda_i u_j)=constant * Vandermonde(u) * G(u),
  G(u)=integral_{U(2r)} exp(Tr diag(lambda) U diag(u) U*) dU.
The identity extends analytically through coincident column nodes.
For a column pair at the same u, the confluent determinant follows
by subtracting the value columns, dividing by their displacement,
and taking its zero limit. The Vandermonde factors at each confluent
pair are replaced by this derivative normalization. The remaining
cross factors are powers of distinct node differences. Use
u_j=1-x_j, and denote by u^0 the list of all u_j doubled.

For Cramer's rule to solve W(b), replace one column of the j-th pair
by the value at a=1-b. After using the same confluent limits at all
other pairs, the numerator is a polynomial in the distinct
differences times G(z), where z agrees with u^0 except for replacing
one copy of u_j by a. For replacement of the paired derivative this
is the numerator without further differentiation. For replacement
of the value while keeping the derivative it is the derivative of
that formula in the remaining singleton v=u_j, with a independent.
Column reorderings affect only fixed signs. A derivative of order m
in b on the tail equals, up to sign, the partial derivative of order
m in a. All polynomial factors and their required derivatives are
bounded on the unit cube. The denominator is the common orbital
factor G(u^0) times the confluent Vandermonde with cross differences,
whose absolute value is bounded below by a positive constant from g.
Therefore it is enough to bound
  |partial_a^h partial_v^e G(z)|/G(u^0) <= C_(h,g),
  0<=h<=m, e=0,1,
as a=u_j-D, v=u_j, D=b-x_j>=g.

Here is a uniform bound for precisely those ratios. In the orbital
integral average over an independent right Haar U(2) rotation of the
two selected columns, keeping all other columns fixed. The corresponding
2x2 compression of U*diag(lambda)U has eigenvalues L>=M>=0. After the
U(2) rotation its first diagonal coordinate is Z=M+(L-M)s with
s uniform on [0,1], and its second is L+M-Z. This follows because the
squared first coordinate of a uniform unit vector in C^2 is uniform.
The integrand for the doubled baseline is independent of that rotation.
Thus the factor relative to the baseline in the differentiated orbital
integral is the nonnegative average
  E[ Z^h (L+M-Z)^e exp(-DZ) ].
For e=0, its supremum is bounded by sup_(z>=0) z^h exp(-g z).
For e=1, put d=L-M. If d>=M and d>0, then L/d<=2 and the factor
is at most
  (L/d) integral_M^L z^h exp(-D z) dz <= 2 h! / D^(h+1).
If d<M or d=0, then L<=2M, and
  Z^h (L+M-Z) exp(-D Z) <= 2 Z^(h+1) exp(-D Z),
which has a bounded supremum for D>=g. When L=M=0 the e=1 term is
zero. Therefore each pointwise conditional average is bounded by the
claimed uniform constant. Integration against the other columns proves
the ratio bound. The same HCIZ prefactor depending on the ages cancels
from both determinants. This proves the uniform coordinates of
W^(h)(b) in W(x_j), W'(x_j) for each h<=m.

Finally substitute V^(m)(b)=exp(-Sb) sum_(h=0)^m C(m,h)(-S)^(m-h)
W^(h)(b). Since W(x_j)=exp(Sx_j)V(x_j) and
W'(x_j)=exp(Sx_j)(V'(x_j)+S V(x_j)), the stated bound follows.

Corollary. Fix a compact interior box of positive q-node laws on [0,1]
with fixed positive lower bounds on all weights and gaps, q>r. There are
uniform c,C,S_0>0 so that for arbitrary distinct finite
S<=t_1<...<t_(2r), S>=S_0, the exact F(t_i) admit a unique positive
r-atom exponential representation, with unrestricted total mass and
ordered nodes, in a neighborhood of the first r true nodes and masses.
Writing its coordinates as hat{x}_j,hat{w}_j, the absolute error
|hat{x}_j-x_j|+|hat{w}_j-w_j| is at most C(1+S) exp(-c S).
The reconstruction uses only the exact genuine late reads. It need not
know any of the omitted q-r modes.

For existence at a fixed list, solve the r-atom exact system along
the homotopy F_prefix(t_i)+lambda F_tail(t_i), lambda in [0,1].
At lambda=0 it has the true prefix. The Jacobian columns are
V(x_j), w_j V'(x_j), invertible by the confluent determinant or the
Chebyshev double-zero argument. Keep the branch in a fixed compact
neighborhood where the positive weights and all gaps, including
distance to the original tail nodes, are bounded below. The
derivative of the system along lambda is the fixed sum of omitted
columns w_k V(x_k). The interpolation theorem bounds the derivative
of the branch by C(1+S)exp(-c S) in that whole neighborhood. By
integration it cannot reach the boundary for S sufficiently large.
Positive weights and separated nodes allow continuation at any finite
homotopy limit by the local inverse. Thus lambda=1 has a solution.
Across choices with every smaller and larger reconstructed weight
positive the representation is unique: the difference of two r-atom
laws has at most 2r nodes, and the 2r evaluation functions at the
distinct ages have full column rank by the extended Chebyshev property.
The recovered weights need not sum to one, since this fit represents
only the leading exponential modes. All estimates preserve the exact
heat equivalence from Theory III §99.

Scope. This proves a uniform absolute reconstruction estimate and
an exact coordinate definition for even late counts of arbitrary size.
Full higher-q causal minimax at arbitrary ages additionally needs
uniform first-law-derivative bounds or a uniformly comparable exact
posterior when using these coordinates, and a treatment of odd late
counts. The derivative bound in the interpolation theorem concerns
differentiating an outlying node, not those missing chart estimates.
```

$\square$

## 124. Provenance and scope

The unitary orbital integral controls the confluent exponential determinants and gives uniform positive prefix reconstruction for arbitrarily many even late ages.

Uniform law-derivative and conditional-prior bounds for these coordinates, odd late counts, and unrestricted higher-node causal minimax remain open.

The proof and independent audit SHA-256 digests are `e03205984d10fba7b50ccdef923eb93e524f31f8d323597cd1fb085e0764d1de` and `d1b274a851bc1a3c9a2af877d14238b89ba32d387dd4c14530a5b58eceef67db`.

## 追加锚（本行以下为增补区）

## 125. Exact causal heat minimax at arbitrary positive ages

**theorem 125.1 (arbitrary positive ages for each fixed node count).** In the actual positive network of §99, fix $q\ge2$, $d=2q-2$ and fractional order $\nu>0$. With at most $d$ exact causal heat queries at arbitrary positive finite ages, the minimax absolute error for the fractional Green target is $\Theta(\epsilon^{4q-3})$. For each fixed threshold $\delta>0$ on normalized age, a single interior physical prior $\pi$ and neighborhood $W$ give the penalty $c_\delta\sum_{j=0}^d\epsilon^{4q-3-2j}\pi(W\cap\{J=j\})$ for every fixed private seed, where $J$ counts distinct original ages at least $\delta$. When every normalized age is at least $\delta$, the order is $\Theta(\epsilon)$. The same statements hold for the centered port matrix and the prescribed nonzero balanced current of the physical realization.

Proof. First fix the seed and simulate repeated exact queries from stored answers. Once the original policy stops, add previously unused ages from a fixed countable list in $(0,\delta)$ to obtain exactly $d$ distinct finite queries. The original report and threshold count are measurable functions of the enlarged transcript, with their values preserved by the padding. For the away-zero case choose the padding above $\delta$. All conditional calculations below use this distinct-query experiment. Confluent time knots describe the limits of divided differences at nearby distinct ages.

The weighted orbital estimate gives a uniform comparison of physical Jacobians along the exact conditional fibres. In the finite block, write the exact transformed outputs as $Y_t(c,u)$, with $c$ the late core and $u=(s,b)$ the tail. They approach the ideal $Y_*(c,u)$ in $C^1$ on the enclosing law box by the divided-difference integral. If $c(u)$ solves the late equations through a witness with core $c_0$, then the proof below gives $\|c-c_0\|_{C^1}=o(1)$ uniformly as the minimum late age grows. The chain rule gives $D_u Y_t(c(u),u)=D_uY_*(c_0,u)+o(1)$, since $D_cY_t$ remains bounded on that box. This is the finite Schur complement. The Chebyshev rank test bounds its limiting least singular value from below on the compact ideal chart. In ideal output coordinates the exact correction is thus a uniform contraction near the inner outputs.

Holding the ideal constraints and the late core fixed keeps the earlier free nodes bounded as the right endpoint is continued to infinity. The proof in §§119–121 applies to any number of frozen lower atoms and to zero or one shared fixed left node. The endpoint mass times $b^k$ has positive lower limit, where $k$ is the number of zero-age slots. Every nonzero polynomial in the residual span has degree greater than $k$, so its integral along this analytic continuation is unbounded. It cannot be constant on the local interval. Continuity of the $L^1$ distance to constants and compactness in the ideal outputs, core and normalized coefficients give the uniform positive margin used in the proof.

```text
ARBITRARY EXACT CAUSAL AGES FOR POSITIVE HEAT SPECTRAL INVERSION

The physical model, prior and equivalences are those of Theory III §§99,
107, 119–124 at 92096703e40bf312c1a8d7a9ae7d4eac505ba5f6. Write F(t)
= sum w_j exp(-t x_j), 0<x_1<...<x_q<1, all weights positive with sum
one. Fix q>=2, d=2q-2, any strictly interior prior center and any fixed
fractional order nu>0. Use the uniform prior pi of a small fixed box in
ordered nodes and independent weights. For any jointly measurable policy
with at most d exact positive finite normalized ages, stopping and repeats
allowed, its expected absolute error in int(a+epsilon x)^(-nu) dmu has
minimax order epsilon^(4q-3). More precisely at every fixed private seed,
for each delta>0 and J the original count of distinct ages >=delta,
the risk is at least
  c_delta sum_{j=0}^d epsilon^(4q-3-2j) pi(W intersect {J=j}),
where W is one fixed neighborhood of the center, strictly inside the
prior. If every allowed age is >=delta the minimax order is epsilon.
These statements include the centered matrix and fixed nonzero balanced
current transfers of §§99, 122. Constants can depend on the fixed model,
q, nu and the indicated threshold. Epsilon tends to zero in the
original physical positivity range. The arbitrary-age upper bound uses
the fixed positive Radau rule with mass as the zero-age reading (§122).

1. Orbital loss and determinant estimates.

Use a late block of ell>=1 distinct times, S the minimum, lambda_i=t_i-S
in decreasing order, V(x)=(exp(-t_i x))_i. Set W(x)=exp(Sx)V(x).
Write u=1-x and remove the fixed row factors exp(-lambda_i).
Pair the first r=floor(ell/2) nodes at multiplicity two. When ell is
odd include a singleton at z=x_(r+1). Let A be the matrix in W,W'
for the pairs and W(z) for the singleton. Up to a fixed sign and
a positive age-dependent factor, det A is P(u) G(u), where P is the
confluent Vandermonde and G the HCIZ integral. This is §123 with the
same confluence argument and possibly one singleton. All distinct
baseline gaps and all gaps to later nodes are at least g>0. The
absolute value of P is bounded above and below there, and first and
second derivatives of log|P| in the distinct node coordinates are
bounded.

For an orbital draw let d_i be the consecutive diagonal entries of
U*diag(lambda)U. At each block boundary l (after complete pairs) set
D_l=sum_(i<=l)(lambda_i-d_i)>=0 by Ky Fan. Set D_0=D_ell=0.
For each pair Q_j=d_(2j-1)+d_(2j), T_j=lambda_(2j-1)+lambda_(2j),
so Q_j-T_j=D_(2j-2)-D_(2j). The last singleton in the odd case has
Q_*=D_(ell-1) since lambda_ell=0. The loss from the maximum pairing
is xi=sum over distinct block boundaries l of (u_l-u_(l+1))D_l,
where the displayed u list includes multiplicities.

Under the untilted orbital law the eigenvalues of successive principal
minors form the uniform measure on the Gelfand–Tsetlin polytope
with top row lambda. This is the complex unitary case of Defosseux,
arXiv:0810.1011. One proof starts with the squared coordinates of a
uniform complex unit vector, uniform on the simplex. Rank-one
compression sends these coordinates to its interlacing roots by
the residue formula. The absolute Jacobian is the Vandermonde of
the roots divided by that of the top row. Conditional unitary
invariance repeats the same transition down the chain. All intermediate
Vandermondes cancel. The traces of the minors give the D_l, so xi is
linear after translation by a maximizing vertex. A dilation about that
vertex of ratio 1/2 maps the polytope into itself. Consequently for
the untilted expectation Z(a)=E exp(-a xi) and polytope dimension h,
Z(1/2)<=2^h Z(1). Under the tilted measure defining G it follows that
Pr(xi>=b)<=2^h exp(-b/2). Thus all fixed moments of Q_j-T_j and Q_*
are bounded uniformly in every age gap and in the largest age. For
ell=1 these statements mean Q_*=0 and xi=0.

Moving one copy of a paired column down to a=1-y, y-x_j>=g, changes
the tilted integrand by exp(-D Z), D=y-x_j, with Z one diagonal
coordinate in that pair. Given the two-dimensional column space
and the other coordinates, at the doubled baseline Z is uniform on
[M,L], the eigenvalue interval of the pair compression. With
Q=L+M, for h=0,1,
  E[Z^h exp(-D Z)] <= C/(1+Q)
  E[Z^h (Q-Z) exp(-D Z)] <= C.
For L-M>=M these follow by integrating over the interval, using
L<=2(L-M). The bounded-Q part follows from the bounded exponential
moments pointwise. For L-M<M use Z>=M, Q<=3M and exponential decay.
They also hold for a degenerate interval, including L=M=0. Averaging
the first bound over Q>=T_j/2 and using the deficit exponential bound
on Q<T_j/2 gives C/(1+T_j). This argument applies when the destination
y is another existing singleton: the moving-column expression is
first computed before that coincidence.

By Cramer's rule and confluence, the coefficients of W(y) and W'(y)
for y to the right of the baseline have size O(1) in A, with the
coefficients on paired derivative columns O((1+T_j)^(-1)). For clarity,
replacing the derivative column in pair j leaves a determinant with
a singleton at x_j and the moving column at y. Differentiation at y
introduces one factor Z in the orbital part. Replacing the value
while retaining the derivative introduces one derivative in the
remaining x_j column, hence at most one additional factor Q-Z.
All derivatives of the polynomial Vandermonde factors in these
numerators are bounded. In the odd case replacing the singleton at z
by y changes the orbital factor by exp(-(y-z)Q_*), and the derivative
in y introduces Q_*. The uniform singleton moments therefore give
the claimed bounds for this coordinate too.

For odd ell, let (c_j,d_j,H) denote the paired value, paired derivative
and singleton coordinates of W'(z) in A. Then c_j=O(1),
d_j=O((1+T_j)^(-1)), and H=partial_z log|det A|=O(1). Indeed in
the paired replacements the moved column is differentiated at the
collision with the unchanged singleton W(z). With a retained paired
derivative, one further derivative in its own distinct coordinate
may produce the factor Q-Z as above. Vandermonde factors are
polynomials including the vanishing collision factor, and their
derivatives are bounded. The singleton numerator is the derivative
of det A. Each first node derivative of H is O(1): the orbital
part is a covariance of Q_* with Q_j or Q_* and subtracting T_j
leaves uniformly bounded centered moments. The polynomial part
is bounded by the baseline gaps.

Return now to V. Use the uncorrected physical late core Jacobian J_0
whose paired columns are V(x_j), w_j V'(x_j) and, for odd ell,
whose singleton column is w_z V'(z). Every relevant weight is
bounded below by g. Factoring out the column exponentials and
performing the paired triangular basis change reduces it to A for
even ell and to [paired columns of A, W'(z)-S W(z)] for odd ell.
The latter has determinant (H-S) det A. For S sufficiently large
it is invertible and |H-S| is comparable to S. In particular,
uniformly in a fixed separated physical box,
  |partial_(x_j) log|det J_0|| <= C (1+S+T_j),
  |partial_z log|det J_0|| <= C (1+S) in the odd case,
  |partial_w log|det J_0|| <= C for each physical weight.
The paired orbital derivative is the tilted expectation of Q_j
and its difference from T_j is bounded. The singleton derivative
uses the singleton moments. The odd factor H-S is controlled by
the covariance bound.

The coefficients of J_0^(-1)V^(m)(y), m=0,1, for y beyond the
last core node, satisfy
  paired weight: C (1+S)^(m+1) exp(-S(y-x_j)),
  paired location: C (1+S)^m exp(-S(y-x_j))/(1+T_j),
  odd location z: C (1+S)^(m-1) exp(-S(y-z)).
For the shift, expand V'(y)=exp(-Sy)(W'(y)-S W(y)). In the odd
case the singleton coefficient of a source in the A basis is
divided by H-S. Subtract its multiples of c_j,d_j to get the
paired coordinates in the new basis. The paired triangular basis
change adds S times the derivative coefficient to the value
coefficient. For the extra odd source V(z), the A coordinates are
zero in the pairs and one in the singleton, giving bounds
  paired weight: C exp(-S(z-x_j)),
  paired location: C exp(-S(z-x_j))/[S(1+T_j)],
  odd location z: C/S.
Constants absorb the positive core weights. This proves all the
bounds with no age-ratio restriction.

2. Physical fixed-late fibres.

For even ell the core variables c are the first r locations and
weights. For odd ell add the next location z to c and keep its
weight in the tail variables. The remaining coordinates are s
(tail weights and interior locations) and b=x_q. The mass constraint
eliminates w_q. Since ell<=2q-2, b is always a tail node, distinct
from the last core node. A core weight direction in late data is
V(x_j)-V(b), and all core node directions are as in J_0. Thus the
late core Jacobian A_c=J_0-V(b)e^T, where e extracts the core weight
directions. If u=J_0^(-1)V(b), the bounds give |e^T u|=o(1) uniformly.
The determinant ratio 1-e^T u lies in [1/2,3/2] for large S. The
inverse rank-one correction adds u (e^T J_0^(-1) source)/(1-e^T u)
to a solved source. This preserves the displayed coordinate
bounds for every tail source up to uniform constants after
bounding all the exponential gaps below by g.

Explicitly, all tail weight directions give V(y)-V(b), including
y=z for the odd singleton weight, and the tail node directions
give w_y V'(y). Uniformly in the box the tangent of the core
solved against any unit tail direction satisfies
  |dot w_j| <= C (1+S)^2 exp(-g S),
  |dot x_j| <= C (1+S) exp(-g S)/(1+T_j),
  |dot z| <= C/S.
In the last inequality the only possible source not separated
from z is V(z). Uniform smallness makes the physical core a graph
over a full small fixed tail box around the central parameters
for each recorded late list and each witness in a smaller inner
prior box. To see this, take rectangular physical boxes with room
in the core directions and integrate the exact implicit equation
from the witnessing law along the segment to each tail point.
The estimates and bounded segment length prevent exit and yield
continuation by compactness and invertibility. Segment solutions
depend smoothly on their endpoints by smooth ODE dependence,
at each fixed finite age list. They solve the same late equations,
because their late readings have zero derivative along the segment.
Thus throughout this box their derivatives are the implicit ones
estimated above. The graph passes through the witness and its
core is uniformly C^1-close, as a function of the tail, to the
constant witnessing core. The prior support contains the boxes.

Along every constructed graph, log|det J_0| changes by at most
a constant. Indeed the product of 1+S+T_j with
(1+S) exp(-gS)/(1+T_j) is uniformly bounded. The product of
1+S with 1/S controls the singleton. All other derivative terms
are uniformly bounded. Integrate along bounded tail segments.
For A_c the determinant ratio in [1/2,3/2] transfers this
comparison. No differentiation of the mass correction is needed.

3. Fixed-list likelihood and causal integration.

Fix a compactified base age list with k zeros, m finite positive
entries counting multiplicity, and ell infinities, k+m+ell=d.
Apply the zero-age and finite Newton divided differences of §119
to the first k and next m rows. With mass they tend smoothly to
the constraints 1,x,...,x^k and the finite exponential-polynomial
moments with the listed multiplicities. For ideal fibres the
first r atoms are fixed and, when ell is odd, the next location
is fixed with variable mass. With the free right endpoint b the
unknown part has i free interior nodes, f=0 or 1 common fixed
left nodes, and i+f+1 weights. The remaining mass and k+m
constraints number 2i+f+1. The repeated-zero rank test gives an
invertible finite Jacobian at fixed b. The continuation/interlacing
proof of §§119–121 then gives uniform positive L1 variation of
every normalized polynomial in x^(k+1),...,x^(2k+1) after integration
against the local ideal laws. This follows on a sufficiently small
product box in core variables, ideal finite outputs, and b:
positive analytic variation on every b interval, followed by
compactness in the other coordinates and in the polynomial
coefficients. The proof covers i=0 and k=m=0.

Fix a witness in the inner box giving the recorded transcript.
Use its core variables as the constant ideal core, and its
recorded transformed finite outputs as the ideal finite outputs.
Take a slightly larger product chart containing all such witnesses.
Solve the physical late equations as in Section 2 over a tail
box large enough to contain that product chart. On it the exact
finite transformed readings are uniformly close in C^1 in the
tail directions to the ideal finite readings with this constant
core. The estimates come from the late implicit derivative, the
finite Newton divided differences and compactness. Apply the
contraction in the ideal output coordinates at each fixed b,
over the full fixed b interval. This gives a graph uniformly
close to the ideal one and with a uniformly bounded invertible
finite Schur complement. It passes through the witness by local
uniqueness in the finite block. If there are no finite variables
the construction uses the late graph alone. For ell=0 use the
ordinary finite chart of §119.

The entire fixed-list raw Jacobian in c,s at fixed b factors into
the late matrix A_c and the finite Schur complement, times the
constant inverse finite readout transformation. Thus its absolute
value is comparable across the selected b graph. In the original
physical coordinates the uniform prior gives on such a graph
conditional density proportional to its reciprocal. For adaptive
raw data the same calculation follows from successive coarea of
§§104,108,119. Each next age is frozen on the previous fibre
before differentiation. Gram–Schmidt yields the fixed-list
normal Jacobian. Any point with the same list answers yields the
same chronological transcript by induction. The coordinate graph
factor cancels the surface Jacobian. The chart calculation
therefore needs only a graph through each inner witness.

Here is a risk argument avoiding any global uniqueness or
measurable witness selection. At a regular recorded transcript the
fixed-list level set in the prior is a one-dimensional smooth
manifold. Every preimage in W lies in the interior of a selected
graph over the same fixed b interval, and each graph passes through
its witness. Any two such graphs either coincide or are disjoint:
the coincidence set is closed and is open by the nonsingular
(c,s) Jacobians, and the b interval is connected. There are at most
countably many disjoint graphs, because each contains a relatively
open nonempty portion of the level set with b in the interior and
that submanifold is second countable. Their union is relatively
open up to endpoints and measurable on the conditional level set.
The risk on each graph is at least the uniform lower bound times
its conditional mass. Summing over distinct graphs bounds the
conditional risk below by this bound times the conditional mass of
W. The last inequality involves measurable conditional integrals
of the original target and W. The pointwise proof thus requires
no measurable choice of the graphs.

For the target variation on each graph, use the Volterra residual of
§122 for f(x)=(a+epsilon x)^(-nu), matching k+1 initial jets by a
linear combination h of mass and the k actual small exponentials.
The integral of h is fixed on the exact graph. The remaining
integrand is a polynomial in x^(k+1),...,x^(2k+1) with coefficient
scale N>=c epsilon^(2k+1), up to O((epsilon+max small age)N) uniformly
on [0,1]. The normalized coefficients are in a compact set bounded
away from zero. Choose the age patch close enough to its base to
make the graph error and small-age error below the ideal variation
margin. Conditional density comparison gives risk >=c N times
the graph's conditional mass, uniformly over every constant report.
For ell=0 the same bound follows from the ordinary finite chart.

A finite set of age patches covers the compact space of sorted
d-tuples in [0,infinity]. For the count penalty include covers of
the closed subspaces with at least j entries >=delta for every j,
using base lists with k<=d-j. Intersect the finitely many inner
witness neighborhoods to obtain a single W. Choose a patch by
recorded list and count alone. Integrate the preceding conditional
inequality and use epsilon^(2k+1)>=epsilon^(4q-3-2j). Simulate
repeats and pad after stopping by previously unqueried times in
(0,delta), preserving J. For the lower bound with all ages >=delta,
pad in (delta,infinity) instead, giving k=0 throughout its cover.
The fixed-seed argument and the Radau and constant upper bounds
give the stated theorem. All exact heat equivalences and loss
factors stay those of the same positive physical family.

Reference. M. Defosseux, Orbit measures, random matrix theory and
interlaced determinantal processes, arXiv:0810.1011. The HCIZ identity
and the preceding positive heat model are used as in Theory III §123.
```

$\square$

## 126. Provenance and scope

The positive-network realization and fixed physical loss factors come from §99. Sections 104, 108 and 119–122 supply successive coarea, the limiting Chebyshev fibres and the fractional Volterra and Radau arguments. Section 123 supplies the confluent unitary orbital formulation. The Gelfand–Tsetlin orbital measure is classical. [Defosseux, arXiv:0810.1011](https://arxiv.org/abs/0810.1011)

The new step controls the physical conditional density over a fixed interval on each exact late fibre, including odd late counts and arbitrarily separated age scales. The bounds are orders for exact data and a fixed node count. This continuation supplies an ordinary mathematical proof for [Requests #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943).

Proof SHA-256 `d6e46657f834feb155b54ede0089ed016b166864a6588e32e2900c7fece0f997`. Independent mathematical audit SHA-256 `7ef2253c8ec53e169d13abc7b0aa495b7168fd3b1196248e86f01adc0fddb248`. Both use Theory `92096703e40bf312c1a8d7a9ae7d4eac505ba5f6`.

## 追加锚（本行以下为增补区）

## 127. Sharp Gaussian risk at every noise scale

**theorem 127.1 (arbitrary ages and all Gaussian noise scales).** In the positive network of §99, fix $q\ge2$, $0\le n\le 2q-2$, and a fractional order $\nu>0$. With at most $n$ causal raw matrix observations at arbitrary positive finite physical ages and independent Gaussian matrix noise of known size $\sigma\ge0$, the minimax expected absolute fractional Green error is $\Theta(\epsilon^{2n+1}+\min\{\epsilon,\sigma\})$. The comparison constants are uniform over $\sigma\ge0$. The fixed physical matrix and balanced-current transfers apply, and the same common prior gives the threshold count penalty after averaging over the seed and noise.

Proof. Simulate the noisy transcript from genuine exact heat reads. The sharp known-noise upper bound uses positive Radau quadrature at fixed physical ages.

```text
ALL GAUSSIAN NOISE SCALES AND EVERY SUBCRITICAL QUERY BUDGET

Keep the positive network, actual centered readout and target of Theory
III §99, the fractional target of §122, and the raw Gaussian matrix
experiment of §97. Let q>=2 be fixed, d=2q-2, and 0<=n<=d. For every
fixed nu>0 the infimum over measurable private causal policies with at
most n queries of their worst-case expected absolute fractional Green
error obeys
    R_n(epsilon,sigma) = Theta(epsilon^(2n+1) + min{epsilon,sigma})
uniformly over every sigma>=0, including genuinely superexponentially
small positive sigma and sigma=0. Ages are arbitrary positive finite
physical ages. The same orders hold for the centered matrix and the
preassigned nonzero balanced-current target of the realization.
Constants depend on fixed model data, q,n,nu and the original positivity
range.

Exact-data budget and count penalty. Apply the arbitrary-age exact
d-query theorem of physical-fibre-proof.txt. For a fixed normalized
age threshold delta>0, simulate repeat answers from memory, make up
unused slots up to n with previously unused small positive ages
below delta, and take the remaining d-n queries above delta with
distinct unused ages. Their outputs may be ignored. Use countable
lists for both padding steps. For J the distinct original age count
at least delta, the padded count is J+d-n. Thus with a single physical
prior pi and its fixed interior W the exact expected loss at every
fixed seed is bounded below by
    c_delta sum_(j=0)^n epsilon^(2n+1-2j) pi(W intersect {J=j}).
In particular the structural lower bound is c epsilon^(2n+1).

For a Gaussian policy, presample a vector of n independent standard
Gaussian symmetric matrices, independently of the law and private
seed. An exact policy simulates each requested noisy matrix by
querying the actual heat matrix once and adding sigma times the
scheduled sample. It can cache each exact repeated value and use a
fresh Gaussian anyway. Each simulated noisy history agrees in law
with the real experiment, and conditionally on the enlarged seed it
is a jointly measurable exact causal simulation. Record the same
original distinct ages as in the noisy history when applying the
padding. The fixed-seed count lower bound, then integration over
the seed vector, gives the structural bound and the same penalty
with pi(W intersect {J=j}) averaged over seed and noise. No upper
bound, lower exponential threshold or regularity of the noise
scale enters that simulation.

For sigma>0 the noise lower bound follows from two specific network
laws selected before the seed. Translate all physical spectral nodes
lambda of a fixed interior positive law by h=c_0 min{epsilon,sigma},
preserving weights and the positive model. Their target separation
is at least nu(a+epsilon)^(-nu-1) h by the mean-value theorem.
At every physical age t the raw mean difference has Frobenius norm
at most ||V||_F t exp(-at) h <= ||V||_F h/(ea). Use the conditional
Gaussian KL chain rule from §97, including the common seed and
padding any stopping policy with ignored queries. It bounds the
entire joint KL by n ||V||_F^2 h^2 /(2 e^2 a^2 sigma^2). Choose
c_0 independent of epsilon and sigma so the bound is at most 1/8.
Pinsker and the absolute-loss two-point test give c min{epsilon,sigma}.
Combining max of the two lower bounds with half their sum proves
the claimed lower order. For n=0 the structural bound already
controls the sum, and for sigma=0 the noise term vanishes.

For the upper bound use n-node positive Radau quadrature with the
additional free node zero for Gamma(nu)^(-1) t^(nu-1) exp(-at) dt.
Its positive ages are fixed physical ages and it matches the
polynomials through degree 2n. For n=0 the rule is its mass at
zero, a^(-nu). Integrating the Taylor remainder for
exp(-epsilon xt) gives O(epsilon^(2n+1)) uniformly for x in [0,1],
since the (2n+1)-st moment of the mixing measure is finite. Subtract
the known raw heat terms and project onto V to obtain a noisy
estimate of F(epsilon t) with Gaussian error
sigma exp(at) <V,Z>_F / ||V||_F^2. The finitely many quadrature
coefficients times exp(at) are fixed and finite. The expected
absolute extra error is O(sigma). For sigma>epsilon use the midpoint
of the known target interval with error O(epsilon).
The affine matrix response and fixed physical balanced-current
factor identify these scalar and physically stated orders.
```

$\square$

## 128. Exact odd quadrature and its last-node bias

**theorem 128.1 (positive odd late-count quadrature).** Fix $q>r\ge1$ on a compact interior positive-law box as in §125. For any $2r-1$ distinct finite positive ages, the exact heat data and the known mass have a unique normalized positive $r$-atom exponential fit. As the minimum age $S$ grows, the first $r-1$ fitted nodes and weights approach their physical values with errors $O((1+S)e^{-S(x_r-x_j)})$ for $j<r$. The last fit weight approaches $W_r=\sum_{k\ge r}w_k$ exponentially up to a polynomial, and the last node is $x_r+S^{-1}\log(W_r/w_r)+O(S^{-2})$. These estimates are uniform over all age gaps and largest ages.

Proof. The Chebyshev zero bound yields the exact normalized quadrature, and the weighted odd Jacobian of §125 gives the uniform last-node bias.

```text
ODD LATE COUNTS: EXACT MASS-CONSTRAINED POSITIVE QUADRATURE
AND ITS SHARP GAP-FREE VALUE LIMIT
12 December 2026

Result: PROPOSE. An exact theorem for every odd late count, with uniform
value estimates and a sharp obstruction to exponential accuracy of the
last normalized-quadrature node. No uniform law-derivative or posterior
estimate, and no new causal minimax theorem, is asserted.

1. Exact antecedent and physical scope

Shared source read ONLY by exact git show from
  /Users/macstudio/omega/trureturing-source-theories
at the immutable commit
  92096703e40bf312c1a8d7a9ae7d4eac505ba5f6
and path
  docs/develop/theory/
  ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_III.md.
The exact full-file SHA-256 at this pin is
  f5ef15e521b7a227ce42e7f9f9d35c37666dd2a0f58fa9a013573991f27d85df.
Source attribution: The Omega Institute, CC-BY-4.0. Its relevant sections
are III.99 (original physical experiment), III.119--120 (compactified
four-read argument and exponential-polynomial Chebyshev fact),
III.121--122 (higher-node extension and frontier), and III.123--124
(new even-tail HCIZ interpolation, its positive-fit corollary, and the
explicit limitation concerning law derivatives). III.111 was also read
to check the already established three-late O(1/S) anchor convention.

The physical law is exactly
  nu = sum_(k=1)^q w_k delta_(x_k),
  0 < x_1 < ... < x_q < 1, w_k>0, sum w_k=1,
  F(t) = sum w_k exp(-t x_k).
III.99 gives exact equivalence of each finite genuine heat-matrix read
at physical age t/epsilon with F(t), including every nonzero tail term.
F(0)=1 is freely known mass, not an additional positive-age observation.
The physical target and loss factors of III.99 are unchanged, but this
result is about exact readout coordinates, not their minimax risk.

The only quantitative imported theorem is III.123: for n separated slow
nodes a_j and a separated outlying b, paired exponential interpolation
at any 2n distinct ages of minimum S gives coordinates of V^(m)(b)
bounded, component by component, by
  C (1+S)^(m+1) exp(-S(b-a_j)).                         (1.1)
Its positive unnormalized n-atom fit is obtained by a homotopy with
uniformly small speed. We use (1.1) only for m=0 and differentiate only
the scalar homotopy parameter. The singleton HCIZ identity used below
is proved explicitly. None of this imports uniform derivatives of a
reconstruction with respect to the underlying law.

2. The theorem

Fix integers q>r>=1 and a compact interior family K of the above laws.
Assume uniform lower bounds m>0 on all weights and g>0 on adjacent node
gaps and the distances to 0 and 1. Put
  W_r = sum_(k=r)^q w_k.
For every distinct finite list
  0 < t_1 < ... < t_(2r-1), S=t_1,
there is a UNIQUE positive r-atom probability law
  mu_t = sum_(j=1)^r p_j delta_(y_j), y_1<...<y_r,
such that
  sum p_j=1,
  sum p_j exp(-t_i y_j)=F(t_i), 1<=i<=2r-1.             (2.1)
Its nodes lie strictly between x_1 and x_q. Uniqueness holds even among
positive r-atom probability representations with arbitrary real nodes.

There are C,S_0 depending only on K,q,r so that for S>=S_0,
  |p_j-w_j|+|y_j-x_j|
      <= C(1+S) exp(-S(x_r-x_j)), 1<=j<r,              (2.2)
  |p_r-W_r| <= C(1+S) exp(-gS),                        (2.3)
  0 < y_r-x_r <= C/S.                                 (2.4)
All constants are independent of every age gap and of the largest age.
There is no age-diameter or age-ratio assumption in (2.1)--(2.4).

The map from the genuine 2r-1 answers to
  (y_1,log p_1,...,y_(r-1),log p_(r-1),y_r)            (2.5)
is exactly invertible on its image and locally real analytic, with
nonsingular Jacobian for each fixed distinct age list. Its inverse is
(2.1), with p_r=1-sum_(j<r)p_j. It converges uniformly in value to
  (x_1,log w_1,...,x_(r-1),log w_(r-1),x_r).
The last weight is residual mass W_r, not the physical weight w_r.

Moreover, if the ages also satisfy t_(2r-1)-S<=H for a fixed H<infinity,
then uniformly even when their positive gaps tend to zero,
  y_r = x_r + log(W_r/w_r)/S + O_H(S^(-2)).            (2.6)
Since q>r and all weights are positive, log(W_r/w_r)>0. Thus the
last node of this mass-constrained quadrature cannot obey an
exponentially small error bound, even on a bounded-diameter late cone.
This is an obstruction for this particular exact positive quadrature,
not a claim excluding other odd coordinate transformations.

3. Elementary Chebyshev facts used in the proof

A space of dimension n consisting of complete polynomial blocks
x^j exp(lambda x) at distinct real lambda is an extended Chebyshev
space on R: a nonzero element has at most n-1 real zeros, counted with
multiplicity. One proof divides by one exponential and differentiates,
removing one constant basis vector. Each other polynomial block stays
complete because its shifted exponent is nonzero. Induction and Rolle
with multiplicity prove the claim. This is the fact in III.119, Section 2.
In particular it applies to
  E = span(1,exp(-t_1 x),...,exp(-t_(2r-1)x)), dim E=2r,
and
  E+span(x), dimension 2r+1.
Evaluation columns at at most dim E distinct real nodes have full rank:
extend them to a square matrix; its singularity would give a nonzero
function with dim E distinct zeros.

We will also use the following finite sign-variation consequence. A
nonzero signed array annihilating n distinct exponential functions,
possibly including the constant, has at least n sign changes after
zero coefficients are removed. If it had k<n, put one simple zero in
each of the k sign-changing gaps. The span of any k+1 of the exponential
functions contains a nonzero function with these k prescribed zeros.
The zero bound makes them simple and excludes any other zero. Change
the overall sign to agree with the signed array. Its signed integral
is then strictly positive, contradicting annihilation. This argument
also proves the assertion for k=0.

4. Self-contained existence of the exact positive quadrature

This is the generalized Gaussian quadrature construction specialized
to the present exponential system. We give it to avoid assuming an
extra unproved quadrature supplier.

Let v(x)=(exp(-t_i x))_(i=1)^(2r-1), x in [0,1], and c=integral v dnu.
The convex hull C of this curve has full dimension by the evaluation
rank fact. The vector c is an interior point. Otherwise a supporting
affine functional gives a nonzero h in E with h>=0 on [0,1] and
integral h dnu=0. Every interior support node x_k is then a zero of
even multiplicity at least two. This gives at least 2q>2r-1 zeros,
contrary to the zero bound for E.

Among probability measures on [0,1] with v-moment c, minimize the mean
integral x. A minimizer exists by compactness of probability measures
on [0,1]. Equivalently one can use the compact convex hull of (v(x),x)
and a finite-support minimizer. At its lower boundary over the interior
point c there is a nonvertical supporting hyperplane. Therefore there
are constants a_0,a_i such that
  h_*(x)=x-a_0-sum a_i exp(-t_i x)>=0 on [0,1],
and every minimizer is supported on the zeros of h_*.
For completeness, nonverticality follows from c being interior: a
supporting hyperplane with zero coefficient of the last coordinate
would support C at c. Equivalently the finite convex lower-envelope
function has a subgradient at the interior point c, giving this same
inequality with coefficient of x equal to one.

The function h_* is nonzero and has at most 2r real zeros counted with
multiplicity, so the minimizer has finite support. Assign index 2 to
each interior support point and 1 to each endpoint support point.
Its total index N cannot be <=2r-1. Indeed choose any N+1 exponential
basis functions from E. There is a nonzero combination f with double
zeros at the interior support and simple zeros at the endpoint support.
There are N imposed homogeneous conditions in dimension N+1. The zero
bound makes these the complete zero list with exactly these
multiplicities. Thus f has one sign on (0,1); choose f>=0 on [0,1].
Its integral under the minimizer is zero, but its integral under nu is
positive, since it cannot vanish at all q interior nodes. This violates
the matched E-moments.

Consequently N>=2r, while the zeros of h_* give N<=2r. Equality leaves
only two patterns: r interior points; or both endpoints and r-1
interior points. The second pattern is impossible. Its right endpoint
1 would be a simple zero, so h_* is negative just to its right, whereas
  h_*(x)=x-a_0+o(1)>0 as x->+infinity.
There would be one further real zero beyond 1, in addition to the
2r already counted, contradicting the global zero bound. Therefore
the minimizer has exactly r interior support points, all of positive
mass after removal of any zero weights. This proves existence in (2.1).

Two r-atom representations differ on at most 2r real nodes and
annihilate E. Full evaluation rank makes their signed difference zero.
This proves the stated global uniqueness.

For fixed ages, the unrestricted mass-and-read map in r weights and
r nodes has paired Jacobian columns
  U(y_j), p_j U'(y_j),
where U(x)=(1,exp(-t_1 x),...,exp(-t_(2r-1)x)). A left null relation
would be an element of E vanishing together with its derivative at
each y_j: 2r zeros in dimension 2r. Hence the Jacobian is nonsingular.
Restricting its first output to mass one gives a nonsingular
(2r-1)-dimensional read map. The analytic inverse theorem proves the
exact coordinate assertion, including local analytic dependence on
the fixed finite ages and data. This is not a uniform derivative bound.

5. A support-order lemma that keeps the last fitted node outlying

The nonzero difference nu-mu_t annihilates E. It is nonzero because
q>r and all q physical weights are positive. It has at most r negative
support points, and therefore at most 2r sign changes. Section 3 forces
exactly 2r sign changes. Thus each of the r fitted nodes must be a
negative point of the net difference; there must be a positive physical
support point before the first one, between every adjacent pair, and
after the last. In particular
  x_j < y_j for 1<=j<=r, and y_r<x_q.                  (5.1)
The strict lower inequality follows by counting j distinct positive
physical support points below the j-th negative point. Coincident
physical and fitted nodes cause no problem: use the net signed weights
at distinct support points. In particular y_r>x_r, the separation
needed for the next argument, is available before any approximation.

6. Backward tail removal proves the exponential prefix estimate

For r=1 there is no prefix, p_1=1 and
  y_1=-log F(S)/S.
This already gives all unclustered claims for r=1. Now assume r>=2,
put n=r-1, and take the first 2n late ages. By III.123 their exact
answers have a unique positive unnormalized n-atom fit
  eta=sum_(j=1)^n a_j delta_(z_j)
close to the first n physical atoms. The usual homotopy from the true
prefix to prefix+physical tail, and (1.1) for m=0, first give a coarse
uniform bound C(1+S)exp(-cS). Every branch lies in a fixed positive,
separated neighborhood of the first n physical atoms, with all
outlying physical tail nodes at distance >=g/2.

Here is a useful refinement of that imported homotopy. At any point
of it, write its locations as z_j(lambda). Differentiation of the
exact equations and (1.1) give, component by component,
  |a'_j|+|z'_j|
    <= C(1+S) exp(-S(x_r-z_j(lambda))).               (6.1)
The coarse bound implies uniformly
  S |z_j(lambda)-x_j| -> 0.
Thus exp(S(z_j(lambda)-x_j))<=2 for large S. Integrating (6.1) yields
  |a_j-w_j|+|z_j-x_j|
    <= C(1+S) exp(-S(x_r-x_j)).                       (6.2)
Weight division in the node derivative is harmless because all
branch weights have a fixed positive lower bound.

Let the exact quadrature of Section 4 have last atom p_r delta_(y_r).
By (5.1), y_r>x_r, and p_r<=1. Keep these two numbers fixed and solve
the following n-atom equations, initially at eta:
  sum_(j=1)^n a_j(lambda) exp(-t_i z_j(lambda))
       = F(t_i)-lambda p_r exp(-t_i y_r),
  1<=i<=2n, 0<=lambda<=1.                            (6.3)
This is a backward tail-removal homotopy; the intermediate right
side need not be assumed to be the moments of a positive measure.
Only the actual n-atom branch is used. Its Jacobian is the invertible
paired n-node matrix. In a fixed neighborhood of eta, y_r remains
separated from all branch nodes. By (1.1) its speed is bounded by
  C(1+S) exp(-cS).
The branch cannot reach the boundary for sufficiently large S. If a
maximal homotopy interval ended before 1, the speed bound gives a
limit in the same compact positive separated neighborhood, and the
local inverse continues it. Thus it reaches lambda=1 with positive
weights. The actual first n atoms of mu_t solve the same n-atom
system at lambda=1. The 2n distinct exponential rows give global
uniqueness of an n-atom representation even without a mass row.
They are therefore exactly the endpoint of (6.3).

The coarse speed and the coarse starting error again imply
S|z_j(lambda)-x_j|->0 uniformly. The component speed in (6.3) is at
most
  C(1+S)exp(-S(y_r-z_j(lambda)))
    <= 2C(1+S)exp(-S(x_r-x_j)).
Together with (6.2), integration proves (2.2). Summing the first r-1
weight errors and using mass one gives (2.3). This proof differentiates
neither the fitted coordinate map with respect to laws nor a bound
on that map. It differentiates two actual finite-dimensional
homotopy equations and uses only the stated outlying-column estimate.

7. A singleton HCIZ ratio bounds the last node uniformly

Write N=2r-1, V(x)=(exp(-t_i x))_(i=1)^N. With the first r-1 fitted
nodes frozen, form
  h(x)=sign * det[V(y_1),V'(y_1),...,V(y_(r-1)),V'(y_(r-1)),V(x)].
For r=1 use simply h(x)=exp(-Sx). The sign is chosen to make h>=0.
Indeed this exponential polynomial has double zeros at the r-1
fitted prefix nodes, has no other zero by the Chebyshev bound, and
is not identically zero. Thus it is positive elsewhere on R.

There is a precise ratio formula for a>y_(r-1) and any b in [0,1]
(the condition on a is vacuous when r=1). Put
lambda_i=t_i-S>=0 and u(x)=1-x. Apply the HCIZ determinant identity
to the shifted value columns exp(lambda_i u(x)), and conflate the
first r-1 column pairs. The same age prefactor cancels. Under the
probability density proportional to
  exp(Tr diag(lambda) U diag(u(y_1),u(y_1),...,
                          u(y_(r-1)),u(y_(r-1)),u(a)) U*)
on Haar U(N), let X be the diagonal coordinate of U*diag(lambda)U
corresponding to the final singleton. Then
  h(b)/h(a)
   = exp(-S(b-a))
      product_(j<r) ((b-y_j)/(a-y_j))^2
      E_a exp(-(b-a)X).                              (7.1)
Here X>=0. The paired derivatives add only common factors: shifting
V'(y) replaces the shifted derivative by derivative minus S times
its paired value column, which leaves the determinant unchanged.
The identity extends through b=y_j by confluence: both sides vanish
there and the polynomial and orbital factors are continuous. Thus it
also applies when b lies below one or more paired nodes. Only when
b>=a do we use the upper bound E_a exp(-(b-a)X)<=1.
No differentiation of the orbital probability law is involved.

For large S, (2.2) makes x_r-y_j>=g/2 for every j<r. Use a=x_r,
b=y_r in (7.1). Since b<=1 and all y_j>=0,
  h(y_r)/h(x_r) <= C_0 exp(-S(y_r-x_r)),
  C_0=(2/g)^(2r-2) (C_0=1 if r=1).                  (7.2)
The exact read matching and the double zeros imply
  p_r h(y_r)=integral h dmu_t=integral h dnu
                         >=w_r h(x_r)>0.
Combining with (7.2) yields
  0<y_r-x_r <= log(C_0 p_r/w_r)/S
                   <= log(C_0/m)/S.                 (7.3)
This proves (2.4) without a bound on the last age or any positive
lower bound on age gaps. For r=1 the same calculation uses h=e^(-Sx).

8. Sharp clustered asymptotics and the strict obstruction

Now impose only t_N-S<=H. In (7.1), every diagonal coordinate of
U*diag(lambda)U belongs to [0,H]. Thus the expectation for a
singleton change from a to b, even when b<a, lies between
exp(-H|b-a|) and exp(H|b-a|).

For k<r, apply the same determinant ratio with a=x_r,b=x_k. The
factor for j=k in the squared product and the remaining bounded
factors give
  0<=h(x_k)/h(x_r)
      <= C_H exp(S(x_r-x_k)) |x_k-y_k|^2
      <= C_H(1+S)^2 exp(-S(x_r-x_k)).                 (8.1)
For k>r, the forward ratio and fixed gaps give
  0<=h(x_k)/h(x_r)<=C exp(-S(x_k-x_r)).               (8.2)
Consequently
  integral h dnu / h(x_r)
        = w_r+O_H((1+S)^2 exp(-gS)).                 (8.3)

Let d=y_r-x_r=O(1/S) and write (7.1) as
  h(y_r)/h(x_r)=exp(-Sd) R.
Because x_r-y_j>=g/2 and 0<=X<=H,
  |log R| <= [4(r-1)/g+H] d = O_H(1/S).             (8.4)
Equations (2.3), (8.3) and exact matching give
  p_r exp(-Sd)R = w_r+O_H((1+S)^2 exp(-gS)),
hence, taking logarithms with all masses bounded below,
  Sd = log(W_r/w_r)+O_H(1/S).
This is (2.6). It proves a positive, unavoidable 1/S term for the
last node of the mass-constrained quadrature when q>r. Exponentially
accurate recovery of the entire physical r-mode prefix, including
its r-th weight, is also excluded here simply by total mass:
p_r->W_r>w_r. Neither fact obstructs the anchor list (2.5).

9. What is and is not settled

Settled: an exact, positive, data-only coordinate for every odd late
count 2r-1, using only the freely known zero-time mass row; global
uniqueness; analytic invertibility for each finite distinct list;
uniform exponential recovery of the first r-1 modes; a uniform O(1/S)
last-location anchor; and a sharp bounded-diameter asymptotic showing
why exponential last-location accuracy is the wrong demand for this
quadrature. These statements hold on the original q-node positive-law
model and hence on its exactly equivalent physical reads in III.99.
The construction does not require knowing the unknown x_k or w_k:
they enter the estimates and existence proof only. The definition is
the unique positive r-atom mass-one solution of (2.1) on [0,1].

Not settled: uniform first-law-derivative control of (2.5), comparable
exact posterior densities, or the unrestricted higher-q causal minimax
theorem. Local analytic invertibility does not imply a uniform C^1
limit as max age or inverse age gaps diverge. In particular (2.2)
must not be differentiated to assert such a limit. The compactified
argument of III.119/121 needs those additional estimates or a different
exact fibre/prior argument. The present result supplies the odd C^0
coordinate ingredient and leaves that boundary explicit. It does not
claim to supersede the already proved C^1 one- and three-late formulas.

All age lists here consist of distinct positive finite ages. Repeated
reads carry no new scalar constraint and must first be removed. The
local exact transformation can be applied after fixing an executed
age list, but no adaptive disintegration theorem is inferred from it.

10. Replay, provenance and retained outputs

The proof is analytic and does not depend on numerical certification.
replay.py supplies a corroborating high-precision replay for r=1,2,3
on a fixed positive q=4 law and consecutive late ages. It solves the
exact mass and exponential equations numerically, checks positivity,
ordering and small relative residuals, and reports convergence of
S(y_r-x_r) to log(W_r/w_r). Its finite checks are not substitutes for
the all-age theorem above. replay-results.json records precision,
parameters and residuals; replay-run.log records the actual run.

Only this worker's research folder and its runner-owned artifact
directory were written. No repository mutation, new worktree, Lean,
Oracle, or additional dispatch was used. No build, cache, download,
or background job was created. The retained files are research
deliverables and requested runner artifacts; there is no temporary
worktree or external scratch to clean up.
```

```text
UNIFORM LAST-NODE BIAS FOR MASS-CONSTRAINED ODD QUADRATURE

In the positive odd quadrature of odd/proof.txt, let q>r>=1, use
2r-1 distinct finite ages with minimum S and write W_r=sum_(k>=r)w_k.
The expansion
  y_r=x_r+log(W_r/w_r)/S+O(S^(-2))
holds uniformly without any restriction on age gaps, diameter or ratios.
It strengthens the clustered expansion in that draft. The same
positive lower bounds on physical weights and gaps are used.

Use the odd core of physical-fibre-proof.txt §1 with r-1 paired columns
and a singleton at z, for the present late list. Keep the actual late
vector F fixed along a parameter tau in [0,1]. Start at the original law.
Keep the locations x_k of the atoms k>r fixed, with weights (1-tau)w_k.
Solve for the first r-1 node locations, their weights p_j, and the
singleton location z, with the singleton weight always given by
  p=1-sum_(j<r)p_j-(1-tau)B,  B=sum_(k>r)w_k.
At tau=0 this is the true core with z=x_r and p=w_r. At any point in a
fixed separated neighborhood of the original core, p remains positive
uniformly for every tau. At tau=1 the resulting r-atom fit has mass one.

The exact core derivative matrix is A=J_0-V(z)e^T, where J_0 is the
uncorrected paired/singleton Jacobian and e extracts paired weights.
For u=J_0^(-1)V(z), the exceptional odd-source estimate in §1 gives
  |e^T u| <= C exp(-g S),    u_z = 1/[p(H-S)],
uniformly with H bounded. The last identity follows by representing
V(z) as the singleton value column A of that section and replacing
it by W'(z)-S W(z). The rank-one inversion gives
  (A^(-1)V(z))_z = 1/[p(H-S)(1-e^T u)].
The explicit tau derivative at fixed core is
  B V(z)-sum_(k>r) w_k V(x_k).
The solved tail contribution to the z derivative is
O(exp(-gS)/S) by the separated estimates and the rank-one inversion.
Uniformly, every paired weight and location speed is exponentially
small up to a power of S, and the z speed is O(1/S). Thus the
implicit branch stays in the fixed core neighborhood and continues
for all tau by the same elementary continuation as in §2. For r=1
the paired blocks and the rank-one correction are empty.

Integrate the paired weight bound to obtain
  p=w_r+tau B+O((1+S)^2 exp(-gS)).
Multiplication of the singleton tangent equation by S now yields
  S dz/dtau = B/(w_r+tau B)+O(1/S)
uniformly in tau and in all late lists. Integration gives
  S(z(1)-x_r)=log((w_r+B)/w_r)+O(1/S).
Uniqueness of the positive normalized r-atom representation follows
from the mass row and the 2r-1 distinct exponentials by the Chebyshev
support rank argument. Hence z(1)=y_r. The coefficient is strictly
positive when q>r. The limit is for true finite late data in the
original model and uses no rounding or compressed reference.
```

$\square$

## 129. Provenance and scope

The exact-policy comparison uses theorem 125.1 and the prior and physical model of §99. The Gaussian two-point test comes from §97. The fractional Radau rule comes from §122. The odd normalized quadrature uses the Chebyshev and even positive-fit antecedents of §§119 and 123. The singleton bias uses the weighted odd Jacobian of §125. The bounds retain arbitrary finite ages and a fixed node count. The risk result gives the sharp orders uniformly over all Gaussian scales, complementing the fixed exponential ranges of §97. [Requests #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943)

gaussian-and-budget-proof.txt SHA-256 `36ce4329cc08d37778704f085dce1a2eba0b1655238140805c0841f53936f8ed`.

proof.txt SHA-256 `7ed2a74ca7e73057a643a24c50c24aaa0dbbd887f165e6d23dad5ea2b6a8ce49`.

diameter-free-bias.txt SHA-256 `039b8d9bd36ddfe79606e883e04011620826f9514f591a93c75b070af3657a76`.

audit.txt SHA-256 `6890dde7961e20727a7c80e69013c6c8d9cbfd764d9cabbb0323cb3053931c18`.

## 追加锚（本行以下为增补区）
