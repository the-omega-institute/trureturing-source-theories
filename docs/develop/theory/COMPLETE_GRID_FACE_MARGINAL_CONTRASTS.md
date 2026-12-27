# Complete-grid face readouts: integral marginal reconstruction and contrast kernels

> **Permanent source contract.** The atomizer is `generic-v1`. This manuscript is append-only: its existing text and claim identities remain unchanged; additions and corrections belong after the final append anchor.

## 1. Scope and provenance

This volume supplies ordinary mathematical proofs for complete finite product carriers and separate coordinate-face observations. The proofs use integral changes of basis, not a relaxation to real rank. The source is a mathematical reference; formal declaration identity and coverage belong to the main repository's frozen state.

The mathematical derivation is repo-derived, from the complete-grid extension of the controlled finite-meet observation interface. The research coordinator authored the general signed reconstruction and rank argument; a separate same-family reviewer checked its mathematical content. The manuscript integrates that argument and identifies its tripartite formal counterpart. There is no claim of unrelated model consensus or literature priority.

## 2. Readout menus and anchor contrasts

**Definition 2.1 (complete product and readout family).** Fix a finite coordinate index set $I$, a nonempty finite alphabet $X_i$ for each $i\in I$, a distinguished anchor $o_i\in X_i$, and $n_i=|X_i|$. Write $X_F=\prod_{i\in F}X_i$ for a face $F\subseteq I$, with $X_\varnothing$ a singleton. Let $(F_j)_{j\in J}$ be an arbitrary finite indexed menu of faces (repetition is allowed). For an abelian coefficient group $G$, define the marginal map $m_F:G^{X_I}\to G^{X_F}$ by summing over all omitted coordinates. Define the stacked map $M=(m_{F_j})_{j\in J}$ and the downward-closed collection

$$
D=\{S\subseteq I:\ S\subseteq F_j\text{ for some }j\in J\}.
$$

For $x\in X_I$, write $S(x)=\{i:x_i\ne o_i\}$.

**Lemma 2.2 (integral anchor basis).** In $\mathbb Z^{X_I}$, let

$$
B_x=\bigotimes_{i\in I}b_i(x_i),\qquad
b_i(o_i)=e_{o_i},\quad b_i(a)=e_a-e_{o_i}\quad(a\ne o_i).
$$

The family $(B_x)_{x\in X_I}$ is an integral basis. Its face marginal is zero if $S(x)\not\subseteq F$, and is the corresponding basis vector $B_{x|F}$ otherwise.

**Proof.** In a single coordinate, the inverse to the proposed change of basis is furnished by $e_a=b_i(a)+b_i(o_i)$ off the anchor and $e_{o_i}=b_i(o_i)$. Tensoring these finite inverse integer matrices gives an inverse integer matrix in the product. The summation map in a deleted coordinate sends the anchor delta to $1$ and every difference to $0$. Multiplying the factors gives the stated face restriction rule. $\square$

## 3. Exact signed image and kernel

**Theorem 3.1 (split integral marginal map and exact rank).** With Definition 2.1 and $G=\mathbb Z$, the image of $M$ is a saturated direct summand of its target lattice. Every nonzero Smith invariant of $M$ is one. Its rank and nullity are respectively

$$
\begin{aligned}
\operatorname{rank}M&=\sum_{S\in D}\prod_{i\in S}(n_i-1),\\
\operatorname{rank}\ker M&=\sum_{S\subseteq I,\ S\notin D}\prod_{i\in S}(n_i-1).
\end{aligned}
$$

The kernel has integral basis precisely those $B_x$ for which $S(x)\notin D$.

**Proof.** Apply Lemma 2.2 on the source and separately on every target face. Each coefficient indexed by $x$ appears in precisely those face coordinates whose index is its restriction $x|F_j$ with $S(x)\subseteq F_j$. Conversely a target coefficient indexed by a face-supported pattern has a unique global index, obtained by filling all other coordinates with anchors. Thus the coefficient of any one supported global pattern is copied to a nonempty list of target positions, disjoint from the list for every other pattern. Pick one row in each list and subtract it from each of its other rows. These integral invertible operations reduce the map to a rectangular diagonal matrix with entries one for supported patterns and zero otherwise. There are $\prod_{i\in S}(n_i-1)$ patterns with support $S$. This proves the assertions including the empty menu and singleton alphabet cases. $\square$

