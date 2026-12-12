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
