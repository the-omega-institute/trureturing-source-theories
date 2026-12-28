# Overlapping parity reliability spectra and graph partition functions

> **Permanent source contract.** The atomizer is `generic-v1`. Once published, this volume is append-only: preserve the existing text and claim identities, and place additions or corrections in numbered sections after the append anchor. This volume is mathematical reference material, not a replacement for formal declarations or their frozen ledger.

## 1. Scope, provenance and exact observation

This extends [Synchronous overlapping parity erasure](SYNCHRONOUS_OVERLAPPING_PARITY_ERASURE.md), in particular its arbitrary-overlap identifiability criterion and non-erasure counterexamples. That earlier volume establishes whether the two parity laws differ, but does not give their general quantitative likelihood spectrum. Here the quantitative problem is reduced to binary affine rank and a finite inclusion-exclusion, with an explicit characterization of when the general overlap experiment is an erasure. A graph family then realizes the independence polynomial exactly in the observation's failure probability, establishing a counting-hard subclass despite a simple qualitative identifiability criterion.

The results below were derived by the Institute's AI-assisted mathematical research seat, with a separate same-family research seat independently checking the syndrome formulas, the structural erasure criterion, the graph reduction and exact finite examples. The bibliography distinguishes classical binary-channel decomposition and graph counting theorems from the new concrete observation formulas. No worldwide priority, model-diversity consensus or Lean verification is claimed for the present volume.

**Definition 1.1 (uniform parity panels and literal flat readout).** Let $I=[b]$, $b\ge1$, be the active binary block index set, and let $L=\{0,\ldots,N-1\}$, $N\ge1$, be the raw-row index set. Each word $x_r\in\mathbf F_2^I$ has hidden parity $e\in\mathbf F_2$:

$$
\sum_{i\in I}x_{r,i}=e.
$$

Conditional on $e$, the rows are independent uniform words on this parity half, of size $M=2^{b-1}$. The finite menu $J$ has, for each channel $j$, a nonempty raw-row set $R_j\subseteq L$ and a touched block set $S_j\subseteq I$. Its output is the common label on $S_j$ if all its rows agree there, and empty otherwise. The experiment records the complete linked tuple of channel outputs. Multiple selected physical coordinates in one active block determine the same bit; the two possible block configurations differ at each active coordinate. Fixed-only or empty touched faces and repeated channels are allowed.

