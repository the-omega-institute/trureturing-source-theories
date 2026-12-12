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