**Theorem 3.2 (overlap compatibility is sufficient for a signed extension).** For any abelian coefficient group $G$, a tuple $q_j\in G^{X_{F_j}}$ is in $\operatorname{im}M$ if and only if

$$
m_{F_j\cap F_\ell}q_j=m_{F_j\cap F_\ell}q_\ell\qquad(j,\ell\in J),
$$

where the two marginalizations here start on their respective faces. Once anchors have been fixed, the compatible tuples have a canonical additive section into $G^{X_I}$ given by putting every unsupported anchor coefficient equal to zero. Every other lift differs by arbitrary coefficients on the unsupported contrasts.

**Proof.** Necessity is finite-sum commutation. The integer basis changes and inverses in Lemma 2.2 act on arrays over any abelian group using repeated addition and additive inverse. If a pattern $S$ occurs on two supplied faces, its coefficient survives on their intersection. Compatibility therefore forces the two copies of that coefficient to agree. Put this common coefficient at the global pattern, and put zero at every unsupported pattern. Applying the face rule in Lemma 2.2 returns the supplied coefficient list on each face, proving sufficiency. The construction is additive and fixes the supported coordinates; the same face rule characterizes the freedom to alter unsupported coefficients. $\square$

**Corollary 3.3 (all codimension-one readouts).** If $|I|=d\ge1$ and the menu is all $(d-1)$-coordinate faces, the kernel consists precisely of the full-support contrasts, with rank $\prod_{i\in I}(n_i-1)$. Over any abelian group, restriction to the off-anchor product box uniquely parametrizes that kernel.

**Proof.** The supported sets are exactly the proper subsets of $I$. At an entirely off-anchor cell, a full-support basis contrast has value one at its own off-anchor pattern and zero at all others. Hence its coefficient is recovered by restriction. Theorem 3.1 and the corresponding group-coordinate argument in Theorem 3.2 prove the claims. $\square$

## 4. Tripartite specialization and actual separate observations

**Corollary 4.1 (tripartite signed reconstruction).** For three alphabets $A,B,C$ of sizes $a,b,c\ge1$, the three complete pair marginals have rank $ab+ac+bc-a-b-c+1$ and kernel rank $(a-1)(b-1)(c-1)$ over the integers. Compatible pair tables $P_{AB},P_{AC},P_{BC}$ over any abelian group have the explicit signed lift

$$
\begin{aligned}
L={}&P_{AB}\delta_C+P_{AC}\delta_B+P_{BC}\delta_A\\
&-p_A\delta_B\delta_C-p_B\delta_A\delta_C-p_C\delta_A\delta_B
+T\delta_A\delta_B\delta_C.
\end{aligned}
$$

Here $\delta_A,\delta_B,\delta_C$ are anchor indicators, $p_A,p_B,p_C$ the respective common singleton marginals, and $T$ their common total. The expression is a pointwise sum of group entries selected by indicators, not multiplication of group elements.

**Proof.** The rank is the sum of anchor pattern multiplicities for supports of size at most two. The nullity follows from Corollary 3.3. Marginalizing the explicit lift over $C$, the second and third terms cancel the fourth and fifth terms; the sixth and seventh cancel because the total of $p_C$ is $T$. Only $P_{AB}$ remains. The other two marginals follow by permuting coordinates. The common total exists by overlap compatibility. $\square$

For a finite set of labels $Y$, represent a label $y$ by the singleton $\{y\}$ in the finite meet-semilattice of subsets of $Y$, with intersection as meet. For a nonnegative hidden weight array $w$ and a face projection $f:X_I\to X_F$, the separate flat-face observation at positive horizon $k$ is the actual full intersection observation of the singleton-labelled channel. Its pushforward on a singleton label is exactly the face marginal. The existing [ControlledMeetObservation theorem](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Combinatorics/Probability/ControlledMeetObservation.lean) `actual_observation_eq_iff_push` states that equality of the full positive-horizon observations of nonnegative weights is equivalent to equality of these channel pushforwards. For singleton labels, pushforward values outside singleton sets are zero.

