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
