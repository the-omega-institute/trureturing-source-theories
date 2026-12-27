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