**Theorem 4.2 (actual complete tripartite identifiability).** Fix anchors in $A,B,C$ and nonnegative arrays $w,v:(A\times B\times C)\to\mathbb R$. For $k\ge1$, the three separate flat pair observations at horizon $k$ for $w$ and $v$ coincide if and only if the signed difference $w-v$ is the product contrast extension of a unique off-anchor array.

**Proof.** Apply the preceding actual-observation equality criterion separately to each of $AB,AC,BC$. The equality of their pushes is precisely the vanishing of the respective signed pair marginals. By Corollary 3.3, this simultaneous kernel is uniquely parametrized by restriction to the off-anchor box. Explicitly, extend a vector on the non-anchor entries of a single coordinate by assigning its anchor value to the negative sum of the other values. Applying this operation in all three axes provides the contrast extension; the zero marginal equations impose each missing anchor value uniquely. This is equivalent to the full-support basis expansion. $\square$

More generally the same separate flat observation reasoning applies face by face to any fixed finite menu: equality of actual positive-horizon laws is equivalent to $M(w-v)=0$, so Theorem 3.1 identifies its signed blind directions. This is not the experiment that reads all the face labels jointly from the same hidden draw, nor a statement about finite-sample recovery rates.

## 5. Positivity and sparse-support boundaries

**Proposition 5.1 (signed compatibility does not imply positive compatibility).** For $A=B=C=\{0,1\}$, let $P_{AB}$ and $P_{BC}$ have mass one on each equal pair and zero elsewhere, and let $P_{AC}$ have mass one on each unequal pair and zero elsewhere. The three pair tables admit an integer signed extension but no nonnegative joint extension.

**Proof.** Every singleton marginal is $(1,1)$, so Theorem 3.2 applies. A nonnegative joint with the first two margins has support only on $A=B=C$; the third marginal requires the opposite relation between $A$ and $C$, a contradiction. Dividing the tables by their common total two yields an analogous probability counterexample. $\square$

**Proposition 5.2 (sparse support can produce a nonsaturated image).** Restrict the hidden binary three-coordinate carrier to the four even-parity cells $000,011,101,110$ and observe all three singleton margins. The image of the integer marginal map is not saturated, even within the lattice of compatible singleton tables.

**Proof.** Represent compatible singleton tables by their common total and their three masses at the off-anchor value $1$. In these coordinates the columns of the restricted map are

$$
\begin{pmatrix}
1&1&1&1\\
0&0&1&1\\
0&1&0&1\\
0&1&1&0
\end{pmatrix}.
$$

The matrix has determinant of absolute value two. The target with total two and all three off-anchor masses one has the unique real preimage $(1/2,1/2,1/2,1/2)$, hence no integer preimage. Twice that target is the image of $(1,1,1,1)$. This is an explicit failure of saturation. The anchor basis cannot simply be restricted to a sparse carrier because its differences can introduce cells absent from the carrier. $\square$

**Proposition 5.3 (topological interpretation and its limit for pair maps).** For a tripartite sparse family of triples, form the two-dimensional simplicial complex consisting of those triangles and their faces, optionally including additional edges and vertices. With vertex order $A<B<C$, the unsigned triple-to-pair incidence map becomes the oriented cellular boundary $\partial_2$ by negating the $AC$ output rows. Thus its kernel is $H_2$ and the torsion of its cokernel is the torsion of $H_1$. This description does not make arbitrary sparse carriers satisfy the complete-product rank formula.