The earlier protected [ParityBlockObservation](https://github.com/the-omega-institute/trureturing/blob/5e2d06133bfc4b6d1fb837360f8a722bd989a11b/D5/S3/Combinatorics/Probability/ParityBlockObservation.lean) gives the normalized binary parity laws and separate observation ambiguity. [FacetMarginal](https://github.com/the-omega-institute/trureturing/blob/5e2d06133bfc4b6d1fb837360f8a722bd989a11b/D5/S3/Combinatorics/Probability/FacetMarginal.lean) uses flat singleton labels and [ControlledMeetObservation](https://github.com/the-omega-institute/trureturing/blob/5e2d06133bfc4b6d1fb837360f8a722bd989a11b/D5/S3/Combinatorics/Probability/ControlledMeetObservation.lean) encodes a finite meet element by its principal ideal. The singleton/empty label notation here is an exact lossless decoding of that representation: the agreement ideal contains the empty set and the common singleton, while the disagreement ideal contains only the empty set. The proposed [SynchronousParityErasure](https://github.com/the-omega-institute/trureturing/blob/e32ffdbc78dae60b99fc7d2598753dee56ce78b2/D5/S3/Combinatorics/Probability/SynchronousParityErasure.lean) in [PR #47635](https://github.com/the-omega-institute/trureturing/pull/47635) defines the literal joint finite readout with product raw weights, and gives the earlier qualitative overlap criterion and synchronous TV. Its cited revision was a proposal at the time of this writing; coverage belongs to the main repository's frozen ledger. The following mathematics does not reassert that earlier qualitative result as a new theorem.

## 2. An exact syndrome quotient of the experiment

**Definition 2.1 (anchor-relative differences and syndromes).** Define $d_r=x_r+x_0$ over $\mathbf F_2$. Thus $d_0=0$ and each $d_r$ has even parity. Write $V$ for the space of these difference arrays, of dimension $(b-1)(N-1)$ and cardinal

$$
H=M^{N-1}.
$$

Let $P(d)\subseteq J$ be the set of channels on which the differences are constant across the selected rows on every touched bit. Put $U(P)=\bigcup_{j\in P}S_j$. Fix a representative row $r_j\in R_j$ for every channel; fix an ordering of the channels and, for each $i\in U(P)$, choose the first $j_i\in P$ touching $i$. On feasible difference arrays define the relative-label syndrome

$$
\delta_{j,i}(d)=d_{r_j,i}+d_{r_{j_i},i}
\qquad (j\in P,\ i\in S_j),\qquad
s(d)=(P(d),\delta(d)).
$$

Let $N_s$ count the arrays in $V$ with syndrome $s$. In a full-cover syndrome, where $U(P)=I$, additionally define the parity offset

$$
\beta(d)=\sum_{i\in I}d_{r_{j_i},i},\qquad
N_s^a=\#\{d\in V:s(d)=s,\ \beta(d)=a\}\quad(a\in\mathbf F_2).
$$

Thus $N_s=N_s^0+N_s^1$ in the full-cover case. Only positive-size syndrome classes are used.

**Theorem 2.2 (exact binary reliability spectrum).** The complete experiment is Blackwell equivalent to drawing $s$ with probability $N_s/H$, independently of the hidden parity, and then reporting:

- just $s$, with no further parity information, if $U(P)\ne I$;
- $s$ and a bit $a=e+\beta$, where $\Pr(\beta=t\mid s)=N_s^t/N_s$, if $U(P)=I$.

Complementing the reported bit in a full-cover syndrome when $N_s^1>N_s^0$ gives a binary symmetric channel, with the observed state $s$ and crossover probability $\min(N_s^0,N_s^1)/N_s$.

Its exact total variation and the common exclusive-output mass under each input parity are respectively

$$
\begin{aligned}
\mathrm{TV}&=\frac1H\sum_{s:U(P)=I}|N_s^0-N_s^1|,\\
E&=\frac1H\sum_{s:U(P)=I,\ N_s^0N_s^1=0}N_s.
\end{aligned}
$$

The experiment is Blackwell equivalent to an erasure channel if and only if every full-cover positive-size syndrome is either pure, with one count zero, or balanced, with equal counts. In that case the reveal probability is $\mathrm{TV}=E$.

**Proof.** The map from a raw panel to $(x_0,d)$ is a bijection between its $M^N$ possible panels and the product of the parity-$e$ half with $V$. Thus $x_0$ is uniform on its parity half and independent of $d$, and $d$ is uniform on $V$ under either input. The observed nonempty channel set is exactly $P(d)$ because translating all raw words by $x_0$ preserves every projected equality.

For each $j\in P$ write its observed label bit as $\ell_{j,i}=x_{0,i}+d_{r_j,i}$, and let $z_i=\ell_{j_i,i}$. Then

$$
\ell_{j,i}=z_i+\delta_{j,i}.
$$

Thus the full output tuple and $(s,z)$ determine one another on attainable tokens. When $U(P)$ is proper, the projection of a uniform parity word to $U(P)$ is uniform independently of its parity. Conditional on $d$, the translation by representative differences does not change this uniform projection law. Consequently $z$ is uniform on $\mathbf F_2^{U(P)}$ conditional on $s$, independently of $e$.

When $U(P)=I$, conditional on $d$ the reference label vector $z$ is uniform on the parity half $a=e+\beta(d)$. Conditional on $s$, each individual $z$ of parity $a$ therefore has probability $N_s^{e+a}/(M N_s)$. In particular one may reduce to $(s,a)$ with the stated distribution. Conversely, given the reduced token, draw $z$ uniformly over all reference vectors in the incomplete case, or over the specified parity half in the full-cover case; reconstruct every nonempty label by the displayed identity and insert empties elsewhere. This defines a reverse stochastic kernel independent of $e$, proving Blackwell equivalence. Choices conditional on a zero-probability state may be set arbitrarily.

Incomplete syndromes contribute neither total variation nor exclusive mass. For a full syndrome there are $M$ reference vectors of each parity. Summing the absolute differences of their two unconditional output probabilities gives $2|N_s^0-N_s^1|/H$ before the factor one half in TV. The syndrome contributes exclusive mass $N_s/H$ under each input exactly when one of its two counts is zero. This proves the formulas.

If every full syndrome is pure or balanced, reveal the hidden parity on pure states and erase otherwise. The erased conditional output distribution is independent of the hidden parity, so the reverse kernel exists. Conversely, Blackwell equivalence preserves total variation by data processing in both directions. A zero-error reveal can use only tokens exclusive to that input. Hence an equivalent erasure channel with reveal probability TV requires $E\ge\mathrm{TV}$. The formulas show strict inequality $\mathrm{TV}>E$ precisely if an imbalanced common-support full syndrome exists. This proves the claimed iff. $\square$

**Corollary 2.3 (exact minimax risk under independent repetitions).** The single-experiment optimal worst-case parity error is $(1-\mathrm{TV})/2$. For any finite number of independent repetitions or independent menus, let $W_{t,e}(y)$ denote the conditional reduced output probabilities described in Theorem 2.2 for repetition $t$. The optimal worst-case error is exactly

$$
\frac12\sum_{(y_t)_t}
\min\left\{\prod_t W_{t,0}(y_t),\ \prod_t W_{t,1}(y_t)\right\}.
$$

**Proof.** Uniform-prior Bayes risk is a lower bound for worst-case risk, and the displayed expression is that Bayes risk by pointwise likelihood comparison. In each reduced experiment the input swap corresponds to leaving $s$ fixed and complementing the full-cover reported bit, with incomplete states fixed. The product likewise has an involution exchanging the two conditional laws. A likelihood-ratio decision with a fair randomized tie is equivariant under this input swap and has equal error under both inputs. Hence its worst-case risk equals its Bayes risk. The one-shot formula follows from the usual pointwise identity $\min(a,b)=(a+b-|a-b|)/2$. $\square$

The general decomposition of binary-input symmetric channels into binary symmetric subchannels is classical; see Goela and Raginsky [1]. The contribution here is not the abstract existence of such a decomposition but the explicit combinatorial reliability counts for the literal overlap experiment, along with the reversible reduction and exact erasure condition.

## 3. Binary rank evaluation of the likelihood counts

**Theorem 3.1 (exact affine-rank and inclusion-exclusion formula).** Fix a candidate syndrome $s=(P,\delta)$. Use the $(N-1)b$ binary variables $d_{r,i}$ for $r\ne0$, holding the anchor row zero. Impose the equations

$$
\begin{aligned}
\sum_i d_{r,i}&=0 &&(r\ne0),\\
d_{r,i}+d_{r_j,i}&=0 &&(j\in P,\ r\in R_j,\ i\in S_j),\\
d_{r_j,i}+d_{r_{j_i},i}&=\delta_{j,i} &&(j\in P,\ i\in S_j).
\end{aligned}
$$

In the full-cover case, to count $N_s^a$, additionally impose $\sum_i d_{r_{j_i},i}=a$. Let $F=J\setminus P$. For $T\subseteq F$ add the unanimity equations for every channel $j\in T$ to the preceding affine system. Let $r_T$ be the coefficient rank over $\mathbf F_2$ and $\epsilon_T$ the consistency indicator, equal to one if and only if the augmented matrix has the same rank. Then in the incomplete case

$$
N_s=\sum_{T\subseteq F}(-1)^{|T|}\epsilon_T\,2^{(N-1)b-r_T};
$$

in the full-cover case the same formula, with the added parity-offset equation, gives $N_s^a$.

**Proof.** Apart from the requirement that every channel in $F$ be nonunanimous, the stated affine equations are exactly the conditions for the syndrome (and offset, when used). A channel is unanimous precisely when all its corresponding difference equations hold. Inclusion-exclusion over the forbidden unanimity events in $F$ therefore gives the desired cardinality. Every term counts solutions to an affine binary system: zero if inconsistent, otherwise the size $2^{(N-1)b-r_T}$ of an affine translate of its kernel. Empty touched faces have vacuous unanimity equations, so any infeasible attempt to declare one empty cancels in the inclusion-exclusion. Repeated channels are handled by the same argument. No independence of the forbidden events is assumed. $\square$

This is an exact finite integer rank calculation, with potentially exponential dependence on the number of empty channels and syndromes; no polynomial-time claim for general overlap is made.

**Proposition 3.2 (agreement-event graph rank).** For a subfamily $C\subseteq J$, let $E_C$ be the event that all channels in $C$ are nonempty. For each bit $i$ form a graph on the raw rows, putting an edge between $r_j$ and each $r\in R_j$ whenever $j\in C$ touches $i$. Denote its number of connected components, including isolated rows, by $k_i(C)$. The component containing row zero is fixed to bit zero. Let

$$
f(C)=\sum_i(k_i(C)-1).
$$

Give one variable to each other component of every bit. Form the binary matrix $A_C$ with rows the nonanchor raw rows and columns these components, with entry one when its component contains that row. Then

$$
\Pr(E_C)=\frac{2^{f(C)-\operatorname{rank}_{\mathbf F_2}A_C}}{H}.
$$

**Proof.** The unanimity constraints for one bit require exactly constancy on its graph components. After fixing the anchor components, the remaining component variables are free except for one parity equation per nonanchor row. These equations are exactly $A_Cv=0$. Their solution space has dimension $f(C)-\operatorname{rank} A_C$ by rank-nullity. Each solution corresponds uniquely to one permissible difference array, uniform over $V$ under either input law. $\square$

## 4. Structural erasure with partial sharing

**Theorem 4.1 (common-row covering condition).** Suppose each inclusion-minimal covering subfamily $C\subseteq J$ with $\bigcup_{j\in C}S_j=I$ has $\bigcap_{j\in C}R_j\ne\varnothing$. If no covering subfamily exists, the condition is vacuous. Then the partial-overlap experiment is an erasure channel, with reveal event exactly that the nonempty faces together cover $I$. If $\mathcal C$ denotes the family of inclusion-minimal covers, its exact TV is

$$
p=\sum_{\varnothing\ne T\subseteq\mathcal C}
(-1)^{|T|+1}
\frac{2^{f(\bigcup_{C\in T}C)-\operatorname{rank} A_{\bigcup_{C\in T}C}}}{H}.
$$

The sum is zero when $\mathcal C$ is empty.

**Proof.** If the nonempty faces cover every bit, choose an inclusion-minimal covering subfamily among them. By hypothesis these channels have a common raw row. Their nonempty labels recover every bit of that same row, hence reveal its parity with certainty. In the language of Theorem 2.2, every full-cover syndrome is pure. When the nonempty faces do not cover, that theorem gives full parity independence. Thus the experiment is precisely erasure. Its reveal event is $\bigcup_{C\in\mathcal C}E_C$. Apply inclusion-exclusion to this union and use Proposition 3.2 to evaluate each intersection of agreement events. $\square$

The condition is sufficient, not claimed necessary. More generally, decompose the raw-row and channel incidence graph into connected components (a channel joins each raw row it uses). Distinct components use independent raw draws conditional on the hidden parity. If each component separately meets Theorem 4.1's condition for its full bit set $I$, each is an erasure, even when some component never covers all bits. Their product is erasure with probability $1-\prod_g(1-p_g)$ by the independent-group result in the earlier volume. Unused rows contribute no information.

**Example 4.2 (diagnosis without a constant panel).** With $b=3$, use three rows and two channels. One observes bit zero on rows $\{0,1\}$, the other bits one and two on rows $\{1,2\}$. The channels share row one but have different row sets. The minimal cover has nonempty intersection. Given row one, the two unanimity conditions are independent and have probabilities $1/2$ and $1/4$ respectively, because every proper projection of a parity word is uniform. The exact reveal probability is $1/8$, not all-panel collision probability; the first condition fixes only one bit of row zero.

## 5. Independence polynomials and exact counting hardness

**Theorem 5.1 (graph realization and counting barrier).** For every finite simple undirected graph $G=(V_G,E_G)$, there is a literal overlap experiment with exactly two binary blocks, every face a singleton, and each channel using at most three raw rows, which is Blackwell equivalent to erasure with

$$
\mathrm{TV}=1-\frac{I_G(1)}{2^{|V_G|}},\qquad
I_G(\lambda)=\sum_{S\subseteq V_G:\ S\ {\rm independent}}\lambda^{|S|}.
$$

Consequently exact rational total-variation evaluation for arbitrary overlap is counting-hard ($\#P$-hard under polynomial-time counting reductions), even on this erasure subclass.

**Proof.** Use one anchor row zero and one raw row for each vertex, all independent uniform parity-$e$ words. Such a word is $(u,u+e)$ where $u$ is fair. One channel observes bit zero on the anchor alone. For each edge $uv\in E_G$, a channel observes bit one on the three rows consisting of the anchor and rows $u,v$. All minimal covers share the anchor.

Let $S$ be the set of vertices for which the first bit of the vertex row agrees with the corresponding anchor bit. Conditional on the anchor first bit, these selections are independent fair bits; their joint law is uniform and independent of both the anchor first bit and $e$. An edge channel returns a nonempty label exactly when both endpoints lie in $S$. Its returned bit is then the anchor second bit, so together with the anchor first bit it reveals $e$. Otherwise it returns empty. If every edge channel is empty, the complete token consists of those empties and a uniform anchor first bit, independent of $e$. Thus the no-reveal event is precisely that $S$ is an independent set, giving the formula. Isolated vertices and graphs with no edges are included.

The graph-to-menu construction uses one channel per edge plus the anchor channel, with polynomial input size. From the exact rational TV one recovers the integer $I_G(1)=2^{|V_G|}(1-\mathrm{TV})$. Counting independent sets is a classical $\#P$-complete counting problem: Valiant's monotone two-CNF counting theorem [2], applied to the clauses $a_u\lor a_v$ for all edges $uv$, counts vertex covers, whose complements are independent sets. Provan and Ball [3] additionally establish counting hardness for bipartite vertex covers. This proves the exact counting reduction. It does not assert $\#P$ membership of arbitrary TV evaluation, hardness of approximating TV, or a complexity-class separation. The earlier covered-row iff remains simple: in this graph construction, any edge gives a covered raw row. $\square$

Thus complete readout identifiability and exact risk estimation are genuinely different problems even with only two hidden factors and a horizon bound of three per readout. The graph structure controls the quantitative failure probability while the existential criterion merely tests whether an edge exists.

**Corollary 5.2 (weighted graph partition function and Fibonacci/Lucas specialization).** Replace each vertex row by a bundle of $t_v\ge1$ fresh raw rows and replace an edge channel by the bit-one observation on the anchor and all rows associated with its two endpoints. Then

$$
\begin{aligned}
1-\mathrm{TV}
&=\prod_{v\in V_G}(1-p_v)
  \sum_{S\ {\rm independent}}\prod_{v\in S}\frac{p_v}{1-p_v},
& p_v&=2^{-t_v}.
\end{aligned}
$$

In particular the exact multivariate hard-core partition function is observed at activities $1/(2^{t_v}-1)$ after multiplying by the known independent baseline. With $t_v=1$, paths on $n$ vertices and cycles on $n\ge3$ vertices respectively give

$$
\mathrm{TV}(P_n)=1-\frac{F_{n+2}}{2^n},\qquad
\mathrm{TV}(C_n)=1-\frac{F_{n+1}+F_{n-1}}{2^n}
              =1-\frac{L_n}{2^n},
$$

where $F_0=0,F_1=1$ are Fibonacci numbers and $L_n$ is the Lucas number.

**Proof.** A vertex is selected when all of its bundle rows agree with the anchor first bit. These events are independent Bernoulli with probabilities $p_v$; the edge unanimity and reveal proof of Theorem 5.1 is unchanged. Summing the selected-set probabilities over independent sets proves the weighted formula. The independent-set count for a path satisfies the recurrence obtained by either omitting or including its last vertex (in the latter case its neighbour must be omitted), with initial values one and two for zero and one vertices. This is $F_{n+2}$. For a cycle, omitting one fixed vertex leaves a path on $n-1$ vertices and including it leaves a path on $n-3$ vertices, giving $F_{n+1}+F_{n-1}$. These are the standard graph polynomial recurrences expressed in the exact observation family. $\square$

## 6. Literature, relation to the library and verification boundary

| Input | Precise use |
| --- | --- |
| [1] N. Goela and M. Raginsky, *Channel Polarization Through the Lens of Blackwell Measures*, IEEE Transactions on Information Theory 66(10), 2020. [arXiv:1809.05073](https://arxiv.org/abs/1809.05073). | Literature-attested: decomposition of symmetric binary-input channels into symmetric binary subchannels and Blackwell measures. Not cited as a derivation of these overlap syndrome counts. |
| [2] L. G. Valiant, *The Complexity of Enumeration and Reliability Problems*, SIAM Journal on Computing 8(3), 1979, 410–421. [DOI](https://doi.org/10.1137/0208032). | Literature-attested monotone 2-CNF counting hardness. The independent-set reduction uses complement of a vertex cover; the new contribution is the explicit observation realization. |
| [3] J. S. Provan and M. O. Ball, *The Complexity of Counting Cuts and of Computing the Probability that a Graph is Connected*, SIAM Journal on Computing 12(4), 1983. [DOI](https://doi.org/10.1137/0212053). | Literature-attested counting hardness of bipartite vertex covers, hence exact independent sets by complement. |
| [Synchronous overlapping parity erasure](SYNCHRONOUS_OVERLAPPING_PARITY_ERASURE.md) | Earlier actual flat joint readout, synchronous erasure and qualitative arbitrary-overlap iff, with explicit non-erasure examples. No general quantitative spectrum was asserted there. |
| Sections 2–5 here | Repo-derived exact reliability spectrum, affine rank and graph component count, sufficient partial-sharing erasure criterion, graph counting reduction and partition-function connection. No claim of exhaustive literature novelty. |

The proof is corroborated by independent finite integer controls, not established merely by them. The author replay checked 5,143 overlap menus and 327,544 literal raw tuples, with 33,900 difference arrays, 13,143 syndrome classes, 24,170 individual affine-rank/inclusion-exclusion counts, and 148,396 literal token equalities. Of these, 3,083 menus satisfied the structural erasure condition; 3,082 minimal-cover inclusion-exclusion computations were checked directly. A further 1,214 graph panels (177,604 raw tuples), including all 1,100 simple graphs on up to five vertices, 87 genuinely weighted vertex-bundle panels and path/cycle formulas, passed. A separate reviewer independently checked 1,920 arbitrary syndrome menus, 1,212,960 raw tuples and 4,675 syndrome classes, including 1,873 structural qualifying menus; their independent graph control exhausted all 1,100 graphs on up to five vertices and 135,468 raw tuples. The universal assertions rest on the explicit bijections, linear equations, and finite inclusion-exclusion arguments.

The present volume is ordinary mathematical proof. Native formalization of the new reliability spectrum, general quantitative overlap and graph reduction is not claimed. Its conclusions are confined to uniform parity laws and the actual linked flat-block observation model; they do not extend by assumption to arbitrary nonlinear feature maps, unknown parity mixtures, adaptive channels or generic observation architectures, and do not settle P versus NP.

## 追加锚（本行以下为增补区）


## 7. Pairwise affine erasure and an exact arity-two/arity-three counting boundary

We now settle an unresolved arity restriction of Sections 2–5: the general
overlap experiment need not be erasure, and arity three already realizes
counting-hard graph partition functions. Can two-row readouts alone exhibit
the same obstacles? The answer depends on the touched face, and for two
binary blocks there is a complete exact polynomial-time result. This section
uses the same literal panel law and token as Definition 1.1, not an
aggregation that drops the empty-output indicators. The earlier protected
`SynchronousParityErasure` module (blob
`7e63a8787d84d47e399570a41f63a124fe14e8fb`, main PR 47635)
supplies that linked finite law and the qualitative covered-row criterion.
No hardware sampler or new physical law is presumed.

**Theorem 7.1 (affine erasure for pairwise singleton readouts).**
Fix any positive number of binary blocks $b$ and raw rows $N$. Every
channel has one or two distinct raw rows and touches at most one block.
The complete experiment is Blackwell equivalent to a binary erasure channel.
For every attainable token, there is an explicit binary linear rank test
deciding whether it reveals parity with certainty; if it does not, its
two input-conditioned probabilities are exactly equal.

**Proof.** Discard the constant empty-face channels, whose outputs are
deterministic and convey no information. Write $x_{r,i}$ for each raw bit
and retain the unknown hidden parity $e$ in the equations
$\sum_i x_{r,i}=e$ for every row $r$ over $\mathbf F_2$.
A singleton-row observation on bit $i$ always returns a bit $a$, pinning
$x_{r,i}=a$. A two-row singleton-bit channel that returns $a$ pins both
$x_{r,i}=x_{s,i}=a$; one that is empty imposes exactly
$x_{r,i}+x_{s,i}=1$. Thus the full fibre of a feasible output token, with
$e$ included as a coordinate, is a nonempty affine binary solution space.
Every raw array of a given input parity has the same probability
$2^{-(b-1)N}$. If the fibre admits both parities then its slices have equal
cardinality, by translation by any kernel vector with parity coordinate one.
If it admits only one parity then its token is exclusive to that input.

More explicitly, for each bit $i$ form the graph on all raw rows with an
edge for each two-row channel touching that bit. Singleton-row channels
may be recorded as loops that pin their vertices. Keep isolated vertices.
A homogeneous variation preserving the token is constant on each connected
component of this graph: the two-row failure and success equations both
force equality of the variations. Mark a component pinned if any token
on that bit in it is nonempty (including a singleton-row pin); its
constant variation is zero. Every other component contributes one binary
free variation. Let $A$ be the matrix whose columns are the indicator
vectors, on the $N$ raw rows, of all unpinned bit-components (one column per
bit and component, with repetitions allowed). The condition for toggling
the common parity is precisely
$$ A v=\boldsymbol 1_N\quad\text{over }\mathbf F_2. $$
Consequently the token is nondiagnostic exactly when
$\boldsymbol 1_N\in\operatorname{im} A$, or equivalently when
$\operatorname{rank}[A\mid\boldsymbol 1_N]=\operatorname{rank}A$.
This criterion depends only on the success/failure pattern and the menu,
not on the actual successful bit values, among attainable tokens. A
successful rank witness gives the explicit all-row parity-toggle involution.
For an exclusive token, ordinary linear elimination in the original affine
system recovers its parity.

For all exclusive tokens either input can infer its own parity with zero
error. On the common-support tokens the pointwise probabilities coincide.
Their total mass is therefore the same under both input parities. Return
the parity on exclusive tokens and erasure on the rest; the reverse
kernel samples the matching conditional exclusive-token distribution on
reveal, and the common conditional distribution on erase. Unused
zero-probability conditionals may be set arbitrarily. This proves Blackwell
equivalence and establishes that the reveal probability equals TV.
The rank test is polynomial-time for an individual token; this theorem
does not assert polynomial-time exact summation over all token patterns
when $b$ varies. $\square$

**Dual witness.** If the token is exclusive, elementary row/column duality over $\\mathbf F_2$ gives a row vector $w$ with $A^T w=0$ and $w^T\\boldsymbol 1_N=1$. Equivalently there is an odd-cardinality subset of raw rows that meets every unpinned bit-component in an even number of rows. Conversely such a witness proves exclusivity by dual incompatibility. The witness is extractable by binary elimination and does not depend on successful label values. This identifies a combinatorial certificate, not merely a numerical rank decision.

The linear-algebra criterion is a strict generalization of a common
diagnostic row. Pairwise disagreement is itself an exact relative bit
measurement. It can transport known phases along a connected raw-row
component, so an observation need not recover a row solely from that
row's nonempty direct labels. The following result evaluates the
entire two-bit law without enumerating output patterns.

**Theorem 7.2 (two-bit colored-graph formula, allowing arbitrary faces).**
Set $b=2$. Allow empty, singleton or full touched faces; every sample
uses one or two distinct rows. Write the raw word of row $r$ as
$(u_r,u_r+e)$ with $u_r$ independently uniform in $\mathbf F_2$.
Discard empty-face channels. For each bit color $c\in\{0,1\}$, form an
undirected graph $G_c$ on the $N$ rows, with an edge for each pair channel
touching $c$ and a loop for each single-row channel touching $c$. A full
face contributes the same edge or loop to both colors. Repeated edges
do not change the constraint; all isolated vertices are included.
Let $G=G_0\cup G_1$ and let $K$ range over its connected components.
For a graph $H$ on exactly the vertices of $K$, define
$$
C(H)=\#\{u\in\mathbf F_2^{K}:u_r+u_s=1\text{ for every edge }rs\in H\}.
$$
A loop makes this count zero. Otherwise, if $H$ is nonbipartite it is zero,
and if $H$ is bipartite it is $2^{k(H)}$, with $k(H)$ the number of
connected components including isolated vertices. Then the exact failure
probability of the entire literal experiment is
$$
1-\mathrm{TV}=
2^{-N}\prod_{K}
\big[C(G_0[K])+C(G_1[K])-C((G_0\cup G_1)[K])\big].
$$
Moreover, the experiment is Blackwell equivalent to erasure and the
exact rational TV is computable in polynomial time in the explicit
menu size. No sampling, enumeration of all readout tokens, or approximation
is required.

**Proof.** A full face on one row always gives both labels. For two rows,
equality of their first bits is equivalent to equality of their second
bits since their parity is common. Thus a full-face output is losslessly
equivalent to the two simultaneous singleton tokens; on disagreement both
are empty. After this exact expansion all observations have singleton
faces and Theorem 7.1 applies.

Within a component $K$ of $G$, every pair channel supplies the relative
first-bit difference between its endpoints: zero if nonempty, one if
empty, regardless of its color. A path determines the relative bit of
each row from a chosen component anchor. The relative bits are coherent
on every attainable token. A nonempty color-zero channel fixes the
first-bit phase of the component, while a nonempty color-one channel
fixes that phase plus $e$. If both kinds occur anywhere in the same
component, combining them through these path differences yields $e$
exactly. The two channels need not have a common row. If only color zero
occurs, hold the component phase fixed when toggling $e$; if only color
one occurs, flip every first bit of the component; if neither occurs,
choose either of these common phase transforms. All relative differences
are preserved and all nonempty labels remain unchanged. Therefore a
component reveals parity iff it has at least one nonempty channel of
each color, and the full experiment reveals iff at least one component
does.

For fixed $K$, failure means no nonempty color-zero channel **or** no
nonempty color-one channel. In terms of fair independent first bits,
no nonempty color-$c$ channel means precisely every edge of $G_c[K]$
has unequal endpoints. A singleton loop never fails, as the unsatisfiable
constraint $u_r+u_r=1$ correctly encodes. The intersection of the two
failure events requires the union graph's constraints. Inclusion-exclusion
gives the stated factor after dividing by $2^{|K|}$. Components use
disjoint iid raw rows conditional on parity, and these failure events
depend only on the first bits, whose law is independent of parity.
Their probabilities multiply. Finally, a proper binary coloring is
possible iff the graph is bipartite without loops, and such a coloring
has exactly two choices per connected component, by fixing one root
color and propagating along edges. This proves the counting formula.

All graph construction, connected-component labeling, bipartiteness
and loop tests require only linear graph traversal in the explicit
representation. The resulting powers of two, sums and products have
$O(N)$-bit integer representations, yielding deterministic polynomial-time
exact rational computation. $\square$

**Example 7.3 (revealing via a failed edge).** Use four raw rows in a
path and singleton faces with a color-zero successful edge $01$,
a color-zero **failed** edge $12$, and a color-one successful edge
$23$. The two successful channels do not meet at a row. Nevertheless
the first label $a$ satisfies $u_0=u_1=a$, the failed middle edge gives
$u_2=a+1$, and the last second-bit label is $d=u_2+e$. Hence
$e=a+1+d$ exactly. In this menu the color-zero graph is a path on
three vertices plus isolate and the color-one graph one edge plus
two isolates; the union is a path on four vertices. The failure
numerator is $4+8-2=10$, so TV equals $6/16=3/8$.

In fact a failed path alone can transport between two separately pinned rows without any directly diagnostic row: use three raw rows, singleton color-zero pin on row 0, singleton color-one pin on row 1, and color-zero pair channels $02$ and $12$. Token $(0,1,\\varnothing,\\varnothing)$ forces the first bits of rows 0 and 1 equal to zero, so it occurs only for odd parity. No row has nonempty labels of both colors in this token. The union graph is connected and its singleton pins always succeed, so the complete experiment has TV one.

**Corollary 7.4 (sharp raw-arity boundary in the two-bit model).**
Every two-bit literal fixed-menu experiment of maximum raw-panel arity
two, with arbitrary touched faces, is an erasure and its exact TV lies
in deterministic polynomial time. In contrast Section 5 constructs
maximum arity three, singleton-face erasure experiments whose exact TV
is #P-hard under polynomial-time counting reductions. Thus even within
the erasure family, increasing the maximum raw-panel arity by one
crosses from an explicit graph-coloring formula to exact counting
hardness. This is a complexity classification of the concrete finite
observation model, not a separation of complexity classes. In higher
bit dimension, singleton touched faces remain essential to the affine
proof: Section 4 of the earlier
[Synchronous overlapping parity erasure](SYNCHRONOUS_OVERLAPPING_PARITY_ERASURE.md)
already gives a three-bit, two-row counterexample with a multibit
failed face. That failure is a disjunction of nonzero differences,
not a single binary affine equation, and its shared-support fibre
counts are unequal.

**Proposition 7.5 (component-level finite rank formula).** For arbitrary
$b$ under Theorem 7.1, index the tagged bit-components of the fixed menu by
a set $\mathcal D$; its column for component $D$ is the indicator $1_D$.
For a raw panel let $U\subseteq\mathcal D$ be the set of unpinned components.
For any $T\subseteq\mathcal D$ define $H(T)$ as the number of parity-zero
raw panels satisfying every failure equation of every component in $T$:
each selected pair channel contributes $x_{r,i}+x_{s,i}=1$, and a selected
singleton-row channel makes the system inconsistent. Include all row
parity-zero equations. If consistent this affine system has
$H(T)=2^{bN-r_T}$, where $r_T$ is its coefficient rank; otherwise $H(T)=0$.
Then
$
\mathrm{TV}=2^{-(b-1)N}
\sum_{U_0:,\boldsymbol 1_N\notin\operatorname{span}\{1_D:D\in U_0\}}
\sum_{T\supseteq U_0}(-1)^{|T\setminus U_0|}H(T).
$

Proof. The event that $U$ contains $T$ means exactly that all channels
in those components fail. Its probability is the stated count divided by
the total number of parity-zero panels. It is also the same under odd
input, because globally flipping one bit in every row leaves all
agreement and failure indicators invariant. Möbius inversion on subsets
gives the exact mass of $U=U_0$. The component-span criterion of Theorem 7.1
reveals precisely on the displayed outer summands. This is a specialization
of the general rank/inclusion-exclusion approach of Section 3 to the
component partition, avoiding all reference-label syndromes; it does not
claim polynomial-time summation for arbitrary $b$. $\square$

**Verification boundary.** The analytic proof is independent of finite
tests. The coordinator's exact integer control exhausted 4,164
colored singleton-edge menus on up to three rows, then checked 1,120
mixed-face two-bit panels up to seven rows (including isolates, loops,
duplicate channels and empty faces), and 1,100 further singleton-face
panels with one to five bits and up to four rows against the affine
rank criterion. Across all 6,384 panels it enumerated 8,392,724
parity-conditioned raw arrays, 236,889 attainable token comparisons
and 148,527 token-wise rank tests; 1,282 two-bit panels had nontrivial
reveal probabilities. An independent reviewer separately proved the component and dual-witness formulas, and reran 5,964 menus (1,093,080 raw panels, 120,127 feasible-token span checks; 4,965 exact two-bit graph-formula checks over 6,521 graph components), obtaining the same conclusions. This includes exhaustive colored loop/pair subsets for $N\\le3$ and additional duplicate, empty and full-face examples. A supplemental independent test of Proposition 7.5 used 540 menus, 36,552 binary affine counts across both parities, and 12,120 literal raw panels; exact unpinned-state distributions and rank TV agreed. Independent analytical review confirms the component formula and the arbitrary-block affine criterion. This is
written mathematics; the complete native Lean proof and its library
registration remain separate deliverables.

## 追加锚（本行以下为增补区）


## 8. Exact parity transport along failed and flagged paths

This extends the literal pairwise block experiment of Section 7 and the
protected module PairwiseParityErasure (main PR 47676, source blob
f492c2d3635c7d593c86bdab43bf02ce76749fe6) beyond singleton touched faces.
We retain agreement flags on the interior edges and exact labels at two
endpoints. When all interior edges fail, this is also a literal token
of the original experiment with the endpoint singleton-row channels.
The result identifies a finite Fourier transport law rather than just
a rank test, and resolves the full likelihood and total variation
for this coarsened path family. No general complexity separation is claimed.

**Theorem 8.1 (complementary endpoint parity transport).** Let $b\ge2$,
let $A,B$ be nonempty disjoint coordinate sets partitioning $[b]$, and
let $x_0,\ldots,x_m$ be independent uniform $b$-bit words of common parity
$e$. At the endpoints return $a=x_0|_A$ and $c=x_m|_B$. At edge $j$ retain
only the agreement flag $z_j=1$ iff the two endpoint words agree on
$F_j\subseteq[b]$. Write $q_j=2^{-\min(|F_j|,b-1)}$, and call an edge
informative iff $A\subseteq F_j$ or $B\subseteq F_j$. Put

$$
P_z=\prod_j\begin{cases}q_j&z_j=1\\1-q_j&z_j=0,\end{cases}
\qquad
D_z=\prod_j\begin{cases}
q_j&z_j=1,\ \text{informative}\\
-q_j&z_j=0,\ \text{informative}\\
0&\text{otherwise}.
\end{cases}
$$

Then the exact likelihood is

$$
\Pr_e(a,c,z)=2^{-b}\big(P_z+(-1)^{e+|a|+|c|}D_z\big).
$$

Here $|a|$ denotes Hamming weight. The TV between the two full
flag-and-endpoint laws is exactly zero if any edge is not informative,
and otherwise is $\prod_j 2q_j$. Empty products are one.
Conditional on any positive-probability flag vector, the experiment is
equivalent to a binary symmetric channel with crossover
$(1-|D_z|/P_z)/2$: compute the concatenated label parity and correct
the sign of $D_z$. No assertion is made that discarding the interior
nonempty labels preserves all information in the original experiment.

Proof. Let $V$ be the even-parity subspace of $\mathbf F_2^b$.
The change of variables from the panel to the first word and increments
$d_j=x_{j-1}+x_j$ is a bijection from the homogeneous parity-$e$ panel
space onto $H_e\times V^m$, with independent uniform coordinates.
The successful difference set $K_j$ is the subspace of $V$ vanishing
on $F_j$, of codimension $\min(|F_j|,b-1)$. A character
$\chi_S(d)=(-1)^{\sum_{i\in S}d_i}$ is trivial on $K_j$ iff
$S\subseteq F_j$ or $S^c\subseteq F_j$: its coefficient vector belongs
to the span of the coordinate vectors indexed by $F_j$ and the all-ones
parity vector. The mean of any nontrivial character of a finite binary
vector space is zero by translation with a sign-changing element.
Thus for the nontrivial character $\chi_B$ on $V$, the unnormalized
success character mass is $q_j$ on informative edges and zero otherwise;
the failure character mass is its negative. Ordinary flag masses are
$q_j$ and $1-q_j$. Under independence their products are respectively
$D_z$ and $P_z$ for the sum $d=\sum_j d_j$.

Given $d$, the endpoint labels uniquely specify the first word:
its restriction to $A$ is $a$, and to $B$ it is $c+d|_B$. Its parity
is $e$ iff $\chi_B(d)=(-1)^{e+|a|+|c|}$. Its conditional probability
is $2^{-(b-1)}$ if feasible, zero otherwise. Splitting that indicator
into its constant and character halves gives the displayed likelihood,
including impossible flag patterns without a division by $P_z$.
For each fixed $z$, all $2^b$ label pairs contribute the same absolute
difference $2^{1-b}|D_z|$; TV is $\sum_z |D_z|$, the product
stated above. For fixed flags and each of the two concatenated label
parities there are equally many labels, all equiprobable conditional
on that parity; this proves binary symmetric channel equivalence
including the zero-information and perfect endpoints. $\square$

**Theorem 8.2 (arbitrary possibly overlapping endpoint masks).**
Use the same path and flags, but allow arbitrary $A,B$. If
$A\cup B\ne[b]$, TV is zero. Otherwise put $K=A\cap B$, $T=B\setminus A$,
$t=(a+c)|_K$ and define for every coordinate set $S$ the exact
unnormalized character factor
$C_j(S)=\mathbf E[\mathbf1_{z_j}\chi_S(d_j)]$, where the indicator
selects the given flag and the expectation is uniform on $V$.
For $S=\varnothing$ or $[b]$, the factor is $q_j$ on success and
$1-q_j$ on failure. Otherwise it is $q_j$ on success, $-q_j$ on
failure if $S\subseteq F_j$ or $S^c\subseteq F_j$, and zero otherwise.
Set

$$
U_z(t)=2^{-|K|}\sum_{S\subseteq K}(-1)^{t\cdot S}\prod_j C_j(S),
$$

$$
W_z(t)=2^{-|K|}\sum_{S\subseteq K}(-1)^{t\cdot S}
                    \prod_j C_j(T\triangle S).
$$

Then the exact likelihood is
$2^{-b}(U_z(t)+(-1)^{e+|a|+|c|_T}W_z(t))$ and total variation is
$\sum_z\sum_{t\in\mathbf F_2^K}|W_z(t)|$.
Here $|c|_T$ is the weight restricted to $T$.
This is an exact finite Walsh spectrum of the path, without enumerating
all raw panels; for fixed flags it requires only finite subset character
products and a Walsh transform.

Proof. A common flip of any missing coordinate exchanges the parity
laws, preserves every flag, and leaves both endpoint labels unchanged.
In the covering case the endpoint conditions force $d|_K=t$, and
uniquely specify $x_0|_A=a$, $x_0|_T=c|_T+d|_T$. Their parity
condition is the character equation for $T$. The indicator for
$d|_K=t$ is its finite Walsh expansion. Multiplying this by the
parity indicator and using the independent-increment product proves
the displayed expressions. For each fixed $t$ exactly $2^b$ pairs
of endpoint labels agree with that difference on the overlap, and
each has absolute likelihood difference $2^{1-b}|W_z(t)|$.
Summing proves the TV formula. $\square$

**Corollary 8.3 (literal partial information, not erasure).**
In Theorem 8.1 take all interior flags zero. With actual endpoint
singleton-row readouts this is a full literal token, not an
aggregation of several nonempty labels. If all edges are informative
and $0<\prod_j q_j/(1-q_j)<1$, both input laws have strictly positive
but unequal likelihood at every choice of endpoint labels. If the
endpoints are instead read by successful pendant edges touching
$A$ and $B$, respectively, each such token probability is additionally
multiplied by $2^{-|A|-|B|}=2^{-b}$, since the new leaves are
independent homogeneous parity words and each proper mask is uniform.
For instance $b=3$, $A=\{2\}$, $B=\{1,3\}$, and a single interior
failed edge with $F=\{2,3\}$ give $q=1/4$, and the two zero successful
pendant labels have even and odd raw-fibre sizes 2 and 4 among
$4^4$ panels per parity. This gives an entire arbitrary-length
partial-information family with an exact signed attenuation along
the path, not merely a new counterexample to erasure (which the
earlier volume already establishes).

**Verification boundary.** Author exact enumeration checked 3,980
complementary-mask menus, 2,721,912 homogeneous raw panels, and
479,728 token counts, including total TV on every menu. Additional
600 general overlapping-mask configurations checked 811,820 raw panels
and 65,000 exact covering-case token counts, as well as literal equal
laws in the missing-coordinate case. Independent analytical review
proved both extensions; independent exact replay checked 396
complementary configurations (675,936 panels, 42,048 token counts,
all total TV checks) and 432 covering overlapping configurations
(483,456 panels and 93,584 token counts). These are paper-level
finite probability and Fourier proofs, not native Lean proofs
nor claims about arbitrary graphs, full interior-label TV,
or a world-first theorem.

## 追加锚（本行以下为增补区）

## 9. Coordinate-dependent tree observations and chord-rank exactness

**Status:** written proof, independently checked. Native core: BranchParityFourierTransport (compiled locally against actual supplier) generalizes the actual #47705 PathParityFourierTransport likelihood; graph/chord rank expansion remains written here. This is not an implementation of the general DAG collector.

Let b≥1 coordinates I and a finite rooted tree with m edges J. At every vertex consider a binary word with parity e. Draw the root uniformly on its parity fibre, and all edge increments d_j independently uniformly on E={x∈F₂^I:∑x_i=0}. The coordinate bijection between homogeneous vertex configurations and (root, increments) follows along the unique tree path; its inverse adds increments from root to each vertex. Assign each coordinate i to exactly one observation vertex (not necessarily distinct vertices). Write P_i⊆J for its unique root-to-vertex path and A_j={i:j∈P_i} for the observation cut. The observed combined label a satisfies a_i=root_i+∑_{j∈P_i}d_{ji}. For any increments there is exactly one root satisfying these labels, namely a_i+∑d_{ji}. Its parity is parity(a)+∑_j∑_{i∈A_j}d_{ji} by interchanging finite sums. This identity holds even for arbitrary prescribed incidence sets P_i, not only tree paths.

For edge j choose mask F_j⊆I and flag z_j=1 iff all d_{ji}=0 on that mask; retain both success and failure. Set w_j(z,x)=2^{1-b} 1_{x∈E}1_{flag=z}, M_j(z)=∑_x w_j, C_j(z)=∑_x w_j(-1)^{∑_{i∈A_j}x_i}. The homogeneous root law is 2^{-b}(1+(-1)^{e+parity(root)}). Factorization of finite independent sums yields EXACT likelihood
L_e(a,z)=2^{-b}[∏M_j(z_j)+(-1)^{e+parity(a)}∏C_j(z_j)].
Thus ½∑_a |L_0-L_1|=|∏C_j| and total variation is ∏_j∑_z |C_j(z)|. This is the actual probability including both flag branches under the normalized model, not conditional on all success.

Write q_j=2^{-min(|F_j|,b−1)}. The success fibre E∩{x_F=0} has dimension max(b−1−|F|,0) (one even equation on remaining coordinates if nonempty), hence probability q. If A is empty or all I, character is identically +1 on E: C_j=M_j and factor 1. For a proper nonempty A, uniform even-character mean zero follows by flipping a pair, one inside and one outside A. On the success fibre that same cancellation is available iff some coordinate outside F lies in A and another in A^c. Otherwise the character is identically +1. Thus C_success=q and C_failure=−q iff A⊆F or A^c⊆F, otherwise both zero. Exact full TV is product of 1 on trivial cuts, 2q on informative proper cuts and 0 elsewhere. The formula includes empty trees; all-observed-root gives TV1. Every edge can have a different cut mask, so the previous path complement condition is not substituted for branch cuts.

### 9.1 General chord probes, rank and affine intersection
Keep independent spanning-tree increments but allow arbitrary probes between vertex pairs (including tree edges and chords). Probe k has path Q_k⊆J and mask F_k; success iff ∑_{j∈Q_k}d_{ji}=0 for all i∈F_k. Encode increments in V=F₂^{J×I}, constrained by independent even rows H (one per edge, rank m). Let χ have entry 1_{j∈P_i}; its pairing with d is the change in root-label parity. Let R(S) be the row span of H and all probe coordinate equations r_{ki}=1_{j∈Q_k}1_{i'=i} for k in S. If b≥1, restricted uniform increments have cardinal 2^{mb-m}. Simultaneous success of S is a linear subspace ker R(S); normalized probability 2^{m−rank R(S)}. The signed average of χ over this subspace equals that mass if χ∈R(S) and zero otherwise: outside the span pick a vector in the kernel with χ-pairing 1, and translate to cancel; inside the span every sign is +1.

For observed flags z let S be the success set and T its complement. Expand failure indicators as 1−success. Then
M_z=∑_{U⊆T}(-1)^{|U|} 2^{m−rank R(S∪U)},
D_z=∑_{U⊆T}(-1)^{|U|} 1_{χ∈R(S∪U)} 2^{m−rank R(S∪U)}.
Directly L_e(a,z)=2^{-b}(M_z+(-1)^{e+parity(a)}D_z) and TV=∑_z|D_z|. No factorization is claimed for cyclic dependencies. Identifiability (TV>0) iff χ∈R(all probes): necessity by every span being contained in total span; sufficiency via all-success flag where D_z is its strictly positive mass. If every probe mask has at most one coordinate, individual flags reveal the corresponding linear bit (failure means one), so conditional χ is deterministic whenever it belongs to the total span; then TV exactly1, otherwise zero. A two-edge path at b=2 with coordinate 0 read at root and coordinate1 at tip, both tree masks empty, has TV0; a single root-tip chord singleton condition measures the sum of the two even-increment bits and raises TV to1.

An equivalent exact observability criterion ties graph transport to affine linear intersection. For each i let p_i∈F₂^J be indicator of P_i and U_i span the path indicators Q_k for probes containing i. The H row space adds the same edge vector g to every coordinate block. Therefore χ∈R(all) iff there exists g with p_i∈g+U_i for every i, equivalently ∩_i(p_i+U_i)≠∅. For independent tree probes, U_i is a coordinate subspace; intersection is equivalent to the local cut-or-complement condition on each proper edge. This gives an exact cross-connection between observation recovery and affine coset feasibility, with no history enumeration required for the identifiability decision. The full TV inclusion-exclusion may still be exponential in the number of failure flags.

Independent exact replay: 5,600 deterministic panels (b=1..4,m=0..3), 2,800 independent-edge masks, 241,150 even-increment enumerations and 67,299 exact IE/rank/TV comparisons; 3,945 singleton-or-empty probe cases all TV exactly 0 or 1, 402 fractional-TV cases. Separate 640 raw root/label panels, 404,320 root+increment pairs and 36,000 exact likelihood tests. All pass. Prior actual path supplier: dev merged #47705 at 6dcda1ef4a78c290d71fe06e126b565fba8522f4, source blob e1b84525acfcdb18962844d04e55f9720a0bc135. No unrestricted DAG theorem, complexity-class separation, or world priority claim.

## 追加锚（本行以下为增补区）


## 10. Exact multi-mask observation and minimum-arity threshold

**Status:** written proof, independently checked. Extends the actual branch likelihood of #47729 (protected dev $a90e81ac82bea551d021d9368a0ec7810840d5c4$, source $c54b144b280c1650a1c38109eba501b46b1ecfcc$); new native literal classification checked in Lean 4.35 against the actual supplier. This section considers several retained edge-local flags per edge, not correlated chord probes.

On a single edge, let $I$ have $b\ge3$ coordinates and $A\subsetneq I$ be a nonempty observation cut, with $a=|A|$. The increment $d\in\mathbb F_2^I$ is uniform on the even fibre. Use its zero set $Z=\{i:d_i=0\}$, so $|Z|\equiv b\pmod2$ and the target sign is $\chi_A(d)=(-1)^{a-|Z\cap A|}$. For a family $\mathcal F$ of masks the flag on $F\in\mathcal F$ is one exactly when $F\subseteq Z$. Both success and failure are retained. Denote the resulting flag vector by $z(Z)$. Its contribution to parity-recovery total variation in the root likelihood is
$$
T_A(\mathcal F)=\mathbb E|\mathbb E(\chi_A\mid z)|=
2^{1-b}\sum_{z}\left|\sum_{Z:\ |Z|\equiv b\ (2),\,z(Z)=z} (-1)^{a-|Z\cap A|}\right|.
$$
This is the coefficient of the actual root parity discrimination, not the TV of the increment distribution against itself.

### 10.1 Sharp optimum for every minimum mask arity

Fix an integer $r\ge1$ and allow only masks of size at least $r$; no budget on the number of masks. The complete family of size exactly $r$, $\binom I r$, Blackwell-dominates every allowed family: the flag for any larger mask is the AND of the flags of its $r$-subsets, since every point of such a mask belongs to some $r$-subset. If $|Z|\ge r$, the union of the positive $r$-subsets is exactly $Z$, since each point of $Z$ belongs to an $r$-subset of $Z$. If $|Z|<r$, every permitted flag is zero. Thus the sole unavoidable ambiguity of the optimal record is the small-zero-set fibre $\{Z: |Z|<r,\ |Z|\equiv b\pmod2\}$; every other zero set is recovered.

Let $N_e=\sum_{0\le k<r,\ k\equiv b(2)}\sum_{j\equiv a-e(2)}\binom{a}{j}\binom{b-a}{k-j}$, with impossible terms zero. These count the small fibre with target bit $e\in\{0,1\}$. The exact optimum is
$$
T_A^{(r)}=1-\frac{2\min(N_0,N_1)}{2^{b-1}}.
$$
Equivalently its defect is $(N_0+N_1-|N_0-N_1|)/2^{b-1}$, where the sum is the truncated binomial mass and the difference is a truncated parity-selected Krawtchouk coefficient sum $(-1)^a\sum_{k<r,\ k\equiv b(2)}[x^k](1-x)^a(1+x)^{b-a}$. The proof works directly because every recovered singleton fibre contributes its mass with one sign; the ambiguous class contributes only the absolute difference of its sign masses. Any refinement of a flag vector cannot decrease this absolute-mean score by the triangle inequality. The formula remains valid when $r>b$, in which case no allowed masks exist and the proper cut has score zero. For a nonuniform full-support increment law on the same even fibre the same optimum is $1-2\min(m_0,m_1)$, with the two small-fibre probability masses $m_e$. No individual count or low-noise approximation is assumed.

### 10.2 When nonsingleton masks can recover parity exactly

For $r=2$ and even $b$, a perfect family exists and the exact criterion for ANY allowed family $\mathcal F$ is that every cross pair $\{i,j\}$ with $i\in A,j\notin A$ is present. Necessity: compare $Z=\varnothing$ (all ones) to $Z=\{i,j\}$; both have even cardinality and opposite target signs. A nonsingleton mask distinguishes them only if it is exactly $\{i,j\}$. Sufficiency: when some cross pair has a positive flag, the incident vertices of the positive cross-pair graph recover both sides of the zero set, since it is the complete bipartite graph on $Z\cap A,Z\setminus A$. If no positive cross pair appears, $Z$ lies on one side of the cut; its cardinality is even, so $|Z\cap A|$ is even and the sign is fixed. Therefore the minimum number of distinct masks is exactly $a(b-a)$, attained by that complete crossing family. For a full-support law this perfect-recovery criterion is unchanged.

For odd $b$, every singleton-zero vector has even increment parity, and all their nonsingleton flags are identical. There are $a$ singleton zero sets on one cut side and $b-a$ on the other, with opposite signs. The complete pair family identifies all other feasible zero sets (their cardinality is at least three), so
$$
T_A^{(2)}=1-2^{2-b}\min(a,b-a)<1 .
$$
For even $b$ with $r\ge3$, the empty zero set and any cross pair are both in the ambiguous class with opposite signs, so perfect recovery is impossible. These are exact structural statements, not sufficient-information rank tests. For example the $b=4,a=1$ cut really requires three nonsingleton flags, each independently only partially informative; together they determine parity.

### 10.3 Independent tree transport and the precise scope

In the actual independent tree model of Section 9, allow a family $\mathcal F_j$ of masks per edge $j$. Replace the old single flag $z_j$ by the vector of all mask flags. The weight $w_j(z_j,d_j)$ is evenLaw times the indicator of the complete local record. The existing finite Fourier factorization applies unchanged to this weight. For each root-parity likelihood, the total variation is exactly $\prod_j T_{A_j}(\mathcal F_j)$ (trivial empty/full cuts contribute one). Consequently with minimum arity $r_j$ on each edge and no shared budget the sharp global optimum equals the product of the independent exact formulas above. For $b$ even, nonsingleton masks with perfect recovery require and attain exactly $\sum_{j:\ A_j\text{ proper nonempty}} |A_j|(b-|A_j|)$ distinct edge-local probes; trivial cuts need none. For odd $b$, if any proper cut is present, perfect recovery is impossible and the optimum is the product of the odd factors. The calculation does not apply to arbitrary chord probes sharing increments, or to an adaptive joint budget.

The new connection is between actual random-embedding branch parity, deterministic zero-set group testing and the cut-wise truncated Krawtchouk polynomials. It provides an exact whole observation family with a sharp minimum-size and all-arity optimum, rather than just the earlier local-mask rank criterion. It does not assert an arbitrary graph/chord solution or a complexity-class separation.

Independent integer replay: 6,176 exhaustive mask families at $b=3,4$, 2,100 random families at $b=3,\ldots,9$, 35 all-pair optimum cases, 129 remove-one necessity tests, and 600 actual two-edge path/star raw-root likelihood panels covering 1,868,800 raw words; plus 238 optimal arity profiles and 2,380 random higher-arity upper-bound controls. All PASS. Separate exact integer replay: 6,176 exhaustive panels, 4,760 random families, 238 arity profiles, 15 perfect cross-pair families and 129 removal witnesses, all PASS. Native scope: exact zero-set flag equivalence, all-arity record classification and simulated larger flags, perfect cross-pair criterion plus actual literal even-cube transport connection; scalar probability optimum and full multiple-edge factorization remain written unless separately formalized. No world-priority claim.

## 追加锚（本行以下为增补区）

## 11. Residual independence complexes, conditional Fourier trace and exact flag shattering

**Status:** complete written finite proof with independent exact replay. Native core connects actual even binary cube flags to a residual-hypergraph fibre and gives the complete private-coordinate shattering criterion. The signed polynomial and Fourier trace formulas below are paper-level.

Use Section 10's actual zero-set observation for an arbitrary finite family `M` of distinct coordinate masks on `I`, `n=|I|≥1`. Empty and singleton masks are allowed unless stated otherwise. Let `Z⊆I` be the zero coordinates of an even increment, so `|Z|≡p=n mod 2`. Write the positive record as `S(Z)={F∈M:F⊆Z}`, and its core `U(Z)=⋃S(Z)`. No probability assumption is needed for the next structural statements.

### 11.1 The exact residual complex of every record

A queried mask is contained in Z iff it is contained in U(Z): the forward implication follows from the definition of the union, and the reverse from U(Z)⊆Z. Thus two records agree iff their cores agree. The possible unrestricted cores are precisely the union-closure of M (including the empty union). Indeed a union of masks contained in itself generates itself.

Fix such a generated core U. On I\U form the residual hypergraph H_U with edges `F\U` for masks F not contained in U (all residual edges are nonempty). Its independence complex consists of T⊆I\U containing no residual edge. Exactly

    U(Z)=U  iff  Z=U∪T,  T∈Ind(H_U).

Necessity follows since any additional successful mask would have a residual edge inside T. Sufficiency follows because every originally positive mask lies inside U and no additional mask is made positive. This gives the full fibres, not only the all-failed record. A generated core is attained at prescribed parity p iff |U|≡p or at least one outside vertex v is not a one-point residual edge. For if the parity differs, any compatible nonempty T contains a vertex v whose singleton is independent; conversely adjoining that singleton repairs parity. Therefore the number of parity-feasible records is exactly the number of generated cores passing this singleton test. The test decides record existence without enumerating independent sets of higher cardinality.

### 11.2 Exact signed independence-polynomial formula for every cut

For a residual hypergraph define the multivariate independence polynomial

    P_U(x)= Σ_{T∈Ind(H_U)} ∏_{i∈T} x_i.

For cut A let x^A_i=-1 for i∈A and +1 otherwise, restricted to the outside coordinates. Write g(U) for the parity-compatible fibre cardinality, and s_A(U) for the sum of (-1)^|Z∩A| on that fibre. Filtering cardinality modulo two by the projector (1+(-1)^{p+|U|+|T|})/2 gives

    g(U) = [P_U(1)+(-1)^{p+|U|} P_U(-1)]/2,
    s_A(U) = (-1)^|U∩A| [P_U(x^A)+(-1)^{p+|U|} P_U(-x^A)]/2.

Here -1 and 1 denote the constant vector of vertex weights and -x^A negates each entry. For the actual increment character χ_A(d)=(-1)^|A\Z| the sign sum is (-1)^|A| s_A(U). The Section 10 normalized absolute conditional-mean score is therefore

    T_A(M) = 2^(1-n) Σ_U |s_A(U)|.

This formula also returns 1 for the trivial cuts; on proper nonempty cuts it is the root parity-discrimination TV contribution. Under the actual independent tree model the product of these edge-local scores is exact by Section 9's already established finite likelihood factorization. Residual complexes may decompose on disjoint vertex blocks; their P_U factors multiply, giving exact signed and ordinary evaluation by components. At all weights -1 the polynomial is minus the reduced Euler characteristic of the independence complex, since the empty face is included. Thus alternating face counts from combinatorial topology directly determine the parity-filtered record multiplicity and participate in the exact observation likelihood. This statement is about the actual flag family with both outcomes retained, not just the overlap-free graph case.

### 11.3 A Fourier trace identity for information across every cut

Use the uniform law on the even increment subspace E⊂F_2^I, |E|=2^(n-1). Its dual characters are all coordinate cut characters χ_A with complementary A,A^c identified (they are equal on E). Fix one representative per complementary pair, including the empty cut. These form an orthonormal basis of real functions on E under the uniform inner product: nontrivial differences cancel by translation in E, and there are exactly |E| representatives.

Let Q be conditional expectation onto the record, i.e. average independently on each nonempty fibre. It is an orthogonal projection: its image is the functions constant on each fibre, its square is itself, and the inner product of f-Qf with any fibre-constant function vanishes by summing per fibre. Hence its trace and rank are both exactly the number R of attained records. Evaluating trace in the character basis gives the exact simultaneous spectral conservation identity

    Σ_{A modulo complement} E[(E(χ_A | record))²] = R.

Equivalently each contribution is 2^(1-n) Σ_{U:g(U)>0} s_A(U)^2/g(U). It follows that the mean explained squared parity correlation of a uniformly selected character is R/2^(n-1). This holds for arbitrary masks, not just a single target cut. Since absolute conditional means lie between squared conditional means and their square roots (pointwise |b|≥b² and Cauchy-Schwarz), the mean TV-score across all character representatives lies between R/2^(n-1) and sqrt(R/2^(n-1)); no equality of these two objectives is assumed. With q masks R≤2^q, and the exact criterion for equality follows next. This is an exact relation between a combinatorial partition, the spectrum of the observation operator and total recoverable squared parity information; it does not claim a computational-complexity separation.

### 11.4 Full shattering: private-coordinate criterion and optimal nonsingleton budget

For each F∈M let `P_F=F\⋃(M\{F})` be its private coordinates and let V=⋃M. All 2^q flag patterns are realizable on the actual parity fibre p=n mod2 iff precisely one of the following applies:

* V≠I and every P_F is nonempty;
* V=I and every P_F has at least two coordinates.

Necessity of a private coordinate follows by taking the pattern where all masks but F succeed: their union lies in Z, and F must omit a point. In the covered case this same pattern forces every coordinate except those in P_F to lie in Z. A sole private point must be omitted, and then |Z|=n-1 has wrong parity. Hence at least two private points are necessary when covered.

For sufficiency choose the union U of all successful masks, so any failed mask has an entirely outside private point and is not inadvertently made positive. If |U| already has parity n, use it. If not and V≠I, add an unused coordinate; no mask changes status. In the covered case, a wrong-parity pattern cannot be the all-success pattern. Choose any failed mask and add one of its two private points, leaving the second omitted. No other failed mask contains the repair coordinate. This proves the iff in all cases, including the empty mask family and empty positive record.

Consequently for n≥3 and masks of size at least two the maximum q for simultaneous shattering is exactly

    max(n-2, floor(n/2)) = n-2.

In an uncovered family, q≥1 private coordinates are distinct, at least one coordinate is unused, and a nonsingleton mask requires an additional coordinate beyond the chosen q private witnesses (it cannot contain another mask's private witness). Thus q≤n-2. In a covered family disjoint private sets each have size≥2, so 2q≤n. A star of q=n-2 pair masks using one common hub, q leaves and one unused vertex attains n-2. For the covered branch disjoint pairs attain floor(n/2), with a remaining odd vertex adjoined to one pair. The empty family is trivial; at n=2 the single two-point mask shatters. All q≤n-2 are attained by subfamilies of the star, so the Fourier trace ceiling 2^q is sharp throughout that budget range. It cannot be attained at q>n-2. The statement concerns shattering and aggregate squared correlation, not optimization of each cut or arbitrary adaptive histories.

### 11.5 Evidence and provenance

Actual protected dev ae6a2bbe37909bac75d1c82ccdffcad52fb8d66d, supplier NonSingletonMaskParity blob 75f0fe85a3d58434fec6201c5e0a7801efeb5804, provides zero_cube_roundtrip, zero_set_flag, zero_cube_even_iff, actual cube cut-sum and the earlier minimum-arity criterion. New work extends that supplier, not replaces it with independent toy flags. Section 10 is at source blob 0479e605cfc1612a790f441d95519c65a6bfd441. Independent mathematical audit and exact exhaustive controls: 65,812 arbitrary families for n=1..4, 1,408 deterministic random or attaining families for n=5..8; total 67,220 families, 489,619 fibres, 7,069,952 signed polynomial checks, 489,619 exact per-fibre Parseval identities and 542,608 balanced-cut TV comparisons; all passed. Separate root Python replay: 2,067 exhaustive nonsingleton families, 840 random families, 27 attaining profiles, exact Fraction trace. No asymptotic machine-time or global arbitrary correlated chord claim, no world-priority claim. The full hypergraph fibre classification and private-coordinate shattering theorem are native literal finite Lean; the multivariate polynomial and trace proof, and maximum budget count, remain written.

## 追加锚（本行以下为增补区）
