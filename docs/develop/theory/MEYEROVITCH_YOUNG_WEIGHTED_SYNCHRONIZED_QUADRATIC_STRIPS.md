# Exact value on synchronized quadratic strips for Meyerovitch–Young Question 6.1

December 1, 2026. Standalone Theory source in `generic-v1` style. The
numbered claim and its proof give an ordinary mathematical result for
the supplied-certificate subclass of Question 6.1. The exact replay is
finite corroboration. The canonical Theory ledger records formal status.

## 1. The offline game and the certificate

Let $K=\mathbb Q(\sqrt2)$. Alice's graph $H$ is a finite primitive
directed multigraph with vertex set $A$. Bob has two states and all four
directed transitions, including loops. Alice chooses an entire $n$-edge
walk and Bob then minimizes its total cost over Bob walks with both
endpoints free. The cost when Alice uses $e$ and Bob goes from $i$ to $j$
is $f_i(e)+c\mathbf1_{i\ne j}$, with $f_i(e),c\in K$ and $c>0$.
Write $A_n$ for Alice's maximum of these minima and $V=\lim_n A_n/n$.

Given a spatial unit $h\in K_{>0}$, write $U=2c/h$,
$D_e=(f_0(e)-f_1(e))/h$ and $g_e=(f_0(e)+f_1(e))/2$. Assume $U\ge1$.
There is a supplied common advance $\alpha=a+b\sqrt2\in(0,1)$ with
$a,b\in\mathbb Q$ and $b>0$. Every edge with $|D_e|\le U$ satisfies
$D_e\in\mathbb Z+\alpha$. This includes edges with $|D_e|=U$ that
are feasible without clipping only at one endpoint. Edges with
$|D_e|>U$ have arbitrary $D_e,g_e\in K$ and remain in the game.

Let $R\theta=\{\theta+\alpha\}$ on the circle, where braces mean fractional
part. The active tracks at $\theta$ are $(v,j)$ with $v\in A$, $j\in
\mathbb Z$ and $0\le j+\theta\le U$. A no-clipping edge from this track
requires $0\le j+\theta+D_e\le U$. Its target track has Alice vertex
$\operatorname{dst}(e)$ and row $\lfloor j+\theta+D_e\rfloor$, at phase
$R\theta$. Let $M(\theta)$ be the corresponding max-plus matrix, whose
entries are the maximum $g_e$ among those original moves, or $-\infty$.
Put $C_0=\{0,\{U\}\}$ and $C_m=\bigcup_{i=0}^m R^{-i}C_0$.

A certificate is a supplied integer $L\ge1$ such that on every open
component of the complement of $C_L$, the $L$-step product of $M$ is
finite on the entire source-by-target rectangle and equals $u_i+v_j$
there. This is tested by a midpoint per cell and equality of all additive
rectangles. Active fibers and integer carries are constant on these cells.
Singleton phases use the literal closed guards.

## 2. Exact value

**Theorem 2.1 (Exact value under weighted synchronization).** Let $H$ be a finite primitive directed multigraph. In the offline game with complete two-state Bob and both endpoints free, let the costs be $f_i(e)+c\mathbf1_{i\ne j}$ over $K=\mathbb Q(\sqrt2)$ with $c>0$. Suppose a supplied $h>0$ in $K$ gives $U=2c/h\ge1$, and each $D_e=(f_0(e)-f_1(e))/h$ with $|D_e|\le U$ lies in $\mathbb Z+\alpha$ for a supplied $\alpha\in(0,1)\cap K$ with positive $\sqrt2$ coefficient. Suppose a supplied $L\ge1$ gives finite additive rank-one products of the closed no-clipping transfers on the full active rectangles of all open $L$-step itinerary cells.

Then a terminating algorithm over $K$ computes the original $V\in K$ and the free-start no-clipping rate $\mu=V_{\rm nc}$. It computes the sums of the circular jumps of the synchronized scalar reward in each class modulo $\mathbb Z+\mathbb Z\alpha$. Any nonzero class sum implies $V>\mu$. If every class sum vanishes, the algorithm computes, for every ordered pair of literal boundary labels $P,Q\in A\times\{0,U\}$, the supremum of reward minus $\mu$ times duration over segments from $P$ to $Q$ made of a no-clipping prefix and one strictly clipping edge. Then $V=\mu$ exactly when this finite graph of suprema has no positive cycle. In either strict case the algorithm computes a finite duration bound for simple reset cycles and the exact maximum rate of an actual repeatable cycle. Any prescribed initial Alice vertex has the same limiting value.

**Proof.** Fix an Alice word. If $s_i$ is the best Bob score ending in
state $i$, its successor in state $j$ is
$\min_i(s_i+f_i(e)+c\mathbf1_{i\ne j})$. Induction from $(0,0)$ gives
the original offline minimum as $\min(s_0,s_1)$ at the end. For
$z=(s_0-s_1+c)/h$ and $m=(s_0+s_1)/2$, taking the two minima gives

$$
z'=\operatorname{clip}_{[0,U]}(z+D_e),\qquad
m'-m=q_e(z)=g_e-\tfrac h2|z+D_e-z'|,\qquad
\min(s_0,s_1)=m-\tfrac12|hz-c|.
$$

Indeed the larger of $s_0+f_0(e),s_1+f_1(e)$ is reduced by its excess
over the smaller plus $c$. Equality at a boundary has zero overshoot
and belongs to the closed no-clipping dynamics. Strict overshoot resets
to the actual lower or upper boundary. The physical start is $U/2$.
A virtual start $z\in[0,U]$ lifts to two scores of mean zero at sup-norm
distance at most $c/2$ from the physical vector. Monotonicity and common
scalar equivariance make each update sup-norm nonexpansive. Thus the
physical minimum differs from the virtual total reward by at most $c$
on the same word.

The score spread is at most $c$ after any prefix, giving
$A_{n+m}\le A_n+A_m+c$. Subadditivity of $A_n+c$ gives the limit, which
is finite by the single-edge cost bounds. Primitivity supplies a common
connector length $J$ between all Alice vertex pairs. With $p_{\min}$
the smallest one-edge Bob cost, every such connector costs at least
$Jp_{\min}$. Concatenating words bounds their joint Bob minimum below by
the sum of separate minima. Prefixing a connector therefore transfers
the limiting value to any prescribed Alice start. Closing a virtual
word of length $n$ and reward $Q$ by a connector and repeating gives
the physical lower rate $(Q-c+Jp_{\min})/(n+J)$. A cycle that repeats
both its Alice vertex and virtual position gives lower rate $Q/n$
directly, since the comparison loss over the entire repetition is
bounded by $c$.

*Synchronization and the mean.* Closed guards and max-plus multiplication
preserve the weights and durations of the corresponding original paths.
Normalize the all-zero active row after the preceding $L$ moves by
subtracting its maximum. The resulting profile $p(\theta)$ is the same
for every nonempty incoming row after that window, by the outer-sum
form of the product. Grouping an $L+1$ step product by its first or last
$L$ factors gives

$$
p(\theta)M(\theta)=\rho(\theta)+p(R\theta),\qquad
\mu=\int_0^1\rho(\theta)\,d\theta .
$$

Here $\rho$ is the maximum of the row on the left. Both $p$ and $\rho$
have finitely many open-cell values in $K$, on the cuts
$C=\bigcup_{i=-L}^1 R^{-i}C_0$. Summing interval lengths times values
computes $\mu$ in $K$. To see uniform convergence of scalar orbit
averages, for a convergent denominator $q$ compare $q$ rotation points
to the translated rational grid of mesh $1/q$. The displacement is less
than $1/q$, so each interval count differs from $q$ times its length
by a bounded amount, uniformly in the starting point and $q$. Divide
long sums into blocks of a fixed large such $q$ and a bounded remainder.

On each nonexceptional stretch, the maximum reward after its first
$L$ steps accumulates by the scalar identity. The first $L$ rewards
are uniformly bounded. A literal orbit meets each point of $C_0$ at
most once. Excising the edges adjacent to those visits leaves a
uniformly bounded number of stretches with the same estimate. Hence
the maximum $A_n^{\rm nc}$ over all real starts has
$A_n^{\rm nc}/n\to\mu$, with a uniform upper estimate. For the lower
bound the free zero row dominates the normalized row on any generic
orbit, so it realizes at least the scalar sum. Tight predecessors for
each finite horizon also give an infinite tight path by finite branching.
Its reward differs from the scalar sum by bounded profile terms.
Physical comparison gives $V\ge\mu$. The exact finite computation of
$A_n^{\rm nc}$ takes the maximum over midpoints and the literal cuts
of $C_n$. In particular, a word with only a single feasible initial
position is retained.

*Nonzero jump sums.* Set $F=\rho-\mu$ off the cuts. In a rotation
class write each cut as $d+j\alpha\bmod1$ with jump $J_j$. The index
$j$ is unique and is found by dividing the irrational coefficient of
the difference by $b$, testing integrality, then testing that the
rational remainder after subtracting $j\alpha$ is integral. For a class
with nonzero sum $S$ and index span $w$, the sum
$S_qF=\sum_{t=0}^{q-1}F\circ R^t$ has at least $q-w$ jumps of size
$S$ for $q>w$. The corresponding translated cut indices contain all
original class indices in their $q$-term window. Different classes
cannot cancel these jumps.

Clear denominators in the cut representatives and $\alpha$ by a
fixed integer $D$. A nonzero shortest circular difference $d'$ of
two translated cuts belongs to $D^{-1}\mathbb Z[\sqrt2]$, with
$|d'|\le1/2$ and irrational coefficient $O(q)$. The conjugate therefore
has absolute value $O(q)$, while the absolute norm is at least
$D^{-2}$. The cuts are separated by at least $\eta/q$ for some
fixed $\eta>0$. At each of the $q-w$ jumps, an adjacent interval has
$|S_qF|\ge |S|/2$. Each interval is charged at most twice. This gives
a uniform positive lower bound on the $L^1$ norm for large $q$.

If positive prefix sums were essentially uniformly bounded,
$B=\sup_{n\ge0} S_nF$ would be a bounded measurable function. It
satisfies $B\ge F+B\circ R$, with equality almost everywhere by
integration and invariance. Thus $S_qF=B-B\circ R^q$ tends to zero
in $L^1$ along convergent denominators, by continuity of translations
in $L^1$. The jump bound contradicts this. Arbitrarily large positive
prefix sums therefore occur on open itinerary cells. The free zero
row yields a no-clipping word with at least that excess over $n\mu$.
Enumerate such finite words until the connector lower rate is
$L_0>\mu$. The unbounded excess proves termination of this search.

*Zero jump sums and literal resets.* For each class put
$d_j=\sum_{k\ge j}J_k$. These tails have finite support when the
class sum is zero. Prescribe jumps $d_j$ on a periodic piecewise
affine function $u$ with common slope $-\sum_j d_j$, summing over
all classes. The slope ensures periodicity. The jumps of
$u-u\circ R$ equal those of $F$ and its slope is zero off the
cuts. Its mean is zero, so $F=u-u\circ R$ on open cells. All
affine coefficients can be taken in $K$. The scalar identity and
the finite exceptional-step estimate now bound centered no-clipping
reward uniformly above.

For a literal label $P=(v,z_P)$, initialize a row at its single
track with score zero. Refine $C$ by the jumps of $u$, their
$R^{-1}$ shifts and the reset guard cuts $\{-D_e\}$ and
$\{U-D_e\}$. Each refined cut is visited at most once by the seed
orbit, at an exactly calculable nonnegative index if it is visited.
Let $N$ be one plus the last such index plus $L$, using last index
$-1$ if there is no hit. Enumerate exact no-clipping row updates and
all strict exits at prefix lengths $0$ through $N-1$. If the row
at $N$ is empty there are no later segments. Otherwise synchronization
gives the exact score on track $i$ at length $n\ge N$ as
$n\mu+B_P-u(\theta_n)+p_i(\theta_n)$, where
$B_P=\max_i\mathrm{score}_N(i)-N\mu+u(\theta_N)$ and
$\theta_n=R^n\{z_P\}$. This seed constant incorporates all literal
startup effects.

For each eligible strict exit $e$ to $Q$ from track $i=(v,j)$, the
centered reward at actual duration $n+1$ is

$$
B_P-u(\theta_n)+p_i(\theta_n)+g_e-\mu
             -\tfrac h2|j+\theta_n+D_e-z_Q|.
$$

On each open refined cell the overshoot sign is fixed and this
expression is affine in phase. The seed's tail is dense and all
active tracks are available there. Its supremum on the cell is
the larger of the two one-sided limits, evaluated using the
formula from inside that cell. A zero-overshoot limit uses the strict
side for the supremum and the literal contact remains a no-clipping
move. The maximum of these limits and the finite prefix records is
the exact supremum $E(P,Q)$ in $K$, or $-\infty$ if there is no
segment.

A positive simple cycle of $E$-weights supplies real segments:
for each edge take a segment within the total surplus divided by
twice the cycle length of its supremum. Literal enumeration finds
these witnesses. Concatenate at the boundary labels and repeat to
obtain a lower rate $L_0>\mu$. If there is no positive cycle, every
reset chain has bounded centered reward, since cycles of nonpositive
weight can be deleted, leaving at most $2|A|-1$ edges. The first
piece up to a reset and the last no-clipping suffix have bounded
centered reward as well. Thus $V\le\mu$, proving the equality test.

*Finite exact search above the mean.* With either strict lower
bound $L_0>\mu$, enumerate closed horizons until
$B_0=A_m^{\rm nc}/m<L_0$. Put $G=\max_e g_e$ and
$C_1=m(G-B_0)$. A segment of duration $d$ has reward at most
$dB_0+C_1$, by dividing its no-clipping prefix into $m$-step
blocks and bounding its remainder, including the strict reset,
by $G$ per edge. The same bound holds for the two pieces outside
the reset chain. A simple reset cycle of rate at least $L_0$
therefore has total duration at most
$\lfloor 2|A|C_1/(L_0-B_0)\rfloor$. For each seed enumerate
literal segments up to this bound, keeping the best realized
reward per ordered label pair and exact duration. Combine the
records on simple cycles with total duration within the bound.

Applying the same estimate at $(B_0+L_0)/2$ shows that only
finitely many duration records can contribute to cycles above
that intermediate rate. If no cycle reached $L_0$, their
maximum and the intermediate rate would bound all simple cycles
by some $r<L_0$. Decomposing any reset chain into those cycles
and a bounded number of residual segments would give total
reward at most $nr+O(1)$, contradicting the lower bound.
The bounded search consequently has a realized maximum at
least $L_0$. Cycle decomposition gives the matching global upper
bound at that maximum and repeating a realizing cycle gives
the lower bound. All finite comparisons, phase cuts, floors and
ratios used by the algorithm are exact in the ordered quadratic
field. $\square$

## 3. Examples and certificate boundary

For all examples in the table take $h=1$ and recover $f_0,f_1$ as
$g_e\pm D_e/2$. Put $\alpha=\sqrt2-1$ unless otherwise indicated.
In the two-vertex examples the two displacements $\alpha,\alpha-1$
occur on every ordered pair. The affine family has $U=3/2$, $L=2$
and $g_e=2+tD_e$. The first non-affine family has $U=1$, $L=3$ and
reward matrices $k[[-2,0],[-2,1]]$ and $k[[0,-2],[0,-2]]$, with
rows indexing the source. The non-affine tie replaces these
matrices by $D_e/4+[[0,0],[-1,1/8]]$ and
$D_e/4+[[0,-1],[0,-1]]$, adding the scalar to each entry.

| Fixture | $\mu$ | $V$ | Exact diagnostic |
| --- | --- | --- | --- |
| Affine $t=1/4$ | $2$ | $2$ | Zero cycle supremum with strictly losing actual reset cycles |
| Affine $t=1/2$ | $2$ | $2$ | Attained upper reset tie |
| Affine $t=1$ | $2$ | $(3+\sqrt2)/2$ | Positive reset cycle, duration cap $93$ |
| Non-affine $k=1/32$ | $(3-2\sqrt2)/32$ | $(3-2\sqrt2)/32$ | Zero cycle supremum with strictly losing actual reset cycles |
| Non-affine $k=1/2$ | $(3-2\sqrt2)/2$ | $(2-\sqrt2)/2$ | Same supports, positive reset cycle, duration cap $93$ |
| Non-affine tie | $(3-2\sqrt2)/8$ | $(3-2\sqrt2)/8$ | Literal upper-loop reset attains the tie |
| Three loops with advance coefficient $3$ | $3-2\sqrt2$ | $(5-3\sqrt2)/2$ | Class sums $-1,1$, duration cap $88$ |
| Endpoint-only and reset-only edges | $0$ | $0$ | The literal contact raises the one-edge closed maximum |

For affine $t=1/4$, the reward is at most $2+(z'-z)/4$ with strict
inequality at every overshoot. For any periodic word of length $n$,
its nonzero total displacement forces mean absolute overshoot per
period at least $|\sum_e D_e|$ in the long run. Its rate is at most
$2-|\sum_eD_e|/(4n)<2$. From the physical start one can instead
follow the irrational rotation in $[0,1)$, attaining rate $2$ and
giving infinitely many distinct physical score differences.

For $k=1/32$, the largest cycle mean of the original $g$-weights
is $k>\mu$. The two single-letter loops of weights $k$ at
$D_e=\alpha$ and $0$ at $D_e=\alpha-1$ force respectively
$t\ge2k$ and $t\le\mu/(1-\alpha)$ in any bound
$g_e\le\mu+tD_e+\phi(\operatorname{src}e)-\phi(\operatorname{dst}e)$.
These inequalities are incompatible. In order $(A,0),(A,1),(B,0),(B,1)$
the cap matrix scaled by $32$ has rows
$(0,-2,-2,1),(-1,-3,-3,0),(1,-1,-1,2),(-1,-3,-3,0)$.
The scaled boundary potential $(1,0,2,0)$ bounds each entry by
source minus target. To check strict loss for actual reset cycles,
write $O$ for total absolute overshoot. A positive $a$-edge
immediately after a $b$-edge can be charged to that preceding
edge, so common reward is at most $k(\#aa+1)$, with letters for
$\alpha,\alpha-1$. The adjacent pair difference $\#aa-\#bb$
differs from $\#a-\#b$ by at most one. Also
$|\alpha n-\#b|\le1+O$ and $\#bb\le O/(1-2\alpha)$.
Hence clipped reward is at most
$n\mu+4k-(1/2-2k-k/(1-2\alpha))O$, with positive coefficient
of the loss. Repeating a strict-reset cycle forces rate below
$\mu$. The physical rotation in $[0,1)$ gives infinitely many
distinct score differences. The non-affine tie also has
$V<\lambda=(2\sqrt2-1)/8$, where $\lambda$ is the largest
cycle mean of $g$.

The three-loop input has $U=\sqrt2$, $L=4$, advance
$a_3=3\sqrt2-4$ and $(D_e,g_e)$ equal to
$(a_3-1,0),(a_3,0),(a_3+1,1)$. Its positive loop is available
in the open phase interval $(0,\sqrt2-1-a_3)$ and each such
bonus can be collected by returning to row zero on the next
step. The two jumps are in distinct rotation classes. The contact
control has one vertex, $U=\sqrt2$, $L=4$, and displacements
$\alpha-1,\alpha,\sqrt2$ with rewards $D_e/4$, together with a
reset-only loop of displacement $-5/2-2\sqrt2$ and reward $-1$.

Full Boolean support alone is insufficient for the certificate.
For the affine $t=1/4$ input, subtract $1$ from the reward of every
edge changing Alice vertex. The two-step products keep all their
generic support but have a nonzero additive minor. The supported
theorem uses the full weighted rectangle on open cells and literal
closed inequalities at singleton phases. To see why a literal head
admits arbitrarily long no-clipping prefixes, approach its position
by generic positions. For each fixed horizon extract a constant
word along a subsequence and pass to the limit in the closed guards.
Both the
proof and the replay allow positive fractional coefficients of
$\sqrt2$, arbitrary quadratic widths, and reset-only displacements
outside the common class. Searching over $L$ terminates on positive
certificate instances. The unrestricted Question 6.1 is outside
the resulting claim.

## 4. Sources and exact reproduction

- *Literature-attested.* Tom Meyerovitch and Aidan Young, *Rationality
  and computability of the covering radius for sofic shifts*,
  arXiv:2603.21449v1, §4 Eq. (6) and §6 Question 6.1 supply the
  offline value and the exact computation question.
  [Eq. (6)](https://arxiv.org/html/2603.21449v1#S4.E6) ·
  [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)
- *Repo-derived background.* *Closed survival for quadratic vector
  step skews*, Prop. 2.1 and §§3–6, supplies cut classes, the
  piecewise affine transfer construction and closed-lift context.
  The pinned source is commit `ff613f80c9458fd379b983cd6956da2937ea05b7`,
  SHA-256 `058854b5fbafd783c93e8daee2405ede07913c9dfc77c2957e5770aad69adf81`.
  [Pinned Theory source](https://github.com/the-omega-institute/trureturing-source-theories/blob/ff613f80c9458fd379b983cd6956da2937ea05b7/docs/develop/theory/MEYEROVITCH_YOUNG_QUADRATIC_VECTOR_STEP_SKEW.md)
- *Repo-derived result.* Theorem 2.1 and the examples come from
  the December 1 weighted-strip proof `proof.txt`, SHA-256
  `b9bdf9b1b7a6e0bd6799025e9f09db68c40ed5f82ef8167ebe040013f3f5aa74`.
  The three-loop construction comes from the companion
  `q61-nonzero-jump-class-20261201/proof.txt`, SHA-256
  `2d3472b4c85a0852939938f10cfe0e74e9369df2b038051c591cc00375c772c3`.
  The weighted-strip architecture and exact-test reviews approved
  this scope. The quality review found a constructor defect in the
  replay's handling of single-pass iterables. The proof bytes and
  theorem hypotheses were preserved in the repair.

Run `python3 -B -u replay.py` from the directory containing
`replay.py`. The fixed standard-library script has SHA-256
`206ff78381fa8e6cbef921b4f24a4ded34573d85fe2f0690f77b4a2cc3b8d236`.
Python 3.9.6 reproduced the eight rows and performed 13,620 exact
Alice-word and initial-lift comparisons through horizon four.
Each comparison enumerates every complete Bob walk and checks both
endpoint costs. The two strict-witness searches give
$(3-\sqrt2)/10$ from a cap cycle and $(1+2\sqrt2)/20$ from a
generic rotation word with a connector. Exact replay output is
`exact-replay.log` alongside this manuscript, SHA-256
`f683104a3982b46de14eb82c830e7daf81d3cdbabc13ecdedae3c02273287dda`.

The iterator check uses $U=h=L=1$ and one vertex with two loops of
zero common reward, at $\alpha=\sqrt2-1$ and $\alpha-1$. The list
and one-shot iterator agree on the materialized edges, guard cuts,
gain and fee extrema, mean, and full solve result. Both give
$V=\mu=0$. A separate exact audit checked the reset search without
a profitable one-edge self-loop. Take two Alice vertices,
$U=3/2+\sqrt2/10$, $h=2/3$, $\alpha=\sqrt2/2$ and $L=1$.
Every ordered vertex pair has the displacements
$\alpha-2,\alpha-1,\alpha$ with zero common reward. Add reset-only
edges $0\to1$ of displacement $U+1$ and $1\to0$ of displacement
$-U-1$, each of reward $1$. The literal alternating resets give
rate $2/3$, an upper bound edge by edge, and the original
offline minimum on the alternating word from the physical center
is $2n/3-c$. Here $\mu=0$ and $V=2/3$. The exact audit checked
physical horizons through $16$ via the two endpoint-score recurrence.

## 5. Exact values from a single rank-one factor with variable support

**定理 5.1 (Open-itinerary rank-one certificate).** In the original offline game, let Alice be any finite primitive directed multigraph and Bob complete on two states. The payoff matrices have entries in $K=\mathbb Q(\sqrt2)$, and both Bob endpoints are free. Suppose every nonconstant uncut branch is a translation on its closed guard, with shift in $L(\alpha+\mathbb Z)$ for supplied $L>0$ in $K$ and irrational $\alpha\in K\cap(0,1)$. Treat each constant branch as a reset. Uncut rewards are arbitrary elements of $K$. If one open phase itinerary gives a nonempty max-plus product that is additive rank one on its rectangular support, then the value and eventual periodic attainment are computable. The algorithm also terminates automatically for single-vertex Alice when a supplied invariant interval containing the zero score difference has width less than $2L$.

*Proof.* Use the exact two-state score-difference recurrence of the assignment-threshold continuation §63. Write $x=x_{\min}+L(k+t)$ with bounded integer heights $k$, and record Alice vertices and heights as tracks. The actual closed no-clipping transfer $M(t)$ uses the maximum uncut gain over eligible edges between each pair of tracks. Every uncut move induces the same rotation $R(t)=\{t+\alpha\}$, and the transfer is constant on each open phase cell. Literal cut values are evaluated separately.

The rotation word is effectively uniformly recurrent on its open factors. Its Boolean support products decide whether an empty-support generic factor exists, by the monadic second-order criterion of Muchnik, Pritykin and Semenov. An empty factor recurs on every generic tail. Any infinite closed-guard uncut path eventually avoids the finite set of cuts, so a uniformly recurring empty factor precludes it. Compactness gives bounded uncut lifespan in that branch. Exact closed phase tests find a lifespan bound. The finitely many reset outputs then yield a finite score graph and an exact cycle-mean calculation.

In the unbounded branch every generic product is nonempty. A rank-one matrix has entries $P_{ij}=a_i+b_j$ with $-\infty$ allowed for missing rows and columns. Its product with matrices $C,D$ on either side has entries

$$
(CPD)_{ij}=\max_k(C_{ik}+a_k)+\max_l(b_l+D_{lj}).
$$

The certified factor occurs inside every sufficiently long generic product by uniform recurrence. Hence every such product is rank one on its own support. With one Alice vertex and width less than $2L$, there is an open phase interval with at most one available height. A generic product of two steps through that interval has at most one intermediate track. Nonemptiness gives the required rank-one factor.

Normalize the all-zero row after the preceding $N$ transfers, for a common effective rank-one length $N$, to obtain a row $p(t)$ of maximum zero. Every surviving row through that product has the same normalized shape. Comparing the $N+1$ product with its last $N$ factors therefore gives

$$
p(t) M(t)=\rho(t)+p(Rt).
$$

The shape $p$, including its support, and the scalar reward $\rho$ have finite open-cell data. The mean $\mu=\int\rho$ belongs to $K$. Uniform rotation averages, a bounded startup of $N$ steps on each generic stretch, and finitely many literal cut hits give the uniform no-clipping asymptotics $U_n/n\to\mu$. Here $U_n$ is the best no-clipping reward over physical words and virtual starts. Each $U_n$ is computable on the finite open cells and at all closed singleton phases. The bounded comparison to actual zero-start free-endpoint minima gives $V\ge\mu$.

Apply the scalar jump argument of Theorem 2.1 to $\rho-\mu$. An unbalanced orbit-class jump sum gives unbounded positive centered sums, hence a witnessed physical rate above $\mu$ after a bounded primitive connector. With balanced jumps there is a field-valued piecewise-affine primitive $u$ with $\rho-\mu=u-u\circ R$ off the cuts. For each fixed reset seed, explicitly simulate through its last exceptional cut hit plus $N$ steps. A surviving row thereafter has best reward $n\mu+C-u(t_n)+p_i(t_n)$ on each supported track $i$. Combine that reward only with the actual strict final resets available on the track. The centered first-reset gains are affine on their eligible open cells. Density computes their exact suprema from the one-sided limits. The finite prefix and constant affine pieces determine attainment.

At matching reset profiles the computed suprema can be independently approximated by actual returns. A positive-total cycle gives a witnessed rate $r_0>\mu$. Without one, cycle deletion and the uniform upper bound on centered no-clipping reward give $V=\mu$. A zero-total cycle using attained arcs is exactly the criterion for eventual periodic attainment at that value. Every eventually periodic word needs infinitely many resets because an uncut period has irrational phase advance.

With a witnessed $r_0>\mu$, find a horizon $m$ with $U_m/m<r_0$. Splitting actual returns into no-clipping blocks of this length and a bounded remainder gives a finite duration cutoff for every simple reset cycle above an intermediate rate. The enumerated maximum is attained and equals $V$, by cycle deletion with bounded initial and terminal pieces. All rewards use actual elapsed edges. $\square$ [Full proof](../q61-weighted-one-factor-20261204/proof.txt)

**Example 5.2.** For $\alpha=\sqrt2-1$ and $L=1$, take one Alice vertex and shifts $\alpha-1,\alpha,\alpha+1$ with uncut rewards $0,0,1$. Clip the three translated scores to $[0,3/2]$, $[0,1]$, and $[0,10/7]$, respectively. These are three actual payoff matrices with distinct clipping widths. All three have open uncut guards, and open upper targets at phases in $(0,1/10)$ are absent from every positive-length uncut product. The highest shift can be used without clipping at every visit to $[0,10/7-\sqrt2]$, using the negative shift on the next step to return to the lower height. The exact no-clipping rate is $10/7-\sqrt2$. The clipping reward inequality gives the full value $(2-\sqrt2)/2$, attained by repeating the highest shift. [Exact matrices and calculation](../q61-weighted-one-factor-20261204/proof.txt)

The unrestricted finite alphabets of Question 6.1 remain open. [Meyerovitch–Young, v1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) · [Muchnik–Pritykin–Semenov](https://arxiv.org/abs/0903.5316v1)

## 追加锚（本行以下为增补区）

## 6. Exact values with finitely many normalized weighted rows

**定理 6.1 (Finite normalized-row certificate).** Let $K=\mathbb Q(\sqrt2)$. In the original offline game let Alice be a finite primitive directed multigraph, let Bob be complete on two states with both endpoints free, and let every edge payoff matrix have entries in $K$. Supply a bounded closed invariant score-difference interval $X$ containing $0$, with endpoints in $K$. Suppose every nonconstant uncut branch is a translation $x\mapsto x+\kappa_e$ on its literal closed guard, with constant mean gain $\tau_e\in K$, and

$$
\kappa_e\in L(\alpha+\mathbb Z),\qquad
L\in K_{>0},\qquad \alpha\in K\cap(0,1)\setminus\mathbb Q.
$$

Every constant branch is a reset. A nonconstant branch resets precisely on the strict sides outside its closed uncut guard. Reset gains are the actual piecewise-affine mean increments of the physical min-plus recurrence. No affine relation between the uncut rewards and displacements is assumed.

Write $x=x_{\min}+L(k+t)$, $0\le t<1$, with finitely many Alice-vertex/height tracks covering $X$. The max-plus uncut transfer $M(t)$ records the best eligible uncut reward between tracks. Invalid source and target tracks have no entries. Its generic matrices are its values on the open cells cut by physical validity, guard, carry and reset-opportunity boundaries. A generic factor is realized on a nonempty open rotation itinerary. At singleton cuts use all literal closed choices. Let $Y$ consist of all post-reset vertex/phase profiles and all zero-start profiles. A supplied certificate is a finite set $P$ of rows over $K\cup\{-\infty\}$, each live row normalized to maximum $0$, which contains the dead row and every singleton zero row, is closed under normalized multiplication by every generic matrix, and contains the normalized row obtained from each seed in $Y$ by literal simulation just past its last physical cut hit (at time $0$ if there is no hit). Each condition is effectively checkable.

Under this certificate a terminating exact algorithm computes the offline value $V\in K$ and decides whether an eventually periodic Alice word attains $V$. Both conclusions hold for any prescribed initial Alice vertex. Enumerating the closure of the indicated seed rows finds such a certificate whenever that closure is finite. A generic additive rank-one factor is not required.

*Proof.* The two-score recurrence gives the stated transfers and the actual reset gains. Sup-norm nonexpansiveness compares a virtual phase start with the physical zero start at bounded total cost, uniformly in the entire word. A common-length primitive Alice connector transfers lower bounds and repeating words to a prescribed start, again at bounded cost.

First decide Boolean mortality by the effective uniformly recurrent rotation word and its finite Boolean product automaton, using Muchnik–Pritykin–Semenov's MSO criterion. An empty generic factor recurs on every cut-free tail. Each orbit hits each cut at most once, so no infinite literal closed-guard path can survive such a factor. Closed guards and compactness turn arbitrarily long literal paths, including endpoint-only ones, into an infinite path. Thus this is exactly the bounded-lifespan case. Searching literal closed horizons finds a bound. The resulting finite physical score graph gives an exact cycle mean and an attaining period.

Otherwise use the minimum-rank construction of assignment-threshold continuation Theorem 65.1 on the finite transformations of $P$. For an effective $N\ge1$, the image $F(t)$ under the preceding $N$ transfers has constant cardinality, and the next transfer bijects successive fibres. The dead row is fixed. Live fibres have physically valid support, computed separately on each chart. Ordering these live rows gives an aperiodic interval exchange projecting to $t\mapsto\{t+\alpha\}$. All lengths and translations lie in $K$. Exact rotation congruences compute its connections and components. Boshernitzan's component and rank-two theorems give unique ergodicity on each component. Integrating the scalar normalization reward $\rho$ gives component means $c_D\in K$. Set $c=\max_D c_D$.

For uniform open-itinerary averages, take the compact closure of regular bi-infinite codes, keeping separate one-sided boundary codes and recording the base partition at $0$ and $1-\alpha$. Arbitrarily fine pullbacks of that cut define a continuous projection to the base rotation. Every invariant coding measure has Lebesgue marginal and hence gives zero mass over projected boundary orbits. Off them it reconstructs the uniquely ergodic component exchange. Uniform cylinder-weight averages follow. Bounded startup and finitely many literal cut hits consequently give $U_n/n\to c$, where $U_n$ is the exactly computable largest virtual uncut gain of length $n$. Physical comparison and a connector give $V\ge c$.

At $V=c$, the physical Bellman potential $h_v(x)$, the supremum of virtual gain minus $c$ times duration, is bounded by closing each word with a connector. It is $1/2$-Lipschitz by nonexpansiveness. On a live chart define

$$
H(t,p)=\max_{i\in\operatorname{supp}p}\bigl(p_i+h_{v_i}(x_i(t))\bigr).
$$

It satisfies $H\ge\rho-c+H\circ T$. On a component of mean $c$, the nonnegative slack integrates to zero. Equality holds on open transition cells. Differentiation and ergodicity make the derivative constant almost everywhere on the component. Thus $H$ is affine on each chart.

This gives a finite necessary and sufficient linear system with bounded seed values, affine critical-chart values, regular Bellman inequalities and the actual reset inequalities

$$
H(t,p)\ge p_i+g_e(x_i(t))-c+H_b
$$

on eligible supported tracks. Here $g_e$ is the piecewise-affine gain of the physical reset. Split at every formula or eligibility change and test one-sided endpoint limits. An excluded clipping contact supplies a limiting inequality, never an actual reset witness. Literal exceptional returns are simulated from each seed through its last physical or auxiliary cut hit and stabilization. Noncritical tails have uniform drift strictly below $c$, giving an effective cutoff beyond which return inequalities hold strictly. Critical tails telescope the affine inequalities. Necessity follows from $h$. Conversely, the inequalities bound every reset chain and final uncut suffix by $nc+O(1)$. All coefficients lie in $K$. Exact linear elimination decides feasibility and supplies a $K$-valued solution whenever feasible.

If infeasible, $V>c$. Enumerate words with connectors until a certified lower rate $r_0>c$ is found, then find $m$ with $U_m/m<r_0$. The no-clipping block bound gives a finite duration cutoff for simple reset cycles above an intermediate rate. Exact enumeration and cycle deletion yield an attained maximum equal to $V$, in $K$. At equality, regular inequalities on critical components are equalities even for the chosen feasible solution. Enumerate finite exceptions and noncritical possibilities to check tight returns. On eligible open pieces an affine nonnegative final slack vanishes at an interior point exactly when it is identically zero. Density then gives an actual return. Endpoint-only zeros require literal hits. A directed cycle of attained tight returns is exactly the criterion for periodic attainment. Every eventually periodic optimizer must reset, since an uncut period has nonzero irrational displacement. Conversely a literal return cycle repeats virtually, and a connector followed by physical nonexpansiveness transfers its rate to any prescribed Alice start without requiring exact physical reachability of its phase. $\square$ [Full proof](../q61-finite-weighted-rows-20261204/proof.txt)

**Example 6.2 (Two vertices, branching literal seeds, no generic rank-one factor).** Put $\alpha=\sqrt2-1$, $L=1$, $\beta=1/20$, and $X=[0,3/2]$. At each Alice vertex $a,b$ use the following shift, uncut reward and closed input guard:

$$
(\alpha-1,0,[1-\alpha,3/2]),\quad
(\alpha,0,[\beta,1-\alpha]),\quad
(\alpha+1,1,[0,\beta]).
$$

The negative-shift edge stays at its vertex. The middle- and high-shift edges change vertex. For $(\kappa,\tau,[l,u])$ the physical payoff matrix is

$$
\begin{pmatrix}
\tau+\kappa/2&\tau-\kappa/2-l\\
\tau+\kappa/2+u&\tau-\kappa/2
\end{pmatrix}.
$$

At each vertex add a reset loop with two identical rows $(-1+\beta/2,-1-\beta/2)$, of constant output $\beta$. Retain the literal clipping sides of every nonconstant edge. Alice and Bob are primitive. The uncut rewards are nonaffine in displacement even after a vertex coboundary. The negative loops together with the two middle edges force both the common drift and displacement coefficient to vanish, contradicting the total reward of the two high edges.

Every generic uncut step is deterministic on legal tracks and commutes with exchanging the two vertex colors. Starting at a common legal height at the two colors therefore gives, through every generic itinerary, two singleton output rows at distinct colors. The support is nonrectangular, so no nonempty generic product is additive rank one on rectangular support. At the literal phase $t=\beta$, however, middle and high choices give two heights with gains $0,1$. At $t=\beta+\alpha$, the middle edge from the low height and the negative edge from the high height land at common lower height $\beta+2\alpha$, at distinct vertices with normalized gains $-1,0$. The later orbit avoids all literal cuts, and both colors persist under subsequent generic dynamics.

The finite-row certificate includes these branching literal prefixes from every reset and zero seed. For $0<t<\beta$, the two-height generic map swaps heights, changing color only on the low-to-high edge. Its normalized fourth power is the identity. For $\beta<t<1/2$, it merges heights. Other generic cells have at most one source height. Once all supported tracks have a common height, both colors undergo the same permutation and reward, preserving their normalized difference. Thus a finite seed list has finite generic closure, without restricting the seed support to one vertex. The exact replay finds 13 certificate rows and checks all 52 generic transitions. It also compares all 2,728 legal Alice words of lengths one through five with 149,792 independently enumerated free-endpoint Bob walks.

The generic uncut reward counts visits of the base rotation to $(0,\beta)$, up to bounded startup, so $c=\beta$. Put $\lambda=(1-\alpha)/2$. The actual physical gain on every edge satisfies

$$
g_e(x)\le\lambda+\tfrac12(x'-x).
$$

For uncut edges this follows from $\tau_e\le\lambda+\kappa_e/2$. Strict clipping subtracts half the absolute overshoot and preserves the bound. For the reset loop use its actual gain $-1-|x|/2$ and $x'=\beta$. Alternating the two largest-shift edges reaches the upper clipping output and then has gain $\lambda$ at every step. Hence $V=(2-\sqrt2)/2$, attained by this period from either prescribed Alice start. [Full fixture and replay checks, §7](../q61-finite-weighted-rows-20261204/proof.txt)

Theorem 6.1 is a December 4, 2026 repo-derived certificate result. The literature supplies the offline question (Meyerovitch–Young, arXiv:2603.21449v1, Eq. (6) and Q6.1), the MSO criterion (Muchnik–Pritykin–Semenov, arXiv:0903.5316v1, Theorem 3.1.6), and the interval-exchange results (Boshernitzan, Theorem 1.1 and Theorems 2.16–2.17). The proof's recorded background pins are Theory `b2517d4333b0314a74b390a72ea98634589a87fe`, assignment-threshold §§20 and 63–65 and weighted strips §5, and main `2b6792e9565f8e60bdc9564488b12851bfe855f5`, `D5/S3/Combinatorics/Graph/Walks/MeyerovitchYoungQ61Complete.lean`. These are source references, not a claim of Lean verification of Theorem 6.1. Example 6.2's finite replay is corroboration of its physical formulas, not a replacement for the proof. The unrestricted Question 6.1 remains open. [Meyerovitch–Young v1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) · [Muchnik–Pritykin–Semenov](https://arxiv.org/abs/0903.5316v1) · [Boshernitzan](https://doi.org/10.1017/S0143385700004521)

## 追加锚（本行以下为增补区）

## 7. Finite weighted rows along realizable rotation itineraries

This append extends Theorem 6.1 at Theory commit `2029fc773ee70d4df4a16f5853634029a4d1bcb9`. It weakens the finite-row hypothesis while retaining the physical hypotheses, exact value conclusion and eventual-periodic attainment decision.

**定理 7.1 (Admissible finite normalized rows).** Retain the physical hypotheses and notation of Theorem 6.1, including $K=\mathbb Q(\sqrt2)$, the bounded invariant interval $X$, complete two-state Bob with free endpoints, primitive Alice, and the common irrational rotation $R(t)=\{t+\alpha\}$. In the case of unbounded uncut lifespan, require finiteness only of the union of the following normalized rows:

1. Rows obtained from each singleton zero row by every prefix of every realizable open rotation factor of the generic transfer matrices.
2. Rows obtained from each genuine reset or zero seed by its literal uncut prefix through its last physical phase cut, followed by prefixes of that seed's own exact forward generic tail.

Here a tail begins immediately after the last literal cut step, or at time zero if there is no cut hit. The row at its start retains every literal closed-guard choice and its relative weight. It need not be a singleton. The fixed tails in the second condition are not allowed arbitrary continuations from other phases.

Under this hypothesis a terminating exact algorithm computes the original offline value $V\in K$ and decides whether an eventually periodic Alice word attains it, for any prescribed initial Alice vertex. There is an effective finite certificate for the hypothesis, and enumeration finds one whenever the indicated union is finite. Bounded uncut lifespan requires no finite-row hypothesis. No generic additive rank-one factor is required.

*Proof.* Use the finite physical phase partition of §6. It includes validity and closed-guard endpoints, the origin and carry boundary, and changes in reset opportunity or formula. All cuts lie in $K$. For a seed phase $t_a\in K$, a hit of a cut $d\in K$ solves

$$
n\alpha=d-t_a+m,\qquad n\in\mathbb Z_{\ge0},\quad m\in\mathbb Z.
$$

Writing $\alpha=a+b\sqrt2$ with $b\ne0$, comparison of the irrational coefficients determines the sole possible $n$. Its nonnegative integrality and the rational congruence are then checked exactly. Thus every seed has an effectively known finite literal prefix. This computation uses actual physical cuts, not a convention assigning a tied physical move to one adjacent open cell.

Choose a candidate finite set $P$ of normalized rows over $K\cup\{-\infty\}$. Include every singleton zero row, the dead row, and the literal tail-start row of each genuine seed. For each generic matrix form a total transformation of $P\cup\{\mathsf{overflow}\}$. Compute the exact normalized product. A dead product goes to the dead row, a product in $P$ goes to that row, and any other live product goes to a separate absorbing overflow state. The dead row is absorbing too. Overflow and physical death are distinct in this verification.

Take a computable generic rotation word whose forward orbit avoids all partition cuts. Its contiguous factors are exactly the realizable open factors, by density. For each singleton, ask whether some finite interval of this word, read with that singleton as the initial automaton state, ends in overflow. For each literal tail-start row, ask whether some prefix of its own exact tail word ends in overflow. These are MSO questions about finite-state runs with specified initial states. The first test quantifies over arbitrary interval starts, whereas the second fixes the start of the supplied one-sided tail.

Both kinds of word are computable and effectively uniformly recurrent. A factor's nonempty open realization set is computed by exact rotation pullbacks and field comparisons. A recurrence bound is found by searching for a finite cover of the circle by its translates, using exact interval arithmetic. Every boundary-free seed tail has the same open factor language. Muchnik–Pritykin–Semenov, Theorem 3.1.6, therefore decides the two overflow tests. Passing is precisely containment of all required normalized trajectories in $P$. Enumerate the rows reached through increasing lengths of realizable singleton factors and actual seed tails, and test the resulting candidates. If their union is finite, some candidate contains it and passes. This is a terminating search under the stated hypothesis, not a decision procedure for finiteness on every input.

After certification, replace overflow by the dead row to obtain total transformations of $P$. An update leaving $P$ is now an artificial death. Certified singleton trajectories on realizable factors and certified fixed seed tails never undergo artificial death. Every live transition of this finite system is still an exact normalized physical transfer. In particular, after one live update its support consists of valid physical tracks. Artificial death deletes trajectories and creates no live rewards or supports.

Apply the effective minimum-rank construction used in §6 to these total transformations along the rotation language. A minimum-rank factor and an effective recurrence bound give a uniform horizon $N$ such that the image $F(t)$ of the preceding $N$ transformations has constant cardinality on regular charts and the next transformation bijects $F(t)$ with $F(Rt)$. The dead row is fixed and is removed from the live fibres. If uncut lifespan is unbounded, a live fibre exists. Otherwise a sufficiently long realizable product would kill all singleton starts, contradicting the Boolean nonmortality alternative of §6.

The remaining live fibres give an exact finite interval-exchange lift of the base rotation, as in §6. Refine charts by the required finite pullbacks and by support and reward changes. Their endpoints and translations remain in $K$, and the lift projects to $R$. Connections are computed using the same exact phase congruences followed by the finite sheet itinerary check. A base phase hit alone does not assert a connection or a return on a specified sheet. The resulting aperiodic exchanges have rank two over $\mathbb Q$, so the component decomposition and Boshernitzan unique-ergodicity argument of §6 apply. Their scalar normalization rewards have exact component means $c_D\in K$. Put $c=\max_D c_D$.

Here is why the scalar maximum arguments survive the loss of global closure. On a live itinerary with initial row $p$, exact max-plus multiplication gives

$$
pM(t)\cdots M(R^{n-1}t)=S_n+p_n,\qquad
\max_i(p_n)_i=0.
$$

The scalar $S_n$ is the sum of the successive normalization rewards. It is a maximum of actual uncut path gains plus the corresponding initial entries of $p$. All those entries are nonpositive and supported on valid tracks. Hence some actual uncut path has gain at least $S_n$. This packs the lower bound into genuine physical words even when $p$ itself arose from an unrestricted artificial input history.

For the upper bound, split any actual uncut path at its literal physical cut hits. Start each intervening open stretch from its own singleton zero row. The first overflow test keeps its exact row inside $P$. After at most $N$ steps it is either physically dead or lies on a stabilized live sheet. There are only boundedly many cut hits, and startup gains are uniformly bounded. The compact coding and uniform component-average argument of §6 therefore gives $U_n/n\to c$ for the exact scalar maximum $U_n$ over all virtual uncut starts. The second overflow test gives the exact same conclusion for every genuine fixed seed tail, including its branching weighted prefix. Literal prefixes retain their accumulated scalar gains as well as their normalized rows.

These facts supply every use of finite global closure in the Bellman reduction of §6. At $V=c$ the bounded physical potential induces, on each live chart,

$$
H(t,p)=\max_{i\in\operatorname{supp}p}\bigl(p_i+h_{v_i}(x_i(t))\bigr).
$$

Exact live transfers give its regular Bellman inequality. On a critical component its nonnegative slack has integral zero, and the Lipschitz and ergodicity argument makes $H$ affine on each chart. The actual supported-track reset inequalities use the physical piecewise-affine reset gains. Split at all formula and eligibility changes and test the one-sided limits. An excluded clipping contact gives only a limiting inequality, never a literal reset witness.

Additional chart or component cuts belong to $K$ too. For each seed compute their possible hits by the same congruence, simulate through the last such hit and stabilization, and retain every actual first-reset possibility in the finite prefix. This finite auxiliary refinement does not demand closure under other itineraries. Noncritical tails have effective strict negative centered drift. Critical tails telescope the affine inequalities. Consequently the finite linear system over $K$, its necessity and sufficiency, and the effective return cutoffs are exactly those of §6. If it is infeasible, the enumeration above a certified rate greater than $c$ and the scalar block bound produce the exact maximizing reset cycle. If it is feasible, tight-return testing uses density in the appropriate finite-lift component for open pieces and exact literal hits for endpoint-only zeros. Its finite graph has a cycle precisely when eventual periodic attainment holds. Physical nonexpansiveness and primitive connectors transfer the value and attainment conclusion to a prescribed Alice start. The bounded-lifespan alternative is handled by the finite physical graph of §6 before any row certificate is sought. $\square$ [Full proof](../q61-admissible-weighted-rows-20261204/proof.txt)

**Example 7.2 (Strict physical separation from global finite closure).** Put $\alpha=\sqrt2-1$, $\beta=1/20$, $s=1-\alpha$, $L=1$, and $X=[0,1]$. Alice has vertices $a,b$. For a shift $\kappa$, reward $\tau$, and closed input guard $[l,u]$, use the complete two-state Bob payoff matrix

$$
Q(\kappa,\tau,l,u)=
\begin{pmatrix}
\tau+\kappa/2&\tau-\kappa/2-l\\
\tau+\kappa/2+u&\tau-\kappa/2
\end{pmatrix}.
$$

Install the following four $a$-loops, displayed as $(\kappa,\tau,[l,u])$:

$$
(\alpha,1,[0,\beta]),\quad
(\alpha,0,[\beta,s]),\quad
(\alpha-1,-1,[s,s+\beta]),\quad
(\alpha-1,0,[s+\beta,1]).
$$

For each of $b\to b$ and $a\to b$, install

$$
(\alpha,0,[0,s]),\qquad (\alpha-1,0,[s,1]).
$$

Finally install $b\to a$ with all four payoff entries equal to $-1$. It always resets to phase zero. Retain all strict clipping sides of the nonconstant matrices. Each translated guard lies in $X$, and clipping projects to its translated guard, so $X$ is invariant. Both original graphs are primitive, and Bob's two endpoints are free.

Let $f(t)=\mathbf1_{(0,\beta)}(t)$ on the circle, with value zero at the cuts. Away from the four physical circle cuts $0,\beta,s,s+\beta$, the $a$-loop reward is $f(t)-f(Rt)$. Every uncut path consists of $a$-loops, at most one $a\to b$ step, and $b$-loops, or just $b$-loops. The latter edges have reward zero, and $b\to a$ is never uncut. An irrational orbit visits each cut at most once. Direct literal endpoint evaluation gives a defect of absolute value at most one at each cut. Thus every uncut path, at every initial phase and length and with every literal tied choice, has integer reward of absolute value at most five. Every live normalized row entry is consequently an integer in $[-10,0]$. This proves the admissible finiteness hypothesis, including all genuine seed tails. A full zero-reward $b$ orbit gives $c=0$.

On the open cell $s<t<s+\beta$, only height zero is valid, and the generic transfer on $(a,b)$ is

$$
M=
\begin{pmatrix}
-1&0\\
-\infty&0
\end{pmatrix}.
$$

The normalized row from the $a$ singleton under its unrestricted $n$th power is $(-n,0)$ for every $n\ge1$. Hence no finite globally closed normalized-row set containing that singleton exists. These repetitions are extra symbolic words. Indeed $R(s,s+\beta)=(0,\beta)$ is disjoint from $(s,s+\beta)$. The separation is witnessed by actual complete two-state Bob matrices satisfying the physical hypotheses, rather than by an abstract weighted automaton.

The physical value is strictly above the uncut mean. Set

$$
\lambda=1-\alpha/2=(3-\sqrt2)/2.
$$

For each nonconstant edge, $\tau\le\lambda+\kappa/2$. If $p$ is the projection of $x$ to its input guard, the physical recurrence has $x'=p+\kappa$ and

$$
g_e(x)=\tau-\tfrac12|x-p|
\le\tau+\tfrac12(p-x)
\le\lambda+\tfrac12(x'-x).
$$

The constant reset has $x'=0$ and $g_e(x)=-1-x/2$, so it satisfies the same inequality on $X$. Summing from the physical zero start and using the terminal free-endpoint minimum gives an upper bound $n\lambda$ for every Alice word. Repeating the $a$-loop of reward $1$ and shift $\alpha$ fixes the phase at $\beta+\alpha$ after its short startup and has subsequent mean gain $\lambda$. In fact its exact free-endpoint payoff is $n\lambda$ for every $n\ge1$. From $b$, prefix the constant $b\to a$ reset and then use the same loop. Thus $V=\lambda$, attained by an eventually periodic word from either prescribed Alice start. [Full construction and proof](../q61-admissible-weighted-rows-20261204/proof.txt)

Theorem 7.1 and Example 7.2 are December 4, 2026 repo-derived extensions of §6. The literature inputs remain the MSO criterion of Muchnik–Pritykin–Semenov, Theorem 3.1.6, and the Boshernitzan interval-exchange results cited there. The local exact `replay-result.json` reports `PASS` over $\mathbb Q(\sqrt2)$. It checks all initial open cells and literal endpoints through uncut horizon 40, 26,630 legal transitions, and 1,185 Alice words of lengths one through four against 33,492 independently enumerated free-endpoint Bob walks. Its all-length coboundary and affine-potential certificates support the bounds above. The finite-horizon enumerations alone do not prove finiteness or the value theorem. This append claims no Lean verification, no generic finiteness decision outside the stated hypothesis, and no solution of unrestricted Meyerovitch–Young Question 6.1.

## 追加锚（本行以下为增补区）

## 8. Recurrent complete products and reward lattices

This section extends §7 at Theory commit `35c0500f91d4d5cbfc6a43ca1286cab347eef653`. It gives a decidable sufficient certificate for the admissible finite-row hypothesis, followed by a critical equality fixture and its transfer to the literal pair shift of Meyerovitch–Young Question 6.2. All matrices below are physical payoff matrices or their native uncut transfers.

**定理 8.1 (A decidable complete-product and reward-lattice certificate).** Retain the physical hypotheses and notation of Theorem 7.1: $K=\mathbb Q(\sqrt2)$, a bounded invariant score interval $X$ containing $0$, primitive Alice, complete two-state Bob, free Bob endpoints, and uncut translations $\kappa_e\in L(\alpha+\mathbb Z)$ with common irrational rotation $R(t)=\{t+\alpha\}$. Suppose the following two conditions hold.

1. Some nonempty realizable open rotation factor has native uncut product finite on the entire rectangle of physically valid source tracks and physically valid terminal tracks. Both endpoint masks are nonempty. Completeness is tested on these full masks, not just on the product's surviving support.
2. There are $\lambda_0,H,U(v)\in K$ and $\delta\in K_{>0}$ such that, for every nonconstant uncut edge $e:v\to w$, including closed guard contacts,

$$
\tau_e-\lambda_0-H\kappa_e-U(v)+U(w)\in\delta\mathbb Z.
\tag{8.1}
$$

Then the union of admissible normalized rows in Theorem 7.1 is finite. Consequently a terminating exact algorithm computes $V\in K$ and decides eventual-periodic attainment, from any prescribed Alice start. Both conditions above, including existence of a complete factor and existence of a lattice witness, are decidable over the supplied physical data. This is a sufficient certificate, not a decision procedure for admissible row finiteness on all inputs. No additive rank-one product is assumed.

*Proof. native completeness and bounded spread.* Refine the generic phase alphabet by the validity masks $I(t)$ and $I(Rt)$, as well as the physical cuts already used in §7. For a word of length $m$, its initial mask is $I(t)$ and its final mask is $I(R^m t)$. Boolean multiplication checks whether its native product is full on their rectangle. It must not discard an unreachable terminal track before making this comparison. There are finitely many Boolean matrices and masks. A finite product automaton stores the initial mask, the accumulating Boolean product and the current terminal mask, and accepts precisely the nonempty complete factors. Existence of an accepted finite interval in the computable, effectively uniformly recurrent rotation word is an MSO question, decidable by the criterion used in §7. This decides existence. In the positive case enumeration of realizable open factors recovers a witness. Exact pullbacks compute their open realization sets.

Fix such a factor, with weighted product $P$, and put $\Delta=\max P_{ij}-\min P_{ij}$ on its full finite rectangle. If a live physical input row has maximum $p$, some valid coordinate $i_0$ attains $p$. For every valid output $j$,

$$
p+\min P_{ij}\le (aP)_j\le p+\max P_{ij}.
$$

The lower bound uses the path from $i_0$ to $j$. Thus all valid outputs are live and their spread is at most $\Delta$, independently of the incoming spread. Effective uniform recurrence gives $N$ such that every open factor of length $N$ contains this complete factor. Let $G$ bound the absolute uncut one-step rewards. Over a further live stretch of $r\le N$ steps, every surviving output is a maximum of starting entries plus gains in $[-rG,rG]$. Starting spread $C$ therefore grows to at most $C+2NG$ for live outputs. Before the first complete factor, a singleton zero row has spread at most $2NG$. Afterwards the last complete factor bounds the spread by $\Delta+2NG$.

For genuine reset and zero seeds, compute their finite literal prefixes through their last cut hit exactly as in §7. Their branching rows and accumulated weights are retained. There are finitely many such prefixes and tail-start rows. Their own cut-free tails have the same open factor language and recurrence bound. If $S_*$ is the largest spread of a live literal prefix row, take $C_*=\max(0,\Delta,S_*)+2NG$. This does not assert closure under unrealizable repetitions of generic matrices.

*Proof. lattice discreteness of normalized differences.* An uncut path of length $n$ from $(v_0,x_0)$ to $(v,x)$ has reward in

$$
n\lambda_0+H(x-x_0)+U(v_0)-U(v)+\delta\mathbb Z.
\tag{8.2}
$$

This telescopes (8.1), including every literal tied choice. Each finite maximum is attained, so the best reward at a supported coordinate belongs to the same coset. At a fixed phase, tracks $i=(v_i,k_i)$ and $j=(v_j,k_j)$ have $x_i-x_j=L(k_i-k_j)$. Subtracting their cosets gives

$$
a_i-a_j\in HL(k_i-k_j)-U(v_i)+U(v_j)+\delta\mathbb Z.
\tag{8.3}
$$

Only finitely many height and vertex pairs occur. Normalize by a coordinate attaining the maximum. Every finite normalized entry lies in $[-C_*,0]$ and in one of the finitely many cosets (8.3). Each such intersection is finite and effectively enumerable. There are finitely many supports, so there are finitely many rows. Formula (8.2) also applies to the whole uncut continuation of each genuine singleton seed, even when its literal prefix branches. Thus a weighted tail-start row is not mistakenly replaced by a new zero row. The finitely many literal prefix rows cause no additional difficulty. This proves precisely the two admissible finiteness conditions of Theorem 7.1.

*Proof. rational elimination for the lattice witness.* Number the $m$ nonconstant uncut edges, and regard $\tau,\kappa$ as vectors in $K^m$. Let

$$
W=\operatorname{span}_K\{\mathbf1,\kappa,
 (\mathbf1_{v=\operatorname{src}(e)}-\mathbf1_{v=\operatorname{dst}(e)})_{e}:v\in A\}.
$$

Exact field elimination constructs a matrix $B$ with $\ker B=W$. Condition (8.1) is equivalent to

$$
\tau=w+\delta n,\qquad w\in W,\quad\delta\in K_{>0},\quad n\in\mathbb Z^m.
\tag{8.4}
$$

It is also equivalent to the existence of $s\in K\setminus\{0\}$ and $q\in\mathbb Q^m$ with

$$
Bq=sB\tau.
\tag{8.5}
$$

Indeed (8.4) gives $q=n$ and $s=1/\delta$. Conversely change the signs of both $s,q$ if needed so that $s>0$. With a positive common denominator $D$ of $q$, set $n=Dq$, $\delta=1/(sD)$, and $w=\tau-q/s$. Equation (8.5) says $w\in W$, proving (8.4). Recover $\lambda_0,H,U$ by field elimination in the displayed spanning family.

For completeness write $B=B_0+\sqrt2 B_1$, $B\tau=y_0+\sqrt2 y_1$, and $s=a+b\sqrt2$. Equation (8.5) becomes the homogeneous rational system

$$
B_0q=ay_0+2by_1,\qquad B_1q=ay_1+by_0.
$$

Its rational nullspace contains a solution with $(a,b)\ne(0,0)$ exactly when its projection to those two coordinates has positive dimension. Rational Gaussian elimination decides that condition and produces such a solution. The case $B\tau=0$ is included: take $q=0,s=1$. Exact ordering in $K$ chooses the positive sign. Thus the witness search has no hidden integer enumeration or assumed bound on denominators. Theorem 7.1 now supplies the claimed value and attainment algorithms. $\square$ [Full certificate proof](../q61-complete-reward-lattice-20261204/proof.txt)

**Example 8.2 (Complete coupling at equality, without periodic attainment).** Put $\alpha=\sqrt2-1$, $s=1-\alpha=2-\sqrt2$, $L=1$, and $X=[0,1]$. Alice has vertices $a,b$. For each ordered pair $v,w$, install two edges with data

$$
(\kappa,l,u)=(\alpha,0,s),\qquad(\alpha-1,s,1),
\qquad \tau=\begin{cases}0&v=w,\\-1&v\ne w.\end{cases}
$$

The physical payoff matrix, with Bob source indexing rows and Bob target indexing columns, is

$$
Q(\kappa,\tau,l,u)=
\begin{pmatrix}
\tau+\kappa/2&\tau-\kappa/2-l\\
\tau+\kappa/2+u&\tau-\kappa/2
\end{pmatrix}.
\tag{8.6}
$$

Explicitly, the two matrices are

$$
Q_+(\tau)=\begin{pmatrix}
\tau+(\sqrt2-1)/2&\tau+(1-\sqrt2)/2\\
\tau+(3-\sqrt2)/2&\tau+(1-\sqrt2)/2
\end{pmatrix},\quad
Q_-(\tau)=\begin{pmatrix}
\tau+(\sqrt2-2)/2&\tau+(\sqrt2-2)/2\\
\tau+\sqrt2/2&\tau+(2-\sqrt2)/2
\end{pmatrix}.
$$

All four Bob transitions are present. Both graphs are primitive. If $x=A_0-A_1$, $m=(A_0+A_1)/2$, and $p=\max(l,\min(u,x))$, taking the two column minima in (8.6) gives

$$
x'=p+\kappa,\qquad m'-m=\tau-\tfrac12|x-p|.
\tag{8.7}
$$

Both branches preserve $X$. Strict clipping has strictly negative gain. Closed contacts are uncut. On either open rotation cell there is one valid height and two vertex tracks, with native transfer

$$
M=\begin{pmatrix}0&-1\\-1&0\end{pmatrix},\qquad M^2=M.
$$

Thus a one-step factor is complete on its actual endpoint masks and recurs with $N=1$. The finite entry range is $\Delta=1$. Its diagonal and off-diagonal cross sums are $0$ and $-2$, so no positive power is additive rank one. A lattice witness is $\lambda_0=H=U(a)=U(b)=0$, $\delta=1$. Generic singleton rows become $(0,-1)$ or $(-1,0)$ after one step. Literal branching at phase $s$ must still be retained. The strict-reset outputs in $X$ are $0$ and $1$ (the value $\alpha$ also occurs as a closed-contact output).

All actual increments in (8.7) are nonpositive, hence $V\le0$. From physical zero scores choose an uncut self-loop at the current vertex forever. Then $m_n=0$, $x_n=\{n\alpha\}$, and the free-endpoint payoff is $-x_n/2\in[-1/2,0]$. Therefore the actual values are

$$
c=V_{\rm nc}=V=0.
$$

The exact positive-horizon offline optimum for either prescribed Alice start is

$$
A_n=-\tfrac12\operatorname{dist}(n\alpha,\mathbb Z).
$$

Indeed for $J$ Alice vertex changes and overshoots $d_j=x_{j-1}+\kappa_j-x_j$, the free-endpoint payoff from phase zero is $-J-(\sum_j|d_j|+x_n)/2$. The sum of the displacements has absolute value at most $x_n+\sum_j|d_j|$ and equals $n\alpha$ minus an integer. This proves the upper bound. Put $t=\{n\alpha\}$. Following the uncut self-loops gives $-t/2$. When $t>1/2$, follow those choices for only $n-1$ steps. Since $t>\alpha$, the phase then is $t-\alpha<1-\alpha$. Taking the negative shift last clips to zero with overshoot $1-t$, giving $-(1-t)/2$.

No eventually periodic Alice word attains $0$. For a period of length $d$, an uncut traversal has displacement $d\alpha-r$ for an integer $r$, which is nonzero. Infinitely many consecutive periods cannot therefore remain uncut inside $X$, even if closed contacts occur. There are infinitely many strict resets. Each reset lands at $0$ or $1$; together with position modulo $d$ these give finitely many exact states. Determinism forces an eventual repeated reset cycle. Every step on that cycle has gain at most zero and some step has gain strictly below zero, so its rate is strictly negative. The endpoint correction is bounded, and any finite prefix changes no asymptotic rate. For concrete losing periods, repeating $Q_+(0)$ fixes $x=1$ with rate $(1-\sqrt2)/2$, while repeating $Q_-(0)$ fixes $x=0$ with rate $(\sqrt2-2)/2$. This is the equality/no-period outcome of the attained-tight-return test, on a fully coupled native fixture.

The exact replay compared 680 legal Alice words of lengths one through four with 18,720 free-endpoint Bob walks. Uncut choices were checked through horizon 2,048 from both Alice starts. Each of 2,092 tested periodic words had a negative exact reset cycle. [Full fixture and checks](../q61-complete-reward-lattice-20261204/proof.txt)

**推论 8.3 (Transfer to the literal Q6.2 pair shift).** For the same critical physical fixture, the literal non-improvable pair shift $Y^\dagger$ in Meyerovitch–Young, Equation (19), is nonempty, has no periodic point, and is not sofic. Here Alice comparisons preserve length and both Alice endpoints, and Bob optimality preserves both Bob endpoints. Moreover every bi-infinite Alice point in $X_H^\dagger$ has at most one vertex switch. The negative Q6.2 conclusion already has a Lean proof in [trureturing #31676](https://github.com/the-omega-institute/trureturing/pull/31676). Here the same conclusion follows for the coupled Q6.1 fixture.

*Proof. literal nonemptiness with fixed endpoints.* For an Alice word $w$ let $M(w;i,j)$ be its minimum Bob cost with fixed endpoints $i,j$. The strict order used in the paper means strict inequality at all four entries. Choose a bi-infinite irrational rotation orbit $t_j\in(0,1)$ avoiding the physical boundary phases. Keep Alice at $a$ and select at each step the uncut self-loop containing $t_j$. For a finite block starting at $t$, give Bob virtual initial scores $(t/2,-t/2)$. Equation (8.7) gives total mean gain zero. If a same-length Alice competitor with the same Alice endpoints strictly increased all four entries of $M(w)$, its action on this same initial vector would strictly increase both terminal scores. Its mean would become positive. This contradicts (8.7), since every competitor preserves $X$ and has nonpositive mean increments. Thus every finite block is literally non-improvable.

Pair this Alice sequence with Bob's constant $0$ loop sequence. For an uncut input $x\in[l,u]$, input state $0$ realizes the minimum in output column $0$: the required inequality is $x\le u$. Induction along the block shows that its virtual final score at $0$ is its virtual initial score at $0$ plus the cost of the all-$0$ Bob walk. A strictly cheaper $0$-to-$0$ walk would lower that virtual final score, a contradiction. Hence every Bob block realizes the fixed-$0$-to-$0$ minimum for its Alice block. This proves membership in the literal $Y^\dagger$, not merely in a rotation coding or an auxiliary transfer system.

*Proof. recoloring and periodic exclusion.* Keep the $+$/$-$ branch choices of any finite Alice word but recolor its vertices while retaining its starting and ending vertices. Completeness of Alice supplies every recolored edge. The two physical matrices depend on color only through the scalar $\tau=-\mathbf1_{v\ne w}$, added to all four entries. The recolored block uses zero switches for equal endpoints and exactly one for different endpoints. Reducing the number of switches increases every entry of the word's min-plus matrix by the same positive integer. A non-improvable finite block therefore has no switches when its endpoints agree and at most one when they differ. A bi-infinite non-improvable word cannot have two switches: a finite block containing both would admit this strict fixed-endpoint improvement.

Here is a quantitative fixed-endpoint comparison excluding all periodic Alice words, independently of that restriction. Let $w$ be a legal closed Alice period of length $d$. Its phase map is continuous from $[0,1]$ to itself, so it has a fixed phase $x_*$. During this period some step must be strictly clipped, since otherwise the displacement modulo $1$ would be $d\alpha\notin\mathbb Z$. Its total mean gain $Q$ at $x_*$ is strictly negative. The virtual initial vector $(x_*/2,-x_*/2)$ is within $1/2$ of zero in sup norm. Min-plus nonexpansiveness consequently bounds the free-endpoint minimum for $w^k$ from zero by $kQ+1/2$.

In this fixture the maximum absolute one-step payoff is

$$
M_0=2-\sqrt2/2.
$$

For $kd\ge2$, change only the initial and final Bob states of a free-endpoint minimizing walk to obtain any prescribed $i,j$. Bob completeness preserves legality. At most two edge costs change and each changes by at most $2M_0$. Thus

$$
M(w^k;i,j)\le kQ+\tfrac12+4M_0\qquad(i,j\in\{0,1\}).
$$

At the same Alice starting/ending vertex choose an uncut self-loop word $u$ of length $kd$ from phase zero. Its mean stays zero and its free-endpoint minimum is at least $-1/2$. Every fixed-endpoint entry is at least that free minimum, so $M(u;i,j)\ge-1/2$. Taking $k$ with $kd\ge2$ and $kQ+1/2+4M_0<-1/2$ gives

$$
M(u;i,j)>M(w^k;i,j)\quad\text{for all four fixed Bob endpoint pairs}.
$$

Both Alice endpoints and the length agree exactly. Hence $w^k$ is an improvable block in the paper's literal order. No periodic Alice point belongs to $X_H^\dagger$, and no periodic pair point belongs to $Y^\dagger$. Finally every nonempty sofic shift has a periodic point: a finite labeled presentation of a bi-infinite path contains a directed cycle, whose repetition supplies a periodic label sequence. The nonempty $Y^\dagger$ above is therefore nonsofic. $\square$ [Full Q6.2 transfer proof](../q61-complete-reward-lattice-20261204/q62.txt)

Theorem 8.1 is a sufficient-certificate extension of §7, with the same MSO and interval-exchange inputs. Example 8.2 and Corollary 8.3 connect the critical equality fixture to the original fixed-endpoint definitions in Meyerovitch–Young, arXiv:2603.21449v1, Sections 3–4, Equation (19), and Question 6.2. The proof links above reserve both the complete reward-lattice argument and the separate pair-shift transfer in the companion proof directory. The original Q6.2 conclusion was formalized in [trureturing #31676](https://github.com/the-omega-institute/trureturing/pull/31676). Unrestricted Question 6.1 is not settled by this certificate.

## 追加锚（本行以下为增补区）

## 9. Zero entropy for the coupled pair shift

**定理 9.1 (Zero entropy in the literal pair shift).** The nonempty pair shift of Meyerovitch–Young Equation (19) for the fully coupled clipping game of Example 8.2 has topological entropy zero.

*Proof.* Write $F(w)=\min_{i,j}M(w;i,j)$ for Alice's free-endpoint payoff on a fixed Alice word $w$. Let $M_0$ bound the absolute one-step payoffs. For length $n\ge2$, completeness of Bob allows us to change the two endpoint states of a free minimizer at a cost of at most $4M_0$. Thus $\max M(w)\le F(w)+4M_0$. From the zero phase a competitor of the same length can follow uncut rotation, using self-loops and only a possible last-edge Alice switch to match both Alice endpoints. Its total mean gain is at least $-1$, and its terminal phase is in $[0,1]$. Every one of its four fixed-endpoint costs is at least $-3/2$. If $w$ is non-improvable, it follows that $F(w)\ge-3/2-4M_0$. The physical clipping formula gives $F(w)=-J-E/2-x_n/2$, where $J$ is the number of Alice vertex switches and $E$ the total absolute overshoot. Hence $E\le 3+8M_0$. Corollary 8.3 bounds $J$ by one.

Every strict clip lands at phase $0$ or $1$. Starting at either phase, a string of uncut steps follows the base orbit $\{j\alpha\}$. None of those phases is the shared guard threshold $1-\alpha$, so each has a unique uncut direction, including the initial physical endpoint. For each fixed length $L$, a clip ending a run of length at most $L$ has an overshoot bounded below by some $\delta_L>0$, since the set of possible input phases in such a run is finite. The number of clips in a block of length $n$ is consequently at most $(3+8M_0)/\delta_L+n/L$. Its maximum $R_n$ is $o(n)$. The initial Alice vertex, optional vertex switch and the set of strict clip positions determine the whole word.

For an allowed pair block, let $i_j$ be Bob's state at time $j$ and $A_i(j)$ the conditional minimum to state $i$, initialized by $A_i(0)=0$. Each chosen edge has nonnegative reduced cost

$$
d_j=A_{i_{j-1}}(j-1)+P_{e_j}(i_{j-1},i_j)-A_{i_j}(j).
$$

The sum telescopes to Bob's path cost minus $A_{i_n}(n)$. Changing the initial state of a minimizer of $A_{i_n}(n)$ to $i_0$ changes at most the first edge cost, by at most $2M_0$. The actual Bob word minimizes with its own fixed endpoints, so $\sum_j d_j\le2M_0$. On an uncut step with guard $[l,u]$, the two off-diagonal reduced costs are $x-l$ and $u-x$. A Bob switch outside the $\varepsilon$-neighborhood of the physical cut set $\{0,1-\alpha,1\}$ costs at least $\varepsilon$.

The remaining uncut switches lie in visits to that neighborhood. Its circle measure is at most $4\varepsilon$. For any $\eta>0$, uniform rotation averages bound visits on an uncut stretch of length $m$ by $(4\varepsilon+\eta)m+K_{\varepsilon,\eta}$. This follows from uniform averages of continuous upper approximations and division into fixed-length blocks. At most $R_n+1$ uncut stretches occur. The maximum number $S_n$ of Bob switches in an allowed length-$n$ pair block therefore satisfies

$$
S_n\le R_n+2M_0/\varepsilon+(4\varepsilon+\eta)n+K_{\varepsilon,\eta}(R_n+1).
$$

First send $n$ to infinity and then $\varepsilon,\eta$ to zero to obtain $S_n=o(n)$. Bob's initial vertex and switch positions specify his path. Consequently the number of length-$n$ paired edge blocks is at most

$$
4(n+1)\left(\sum_{r\le R_n}\binom nr\right)
       \left(\sum_{s\le S_n}\binom ns\right)=\exp(o(n)).
$$

Corollary 8.3 supplies a point of the literal pair shift, so its entropy is zero. $\square$ [Full entropy proof](../q61-complete-reward-lattice-20261204/entropy.txt) · [Equation (19) and the nonempty pair](../q61-complete-reward-lattice-20261204/q62.txt)

## 追加锚（本行以下为增补区）

## 10. Bounded optimal switches with densely accumulating weighted rows

This section extends Weighted Synchronized Quadratic Strips at Theory revision `e43e0cf8f92f56f9fddc2166da5a033ed2daf5fa`. It gives a sufficient alternative to the finite normalized-row hypotheses of §§6–8. The bound is on switches in a maximizing exact return; the set of normalized rows may be infinite.

**定理 10.1 (Uniformly negative reduced switches).** Retain the physical complete two-state Bob model of §6, with free Bob endpoints, finite primitive Alice graph, payoff entries in $K=\mathbb Q(\sqrt2)$, invariant interval $X=[0,1]$, and spatial unit $L=1$. Every nonconstant uncut branch is a translation $x\mapsto x+\kappa_e$ on its literal closed guard, with constant mean increment $\tau_e\in K$, where $\kappa_e\in\alpha+\mathbb Z$ for a common irrational $\alpha\in K\cap(0,1)$. Thus regular phases have one physical representative and advance by $R(t)=\{t+\alpha\}$. Constant branches and strict clipping sides remain physical resets, with their actual gains and output states.

Assume the following supplied conditions.

1. At every regular phase, each Alice vertex has an eligible uncut self-loop, and every ordered pair of distinct vertices has an eligible uncut edge. At every literal phase $x\in X$, each vertex has an eligible uncut self-loop. Completeness on open cells concerns the full vertex set.
2. There are $c,H_v\in K$ and $\eta\in K_{>0}$ such that every uncut self-loop at $v$ has $\tau_e=c+H_v\kappa_e$. With $\Phi_v(x)=H_vx$, every nonself uncut edge $e:v\to w$ satisfies

$$
r_e(x):=\tau_e-c+\Phi_v(x)-\Phi_w(x+\kappa_e)\le-\eta
\tag{10.1}
$$

throughout its closed guard, including every literal contact.

These conditions are finitely checkable on the physical phase partition. Under them a terminating exact algorithm computes the original offline value $V\in K$ and decides whether an eventually periodic Alice word attains it, for any prescribed Alice start. The uncut baseline is $c$. No finiteness assumption on normalized reward rows is required.

*Telescoping and literal prefixes.* For any uncut path of length $n$ from $(v,x)$ to $(w,y)$,

$$
G-nc=\Phi_w(y)-\Phi_v(x)+\sum_{\text{nonself steps }e}r_e(x_e).
\tag{10.2}
$$

Choose effective bounds $B=\max_{v,x\in X}|\Phi_v(x)|$ and $D\ge0$ with $-D\le r_e(x)\le-\eta$ on all nonself closed guards. When there are no such edges take $D=0$. Every virtual uncut gain is at most $nc+2B$; self-loops supply a path of gain at least $nc-2B$ from every literal start. Hence the arbitrary-start uncut maximum $U_n$ satisfies $U_n/n\to c$, with uniformly bounded centered error. Physical nonexpansiveness compares these virtual starts to the zero score start at bounded total cost. Primitive connectors give the same lower bound from each prescribed Alice vertex, so $V\ge c$.

Use all genuine post-reset vertex/phase states and zero starts as seeds. Refine the finite physical cuts by guard endpoints, carry and validity boundaries, and every change of reset eligibility or affine formula. All lie in $K$. For a seed phase $t$ and a cut $d$, a possible hit solves $n\alpha=d-t+m$ with integers $n\ge0,m$. Comparing the rational and $\sqrt2$ coefficients gives at most one candidate $n$, whose integrality and congruence are checked exactly. Set the prefix length to one plus the last hit time, or zero if there is no hit. Retain the closed physical representatives $x=0$ and $x=1$ separately during literal simulation. Record every actual reset exit before the end of this prefix and every tied uncut choice with its weight. The remaining uncut tail starts with its exact finite row of prefix gains, possibly on several vertices. It is never replaced by a singleton zero row. A dead row has no longer return. Otherwise its subsequent phases are regular and avoid all physical cuts. At a closed contact use the literal uncut transition. Count reset attainment only at actual eligible phases.

*Bounding the number of vertex changes.* Fix a supported prefix record for an actual candidate path with tail duration $d\ge1$. A competitor from that exact record can switch to the desired terminal vertex at the first step if necessary and then use self-loops. Its reduced tail cost is at least $-D$, while $k$ vertex changes give reduced reward at most $-\eta k$. The duration, phase and both endpoint potentials match, so a maximizing path can use

$$
k\le N:=\left\lfloor\frac{D}{\eta}\right\rfloor.
\tag{10.3}
$$

The comparison preserves exact duration, terminal vertex and terminal phase. It therefore also preserves eligibility and gain of any specified final reset side. For $d=0$, evaluate the literal tail-start exit directly. The bound in (10.3) is uniform over all live seed rows and durations. Their preceding literal prefixes are already finite and exhaustive. This is a bound on a choice of optimizer at every fixed duration, not on every legal path.

*Chronological density and exact attainment.* Enumerate chains of at most $N$ nonself edge labels, their eligible open cells, and a final reset side and open cell. Also choose the exact supported prefix record. Intermediate gaps are filled with self-loops at the current vertex. By (10.2), the total centered return reward has the form

$$
C+\sum_{i=1}^{k}r_{e_i}(t_i)
 +\Phi_w(t_{k+1})+g_f(t_{k+1})-c,
\tag{10.4}
$$

where $C$ includes the actual prefix centered gain and the negative initial potential; $f$ is the final reset, and $w$ its source vertex. Each event variable lies in its selected open interval, and each summand is affine over $K$ there. The final reset is one actual elapsed edge in (10.4).

The orbit of the fixed tail-start phase is dense. Given nonempty neighborhoods of any chosen event phases, choose a hit for the first event, a later hit for the second, and so on, each as late as necessary. Self-loops fill all intervening steps. This proves density in the product of event intervals subject to chronological order; it does not prescribe a common return duration. Consequently the supremum of (10.4), over all durations for this chain, is exactly $C$ plus the sum of the individual affine suprema. All are finite and belong to $K$. The supremum for the chain is attained precisely when every summand attains its supremum in its open interval. A nonconstant affine summand does not; a constant one does everywhere, and chronological density supplies an actual finite witness when all are constant. Enumerated literal returns handle exact boundary hits separately. Maximize over this finite list and the finite literal exceptions, retaining an attainment flag for each maximizing alternative.

Thus, for each ordered pair of exact reset seeds, we obtain the supremum $W_{pq}\in K$ of actual first-reset excess $G-cd$, and whether it is realized. An absent return gives no arc. Zero starts serve only as initial records. They are not made repeatable reset states without an actual reset into them. Finite normalized-row closure has not entered the construction.

*Cycle sign and the finite value cutoff.* On the finite reset graph a positive cycle of supremum weights yields an actual positive-excess cycle by approximating its arcs closely enough to keep the total excess positive and concatenating at the exact reset states. Enumeration finds these literal witnesses. Conversely, if there is no positive cycle, deletion of nonpositive cycles bounds every reset chain's centered gain by a finite simple-path bound. Initial pieces and final uncut suffixes have bounded centered gain as well. Therefore $V=c$.

In this equality case, eventual-periodic attainment holds exactly when the graph of attained arcs contains a cycle with total weight zero. Such a cycle gives an actual repeatable word. Conversely, a repeating physical optimizer cannot remain uncut forever: an uncut word of period $p>0$ translates by $p\alpha+z\ne0$ and cannot repeat indefinitely in $[0,1]$. Repetition with resets yields a literal reset cycle of zero excess, by resolving the finitely many reset states and word positions. Its supremum cycle is nonpositive, while its realized weight is zero. Hence its supremum weight is zero and every arc realizes its supremum. This proves the criterion.

If there is a positive cycle, its actual witness has rate $r_0>c$. Choose $m\ge1$ with $b:=U_m/m<r_0$, let $G_*$ bound every physical one-step gain above, and put $C_*=m(G_*-b)$. Each first-reset segment of duration $d$ has gain at most $bd+C_*$: split its uncut prefix into $m$-step blocks and leave between one and $m$ edges, including the reset, for the bound $G_*$. With $M$ exact reset states, every simple reset cycle of rate at least $r_0$ consequently has total duration at most

$$
T=\left\lfloor\frac{MC_*}{r_0-b}\right\rfloor.
\tag{10.5}
$$

The witnessed cycle decomposes into simple cycles, one of rate at least $r_0$. Enumerate actual returns up to $T$, keeping the best realized gain for each endpoint pair and exact duration, and combine them on simple cycles within the same total duration bound. The resulting maximum $R\ge r_0$ lies in $K$. Any simple cycle of greater rate would also satisfy (10.5), a contradiction. For an upper bound on arbitrary long words, apply the same estimate at the intermediate rate $(b+r_0)/2$: cycles above it have bounded duration, and residual simple-path segments contribute only bounded excess above $R$. Together with the bounded initial and terminal contributions this gives $V\le R$. Repeating a maximizing literal cycle gives $V\ge R$, so $V=R$ and an eventually periodic optimizer exists. Nonexpansiveness and a bounded primitive connector transfer both the value and the optimizer to every prescribed Alice start, without asserting exact reachability of a virtual phase. $\square$ [Full proof](../q61-bounded-optimal-switches-20261204/proof.txt)

**Example 10.2 (A fully coupled physical game with dense normalized rows and an attained value).** Put $\alpha=\sqrt2-1$, $s=1-\alpha$, $X=[0,1]$, and Alice vertices $a,b$. For every ordered pair of vertices install both shifts $\kappa=\alpha,\alpha-1$, with guards $[0,s]$ and $[s,1]$, respectively. An edge of reward $\tau$ and guard $[l,u]$ is the actual complete two-state payoff matrix

$$
Q(\kappa,\tau,l,u)=
\begin{pmatrix}
\tau+\kappa/2&\tau-\kappa/2-l\\
\tau+\kappa/2+u&\tau-\kappa/2
\end{pmatrix}.
\tag{10.6}
$$

Its physical update is $x'=\operatorname{clip}_{[l,u]}(x)+\kappa$ and its mean gain is $\tau-\tfrac12\operatorname{dist}(x,[l,u])$. Retain every strict clipping side. On $a$-loops put $\tau=\kappa/2$, on $b$-loops put $\tau=0$, and on both cross directions put $\tau=-2$. All translated guards lie in $X$, so $X$ is invariant. Alice is primitive and Bob is complete. Every generic transfer is complete on both vertex tracks, and literal self-loop coverage holds.

Theorem 10.1 applies with $c=0$, $H_a=1/2$, $H_b=0$, and $\eta=1$. The reduced cross rewards are $-2+x/2$ for $a\to b$ and $-2-(x+\kappa)/2$ for $b\to a$. On their closed guards these are at most $-3/2$ and $-2$, respectively.

From the literal zero seed at $a$, let $x_n=\{n\alpha\}$ and $x_0=0$. After time zero this orbit hits neither the origin nor the guard threshold $s$; it also never has physical phase $1$. Every uncut color path has this same phase. The exact best gains at $a,b$, for $n\ge1$, are

$$
A_n=\frac{x_n}{2},\qquad
B_n=-2+\frac12\max_{0\le j<n}x_j.
\tag{10.7}
$$

Indeed any uninterrupted $a$-loop episode telescopes to half its phase difference, of absolute value at most $1/2$. A path with $k$ crosses has gain at most $-2k+(k+1)/2$. For $k\ge2$ this is at most $-5/2$, below both the no-cross $a$ gain and an available one-cross gain, which is at least $-2$. One cross after $j$ initial $a$-loops gives $x_j/2-2$, proving (10.7).

Since $A_n>B_n$, the normalized row is $(0,B_n-A_n)$. Density gives $\max_{j<n}x_j\to1$, and subsequences have $x_n\to t$ for every $t\in[0,1]$. Hence the accumulation set of the second normalized entry is exactly $[-2,-3/2]$. In particular these bounded normalized rows are infinite, so even the admissible finite-row hypothesis fails. Full generic coupling alone does not restore finiteness.

Nevertheless the full physical value is $V=0$, and it is attained. On any physical $a$-loop, writing $p=\operatorname{clip}_{[l,u]}(x)$ gives

$$
g_e(x)=\kappa/2-|x-p|/2\le(x'-x)/2.
$$

Each physical $a$-episode gains at most $1/2$. The $b$ self-loops gain at most zero and each cross at most $-2$. A word with $k$ crosses has total mean gain at most $(k+1)/2-2k\le1/2$. The free-endpoint minimum differs from the mean score by $-|x_n|/2$, a bounded terminal correction, so this proves $V\le0$. For attainment, repeat the positive-shift $a$-loop. Its physical phase reaches $1$ after finitely many steps; thereafter the clipping distance is $\alpha$ and the gain is $\alpha/2-\alpha/2=0$. A primitive connector permits this eventually periodic word from either Alice start. Thus $V=0$ is attained despite the dense accumulation of normalized rows. [Full proof and dense fixture](../q61-bounded-optimal-switches-20261204/dense-fixture.txt)

The exact replay from the zero seed checked 8,192 steps and observed 5,746 distinct normalized rows. It compared 2,728 finite Alice words against 149,792 enumerated Bob walks with free endpoints. The unrestricted Meyerovitch–Young Question 6.1 remains open.

**推论 10.3 (Phase-dependent availability of vertex changes).** The conclusion of Theorem 10.1 holds if intervertex uncut edges are available only on their native open cells. The other hypotheses, including the self-loops on every phase and the strict negative reduced reward of every uncut vertex change, suffice.

*Proof.* Form the directed graph of intervertex edges eligible on at least one nonempty open phase cell. For each such edge fix an eligible open interval. Exact finite covers by backward rotation translates give a uniform $N$ so each chosen interval is hit in the next $N$ positions from every phase. The endpoints of any actual cut-free tail are connected in this graph. With $m$ Alice vertices, a simple path between them uses at most $m-1$ intervertex edges. One can realize that path in at most $T=(m-1)N$ steps by waiting with self-loops. For any specified duration $d\ge T$, fill the remaining steps with self-loops at the terminal vertex. The replacement starts with the same prefix record and ends at the same vertex and physical phase, because the terminal phase is $R^d(t)$. Its reduced reward is at least $-(m-1)D$, where $-D$ bounds the reduced intervertex rewards below. Both endpoint potentials cancel in the comparison. A tail with $k$ changes has reduced reward at most $-\eta k$. Hence an optimum for any specified terminal track at duration $d\ge T$ can use at most $\lfloor((m-1)D)/\eta\rfloor$ changes. Shorter tails use fewer than $T$ changes. The chronological density argument of Theorem 10.1 then applies with this uniform bound and the native eligible cells. If there are no eligible open intervertex edges, the regular tails use self-loops. Literal opportunities at cuts lie in the exact seed prefixes. $\square$ [Proof](../q61-bounded-optimal-switches-20261204/proof.txt)

**推论 10.4 (Dense rows with both attainment outcomes).** In Example 10.2 replace the $a$ self-loop reward by $\beta\kappa$ for $\beta\in K\cap(0,1/2]$. The normalized rows from the zero seed at $a$ have accumulation interval $[-2,-2+\beta]$ in their second entry. The physical value is zero, and an eventually periodic word attains it exactly when $\beta=1/2$.

*Proof.* The best uncut gains are $\beta x_n$ at $a$ and $-2+\beta\max_{j<n}x_j$ at $b$, by the same telescoping and switching-cost argument as in Example 10.2. Density gives the stated accumulation set. Write $p$ for the projection onto an edge's uncut guard and put $d=x-p$. Use potentials $\Phi_a(x)=\beta x$ and $\Phi_b(x)=0$. For any edge, the excess of potential increase over physical mean gain is $|d|/2-\beta d$ on an $a$ self-loop, $|d|/2$ on a $b$ self-loop, and at least $2-\beta$ on a cross edge. These are nonnegative. Telescoping and uncut rotation prove $V=0$. A periodic word with vertex changes loses at a positive rate by the cross-edge lower bound. A loop-only period of length $p_0$ has net uncut displacement $D_0=p_0\alpha-r\ne0$ for an integer $r$. Over $q$ periods the total absolute overshoot is at least $q|D_0|-1$. If $\beta<1/2$ the loss is at least $(1/2-\beta)$ times that overshoot and hence the rate is strictly negative. For $\beta=1/2$ the positive $a$ self-loop attains rate zero. $\square$ [Exact physical fixture](../q61-bounded-optimal-switches-20261204/dense-fixture.txt)

## 追加锚（本行以下为增补区）

## 11. Open-cycle criteria beyond uniformly negative vertex changes

This section extends Weighted Synchronized Quadratic Strips at Theory dev `e4f9689dd8606a769540992640be9db18ff89524`. It removes the strict negative-margin hypothesis on vertex changes in Theorem 10.1 and Corollary 10.3. The width-one physical model, the common irrational displacement class, and the self-loop identities and coverage remain unchanged. A zero cycle of open suprema is allowed, including cases with infinitely many actual normalized rows.

**定理 11.1 (Exact baseline equality from open vertex-change cycles).** Retain the complete two-state Bob model with free endpoints, finite primitive Alice graph with $m$ vertices, exact data in $K=\mathbb Q(\sqrt2)$, invariant interval $X=[0,1]$, and spatial unit $L=1$ of Theorem 10.1. Every nonconstant uncut branch is a translation $x\mapsto x+\kappa_e$ with mean gain $\tau_e$, where $\kappa_e\in\alpha+\mathbb Z$ for a common irrational $\alpha\in K\cap(0,1)$. Regular phases have a unique physical representative and advance by $R(t)=\{t+\alpha\}$. Constant branches and strict clipping sides retain their actual gains and reset outputs. At every literal phase, every vertex has an eligible uncut self-loop, and every uncut self-loop at $v$ satisfies

$$
\tau_e=c+H_v\kappa_e,\qquad \Phi_v(x)=H_vx,
\qquad c,H_v\in K.
\tag{11.1}
$$

Allow arbitrary nonself reduced rewards

$$
r_e(x)=\tau_e-c+\Phi_v(x)-\Phi_w(x+\kappa_e),
\qquad e:v\to w,
\tag{11.2}
$$

on their actual uncut guards. Vertex changes need only be available on their native open cells, as in Corollary 10.3.

Refine the finite physical partition by all guard, carry, validity and reset-formula boundaries. Construct the finite directed multigraph $\mathcal O$ on Alice vertices by giving every eligible nonself edge on each nonempty open source cell $I=(l,u)$ an arc of weight

$$
\omega(e,I)=\sup_{x\in I}r_e(x)
            =\max\{r_e(l^+),r_e(u^-)\}.
\tag{11.3}
$$

The one-sided values use the affine formula and target $x+\kappa_e$ belonging to that cell. They do not assert eligibility or attainment at either source endpoint. Singleton-only uncut contacts are not arcs of $\mathcal O$.

The following alternatives and algorithms hold.

1. If $\mathcal O$ has a positive-weight directed cycle, then
   $\limsup_n U_n/n>c$ and $V>c$, where $U_n$ is the arbitrary-start maximum uncut gain. Thus the true uncut rate is strictly above $c$.
2. If $\mathcal O$ has no positive cycle, then $U_n=nc+O(1)$ uniformly over literal starts. On every regular cut-free stretch, an optimal path of any fixed duration and fixed endpoints can be chosen to have a simple vertex-change path, hence at most $m-1$ changes. The exact first-reset suprema and their attainment flags are computable by a finite construction. Write $W_{pq}$ for the supremum of $G-cd$ over actual first-reset returns of duration $d$ from exact reset state $p$ to exact reset state $q$. Then

   $$
   V=c\quad\Longleftrightarrow\quad
   \text{the finite reset graph }W\text{ has no positive cycle}.
   \tag{11.4}
   $$

   In this regime a terminating exact algorithm computes $V\in K$ and decides eventual-periodic attainment from any prescribed Alice start. If $V=c$, attainment is equivalent to a zero-weight cycle of supremum arcs all of whose suprema are attained. If $V>c$, a maximizing literal reset cycle exists and gives an eventually periodic optimizer.
3. For all these inputs, whether $V=c$ is decidable: first test $\mathcal O$, and, only if it has no positive cycle, test $W$.

The exact-value algorithm in item 2 is a conclusion for the **no-positive-open-cycle regime**. Item 1 supplies strict rise but does not in general compute the value above the now higher true uncut rate.

*Positive open cycles.* For a positive cycle choose, on each of its open source cells, a nonempty open subinterval and a lower bound in $K$ for its reduced reward, so that the sum of these lower bounds remains positive, say $\delta>0$. Affine inequalities find such choices even when a supremum is approached only at an excluded endpoint. Irrational rotation and a finite cover by backward translates give a uniform bound on the time to hit each chosen interval from every starting phase. Start at the cycle's vertex on a generic orbit, wait with uncut self-loops until the next chosen interval, take its vertex change, and repeat in cycle order. Waiting has zero reduced gain by (11.1). Each traversal earns at least $\delta$ in a uniformly bounded number of steps. In

$$
G-nc=\Phi_w(y)-\Phi_v(x)
        +\sum_{\text{vertex changes }e}r_e(x_e),
\tag{11.5}
$$

the potential term is bounded. This produces long uncut words with a uniform strictly positive excess per step. Physical free-endpoint comparison and bounded primitive connectors, as in Theorem 10.1, give $V>c$. This is a sustained rate improvement, not merely a positive finite prefix.

*Deleting repeated vertices without changing time.* Suppose instead that $\mathcal O$ has no positive cycle. Consider a regular cut-free uncut path. If its sequence of changed vertices visits a vertex twice, replace the entire time interval between those visits by eligible uncut self-loops at that vertex. All uncut moves advance the same circle rotation, so the replacement has exactly the same duration and final phase. Regularity makes the final physical representative unique; the endpoint vertex is also unchanged. The removed vertex changes constitute a closed walk in $\mathcal O$. Their actual reduced gain is at most the sum of the corresponding arc weights. Every directed closed walk has nonpositive weight, by decomposition into cycles. The replacement therefore weakly increases gain and preserves both endpoint potentials in (11.5). Iteration leaves a simple path of at most $m-1$ vertex changes. Zero cycles cause no difficulty and no uniform negative margin is used.

The statement applies to the regular tail of every best first-reset return, for each exact duration and specified final reset input vertex and phase. A final reset keeps the same eligibility, output and gain after replacement. The literal prefix itself is retained, rather than being simplified by an open-cell argument.

Reduced rewards on the finite open cells and all potentials are uniformly bounded. The simple-path reduction thus bounds the centered gain of any regular uncut stretch above by an effective constant. A literal uncut orbit meets each projected physical cut at most once, because the rotation is irrational. Separate the finitely many exceptional steps and the intervening regular stretches. Literal singleton transitions have bounded one-step gains, so they contribute only a uniformly bounded total. This gives $U_n\le nc+C$. Self-loop coverage and telescoping give $U_n\ge nc-C'$ from every literal start. Consequently the true uncut mean is exactly $c$ in this alternative.

*Literal prefixes, source endpoints and first resets.* Use every genuine post-reset vertex/phase state as a repeatable seed; include physical zero-score starts only as initial records. For a seed phase $t$ and a projected cut $d$, compute a possible hit time from $n\alpha=d-t+z$, with integers $n\ge0,z$, by comparing rational and $\sqrt2$ coefficients. Each cut has at most one candidate time. Simulate the finite prefix through the last such hit exactly, keeping the closed guards, both physical representatives $0,1$, every tied choice, and the complete row of live prefix scores. Record all earlier actual reset exits. Do not replace this row by a zero row or discard a source-endpoint opportunity.

For each supported prefix record, enumerate the finitely many simple vertex paths, the labels and native open cells of their changes, and a final actual reset side and source cell. Fill gaps with self-loops. Formula (11.5) gives the centered return reward as

$$
C+\sum_{i=1}^k r_{e_i}(x_i)
       +\Phi_w(x_{k+1})+g_f(x_{k+1})-c,
\qquad k\le m-1,
\tag{11.6}
$$

where $C$ contains the exact prefix score and initial potential, and $g_f$ is the physical mean gain of the final reset. The last reset counts as one elapsed edge. An empty regular tail is evaluated directly from its literal prefix record.

Successive visits of the actual seed rotation can approximate any finite list of chosen event phases in chronological order: choose each visit after the preceding one and fill intervening times with self-loops. Thus the supremum of (11.6), over all durations for this alternative, is the sum of its individual affine suprema plus $C$. This density statement does not prescribe a common duration. On open cells such a supremum is attained exactly when every affine summand is constant. Literal finite-prefix alternatives are tested separately, and an overall maximum is flagged attained if at least one maximizing alternative is attained.

Use the actual overshoot in $g_f$, including its sign and its physical output. A zero-overshoot endpoint limit from a strict clipping side is valid for the supremum only; at the endpoint the literal closed contact is uncut and is not an attained reset. Source endpoints are never made available merely by taking an affine limit. A constant reset branch is likewise evaluated with its actual eligibility and output. These conventions compute $W$ and its flags exactly in $K$, including returns affected by singleton cuts. Zero starts become repeatable states only if an actual reset lands there.

*Equality, exact value and periodicity.* A positive cycle of $W$ can be approximated by actual finite first-reset segments closely enough to retain positive total excess. They concatenate at the exact reset states and give a repeatable rate $r_0>c$. If $W$ has no positive cycle, delete its nonpositive cycles to bound every reset chain's centered gain. The initial piece and final uncut suffix have bounded centered gain too. Together with $V\ge c$, this proves (11.4).

When $V=c$, a zero cycle of attained arcs repeats at rate $c$. Conversely, an eventually periodic optimizer cannot stay uncut indefinitely: a period of length $p>0$ has uncut displacement $p\alpha+z\ne0$ for some integer $z$, incompatible with bounded physical positions. Its recurring resets, resolved by word position and exact reset state, give a literal zero-excess reset cycle. As the corresponding supremum cycle is nonpositive, every used arc attains its supremum. This proves the stated equality-case criterion.

If $W$ has a positive cycle, use its actual witness $r_0>c$. Since $U_n/n\to c$, find $h\ge1$ with $b=U_h/h<r_0$. Let $G_*$ bound all physical one-step gains above, put $C_*=h(G_*-b)$, and let $M$ be the number of exact reset states. A first-reset segment of duration $d$ has gain at most $bd+C_*$ by blocking its uncut prefix and including its last reset in the remainder. Every simple reset cycle of rate at least $r_0$ therefore has total duration at most

$$
T=\left\lfloor\frac{MC_*}{r_0-b}\right\rfloor.
\tag{11.7}
$$

Enumerate the literal returns and simple cycles up to this bound. The same intermediate-rate argument as in Theorem 10.1 bounds all longer cycles below the resulting maximum, and bounds initial and terminal residual pieces. Hence that realized maximum is exactly $V\in K$. Its cycle supplies a periodic optimizer; nonexpansiveness and primitive connectors transfer eventual-periodic attainment to each prescribed Alice start. This use of (11.7) relies on the proved uncut mean $c$ and is not justified in the positive-open-cycle alternative. $\square$

[Full proof](../q61-open-switch-cycles-20261204/proof.txt) · [Exact physical fixture](../q61-open-switch-cycles-20261204/fixture.txt)

**Example 11.2 (A zero-supremum open cycle, dense rows, and both attainment outcomes).** Use the complete physical fixture and translation-clipping payoff matrices $Q(\kappa,\tau,l,u)$ of (10.6). Put $\alpha=\sqrt2-1$, $s=1-\alpha$, and install both shifts $\alpha,\alpha-1$, with closed guards $[0,s],[s,1]$, on every ordered pair of Alice vertices $a,b$. Retain every strict clipping side. Fix $\beta\in K\cap(0,1/2]$. Assign rewards $\beta\kappa$ to the $a$ self-loops, zero to the $b$ self-loops, $1$ to both $a\to b$ edges, and $-1-\beta$ to both $b\to a$ edges.

Here $c=0$, $\Phi_a(x)=\beta x$ and $\Phi_b(x)=0$. The reduced cross rewards are

$$
r_{ab}(x)=1+\beta x,\qquad
r_{ba}(x)=-1-\beta-\beta(x+\kappa).
\tag{11.8}
$$

The largest open arc weights in the two directions are $1+\beta$ and $-1-\beta$. They are source-cell suprema, with the second using the limiting output phase $x+\kappa\to0$. The maximal elementary two-vertex cycle has weight zero; every other such cycle is nonpositive. Thus $\mathcal O$ has no positive cycle. Vertex-dependent constant offsets change arc weights by a coboundary and cannot turn this zero cycle into a strictly negative one. In particular they cannot make both directions uniformly strictly negative. Both shifts on each self-loop force the stated slopes and $c=0$ in (11.1).

From the literal zero seed at $a$, put $x_n=\{n\alpha\}$ and $M_n=\max_{0\le j<n}x_j$. All uncut color paths have the same phase. The same cycle removal also applies at the time-zero contact in this fixture, since its literal cross rewards obey the corresponding supremum bounds. The exact best uncut gains, for $n\ge1$, are

$$
A_n=\beta x_n,\qquad B_n=1+\beta M_n.
\tag{11.9}
$$

The first is realized without a vertex change; the second uses exactly one $a\to b$ change, after a maximizing initial $a$-loop prefix. Since $B_n>A_n$, the normalized row is

$$
\bigl(-1+\beta(x_n-M_n),\ 0\bigr).
\tag{11.10}
$$

Density gives $M_n\to1$, and $x_n$ has subsequential limits throughout $[0,1]$. The accumulation set is exactly $[-1-\beta,-1]\times\{0\}$. Thus the actual rows are infinite and densely accumulate on a nontrivial interval despite the zero open-cycle supremum.

To compute the full physical value, use $\Psi_a(x)=\beta x$ and $\Psi_b(x)=1+\beta$. For an edge let $p$ be the projection of its source $x$ onto its closed uncut guard and let $x'=p+\kappa$. The slack $\Psi_w(x')-\Psi_v(x)-g_e(x)$ is, respectively,

$$
\begin{array}{c|c}
\text{edge type}&\text{slack}\\ \hline
a\to a&|x-p|/2-\beta(x-p)\\
b\to b&|x-p|/2\\
a\to b&\beta(1-x)+|x-p|/2\\
b\to a&\beta x'+|x-p|/2
\end{array}
\tag{11.11}
$$

All slacks are nonnegative, including at literal endpoints. Telescoping proves $V\le0$, while uncut self-loop rotation gives $V\ge0$. Hence $V=0$.

If $0<\beta<1/2$, every strict clipping edge has strictly positive slack. Any periodic Alice word has a continuous period map of $[0,1]$ into itself and therefore a fixed phase. At that phase its period contains a strict clip, since otherwise its net displacement would be $p\alpha+z\ne0$. The period has strictly negative total gain by (11.11). Nonexpansiveness transfers this strict negative asymptotic rate to every initial score vector. A finite initial prefix cannot change it. No eventually periodic word attains $V=0$.

If $\beta=1/2$, repeat the positive-shift $a$ self-loop. The physical phase eventually stays at $1$, where its gain is $\beta\alpha-\alpha/2=0$. This attains $V=0$, with a finite connector if needed. The example therefore has dense rows and a zero-supremum open cycle for both attainment outcomes.

Finally, adding any $\varepsilon\in K_{>0}$ to both $b\to a$ rewards makes the maximal open-cycle weight $\varepsilon$. Theorem 11.1 then gives a true uncut rate strictly above zero and $V>0$. It does not assert an exact-value computation for that positive-open-cycle family. [Fixture and calculations](../q61-open-switch-cycles-20261204/fixture.txt)

## 追加锚（本行以下为增补区）

## 12. 两顶点同步物理模型：任意开转移支撑与精确值

本节续接版本 `e03d6ad7d36632226609f3743ddf1d687e979776`。这里的结构零是 Alice 开相位 max-plus 转移中的 $-\infty$，不是原生 Bob min-plus 矩阵中的缺边。

**定理 12.1.** 设 $K=\mathbb Q(\sqrt2)$。在 §§5–6 的原始离线同步物理模型中，Alice 的本原有限图恰有两个顶点，Bob 是含自环的完全两顶点图且首尾顶点自由；所有收益属于 $K$。给定包含零的物理分差不变闭区间 $X=[a,a+L]$，其中 $a,L\in K$、$L>0$，以及无理数 $\alpha\in K\cap(0,1)$。假设每条非恒定 uncut 分支在其**原本的闭守卫**上是平移，位移属于 $L(\alpha+\mathbb Z)$；恒定分支与严格裁剪分支按真实物理更新作为精确 reset，保留原收益。允许开相位转移的任意结构零和任意 $K$ 值收益，不要求固定所选置换、负切换余量或有限归一化行。存在终止算法计算精确离线值 $V\in K$，并判定是否存在达到 $V$ 的最终周期 Alice 词；结论也适用于任意指定 Alice 起点。

**证明要点及依赖。** 完整论证见 [proof.txt](../q61-two-color-synchronized-20261204/proof.txt)。令 $t=(x-a)/L\pmod1$，所有非恒定 uncut 步投影为 $R(t)=t+\alpha$。有限划分包括进位、守卫、收益公式和 reset 输出；圆周原点的两个物理代表必须分开，所有单点按实际闭守卫模拟。以 $U_n$ 表示自由初相位、自由 Alice 首尾的长度 $n$ 虚拟 uncut 最大均值增益，其值可由有限开胞及单点枚举精确求得。min-plus 非扩张性和有界终端分差给出虚拟增益与同词零行自由 Bob 端点收益的统一误差界。

1. **支撑消亡与秩一。** 在有效旋转字上，以有限 Boolean 乘积自动机及 Muchnik–Pritykin–Semenov 定理 3.1.6 判定是否有实现于非空开相位集的空乘积。其有界间隔复现、闭守卫紧致性与有限分支性给出字面 uncut 寿命上界，归约到 §5 的有限物理图。无消亡时，一个没有有限完美匹配的两阶字母只能支撑于一行或一列，因而秩一，仍用 §5。其余字母选取最大总收益的完美匹配 $\pi(t)$（固定方式破同分），并选定实现其收益 $w(t,i)$ 的真实边。另以有限 Boolean 自动机判定是否存在完全支撑的开乘积。

2. **完全乘积分支与交替置换。** 记 $\rho(t)=(w(t,0)+w(t,1))/2$、$\mu_0=\int\rho\in K$。两条所选路径总收益为 $2\sum\rho$，故始终有 $V\ge\mu_0$。若无实现的秩一因子，两阶差分映射为裁剪平移或反射，任一非恒定复合都有开区间在每步使用所选匹配，允许匹配随相位交替。一个完全支撑因子的有界间隔复现，使任意长行程前后、以及向后作有界延伸后的可选输入分差一致有界。非扩张性给出每段固定正规行程的最优增益为该段 $\sum\rho+O(1)$，误差一致有界。两条所选路径各有同一极限平均值 $\mu_0$。字面切点仅造成有界多个例外。算法并行搜索秩一因子、$\mu_0$ 的充分 Bellman 证书和下述严格见证；没有假设已经判定“永无秩一”。

3. **稀疏分支。** 若没有完全支撑乘积，沿所选置换运输两色标签。任何反向的两次可选偏离都会与两条所选路径合成完全支撑乘积，所以每条正规路径至多偏离一次。所选提升 $T(t,i)=(Rt,\pi(t)i)$ 是秩至多二的非周期区间交换。依 Boshernitzan 定理 1.1、2.16–2.17 及续篇 §§63、65，有效求其至多两个极小分量和精确均值 $\mu_D\in K$。连接轨道由 $n\alpha=d'-d\pmod1$ 的系数比较和逐步验色求得。紧致双侧编码的所有不变测度具有 Lebesgue 基边缘，边界轨道零测，因而唯一遍历性给出所有正规行程的一致平均。于是 $U_n/n\to\mu:=\max_D\mu_D$，且 $V\ge\mu$；完全乘积分支无秩一时取 $\mu=\mu_0$。

4. **临界刚性与有限 LP。** 当 $V=\mu$，令 $h_i(x)$ 为所有有限物理路径的中心化增益上确界（含空路径）。它有统一有效界 $0\le h\le W$：若路径长 $n$、增益 $G$，物理比较误差为 $C$，用长度 $d$ 的本原连接词闭合，单步收益绝对值界为 $M$，则自由端点逐块下界给出
   $$V\ge\frac{G-C-dM}{n+d},\qquad G-n\mu\le C+d(M+|\mu|).$$
   同时 $h$ 为 $1/2$-Lipschitz，并满足每条真实物理边的 Bellman 不等式。临界分量上所选边松弛的积分为零，故在开胞恒零；导数沿交换不变，遍历性迫使 $h$ 在每个临界图表仿射。全部分量临界时，连续拼接的有限仿射未知量及全部物理边不等式构成精确 $K$-LP；单侧端点和真实单点分别检查，不作圆周端点粘合。

   稀疏情形若有次临界分量，每个分量在正规相位各占一片，偏离只能改变分量一次。次临界所选段具有有效上界 $C_0-\varepsilon n$。取有限截断使长段连同端部费用严格低于 $-W$；保留精确 seed 值、临界仿射值，以及 seed→seed、seed→临界、临界直接 reset、临界→次临界→reset 的有限宏不等式。各 seed 先按真实轨道模拟至最后一次切点之后，记录此前 first reset 与存活轨道的精确收益，再处理无切点尾部；截断加入这些前缀费用。有限开宏按源、目标公式细分并验单侧端点。必要性来自真实 $h$，充分性来自宏拼接望远镜求和与被省略长段的严格负余量，无须为次临界整片构造仿射势。

5. **严格值的有限时长截断。** 在等值检验必要的分支，失败意味着 $V>\mu$。闭合足够盈利的长词得到高于 $\mu$ 的周期下界。固定词若永远 uncut，其真实分差每周期平移 $L(p\alpha+z)\ne0$，反复累积不可能留在 $X$；不能仅从圆周周期作此结论。有限 reset 状态与词位置给出字面 reset 周期，率 $r>\mu$。枚举可找到 $m$ 使 $b=U_m/m<r$。若单步上界为 $G_*$、reset 状态数为 $q$，每个时长 $d$ 的 first-reset 段增益至多 $bd+C_*$，其中 $C_*=m(G_*-b)$。率至少 $r$ 的简单 reset 周期因此时长至多 $\lfloor qC_* /(r-b)\rfloor$。有限枚举的最高周期率就是 $V\in K$；删圈及最终 uncut 后缀估计证明全局上界，重复该真实周期证明达到。

6. **等值时的实际 tight return。** 取有限系统的精确 $K$ 解。零松弛 first-reset 段必须由 tight 边或 tight 宏组成；被截去的长次临界段严格不 tight。非负仿射松弛在开胞内部为零，当且仅当恒零。有限精确前缀处理单点机会及 ready entry 的真实相位；随后用有限子集自动机跟踪 tight 临界路径及指定 tight reset 出口。在该 seed 的有效一致复现旋转编码上，存在被接受前缀是 MSO 可判定命题，肯定后有限枚举恢复实际词。所得有限图只含**实际字面 first-reset 返回**，不是开闭包或上确界边。图有圈当且仅当有最终周期达到词：充分性由真实 reset 状态拼接及势差消去；必要性由上述真实位移论证保证反复 reset，再由零总松弛迫使各返回 tight。证毕。

**Example 12.2（值为一、无最终周期达到，且归一化行无限）.** 取 $X=[0,1]$、$\alpha=\sqrt2-1$、$\beta=1/4$，令 $S=(1/5,1/4)$、$J=1_S$（两端点取零），
$$m(t)=\max(0,\min(t,1/4)-1/5),\quad F_a(t)=\beta(t-m(t)),\quad F_b(t)=\beta m(t).$$
按 $0,1/5,1/4,2-\sqrt2,11/5-\sqrt2,9/4-\sqrt2,1$ 划为六个开胞。每胞取旋转位移 $k\in\{\alpha,\alpha-1\}$，所选置换为 $\pi_t(i)=i\mathbin{\mathrm{xor}}J(t)\mathbin{\mathrm{xor}}J(t+k)$；六胞换位标志为 $0,1,0,0,1,0$，故并非常置换。对每胞 $[l,u]$ 及每个 Alice 有序顶点对添加一条独立边：所选位置取常数 $\tau=1+F_j(t+k)-F_i(t)$，其余取 $\tau=-2$，Bob 矩阵为
$$\begin{pmatrix}\tau+k/2&\tau-k/2-l\\\tau+k/2+u&\tau-k/2\end{pmatrix}.$$
共 24 条边，Alice 与 Bob 均完全且含自环。实际更新是 $p=\operatorname{clamp}(x,l,u)$、$y=p+k$、$g=\tau-|x-p|/2$；相邻闭守卫不合并，进位处的输出 $0,1$ 均保留。

每条边满足 $g\le1+F_j(y)-F_i(x)$，严格裁剪的松弛至少 $|x-p|/4>0$；非所选边另有至少 $11/4$ 的松弛。故 $V\le1$。从零相位沿所选旋转路径，增益为 $n+F_{i_n}(t_n)-F_{i_0}(0)$，所以 $V=1$。任一周期词的连续物理周期映射有不动点；全 uncut 会产生非零真实位移，故该不动周期含严格裁剪，率严格小于一。非扩张性把该率转移到任意初始行，有限前缀不改变它，因而没有最终周期达到词。

用 $F$ 规范并运输所选标签后，每个所选收益为一，其余为 $1+r$，$r\in[-13/4,-11/4]$。任意长 $n$ 的正规产品两条运输对角元恰为 $n$，非对角元严格小于 $n$；故所有实现的开因子都非 max-plus 秩一。从 Alice $a$ 与零 Bob 行起，令 $P(t)=F_{J(t)}(t)$、$Q(t)=F_{1-J(t)}(t)$，则两个运输终点的最优 uncut 标量分数为
$$A_n=n+P(t_n),\quad B_n=n+Q(t_n)+D_n,\qquad D_n=\max_{0\le j<n}[-3+P(t_j)-Q(t_{j+1})].$$
零偏离与一次偏离分别最优，更多偏离由上述严格费用排除。$D_n\uparrow-111/40$；在固定 $a,b$ 次序的图表 $1/4<t<2-\sqrt2$，分差为 $t_n/4-1/40-D_n$，稠密性给出包含 $[17/6,23/8]$ 的聚点集。因此实际零 seed 的归一化 Alice 终点分数行无限；这不是把 Bob 行的两个坐标误作两个 Alice 终点。

[完整构造与计算](../q61-two-color-synchronized-20261204/fixture.txt)附有精确 $K$ 算术 `PASS`：312 次分段仿射端点/内部检查，长度至 8 的全部 132 个正规行程图表，256 个非秩一产品，768 步字面旋转、3070 次原生 Bob 行更新，1312 个短合法词对原始自由端点 Bob 穷举（33696 条 Bob 游走），以及长度至 3 的 1884 个连通周期词的精确不动点严格差检查；记录中有 374 个不同终点分差和 9 次 $D_n$ 记录更新。有限重放验证实现与端点约定；无限性、所有长度的非秩一及无最终周期达到均由以上解析论证保证。

**Example 12.3（次临界片内的一步与字面重置）.** 取 $X=[0,1]$、$\alpha=\sqrt2-1$、$s=1-\alpha$、$p=1-2\alpha$、$q=p+1/20$、$\delta=1/10$。两个 Alice 顶点各有位移 $\alpha$ 与 $\alpha-1$ 的自环，其闭守卫分别为 $[0,s]$ 与 $[s,1]$。顶点 $a$ 的自环未裁剪收益均为 $1$，顶点 $b$ 的均为 $1-\delta$。唯一的 $a\to b$ 边在闭守卫 $[p,q]$ 上平移 $\alpha$，未裁剪收益 $1$。唯一的 $b\to a$ 边在整个物理区间上重置到 $p$，Bob 矩阵两行均为 $(1+\delta+p/2,1+\delta-p/2)$，其真实均值增益是 $1+\delta-x/2$。

开相位转移为上三角，所选两分量的均值为 $1$ 和 $9/10$。势 $h_a(x)=0$、$h_b(x)=\max(0,\delta-x/2)$ 满足所有物理边在基准 $1$ 的 Bellman 不等式。由 $(a,p)$ 出发依次取 $a\to b$、$b$ 的负位移自环与重置。在闭接触 $s$，中间一步将相位送到 $0$，使三步总收益恰为 $3$，并返回 $(a,p)$。改取在该点同样合法的正位移自环会使重置收益少 $1/2$。因此 $V=1$ 可由最终周期词达到。精确重放核对了 70 次 Bellman 分片检查、240 个合法词与 6,216 条自由端点 Bob 路径。[算例证明](../q61-two-color-synchronized-20261204/sparse-fixture.txt)

## 追加锚（本行以下为增补区）

## 13. 两个 Alice 顶点、真实宽度小于两倍相位单位的首返归约

本节续接 Theory 版本 `2fd52d5b471f122499c48d5d708704fe20ece5b3`，保留 §§5–6、12 的原始离线物理模型和自由 Bob 端点约定。这里 $L$ 始终是共同相位单位，$W$ 是给定物理区间的实际宽度；两者不能互换。完整推导见 [proof.txt](../q61-two-alice-first-return-width-20261204/proof.txt)。首返块保留每一步的真实高度，仿射势只赋给临界首返图表。

**定理 13.1（宽度小于 $2L$ 的精确值与最终周期达到判定）.** 设 $K=\mathbb Q(\sqrt2)$。Alice 的有限本原有向多重图恰有两个顶点，Bob 是含自环的完全两顶点图，Bob 的首尾顶点自由，原生收益矩阵的所有元素属于 $K$。给定包含零的真正物理不变闭区间
$$
X=[a,a+W],\qquad a,W\in K,\quad 0\le W<2L,
$$
以及 $L\in K_{>0}$ 和无理数 $\alpha\in K\cap(0,1)$。假设每条非恒定 uncut 分支在其原本的闭守卫上是平移，位移属于 $L(\alpha+\mathbb Z)$，uncut 均值增益属于 $K$；恒定分支和严格裁剪分支按真实输出与原收益作为 reset。允许 Alice 开相位转移的任意结构零和任意 $K$ 值收益。

则存在终止算法，计算原始离线值 $V\in K$，并判定是否存在达到 $V$ 的最终周期 Alice 词；对任意指定 Alice 起点亦然。无需给定秩一窗口、固定所选置换、负切换余量或有限归一化行。宽度假设针对包含零且对所有原始边不变的闭区间，不是只对某条优化轨道成立的轨道包络。

**证明.** 写 $R(t)=\{t+\alpha\}$，$t=(x-a)/L\pmod1$。物理状态保留实数 $x$ 和 Alice 顶点。闭守卫接触仍是合法 uncut 步；严格裁剪侧的零超调极限仅可用于极限不等式，不能当成实际 reset。圆周同相位的不同物理代表，包括端点，分别保存并以原始 min-plus 更新求值。有限切点集合包括进位、守卫、收益公式、reset 输出及后续辅助图表的边界。

若 $W<L$，相位像缺一个非空开弧。由无理旋转的有限反向覆盖，可有效求所有相位进入该弧的统一时间界，所以字面 uncut 寿命有界。枚举实际 reset 状态和有限 uncut 段，应用 §5 的有限物理图算法。以下设 $L\le W<2L$，并置 $\sigma=W/L-1\in[0,1)$。

1. **在真正双轨截面上诱导。** 选取端点在 $K$ 中的非空开区间 $J\subset(\sigma,1)$。每个 $t\in J$ 只有一个物理代表 $a+Lt$，故其纤维恰有两个 Alice 轨道，尽管 $X$ 的其余部分允许两个高度。这里 $J$ 是相位旋转的实际首返截面，不是忽略中间物理高度的形式两色投影。对形式区间交换可另取半开端点约定；这不改变原始物理闭守卫。

由有限覆盖检验求 $N\ge1$，使每个相位至多 $N$ 个原始旋转步进入 $J$。在有限多个开胞上，首返时间 $\ell(t)\in\{1,\ldots,N\}$ 恒定，且
$$
R_J(t)=R^{\ell(t)}t.
$$
将每个分支按其全部 $\ell(t)$ 个原始步遇到的守卫和切点细分。对应的 $2\times2$ max-plus 矩阵 $B(t)$ 是原始 uncut 转移的真实乘积：中间允许全部真实高度，首尾则是 $J$ 的两个 Alice 轨道。每个有限矩阵元存放一条实现最大值的原始边词，其收益为各原始增益之和，时长为 $\ell(t)$。因此诱导字母的一步不是物理的一步。

非空开宏行程的实现集可用 $K$ 区间算术精确计算；它是有限个原始旋转行程的开实现集之并，长度至多为宏长度的 $N$ 倍。对其中任一非空开区间作有限反向旋转覆盖，得到可计算的复现界，也得到以首返次数计的复现界。选择避开全部切点轨道的可计算基点，所得诱导 Morse 编码具有这同一因子语言与有效一致复现调节函数。来自精确物理 seed、越过最后一个切点后的诱导尾字也具有同一语言和可计算调节函数。故 §12 的有限 Boolean 自动机与 Muchnik–Pritykin–Semenov 定理 3.1.6 的 MSO 支撑、前缀判定可在这里使用；不能仅凭抽象“回归”代替有效复现。

2. **继承完全／稀疏支撑论证。** 若某个实现的开诱导因子乘积为空，它的有界间隔复现排除无限字面 uncut 路径；闭守卫紧致性与有限分支性给出有限寿命，回到有限 reset 图。若出现实现的加性秩一因子，则其首尾 $J$ 纤维就是完整的原始活跃矩形；展开宏词得到 §5 所需的真正原始秩一因子，而非从较大矩形任取一个秩一子块。无空因子后，缺少有限完美匹配的两阶字母支撑于一行或一列，也属此归约。

其余字母选择最大总收益完美匹配 $\pi(t)$，固定方式破同分并保存真实见证词，记所选收益为 $w(t,i)$，$\rho(t)=(w(t,0)+w(t,1))/2$。有限 Boolean MSO 判定是否有完全支撑的开诱导乘积。

若有完全因子且无秩一因子，§12 的裁剪平移／反射的非平坦复合论证原样适用于 $B$。完全因子的有界间隔复现一致控制所选前后分差；两条所选路径各自的收益及零行乘积的最大收益都等于 $\sum\rho+O(1)$。若无完全因子，沿 $\pi$ 运输两标签；两个相反偏离会造出完全支撑乘积，因此任一正规宏路径至多偏离一次。这里的“偏离”是宏矩阵的运输标签偏离，内部原始词始终由真实乘积负责。

所选提升 $T_J(t,i)=(R_Jt,\pi(t)i)$ 是两片上的非周期区间交换，长度和位移在 $K$ 中，秩至多二。$R_J$ 唯一遍历：将其不变概率按有界首返塔提升回 $R$，归一化后只能是旋转的 Lebesgue 测度，再限制回 $J$ 即得归一化长度。Boshernitzan 的秩二唯一遍历性及有效有限极小分量构造按 §§6、12 使用。投影切点之间的连接先由
$$
n\alpha=d'-d\pmod1
$$
作精确系数比较；正的原始经过时间 $n$ 至多一个。然后逐支迭代首返映射并累计 $\ell$，直至达到或超过该时间，以核对提升后的片标签。不能把宏次数误当成这个连接时间。

为获得对所有正规行程的一致平均，使用记录每个宏内部完整原始旋转行程的紧致双侧编码。拼接这些记录恢复原始 wrap 编码，且原始时间间隙有界，故编码连续投影到原始圆周。任一编码不变概率按整数屋顶 $\ell$ 悬挂后，基边缘是旋转 Lebesgue 测度，所以投影边界轨道零测。极小分量的唯一遍历性于是给出连续有限柱收益及时间函数的一致平均，而不只给几乎处处结论。

3. **率必须除以原始经过时间。** 完全因子、无秩一情形的 uncut 物理率为
$$
\mu_0=\frac{\int_J\rho(t)\,dt}{\int_J\ell(t)\,dt}.
\tag{13.1}
$$
每个所选分量的两路径有同一比率；即使存在秩一，$\mu_0$ 仍是 $V$ 的下界，因为两条所选路径的总收益为 $2\sum\rho$。稀疏情形取
$$
\mu=\max_D\mu_D,\qquad
\mu_D=\frac{\int_D w}{\int_D\ell},
\tag{13.2}
$$
其中积分是在真实提升分量的各区间图表上取长度积分。分子、分母均在 $K$，分母正，故所有这些率在 $K$。至多一次偏离仅插入有界费用并分开两段真实分量行程。

每段正规原始行程在首末各至多丢弃 $N$ 个步；字面切点只被命中有限多次，相关例外步另行精确处理。这些一致有界的片段不改变极限。若 $U_n$ 是自由物理初相位和自由 Alice 首尾的长度 $n$ uncut 最大增益，则在相应分支
$$
U_n/n\longrightarrow\mu.
$$
各 $U_n$ 仍由原始闭守卫开胞及单点的有限划分精确计算。min-plus 非扩张性和有界 Bob 终端分差给出同词虚拟增益与零行自由端点收益的统一误差；本原连接词转移指定 Alice 起点的下界。因此 $V\ge\mu$。这里没有用宏字母数归一化原始离线值。

4. **只在 $J$ 的临界图表上用仿射刚性。** 当 $V=\mu$，§12 的闭合词估计给出有界、$1/2$-Lipschitz 的真实物理 Bellman 势 $h$，满足每条原始边的不等式。用 $B$ 的所选见证词迭代这些不等式，中心化宏收益是 $w-\mu\ell$。临界分量上其积分为零；非负松弛故在各开图表恒零。对平移求导，导数沿所选提升不变，遍历性和绝对连续性迫使 $h$ 在有限个临界 $J$ 图表上仿射。此结论不延伸为双高度区内的仿射断言。

有限证书只保留临界 $J$ 图表的仿射未知量，以及精确 reset 和零 seed 的独立数值，均限制于一个有效势界 $[0,H]$。在完全因子的 $\mu_0$ 等值证书中，所有 $J$ 图表均按临界处理。为跨越其余区域，使用下列真实原始片段。

对每个 seed，以系数比较求其与全部选定切点的最后可能相遇时间，按原始闭守卫模拟至离开最后切点的那一步，记录此前所有实际 first reset 及存活轨道的精确前缀收益。此后至多 $N$ 步到首次 $J$ 入口，继续记录途中 first reset 和真实入口收益。正规 first-reset 返回的中部用完整 $J$ 首返块；末部从最后一次 $J$ 访问出发，在下次访问前 reset，故是至多 $N$ 步的原始片段。按实际行程、源和映射目标图表细分，末片段增益在每胞仿射。

这样，即使全部分量临界，证书也只需 seed→$J$、$J$→$J$ 和有界 $J$→reset 的真实转移，不需要为原本可能非线性的临界双高度区域猜一张全局仿射势。对无 $J$ 访问的短返回直接枚举。单侧端点仅测试该公式的闭包不等式；实际端点机会由字面记录单独保存。

若有次临界分量，$w-\mu\ell$ 的宏平均严格为负。一致平均给出有效的负漂移和宏长度截断，将精确原始前缀、末片段收益及势界加入后，将所有势限制在 $[0,B]$，其中 $B=C+d(M+|\mu|)$ 来自闭合词比较。选取截断使省略段的中心化收益连同这些有界费用严格小于 $-B$。正规完整块序列至多换分量一次。保留有限 seed→seed、seed→临界、临界→临界及临界→次临界→reset 宏；临界到临界的约束包含每个有限转移元。临界出口依源、末片段守卫和目标图表划分。reset 前全是平移，uncut 增益在胞内为常数，故所得不等式仍为精确 $K$-线性不等式。先加入辅助图表断点的有限投影，再计算最后切点与 seed 专属截断，避免漏掉后添断点的字面命中。

必要性来自真实 $h$；充分性由上述宏覆盖和望远镜求和，长次临界余项严格受控，最终未完整块只添有界量。故有限 LP 精确判定必要分支的 $V=\mu$。完全因子情形继续沿用 §12 的三路交错搜索：实现秩一因子、充分等值 LP、以及真实严格见证。LP 失败本身不被当成已排除秩一的证据。

5. **严格值和 tight 返回。** 严格见证是一个实际 reset 周期率 $r$，连同原始物理时域的 $m$，满足 $r>U_m/m$。令 $b=U_m/m$，原始单步增益上界为 $G_*$，精确 reset 状态数为 $q$，$C_*=m(G_*-b)$。first-reset 段按原始时长 $d$ 的增益至多 $bd+C_*$，故率至少 $r$ 的简单 reset 周期时长至多
$$
\left\lfloor qC_* /(r-b)\right\rfloor.
\tag{13.3}
$$
§12 的有限枚举、删圈和余段估计遂给出真正达到的精确 $V\in K$。没有用可变首返块数替换此时长界。

等值时取精确可行势。有限精确 seed 前缀与有界原始末片段保留所有字面 tight 机会；被截去的长次临界段严格不 tight。正规开胞内非负仿射松弛为零，当且仅当该胞公式恒零。对实际 ready entry 的无切点诱导 Morse 字，用有限前缀自动机跟踪 tight 块和可能 tight 出口，并在谓词和权重中保留真实 first-return 及末片段的时长。有效一致复现使存在被接受前缀成为 MSO 可判定命题；肯定后枚举恢复真实词。所得图的弧是实际 tight first-reset 返回，不是未达到的上确界或开闭包的虚构弧。

图中可达 tight 圈在精确物理 reset 状态拼接，给出最终周期达到词。反之，长度 $p>0$ 的固定周期若永久 uncut，其每周期真实位移为 $L(p\alpha+z)\ne0$，不可能永远留在有界 $X$；因此最终周期词反复 reset。在有限词位置及真实 reset 状态上取循环，等值时零总松弛迫使每段返回 tight。这证明判定的必要性，并完成定理。$\square$

本节使用 §12 的完全／稀疏两轨证明、§5 的真实矩形秩一归约和 §§6、12 的编码与区间交换工具；外部依据仍是 Muchnik–Pritykin–Semenov，arXiv:0903.5316v1，定理 3.1.6，以及 Boshernitzan，*Rank Two Interval Exchange Transformations*，ETDS 8 (1988)，定理 1.1、2.16–2.17。本结论不覆盖 $W\ge2L$ 或任意数量 Alice 顶点的无证书情形。

**Example 13.2（无 $\beta$ 参数、不可缩成宽度一的 $5/4$ 物理 fixture）.** 取 $L=1$、$\alpha=\sqrt2-1$、$X=[0,5/4]$。在两个 Alice 顶点的每个有序对上，分别安装位移 $k=\alpha$、闭守卫 $[l,u]=[0,5/4-\alpha]$，及位移 $k=\alpha-1$、闭守卫 $[1-\alpha,5/4]$ 的边。跨顶点收益 $\tau=1$，自环收益 $\tau=0$。原生 Bob 矩阵为
$$
Q(k,\tau,l,u)=
\begin{pmatrix}
\tau+k/2&\tau-k/2-l\\
\tau+k/2+u&\tau-k/2
\end{pmatrix}.
\tag{13.4}
$$
它的实际更新为 $p=\operatorname{clamp}(x,l,u)$、$y=p+k$、$g=\tau-|x-p|/2$，全部严格裁剪侧仍在游戏中。另在每个 Alice 顶点加一条恒定 reset 自环，Bob 两行同为 $(-2+5/8,-2-5/8)$。从 $x\ge0$ 的实际增益是 $-2-x/2$，输出恒为 $5/4$；不能把这个物理增益误记成对所有输入恒为 $-2$。

所有边把 $X$ 映入 $X$。从真实零分差出发，只取一条上述 reset 自环就到达 $5/4$，因而任何包含零且对全体边不变的闭区间宽度至少为 $5/4$。这是一条真实边词的可达性证明，不是只声称某个辅助相位模型需要较宽区间。另从零起点连续取三条跨顶点边，符号 $++-$ 与 $+++$ 分别到 $3\alpha-1$ 与 $3\alpha$，均全程 uncut、增益为三，且同相位、相差一，故两高度确实可达。四条连续正位移跨顶点边的第四步严格裁剪到 $5/4$；其总均值增益为 $4-(4\alpha-5/4)/2$，原始自由 Bob 端点收益为 $4-2\alpha$。

选 $J=(1/4,1)$，记 $s=1-\alpha$、$b=5/4-\alpha$。其正规首返图表为
$$
\begin{array}{c|c|c}
t\text{ 的开胞}&\ell(t)&R_J(t)\\ \hline
(1/4,s)&1&t+\alpha\\
(s,b)&2&t+2\alpha-1\\
(b,1)&1&t+\alpha-1
\end{array}
\tag{13.5}
$$
中间胞第一步可以走到低高度 $t+\alpha-1$，也可以走到高高度 $t+\alpha$；下一步分别取正、负平移，均在同一个实际位置首返。$t=s$ 首步的两个闭接触输出为 $0,1$，第二步均可回到 $\alpha\in J$。$t=b$ 首步的两个闭接触输出为 $1/4,5/4$，其共同相位 $1/4\notin J$，第二步均可到 $1/4+\alpha\in J$。这些字面规则独立于形式半开交换，不把 $0$ 与 $1$ 粘成一个物理状态。$J$ 自身端点仍按原始物理规则处理，不强行视为开 $J$ 内的点。

对每个实际首返块，存在与所有 Alice 颜色选择共用的合法 uncut 相位路径。固定原始时长 $\ell$ 时，全换色路径收益为 $\ell$，在其奇偶性规定的两个首尾位置实现；另外两个矩阵位置用恰一个自环实现 $\ell-1$。因此，运输全换色置换后，任意总原始时长 $d$ 的正规诱导乘积精确为
$$
\begin{pmatrix}d&d-1\\d-1&d\end{pmatrix}.
\tag{13.6}
$$
所有开乘积完全支撑，却始终保留严格非对角缺陷，绝不加性秩一。其每块 $\rho=\ell$，故 (13.1) 给物理 uncut 率一，而非“每首返一次奖励一”。

所有原始物理边增益至多一；uncut 全换色旋转在零起点可无限进行，每步增益恰一。取低代表 $x_n=\{n\alpha\}$，实际零行自由 Bob 端点收益精确为 $n-x_n/2$，所以 $V=1$；没有声称有限时域收益恰为 $n$。此外 $|J|=3/4$，$\int_J\rho=\int_J\ell=1$，故每宏平均奖励是 $4/3$，而原始物理率才是一。反之，对任何连通周期 Alice 词，连续物理周期映射在 $X$ 有不动点。在该不动周期中，若含恒定低 reset，已有严格小于一的步；若不含，则全 uncut 会给非零位移 $p\alpha+z$，故必有严格裁剪，其增益严格小于一。其余各步至多一，周期总增益严格小于周期长度。非扩张性把该严格较低的周期率转移至任意初始 Bob 行，有限前缀不改变它。因此不存在达到 $V=1$ 的最终周期词。

本例的双高度都实际可达，首返时长有两个值，且所有长度的开乘积均非秩一。[物理 fixture](../q61-two-alice-first-return-width-20261204/fixture.txt) 与 [完整证明](../q61-two-alice-first-return-width-20261204/proof.txt) 分别给出构造和一般归约。已读取 `replay-result.json`，其状态为 `PASS`：46 个原生仿射片探针，深度 1 至 8 的正规宏行程数依次为 3、5、7、9、11、13、15、17（深度 8 的最大原始时域为 12），两种 Alice 起点的 1560 个短合法词对照 44440 条自由端点 Bob 游走，784 个闭周期词的精确不动点严格差检查，以及 1024 个原始 uncut 步。回放还分别检查内部字面边界和排除的 $J$ 端点。这里仅引用已见回放记录，并未重新运行；有限回放佐证实现及端点规则，所有长度非秩一、精确值与无最终周期达到仍由上述解析证明保证。

## 追加锚（本行以下为增补区）

## 14. 任意有限 Alice 图上的复现双列物理瓶颈

本节续接 *Weighted Synchronized Quadratic Strips* 的共享 Theory pin `4e006b555860416efa61c112c0e960a601213b3b`，沿用 §§5–6、12–13 的原始离线模型、闭守卫和自由 Bob 首尾约定。这里限制的是某个真正原生 uncut 因子的全部输出支撑；Alice 顶点数、物理宽度和其他相位上的真实轨道数均不受二阶限制。完整归约见 [proof.txt](../q61-two-column-physical-bottleneck-20261204/proof.txt)。

**定理 14.1（可判定的复现双列证书、精确值与实际最终周期达到）.** 设 $K=\mathbb Q(\sqrt2)$。Alice 是任意有限本原有向多重图，Bob 是含自环的完全两状态图，Bob 的初末状态自由。所有原生收益矩阵元素属于 $K$。给定包含零、对全部原始边不变的真正物理闭区间
$$
X=[a,a+W],\qquad a,W\in K,\quad W\ge0,
$$
以及共同相位单位 $L\in K_{>0}$、无理数 $\alpha\in K\cap(0,1)$。所有非恒定 uncut 分支在其原本闭守卫上为平移，位移属于 $L(\alpha+\mathbb Z)$；守卫端点、分支数据和 uncut 均值增益全部在 $K$ 中。恒定分支和严格裁剪侧按原始输出与收益保留为实际 reset；闭守卫接触仍属合法 uncut。

以共同固定的“其 Alice 顶点及物理整数高度”集合索引原生开相位 max-plus 转移。假设存在一个实现于非空开相位区间的有限原生因子，其完整乘积至多有两个非空输出列。该证书的存在性可判定，并可在肯定时恢复一个因子及其非空开实现区间。在有证书的输入类上，存在终止算法计算原始离线精确值 $V\in K$，判定是否有达到 $V$ 的实际最终周期 Alice 边词，肯定时恢复这样的词；任意指定 Alice 起点均可处理。这里不要求 $W<2L$，不限制总原生轨道数，也不把较大乘积的任意二列子块算作证书。

**证明.** 令 $t=(x-a)/L\pmod1$，$R(t)=\{t+\alpha\}$。将进位、原始闭守卫、收益分支及 reset 输出的相位边界加入有限划分。物理整数高度的可能集合有限；不同高度即使同相位或属于同一 Alice 顶点也分别保留。所有单点按原始物理更新处理，不以圆周端点粘合或单侧极限虚构实际 reset。

1. **证书与两个首返端点的前史。** 有效一致复现的开旋转编码上，有限 Boolean 支撑乘积自动机可识别“非空列数至多二”。§§12–13 的因子语言/MSO 判定决定是否存在这样的有限因子；恢复候选后，以精确 $K$ 区间算术检查非空开实现。空乘积通过有界间隔复现及闭守卫紧致性给出字面 uncut 寿命界；一个非空列的乘积本身是支撑矩形上的加性秩一乘积。两者均回到 §5 的原生精确归约。

余下取长度 $k\ge1$、恰有两个非空列的原生加权因子 $B$。选非空 $K$ 端点开区间 $I$ 实现它，必要时细分、缩小，使
$$
J=R^k(I)
$$
是避开全部原生相位边界的普通开区间，且两列对应的终端物理轨道 $S=\{s_0,s_1\}$ 在整个 $J$ 有效。每个 $t\in J$ 的真正前 $k$ 个正规转移恰为 $B$。故任何至少已有 $k$ 步 uncut 历史、在 $t$ 结束的物理路径只能结束于 $S$；反之，每个 $s_i\in S$ 都有一条从某个合法虚拟物理起点出发、按该前史到达它的长度 $k$ 路径。后一句只保证支撑，不对累积收益作等同假设。

在 $J$ 上作真正首返，按有限原始行程细分，得到首返时间 $\ell(t)\le N$，其中 $N$ 由旋转的有效有限覆盖求得。宏矩阵先乘全部原生转移，保留全部中间高度和 Alice 顶点，最后才把两个端点限制到 $S$。这一限制不丢失从 $S$ 出发的 uncut 路径：在起始端为给定的 $s_i$ 接上上述 $B$ 前史；到达返回端时，拼接路径已有至少 $k$ 步，其最后 $k$ 步仍是该端点的真正前史 $B$，所以不能落在 $S$ 外。即使 $\ell(t)<k$，最后 $k$ 步跨过起始截面，论证仍成立。因此两个首返端点都使用了 $B$，而非只在入口选取一个方便的子块。每个有限宏矩阵元均保存实际原始边词、收益和原始经过时间。

2. **宏空乘积及秩一乘积确实提升为原生 $BQ$。** 设 $Q$ 是某个非空开集上实现的有限诱导乘积。此处 $BQ$ 表示先走原生 $B$ 再展开宏词 $Q$ 的完整原生乘积，而不是形式上只乘一个任意选取的二阶 minor。起始 $B$ 的全部终点在 $S$，从 $S$ 出发的展开路径在每个首返端点仍在 $S$，故该二阶限制已计算所有可能的后继路径。

若 $Q$ 在 $S$ 上为空，则完整 $BQ$ 为空，给出真正原生空因子。若 $Q$ 非空且在其支撑矩形上为加性秩一，写
$$
Q_{ij}=u_i+v_j\quad(i\in A,\ j\in C),
$$
其余元为 $-\infty$，则完整原生乘积的有限部分满足
$$
(BQ)_{rj}=\max_{i\in A}(B_{ri}+u_i)+v_j\qquad(j\in C).
\tag{14.1}
$$
其支撑为有效输入行与 $C$ 的直积。由于 $A$ 中每个输入列在 $B$ 中非空，乘积非空；因而这是实际原生矩形秩一因子。把 $Q$ 的开实现集沿 $R^{-k}$ 拉回，便得到 $BQ$ 的非空开实现。不能省略这段前史而直接将宏秩一当成较大原生矩阵的秩一。§5 的归约于是适用。

3. **两轨算法及物理率。** 其余部分使用 §§12–13 的完全／稀疏支撑论证。诱导编码的有效一致复现来自有限原始行程细分与原旋转的有效覆盖，不能仅以抽象复现替代。有限 Boolean 自动机判定有无完全支撑开诱导因子。没有有限完美匹配的非空二阶矩阵已属矩形秩一情形；否则选择最大总收益完美匹配 $\pi(t)$，固定破同分，保存两条真实见证宏，收益记为 $w(t,i)$，并置 $\rho=(w(t,0)+w(t,1))/2$。

有完全因子而无加权秩一因子时，完全因子的有界间隔复现控制所选两路径的前后收益差，给出精确 uncut 物理率
$$
\mu_0=\frac{\int_J\rho(t)\,dt}{\int_J\ell(t)\,dt}.
\tag{14.2}
$$
没有完全因子时，沿所选置换运输支撑标签，任一 cut-free 宏路径至多发生一次真正可选偏离。计算两片所选提升 $T_J(t,i)=(R_Jt,\pi(t)i)$ 的有限极小分量，取
$$
\mu=\max_D\frac{\int_D w}{\int_D\ell}.
\tag{14.3}
$$
这些是秩至多二的区间交换，沿用 §13 的精确连接检验、有效分量构造和一致平均；所有积分均在 $K$，分母正。物理位置由相位和轨道标签唯一确定，两个标签可以有不同高度，亦可以有相同 Alice 顶点。每个宏的屋顶 $\ell$ 是原始应用矩阵次数，绝不能以宏字母数替代时间。

为比较任意起点的原生 $U_n$，先等待至少 $k$ 个完整 uncut 步，再等首次进入 $J$；丢弃的起段至多 $k+N$ 步，此时真实终点必在 $S$。末段至多 $N$ 步。每条原始旋转轨道命中有限切点集的次数统一有界，故各正规段均可同样处理。反之，$S$ 上完整宏路径展开为实际虚拟原生物理路径。于是支撑限制不改变相应 complete-factor 率或稀疏分量率，且 $U_n/n\to\mu$（完全、无秩一时用 $\mu_0$）。非扩张性、有界真实终端分差及本原连接词把该率下界转到零行和指定 Alice 起点。

4. **真实 seed、临界 LP 与负漂移截断。** 等值 $V=\mu$ 时，§12 的本原闭合词估计仍给真实物理 Bellman 势的有效统一界 $0\le h_v(x)\le B_0$ 和 $1/2$-Lipschitz 性；该估计不要求只有两个原生轨道。在临界 $J$ 图表上用实际所选宏校准 $h$，中心化收益是 $w-\mu\ell$。积分松弛为零和导数不变性迫使这些图表上的势仿射。因 $x(t)$ 的斜率为 $L$，其相位限制仍 Lipschitz；无需假定整个物理区间上势都仿射。

有限 LP 保留这些临界仿射势及精确 reset、零 seed 的独立值，均在 $[0,B_0]$。先加入所有辅助图表边界，再对每个实际 seed 精确计算其最后可能切点命中并模拟字面前缀。**越过最后切点之后，仍须保持至少 $k$ 步 uncut 历史，再等待首次进入 $J$；不能在尚未积足 $k$ 步时直接把 seed 投影到 $S$。** 逐条存活记录保留实际物理状态、原始前缀收益和时长，同时记录整个前缀及这额外至多 $k+N$ 步中的每个实际 first reset。只有到达这样的 ready entry 后才使用两轨诱导尾部。提前 reset 的分支作为真实 seed 返回处理。

从最后一次 $J$ 访问到下次访问前的 first reset，至多有 $N$ 个原始步，枚举全部中间轨道及实际 reset 输出。临界到临界约束包含所有有限诱导入口；无临界访问的短返回直接保存。次临界所选长段的一致负漂移给有效宏截断，每项截断计入该 seed 的真实前缀、入口与末片段费用及势界，使省略的中心化增益严格低于 $-B_0$。这保留每个 tight 返回。开胞公式以精确 $K$ 线性约束检查，闭包不等式和实际字面端点机会分开。必要性来自真实 $h$，充分性由完整覆盖与望远镜求和得到。

完全支撑分支仍交错搜索实现的加权秩一因子、充分等值 LP 和实际严格见证；借助第 2 步，诱导秩一搜索是可靠的原生归约。LP 失败本身不冒充“永无秩一”的判定。相应终止性沿用 §§12–13 的分支证明。

5. **实际时间截断和实际 tight 周期。** 严格情形枚举真实 reset 周期率 $r$ 和原生 $m$，使 $r>b:=U_m/m$。若原始单步增益上界为 $G_*$、精确 reset 状态数为 $q$，置 $C_*=m(G_*-b)$，则 first-reset 段的增益至多为 $bd+C_*$，其中 $d$ 是实际原始时长。率至少 $r$ 的简单 reset 周期总时长至多
$$
\left\lfloor\frac{qC_*}{r-b}\right\rfloor.
\tag{14.4}
$$
枚举这个真实时域内的周期、删圈并控制末段，得到精确 $V\in K$ 和实际达到词。

等值时，在固定真实 ready phase 的有效一致复现诱导字上，用有限前缀自动机/MSO 判定是否存在 tight 原始 first-reset 返回。它跟踪 tight 宏、有限精确 seed 前缀及全部实际出口片段，并保存原始词及其实际经过时间。被截去的次临界长段严格不 tight；开胞内非负仿射松弛的零点判定与字面端点表共同保全所有紧机会。肯定后枚举恢复实际见证，构成的有限图只含真实可达、可拼接的 tight reset 返回。

tight 圈给最终周期达到词。反之，固定长度 $p>0$ 的周期若永远 uncut，每期真实位移为 $L(p\alpha+z)\ne0$，不可能永久留在有界 $X$。故达到词必须反复 reset，在有限词位置与真实 reset 状态上取圈，零总松弛迫使各段 tight。由此获得必要性及实际达到判定。$\square$

本定理复用 §§12–13 的两轨完全／稀疏证明、§5 的真实矩形秩一归约及其编码、区间交换工具；这里新增的是使这些归约在任意原生轨道数下成立的前史证书。§13 的几何 $W<2L$ 情形只要某个正规因子终止于其单高度区便包含在内；更宽区间也可因可达支撑收缩满足本定理。没有该证书的一般任意顶点、任意宽度情形不在本节结论之内。

**Example 14.2（三个真正参与最优路径的 Alice 顶点、强制宽度 $5/2$，且所有诱导乘积非秩一）.** 取 $L=1$、$\alpha=\sqrt2-1$、$p=1/5$、$q=1/4$、$X=[0,5/2]$。Alice 顶点为 $a,b,c$。在 $a,b$ 的每个有序对上，各有两条独立边：位移 $k=\alpha$、闭守卫 $[0,1-\alpha]$，以及位移 $k=\alpha-1$、闭守卫 $[1-\alpha,1]$；异顶点取 $\tau=1$，自环取 $\tau=0$。另加 $a\to c$，数据为 $(k,[l,u],\tau)=(\alpha,[p,q],1)$；加 $c\to a$，数据为 $(\alpha-1,[p+\alpha,q+\alpha],1)$。每条这样的边使用真正 Bob 矩阵
$$
Q(k,\tau,l,u)=
\begin{pmatrix}
\tau+k/2&\tau-k/2-l\\
\tau+k/2+u&\tau-k/2
\end{pmatrix}.
\tag{14.5}
$$
再在 $a$ 加恒定 reset 自环，两行同为 $(-3/4,-13/4)$。若条件 Bob 最小行写成 $(g+x/2,g-x/2)$，则 (14.5) 的真实更新为
$$
z=\operatorname{clamp}_{[l,u]}x,\qquad x'=z+k,\qquad
\Delta g=\tau-|x-z|/2.
\tag{14.6}
$$
reset 输出 $5/2$，实际增益为 $-2-|x|/2$；不是把其参数 $-2$ 当成所有输入的增益。所有边保持 $X$ 不变。从 $(a,0)$ 一步 reset 即达 $5/2$，故包含零且对所有边不变的闭区间宽度至少 $5/2$。Alice 邻接矩阵的平方全正，图本原；这不是附加一个不可达的第三顶点或只扩写区间。

取
$$
I=(p+\alpha,q+\alpha),\qquad
J=R(I)=(p+2\alpha-1,q+2\alpha-1).
$$
在 $I$ 上只有零高度可有 uncut 出边；普通负位移边输出 $(a,0),(b,0)$，$c\to a$ 也输出 $(a,0)$，$a\to c$ 在此不启用。reset 在此严格裁剪，非原生 uncut 平移。因此长度一因子 $B$ 的全部非空列恰为 $(a,0),(b,0)$，尽管还有许多物理有效高度。另一方面，$a\to c$ 在 $(p,q)$ 真正可用。

对任意正规首返宏词，以 $d$ 记其原始总时长，完整优化所有中间顶点和高度后，端点 $a,b$ 上的真实矩阵恰为
$$
M_d=
\begin{cases}
\begin{pmatrix}d&d-1\\d-1&d\end{pmatrix},&d\text{ 偶},\\[2mm]
\begin{pmatrix}d-1&d\\d&d-1\end{pmatrix},&d\text{ 奇}.
\end{cases}
\tag{14.7}
$$
理由是每个 $c$ 行程必为连续的 $a\to c\to a$，两步收益各为一，顶点奇偶效果等同两次普通交换。其余路径的非优奇偶必须至少含一个收益零的普通自环，故相应项至多 $d-1$。全普通交换实现优奇偶项 $d$，把一次交换改成同物理位移的自环实现另外两项。reset 到 $5/2$ 后无后继 uncut 边，亦不能终止于 $J$，不进入这些宏路径。因此所有实现的有限诱导乘积都完全支撑，运输优奇偶后恒为对角 $d$、非对角 $d-1$；两个置换和相差二，永不加性秩一。这是任意长度的解析断言，不依靠有限回放猜测。

全部原始增益至多一。零起点按普通交换及正确位移作 uncut 旋转，有 $g_n=n$、$0\le x_n\le1$，实际自由 Bob 端点收益是 $n-x_n/2$，故 $V=1$。在 $a$ 且 $x\in(p,q)$ 时，把两次普通交换换为 $a\to c\to a$，同样每步收益一，保持两步后的物理位置及顶点。偶数时刻的 $R^2$ 子轨道稠密，因而可无限次真正访问 $c$，仍达到率一。三个顶点均出现在这种最优无限路径上。(14.2) 中 $\rho=\ell$，所得率是一；每次宏返回的奖励一般不是一。

最后证明实际最终周期不达到一。周期若含 reset，长度 $m$ 的每期至少有一步参数为 $-2$，其余参数至多一，裁剪只能再减收益，率至多 $1-3/m$。无 reset 的固定周期有真实平移和
$$
D=m\alpha-z\ne0,\qquad z\in\mathbb Z.
$$
重复 $N$ 期，令 $\varepsilon_i=\operatorname{clamp}_{[l_i,u_i]}(x_i)-x_i$，则
$$
x_{Nm}-x_0=ND+\sum_i\varepsilon_i,\qquad
\sum_i|\varepsilon_i|\ge N|D|-5/2.
$$
由 (14.6)，长期率至多 $\overline\tau-|D|/(2m)<1$。有限前缀与终端分差仅有有界影响，所以包括反复严格裁剪的词在内，没有任何实际最终周期词达到 $V=1$。从 $b,c$ 起点用有界连接进入 $a$，结论相同。

精确重放核对了四个开首返图表及其实际时长 $17,17,29,12$，以及三个内部端点的字面返回。1,477 个合法 Alice 词与 41,716 条自由端点 Bob 游走逐一比较。从 $(a,0)$ 出发的 512 步全高收益轨迹实际进入 $c$ 13 次，随后可回到 $a$ 并重置至 $5/2$。[完整算例](../q61-two-column-physical-bottleneck-20261204/fixture.txt)

## 追加锚（本行以下为增补区）

## 15. 持续热带非奇异的任意多轨同步物理模型

本节续接 *Weighted Synchronized Quadratic Strips* 的 Theory pin `b5a603594942c21275990199a6a8c669f0ac5099`，沿用 §§5–6、12 的字面闭守卫、原始离线最小化与自由 Bob 首尾约定。新增输入是任意多轨的持续唯一赋值承诺，而非两轨裁剪恒等式。[证明源稿](../q61-persistent-tropical-nonsingularity-20261204/proof.txt)与[物理 fixture](../q61-persistent-tropical-nonsingularity-20261204/fixture.txt)给出本节构造。

**定理 15.1（完整因子与持续唯一赋值承诺下的精确值和最终周期判定）.** 设 $K=\mathbb Q(\sqrt2)$。Alice 为有任意有限个 $m\ge1$ 顶点的本原有向多重图，Bob 为含自环的完全两状态图，Bob 的初末状态自由，所有原始收益矩阵元素属于 $K$。给定包含零、对所有原始边不变的真正物理分差区间
$$
X=[a,a+L],\qquad a,L\in K,\quad L>0,
$$
及无理数 $\alpha\in K\cap(0,1)$。每条非恒定 uncut 分支在其原本闭守卫上是平移，位移属于 $L(\alpha+\mathbb Z)$，守卫与收益数据属于 $K$；恒定分支和严格裁剪侧保留真实输出、真实收益，作为精确 reset。闭守卫接触不自动算作 reset。

在避开有限相位切点的开胞上，以全部 $m$ 个 Alice 顶点索引原生 $m\times m$ max-plus 转移 $M(t)$；宽度恰为 $L$，故每个正规相位每顶点恰有一个物理代表。假设：

1. 有一个实现于非空开相位区间的正长度原生因子，其乘积在全部 $m\times m$ 位置有限；
2. **每个实现于非空开相位集的正长度原生乘积，都有唯一的有限最大总收益赋值**，即恰有一个置换使其 $m$ 个有限位置的总和最大。

则在这些承诺下，有终止算法计算原始物理离线值 $V\in K$，并判定是否存在实际达到 $V$ 的最终周期 Alice 边词；肯定时恢复真实词。任意指定 Alice 起点亦可处理。不要求归一化行有限，也不要求所有单字母完全支撑。

第二项是所有实现时域上的**承诺**。下文给出有限充分 gauge 证书，但不声称能判定任意输入是否满足第二项，也不声称解决无此承诺的一般多轨问题。

**证明.** 写 $t=(x-a)/L\pmod1$、$R(t)=\{t+\alpha\}$。有限划分包括进位、原本守卫、收益分支和 reset 输出；$a$ 与 $a+L$ 的实际状态分开保存。记 $d(M)$ 为有限最大赋值总和。长度一的承诺给每个开字母唯一优选置换 $\pi(t)$，为其每个位置保存一条真实原始边，收益为 $w(t,i)=M(t)_{i,\pi(t)i}$。令
$$
\rho(t)=\frac1m d(M(t)),\qquad \mu=\int_0^1\rho(t)\,dt\in K.
\tag{15.1}
$$
这里每个原生步就是一次原始物理矩阵应用。

**不交路径与换尾。** 固定实现的行程 $M_1\cdots M_n=P$。在 $P$ 唯一最大赋值的每个位置选一条实现该位置最大值的原生路径。如果两条所选路径在任一层相遇，交换相遇点以后的尾部。它们的起点不同、终点不同，交换后得到另一个端点置换，且实现路径总权重不变。新置换在 $P$ 中的位置总和至少为原最大值，违背唯一性。因此 $m$ 条路径在每一层占据互不相同的全部 $m$ 个轨道，每一步构成一个置换，给出
$$
d(P)\le\sum_{j=1}^n d(M_j).
$$
反向地，逐步拼接各字母的最大赋值路径得到一个端点置换，其产品位置总和至少为右端。因此
$$
d(P)=\sum_{j=1}^n d(M_j).
\tag{15.2}
$$
每一步只能使用该字母唯一优选置换，故 $P$ 的优选置换正是这些置换的复合。每条运输路径各自实现相应产品位置：否则提高该位置就提高整个赋值和。这也说明所需的是产品赋值唯一，而非仅仅字母赋值唯一。

**完整复现给统一 spread。** 取 $G$ 为所有有限 uncut 单步收益的绝对值上界。实现完整因子的开区间在无理旋转下有效地有界间隔复现，故可求 $N$，使每个长度 $N$ 的正规行程包含该因子。每个字母有有限完美匹配；完整矩阵的前后乘上这种支撑仍完整。因此长度 $N$ 的首、末乘积均完整，其全部位置在 $[-NG,NG]$。

对 $n\ge2N$ 写 $P=AQB$，$A,B$ 长度为 $N$，$Q$ 至少有有限匹配；允许 $Q$ 为空时取单位矩阵。若 $q$ 是 $Q$ 的最大有限位置，则完整的 $A,B$ 给每个 $P_{ij}$ 同一估计
$$
q-2NG\le P_{ij}\le q+2NG.
\tag{15.3}
$$
由 (15.2)，$d(P)/m=\sum_j\rho(t_j)$ 是所选 $m$ 个位置的平均；故每条所选路径的收益及 $P$ 的最大位置均与此平均相差至多 $4NG$。较短时域用有限路径的 $nG$ 界补齐。这是与行程、起点和长度无关的常数，不能只用平均赋值作最优路径的无依据替代。

有限切点集沿任何旋转轨道每点至多命中一次。切点步及其邻接段按实际闭守卫处理，只有一致有界多个例外；有限单步界和上述正规段估计仍给出字面 uncut 最大增益 $U_n$ 满足
$$
U_n/n\longrightarrow\mu.
\tag{15.4}
$$
正规所选路径本身也都有率 $\mu$。min-plus 非扩张性及有界 Bob 终端分差将虚拟相位增益与同词零行自由端点收益比较，误差一致有界；本原连接词将下界转移至任意指定 Alice 起点。所以 $V\ge\mu$。

**继承的 $m$ 片区间交换与等值 LP。** 所选提升
$$
T(t,i)=(Rt,\pi(t)i)
\tag{15.5}
$$
是在 $m$ 片上的非周期有限区间交换。区间长度均在 $K$，有理秩至多二；片数增加不增加这个有理秩。沿用 §12 的秩二分量构造、连接检验与唯一遍历性：连接的原始时间由 $n\alpha=d'-d\pmod1$ 的 $K$ 系数比较求得，再核对片标签。紧致正规编码的不变测度投影为旋转 Lebesgue 测度，边界轨道零测；分量上的柱收益因此具有一致平均。由前述统一界，每个所选分量均有同一个率 $\mu$，没有需要负漂移截去的次临界所选分量。

当 $V=\mu$，§12 的本原闭合词估计同样给实际物理 Bellman 势
$$
h_v(x)=\sup\{G-n\mu:\text{从 }(v,x)\text{ 出发的有限物理路径}\},
$$
它有有效统一界 $0\le h\le B$，且为 $1/2$-Lipschitz。其不等式为 $h_v(x)\ge g-\mu+h_w(y)$，检验的是所有实际物理边。各所选分量上非负松弛积分为零，故在开图表恒零。导数沿平移交换不变，分量遍历性和绝对连续性迫使势在有限分量图表上仿射。这正是 §12 的仿射刚性；所用条件为共同临界率与有限秩二交换，并不要求片数为二。

有限 $K$-LP 使用这些图表的仿射未知量、真实连续拼接、$1/2$-Lipschitz 约束和势界，加入全部物理边的 Bellman 不等式，包括非所选 uncut、严格裁剪及恒定分支。按源和目标图表细分后都是有限仿射区间检查。单侧闭包用于不等式，字面端点用于真实可达机会，二者不混同。实际 reset 与零 seed 保留独立精确值；先加入全部辅助断点，再由精确系数比较求各 seed 最后可能切点命中，模拟此前真实前缀，保留收益、时长及 first reset，随后才使用正规尾部。必要性来自真实 $h$，充分性来自完整边覆盖及望远镜求和。因此此 LP 精确判定 $V=\mu$。

**严格值与实际 tight 达到。** 若等值 LP 不可行，则 $V>\mu$。沿用 §12 的闭合词和实际 reset 论证，枚举可找到真实 reset 周期率 $r>\mu$ 及原生块长度 $k$，使 $b=U_k/k<r$。若 $G_*$ 为原始单步上界、$q$ 为实际 reset 状态数，置 $C_*=k(G_*-b)$。原始时长 $d$ 的 first-reset 段增益至多 $bd+C_*$；率至少 $r$ 的简单 reset 周期总时长至多
$$
\left\lfloor\frac{qC_*}{r-b}\right\rfloor.
\tag{15.6}
$$
有限枚举、删圈及余段估计计算精确 $V\in K$，并给真正达到的周期。

等值时取精确可行势。正规开胞的非负仿射松弛有内部零点当且仅当恒零；真实单点机会另存。沿各实际 seed 的精确前缀与随后有效一致复现正规尾字，用有限自动机/MSO 判定存在 tight first-reset 返回，肯定后枚举恢复真实边词。所得有限图只含可实际拼接的 tight 返回，不使用未达到的上确界。该图有圈恰好意味着最终周期达到。必要性仍用真实位移：长度 $p>0$ 的固定词若永久 uncut，每周期位移为 $L(p\alpha+z)\ne0$，不可能一直留在有界 $X$；故最终周期词必反复 reset，在有限 reset 状态与词位置上取圈，零总松弛迫使返回 tight。充分性由真实 reset 状态的拼接和势差消去得到。从指定 Alice 顶点出发，先用 Alice 连接词进入周期起点，再用 min-plus 非扩张性比较连接后的实际 Bob 分数与周期的初始 Bob 分数。两者的累计收益差一致有界，故周期率相同。以上继承 §12 的原始时长和字面前缀处理，不将形式圆周接合当作物理周期。$\square$

**有限充分 gauge 证书。** 可额外提供有限分段仿射轨道函数 $F_i(t)$、分段标量 $c(t)$ 和置换 $\pi(t)$，将各轨势函数定义在整个正规相位域，并按势函数的断点及其旋转逆像细分。相邻两步在共同的中间相位和轨道上使用同一函数值。要求每个开胞的全部有限位置满足
$$
M_{ij}(t)\le c(t)+F_j(Rt)-F_i(t),
\quad\text{等号恰在 }j=\pi(t)i.
\tag{15.7}
$$
沿路径望远镜求和，所选路径给运输置换的等号位置。任何不同端点置换的实现至少有一次严格偏离，此后各步均无正超额。固定时域只有有限条路径，取最大路径权重仍保留严格不等式。赋值总和中的首尾 $F$ 项完全抵消，故该置换的总和严格更小。由此一次有限证书证明所有实现开时域的唯一有限赋值。检查只需精确仿射区间不等式；允许严格量趋于零的排除端点，必须记录端点是否属于开胞。不存在证书不等于承诺失败，有限深度回放成功也不等于承诺成立。这不是一般加权因子乘积非奇异性的可判定性定理。

**例 15.2（三轨常矩阵：永无秩一仍不足以推出赋值平均率）.** 取
$$
M=\begin{pmatrix}1&0&-3\\0&1&-3\\-3&-3&-1\end{pmatrix}.
\tag{15.8}
$$
字母唯一优选赋值为恒等，总和 $1$，平均为 $1/3$。每个正幂完全支撑。前两轨子块恒为
$$
(M^n)_{\{0,1\},\{0,1\}}=
\begin{pmatrix}n&n-1\\n-1&n\end{pmatrix}.
\tag{15.9}
$$
自留每步获一，改变一次上方轨道损失一；经过第三轨损失更多。这证明 (15.9)，其两个交叉和相差二，故任何 $M^n$ 都不是加性秩一。

对每个 $n\ge4$，上方轨道与第三轨间的位置均为 $n-4$，第三对角为 $n-8$。前者由一次代价 $-3$ 的出入及其余上方自留实现；后者由两次出入实现，且与全程第三自留的 $-n$ 比较，$n\ge4$ 时 $n-8\ge-n$。更多改变只会损失。因此
$$
M^n=\begin{pmatrix}
n&n-1&n-4\\n-1&n&n-4\\n-4&n-4&n-8
\end{pmatrix}\quad(n\ge4).
\tag{15.10}
$$
恒等及交换第三轨与任一上方轨道均给赋值和 $3n-8$；上方交换给 $3n-10$，两个三循环给 $3n-9$。故**每个 $n\ge4$ 都有最大赋值平局**，虽然任意幂均非秩一。实际 uncut 最大增益为 $n$，均值为 $1$，不是单字母赋值平均 $1/3$。

这是原生物理反例，而非任意指定的热带矩阵。取三个 Alice 顶点、$X=[0,1]$、$L=1$、$\alpha=\sqrt2-1$；每个有序顶点对 $i,j$ 配两个分支，$(k,[l,u])=(\alpha,[0,1-\alpha])$ 或 $(\alpha-1,[1-\alpha,1])$，且 $\tau=M_{ij}$。Bob 矩阵取
$$
Q(k,\tau,l,u)=\begin{pmatrix}
\tau+k/2&\tau-k/2-l\\
\tau+k/2+u&\tau-k/2
\end{pmatrix}.
\tag{15.11}
$$
若条件 Bob 分数为 $(g+x/2,g-x/2)$，直接取列最小值得
$$
p=\operatorname{clamp}_{[l,u]}x,\qquad y=p+k,\qquad
\Delta g=\tau-|x-p|/2.
\tag{15.12}
$$
所有边保持 $X$，两图均本原且 Bob 完全；每个正规字母正是 $M$。全部实际增益至多一，从零起点沿上方自环的 uncut 旋转每步均值增益一，自由 Bob 终端只减 $x_n/2\le1/2$，故物理值也是 $V=1$。误差发生于常的、完全支撑的正规乘积内部，不能归咎于稀疏支撑或切点例外。

**例 15.3（严格 gauge 的三轨物理等值例：无限行且避开既有两个边界）.** 仍取 $X=[0,1]$、$L=1$、$\alpha=\sqrt2-1$。设 $S=(1/5,1/4)$，$J(t)$ 在 $S$ 内交换 $0,1$，在其余位置固定全部标签，并始终固定 $2$。取逻辑斜率
$$
(\beta_0,\beta_1,\beta_2)=(1/4,0,1/8),\qquad
F_i(t)=\int_0^t\beta_{J(u)i}\,du.
$$
令 $h(t)=\max(0,\min(t,1/4)-1/5)$，则
$$
F_0(t)=(t-h(t))/4,\quad F_1(t)=h(t)/4,\quad F_2(t)=t/8.
\tag{15.13}
$$
按 $S$ 端点、其逆旋转像、进位及 $0,1$ 细分。每个开胞 $(l,u)$ 上取合适的 $k\in\{\alpha,\alpha-1\}$，置
$$
\pi_t=J(Rt)^{-1}J(t).
$$
对每个有序 Alice 对 $i,j$ 加一条矩阵 (15.11) 的独立物理边：若 $j=\pi_t i$，取 $\tau=1+F_j(t+k)-F_i(t)$；否则取 $\tau=-2$。所选差的导数为零，因为两端逻辑标签相同，故每条边的 $\tau$ 确为 $K$ 中常数。使用该胞的**闭**端点 $[l,u]$，相邻胞的独立边均保留；进位接触的输出 $0,1$ 亦分别保留。每个 $[l+k,u+k]\subset[0,1]$，故全体边保持 $X$。Alice 完全且含自环，三个顶点都是真实轨道；Bob 四个位置全部有限。

全部 $F_i$ 连续且 Lipschitz 常数至多 $1/4$，值在 $[0,1/4]$。用 (15.12)，所选边满足
$$
\Delta g\le1+F_j(y)-F_i(x)-|x-p|/4;
\tag{15.14}
$$
非所选边另有至少 $11/4$ 的松弛。这些是不论输入是否落在本边守卫内的真实物理不等式。因此 $V\le1$。从 $(0,0)$ 沿所选 uncut 旋转，累积均值增益为 $n+F_{i_n}(t_n)-F_0(0)$，终端修正有界，故 $V=1$。

在 $F$ gauge 并运输逻辑标签后，所选权重为一；每个偏离相对一的费用为
$$
r_{ab}(t)=-3+P_a(t)-P_b(Rt)\in[-13/4,-11/4],\quad
P_a(t)=F_{J(t)^{-1}a}(t).
\tag{15.15}
$$
这给 (15.7) 的严格证书。所有正规产品完全支撑，运输对角恰为长度 $n$，非对角严格小于 $n$；任一不同赋值包含偏离，故所有时域唯一优选。任取两个运输标签，对角交叉和为 $2n$，非对角交叉和严格小于 $2n$，所以任何开产品均非秩一。优选置换在某些胞为交换 $0,1$，在其他胞为恒等，并非常置换。

再证明真实零 seed 的原生归一化 Alice 终点行无限。令 $t_n=\{n\alpha\}$，从 Alice 顶点 $0$、零 Bob 分数出发，仅在这些共同 uncut 相位优化全部 Alice 路径。到逻辑标签 $0$ 最优为零偏离；到 $b=1,2$ 最优恰为一次偏离，因为一次费用至少 $-13/4$，两次或更多至多 $-11/2$。因此实际原生终点标量分数为
$$
A_{n,J(t_n)^{-1}0}=n+P_0(t_n),\qquad
A_{n,J(t_n)^{-1}b}=n+P_b(t_n)+D_{b,n},
\quad D_{b,n}=\max_{0\le j<n}r_{0b}(t_j).
\tag{15.16}
$$
这些是实际可执行 uncut 路径的收益，不是任意虚拟初始行。$D_{b,n}$ 单调有界，故收敛；密度也说明其极限为分段函数相应侧值的上确界。在 $1/4<t<1-\alpha$ 的恒等标签图表，坐标 $0,1$ 之差为
$$
A_{n,0}-A_{n,1}=t_n/4-1/40-D_{1,n}.
\tag{15.17}
$$
稠密旋转在该开区间每点均有趋于无穷的子序列，右端聚点含一个非退化区间。因此行的归一化集合无限。这是不同 Alice 终点的原生行，不把单个 Bob 分数向量的两个坐标误当作原生两轨。

本例同时避开 §7 的有限 admissible 行边界（因而也不能使用 §8 的完整因子加收益格证书），以及 §14 的至多双输出列瓶颈：每个开产品全部三列均有完整支撑。它还不属于仅有两个 Alice 顶点的 §§12–13；任意时域非秩一也排除了以开秩一因子替代本节承诺的路线。

最后，没有最终周期 Alice 词达到一。任一闭词的连续物理相位映射在 $[0,1]$ 有不动点。在该不动周期，若有偏离边则有严格松弛；若全所选且全 uncut，则长度 $p>0$ 的真实位移 $p\alpha+z\ne0$ 与不动矛盾。因此必有严格裁剪，(15.14) 同样给正松弛。沿此物理周期求和消去 $F$，其平均严格小于一。min-plus 非扩张性把同一周期率转移至任意有限初始 Bob 分数；有限前缀不改变率。这保留了所有严格裁剪和闭接触，未把它们从游戏删掉。

两组精确重放均通过。常矩阵例核对 108 次仿射片端点、36 次闭守卫端点及 158 个原始物理词对应的 3,924 条自由端点 Bob 游走。检查至第 20 次幂，首次赋值奇异为第 4 次幂。严格势函数例核对 270 次仿射片端点、108 次闭守卫端点及 1,058 个原始物理词对应的 10,980 条 Bob 游走。还核对了 108 个完全且唯一赋值的原生乘积（最大时域 18），在 256 步精确原生行更新中记录到 180 个不同的归一化行。上文分别给出所有时域唯一赋值、无限行及周期不达到的解析证明。当前登记范围为普通数学证明。

## 追加锚（本行以下为增补区）

## 16. 稀疏支撑与平局下的赋值可加性：精确值及实际最终周期达到

本节在 Theory pin `7dd7f2adce9470842777a83c7dcbb4621c651a9c` 的 §§5–6、12、15 上继续，保留原始离线 Bob 最小化、自由 Bob 首尾、原始物理时长及字面闭守卫。新增假设是所有实现开乘积的赋值可加性；不再要求完整因子或赋值唯一。[证明源稿](../q61-sparse-assignment-additivity-20261204/proof.txt)与[稀疏物理算例](../q61-sparse-assignment-additivity-20261204/fixture.txt)对应本节。

**定理 16.1（赋值可加性承诺下的精确值与实际最终周期达到）.** 令 $K=\mathbb Q(\sqrt2)$。Alice 是有任意有限个 $m\ge1$ 顶点的本原有向多重图，Bob 是含自环的完全两状态图，所有原始收益矩阵位置均为 $K$ 中有限数，Bob 的初末状态自由。给定包含零、对所有原始边不变的真正物理分差区间及同步参数
$$
X=[a,a+L],\qquad a,L\in K,\quad L>0,\qquad
\alpha\in K\cap(0,1)\setminus\mathbb Q.
\tag{16.1}
$$
每个非恒定 uncut 分支在原本闭守卫上是位移属于 $L(\alpha+\mathbb Z)$ 的平移，守卫与收益数据属于 $K$。恒定分支、严格裁剪侧均保留实际输出及实际收益，作为精确 reset；非恒定分支的闭守卫接触仍保留其 uncut 选择。不得把 $a$ 与 $a+L$ 的两个实际状态等同。

令 $t=(x-a)/L\pmod1$，$R(t)=\{t+\alpha\}$。在有限切点之外，以全部 Alice 顶点索引原生 $m\times m$ max-plus 转移 $M(t)$：位置为该相位可执行 uncut 原始边的最大均值增益，缺失位置为 $-\infty$。宽度恰为 $L$，所以正规相位在每个原生轨道恰有一个物理代表。假设每个实现的开字母至少有一个有限完美匹配，且每个在非空开相位集实现的正长度行程满足
$$
d(M_1\cdots M_n)=\sum_{r=1}^n d(M_r),\qquad
d(A)=\max_{\sigma\in S_m}\sum_{i=1}^m A_{i,\sigma(i)},
\tag{16.2}
$$
其中只有全部位置有限的置换参与最大值。允许任意赋值平局、稀疏支撑和不同优选分量的不同平均收益。

则有终止算法计算原始物理值 $V\in K$，并判定是否存在实际达到 $V$ 的最终周期 Alice 边词；肯定时恢复真实词。这对每个指定 Alice 起点都成立。更具体地，固定有限平局规则选取各字母的最大赋值及其真实实现边，构造优选置换提升 $T$ 的有限秩二分量 $D$，记其正规化长度平均为 $\mu_D$，则
$$
\mu_D=\frac{1}{|D|}\int_D w(t,i)\,d(t,i)\in K,
\qquad \mu=\max_D\mu_D,
\qquad \lim_{n\to\infty}\frac{U_n}{n}=\mu\le V.
\tag{16.3}
$$
这里 $U_n$ 是字面 uncut 路径的自由起点最大均值增益。下述有限字面宏 LP 可行当且仅当 $V=\mu$；此时实际紧 reset 返回图有圈当且仅当最终周期达到。若 LP 不可行，则 $V>\mu$，下述有限时长枚举给出 $V$，且有实际周期达到。$\mu$ 一般不是单字母赋值平均 $\int d(M)/m$。

(16.2) 是输入承诺。本节另给有限充分的兼容弱 gauge 证书；它不是对任意输入是否满足承诺的一般判定程序。

**证明：赋值可加性与保端点删环。** 令 $\pi_r$ 为第 $r$ 个字母选定的最大置换，为其位置保存一条实现最大收益的原始物理边。逐层复合所得 $m$ 条优选路径端点形成一个置换，路径权重之和为 $\sum_r d(M_r)=d(P)$，其中 $P=M_1\cdots M_n$。这些路径分别实现其产品位置：若其中一个位置有更高权重，保留另外 $m-1$ 个端点位置即可使同一置换在 $P$ 中的总和超过 $d(P)$，矛盾。这里的端点置换不要求唯一；只使用其各行各列不同。任一连续子字仍在非空开相位集实现，故同一结论适用于每个连续子字。

沿优选置换运输初始标签；优选步保持标签，偏离步改变标签。若某条实际正规路径的压缩标签序列重复某个标签，以该标签的优选子路径替换两次访问之间的部分。替换的物理起点、终点、输入输出正规相位及原始时长均不变，上段产品位置最优性保证收益不降。每次至少消除一个偏离；终止后压缩标签互异。因此每条正规路径都可在保持其指定物理端点的同时改为至多 $m-1$ 个偏离、至多 $m$ 段优选运行的路径。若原词使用某位置的非最大平行边，先提升到该位置的实现边同样只增加收益。这一论证不需要任一产品完整支撑，也不需要赋值唯一。

**优选交换与 uncut 率。** 提升为
$$
T(t,i)=(Rt,\pi(t)i),\qquad w(t,i)=M(t)_{i,\pi(t)i}.
\tag{16.4}
$$
它是在 $m$ 片上的有限区间交换，所有长度属于 $K$，有理秩至多二。投影为无理旋转使其无周期。沿用 §12 的有效连接和分量构造：对有限切点 $d,d'$，用 $K$ 系数比较求解 $n\alpha=d'-d\pmod1$ 的唯一可能正整数时间，再实际迭代核对轨道标签，保留完整连接段。由此计算有限分量图表。非周期最小分量不能有有理秩一，故 Boshernitzan 的秩二唯一遍历性适用。

为说明所需的一致性，把正规行程放入保留两侧切点编码的紧致符号空间。不变测度在基旋转上的投影为 Lebesgue 测度，故投影边界轨道零测；正规交换由编码几乎处处恢复。各分量编码因此唯一遍历，柱收益具有一致平均。任一有限开行程均可选避开可数边界逆像的起点并延伸为双向正规编码。于是对每个 $\eta>0$，存在统一常数 $C_\eta$，使所有优选段满足
$$
G_{\rm pref}(n)\le(\mu+\eta)n+C_\eta.
\tag{16.5}
$$
用保端点删环，把任意正规路径分为至多 $m$ 段优选运行和 $m-1$ 个有界偏离，得到同一渐近上率。每个切点沿一条 uncut 旋转轨道至多命中一次；在其前后切开并按真实闭守卫计算，只有统一有界多个例外步。故字面 $U_n$ 的上率至多 $\mu$；一个临界分量的正规优选轨道给下率 $\mu$，证明 (16.3)。

条件 Bob 分数写为 $(g+x/2,g-x/2)$。min-plus 的上确界范数非扩张性、$X$ 有界及终端分差界，给出虚拟物理均值增益与同一原始词从零 Bob 行出发的自由端点收益之间的统一常数误差。本原 Alice 的固定长度连接词再以有界代价连接指定起点。因此 $V\ge\mu$，不要求虚拟相位可从零精确到达。

**等值势及有限兼容条件。** 固定有效的物理比较常数 $C_{\rm phys}$、原始单步收益绝对值上界 $M_0$，以及本原连接长度 $d$。在 $V=\mu$ 时，定义实际物理势
$$
h_i(x)=\sup_{n\ge0,\,\gamma:(i,x)\to *}
\bigl(G_\gamma(x)-n\mu\bigr).
\tag{16.6}
$$
空路径使 $h\ge0$。把长度 $n$、增益 $G$ 的词用长 $d$ 的连接词闭合。每次重复的任意 Bob 响应在该块上都是合法自由端点响应，故其周期率至少 $(G-C_{\rm phys}-dM_0)/(n+d)$。在等值时得到有效界
$$
0\le h_i(x)\le W:=C_{\rm phys}+d(M_0+|\mu|),\qquad
h_i(x)\ge g_e(x)-\mu+h_j(f_e(x)).
\tag{16.7}
$$
必要时增大 $C_{\rm phys}$ 使 $W\ge0$。固定路径的均值增益为 $1/2$-Lipschitz，故其上确界 $h_i$ 亦如此。在任一临界分量 $\mu_D=\mu$ 上，优选边的非负 Bellman 松弛积分为零；松弛在每个正规图表连续，因而恒零。收益在图表为常数、更新为平移，微分后 $h'$ 沿优选交换不变。遍历性使该导数几乎处处为同一常数；绝对连续性遂使 $h$ 在该分量每个图表仿射。

设地标包括所有临界正规图表状态和下列离散实际种子：全部物理切点状态、reset 输出、零起点。这里必须把每个这种相位在**全部 $m$ 个原生轨道**上的物理代表都列入；在圆周原点同时列入 $a$ 与 $a+L$，每个轨道分别保存。将这些有限种子相位也加为切点，并在每个种子状态显式保存全部原始物理出边，逐个检验闭守卫、输出代表和收益。一个轨道上的种子并不允许省略同相位其他轨道的字面检查。

未知量是在临界开图表 $C$ 上的 $h_{i,C}(x)=u_{i,C}x+v_{i,C}$，以及每个离散种子 $s$ 的 $h_s$，均在 $[0,W]$。重叠的同一实际状态取相同值，同一物理区间上相邻临界图表及种子按实际连续性兼容；同一顶点的地标值满足 $1/2$-Lipschitz 兼容条件。它们均为有限线性条件：将两个图表的乘积按 $x=y$ 分割，在线性多边形顶点检验 $|h_i(x)-h_i(y)|\le|x-y|/2$ 即可；图表界与斜率亦在端点检验。跨次临界空隙的这些条件保证可连续 Lipschitz 延伸。没有 $h_i(a)=h_i(a+L)$ 的人为圆周拼接。图表单侧极限只规定连续限制，实际种子仍须离散检验全部可用边。

**有效负漂移和原始宏时长上界。** 若有次临界分量，取有理 $\varepsilon>0$ 使每个这样的分量满足 $\mu_D\le\mu-2\varepsilon$；这些均值已在 $K$ 中算出。令 $B$ 为所有原始物理步 $|g-\mu|$ 的有效上界。枚举 $N\ge1$，直到每个次临界分量中所有正规优选 $N$ 步运行的中心化增益均不大于 $-\varepsilon N$。每次测试只需有限旋转逆像划分和精确图表运算；前述一致平均保证搜索终止。分成 $N$ 块和不足 $N$ 的尾块即得
$$
G_{\rm pref}(n)-n\mu\le-\varepsilon n+C,
\qquad C=(N-1)(B+\varepsilon).
\tag{16.8}
$$
称正长度实际路径为 first-hit 地标宏，若两端是地标而内部没有地标。除首末至多两步以外，其内部为正规次临界路径且没有 reset。删环从某实际次临界态出发，替换段留在该态的优选不变分量内，不会引入临界访问。所有种子相位已在全部轨道标为切点，内部的固定相位行程也不会因换轨而新遇种子。因此可以使用**全产品**的赋值可加性实施删环；无需、也不假设“禁止访问临界态的受限转移矩阵”满足可加性。

删环后至多 $m$ 段优选运行、$m-1$ 个内部偏离及两个边界步。由 (16.8)，对宏的**原始**权重也有
$$
A_\gamma:=G_\gamma-n\mu\le-\varepsilon n+C_*,\qquad
C_*=mC+(m+1)(B+\varepsilon).
\tag{16.9}
$$
这也覆盖长度一、二的宏：把至多 $m+1$ 个未计入优选段的步各收取 $B+\varepsilon$。设
$$
H=\left\lfloor\frac{C_*+W}{\varepsilon}\right\rfloor.
\tag{16.10}
$$
则 $n>H$ 时原始宏的 $A_\gamma<-W$，所以对任意端点势在 $[0,W]$ 的取值，其 Bellman 不等式自动成立且严格松弛。删环仅用于这个上界；原词的权重不大于替换词的权重，因此严格排除同样适用于原词。如果没有次临界分量，所有实际状态都是地标，取 $H=1$，无需负漂移搜索。末次地标后没有返回的次临界尾段也有 (16.9) 型统一上界；它不需最终落在地标上。

**字面宏 LP 及其充要性。** 枚举长度 $1\le n\le H$ 的全部**原始物理边词**，保留其实际 first-hit 定义域。覆盖临界到临界、临界到种子、种子到临界和种子到种子四类；特别不能漏掉临界到临界而内部次临界的行程。直接 reset、种子切点的显式出边也在此列。每个词按实际守卫、途中地标条件、分量边界、目标图表和收益公式细分源域。其输出 $f_\gamma$ 和总增益在每片上仿射；为每个这样的实际域加入
$$
h_{\rm source}(x)\ge
G_\gamma(x)-|\gamma|\mu+
 h_{\rm target}(f_\gamma(x)).
\tag{16.11}
$$
开区间上的仿射不等式以单侧端点测试；每个真实单点定义域按实际物理代表另行测试，绝不把一侧极限当作该点可用边。配合前述势界和兼容条件，这就是有限 $K$-LP。可行时可选精确 $K$ 值解。

必要性来自 (16.6) 的真实势及临界仿射刚性。充分性则把任意零起点的实际路径按地标访问分解：短宏用 (16.11)，长宏用 (16.9) 的自动不等式，势差望远镜消去，最后无地标的次临界尾段有统一上界。零起点本身已是地标；任意长路径都得到 $G-n\mu\le W+C_{\rm tail}$，常数独立于词与时长。物理比较遂给 $V\le\mu$，结合下界即 $V=\mu$。这不需要在次临界开图表上虚构仿射势。若将种子异常前缀合并为中心化权重 $A$ 的记录，则尾长截断必须改用 $A+C_*-\varepsilon n<-W$；这里逐个显式地标的构造避免遗漏这一项。

**严格分支的精确值。** LP 不可行时，由充要性知 $V>\mu$。足够长的高收益词加本原闭合连接词给率严格大于 $\mu$ 的重复词。任一固定长度 $p>0$ 的重复词若永久 uncut，其每期真实平移为 $L(p\alpha+z)\ne0$，不可能一直留在 $X$。因此它不断遇到实际 reset；有限 reset 状态与词位置的重复给一个率大于 $\mu$ 的真实 reset 圈。枚举真实圈与原生块长度 $k$，可找到见证
$$
r> b:=U_k/k,\qquad r>\mu.
\tag{16.12}
$$
$U_k$ 以有限旋转逆像划分、开域和全部字面单点精确计算。令 $G_*$ 为实际单步增益上界，$q$ 为包含 Alice 顶点及物理输出代表的实际 reset 状态数，置 $C_0=k(G_*-b)\ge0$。长 $d$ 的 first-reset 段此前全 uncut，把其前缀分为 $k$ 块并与末次 reset 一起估计余步，得总增益不超过 $bd+C_0$。简单 reset 圈至多有 $q$ 段，故率至少 $r$ 的简单圈总时长至多
$$
D_0=\left\lfloor\frac{qC_0}{r-b}\right\rfloor.
\tag{16.13}
$$
枚举此时长内所有实际简单 reset 圈，取最大实际增益除以原始总时长，所得正是 $V$。理由是见证圈分解中至少有一个简单圈率不低于 $r$；界外简单圈全低于 $r$。任意更长路径删去这些简单圈后，只余有限个 first-reset 段和最后 uncut 尾部，其长段率由 $b$ 控制，故总渐近率不超过所枚举最大值。反向地，最大圈真实可拼接，重复它即达到该率。所有数据与有限圈增益属于 $K$，故 $V\in K$。若没有 reset 状态，严格分支不可能发生。

**等值时识别原词的实际紧返回。** 取一个精确可行 LP 解。宏松弛定义为 (16.11) 左减右。每个实际宏松弛非负，长次临界宏严格为正。实际紧 first-reset 返回因而只能使用有界的原始宏；其中心化增益等于起终 reset 种子的势差。短宏在一个开域上的非负仿射松弛可有内部零点当且仅当恒零。边界或种子上的零点则须字面检查。

先固定这些有限宏及其全部细分边界。对每个实际 reset 种子，计算无 reset 运行最后可能遇到任一相关边界的时刻：解 $t_s+n\alpha=c\pmod1$，以 $K$ 系数比较求唯一可能时间，再按真实高度代表检验。模拟至最后一个命中后的出边，保留所有轨道上的实际机会、原始词、收益、原始时长，以及此前所有可能 first reset；不能只沿一条优选轨道模拟。在无 reset 前，同一输入种子的正规相位由时间决定，故此有限前缀覆盖全部路径。之后是避开这些边界的精确旋转尾字。

构造有限自动机：状态记录当前原生 Alice 轨道、相位胞资料及有界宏的读取位置，猜测并读取上述**原始**紧宏；在端点校验目标轨道和相邻宏兼容，仅当在没有更早 reset 的情况下执行指定的实际 reset 才接受。有限异常前缀采用精确单点表，正规尾部采用仿射松弛恒零的 Boolean 表。宏耗时就是所读取原始词长度；reset 的闭守卫和真实增益逐步保留。于是“存在到指定 reset 的接受前缀”是 §12 已使用的有效旋转字 MSO 问题；其正规尾编码具有可计算的一致复现模数，Muchnik–Pritykin–Semenov 的判定适用。肯定后有限枚举恢复一个实际接受词。

对每对实际 reset 状态作此判定，得到有限紧返回图。图有圈则拼接真实返回，势差消去，重复后率为 $\mu$。反之，一个最终周期达到词不能永久 uncut；在反复 reset 中重复“实际 reset 状态、周期词位置”给出物理闭圈，且该圈率必须为 $\mu$。将它按地标分解，非负松弛总和为零，故每段均紧，长次临界宏不可能出现；图必有圈。这里绝不从一个增益改善的替换词紧，推断较低收益的原词也紧；删环只作严格长宏排除，识别始终检查保留下来的原始词。

从指定 Alice 顶点出发，以固定连接词进入周期的 Alice 起点即可。连接后 Bob 分数未必等于圈种子分数，但两个有限 Bob 行在反复应用同一矩阵词时的上确界范数距离不会增大，累计收益只差常数。因此实际周期率不变；有限前缀不改变达到与否。定理得证。$\square$

**兼容弱 gauge：有限充分证书的准确范围。** 可额外提供定义在整个正规相位域的有限分段仿射 $F_i(t)$、标量 $c(t)$ 和优选置换 $\pi(t)$。在共同中间相位使用同一个函数值，按断点及其旋转逆像细分，要求全部有限位置满足
$$
M_{ij}(t)\le c(t)+F_j(Rt)-F_i(t),\qquad
M_{i,\pi(t)i}(t)=c(t)+F_{\pi(t)i}(Rt)-F_i(t).
\tag{16.14}
$$
其他位置也允许等号。沿任一路径求和，内部势望远镜消去。对端点置换再求和，所得共同上界为
$$
m\sum_{r=0}^{n-1}c(t_r)
+\sum_iF_i(t_n)-\sum_iF_i(t_0),
\tag{16.15}
$$
复合优选路径达到此界。单字母的同一公式逐步求和也正是 (16.15)，故得到 (16.2)。首尾势和一般不互相为零；消去的是连续步共享的中间势。证书只需有限精确仿射区间检查，并保留实际开域端点归属。它允许偏离边平局，但不是所有满足可加性的输入都必须具备这种同标量 gauge。找不到此证书不能否定承诺，有限多幂通过也不能证明所有时域；本节没有宣称一般承诺检查可判定。§15 的常三轨障碍在第四幂首次失去唯一性，但赋值可加性的首次失败是第五幂：其 $d(M)=1$，$d(M^n)=3n-8$ 对 $n\ge4$ 成立，第四幂仍为 $4$，第五幂为 $7\ne5$。

**例 16.2（真正稀疏且有平局：等值但不最终周期达到）.** 取三个 Alice 顶点 $0,1,2$、完全两状态 Bob、$X=[0,1]$、$L=1$、$\alpha=\sqrt2-1$，正规转移恒为
$$
M=\begin{pmatrix}
1&1&-\infty\\
1&1&-\infty\\
-2&-\infty&0
\end{pmatrix}.
\tag{16.16}
$$
每个有限位置 $\tau=M_{ij}$ 配 §15 (15.11) 的两条原始物理边，分别取 $(k,[l,u])=(\alpha,[0,1-\alpha])$ 和 $(\alpha-1,[1-\alpha,1])$。其全部 Bob 矩阵位置有限，实际更新为
$$
Q=\begin{pmatrix}\tau+k/2&\tau-k/2-l\\
\tau+k/2+u&\tau-k/2\end{pmatrix},\qquad
p=\operatorname{clamp}_{[l,u]}x,\quad
x'=p+k,\quad \Delta g=\tau-|x-p|/2.
\tag{16.17}
$$
对三个缺失位置各加一条四位置均为 $-3$ 的物理 reset 边。它们输出 $x'=0$，实际均值增益为 $-3-x/2$，不是恒为 $-3$。共 $15$ 条原始物理边，全部保持闭区间，Alice 完全且本原；这些 reset 不进入 open uncut 转移。

每个开产品均为 $M^n$。上方 $2\times2$ 块四位置均为 $n$，第三对角为零，上方两行到第三列仍缺失。故每个有限赋值必须固定第三轨，上方两轨可恒等或交换，恰有两个最优赋值，并且
$$
d(M^n)=2n=n\,d(M)\qquad(n\ge1).
\tag{16.18}
$$
任何产品都不完整，但全部三列非空。恒等平局规则给两条均值一的临界优选片及一条均值零的次临界片。每步实际增益至多一；从上方顶点、零 Bob 行沿合适闭守卫作 uncut 旋转，均值增益为 $n$，自由端点收益为 $n-\{n\alpha\}/2$。从顶点 $2$ 用一个固定连接词即可转入上方路径。因此每个指定 Alice 起点的物理值均为 $V=1$。

任一固定闭词的连续物理高度映射在 $[0,1]$ 有不动点。沿此不动周期，如果有 reset，其增益严格小于一；如果没有 reset，且全部步均无严格裁剪，则周期总位移为 $p\alpha+z\ne0$，不可能闭合。因此必有严格裁剪，由 (16.17) 同样产生正损失。全部其他步增益至多一，故每个这样的物理周期率严格小于一。min-plus 非扩张性把该固定词的周期率转移到任意有限初始 Bob 行；有限前缀无影响，所以不存在最终周期达到词。这一论证包含所有闭守卫接触和严格裁剪，没有删去游戏中的物理动作。

从 Alice 顶点 $2$、零 Bob 行出发，沿共同字面 uncut 相位计算的实际原生终点均值分数为
$$
(A_{n,0},A_{n,1},A_{n,2})=(n-3,n-3,0)\qquad(n\ge2).
\tag{16.19}
$$
到上方轨的最优做法是首步取 $2\to0$ 得 $-2$，之后每步得一；较晚退出只会损失上方收益。到第三轨只能始终留在那里，得零。减去行最大值后这些行仍无限多个。这是从规定物理起点得到的 Alice 原生终点行，不是任意虚拟初始行，也不是单个 Bob 向量的两个坐标。故本例同时越过完整支撑、持续唯一赋值、有限加权行及至多两非空输出列的既有边界。

**精确重放。** [fixture.txt](../q61-sparse-assignment-additivity-20261204/fixture.txt) 的重放采用 $\mathbb Q(\sqrt2)$ 精确算术，逐个比较原始矩阵词的 min-plus 自由端点收益与 Bob 游走穷举。精确重放通过，覆盖 15 条物理边、2,340 个物理词、66,660 条 Bob 游走和前 32 次幂。其中物理词覆盖长度一至四的全部合法 Alice 边词；平移边在 $0,l,u,1$ 检验字面裁剪公式，幂检查同时核对两个赋值和与第三行公式。本次以禁止结果文件写回的方式重新执行同一精确重放，并核对结果与该 JSON 完全相同。有限重放只核对实现；(16.18)、(16.19)、无限行及周期不达到由上文给出所有时域的解析证明。

本节沿用 §12 的 Boshernitzan 秩二分量构造及唯一遍历性、Muchnik–Pritykin–Semenov 有效旋转编码 MSO，以及 §§5–6 的原始物理比较；新增的是 (16.2) 下的保端点运输删环、任意次临界轨道的统一宏界和原始词紧返回识别。结论属于所述承诺类，不扩张为 Meyerovitch–Young Question 6.1 的一般解答。

## 追加锚（本行以下为增补区）

## 17. 赋值的分量环障碍与无匹配临界子交换：精确物理值及达到判定

本节以 Theory pin `4c6c14fd96cf6a1638defeed6285804079b0922f` 的 §16 为基线，沿用同步宽度 $L$ 的原始物理模型：$K=\mathbb Q(\sqrt2)$，$X=[a,a+L]$ 包含零且对全部原始边不变，$a,L\in K$、$L>0$，$\alpha\in K\cap(0,1)\setminus\mathbb Q$。Alice 是任意有限本原有向多重图，Bob 是完全两状态图，原始收益矩阵的全部位置有限且属于 $K$，Bob 首尾自由、离线最小化。正规 uncut 分支是位移属于 $L(\alpha+\mathbb Z)$ 的平移；严格裁剪和恒定分支均按实际输出、实际增益作为 reset。闭守卫接触、两个不同物理端点及指定 Alice 起点全部保留。记正规原生 max-plus 转移为 $M(t)$，$t=(x-a)/L\pmod1$，$R(t)=\{t+\alpha\}$。以下的开字、开路径指在非空开相位域实现者，不能用人为选取的端点代表替代。

[分量环证明](../q61-assignment-component-cycles-20261204/component-cycle-proof.txt)、[临界子交换证明](../q61-assignment-component-cycles-20261204/critical-subexchange-proof.txt)和[无匹配物理算例](../q61-assignment-component-cycles-20261204/no-matching-fixture.txt)给出本节的构造数据。

**定理 17.1（精确 SCC 分解、统一偏差障碍与分量内充分 gauge）.** 假设每个开字母具有有限完美匹配。固定有限精确平局规则，为每个字母选最大赋值置换 $\pi(t)$，并为每个选中位置保存一条真正原始实现边。令 $g$ 是从抽象标签集 $\{1,\ldots,m\}$ 到物理 Alice 轨道的双射，构造**同时置换提升**
$$
T(t,g)=(Rt,\pi(t)\circ g),\qquad
w_b(t,g)=M(t)_{g(b),\pi(t)g(b)}.
\tag{17.1}
$$
它是在 $m!$ 片上的有限区间交换，不是仅跟踪一条轨道的 $m$ 片提升。计算其有限正规最小分量 $D$。对每个 $D$，在标签上建图 $\Gamma_D$：当某个非空开子图表允许有限位置 $(g(b),\pi(t)g(c))$ 时置弧 $b\to c$。令 $\mathcal S_D$ 为其强连通分量（SCC）集合，置
$$
\mu_b=\frac1{|D|}\int_D w_b(z)\,dz.
\tag{17.2}
$$
对一个处于 $D$ 的长 $n$ 正规行程 $z_r=T^rz$，在运输标签坐标写
$$
A_r(b,c)=M(t_r)_{g_r(b),\pi(t_r)g_r(c)},\qquad
P_S=A_0|_S\cdots A_{n-1}|_S.
$$
则有精确恒等式
$$
d(M(t_0)\cdots M(t_{n-1}))=\sum_{S\in\mathcal S_D}d(P_S),\qquad
\sum_{r=0}^{n-1}d(M(t_r))=
\sum_{S\in\mathcal S_D}\sum_{r=0}^{n-1}\sum_{b\in S}w_b(z_r).
\tag{17.3}
$$
故全部实现开乘积的赋值可加性，等价于所有 $D,S$ 上受限时间乘积的赋值可加性。

若此可加性成立，取 $b,c$ 属于同一 SCC，固定双向弧链及其逐弧等待界，总长度界分别为 $L_{bc},L_{cb}$。取 $G$ 为所有有限正规单步权重绝对值的有效上界，则对每个 $n\ge1$、每个正规起点 $z\in D$，亦对每个实现开中间行程，有
$$
\left|\sum_{r=0}^{n-1}\bigl(w_c(T^rz)-w_b(T^rz)\bigr)\right|
\le 2G(L_{bc}+L_{cb}).
\tag{17.4}
$$
特别地，同一 SCC 内必有 $\mu_b=\mu_c$；不等均值给出有效、有限、真正物理实现的不可加见证。

另有一个有限充分证书：对每个 $D,S$，提供有限分段 $K$-仿射势 $F_b(z)$ 和该 SCC 共用的标量 $c_S(z)$，在每个正规图表上要求
$$
A_z(b,c)\le c_S(z)+F_c(Tz)-F_b(z)\quad(b,c\in S),
\qquad
w_b(z)=c_S(z)+F_b(Tz)-F_b(z).
\tag{17.5}
$$
第一个条件只检验有限位置。不同 SCC 可用不同标量和不同均值，跨 SCC 的单向弧无需满足共同 gauge。此证书保证全部实现开乘积赋值可加，从而可应用 §16 的精确物理值和实际最终周期达到算法。这里既不宣称 gauge 必要，也不宣称一般可加性承诺可判定。

**证明.** 先说明分量与一致性的来源。$T$ 的长度属于 $K$，有理秩至多二，投影为无理旋转，故无周期分量。沿 §12 用切点差的有理部分和 $\sqrt2$ 部分求解可能的连接时间，再核验提升标签，得到有限分量图表；非周期最小分量的秩不能为一，适用 Boshernitzan 秩二唯一遍历性。不能仅由基旋转回归推断指定提升片或指定弧机会回归。

把每个分量的正规轨道放入保留切点两侧编码的紧致符号系统。其不变测度投影为旋转的 Lebesgue 测度，边界轨道零测，编码几乎处处恢复该分量交换；于是该分量的正规编码唯一遍历。选在弧机会内部的正测度柱集，其出现间隔在此编码中一致有界。细分所有分量和优选边界后，枚举有限行程，直到每个相应长度正规段均遇该柱集，得到有效等待界。对分段常数的 $w_b$，一致平均同样可用有限区间检验和分块求和有效认证。任一有限开行程可在其开域选避开可数边界轨道的相位，向前向后延伸。上述一致性针对这些正规编码，不要求任何自动端点代表本身回归。

在运输坐标中，每条路径的标签步都是 $\Gamma_D$ 的弧。任一有限产品赋值的端点置换分解成置换环，环内标签在路径可达关系下互相可达，因而位于同一 SCC。实现其中一个位置的路径也不能离开该 SCC 后返回，否则凝聚有向无环图中出现环。因此一个产品赋值恰由各 $P_S$ 的赋值组成，给出 (17.3) 第一式。每步的优选对角赋值在每个 $S$ 上也是最大；否则保留其他 SCC 的优选位置即可严格改善全局最大赋值，给出第二式。各受限乘积的差额均非负，因为可复合逐步最优赋值。其和为零恰当且仅当每项为零，证明精确等价。

在可加性下，复合优选路径实现各自产品位置：若一个位置可严格改善，保持其他优选端点位置不变，就严格改善整个赋值。现取任意长度 $n$ 的正规中间行程，在其起点之前向后延伸 $L_{bc}$ 步。从标签 $b$ 出发，按已选弧链在这段内到达 $c$，余步留在 $c$；中间 $n$ 步走 $c$ 的优选路径；其后至多 $L_{cb}$ 步回到 $b$。与全程保持 $b$ 的路径相比，两端、实际相位和原始时长相同。每个连接步的权重差至少 $-2G$，所以竞争路径改善量至少为
$$
\sum_{r=0}^{n-1}(w_c-w_b)(T^rz)-2G(L_{bc}+L_{cb}).
$$
它不能为正。反转标签得到负向界，即 (17.4)。有限开中间词可按上述避界方式延伸，故该界也覆盖所有实现开中间词。

若 $\delta=\mu_c-\mu_b>0$，一致平均给有效门槛，使所有足够长的中间段差至少 $\delta n/2$。选 $n$ 使 $\delta n/2>2G(L_{bc}+L_{cb})$，上述连接构造即严格改善一个优选产品位置；连同其余优选位置得到完整赋值的严格改善。避开有限构造中的边界后，见证在非空开相位域成立，可由有限精确枚举恢复原始物理边词。该见证首先针对实现开乘积承诺；将同一词改从零 Bob 行及指定 Alice 起点比较，仅有 §16 的有界物理比较误差和连接代价。延长停留段可使改善任意大，不能把虚拟相位称为零行精确可达状态。

最后，(17.5) 沿受限路径相加，中间势消去；再对 $S$ 的端点置换求和，得到统一上界
$$
|S|\sum_{r=0}^{n-1}c_S(z_r)
+\sum_{b\in S}F_b(z_n)-\sum_{b\in S}F_b(z_0).
\tag{17.6}
$$
复合优选路径达到它，它亦为逐步最大赋值之和。结合 (17.3) 即得全局可加性。细分势断点及其 $T$ 逆像后，条件都是有限 $K$-仿射区间检验。跨 SCC 路径可以存在，但不能参与返回的赋值环，故不妨碍此结论。$\square$

**等均值不充分的两字母物理例.** 取两轨、$X=[0,1]$、$\alpha=\sqrt2-1$，在 $A=(0,1-\alpha)$、$B=(1-\alpha,1)$ 上分别取
$$
M_A=\begin{pmatrix}0&2\\-3&0\end{pmatrix},\qquad
M_B=\begin{pmatrix}0&-3\\2&0\end{pmatrix}.
\tag{17.7}
$$
每个有序轨道对分别使用 §15 (15.11) 在两个字面闭 carry 守卫上的物理平移边，收益取相应位置；共八条原始边，Alice 完全且本原，Bob 完全且首尾自由。两字母的唯一最大赋值均为恒等，值为零；同时提升的每个相应分量上两个优选均值均为零，标签图强连通。但 $t=1/3$ 的一个开邻域实现 $AB$，路径 $0\to1\to0$ 得 $2+2=4$，另一优选位置得零。精确相乘给出
$$
d(M_AM_B)=4>0=d(M_A)+d(M_B).
\tag{17.8}
$$
因此同 SCC 等均值既不保证 (17.4) 的全部必要内容，更不保证可加性；(17.4) 也排除了等均值但差和无界的情形，固定时域可有限核对，但这里没有把所有时域的核对化为一般判定算法。

**定理 17.2（有有限临界子交换证书时的精确值与实际达到判定）.** 保留本节原始物理模型，但完全撤去有限匹配及赋值可加性假设。提供以下有限证书：

(a) $C$ 是非空有限个开轨道图表的并，端点属于 $K$；选取真正 uncut 原始边，在 $C$ 上除有限边界轨道外组成双射平移交换，投影到 $R$。其每个秩二最小分量的正规化长度平均均为同一个 $\mu\in K$。

(b) 在全部正规物理轨道态上提供一个有界有限分段 $K$-仿射函数 $H$，对每条原始开 uncut 边 $e:s\to s'$ 要求全局上帽
$$
g_e(s)-\mu\le H(s')-H(s).
\tag{17.9}
$$
这覆盖 $C$ 内、外及穿越 $C$ 的全部 uncut 边，不只覆盖选中边。

(c) 提供整数 $N\ge1$ 和有理 $\varepsilon>0$，使全部状态均避开 $C$ 的每条实现长度 $N$ 开 uncut 路径满足
$$
G_\gamma-N\mu\le-\varepsilon N.
\tag{17.10}
$$
无这样的路径时条件真。$C$ 的成员资格必须包括 Alice 轨道，不能只检查相位。

则有终止算法计算原始物理值 $V\in K$，并判定从每个指定 Alice 起点是否存在实际达到该值的最终周期词；肯定时恢复原始边词。字面 uncut 率为 $\mu$。一个有限字面宏 LP 可行当且仅当 $V=\mu$；在此分支，实际紧 reset 返回图有圈当且仅当最终周期达到。LP 不可行时 $V>\mu$，且有实际周期达到。证书可有限精确验证；本定理不声称一般输入必有此证书。

**证明：证书验证与 uncut 率.** 用精确区间运算检验选中边的守卫、像区间互不相交及并集等于 $C$，不能只检查局部单射。按 §12 求连接及分量，用秩二唯一遍历性计算各长度积分。其有效性来自所选交换自己的分量与正规编码，不是基旋转回归的替代推论。(17.9) 经共同仿射细分在端点极限检验；(17.10) 经长度 $N$ 的原始开路径及其实现域枚举检验。

对任意正规 uncut 路径，(17.9) 望远镜给 $G-n\mu\le\operatorname{osc}H$。字面 uncut 轨道对每个有限切相位至多命中一次；分割这些例外步并以真实闭守卫计算其有界增益，得到有效常数 $C_0$，使
$$
U_n\le n\mu+C_0.
\tag{17.11}
$$
所选交换任一分量的正规轨道有平均 $\mu$，给出下界，故 $U_n/n\to\mu$。原始 min-plus 非扩张性和本原 Alice 连接给每个指定起点 $V\ge\mu$，不要求选中轨道精确可从零达到。

**等值势与宏界.** 若 $V=\mu$，沿 §16 定义真实物理上确界势
$$
h_i(x)=\sup_{\gamma:(i,x)\to *}\bigl(G_\gamma(x)-|\gamma|\mu\bigr).
$$
原始闭合比较给有效 $W$ 使 $0\le h\le W$，且 $h_i$ 为 $1/2$-Lipschitz，满足 $h(s)\ge g_e(s)-\mu+h(s')$。在每个选中分量，非负 Bellman 松弛的长度积分为零；在正规选中图表连续，故恒零。微分得到沿所选平移交换的不变导数；分量遍历性与绝对连续性使 $h$ 在有限个分量图表上仿射。此刚性只需 $C$，不必延伸为整个系统的仿射刚性。

以 $C$ 的全部正规图表及有限离散种子为地标。种子包括所有物理、证书及分量切点、所有 reset 输出和零起点，并把每个种子相位标在**所有轨道**上。$a$ 与 $a+L$ 分别保存，按真实闭守卫模拟。加入种子后再细分 $C$；删去额外字面相位只能缩小 (17.10) 所检查的开路径集。

取 $B$ 为全部原始物理步 $|g_e-\mu|$ 的有效上界。一个 first-hit 地标宏两端在地标、内部无地标；至多两个边界步外，其内部无 reset、正规且完全在 $C$ 外。按 $N$ 步分块应用 (17.10)，余步和边界步用 $B$，得到对其**原始**长度 $n$、**原始**增益的界
$$
G_\gamma-n\mu\le-\varepsilon n+C_*,\qquad
C_*=(N+1)(B+\varepsilon),\qquad
J=\left\lfloor\frac{C_*+W}{\varepsilon}\right\rfloor.
\tag{17.12}
$$
长度一、二亦由此宽界覆盖；只有初始边界步而无末端地标的终端尾段也满足此界。故 $n>J$ 的宏中心化增益严格小于 $-W$，对任何 $[0,W]$ 内的端点势，其 Bellman 不等式自动成立且严格。这里不需删环，也不需受限转移的赋值可加性。

**有限 LP 的充要性.** 未知量是 $C$ 各细分图表上的仿射势及各真实种子的离散势。加入 $[0,W]$ 界、同一状态一致性、同一物理顶点上的 $1/2$-Lipschitz 兼容条件和应有单侧连续限制；这些与 §16 一样化为有限线性条件，不强加 $h_i(a)=h_i(a+L)$。枚举长度至多 $J$ 的全部**原始物理边词**，保留四类 first-hit 域：$C$ 到 $C$、$C$ 到种子、种子到 $C$、种子到种子。按每步守卫、reset、途中地标、轨道及目标图表细分，要求
$$
h_{\rm source}(x)\ge G_\gamma(x)-|\gamma|\mu+
 h_{\rm target}(f_\gamma(x)).
\tag{17.13}
$$
仿射开域以端点极限检验，真实单点单独按实际状态检验全部可用出边。必要性来自真实势及上述局部刚性。充分性将任意零起点实际路径按地标分解：短宏用 (17.13)，长宏用 (17.12)，内部势消去，最后无地标尾段亦有统一上界。于是所有词满足 $G-n\mu\le W+C_{\rm tail}$，物理比较给 $V\le\mu$。结合下界，LP 可行恰当且仅当 $V=\mu$。

**实际达到与严格分支.** 等值时取精确 $K$-LP 解。每个宏松弛非负，长宏严格松弛，所以实际紧返回只使用长度至多 $J$ 的原始宏。对每个 reset 种子，按 $t_s+n\alpha=c\pmod1$ 的 $K$ 系数比较求全部可能边界命中时刻，并逐轨道、逐实际出边模拟有限异常前缀。之后正规尾编码使用有限短宏及仿射松弛恒零表；由 §12 的有效旋转字 MSO 判定是否存在不提前 reset、最终到指定 reset 种子的原始紧返回，肯定后有限枚举恢复真实词。所有切点机会和闭守卫按字面检查，宏耗时始终为原始词长度。

所得有限紧返回图有圈，则势差消去给率为 $\mu$ 的真实重复词。反之，固定正长度周期若永久 uncut，其每期真实位移为 $L(p\alpha+z)\ne0$，不能永远留在 $X$。故达到词反复 reset；重复“reset 实际状态、周期位置”给真实闭圈。等值圈上的非负宏松弛总和为零，所有宏紧，紧返回图必有圈。识别始终使用原词，不能把改善后的替换词紧误当原词紧。

LP 不可行即 $V>\mu$。§12 的物理闭合论证给率 $r>\mu$ 的真实 reset 圈。枚举可求该圈及原生块长 $k$，使 $b=U_k/k<r$。$U_k$ 以开域和全部字面单点精确计算。设 $G_*$ 为实际单步增益上界，$q$ 为实际 reset 输出状态数，$C_1=k(G_*-b)$。任意长度 $d$ 的 first-reset 段由 uncut 前缀分块及最后 reset 得增益至多 $bd+C_1$。简单 reset 圈至多 $q$ 段，因此率至少 $r$ 者的总原始时长满足
$$
d\le D_0:=\left\lfloor\frac{qC_1}{r-b}\right\rfloor.
\tag{17.14}
$$
枚举界内真实简单 reset 圈，最大实际增益除以原始总时长就是 $V$：界外简单圈率低于 $r$，任意路径删去简单圈后的长段及最后 uncut 尾部受 $b$ 控制，不能提高渐近率。最大圈可实际重复，故严格分支有周期达到，且有限精确计算给 $V\in K$。最后，本原连接和 min-plus 非扩张性把重复词率转移到任意指定 Alice 起点及零 Bob 行；有限前缀不改变达到与否。$\square$

**四轨无匹配的物理例.** 取 $X=[0,1]$、$\alpha=\sqrt2-1$，正规转移恒为
$$
M=\begin{pmatrix}
1&-\infty&-\infty&-\infty\\
0&-\infty&-\infty&-\infty\\
-\infty&-2&0&-\infty\\
-\infty&-\infty&-2&-1
\end{pmatrix}.
\tag{17.15}
$$
每个有限位置 $\tau$ 配两条原始物理边：$(k,[l,u])=(\alpha,[0,1-\alpha])$ 和 $(\alpha-1,[1-\alpha,1])$，收益矩阵及实际更新为
$$
Q=\begin{pmatrix}\tau+k/2&\tau-k/2-l\\
\tau+k/2+u&\tau-k/2\end{pmatrix},\qquad
p=\operatorname{clamp}_{[l,u]}x,\quad x'=p+k,\quad
\Delta g=\tau-|x-p|/2.
\tag{17.16}
$$
六个有限位置给十二条边；十个缺失有序对各添四位置均为 $-4$ 的 reset 边，输出零，实际增益为 $-4-x/2$。共二十二条原始物理边，Alice 完全本原，Bob 全部位置有限且首尾自由。

每个 $M^n$ 的前两行均只支撑第零列，所以任何幂都没有有限完美匹配。每列在每个时域均非空：第零、二、三列有各自自环；第一列可在轨道二停留后于末步走 $2\to1$。对 $n\ge2$，存在 $2\to0$ 和 $2\to2$ 路径，但无 $0\to2$ 路径，因此不具有完整加性秩一支撑；持续非空的四列亦不落入两输出列瓶颈。

从轨道三、零 Bob 行沿共同字面 uncut 旋转，原生终点均值行对 $n\ge3$ 恰为
$$
(A_{n,0},A_{n,1},A_{n,2},A_{n,3})=(n-7,-4,-2,-n).
\tag{17.17}
$$
到轨道零最早可用 $3\to2\to1\to0$，得 $-2-2+0$，其后每步得一；推迟只损失收益。到二、到一分别早离开三后在二等待，收益为 $-2,-4$；到三只能停留。归一化减行最大值后仍无限多。这是规定物理起点的原生 Alice 终点行，不是任意虚拟初行或 Bob 两坐标。

取 $C$ 为轨道零全部正规相位及其选中 uncut 旋转环。其均值 $\mu=1$；$H=0$ 满足全局 (17.9)。在 $C$ 外全部内部 uncut 边权至多零，故 $N=1,\varepsilon=1$ 满足 (17.10)。所有实际步增益至多一，从轨道零及零行出发可沿字面旋转每步取均值增益一，自由端点收益为 $n-\{n\alpha\}/2$。由连接及非扩张性，每个指定起点均有 $V=1$。

然而任何固定闭词的连续物理高度映射在 $[0,1]$ 有不动点。在该真实周期上，有 reset 则产生严格低于一的步；无 reset 且无严格裁剪则总位移 $p\alpha+z\ne0$，不能闭合，故必有严格裁剪，也由 (17.16) 产生严格损失。其余步不超过一，所以该词周期率严格小于一。非扩张性把此率转移到任意初始 Bob 行；有限前缀无影响。因此本例等值但没有实际最终周期达到词，展示定理 17.2 的判定结论并非无条件达到承诺。

**精确重放与范围.** 已以禁止结果文件写回的方式执行现有精确 $K$ 算术重放，并逐项核对 `replay-result.json`，结果为 `PASS`。两轨例：八条物理边、680 个物理词、18,720 条 Bob 游走；四轨例：二十二条物理边、4,462 个物理词、128,624 条 Bob 游走。物理词覆盖长度一至四的全部合法 Alice 边词，原始 min-plus 自由端点值逐词与 Bob 游走穷举一致；平移公式在 $0,l,u,1$ 检验。两字母赋值差精确为四，四轨前 32 次幂核对无匹配、全列非空及 (17.17)。有限重放只核对实现，全部时域的结论由上述证明给出。

本节新增的是同一同时提升分量内的 SCC 精确分解、统一优选路径偏差障碍，以及无需匹配的临界子交换有限证书。其余依赖明确沿用 §12 的秩二唯一遍历性、正规旋转编码的有效 MSO 和 §§5–6、16 的原始物理比较及闭合论证。不等均值是有效否定条件，等均值不是充分条件；SCC gauge 与临界子交换均为给定的有限充分证书。本节不将这些承诺类结论扩张为 Meyerovitch–Young Question 6.1 的一般解答。

## 追加锚（本行以下为增补区）

## 18. Covering equal-mean exchanges: a finite physical closed-threshold test

Retain the original offline physical model of §§16–17. Put $K=\mathbb Q(\sqrt2)$. Alice has a finite nonempty primitive directed multigraph, and Bob has the complete two-state graph, including loops. Every original Alice edge $e:i\to j$ has a finite matrix $Q_e\in K^{2\times2}$. Alice supplies the whole word before Bob minimizes; both Bob endpoints and the terminal Alice vertex are free. Alice's initial vertex may be prescribed. The actual initial Bob score row is $(0,0)$, and the exact update and terminal payoff are
$$
a'_v=\min_{u\in\{0,1\}}(a_u+Q_e(u,v)),\qquad
W(w)=\min_v a_v^{\mathrm{final}}.
\tag{18.1}
$$
Writing $a=(g+x/2,g-x/2)$ gives the original physical update $x'=f_e(x)$, $g'=g+g_e(x)$. Assume that $X=[a,a+L]$ contains zero, is invariant under every original edge, and has $a,L\in K$, $L>0$. On each nonconstant uncut branch, $f_e$ is a translation by $L(\alpha+z)$, where $z\in\mathbb Z$ and one common $\alpha\in K\cap(0,1)\setminus\mathbb Q$ is supplied; $g_e$ is constant on that branch. All original formula and guard data are exact. Constant branches and strict clipping sides retain their actual outputs and gains. Closed uncut contacts remain uncut where that is the original branch. The two physical endpoints $a$ and $a+L$ are distinct.

On the finite native regular-phase partition, or a finite $K$-endpoint refinement of it, with $t=(x-a)/L\pmod1$, supply a permutation $\pi(t)$ of all Alice tracks and a genuine original uncut edge at each selected position. This defines a covering exchange
$$
T(t,i)=(Rt,\pi(t)i),\qquad R(t)=\{t+\alpha\},
\tag{18.2}
$$
on the entire regular physical state space. The selection need not maximize an assignment. Compute its finite component charts by the rank-two construction of §§12, 16–17, retaining the lifted sheet itinerary when checking connections. Let $w$ be the selected edge gain and let $D$ range over these regular minimal components. The additional hypothesis is that all their normalized length means coincide:
$$
\frac{1}{|D|}\int_D w\,d\ell=\mu\in K\qquad\text{for every }D.
\tag{18.3}
$$
This is a finite exact check. All chart endpoints, lengths and selected gains lie in $K$, so the means do also. The exchanges have rational rank at most two and no periodic component, since they project to an irrational rotation. Their minimal components have the unique ergodicity used in §§12, 16–17; recurrence on a specified sheet is not inferred just from base recurrence.

When the selection is the maximum-assignment selection of §17.1, a sufficient way to check (18.3) is to check that every label mean in every component of the simultaneous permutation lift has the same common value $\mu$. For each label $b$, the map $(t,g)\mapsto(t,g(b))$ is an exchange factor. Normalized length on a simultaneous component pushes forward to the invariant probability on a physical component, which is its normalized length by unique ergodicity. The images over all labels and simultaneous components cover all physical tracks. Alternatively, compute (18.3) directly on the smaller physical exchange. Equality only within one proper label SCC does not supply (18.3).

**Theorem 18.1 (An exact closed-threshold test from a covering equal-mean exchange).** Under these hypotheses, $V\ge\mu$ from every prescribed Alice start. A finite effectively constructible linear system over $K$ satisfies
$$
\text{system feasible}\quad\Longleftrightarrow\quad
V\le\mu\quad\Longleftrightarrow\quad V=\mu.
\tag{18.4}
$$
It uses all original one-step physical edges, including their clipping and constant regimes. If it is infeasible, $V>\mu$, and a terminating enumeration returns a legal nonempty closed Alice word $u$ with the exact repeatable lower bound
$$
r=\frac{W(u)}{|u|}\in K,\qquad r>\mu.
\tag{18.5}
$$
This conclusion does not compute $V$ in the strict branch or assert its membership in $K$. No assignment-additivity promise, global uncut cap at $\mu$, or drift condition outside a proper critical subexchange is assumed.

**Proof: physical comparison and a bounded Bellman potential.** Set $R_0=\max(|a|,|a+L|)$. Choose $M\in K_{\ge0}$ bounding the absolute values of every original Bob payoff. Primitivity effectively supplies a common positive length $d$ and a legal Alice connector of that length between every ordered pair of vertices. All these are finite data.

For a legal original word $w$ and virtual centered input row $(x/2,-x/2)$, let $G_w(x)$ denote its total center gain and $x_w$ its final physical difference. Min-plus composition is nonexpansive in the sup norm. Its free-endpoint payoff from that virtual row is $G_w(x)-|x_w|/2$, while the input row is at sup distance $|x|/2$ from $(0,0)$. Invariance of $X$ therefore gives
$$
|W(w)-G_w(x)|\le R_0\qquad(x\in X).
\tag{18.6}
$$
An exchange component has a regular orbit with average selected gain $\mu$. Its prefixes are legal original Alice words. Comparing them by (18.6) and prepending a bounded Alice connector proves $V\ge\mu$ for each prescribed start. This uses a bounded comparison of initial rows, not exact reachability of the virtual phase from zero.

Free-endpoint Bob minima are superadditive under legal Alice concatenation: every Bob response restricts on each block to one of the responses included in that block's free-endpoint minimum. Close a word $w:i\to j$ of length $n$ by the chosen length-$d$ connector $j\to i$. Repetition, followed if necessary by a connector from the prescribed initial Alice vertex, yields
$$
V\ge\frac{G_w(x)-R_0-dM}{n+d}.
\tag{18.7}
$$
If $V=\mu$, every such virtual path consequently satisfies
$$
G_w(x)-n\mu\le W_0,
\qquad W_0:=R_0+d(M+|\mu|)\in K.
\tag{18.8}
$$
Define, using all legal finite continuations at vertex $i$ and including the empty path,
$$
h_i(x)=\sup_{w:i\to *}\bigl(G_w(x)-|w|\mu\bigr).
\tag{18.9}
$$
Then $0\le h_i\le W_0$. Each coordinate of the terminal score row is a minimum of affine functions of $x$ with slopes $\pm1/2$. Its center gain is therefore $1/2$-Lipschitz, uniformly over words. The bounded supremum (18.9) is also $1/2$-Lipschitz. Splitting continuations according to their first edge gives the exact Bellman identity
$$
h_i(x)=\max\left(0,\max_{e:i\to j}
\{g_e(x)-\mu+h_j(f_e(x))\}\right).
\tag{18.10}
$$
In particular, every original edge, including every reset side, obeys
$$
h_i(x)\ge g_e(x)-\mu+h_j(f_e(x)).
\tag{18.11}
$$
There is no online selection of a single Bob state in any of these formulas.

**Componentwise affine rigidity.** On selected regular exchange charts, let
$$
s(z)=\mu+h(z)-w(z)-h(Tz)\ge0.
$$
Length preservation and (18.3) imply $\int_Ds\,d\ell=0$ for every component. On each open selected chart $s$ is continuous, so it vanishes there. Refine by component and selected-edge cuts. On the resulting charts the selected gain is constant and the selected map is a translation. Outside a null set, differentiation of $h-h\circ T=w-\mu$ therefore gives $h'=h'\circ T$. Finite piecewise translations preserve null sets. The bounded measurable derivative is invariant, and ergodicity of each $D$ makes it a constant $\sigma_D$ almost everywhere on that component. Since every $h_i$ is Lipschitz and hence absolutely continuous, on each physical component chart $I$ of track $i$,
$$
h_i(x)=\sigma_Dx+b_{i,I},\qquad |\sigma_D|\le\tfrac12.
\tag{18.12}
$$
The intercepts are separate chart unknowns; different components may have different slopes. All components are critical under (18.3), and the selection covers the whole regular physical space. Thus no uncovered open region needs an additional drift or return-time argument.

**The finite exact system.** Refine the finite component-chart partition by all original guard and formula cuts, reset outputs, and zero. On each open chart use (18.12), retaining a common slope $\sigma_D$ for all charts in the same component. Introduce a point value $v_{i,c}$ at every physical partition point on every Alice track. At an interior point equate that value to both adjacent affine limits; at a physical endpoint use only its one adjoining limit. Do not impose $v_{i,a}=v_{i,a+L}$. Impose $-1/2\le\sigma_D\le1/2$ and $0\le v_{i,c}\le W_0$. Endpoint bounds control each affine chart, and continuity with the slope bounds gives a globally $1/2$-Lipschitz function on each physical track.

For each original edge partition its source by the potential charts, its actual affine or constant formula regimes, and the inverse images in each regime of target potential cuts. On each resulting open interval, the difference in (18.11) is affine in the source coordinate. Require its two one-sided endpoint values to be nonnegative. At every literal source partition point require (18.11) separately, using that edge's actual gain and actual output representative. A constant-output regime evaluates the appropriate target point value or affine formula directly. Original closed contacts keep their original outputs; a one-sided limiting test never manufactures a reset or glues the two physical endpoints.

All these are finitely many linear equalities and inequalities in $\sigma_D,b_{i,I},v_{i,c}$, with coefficients in $K$. Edge-check subdivisions introduce no new potential unknowns and require no iterated pullback closure. Exact elimination over the ordered field $K$ decides feasibility. A real solution exists if and only if a $K$-valued solution exists, by linear elimination and back substitution over this ordered subfield of $\mathbb R$. Selected-edge tight equalities may be included: necessity proves them, and otherwise they follow from (18.3) and the integrated slack argument.

Necessity follows from (18.8)–(18.12). Conversely, any feasible solution defines a bounded physical potential satisfying (18.11) everywhere. Along any actual path starting at the zero Bob row,
$$
G_w(0)-|w|\mu\le
h_{i_0}(0)-h_{i_{|w|}}(x_w)\le W_0.
\tag{18.13}
$$
The original free-endpoint payoff is $W(w)=G_w(0)-|x_w|/2$, so $V\le\mu$. This handles arbitrary free terminal suffixes without a return-to-landmark condition. Combining with the lower bound proves (18.4).

For the strict branch, infeasibility gives $V>\mu$. Choose $\varepsilon>0$ with $\mu+\varepsilon<V$. For sufficiently long near-optimal original words, $W(w)>n(\mu+\varepsilon)$. Closing by the fixed connector loses at most $dM$, so eventually
$$
W(u)\ge W(w)-dM>(n+d)\mu.
$$
Enumerating legal words and these connectors, computing each $W(u)$ directly by (18.1), must therefore find (18.5). Superadditivity proves that repeating $u$ has asymptotic payoff at least $r$; a finite connector transfers the lower bound to every prescribed Alice start. This is a certified lower bound, not an identification of the repeated word's exact rate or of $V$. $\square$

**Example 18.2 (An equal-mean three-track SCC with a strict uncut branch).** Let $X=[0,1]$, $\alpha=\sqrt2-1$, $s=1-\alpha$, and $r\in K\cap[-1,1]$. Alice has vertices $0,1,2$. For each ordered pair $i,j$, install two distinct original edges, with data
$$
(k,[l,u])=(\alpha,[0,s])\quad\text{or}\quad
(\alpha-1,[s,1]),\qquad
M(r)=\begin{pmatrix}r&0&-3\\-3&-3&0\\0&-3&-3\end{pmatrix}.
\tag{18.14}
$$
For $\tau=M(r)_{ij}$, the original Bob matrix is
$$
Q(k,\tau,l,u)=
\begin{pmatrix}
\tau+k/2&\tau-k/2-l\\
\tau+k/2+u&\tau-k/2
\end{pmatrix}.
\tag{18.15}
$$
There are eighteen physical edges. Alice is complete and primitive; every Bob matrix entry is finite and belongs to $K$. Direct minimization of its two columns gives, on the entire physical interval,
$$
p=\operatorname{clamp}_{[l,u]}x,\qquad
f_e(x)=p+k,\qquad g_e(x)=\tau-|x-p|/2.
\tag{18.16}
$$
For $x<l$, $l\le x\le u$, and $x>u$, respectively, the center gains are $\tau-(l-x)/2$, $\tau$, and $\tau-(x-u)/2$, and the outputs are $l+k$, $x+k$, and $u+k$. Thus all original edges preserve $X$. At $x=s$ the two closed uncut choices have distinct actual outputs $1$ and $0$; both are retained.

The unique maximum assignment on either regular carry chart is the three-cycle $\pi=(0\to1\to2\to0)$, with total weight zero. The largest competing assignment is $r-3<0$. Selected gains are identically zero. The physical exchange is ergodic: its third power is the irrational rotation by $3\alpha$ on each sheet, and the exchange cyclically permutes the sheets. Its mean is $\mu=0$. The simultaneous permutation lift has two components of three sheets each, every label mean in either is zero, and every deviation graph is a single three-label SCC because $M(r)$ is fully supported. All preferred-path gain discrepancies vanish for every horizon, independently of $r$.

Nevertheless the exact original physical value is
$$
V(r)=\max(0,r).
\tag{18.17}
$$
Indeed every actual gain in (18.16) is at most $\max(0,r)$, giving the physical upper bound. For $r\le0$, follow the selected three-cycle, choosing the eligible carry edge at each actual phase from the zero row. Then $G_n=0$, $x_n=\{n\alpha\}$, and $W_n=-\{n\alpha\}/2$, which gives $V\ge0$ from every Alice start. For $r\ge0$, use the eligible $0\to0$ carry edges. From vertex zero they give $G_n=nr$ and $W_n=nr-\{n\alpha\}/2$. From either other vertex prepend a single original connector to zero and then make the carry choices from its actual output phase. This gives $V\ge r$, proving (18.17).

For $r>0$, $\pi^3$ is the identity. Keep the three-step preferred paths from tracks one and two, but use three uncut $0\to0$ steps from track zero. These supply the three distinct diagonal product positions, hence
$$
d(M(r)^3)\ge3r>0=3d(M(r)).
\tag{18.18}
$$
Every regular three-step rotation itinerary realizes these positions on a nonempty open physical phase domain. Thus this is an actual uncut assignment obstruction, and the true uncut rate is $r>\mu$. Equal SCC means, even with identically zero preferred discrepancies, do not decide equality of the physical value at the selected mean.

At threshold zero, the new system is feasible exactly when $r\le0$: $h=0$ is then a full physical certificate. If $r>0$, selected-edge tightness makes $h$ invariant under the ergodic exchange. Continuity forces one common constant on all three physical tracks, and (18.11) on an open $0\to0$ uncut branch would require $0\ge r$, a contradiction. This gives an exact analytic elimination, with no numerical LP assumption.

The family lies outside §11's common self-loop baseline: the two carry displacements with the same self-loop reward force each displacement-coboundary slope to vanish, whereas the three self-loop rewards are $r,-3,-3$. It also supplies no global uncut cap at the selected mean when $r>0$. This does not assert exclusion from every §17.2 certificate at a different, already known true uncut rate.

For every $r\in[-1,1]$, no eventually periodic Alice word attains (18.17). For a nonempty legal closed period $u$, its continuous physical period map sends $[0,1]$ into itself and therefore has a fixed point. If its fixed-point orbit had no strictly clipped step, its real displacement would be $|u|\alpha+z$, $z\in\mathbb Z$, which is nonzero. Thus some step is strictly clipped. That step has gain strictly less than $\max(0,r)$ by (18.16); every other step has gain at most that number. The total fixed-period gain divided by $|u|$ is strictly below (18.17). Repeating from its centered fixed-point row gives exactly this limiting rate, and sup-norm nonexpansiveness transfers the rate to any finite initial row, including the actual zero row and any row left by a finite prefix. Every eventually periodic Alice path has a legal closed tail period. The aperiodic carry paths used above do attain the asymptotic value.

The theorem extends the all-critical affine-rigidity mechanism in §12 to a covering equal-mean exchange on arbitrarily many Alice tracks, without first supplying the additivity or uncut-cap certificates of §§16–17. Its interval-exchange input is the component construction and rank-two unique ergodicity already cited there from Boshernitzan, *Rank Two Interval Exchange Transformations*, Theorems 1.1 and 2.16–2.17. The native `Q61CriticalPotential` supplies related physical word-gain, half-Lipschitz and Bellman ingredients; no Lean verification of Theorem 18.1 is asserted. Finite exact replay corroborates the original matrices, free-endpoint minima and example conventions; the all-length conclusions use the proofs above. For general inputs in the present class with $V>\mu$, exact value, field membership, a finite reset-duration cutoff and periodic attainment remain undetermined by this theorem. The example explicitly rules out a general strict-branch periodic-attainment conclusion. Inputs without the supplied covering equal-mean exchange and unrestricted Meyerovitch–Young Question 6.1 remain outside its scope.

## 追加锚（本行以下为增补区）

## 19. Three critical tracks: exact uncut/reset transition and inclusive periodic attainment

This batch continues §§17–18 from Theory commit `a8c53038192a22997cc00fc18f41615553358ccb`, without changing their statements. The new family has phase-dependent switching rewards, uses all three critical tracks, and has a nonsofic critical carry language. A physical potential computes both its uncut branch and its larger reset branch. This is a family in the original offline model of Meyerovitch–Young Question 6.1, rather than an algorithm for all primitive pairs. In particular, nonsoficity below is not identified with failure of the finite normalized weighted-row hypothesis in §7.

### 19.1. Original finite matrices, row update and literal contacts

Put $K=\mathbb Q(\sqrt2)$. Choose irrational $\alpha\in K$ with $0<\alpha<1/3$, and $u,v,w\in K\cap[0,1]$. Write

$$
s=1-\alpha,\qquad \delta=1-3\alpha>0,\qquad S=u+v+w.
\tag{19.1}
$$

Alice has vertices $0,1,2$ and two original edges, named $A$ and $B$, for every ordered pair of vertices, including loops. Thus Alice's graph is finite and primitive. Bob has the complete two-state graph with loops. Every original payoff is finite and belongs to $K$. Alice supplies the whole edge word before Bob minimizes; both Bob endpoints and Alice's terminal vertex are free. Alice's initial vertex may be prescribed.

The native reward arrays on the two carry charts are

$$
M_A=\begin{pmatrix}0&u&-3\\-3&0&-3\\w&-3&0\end{pmatrix},
\qquad
M_B=\begin{pmatrix}0&-3&-3\\-3&0&v\\-3&-3&0\end{pmatrix}.
\tag{19.2}
$$

For chart $A$ take $(k,l,h)=(\alpha,0,s)$, and for chart $B$ take $(k,l,h)=(\alpha-1,s,1)$. If $\tau=(M_A)_{ij}$ or $(M_B)_{ij}$ on its chart, the original edge $i\to j$ has the Bob payoff matrix

$$
Q(k,\tau,l,h)=
\begin{pmatrix}
\tau+k/2&\tau-k/2-l\\
\tau+k/2+h&\tau-k/2
\end{pmatrix}.
\tag{19.3}
$$

For an Alice word $e_1\cdots e_n$, propagate the entire conditional Bob row by

$$
r^{(0)}=(0,0),\qquad
r^{(t+1)}_b=\min_{a\in\{0,1\}}\bigl(r^{(t)}_a+Q_{e_{t+1}}(a,b)\bigr),
\qquad W_n=\min_b r^{(n)}_b.
\tag{19.4}
$$

This is exactly minimization over all $2^{n+1}$ Bob walks, with both endpoints free. Write $r=(g+x/2,g-x/2)$. Direct column minimization of (19.3) gives

$$
p=\operatorname{clamp}(x,l,h),\qquad y=p+k,\qquad
g'-g=\tau-\tfrac12|x-p|.
\tag{19.5}
$$

The actual initial phase is $x_0=0$. The closed interval $X=[0,1]$ is invariant under every original edge. At the common guard contact $x=s$, an $A$ edge has the actual output $1$ and a $B$ edge has the actual output $0$; both have gain $\tau$. These are two legal, distinct outputs, with no endpoint identification. At $x=0$ the $A$ edge is uncut, and at $x=1$ the $B$ edge is uncut. An edge outside its closed guard is still an original legal edge and has precisely the clipping loss in (19.5). In particular, if $G_n$ is the sum of center gains, then

$$
r^{(n)}=(G_n+x_n/2,G_n-x_n/2),\qquad W_n=G_n-x_n/2.
\tag{19.6}
$$

The unique maximum assignment of each array in (19.2) is the identity, with weight zero. A nonidentity transposition has weight at most $-2$. The largest possible three-cycle weight on $A$ is $u+w-3\le-1$, and on $B$ it is at most $v-6\le-5$. Thus the selected edges are the zero-reward self-loops. They give three irrational-rotation components, each of mean $\mu=0$. The simultaneous permutation lift has six components, all three label means in each are zero, and full deviation support gives one three-label SCC in each component. Every preferred-path gain discrepancy is identically zero at every horizon. These facts are independent of the reward parameters.

For $S>0$, there is also an actual open-product obstruction. The word $AAB$ is uncut on the nonempty interval $(\delta,1-2\alpha)$, of length $\alpha$. Its path $2\to0\to1\to2$ gains $S$, and the other two diagonal product positions have their zero-gain preferred paths. Hence

$$
d(M_AM_AM_B)\ge S>0,
\tag{19.7}
$$

although both one-step assignment weights are zero. This is a realizable open physical product, not a declaration that its virtual initial phase is reachable from the zero row. The actual-start proof follows.

### 19.2. Exact physical value at every closed threshold

**Theorem 19.1 (Three-track value and sharp attaining boundary).** For the eighteen original matrices (19.3), let $M_n(a)$ be the maximum of (19.4) over all length-$n$ Alice words starting at a prescribed vertex $a$, with terminal vertex free. Then, for every $a$,

$$
M_n(a)=nV+O(1),\qquad
V=\max\left(\alpha S,\frac S3-\frac{1-3\alpha}{6}\right)
=\begin{cases}
\alpha S,&0\le S\le\tfrac12,\\
S/3-\delta/6,&\tfrac12\le S\le3.
\end{cases}
\tag{19.8}
$$

The true uncut rate is $\alpha S$ throughout. There exists an eventually periodic original Alice word attaining $V$ if and only if $S\ge1/2$. In that inclusive case the period

$$
P=(A:2\to0,\ A:0\to1,\ B:1\to2)
\tag{19.9}
$$

attains $V$, after a finite original connector when needed. An actual uncut orbit from the zero row attains $\alpha S$ and uses all three critical tracks. In particular, both periodic-attainment outcomes occur in the strict branch $V>\mu$.

For every closed threshold $\theta\in K$, exact field comparison gives

$$
V\le\theta\quad\Longleftrightarrow\quad
\alpha S\le\theta\ \text{ and }\ S/3-\delta/6\le\theta.
\tag{19.10}
$$

At the selected mean $\mu=0$, equality $V=\mu$ holds exactly when $S=0$.

**Proof.** Set

$$
\begin{aligned}
\beta&=\min(S,1/2),&q&=(S-\beta)/3,
&\lambda&=\alpha\beta+q=S/3-\beta\delta/3,\\
c_1&=0,&c_0&=u-q,&c_2&=u+w-2q,\qquad H_i(x)=\beta x+c_i.
\end{aligned}
\tag{19.11}
$$

Since $\delta>0$, $\lambda$ is the maximum in (19.8). For every original physical edge $i\to j$, including its clipped parts, we claim

$$
\operatorname{gain}\le\lambda+H_i(x)-H_j(y).
\tag{19.12}
$$

Using (19.5), its slack is

$$
D=\lambda-\tau+c_i-c_j-\beta k
  +\beta(x-p)+\tfrac12|x-p|.
\tag{19.13}
$$

The last two terms are at least $(1/2-\beta)|x-p|\ge0$. For a diagonal edge the first four terms are $q$ on $A$, and $q+\beta$ on $B$. They are zero on $A:2\to0$, $A:0\to1$ and $B:1\to2$: use $c_2-c_0=w-q$, $c_0-c_1=u-q$, and $c_1-c_2=v-q-\beta$.

Every remaining entry is $-3$ and has strictly positive slack on its full physical domain. Indeed

$$
c_0=(2u-v-w+\beta)/3,\qquad
c_2=(u+w-2v+2\beta)/3
\tag{19.14}
$$

lie between $-2/3$ and $1$. Hence $-2/3\le H_i(x)\le3/2$ on $X$. Since the actual gain of such an entry is at most $-3$ and $\lambda\ge0$, its slack is at least $3-13/6=5/6$. This proves (19.12) for all eighteen original edges and all their contacts and clipping sides.

Telescoping from (19.4) yields the uniform all-word bound

$$
W_n\le n\lambda+H_a(0)-H_{i_n}(x_n)-x_n/2
      \le n\lambda+O(1).
\tag{19.15}
$$

For the uncut rate, instead take $\beta=S$, $q=0$ and $\lambda_u=\alpha S$, and write

$$
F_i(x)=Sx+d_i,\qquad(d_0,d_1,d_2)=(u,0,u+w).
\tag{19.16}
$$

Only on an uncut edge, the slack $\lambda_u+F_i(x)-\tau-F_j(x+k)$ is zero on the three switching positions and on the $A$ self-loops, and is $S$ on the $B$ self-loops. For a $-3$ entry it is $3+d_i-d_j$ on $A$ or $3+S+d_i-d_j$ on $B$, each at least $1$. Thus all literal uncut paths satisfy $G_n\le n\alpha S+O(1)$, even when $S>1/2$; a full physical inequality at slope $S$ is not asserted in that case.

Now start at vertex $2$ with the actual Bob row $(0,0)$. Put $t_n=\{n\alpha\}$ and assign the tracks by

$$
C_2=[0,\alpha),\qquad C_0=[\alpha,2\alpha),\qquad C_1=[2\alpha,1).
\tag{19.17}
$$

From track $2$ use $A:2\to0$, from track $0$ use $A:0\to1$, and from track $1$ use its $A$ self-loop until $t_n\ge s$, when use $B:1\to2$. Each rule sends the stated phase interval to the next correct track; $3\alpha<1$ guarantees the two $A$ steps after each $B$. Every step is literally uncut, the phase is $x_n=t_n$, and the initial states after one and two edges are exactly $(0,\alpha)$ and $(1,2\alpha)$. Thus the half-open track boundaries in (19.17) are resolved by actual edges, rather than a limiting phase convention. Every chosen edge is tight for (19.16), so for every $n\ge0$,

$$
\begin{aligned}
G_n&=n\alpha S+u+w-F_{i_n}(t_n),\\
r^{(n)}&=\left(n\alpha S+u+w-F_{i_n}(t_n)+t_n/2,
                    n\alpha S+u+w-F_{i_n}(t_n)-t_n/2\right),\\
W_n&=n\alpha S+u+w-F_{i_n}(t_n)-t_n/2.
\end{aligned}
\tag{19.18}
$$

The correction is bounded. This proves the exact uncut rate and an actual-start lower bound at every length. Irrational rotation equidistribution gives track frequencies $\alpha,\alpha,1-2\alpha$ on tracks $2,0,1$ and carry-$B$ frequency $\alpha$; the exact gain identity itself needs no ergodic theorem.

The original word $P$ in (19.9), also from the actual zero row, has phases

$$
0\longmapsto\alpha\longmapsto2\alpha\longmapsto0.
\tag{19.19}
$$

Only the last edge clips: its projection is from $2\alpha$ up to $s$, with distance $\delta$. The gains are $w,u,v-\delta/2$. Consequently

$$
W(P)=S-\delta/2,\qquad
r(P^m)=\bigl(m(S-\delta/2),m(S-\delta/2)\bigr)
\quad(m\ge0).
\tag{19.20}
$$

The prefixes of $P^\infty$ of lengths $3m+r$, $r\in\{0,1,2\}$, differ from $mW(P)$ by one of three fixed finite corrections. Thus they give the all-length lower bound $n(S/3-\delta/6)-O(1)$, not merely a bound along multiples of three. Together with (19.18) and (19.15) this proves (19.8) from vertex $2$.

For any other prescribed start, prepend one original connector to vertex $2$. It leaves a finite Bob row. Min-plus propagation by the same tail is nonexpansive in the sup norm: if $\|r-\widetilde r\|_\infty\le C$, then the two propagated rows and their terminal minima differ by at most $C$ at every tail length. Compare the connector row with $(0,0)$ in (19.18) or (19.20). Its fixed length and bounded comparison cost preserve both the asymptotic rate and the all-length $O(1)$ estimate. This does not reset Bob for free at the connector.

It remains to prove that the attaining boundary is necessary. If $S<1/2$, then $\beta=S<1/2$, and (19.13) is strictly positive at every strict clip, including the favorable switching edges. It is already strictly positive everywhere on a $-3$ entry. Take any nonempty legal closed Alice period of length $p$. Its physical map is a continuous self-map of $[0,1]$, hence has a fixed point. The corresponding period must have a strict clip. Otherwise each step is a translation, including a zero-overshoot closed contact, so its total real displacement is $p\alpha+z$ for an integer $z$, which cannot vanish.

Sum (19.12) around this fixed physical period. The potentials cancel and at least one strict slack remains. Thus its total center gain is strictly less than $p\lambda$. From the centered row at the fixed phase, repeating the period adds exactly this center gain each time, with unchanged phase, so its limiting free-terminal payoff per edge is strictly below $V$. Nonexpansiveness transfers that rate to every finite initial Bob row. A finite prefix has no effect on the rate, and an eventually periodic legal Alice path has a closed tail period. Hence none attains $V$ when $S<1/2$.

For $S\ge1/2$, (19.20) attains $V$. At $S=1/2$ its clipping loss is exactly compensated by the saturated slope $\beta=1/2$ in (19.13); the equality case must therefore be included. Finally, (19.10) and the assertion at $\mu=0$ follow directly from (19.8). $\square$

### 19.3. A nonsofic critical language and explicit parameter cases

**Proposition 19.2 (Nonsofic critical carry shift).** The compact shift orbit closure of the $A/B$ coding of the uncut critical orbit (19.17) is nonempty and nonsofic. Its three-track critical edge shift is also nonsofic.

**Proof.** On every finite segment of length $n$, rotation by $\alpha$ has a number of $B$ carries differing from $n\alpha$ by at most one. The same inequality holds for every finite block in the compact shift orbit closure, by passage to limits. Thus every sequence in this closure has $B$ frequency $\alpha$, which is irrational; none is periodic. The closure is nonempty: one may take limits of shifted longer interior segments of the actual one-sided orbit to obtain its two-sided language shift. Every nonempty sofic shift has a periodic point, obtained from a directed cycle in a finite labeled presentation after discarding vertices not on bi-infinite paths. This contradicts the frequency conclusion. The three-track edge shift has this carry shift as a letterwise factor. A factor of a sofic shift is sofic, so the edge shift cannot be sofic either. $\square$

Nonsoficity here concerns the selected uncut symbolic language. It does not identify this shift with the endpoint-order non-improvable pair shift in Meyerovitch–Young Equation (19), or give a new answer to Question 6.2. For $S>1/2$ the uncut orbit is not a physical value optimizer. Nor does nonsoficity imply that the union of normalized max-plus reward rows in §7 is infinite, or exclude finite potential certificates, rotation codings or MSO descriptions. No finite graph presentation of the critical language is used in Theorem 19.1.

**Example 19.3 (Both sides of the transition with unchanged preferred data).** Take $\alpha=1-\sqrt2/2$. If $u=v=w=1/12$, then $S=1/4$ and

$$
V=1/4-\sqrt2/8>0=\mu,\qquad
W(P)/3=5/12-\sqrt2/4<V.
\tag{19.21}
$$

The actual uncut aperiodic optimizer uses all three tracks, and no eventually periodic optimizer exists. If $u=v=w=1/6$, then $S=1/2$ and $V=1/2-\sqrt2/4$; $P$ already attains this closed transition value. If $u=v=w=1/3$, then $S=1$ and

$$
\text{uncut rate}=1-\sqrt2/2,\qquad
V=2/3-\sqrt2/4>1-\sqrt2/2,
\tag{19.22}
$$

with $P$ attaining the larger physical value. The preferred identity, the three-label SCCs in its simultaneous lift, all preferred means and all preferred discrepancies are unchanged across these inputs. The two native matrices depend on the chart and their favorable switches form a cycle using all three tracks. The attained high branch distinguishes this family from the constant-matrix Example 18.2, which has no periodic optimizer for any of its parameters.

These rational-reward specializations satisfy the existing finite-row certificate of Theorem 8.1: either native chart is fully supported, and its reward-lattice condition holds with $\lambda_0=H=U(i)=0$ and respective positive reward units $1/12$, $1/6$ and $1/3$. Every $-3$ entry is also an integer multiple of the indicated unit. More generally rational $u,v,w$ admit a common positive rational unit. Thus the nonsofic carry language in these examples coexists with finite admissible normalized weighted rows. No infinite-row assertion for arbitrary $K$-valued rewards is made.

### 19.4. Sources, exact replay and remaining scope

The original offline question is Meyerovitch–Young, [arXiv:2603.21449v1, Equation (6) and Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1). The physical row conventions, assignment lift and equal-mean boundary are those of §§17–18 at the stated Theory pin. Theorem 19.1, Proposition 19.2 and Example 19.3 are repo-derived December 4, 2026 results, adapted from this attempt's `proof.txt`; the family is not attributed to the cited literature. The prior equal-rate attempt is reused for its field-arithmetic implementation and conceptual ingredients. Its general equality test and constant-matrix special case are already Theorem 18.1 and Example 18.2 and are not claimed again as new results.

The supplied standalone [exact replay](../q61-three-track-reset-20261204/replay.py) uses Fraction-pair arithmetic in $K$. Its Bob-walk enumeration is independent of the conditional-row propagation. The [recorded result](../q61-three-track-reset-20261204/replay-result.json), reproduced with identical bytes during publication, reports PASS on eighteen parameter cases, with two exact irrational values of $\alpha$ and zero, low, boundary, high and asymmetric rewards: 1,620 physical-formula checks, 1,620 full physical-potential checks, 972 uncut-potential checks, 324 literal contact-output checks, 216 one-step assignments, 13,932 legal Alice words with all 203,472 Bob walks for those words, 4,644 closed-period fixed-point/Bob-cycle-mean checks, 4,608 exact zero-row critical prefixes, sixteen positive-product obstructions and 288 repeated-period eigenrows. These finite checks corroborate the original conventions and formulas. The all-length value, nonsoficity and all-period attainment criterion are proved above.

The assigned [independent ordinary-proof audit](../q61-three-track-reset-20261204/audit.txt) approves this concrete exact family and reports no blocking mathematical error. It matched the [research proof](../q61-three-track-reset-20261204/proof.txt), replay and result by SHA-256, compared the pinned Theory and the original paper, and independently reproduced every recorded case and total. Its [additional exact evidence](../q61-three-track-reset-20261204/replay-evidence.json) covers fifteen parameter cases with genuinely irrational rewards, including an asymmetric $S=1/2$ input and points $1/10000$ to either side: 1,350 independently assembled raw-matrix/formula/potential checks, 1,920 actual-start critical prefixes, fifteen reset periods and all 240 Bob walks for those periods. The audit's scope clarification about the rational examples and Theorem 8.1 is incorporated above. This is ordinary proof review and finite exact corroboration, not Lean/kernel verification. The supplied research proof and replay are the originating artifacts; this append and its source-theory intake were prepared separately for publication.

This gives an explicit exact family in the positive-open-cycle regime, where §11 alone supplies strict rise rather than its value. It is not asserted to fall outside every §17.2 certificate at its now-known true uncut rate. No generic algorithm for arbitrary equal-mean three-track SCCs, no general reset-duration cutoff and no removal of §7's separate finite normalized-row hypothesis is proved. The broader exact-value and attainment problem for all primitive pairs in original Question 6.1 remains open. No Lean verification or frozen declaration for this batch is asserted.

## 追加锚（本行以下为增补区）

## 20. Exact late-period approximation on both rational sides

This append continues the original eighteen-edge family of §19. It quantifies approximation by eventually periodic Alice words in the nonattainment regime, using both signs of the rational error. All payoffs and parameters retain their original field $K=\mathbb Q(\sqrt2)$: $\alpha\in K\setminus\mathbb Q$, $0<\alpha<1/3$, and $u,v,w\in K\cap[0,1]$, with $S=u+v+w$, $s=1-\alpha$ and $\delta=1-3\alpha$. The matrices, distinct contact outputs, actual Bob start $(0,0)$, offline minimization over whole Bob walks and free terminal conventions are exactly (19.1)–(19.6).

### 20.1. Capped repeating length and the exact two-sided error

**Theorem 20.1 (Exact late-$N$ two-sided periodic approximation).** For the original family (19.1)–(19.6), prescribe any Alice initial vertex $a$. For an integer $N\ge1$, let $V_N(a)$ be the supremum of the limiting free-terminal payoff rates of legal eventually periodic original Alice edge words starting at $a$, whose repeating tail has length at most $N$. The finite initial connector has no length cap, the actual initial Bob row is $(0,0)$, both Bob endpoints are free, and Alice's terminal vertex is free at each finite horizon. Then $V_N(a)$ is independent of $a$; write it as $V_N$.

If $0\le S<1/2$, put

$$
\rho_- = \tfrac12-S>0,\qquad \rho_+=\tfrac12+S>0,
\qquad
E_N=\min_{\substack{1\le p\le N\\m\in\mathbb Z}}
\frac{\rho_+\max(p\alpha-m,0)+\rho_-\max(m-p\alpha,0)}{p}.
\tag{20.1}
$$

For all sufficiently large integers $N$,

$$
V-V_N=E_N,\qquad V=\alpha S.
\tag{20.2}
$$

There are constants $0<c\le C<\infty$, depending only on $\alpha,S$, such that at every sufficiently large $N$,

$$
\frac{c}{N^2}\le V-V_N\le\frac{C}{N^2}.
\tag{20.3}
$$

If $S\ge1/2$, instead $V_N=V=S/3-\delta/6$ for every $N\ge3$, including the closed boundary $S=1/2$.

**Proof.** First we justify computing the rate at a fixed phase, without changing the original start or terminal conditions. Any legal nonempty closed Alice period $P$ of length $p$ has a continuous physical phase map $[0,1]\to[0,1]$, by the clamp formula (19.5). Choose a fixed phase $x_*$. Its finite centered Bob row $r_*=(x_*/2,-x_*/2)$ satisfies

$$
T_P(r_*)=r_*+L\mathbf1,
\tag{20.4}
$$

where $T_P$ is the exact min-plus row operator of the period and $L$ its total center gain at that phase. Min-plus row propagation is additively homogeneous and nonexpansive in the sup norm. Thus for any finite row $r$,

$$
\|T_P^k(r)-r_*-kL\mathbf1\|_\infty
\le\|r-r_*\|_\infty.
\tag{20.5}
$$

Applying each of the finitely many proper prefixes of $P$ gives the same bounded comparison at intermediate horizons. Taking the minimum of the two terminal scores therefore gives limiting rate $L/p$ from every finite row, in particular the actual zero row. Every prescribed Alice vertex can reach the base vertex of $P$ by a finite original connector. Its propagated Bob row is finite, so (20.5) also applies after this connector; Bob is never reset for free. Conversely, any eventually periodic legal Alice edge word has a closed tail period and a finite prefix, so its rate is one of these period rates. There are only finitely many periods of length at most $N$; consequently their best rate is attained and equals $V_N(a)$ for every $a$.

Assume now $S<1/2$. We first bound the gap of every original period, including those that clip or use unfavorable edges. At its fixed physical orbit write its edges as $e_t:a_t\to a_{t+1}$, its input phases as $x_t$, their actual projections as $z_t=\operatorname{clamp}(x_t,l_t,h_t)$, its native rewards as $\tau_t$, and its chart-$B$ indicators as $b_t\in\{0,1\}$. Then

$$
x_{t+1}=z_t+\alpha-b_t,\qquad
g_{t+1}-g_t=\tau_t-\tfrac12|x_t-z_t|.
\tag{20.6}
$$

Let $m=\sum_t b_t$ be the actual number of $B$ edges. Summing the closed phase equation gives

$$
\sum_{t=0}^{p-1}(x_t-z_t)=p\alpha-m.
\tag{20.7}
$$

Use the physical potential $F_j(x)=Sx+d_j$ with $(d_0,d_1,d_2)=(u,0,u+w)$, the $\beta=S$, $q=0$ specialization of (19.11)–(19.13). Its exact slack on $e_t$ is

$$
D_t=\alpha S-\tau_t+d_{a_t}-d_{a_{t+1}}-S(\alpha-b_t)
       +S(x_t-z_t)+\tfrac12|x_t-z_t|.
\tag{20.8}
$$

The phase-independent part is zero on $A:2\to0$, $A:0\to1$, $B:1\to2$ and the $A$ self-loops; it is $S$ on the $B$ self-loops. For a $-3$ entry it is $3+d_i-d_j$ on $A$ and $3+S+d_i-d_j$ on $B$, each at least $1$ because $0\le u,v,w\le1$. These exhaust all eighteen original edges. In particular every such part is nonnegative.

The remaining part charges $\rho_+$ per unit downward projection and $\rho_-$ per unit upward projection. Let $A_+$ and $A_-$ be their respective total nonnegative distances. Equation (20.7) gives $A_+-A_-=p\alpha-m$, so

$$
\sum_t D_t\ge\rho_+A_++\rho_-A_-
\ge\rho_+\max(p\alpha-m,0)+\rho_-\max(m-p\alpha,0).
\tag{20.9}
$$

The potentials telescope at the closed fixed phase, hence $pV-L=\sum_tD_t$. Dividing by $p$ and using the actual-start transfer already proved yields

$$
V-V_N\ge E_N
\quad\hbox{for every }N\ge1.
\tag{20.10}
$$

We next realize either sufficiently small signed discrepancy by an actual closed original period. Suppose $p\ge5$ and $m-p\alpha=\varepsilon$ with $0<\varepsilon<\delta$. Start at phase $0$ on vertex $2$ and follow the literal uncut critical rule (19.17) for $p-1$ steps. The phase at that time is

$$
\{(p-1)\alpha\}=s-\varepsilon>2\alpha,
\tag{20.11}
$$

and its track is vertex $1$. Close with the original edge $B:1\to2$. It projects upward from $s-\varepsilon$ to $s$, then returns the phase to $0$. All earlier edges are tight and uncut, and the last edge has slack exactly $\rho_-\varepsilon$. This legal closed Alice period therefore has gap $\rho_-\varepsilon/p$.

For the other sign, suppose $p\ge5$ and $p\alpha-m=\varepsilon$ with $0<\varepsilon<\alpha$. Calculate initially at phase $1$ on vertex $1$, with the following three actual edges:

$$
(1,1)\xrightarrow{B:1\to2}(2,\alpha)
\xrightarrow{A:2\to0}(0,2\alpha)
\xrightarrow{A:0\to1}(1,3\alpha).
\tag{20.12}
$$

Here each pair denotes (Alice vertex, phase). The first two resulting track labels are the closed contacts of the preceding critical intervals, with exactly the edges displayed; they are not reassigned by a half-open convention. Both $A$ inputs are below $s$ because $3\alpha<1$. These three edges are uncut and tight, and their final state lies in the ordinary critical chart for vertex $1$. Continue its uncut rule until $p-1$ edges have been used. The resulting phase and track are

$$
\{(p-1)\alpha\}=s+\varepsilon\in(2\alpha,1),\qquad i_{p-1}=1.
\tag{20.13}
$$

Close with the original $A:1\to1$ self-loop. It projects downward to $s$, then returns the phase to $1$. The period's only nonzero slack is $\rho_+\varepsilon$ on this last edge. Its gap is therefore $\rho_+\varepsilon/p$. Phase $1$ is a genuine fixed point of this physical period, and (20.4)–(20.5) transfer its rate to the actual zero row, including after any required connector. No ability to initialize Bob at phase $1$ is assumed. In both constructions, summing (20.6) and counting the final clipping displacement proves that the number of $B$ edges is exactly $m$, including the first $B$ in (20.12). The words are built entirely from the original labeled Alice edges and their original Bob matrices.

It remains to show that a minimizing pair in (20.1) eventually meets these construction bounds, with inverse-square error. Choose a positive constant $c_0\le1$ for which

$$
\left|\alpha-\frac mp\right|\ge\frac{c_0}{p^2}
\qquad(p\ge1,\ m\in\mathbb Z).
\tag{20.14}
$$

Such a constant exists by an elementary quadratic calculation. Take an integral quadratic polynomial $F(t)=A(t-\alpha)(t-\alpha')$ with the distinct conjugate $\alpha'$. At any rational $m/p$, $p^2F(m/p)$ is a nonzero integer. When $|m/p-\alpha|\le1$, the other factor has absolute value at most $1+|\alpha-\alpha'|$, giving (20.14) after decreasing $c_0$. Outside this neighborhood, any $c_0\le1$ suffices. It follows immediately that

$$
E_N\ge\frac{\rho_{\min}c_0}{N^2},\qquad
\rho_{\min}=\min(\rho_-,\rho_+),\quad
\rho_{\max}=\max(\rho_-,\rho_+).
\tag{20.15}
$$

For completeness, let $a_k/q_k$ be the usual simple continued-fraction convergents of $\alpha$. Their recurrence gives determinant $a_kq_{k-1}-a_{k-1}q_k=(-1)^{k-1}$. Writing $t_{k+1}$ for the complete quotient, the identity

$$
\alpha=\frac{a_kt_{k+1}+a_{k-1}}{q_kt_{k+1}+q_{k-1}}
\quad\hbox{gives}\quad
\left|\alpha-\frac{a_k}{q_k}\right|
=\frac1{q_k(q_kt_{k+1}+q_{k-1})}
<\frac1{q_kq_{k+1}}.
\tag{20.16}
$$

Combine this with (20.14) to get $q_{k+1}<q_k/c_0$. After the first strictly increasing pair of convergent denominators, choose the largest $q_k\le N$. Then $q_{k+1}>N$, so $q_k>c_0N$, and (20.16) gives

$$
E_N\le\frac{\rho_{\max}}{q_k^2}
\le\frac{C}{N^2},\qquad C=\frac{\rho_{\max}}{c_0^2}.
\tag{20.17}
$$

The minimum in (20.1) exists: for each of the finitely many $p$, its numerator tends to infinity as $|m|\to\infty$. More explicitly, positivity of both weights means only $m=\lfloor p\alpha\rfloor$ and $m=\lceil p\alpha\rceil$ need be considered. Thus $E_N\in K$ is a finite exactly computable minimum for this family. For any minimizing pair $(p,m)$, (20.17) implies

$$
|p\alpha-m|\le\frac{pE_N}{\rho_{\min}}
\le\frac{C}{\rho_{\min}N}\longrightarrow0.
\tag{20.18}
$$

Irrationality forces the denominators of all such minimizers to tend to infinity; a bounded set of denominators has a positive distance from its multiples of $\alpha$ to the integers. Thus eventually $p\ge5$ and the discrepancy is strictly below both $\alpha$ and $\delta$. It is nonzero. According to its sign, one of (20.11) or (20.12)–(20.13) realizes the minimizing error exactly. This proves the reverse of (20.10) for all sufficiently large $N$, hence (20.2). Equations (20.15) and (20.17) give (20.3) with $c=\rho_{\min}c_0$ and the displayed $C$.

Finally, if $S\ge1/2$, the actual reset period $P=(A:2\to0,A:0\to1,B:1\to2)$ has length $3$ and attains $V$ by (19.19)–(19.20). The actual-start connector argument applies, and the unrestricted upper bound $V_N\le V$ gives the stated equality for $N\ge3$. This includes $S=1/2$. $\square$

### 20.2. An elementary effective threshold

**Corollary 20.2 (Effective late-$N$ bound in the original field).** In the regime $0\le S<1/2$ of Theorem 20.1, choose a positive rational $c_0\le1$ satisfying (20.14), and put

$$
C=\rho_{\max}/c_0^2,\qquad
d_* = \min_{1\le p\le4}\operatorname{dist}(p\alpha,\mathbb Z)>0,
\qquad \eta=\min(\alpha,\delta,d_*).
\tag{20.19}
$$

Let $N_{\rm cf}$ be the larger denominator in the first strictly increasing pair of convergent denominators. Any integer $N_0$ satisfying

$$
N_0\ge N_{\rm cf},\qquad
N_0>\frac{C}{\rho_{\min}\eta}
\tag{20.20}
$$

is a valid threshold: (20.2) and (20.3), with $c=\rho_{\min}c_0$ and $C$ as above, hold for every integer $N\ge N_0$. These choices are effective using integer/rational arithmetic and exact comparisons in $\mathbb Q(\sqrt2)$.

**Proof.** The construction of (20.14) can be made rational: choose a rational $L>|\alpha-\alpha'|$ and take any positive rational

$$
c_0\le\min\left(1,\frac1{|A|(1+L)}\right).
\tag{20.21}
$$

The integral polynomial and such an $L$ are computable from the two rational coefficients of $\alpha\in\mathbb Q(\sqrt2)\setminus\mathbb Q$. The finitely many distances in $d_*$ are positive field elements; nearest integers and their exact distances are decidable in the same field. The finite continued-fraction prefix defining $N_{\rm cf}$ is also computable by exact comparisons. In fact $0<\alpha<1/3$ gives $q_0=1$ and $q_1=\lfloor1/\alpha\rfloor\ge3$.

For every $N\ge N_0$, (20.17) applies, and (20.18) is strictly less than $\eta$. If a minimizing pair had $p\le4$, its discrepancy would be at least $d_*$, a contradiction. Thus $p\ge5$. A positive discrepancy is strictly below $\alpha$ and a negative discrepancy has magnitude strictly below $\delta$, exactly the hypotheses of the two physical constructions. Their exact realization and (20.10) prove (20.2) throughout this explicit range, and (20.15)–(20.17) give (20.3). All quantities in (20.20) are positive and belong to $K$, so an integer strictly above its right-hand side is effectively available by exact field comparisons. For the §19 specialization $\alpha=1-\sqrt2/2$, $S=1/4$, the polynomial $F(t)=2t^2-4t+1$ and $L=2$ allow $c_0=1/6$. Then $C=27$, $\eta=d_*=\delta$, $N_{\rm cf}=3$, and the strict lower threshold is $108/\delta=432+324\sqrt2<891$. Thus $N_0=891$ is one explicit valid choice; the last strict comparison follows from $459^2>2\cdot324^2$. $\square$

### 20.3. Source, audit and scope

The original question and endpoint conventions remain Meyerovitch–Young, [arXiv:2603.21449v1, Equation (6) and Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1). Theorem 20.1 is repo-derived for the specific §19 family, from the supplied [periodic approximation proof](../q61-periodic-approximation-20261204/periodic-approximation.txt). The full [GPT Pro audit](../q61-periodic-approximation-20261204/periodic-oracle-audit.txt) reports PASS with no substantive mathematical gap. It checks both clipping signs, both original-edge constructions, fixed-phase transfer to the actual zero row, the quadratic approximation argument and the closed $S=1/2$ boundary. Its [model receipt](../q61-periodic-approximation-20261204/periodic-oracle-receipt.json) records the observed model as `gpt_6_pro` with effort `pro`. Corollary 20.2 spells out the elementary effective-bound follow-on in the supplied final proof; this publication does not claim that the Pro review separately audited that added explicit threshold.

A publication [exact replay](../q61-periodic-approximation-20261204/replay.py), with its [result](../q61-periodic-approximation-20261204/replay-result.json), corroborates six parameter cases, including zero rewards, genuinely irrational rewards, a small angle and a reward sum just below $1/2$. It reuses the attributed Fraction-pair field class from the reviewed §19 replay, assembles the original Bob matrices directly, and uses no floating-point decisions. It checks 9,324 closed periods of length at most four by their full two-state Bob period matrices; 184 positive-error and 186 negative-error constructed periods up to length 128; all 370 exact fixed-phase eigenrows; 3,330 actual-start/connector comparisons; and 786 minimizing-pair realizations across the checked caps. From the source repository root, run `python3 -B docs/develop/q61-periodic-approximation-20261204/replay.py`; its default dependency is the preserved §19 replay beside this artifact directory. This is finite corroboration prepared for publication, separate from the supplied Pro review. The all-period lower bound, eventual exact equality and effective threshold rest on the ordinary proofs above.

The underlying physical matrices, row potential, original-start argument and attainment transition were reviewed in the [§19 research proof](../q61-three-track-reset-20261204/proof.txt) and its [independent audit](../q61-three-track-reset-20261204/audit.txt). Those are reused dependencies, with their original attribution and evidence. The two-sided error weights and the realizations here use the literal physical clipping operations; neither an online Bob state nor an identified contact endpoint is substituted. The constants depend only on $\alpha,S$, and the rate is measured per original Alice edge, with the finite connector excluded from the repeating length.

This is an eventual exact finite-period approximation formula in one explicit field-valued family. It preserves the broader open scope of Q6.1 for arbitrary primitive pairs and unrestricted field membership. It also preserves the §19 distinction between a nonsofic critical carry language and finiteness of normalized weighted rows; no new conclusion about the endpoint-order shift in Q6.2 follows. Ordinary proof and the supplied Pro audit are the mathematical evidence here; no Lean/kernel verification or new literature priority claim is made.

## 追加锚（本行以下为增补区）
## 21. Shrinking-target reset bonuses: a strict cutoff obstruction and the exact Pell envelope

This append continues the offline physical model of §§18–20 at Theory commit `d57fc4b30997e6c7bf2462ad564a251114cc4817`, without changing any preceding statement. It changes the original payoff matrices: the family below has one Alice vertex, two Bob states and three original Alice edge types. Theorem 21.1 rules out a reset-duration cutoff chosen from geometry and the true uncut rate alone. Theorem 21.2 computes the full-payoff-dependent exact value, adjacent ties and compressed achieving words for the same family. The three-track period-cap approximation in §20 is a different problem.

The source question is Meyerovitch–Young, [arXiv:2603.21449v1, Equation (6) and Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1). The theory/formalization request is [requests #1255, comment 7406164565](https://github.com/the-omega-institute/trureturing-requests/issues/1255#issuecomment-7406164565). Neither theorem addresses arbitrary primitive graph pairs in original Q6.1. The separately proposed alternating-rotation family is outside this append and awaits its own review.

### 21.1. Original matrices, closed contacts and the short-return graph

Put $K=\mathbb Q(\sqrt2)$, $\alpha=\sqrt2-1$, $s=1-\alpha=2-\sqrt2$, and $\varepsilon\in K\cap[0,1/8]$. Alice has one vertex and three distinct original loops $A,B,Z$. Bob has vertices $0,1$ and all four transitions, including loops. The original payoff matrices, with Bob source indexing rows, are

$$
Q_A=\begin{pmatrix}\alpha/2&-\alpha/2\\\alpha/2+s&-\alpha/2\end{pmatrix},\qquad
Q_B=\begin{pmatrix}-s/2&-s/2\\1-s/2&s/2\end{pmatrix},\qquad
Q_Z=\begin{pmatrix}\varepsilon-s/2&\varepsilon-s/2\\\varepsilon+s/2&\varepsilon+s/2\end{pmatrix}.
\tag{21.1}
$$

Both graphs are primitive and every entry is finite. Alice supplies the entire word before Bob minimizes over entire walks, with both Bob endpoints free. Alice's only vertex is her prescribed start and free terminal. For a word $w=e_1\cdots e_n$, the actual initial row and update are

$$
a^{(0)}=(0,0),\qquad
a^{(j+1)}_v=\min_{u\in\{0,1\}}\bigl(a^{(j)}_u+Q_{e_{j+1}}(u,v)\bigr),\qquad
W(w)=\min_v a^{(n)}_v.
\tag{21.2}
$$

Thus the two row entries retain the minima over all Bob walks ending at each state. No online choice of a Bob mode is substituted. Write $a=(g+x/2,g-x/2)$. Direct column minimization gives, on the entire invariant interval $X=[0,1]$,

$$
\begin{aligned}
A:&\quad p=\min(x,s),& x'&=p+\alpha,&\Delta g&=-|x-p|/2,\\
B:&\quad p=\max(x,s),& x'&=p-s,&\Delta g&=-|x-p|/2,\\
Z:&\quad p=s,&x'&=0,&\Delta g&=\varepsilon-|x-s|/2.
\end{aligned}
\tag{21.3}
$$

The actual start is $x=0$ and $W(w)=G_w(0)-x_{\rm final}/2$, where $G_w(0)$ is total center gain. The uncut guards of $A,B$ are the closed intervals $[0,s]$, $[s,1]$. At $s$ their actual outputs are respectively $1$ and $0$, with zero loss. Their strict clipping sides reset to $1$ and $0$ with the displayed negative losses. Every such action remains legal. The constant map $Z$ has a singleton zero-distance contact at $s$; it is classified as a constant reset. If its singleton contact is instead called uncut, the true uncut rate below is unchanged. The physical endpoints $0$ and $1$ are distinct throughout.

For $D\ge1$, define the truncated first-reset multigraph on both endpoint labels $0,1$. From either seed retain every original word of individual duration $d\le D$ consisting of $d-1$ uncut $A/B$ steps and a final strict $A/B$ clip or the original constant $Z$. Its weight is its actual center gain, its duration is the number of original edges, and its target is the actual output endpoint. Let $S_D$ be the maximum total weight divided by total duration over all cycles, with value $-\infty$ if there is no cycle. Cycles may concatenate arbitrarily many retained returns. This is a bound on each first-reset duration, not on total period length or reset count. Both endpoint seeds and every original connector choice are included.

### 21.2. All-word physical domination and strict separation

**Theorem 21.1 (Exact physical renewal formula and geometry-only cutoff obstruction).** For (21.1)–(21.3), set

$$
t_n=\{n\alpha\},\qquad h_n=\varepsilon-|t_n-s|/2,\qquad
R_\varepsilon=\max\left(0,\sup_{n\ge0}\frac{h_n}{n+1}\right).
\tag{21.4}
$$

Every original finite word satisfies $G_w(0)\le |w|R_\varepsilon$ and $W(w)\le |w|R_\varepsilon$. If $M_n=\max_{|w|=n}W(w)$, then

$$
M_n=nV_\varepsilon+O(1),\qquad
V_\varepsilon=R_\varepsilon,\qquad c_{\rm nc}=0.
\tag{21.5}
$$

Here $c_{\rm nc}$ is the actual free-phase uncut asymptotic rate, including all literal contacts. At $\varepsilon=0$, $V_0=0$. For every $0<\varepsilon\le1/8$ in $K$, the maximum is positive, belongs to $K$, and is attained by an original return word followed periodically. Its shortest optimal period and every positive-rate period obey

$$
\frac{\varepsilon^2}{8}\le V_\varepsilon<8\varepsilon^2,\qquad
\text{every positive-rate period has length }>\frac1{8\varepsilon},\qquad
\text{some optimal period has length }\le\frac8\varepsilon.
\tag{21.6}
$$

For each integer $D\ge1$, taking $\varepsilon_D=1/(16D)$ makes every retained first-reset edge strictly negative, and

$$
S_D<0=c_{\rm nc}<V_{\varepsilon_D},\qquad
V_{\varepsilon_D}>\max(c_{\rm nc},S_D)=0.
\tag{21.7}
$$

The same strict separation holds for $0<\varepsilon\le1/(16D)$. Only the common additive bonus in $Q_Z$ varies. The graphs, physical phase maps, closed guards, reset outputs, field, start/terminal conventions and true uncut rate remain fixed. Consequently no cutoff determined by these data alone, or uniform in a neighborhood of zero bonus, makes the proposed short-return/uncut reduction exact. This does not rule out cutoffs using the full payoff input.

*Proof.* An uncut $A/B$ tail from $0$ has phase $t_n$ and center gain zero. From $1$ its first uncut letter is $B$, whereas from $0$ it is $A$; both reach $\alpha$. No positive-length such tail hits $s$, since $t_n=s$ would force $(n+1)\alpha$ to be an integer. Every reachable phase is an endpoint followed by such a tail, so the actual zero-start trajectory never uses the ideal contact of $Z$. The uncut path from zero has payoff $-t_n/2\in[-1/2,0]$ at every horizon. On arbitrary virtual uncut paths all $A/B$ gains are zero; if $Z$ at $s$ is counted as uncut it can occur at most once, because it outputs zero. Total uncut center gain is at most $\varepsilon$, uniformly in the starting phase and length. Arbitrarily long uncut paths exist, proving the true $c_{\rm nc}=0$ under either contact convention.

The $n$ uncut letters from zero followed by the original $Z$ return the actual row to $(h_n,h_n)$. Repetition has exact rate $h_n/(n+1)$, with bounded corrections at intermediate horizons.

For the upper bound split any original word at its occurrences of $Z$. Each completed block starts at phase zero, has an arbitrary $A/B$ prefix and ends with $Z$. All prefix gains are nonpositive. Nonpositive completed blocks are bounded by any nonnegative rate. For a positive block containing a strict $A/B$ clip, inspect its last such clip. If it is $B$, delete the prefix through that clip: its output is zero and its removed gain is negative. If it is $A$, its output is one. An immediate $Z$ would give gain $\varepsilon-\alpha/2<0$, so the next letter must be $B$; it is uncut and reaches $\alpha$. Replace the entire prefix through this $B$ by the single original $A$ from zero to $\alpha$. Again the reward increases, the duration decreases and the subsequent final $Z$ input is unchanged. The suffix after the last clip is uncut. Thus every positive completed block is dominated in both reward and duration by an actual return in (21.4). These replacements are physical original words, not free resets of Bob's scores. The final $A/B$ suffix has nonpositive gain. Summing proves the all-word bounds, including the terminal correction in (21.2).

Density supplies $|t_n-s|<2\varepsilon$ for every positive bonus. Since $h_n\le\varepsilon$, one positive return rate $r_*$ bounds every omitted duration $d>\lfloor\varepsilon/r_*\rfloor$ strictly below $r_*$. The positive maximum is therefore attained by a finite return. Its repetition and proper prefixes give $M_n\ge nR_\varepsilon-O(1)$ at every horizon. At zero bonus use the uncut path instead. This proves (21.5) and field membership. More explicitly, for any $\theta\in K$ the genuinely closed decision is false if $\theta<0$, is equivalent to $\varepsilon=0$ if $\theta=0$, and for $\theta>0$ is exactly

$$
V_\varepsilon\le\theta\quad\Longleftrightarrow\quad
\varepsilon-|t_{d-1}-s|/2\le\theta d
\quad\text{for every }1\le d\le\lfloor\varepsilon/\theta\rfloor.
\tag{21.8}
$$

The omitted tail has $\varepsilon/d<\theta$; equality is retained in the finite test.

For the strict cutoff claim, put $m=\lfloor(d-1)\alpha\rfloor+1$, so $1\le m\le d$ and

$$
t_{d-1}-s=d\sqrt2-(d+m),\qquad
\left|N_{K/\mathbb Q}\bigl(d\sqrt2-(d+m)\bigr)\right|
=|(d+m)^2-2d^2|\ge1.
\tag{21.9}
$$

The absolute conjugate is $d\sqrt2+d+m<4d$, hence $|t_{d-1}-s|>1/(4d)$. From seed one the same formula applies for $d\ge2$; for $d=1$ its distance is $\alpha>1/4$. Therefore each retained $Z$ edge of duration $d\le D$ has

$$
\text{gain}<\varepsilon-\frac1{8d}\le\varepsilon-\frac1{8D}.
\tag{21.10}
$$

All strict $A/B$ resets also have negative gains. Each seed and duration has precisely one strict $A/B$ reset and one $Z$ reset, giving $4D$ arcs. There are self-loops, so the finite maximum cycle rate is strictly negative at $0<\varepsilon\le1/(16D)$. Positivity of the true value proves (21.7), even allowing arbitrarily many short returns in a cycle.

A positive return must have $d>1/(8\varepsilon)$. Any positive-rate original period contains $Z$, since all $A/B$ gains are nonpositive. Rotate past a $Z$: its phase is now zero, and some completed block has positive gain. Domination gives a positive return of no greater length. Thus the same length lower bound holds for every positive period. Min-plus nonexpansiveness transfers its limiting rate between any finite rows, including the row left by an arbitrary finite original prefix.

For an effective lower bound use positive norm-one Pell pairs $(u,q)$ starting at $(3,2)$ with successor $(3u+4q,2u+3q)$. Choose the first $q\ge1/\varepsilon$; then $q\le6/\varepsilon$ and $0<\eta=u-q\sqrt2=1/(u+q\sqrt2)<1/(2q)\le\varepsilon/2$. The actual phase is $t_{q-1}=s-\eta$, so the return gain exceeds $3\varepsilon/4$ and its rate exceeds $\varepsilon^2/8$. Every positive return has rate at most $\varepsilon/d<8\varepsilon^2$. An optimal return satisfies $d\le\varepsilon/V_\varepsilon\le8/\varepsilon$. This proves (21.6). In particular, for dyadic $\varepsilon=2^{-j}$, $j\ge3$, every expanded positive-rate period has more than $2^{j-3}$ original edges, although the bonus uses $O(j)$ bits. $\square$

### 21.3. The exact 2378-step fixture

At $\varepsilon=1/4096$, use exactly the three matrices (21.1). The first positive return has duration $985$ and rate $570573/806912-\sqrt2/2$. The maximizing return has duration $2378$ and

$$
V_{1/4096}=\frac{\sqrt2}{2}-\frac{6887423}{9740288}>0,\qquad
L=-\frac{6887423}{4096}+1189\sqrt2=2378V_{1/4096}.
\tag{21.11}
$$

Its word consists of the $2377$ literal uncut carry letters from the actual zero row followed by $Z$: $1393$ letters $A$, $984$ letters $B$, and one $Z$. It uses three original edge types and has $2378$ original steps. The raw min-plus product, with $(P\otimes Q)_{ij}=\min_k(P_{ik}+Q_{kj})$, is

$$
Q_{e_1}\otimes\cdots\otimes Q_{e_{2378}}
=\begin{pmatrix}L&L\\H&H\end{pmatrix},\qquad
H=\frac{6887425}{4096}-1189\sqrt2.
\tag{21.12}
$$

The zero row maps exactly to $(L,L)$, and the Bob period graph has minimum cycle mean $\min(L,H,(L+H)/2)=L$. Thus repetition is a raw original-matrix witness. Exact field division gives $\lfloor\varepsilon/V_{1/4096}\rfloor=3419$. Checking all durations through $3419$ and bounding the tail by $\varepsilon/d$ certifies the global maximum. Equivalently it is the Pell winner $q_{10}$ in Theorem 21.2. The full word, with its terminal newline, has SHA-256 `88e140e1df7b64a87927b6696aed45dfc5c09ab1c5d69ad473ec5d5bf3f9caf0`.

The actual short-return graph gives

$$
S_{256}=\frac{489473}{692224}-\frac{\sqrt2}{2}<0=c_{\rm nc}<V_{1/4096}.
\tag{21.13}
$$

Its maximizing cycle is one duration-$169$ return. In fact $S_{984}<0$ too: every duration-$d\le984$ $Z$ gain from either seed is negative, as are all strict $A/B$ reset gains. Hence $985$ is the shortest positive-rate period; the shortest optimal-rate period is $2378$. The two lengths serve different assertions.

### 21.4. Exact Pell winners, sharp coefficient and compressed original words

Define $\lambda=1+\sqrt2$ and

$$
p_k+q_k\sqrt2=\lambda^k\quad(k\ge1),\qquad
(p_1,q_1)=(1,1),\quad(p_2,q_2)=(3,2),\qquad
a_k=\frac{\lambda^{-k}}2,\quad r_k(\varepsilon)=\frac{\varepsilon-a_k}{q_k}.
\tag{21.14}
$$

**Theorem 21.2 (Exact adjacent Pell envelope and compressed min-plus certificates).** For $0<\varepsilon\in K$, $\varepsilon\le1/8$, the exact physical value of (21.1) is

$$
V_\varepsilon=\max_{k\ge2}r_k(\varepsilon)>0.
\tag{21.15}
$$

Every maximizing physical return duration is a Pell denominator; no other duration ties. Put

$$
e_k=\frac{q_{k+1}a_k-q_ka_{k+1}}{q_{k+1}-q_k}\quad(k\ge1).
\tag{21.16}
$$

Then $e_k\downarrow0$ strictly, $e_1>1/8$, and $e_k\le\varepsilon\le e_{k-1}$ implies $V_\varepsilon=r_k(\varepsilon)$ for $k\ge2$. In an open interval there is one winning duration. At $\varepsilon=e_k$ precisely $q_k,q_{k+1}$ win. The smallest $k\ge2$ with $e_k\le\varepsilon$ selects the shorter winner at a tie. This computes $V_\varepsilon\in K$ and decides every closed threshold $V_\varepsilon\le\theta$, $\theta\in K$, in polynomial bit complexity for rational-coefficient encodings of the inputs. At zero bonus use $V_0=0$.

For sufficiently small positive $\varepsilon$, let $m=\lceil\log_\lambda(1/\varepsilon)\rceil$ and $x=\varepsilon\lambda^m\in[1,\lambda)$. With $z_+=\max(z,0)$ and $F(y)=\sqrt2(2y-1)_+/y^2$,

$$
\left|\frac{V_\varepsilon}{\varepsilon^2}-\max\{F(x),F(x/\lambda)\}\right|
\le\frac{4\sqrt2\,\varepsilon^2}{1-4\varepsilon^2}.
\tag{21.17}
$$

The unique leading switch is $x_*=(\lambda+1)/2$, and the full asymptotic cluster set, including along field-valued bonuses, is

$$
\operatorname{Clust}_{\varepsilon\downarrow0,\ \varepsilon\in K}
\frac{V_\varepsilon}{\varepsilon^2}=[4-2\sqrt2,\sqrt2].
\tag{21.18}
$$

For each winning index $k$, an $O(k)$-node straight-line grammar of lower Christoffel words constructs an achieving original period of length $q_k$. Evaluation at its leaves uses exactly $Q_A,Q_B,Q_Z$ and raw $2\times2$ min-plus multiplication. Its zero-row output is exactly $(\varepsilon-a_k,\varepsilon-a_k)$. The grammar and its product certificate have polynomial encoded size and verification cost, even when the expanded word has exponentially many edges. Up to cyclic rotation, optimal periodic words are precisely concatenations of these winning uncut-carry-plus-$Z$ blocks. Their shortest length is the smallest winning $q_k$.

*Proof: physical distance and strict exclusion.* The signed actual phase difference at duration $d$ is

$$
\delta_d=\{(d-1)\alpha\}-s
=d\sqrt2-\bigl[d+\lfloor(d-1)\alpha\rfloor+1\bigr]\in[-s,\alpha).
\tag{21.19}
$$

Positive reward implies $|\delta_d|<2\varepsilon\le1/4$, so the bracket is the unique nearest integer. Conversely an integer error of magnitude $<1/4$ lies in $[-s,\alpha)$ and is its unique representative. In particular, for $k\ge2$ the actual distance at $q_k$ is $\lambda^{-k}$. Duration one has actual distance $s=2-\sqrt2$, whereas its nearest-integer distance is $\alpha$; these are different, and both exceed $1/4$. It cannot win.

Conjugation gives $p_k-q_k\sqrt2=(-1)^k\lambda^{-k}$ and the recurrence gives $p_kq_{k+1}-p_{k+1}q_k=(-1)^k$. For $q_k\le d<q_{k+1}$ express any integer pair as

$$
(u,d)=a(p_k,q_k)+b(p_{k+1},q_{k+1}),\qquad a,b\in\mathbb Z.
\tag{21.20}
$$

If $b>0$, then $a<0$; if $b<0$, then $a>0$. The two Pell errors have opposite signs, so when $b\ne0$ their multiples add in absolute value, giving

$$
|u-d\sqrt2|=|a|\lambda^{-k}+|b|\lambda^{-(k+1)}>\lambda^{-k}.
\tag{21.21}
$$

When $b=0$, positivity implies $a\ge1$, and equality with $\lambda^{-k}$ requires $a=1$. Thus every positive non-Pell return is strictly dominated by a shorter Pell return of smaller distance. The interval $k=1$ contains only $d=1$, already excluded. Errors tend to zero, so a positive Pell candidate exists. Together with Theorem 21.1 this proves (21.15), including absence of non-Pell ties.

*Ordered switches and exact arithmetic.* Adjacent comparison gives $r_k\ge r_{k+1}$ exactly when $\varepsilon\ge e_k$. Since $2\le q_{k+1}/q_k\le5/2$,

$$
\frac{e_k}{a_k}=1+\frac{1-\lambda^{-1}}{q_{k+1}/q_k-1}\in(1,2),\qquad
e_{k+1}<2a_{k+1}<a_k<e_k.
\tag{21.22}
$$

Also $e_1>a_1>1/8$. Chaining adjacent comparisons in both directions proves the global envelope and the exact two-index tie rule; neither skipped winners nor nonadjacent ties are possible. The selected rates are positive since $e_k>a_k$.

For an input $\varepsilon=(u+v\sqrt2)/w>0$ with integers $w>0$ in a rational-coefficient encoding of total length $L$, the nonzero integral norm of $u+v\sqrt2$ has absolute value at least one. Its conjugate and $w$ are at most $2^{O(L)}$ in absolute value, so $\varepsilon\ge2^{-O(L)}$. Hence scanning the decreasing $e_k$ takes $O(L)$ steps. The recurrence $(p_{k+1},q_{k+1})=(p_k+2q_k,p_k+q_k)$ keeps all integers at $O(L)$ bits. Field operations on rational coefficient pairs and signs of $A+B\sqrt2$ are exact integer operations; opposite-sign comparisons reduce to $A^2$ versus $2B^2$ after clearing denominators. The final threshold comparison adds the encoding length of $\theta$. This proves polynomial bit complexity. It makes no claim for arbitrary unrepresented real inputs or for polynomial expanded witness length.

*Compressed physical words.* Put $b_k=p_k-q_k$. The Pell norm implies $\gcd(b_k,q_k)=1$. For $1\le j<q_k$,

$$
\left|j\alpha-\frac{jb_k}{q_k}\right|=\frac{j\lambda^{-k}}{q_k}<\frac1{q_k},\qquad
q_k\lambda^{-k}=\frac{1-(-1)^k\lambda^{-2k}}{2\sqrt2}<1.
\tag{21.23}
$$

The nonintegral rational grid is at distance at least $1/q_k$ from an integer. Thus these two floors agree. Code an increment zero by $A$ and an increment one by $B$ in the lower rational mechanical word of slope $b_k/q_k$. For $k\ge2$ the full rational word ends in $B$; delete that final letter and append $Z$. The result is exactly the $q_k-1$ uncut letters from zero followed by the original reset. Deleting the last letter is essential for both signs of the Pell error.

Here is a concatenation construction with no expanded word. For $a/b<c/d$, $b,d>0$, and $bc-ad=1$, put $z=(a+c)/(b+d)$. For $0\le n\le b$ and $0\le j\le d$,

$$
nz-na/b=\frac{n}{b(b+d)},\qquad
(b+j)z-(a+jc/d)=\frac{d-j}{d(b+d)}.
\tag{21.24}
$$

These nonnegative shifts are smaller than the corresponding rational grid spacing. The floors coincide, so the lower word of the mediant is the lower word of the smaller parent followed by that of the larger parent. The initial fractions $(b_1,q_1)=(0,1)$ and $(b_2,q_2)=(1,2)$ have words $A$ and $AB$. For each $k\ge3$, take the mediant of indices $k-2,k-1$, then its mediant with $k-1$, always sorting parents by exact rational slope. Both determinants are one; the result is $2(b_{k-1},q_{k-1})+(b_{k-2},q_{k-2})=(b_k,q_k)$. Two concatenation nodes per index suffice. Following and rebuilding the rightmost path deletes the final $B$ with $O(k)$ further nodes, and one final concatenation appends $Z$.

At an original leaf use the actual matrix (21.1); at a concatenation use raw min-plus product. Topological evaluation computes the full original product. Its entries are minima of sums of $q_k$ original entries, with coefficient bit length polynomial in $L+k$. Applying the product to the zero row gives $(\varepsilon-a_k,\varepsilon-a_k)$ by the physical floor identity. This supplies the achieving certificate; the ordered switches supply its optimality upper bound.

Any positive-rate period contains $Z$. Rotate just past a $Z$; the phase is zero and the rate is a duration-weighted average of its completed block rates. A nonpositive block falls strictly below the positive optimum. A positive block with an $A/B$ clip has a strict reward improvement and a shorter return by Theorem 21.1, so its rate is strictly below the optimum too. Every optimal block must therefore be an uncut prefix followed by $Z$ of a winning Pell duration. Conversely concatenations of winning blocks give exactly their common rate. Initial finite connectors and cyclic rotation affect only bounded initial discrepancies, by min-plus nonexpansiveness. This proves the period characterization.

*Uniform coefficient and the entire cluster interval.* Conjugation also gives

$$
q_k=\frac{\lambda^k-(-1)^k\lambda^{-k}}{2\sqrt2},\qquad
\frac{r_k(\varepsilon)}{\varepsilon^2}
=\frac{F(y)}{1-(-1)^k\lambda^{-2k}},\quad y=\varepsilon\lambda^k,
\tag{21.25}
$$

where the latter equality is for positive scores; for other scores take the positive part on the left. Positivity implies $\lambda^{-2k}<4\varepsilon^2$, and $0\le F(y)\le\sqrt2$. The absolute correction from $F(y)$ is therefore at most $4\sqrt2\varepsilon^2/(1-4\varepsilon^2)$, uniformly in the index and parity.

For sufficiently small $\varepsilon$, both $m,m-1\ge2$. If $k\le m-2$, then $y\le x/\lambda^2<1/\lambda<1/2$, giving a nonpositive score. If $k\ge m+1$, then

$$
r_k\le\varepsilon/q_{m+1}<\varepsilon/(2q_m)\le r_m.
\tag{21.26}
$$

Thus only $m,m-1$ can win. The corresponding leading multiplicative-grid maximum is also $\max(F(x),F(x/\lambda))$: $F$ increases up to one and decreases afterward. Taking maxima preserves the uniform error bound, proving (21.17), which is an $O(\varepsilon^2)$ error in the normalized value and an $O(\varepsilon^4)$ error in the value itself.

On $x\in[1,\lambda]$, $F(x)$ decreases and $F(x/\lambda)$ increases where positive. Their unique crossing solves $2x-1=\lambda(2x-\lambda)$, giving $x_*=(\lambda+1)/2$ and common value $4-2\sqrt2$. Their maximum is continuous, has value $\sqrt2$ at both endpoints, and has image exactly $[4-2\sqrt2,\sqrt2]$. The uniform error excludes any other cluster limit. For every point in this image choose a corresponding real $x$, choose $x_j\in K\cap[1,\lambda)$ approaching it, and set $\varepsilon_j=x_j\lambda^{-m_j}$ with integers $m_j\to\infty$. These are field-valued bonuses with the required normalized phases; continuity and the vanishing uniform error give the prescribed limit. This proves all of (21.18), not just its endpoints. $\square$

### 21.5. Reuse, provenance, exact evidence and reader commands

These are repo-derived results for the displayed physical family, originating in the supplied [cutoff proof](../q61-reset-cutoff-pell-20261204/cutoff-proof.txt) and [successor Pell proof](../q61-reset-cutoff-pell-20261204/pell-proof.txt). The main-repository silver arithmetic is already present at the source-reported main pin `e98ef1065f407bb25fc87727b64bb9e78bc6a886`: [`silverPell_error_formula`, `silverPell_determinant`, `silver_best_approximation`](https://github.com/the-omega-institute/trureturing/blob/e98ef1065f407bb25fc87727b64bb9e78bc6a886/D5/S1/Words/Mechanical/SilverSlopeAbelianPellArithmetic.lean). The existing [`Q61PellClockRate.optimalGain_eq_pell_plateau`](https://github.com/the-omega-institute/trureturing/blob/e98ef1065f407bb25fc87727b64bb9e78bc6a886/D5/S3/Combinatorics/Graph/Walks/Q61Clock/Q61PellClockRate.lean) concerns the three-state clock's running minimum of distances and one. It is not the two-Bob-state rate $(\varepsilon-\text{physical distance}/2)/d$. Reuse those arithmetic results and existing physical row/reset-profile ingredients in eventual formalization. The new claims here are the all-word physical transfer, strict geometry-only obstruction, rate envelope, exact tie analysis, analytic cluster interval and original-matrix grammar certificates, rather than a new discovery of Pell arithmetic.

The [independent cutoff audit](../q61-reset-cutoff-pell-20261204/cutoff-audit.txt) approves the physical domination, strict obstruction and fixture. It independently reconstructs the full matrix (21.12) and the exact short-return cycle rates. Its absolute-norm correction is incorporated in (21.9). The archived source proof is preserved verbatim; its old norm sign and ambiguous phrase about the number of edges are corrected in this append. Its reviewed proof hash is `12f869833eb4777918af1c5caf069b22bdca69e522a4dcdd2b9ceb7eeb896567`.

The [independent Pell review](../q61-reset-cutoff-pell-20261204/pell-review.txt) approves the final successor proof, hash `d4984b044459645310ae978fe51d18c17fe9c7edb5341cccef0a0371b8b7e9d8`, including the corrected duration-one distance, full cluster argument and original-edge grammar. The supplied [GPT Pro audit](../q61-reset-cutoff-pell-20261204/pell-pro-audit.txt) is a qualified pass of an earlier formulation, requiring correction of the physical $d=1$ convention and specification of the binary input/witness model. Its examples also shift the Pell indexing; (21.14) fixes the indexing explicitly. The final statements use the independent review's corrected convention and the smallest-index tie selector, not uniqueness of an index in overlapping closed intervals. The [request](../q61-reset-cutoff-pell-20261204/pell-pro-request.json), [raw response](../q61-reset-cutoff-pell-20261204/pell-pro-audit.sse) and [receipt](../q61-reset-cutoff-pell-20261204/pell-pro-receipt.json) are preserved; the receipt records observed model `gpt_6_pro`, effort `pro`. That Pro request did not include the later Christoffel grammar, whose review evidence is the independent Pell audit and raw-product replay.

The portable companions preserve the authors' arithmetic and checks while adapting provenance inputs and output filenames to sibling reader artifacts. They need only Python's standard library. From the source-theories repository root, run:

```sh
python3 -B docs/develop/q61-reset-cutoff-pell-20261204/cutoff-replay.py
python3 -B docs/develop/q61-reset-cutoff-pell-20261204/cutoff-independent-replay.py
python3 -B docs/develop/q61-reset-cutoff-pell-20261204/pell-replay.py
```

The [author cutoff replay](../q61-reset-cutoff-pell-20261204/cutoff-replay.py) and its [result](../q61-reset-cutoff-pell-20261204/cutoff-result.json) check original row/contact formulas, all 55,980 Bob responses for 1,089 short Alice words, clipping-removal replacements, 1,364 negative short-reset arcs, closed thresholds and the raw 2378-step witness. The [independent cutoff replay](../q61-reset-cutoff-pell-20261204/cutoff-independent-replay.py) and its [result](../q61-reset-cutoff-pell-20261204/cutoff-independent-result.json) use direct integer-square-root phases and normalized integer triples, check 13,120 original-word bounds, and compare 46,399 simple-cycle rates in the bounded reset graphs. The [full winning word](../q61-reset-cutoff-pell-20261204/winning-word.txt) is preserved.

The [Pell replay](../q61-reset-cutoff-pell-20261204/pell-replay.py), [result](../q61-reset-cutoff-pell-20261204/pell-result.json) and [compressed witnesses](../q61-reset-cutoff-pell-20261204/pell-compressed-witnesses.json) check the final conventions, exact ties and closed thresholds; nine expanded original periods through length 2378; and eleven huge raw original min-plus products, both parities through $k=513$, exact adjacent ties, and the winner for $\varepsilon=2^{-512}$. The largest duration has 651 bits and its reachable grammar has 1537 nodes. The same replay checks 68 exact coefficient identities and uniform error bounds. Its finite tests corroborate the ordinary all-index and full-cluster proofs above. [Source hashes and adaptation details](../q61-reset-cutoff-pell-20261204/sources.json) preserve the pinned antecedent and the separate authorship/review evidence. No Lean/kernel verification or frozen declaration of this append is asserted.

Section 5 already provides an algorithm for the narrow single-Alice-vertex class containing this example. The strict-separation methods elsewhere in the volume may use full-payoff-dependent bounds and are unaffected. This append proves neither a general geometry-independent reduction nor a solution of the exact-value or field-membership questions for arbitrary original Q6.1. It makes no literature-priority claim. The alternating-rotation successor remains outside both theorems pending separate review.

## 追加锚（本行以下为增补区）
## 22. Input-dependent quadratic slopes and an alternating continued-fraction envelope

This append continues §21 at published Theory commit `e313dc09898a130aa37d3db74f011945fbdade93` ([Theory #391](https://github.com/the-omega-institute/trureturing-source-theories/pull/391)), preserving all preceding bytes and numbering. The same original physical reset matrices now admit an input slope. Theorem 22.1 gives polynomial bit complexity for the promised quadratic-field representation, including large partial quotients and a compressed original-edge witness. Theorem 22.2 specializes that theorem to a slope whose odd convergents never win, proves its rational switching thresholds, and determines its full sharp coefficient interval. The earlier statement that this successor awaited review describes the scope of the earlier publication; the separate reviews cited below now supply its evidence.

The original question is Meyerovitch–Young, [arXiv:2603.21449v1, §4 Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) and [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1). The latest queue registration for this append is [requests #1255, comment 7407199965](https://github.com/the-omega-institute/trureturing-requests/issues/1255#issuecomment-7407199965). These results concern the displayed physical family and its offline protocol. The exact-value and field-membership questions for arbitrary primitive graph pairs remain open.

### 22.1. The shared physical family and exact closed decisions

Put $K=\mathbb Q(\sqrt2)$. Let $\alpha\in K\cap(1/4,1/2)$ be irrational, set $s=1-\alpha$, and let $\varepsilon\in K\cap[0,1/8]$. Alice has one vertex and the three original loops $A,B,Z$. Bob has two vertices and all four transitions, including loops. With Bob source indexing rows, use exactly

$$
Q_A=\begin{pmatrix}\alpha/2&-\alpha/2\\\alpha/2+s&-\alpha/2\end{pmatrix},\qquad
Q_B=\begin{pmatrix}-s/2&-s/2\\1-s/2&s/2\end{pmatrix},\qquad
Q_Z=\begin{pmatrix}\varepsilon-s/2&\varepsilon-s/2\\\varepsilon+s/2&\varepsilon+s/2\end{pmatrix}.
\tag{22.1}
$$

Both graphs are primitive. Alice commits her whole word before Bob minimizes over whole walks, with both Bob endpoints free. The actual initial row is $(0,0)$, each update is $a'_v=\min_u(a_u+Q_e(u,v))$, and the terminal score is $W(w)=\min_v a_v$. Writing the row as $(g+x/2,g-x/2)$ gives, on the invariant interval $[0,1]$,

$$
\begin{aligned}
A:&\quad x'=\min(x,s)+\alpha,&\Delta g&=-(x-s)_+/2,\\
B:&\quad x'=\max(x,s)-s,&\Delta g&=-(s-x)_+/2,\\
Z:&\quad x'=0,&\Delta g&=\varepsilon-|x-s|/2.
\end{aligned}
\tag{22.2}
$$

Here $W(w)=G_w(0)-x_{\mathrm{final}}/2$. At the literal contact $s$, the outputs are $1,0,0$, respectively. Strict clipping remains legal, and the endpoints $0,1$ remain distinct. The uncut orbit from zero is the irrational rotation with carry letters $A$ below $s$ and $B$ above $s$.

Let $p_i/q_i$ be the ordinary simple continued-fraction convergents of $\alpha$, with $p_0/q_0=0/1$, and put $c_i=|q_i\alpha-p_i|/2$.

**Theorem 22.1 (Varying-slope exact optimizer and compressed original-edge certificate).** For (22.1), every original finite word satisfies $G_w(0)\le |w|V$ and $W(w)\le |w|V$, where

$$
V=\max\left(0,\sup_{d\ge1}\frac{\varepsilon-|\{(d-1)\alpha\}-s|/2}{d}\right).
\tag{22.3}
$$

The maximum original offline payoff at horizon $n$ is $nV+O(1)$. At $\varepsilon=0$, $V=0$. For $\varepsilon>0$, put $M=\lceil1/\varepsilon\rceil$. Then

$$
V>\frac{\varepsilon}{2M}>0,\qquad
V=\max\left(0,\max_{q_i\le2M}\frac{\varepsilon-c_i}{q_i}\right)\in K.
\tag{22.4}
$$

All maximizing positive physical return durations are among these convergent denominators. Every nonconvergent positive return is strictly dominated. The algorithm scans all retained convergents and preserves all exact ties; it need not assume that adjacent crossover levels are ordered or that every convergent wins.

Encode $\alpha,\varepsilon$, and a submitted threshold $\theta\in K$ by two binary rational coefficients each, of combined length $L$. The exact value and all closed decisions $V\le\theta$ can be computed with polynomial bit cost in $L$. When $V>0$, a winning original-edge straight-line program can also be computed with that bound. A winning duration $q$ admits $O(\log q)$ binary grammar nodes. Node addresses contribute $O(\log\log(q+2))$ bits per node; the full certificate and its raw min-plus verification still have polynomial encoded size and cost. These are claims for this promised irrational $K$-input representation and the displayed bonus range.

*Proof: the physical all-word reduction.* The column minima give (22.2) directly. Split an arbitrary word at its occurrences of $Z$. Each completed block starts at zero. Its $A/B$ prefix has nonpositive center gain. In a positive block with a strict clip, inspect the last clip. If it is $B$, delete the prefix through it: it outputs zero and the deleted gain is strictly negative. If it is $A$, it outputs one. An immediate $Z$ would give total gain at most $\varepsilon-\alpha/2<0$. The next letter must therefore be the uncut $B$ from one to $\alpha$; an $A$ would be another strict clip. Replace the entire prefix through that $B$ by the single original $A$ from zero to $\alpha$. The gain strictly increases, the duration decreases, and the final phase is preserved. After either replacement the remaining suffix is uncut.

Thus a positive completed block is bounded by the gain of a shorter uncut prefix followed by $Z$. Its gain is bounded by (22.3) times the shorter duration, hence by that nonnegative rate times the original duration. Nonpositive blocks satisfy the same bound. The final $A/B$ tail has nonpositive center gain, and its terminal correction cannot increase the score. This proves the bound for every word, without an eventual-periodicity assumption. Conversely an uncut prefix of length $d-1$ followed by $Z$ maps the actual zero row to $(h,h)$, with $h=\varepsilon-|\{(d-1)\alpha\}-s|/2$. Repetition realizes $h/d$; the uncut path realizes rate zero with bounded terminal loss. Once a positive maximizing return is found, its repetitions and bounded remainders prove the assertion at all horizons. At zero bonus use the uncut path.

The actual signed error is

$$
\delta_d=d\alpha-\bigl(\lfloor(d-1)\alpha\rfloor+1\bigr)\in[-s,\alpha).
\tag{22.5}
$$

Positive gain forces $|\delta_d|<2\varepsilon\le1/4<\min(\alpha,s)$, so its integer is nearest. Conversely a nearest-integer error of magnitude $<2\varepsilon$ lies in this same representative interval and is physically realized. At $d=1$ the actual signed error is $-s$, whereas the $0/1$ convergent has absolute error $\alpha$. Its arithmetic line $\varepsilon-\alpha/2$ is strictly negative throughout the stated range, so including it in a maximum with zero is harmless. Positive candidate lines always have the correct physical representative.

*Uniform cutoff and all-convergent comparison.* Partition $[0,1)$ into $M$ half-open intervals of length $1/M$ and place the $M+1$ points $\{j\alpha\}$, $0\le j\le M$, in them. Two in one interval supply $1\le d\le M$ with $\|d\alpha\|<1/M\le\varepsilon$. This is a physical return of gain $>\varepsilon/2$ and rate $>\varepsilon/(2M)$. Every $d>2M$ has rate at most $\varepsilon/d<\varepsilon/(2M)$. A maximizer is therefore attained within the claimed cutoff, which depends on the payoff bonus rather than geometry alone.

Consecutive convergent vectors form an integer unimodular basis, have strictly increasing denominators here, and have opposite nonzero signed errors. These facts follow from the continued-fraction determinant recurrence and substitution identity. For $q_i\le d<q_{i+1}$, write any integer pair uniquely as

$$
(p,d)=a(p_i,q_i)+b(p_{i+1},q_{i+1}),\qquad a,b\in\mathbb Z.
\tag{22.6}
$$

If $b>0$, the duration bound forces $a<0$; if $b<0$, positivity of $d$ forces $a>0$. For $b\ne0$ the error contributions therefore add in magnitude, and

$$
|p-d\alpha|=|a|\,|p_i-q_i\alpha|+|b|\,|p_{i+1}-q_{i+1}\alpha|
>|p_i-q_i\alpha|.
\tag{22.7}
$$

If $b=0$, then $a\ge1$, with equal error only for $a=1$. A positive physical return in this interval is consequently dominated by the positive physical candidate at $q_i$, strictly unless it is that convergent. This excludes intermediate convergents and multiples as additional positive winners. Negative candidate lines cannot win because the cutoff already supplies a strictly positive one. This proves (22.4).

The genuinely closed decision is false for $\theta<0$; for $\theta=0$ it holds exactly when $\varepsilon=0$. For $\theta>0$ one may either compare the exact finite maximum in (22.4), or use the equivalent physical finite test

$$
V\le\theta\quad\Longleftrightarrow\quad
\varepsilon-|\{(d-1)\alpha\}-s|/2\le\theta d
\quad(1\le d\le\lfloor\varepsilon/\theta\rfloor).
\tag{22.8}
$$

The omitted tail has $\varepsilon/d<\theta$. Equality is included, including $\theta=V$. The convergent algorithm uses (22.4), not enumeration of the possibly enormous interval in (22.8).

*Joint-input bit complexity, including overshoot.* Clear the rational coefficient denominators to write positive $\varepsilon=(u+v\sqrt2)/w$, with integers of $O(L)$ bits and $w>0$. The nonzero integer norm $u^2-2v^2$ has absolute value at least one, and the conjugate numerator and $w$ are at most $2^{O(L)}$. Hence $\varepsilon\ge2^{-O(L)}$, also under cancellation. The cutoff has $O(L)$ bits. Since $q_{i+2}\ge2q_i$, only $O(L)$ convergents are relevant.

From a retained convergent and its predecessor, with $(p_{-1},q_{-1})=(1,0)$, recompute the next complete quotient directly from the original input:

$$
x_{i+1}=\frac{p_{i-1}-q_{i-1}\alpha}{q_i\alpha-p_i},\qquad
\alpha=\frac{p_ix_{i+1}+p_{i-1}}{q_ix_{i+1}+q_{i-1}}.
\tag{22.9}
$$

The denominator is nonzero. The retained integer coefficients have $O(L)$ bits. Rationalizing this expression uses a fixed number of operations on rational coordinates with $O(L)$ bits, including a nonzero norm with that bound. Thus the next quotient and its floor have $O(L)$-bit encodings even when the next partial quotient is numerically huge. Exact signs in $K$ reduce to integer signs and squared-integer comparisons; binary search finds the floor in polynomial bit time. The first excluded denominator $q_{i+1}=\lfloor x_{i+1}\rfloor q_i+q_{i-1}$ also has $O(L)$ bits. Scores and threshold comparisons have polynomial bit cost. No bound on partial-quotient sizes and no enumeration up to a partial quotient or the cutoff is assumed.

*The actual word and its compressed matrix product.* For a winning $p/q$, the complete-quotient identity gives $|q\alpha-p|<1/q$, and unimodularity gives $\gcd(p,q)=1$. For $1\le j<q$, the displacement between $j\alpha$ and $jp/q$ is $<1/q$, while the noninteger rational grid point $jp/q$ is at distance at least $1/q$ from any integer. Their floors coincide. The lower rational mechanical word of slope $p/q$ therefore agrees with the uncut physical prefix through its first $q-1$ letters. It ends in $B$ because $0<p<q$. Delete that final $B$ and append the original $Z$.

For determinant-one parents $a/b<c/d$, $bc-ad=1$, and $z=(a+c)/(b+d)$, the exact floor shifts are

$$
nz-na/b=\frac{n}{b(b+d)}\quad(0\le n\le b),\qquad
(b+j)z-(a+jc/d)=\frac{d-j}{d(b+d)}\quad(0\le j\le d).
\tag{22.10}
$$

These are nonnegative and smaller than the respective parent grid spacings. The lower mediant word is consequently the lower-parent word followed by the upper-parent word. Start at words $A$ for $0/1$ and $B$ for $1/1$. The first digit $a_1$ gives $A^{a_1-1}B$. At each later digit, the variable parent remains on the same side of the fixed previous parent, with determinant magnitude one. Its $a_i$ mediants produce the previous word raised to $a_i$, concatenated on the appropriate side of the older word. Build this power by binary doubling. Since $q_i\ge\prod_{j=1}^i a_j$ and $i=O(\log q_i)$, the node count is $O(i+\sum_j\log(a_j+1))=O(\log q_i)$. Rebuilding the rightmost path deletes the final leaf within the same order; append one $Z$ leaf.

Each leaf is an original matrix in (22.1). Each internal node takes their raw $2\times2$ min-plus product. A product entry is the cost of some minimizing Bob walk, a sum of at most $q$ original entries. A fixed common denominator for the input entries has $O(L)$ bits, and integer multiplicities are bounded by $q$. Entries therefore have $O(L+\log q)=O(L)$-bit coordinates. Applying the resulting matrix to $(0,0)$ gives exactly $(\varepsilon-c_i,\varepsilon-c_i)$ at a winning root. This verifies attainment by original edges in polynomial bit time; optimality uses the all-word and convergent arguments above. $\square$

### 22.2. Explicit alternating slope: skipped convergents and rational switches

Now fix $\alpha=\sqrt2/4$ in the same matrices (22.1), and put $\Lambda=3+2\sqrt2$. Its continued fraction is $[0;2,\overline{1,4}]$. Write $(P_m,Q_m)=(p_{2m},q_{2m})$ for the even convergents, starting with $(0,1),(1,3),(6,17),(35,99)$, and define

$$
Q_m=\frac{\Lambda^m+\Lambda^{-m}}2,\qquad
P_m=\frac{\Lambda^m-\Lambda^{-m}}{4\sqrt2},\qquad
R_m(\varepsilon)=\frac{\varepsilon+P_m/2}{Q_m}-\frac\alpha2,\qquad
b_m=\frac1{2(Q_{m+1}-Q_m)}.
\tag{22.11}
$$

**Theorem 22.2 (Strict odd-convergent skipping, rational crossovers and sharp cluster interval).** For $0<\varepsilon\in K$, $\varepsilon\le1/8$, every odd-index convergent line is strictly below the maximum of its two even neighbors. The physical value is $V=\max_{m\ge1}R_m(\varepsilon)>0$. The rational numbers $b_m$ strictly decrease to zero, with $b_0=1/4$. If $b_m\le\varepsilon\le b_{m-1}$, then $R_m$ wins. On each open interval it is the unique winning return duration; at $\varepsilon=b_m$ exactly $Q_m,Q_{m+1}$ win. The shortest optimal period has the smaller winning duration. Selecting the least $m\ge1$ with $b_m\le\varepsilon$ gives the shorter winner at a tie.

The recurrence scan uses $O(1+\log(1/\varepsilon))$ index steps. This counts arithmetic iterations. With binary rational coefficients, the exact values, closed threshold comparisons and compressed original words have polynomial bit cost in the combined bonus and threshold encoding length, by Theorem 22.1. An $O(m)$ node count is not an assertion of constant bit cost per operation or per node address.

For sufficiently small positive $\varepsilon$, let $n$ be the least nonnegative integer with $x=(\varepsilon/\alpha)\Lambda^n\ge1$, so $x\in[1,\Lambda)$. Set $F(y)=(2y-1)_+/(\alpha y^2)$ and $H(x)=\max(F(x),F(x/\Lambda))$. Then

$$
\left|\frac{V}{\varepsilon^2}-H(x)\right|\le\frac{4\varepsilon^2}{\alpha^3},\qquad
\operatorname{Clust}_{\varepsilon\downarrow0,\ \varepsilon\in K}\frac{V}{\varepsilon^2}
=[\sqrt2,2\sqrt2].
\tag{22.12}
$$

The leading branches cross at $x_*=(\Lambda+1)/2$. Every point of this interval, including both endpoints, is a subsequential limit along allowed field-valued bonuses.

*Proof: strict skipping.* The successive complete quotients after $\alpha$ are $2\sqrt2$, $(\sqrt2+1)/2$, and $2(\sqrt2+1)$; the last two repeat. This proves the continued fraction. Put $c_j=|q_j\alpha-p_j|/2$ and $r_j=(\varepsilon-c_j)/q_j$. Theorem 22.1 restricts all positive winners to these lines. For even $j$, write $q=q_j$, $Q=q_{j+1}$. The next digit is one, so $q_{j+2}=q+Q$ and $c_j=c_{j+1}+c_{j+2}$. The neighboring crossover levels are

$$
t_j=c_{j+1}+\frac{Q c_{j+2}}{Q-q},\qquad
t_{j+1}=c_{j+1}+\frac{Q(c_{j+1}-c_{j+2})}{q}.
\tag{22.13}
$$

Their strict order $t_j<t_{j+1}$ is equivalent to $c_{j+2}/c_{j+1}<1-q/Q$. The following digit four gives $c_{j+2}/c_{j+1}<1/4$. The right side is $1/2$ at $j=0$ and greater than $3/4$ thereafter, since $Q=4q+q_{j-1}$. Thus the strict order holds for every even $j$. Since $1/q_j$ decreases with $j$, the odd line could be at least both neighbors only if $\varepsilon\le t_j$ and $\varepsilon\ge t_{j+1}$, which is impossible. This includes the crossing points and proves strict domination, even when the odd line itself is positive.

*Closed even winners and rationality of the switch.* The even vectors satisfy $v_{m+1}=6v_m-v_{m-1}$. The closed forms (22.11) satisfy that recurrence and the initial values, and give

$$
Q_m\alpha-P_m=\alpha\Lambda^{-m}>0,\qquad
Q_mP_{m+1}-Q_{m+1}P_m=1.
\tag{22.14}
$$

The determinant also follows by the intervening continued-fraction digit one. Equating neighboring even rates cancels the common $-\alpha/2$ and gives

$$
\varepsilon(Q_{m+1}-Q_m)
=\frac{Q_mP_{m+1}-Q_{m+1}P_m}{2}=\frac12.
\tag{22.15}
$$

This proves the rational formula $b_m$, rather than inferring rationality from a numerical crossing. The differences $Q_{m+1}-Q_m$ strictly increase to infinity, so $b_m\downarrow0$. Moreover $R_m\ge R_{m+1}$ exactly when $\varepsilon\ge b_m$. Chaining these comparisons in both directions proves the global winner intervals and excludes every other even line, with exactly two even ties at a boundary. Positivity follows also from Theorem 22.1; alternatively $b_m>\alpha\Lambda^{-m}/2$. Strict nonconvergent domination and strict odd skipping exclude any additional duration ties.

At $\varepsilon=1/164=b_2$, the complete winning set is $\{17,99\}$ and

$$
V=\frac{29}{164}-\frac{\sqrt2}{8},\qquad
r_{q=82}=-\frac{2377}{13448}+\frac{\sqrt2}{8}<V.
\tag{22.16}
$$

At $\varepsilon=1/200$ the unique winner is $99$ and $V=389/2200-\sqrt2/8$. These are exact identities in $K$; the decision $V\le V$ is true. Theorem 22.1 constructs the physical word at each winner. Here the digits one and four require a bounded number of mediants per update, giving $O(m)$ grammar nodes with original $A/B/Z$ leaves.

For the shortest-period assertion, a positive optimal period must contain $Z$, since every $A/B$ gain is nonpositive. Rotate just past a $Z$. Its completed blocks start at zero, and its periodic rate is the duration-weighted average of their rates. Nonpositive blocks, strictly clipped positive blocks, and nonwinning uncut returns all lie strictly below $V$ by the physical replacement and strict domination arguments. Every block of an optimal period must therefore have a winning return duration. The smallest such duration is a lower bound on the whole period and is achieved by its own repeated return. This argument uses the actual reset row; a finite change of starting row affects the payoff by a bounded amount under min-plus nonexpansiveness.

*Uniform asymptotic error and the entire sharp interval.* For $y=(\varepsilon/\alpha)\Lambda^m$, a positive even line satisfies exactly

$$
\frac{R_m(\varepsilon)}{\varepsilon^2}
=\frac{F(y)}{1+\Lambda^{-2m}}.
\tag{22.17}
$$

For nonpositive lines take the positive part on the left. Positivity gives $\Lambda^{-2m}<4\varepsilon^2/\alpha^2$, and $F(y)\le1/\alpha$. Thus the absolute error from $F(y)$ is at most $4\varepsilon^2/\alpha^3$, uniformly in $m$. Taking maxima preserves this bound.

For small enough bonus $n-1\ge1$. Indices $m\le n-2$ have $y<1/\Lambda<1/2$, so their rates are nonpositive. For $m\ge n+1$,

$$
R_m\le\frac{\varepsilon}{Q_{n+1}}
<\frac{\varepsilon}{2Q_n}\le R_n.
\tag{22.18}
$$

Here $Q_{n+1}>2Q_n$, and $x\ge1$ implies the gain of line $n$ is at least $\varepsilon/2$. Thus only $n,n-1$ can win. The corresponding leading multiplicative-grid maximum is also $H(x)$, since $F$ increases up to one and decreases thereafter. This proves the error bound in (22.12), an $O(\varepsilon^2)$ error in normalized value and $O(\varepsilon^4)$ in value.

On $[1,\Lambda]$, $F(x)$ decreases from $1/\alpha$ and $F(x/\Lambda)$ increases wherever positive to $1/\alpha$. Equating the positive branches gives $2x-1=\Lambda(2x-\Lambda)$, hence $x_*=(\Lambda+1)/2$. Their common value and endpoint maximum are

$$
\frac{4\Lambda}{\alpha(\Lambda+1)^2}=\sqrt2,\qquad
\frac1\alpha=2\sqrt2.
\tag{22.19}
$$

Continuity gives the entire image $[\sqrt2,2\sqrt2]$. The uniform error excludes other cluster limits. For any point in the image choose a corresponding $x\in[1,\Lambda]$, choose $x_j\in K\cap[1,\Lambda)$ approaching it, and set $\varepsilon_j=\alpha x_j\Lambda^{-n_j}$ with integers $n_j\to\infty$. These bonuses are field-valued, eventually in the allowed range, and have the prescribed limit. This proves the full cluster set. In contrast, the silver slope in Theorem 21.2 has cluster interval $[4-2\sqrt2,\sqrt2]$ and consecutive winning Pell denominators. Both families use the same physical topology, clipping mechanism and offline minimization. $\square$

### 22.3. Large actual-edge witnesses, reuse and provenance

The [varying-slope proof](../q61-input-slope-20261204/varying/proof.txt), SHA-256 `d0057975643f2fe5804fc3d12f9e9523552b1e6a0d278403c7c7bfc0bf8493f6`, and its separate [independent SSHX audit](../q61-input-slope-20261204/varying/audit.txt) are the supplied ordinary-proof evidence for Theorem 22.1. The [alternating proof](../q61-input-slope-20261204/alternating/proof.txt), SHA-256 `f996a5b683b0411afc2a481c580b90b612b6ce98564218232660616ddb3a153d`, and its [independent SSHX review](../q61-input-slope-20261204/alternating/review.txt) supply the separate evidence for Theorem 22.2. Both verdicts are APPROVE. These are ordinary mathematical reviews; they are not claimed as Pro reviews or Lean/kernel verification.

The varying [original receipt](../q61-input-slope-20261204/varying/original-receipt.json) and [actual compressed witnesses](../q61-input-slope-20261204/varying/compressed-witnesses.json) retain 17 input cases and 19 winning products, including exact ties. They include direct near-rational inputs

$$
\delta_k=\frac{\sqrt2}{2^k},\qquad
\alpha_k=\frac13+\delta_k,\qquad
\varepsilon_k=\frac{\delta_k}{4},\qquad k=32,128,512,1024.
\tag{22.20}
$$

Their continued fractions begin $0/1,1/2,1/3$ and then have digit $a_3=\lfloor1/(9\delta_k)-2/3\rfloor$. The $1/3$ candidate has negative gain, whereas (22.4) supplies a positive winner, so every winner lies beyond that large digit. The input is a direct field perturbation, rather than a materialized long prefix. The largest digit has respectively $29,125,509,1021$ bits. At $k=1024$ the winning duration has **1025 bits** and the actual original-edge period root reaches **1553 nodes**; the retained certificate has **1554 nodes** when its full rational mechanical-word root is included. Its full integer duration, convergent table, root IDs, all concatenation nodes, and exact raw matrix entries are in that JSON. The period is not expanded. The same file retains huge silver and alternating dyadic-bonus examples and a cancelling bonus $(3-2\sqrt2)^{64}$.

More explicitly, let $p,q$ be the stored winner in case `near_rational_growing_digit_1024`; its convergent index is seven and $q=3p-7$. The raw product of its original period is

$$
\begin{pmatrix}G&G\\H&H\end{pmatrix},\qquad
G=-\frac76+\frac{(2q+1)\sqrt2}{2^{1026}}>0,\qquad
H=\frac76-\frac{(2q-1)\sqrt2}{2^{1026}},\qquad V=G/q.
\tag{22.21}
$$

The replay evaluates this product from its actual concatenation nodes, maps $(0,0)$ to $(G,G)$, and checks the two-period product and minimum cycle mean. The compressed certificate retains the integer $q$ itself, rather than only its bit count.

The varying replay checks all 720 short Alice words against 18,648 Bob walks, 2,660 modest duration comparisons, 10,640 integer-basis checks, both strict clipping replacements, 60 physical closed-threshold checks, nine zero-bonus comparisons and 19 serialized grammar readbacks. The maximum explicit duration scan is 1450; large durations use raw compressed products. In each winning period the zero row maps exactly to the equal-coordinate gain, the two-period product doubles that gain, and the period graph's minimum cycle mean agrees. The [review input hashes](../q61-input-slope-20261204/varying/review-inputs.json) preserve the source inventory used by the independent auditor.

The alternating [original receipt](../q61-input-slope-20261204/alternating/original-receipt.json), [real compressed witnesses](../q61-input-slope-20261204/alternating/compressed-witnesses.json), and [author fixture](../q61-input-slope-20261204/alternating/fixture-replay.json) preserve its separate evidence. Its independent replay checks 129 odd-neighbor dominations, 129 even-form/crossover identities, seven exact ties with both sides, 1,720 modest physical durations, all 240 short Alice words against 6,216 Bob walks, five expanded periods totaling 4,059 original edges, six large compressed products through 325-bit durations, and 51 exact uniform-error/two-branch checks. The author fixture performs 4,000 original-row reset checks and verifies both (22.16) and the $1/200$ example. These finite checks corroborate the all-index and all-input proofs; sampling does not establish the theorems.

The source question and offline convention are literature-attested. The varying-slope optimizer, skipped-convergent envelope and its coefficient interval are repo-derived from the supplied proofs and the §21 physical and determinant-one word arguments. The existing silver arithmetic and general unimodular approximation infrastructure remain reusable; the three-state running-distance clock objective is different from the physical reward per original edge here. Section 5 already gives an algorithm for a narrow single-Alice-vertex class containing this example; the contribution here is the joint-input bit bound, robust all-convergent selection, physical compressed certificate and explicit alternate envelope. No new literature-priority claim or resolution of arbitrary original Q6.1 is made.

### 22.4. Exact reusable reader commands and evidence boundary

The [reader program](../q61-input-slope-20261204/q61.py) provides arbitrary promised inputs, closed comparisons, actual witness generation and stored-certificate verification. A field pair denotes its rational coefficient and its $\sqrt2$ coefficient. Python 3.12 or newer and the standard library suffice. From the source-theories repository root, run:

```sh
python3 -B docs/develop/q61-input-slope-20261204/q61.py solve --alpha 0 1/4 --epsilon 1/164 0 --theta 29/164 -1/8
python3 -B docs/develop/q61-input-slope-20261204/q61.py solve --alpha 0 1/4 --epsilon 1/200 0 --witness /tmp/q61-user-witness.json
python3 -B docs/develop/q61-input-slope-20261204/q61.py verify /tmp/q61-user-witness.json
python3 -B docs/develop/q61-input-slope-20261204/q61.py verify
python3 -B docs/develop/q61-input-slope-20261204/q61.py replay
```

The first command returns both winning durations and a true closed comparison at exact equality. The default verifier reads the retained 17-case varying witness file, recomputes every convergent table and evaluates the original min-plus leaves; it does not trust stored rates or node lengths. The replay command reproduces both supplied independent programs and the author's alternating fixture, verifies byte-identical regenerated witnesses and fixture, and compares all mathematical receipt sections. It uses a temporary directory and removes the generated duplicates on exit. A user-requested witness output is a reusable artifact; remove the `/tmp` example when finished.

The [varying replay source](../q61-input-slope-20261204/varying/replay.py), [alternating independent replay source](../q61-input-slope-20261204/alternating/replay.py), and [alternating author source](../q61-input-slope-20261204/alternating/author-replay.py) retain the mathematical implementations and checks. The [provenance manifest](../q61-input-slope-20261204/provenance.json) records original hashes, exact path/provenance-only adaptation diffs and final reader hashes. The two field implementations reused by the alternating programs are the existing §21 `pell-replay.py` and `cutoff-replay.py`, checked against their hashes at `e313dc09898a130aa37d3db74f011945fbdade93`; they are referenced rather than copied again. No historical local research path is needed to run the companions. Original audit receipts retain their historical paths as provenance, not executable dependencies.

The separate [publication replay receipt](../q61-input-slope-20261204/publication-check.json) records fresh reproduction of those finite checks and cleanup of generated duplicates. This reproduction adds no independent-review identity to the two supplied reviews. The section and companions assert no Lean/kernel verification, freezing, or general primitive-pair theorem. The queue and local staging records are not mathematical premises; later ingestion and repository checks belong to the publication step.

## 追加锚（本行以下为增补区）