**Proof.** The boundary of the oriented simplex $[a,b,c]$ is $[b,c]-[a,c]+[a,b]$. Negating the middle family is an invertible integer row transformation. There are no 3-simplices, so $\ker\partial_2=H_2$. The induced map from $C_1/\operatorname{im}\partial_2$ onto $\operatorname{im}\partial_1$ has kernel $H_1=\ker\partial_1/\operatorname{im}\partial_2$. Since $\operatorname{im}\partial_1$ is a free abelian group, the short exact sequence splits, and its torsion is exactly that of $H_1$. The assertion is about the pair-incidence map for a simplicial complex, not arbitrary face menus or positivity. $\square$

In the complete tripartite case this is the primal integral boundary picture associated with the dual cochain question. The earlier [complete-tripartite degree-one cochain and octahedral repair manuscript](TRIPARTITE_H1_REPAIR.md), Theorem 1, supplies the characteristic-two degree-one exactness statement; its repair estimates answer a different norm-minimization question. Neither characteristic-two rank nor the repair inequality alone determines an integral Smith form. The support problem in Proposition 5.2 uses singleton, not pair, readouts, so it is not a claim about the homology of that particular sparse triangle complex.

## 6. Source links and proof boundaries

| Source | Exact scope |
| --- | --- |
| [ControlledMeetObservation](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Combinatorics/Probability/ControlledMeetObservation.lean) | Actual positive-horizon meet observation equality versus separate pushforward equality, used in Section 4. |
| [FacetMarginal](https://github.com/the-omega-institute/trureturing/blob/c82924f692f1c0b8da42c778cb846b47a0b7a76b/D5/S3/Combinatorics/Probability/FacetMarginal.lean), associated [PR #47602](https://github.com/the-omega-institute/trureturing/pull/47602) | Exact tripartite counterpart: `exists_joint_iff_pairwise_consistent`, `existsUnique_zero_pair_marginals`, and `actual_tripartite_observations_eq_iff_contrast`. The cited revision is a proposed main-repository contribution; declaration coverage is determined by the main frozen ledger, not asserted here. |
| [Tripartite H1 repair](TRIPARTITE_H1_REPAIR.md), Theorem 1 | Characteristic-two dual cochain exactness, not the general integral marginal theorem. |
| Sections 2–5 of this manuscript | Repo-derived ordinary proofs, with the elementary anchor basis supplied explicitly. No world-priority claim. |

The arbitrary-dimensional arbitrary-menu Smith form and signed lift are mathematical source statements. The related native module is limited to the complete tripartite case and actual separate observations. Neither formal coverage of the general theorem, positive marginal-polytope feasibility, arbitrary sparse-family exactness, sample minimax rates nor an implemented collector is claimed.

## 追加锚（本行以下为增补区）

## 7. Minimal signed ambiguity for arbitrary readout menus

The previous sections give the integral kernel basis. This addition classifies
the *smallest-support actual ambiguities*, rather than merely computing
the dimension of the kernel. Omit singleton alphabet coordinates (their
values are fixed), and take the downward closure $D$ of the observed
faces after the omission. Assume $\varnothing\in D$. For a normalized
probability law the empty marginal is automatically fixed even when not
explicitly observed. If $D=2^{[d]}$, the kernel vanishes; otherwise set

$$
m=\min\{|S|:S\subseteq[d],\ S\notin D\}.
$$

Thus $1\le m\le d$. Write $z_F$ for the literal marginal of a real
signed array $z$ on $F$. The actual observation attachment is Section 4:
for nonnegative laws on the product, each singleton-valued channel
$x\mapsto\{x|_F\}$ and positive horizon $k$ has equal meet observations
exactly when its pushforward marginal agrees. This follows from
[ControlledMeetObservation](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Combinatorics/Probability/ControlledMeetObservation.lean)
and the actual bridge proved in
[FacetMarginal](https://github.com/the-omega-institute/trureturing/blob/21f66da965c35f18cd53008dcb3282937224ae2c/D5/S3/Combinatorics/Probability/FacetMarginal.lean).
No artificial joint observation of all channels is assumed.

**Proposition 7.1 (sharp sparse ambiguity).** If $z\ne0$ and $z_F=0$
for every $F\in D$, the positive and negative supports each have
cardinality at least $2^{m-1}$. Both bounds are simultaneously attainable.
Consequently, every law supported on at most $s$ points is individually
identified among *all* probability laws by the menu, for every such law,
if and only if $s<2^{m-1}$. The conclusion is a uniform class guarantee,
not a statement that each law with larger support is ambiguous.

**Proof.** Choose a smallest-cardinality set $J$ with $z_J\ne0$;
write $j=|J|$. Such $J$ exists by taking all coordinates, and $j\ge m$.
Every single-coordinate deletion of $z_J$ vanishes. For a nonzero
$j$-dimensional array with all singleton-deletion marginals zero, both
sign supports have at least $2^{j-1}$ points: for $j=1$ this is the
zero-sum condition. For $j>1$, slicing along any coordinate gives at
least two nonzero slices because the sum of slices vanishes, and each
nonzero slice has all singleton-deletion marginals zero in dimension
$j-1$. Induction proves the assertion. Each positive (negative)
projected entry requires at least one positive (negative) entry above
it, so the same lower bound holds for $z$.

Take an omitted set $S$ of size $m$, choose two different values in
each coordinate of $S$, fix all other coordinates and put the alternating
sign tensor on that binary box. No observed face contains $S$, so each
marginal cancels. This attains both bounds. If $p-q=z$ for distinct
probability laws, the positive support of $z$ is contained in the support
of $p$; below the threshold this is impossible. At the threshold the
uniform laws on opposite parity classes of the constructed box have
identical observations. $\square$

The sign-support lower bound itself is known in hierarchical statistical
models: see Thomas Kahle, *On Boundaries of Statistical Models* (2010),
Propositions 2.2.7 and 2.2.11,
[dissertation](https://d-nb.info/1006748466/34), and *Neighborliness of
Marginal Polytopes*, [arXiv:0809.0786](https://arxiv.org/abs/0809.0786).
The uniform binary trade analogue is also classical; see Ghorbani,
Kamali, Khosrovshahi and Krotov, *On the Volumes and Affine Types of
Trades*, [arXiv:1810.02296](https://arxiv.org/abs/1810.02296).
The direct argument here is included to support the following complete
equality characterization for the actual readout setting; no discovery
claim is made for the known bound.

**Theorem 7.2 (classification of minimum-support kernel lines).**
Under the hypotheses of Proposition 7.1, a nonzero $z$ has support
cardinality $2^m$ if and only if it has the following form, up to a
nonzero real scalar. Choose unordered disjoint nonempty coordinate blocks
$B_1,\ldots,B_m$; choose a constant value for each unused coordinate;
for each coordinate $i\in B_j$, choose an ordered pair of distinct
alphabet values. Write $x(\epsilon)$, $\epsilon\in\{0,1\}^m$, for the
point assigning its selected $\epsilon_j$-th value to $i\in B_j$.
The kernel element is

$$
z=\sum_{\epsilon\in\{0,1\}^m}(-1)^{\sum_j\epsilon_j}\delta_{x(\epsilon)}.
$$

Every observed face must miss at least one whole block: for every
$F\in D$ there is $j$ with $F\cap B_j=\varnothing$.
Equivalently the observed faces contain no transversal meeting all
blocks. Each such support has a one-dimensional space of kernel arrays
supported on it.

**Proof.** In the proof of Proposition 7.1, support cardinality $2^m$
forces $j=m$ and equality at every step: $z_J$ has exactly $2^m$
nonzero entries, projection to $J$ is injective on the support of $z$,
and it preserves each nonzero coefficient. A $j$-dimensional
singleton-deletion kernel of total support $2^j$ must be an alternating
binary box. Indeed, slicing along any axis gives exactly two nonzero
slices, each of minimal support; the two slices cancel pointwise by the
marginal on the deleted axis. By induction their common support is a
binary box in $j-1$ coordinates and their weights are opposite,
establishing the claim, including the base $j=1$.

Consequently the support of $z$ is indexed bijectively by the $m$
binary pivot coordinates in $J$, and has alternating weights. For an
outer coordinate $i\notin J$, let $f_i:\{0,1\}^m\to X_i$ give its
value. If $m=1$, any function on two points either is constant or
assigns two distinct values. If $m\ge2$, take any two distinct pivot
coordinates $a,b$, fix all others, and project onto the outer coordinate
together with the $m-2$ fixed pivot coordinates. That face has size
$m-1$, hence its marginal vanishes. For every label $v$, the indicator
$u(\epsilon)=1_{\{f_i(\epsilon)=v\}}$ therefore has zero mixed second
difference on every two-dimensional face. In the multilinear expansion
of a function on the Boolean cube this kills every coefficient of degree
at least two; equivalently its first difference along a coordinate is
independent of every other coordinate. Thus $u$ is affine. An affine
function with values in $\{0,1\}$ is constant or one bit or the
complement of one bit: if two nonzero coefficients occur, one can choose
the independent bits to obtain a range of length at least two. Nonconstant
indicators for different bits cannot have disjoint support, since the
prescribed bit values can occur together. The indicators partition the
cube, so the categorical function itself is constant or depends on
one bit with two distinct labels.

Assign each variable coordinate to its unique bit; the pivot coordinates
ensure that each block is nonempty. If an observed face hits every block,
projection to that face is injective on the support, so its signed
marginal does not vanish. If it misses a block, flipping that absent bit
partners equal projected labels with opposite coefficients, proving
cancellation. Finally any nonzero kernel array contained in the same
support also has support size at least $2^m$; projecting to one chosen
coordinate per block identifies it with the same binary box whose
single-coordinate deletions have zero sum. The alternating weights are
forced by these deletions, establishing one-dimensionality. $\square$

**Corollary 7.3 (exact number of minimum-support ambiguity lines).**
For each admissible unordered family of disjoint nonempty blocks
$\mathcal B=\{B_1,\ldots,B_m\}$, with union $U$, let
$n_i=|X_i|$. The number of distinct minimum-support kernel lines is

$$
\sum_{\mathcal B\ \mathrm{admissible}}
2^{|U|-m}\prod_{i\in U}\binom{n_i}{2}\prod_{i\notin U}n_i .
$$

**Proof.** The complementary coordinates have $n_i$ constant choices.
The variable coordinates have $\binom{n_i}{2}$ unordered pairs;
a simultaneous flip of all coordinate orders in any one block gives
the identical support, leaving $2^{|B_j|-1}$ relative orders in that
block. Different choices are distinguished by the support itself:
nonconstant coordinates determine their two values, the equivalence of
their two induced partitions determines the blocks, and the permutations
between those partitions determine the relative orders. Theorem 7.2
makes each support exactly one kernel line. $\square$

For example if every singleton marginal of a binary three-coordinate
law is observed, $m=2$; the formula gives twelve minimum ambiguity
lines: three choices of two singleton blocks, each with either constant
value for the unused coordinate, and three choices of a two-coordinate
block and singleton block, each with two relative orders. This exhibits
ambiguity trades not confined to literal two-coordinate faces. The
same classification applies to heterogeneous alphabets and arbitrary
downward menus under the stated hypotheses. The complete-product premise
is essential. An unnormalized empty menu has no mass constraint and its
kernel contains one-point arrays; the full menu has zero kernel.

Exact author controls enumerated 31 alphabet/strength panels, 861,273
balanced-sign candidates, 4,271 disjoint minimal pairs and 87,896
literal face marginal equality tests, all passing; independent controls
used 50 nonfull downward menus across seven heterogeneous grids,
12,439 integer marginal-matrix rank tests, and all 521 minimal dependent
supports, plus 3,264,850 Boolean mixed-difference checks. An additional
25 count panels matched 1,310 literal minimal pairs and 68 menu panels
had a nonempty admissible family. These are checks of the proof, not
substitutes for it. The equality characterization and enumeration are
written mathematical results with independent review. The prior merged
native `FacetMarginal` provides the actual tripartite observation
and signed-lift interface; arbitrary-menu support classification and
counting are not claimed as newly kernel-verified Lean declarations,
and worldwide novelty of the equality classification is not asserted.

## 追加锚（本行以下为增补区）
