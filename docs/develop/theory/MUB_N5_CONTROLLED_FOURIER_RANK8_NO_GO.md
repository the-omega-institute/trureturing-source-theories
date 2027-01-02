# Five-outcome controlled Fourier pairs cannot belong to a rank-eight (or lower) threefold unbiased measurement

## 1. Actual scope and prior

Let $n=5$, and consider an actual algebraic 3-fold unbiased measurement (3-UM) in the sense of Designolle–Farkas, [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Eq. (9). The common outcome rank is a positive integer $r$. Assume one ordered pair of measurements has the following literal block Fourier chart, after common unitary and outcome frame gauges. The first measurement is coordinate on $\mathbb C^5\otimes\mathbb C^r$; the second is given by normalized overlap blocks
$$
U_{ab}=\sum_{j\in J}\omega^{F_j(a)b}E_j,\quad
\omega=e^{2\pi i/5},\quad a,b\in\mathbb Z_5,
$$
where the $E_j$ are mutually orthogonal nonzero projections summing to $I_r$, and $F_j:\mathbb Z_5\to\mathbb Z_5$ are permutations. The label $b$ is a **single common cyclic column label** for all channels. Independent affine changes of the column label and row/column phases within a channel can be absorbed into the $F_j$ and outcome gauges. We have not assumed such a simultaneous cyclic column labelling for every direct sum of scalar Hadamard pairs, so arbitrary channel-dependent non-affine permutations of the column labels are not covered.

**Theorem.** In this chart there is no actual five-outcome 3-UM at any positive rank $r\le8$. In particular this excludes the first two possible positive even ranks of the direct sum of distinct row-permuted Fourier profiles, with arbitrary complex third-setting frames; no monomial assumption on the third-setting frames is used.

This is a new exact obstruction within the controlled Fourier architecture used in our actual six-outcome rank-six 3-UM construction, not a proof that arbitrary rank-six or rank-eight five-outcome triples are impossible. The original primary Theorem 7 gives constructions from real Hadamards and Clifford unitaries, not the controlled odd-order chart considered here. Protected [#2040](https://github.com/the-omega-institute/trureturing-source-theories/pull/2040) excludes a single scalar abelian Fourier pair whenever its group has an element of order at least three; it explicitly does not cover differing channel profiles. Protected [#2157](https://github.com/the-omega-institute/trureturing-source-theories/pull/2157), Theorem A, supplies even rank for all actual $n\ge5$ triples, independent of the architecture. Its current dev source-theory blob is `614032e21af2af68a294fba884c63c5ad3be46d1`. Our separate scalar-pair Butson rigidity theorem excludes all odd outcome counts for one common scalar Hadamard pair. Neither result settles the distinct six- or eight-profile cases. Searches for controlled Fourier, heterogeneous Fourier 3-UM, quantum Latin square threefold unbiased measurements, and relevant protected PRs did not locate a matching rank-six no-go; priority is bounded. No new public-open-problem KPI is claimed.

## 2. Exact operator Fourier transport and the rank-profile bound

The normalized $U_{ab}$ are unitary, and the full matrix of transition frames $U/\sqrt5$ is unitary by the permutation condition on each $F_j$. Subtracting $F_j(0)$ from the profile $F_j$ multiplies its entries by a phase depending only on the second outcome $b$; absorbing that phase in the right gauge of its frame is allowed simultaneously in all channels. Thus assume $F_j(0)=0$. If several profiles are identical, combine their orthogonal projections into one $E_j$, with no change in the actual $U_{ab}$. The remaining profiles are distinct among the $4!=24$ permutations fixing zero.

Fix any outcome of the third measurement, and write its actual frame blocks as $Y_a/\sqrt5$. Each $Y_a\in U(r)$ by the coordinate/third pair MUM relation. Its normalized overlaps with the second measurement are $W_b=5^{-1/2}\sum_s U_{sb}^*Y_s$, which are unitary by the second/third pair MUM relation. The anchored triangular relation is $U_{ab}W_bY_a^*+Y_aW_b^*U_{ab}^*=2/\sqrt5\,I_r$. Multiplying by $\sqrt5$ and using the displayed formula for $W_b$ gives
$$
\sum_s\left(U_{ab}U_{sb}^*Y_sY_a^*+
                 Y_aY_s^*U_{sb}U_{ab}^*\right)=2I_r.
$$
Set $X_{at}^{jk}=E_jY_aY_t^*E_k$, which is a linear map from $\operatorname{ran}E_k$ to $\operatorname{ran}E_j$. Take the $j,k$ block of this equality and subtract its $s=a$ summands. Equating the coefficient at each nonzero cyclic Fourier frequency in the common label $b$ is valid because the five characters $\omega^{db}$ are linearly independent. In each of the two sums the profile is a permutation, so this coefficient comparison gives **one term on each side**, with no unobserved cancellation:
$$
X_{at}^{jk}=-X_{ca}^{jk},\qquad
c=F_j^{-1}\big(F_j(a)+F_k(a)-F_k(t)\big),\quad a\ne t.
$$
In the other direction the map
$$
T_{jk}:(a,t)\longmapsto(c,a)
$$
is a permutation of all 20 ordered pairs with distinct labels. Indeed $c\ne a$, and knowing $c,a$ determines $F_k(t)=F_j(a)+F_k(a)-F_j(c)$, hence determines $t$. Thus every odd-length cycle of $T_{jk}$ forces all its exact matrix entries $X^{jk}$ to be zero, while an even-length cycle assigns them one common matrix value with alternating sign.

For $j=k$, identify $(a,t)$ by labels $(x,y)=(F_j(a),F_j(t))$. The transport is $(x,y)\mapsto(2x-y,x)$. It preserves the nonzero difference $d=x-y$ and adds $d$ to the first coordinate, so every cycle has length exactly five. Consequently $X_{at}^{jj}=0$ for all $a\ne t$. The subspaces
$$
L_{j,a}=Y_a^*(\operatorname{ran}E_j)\subseteq \mathbb C^r
$$
are therefore pairwise orthogonal over $a$, since their off-diagonal inner product compression is precisely $E_jY_aY_t^*E_j=0$. All have the same positive dimension $d_j=\operatorname{rank}E_j$. It follows that $5d_j\le r$. This alone excludes $r<5$. Ranks five and seven are already excluded by #2157 (all actual five-outcome triples have even rank). At the remaining ranks six and eight, the inequality $5d_j\le r$ forces each nonzero $d_j=1$, so there are exactly $r$ distinct normalized profiles among the 24 permutations. We first treat rank six.

## 3. Exact six-by-six line-frame completion

At rank six, each $L_{j,a}$ is one-dimensional. For each $a$, the six lines over $j$ form an orthogonal decomposition of $\mathbb C^6$, because they are the images under the same unitary $Y_a^*$ of the orthogonal channel decomposition. For each $j$, the five lines over $a$ are mutually orthogonal by §2. Let $L_{j,*}$ be their one-dimensional orthogonal complement and $P_{j,a},P_{j,*}$ their rank-one orthogonal projections. Then
$$
\sum_j P_{j,*}
=\sum_j(I_6-\sum_a P_{j,a})
=6I_6-5I_6=I_6.
$$
The six complement lines are also mutually orthogonal. For example for a unit vector in any one complement, its own projection has expectation one and all others have nonnegative expectations summing to zero; hence the others annihilate it.

Choose a unit vector $e_j$ in $\operatorname{ran}E_j$, and for $a\in\mathbb Z_5$ choose $v_{j,a}=Y_a^*e_j$. Choose any unit vector $v_{j,*}$ in the complement. Form the full row-coordinate frame $V_j$ whose columns are these six vectors in the common label order $0,1,2,3,4,*$. It is unitary. Thus the relative matrix
$$
R_{jk}=V_j^*V_k
$$
is unitary, and the relative transitions compose exactly $R_{jk}R_{k\ell}R_{\ell j}=I_6$. For $j\ne k$, its upper-left $5\times5$ matrix $X=(\langle v_{j,a},v_{k,t}\rangle)_{a,t}$ is precisely the scalar coordinate of $X_{at}^{jk}$ in the fixed channel vectors $e_j,e_k$. The upper diagonal entries vanish because distinct channel lines at any fixed outcome $a$ are orthogonal. The bottom-right entry also vanishes, since the complement lines are mutually orthogonal. Therefore $R_{jk}$ has block form
$$
R_{jk}=\begin{pmatrix}X&u\\v^*&0\end{pmatrix},
\qquad XX^*=I_5-uu^*,\quad \|u\|=1.
$$
In particular the five singular values of the actual $X$ are $1,1,1,1,0$. This uses the full relative unitarity and the orthogonality of the newly constructed complements, not an approximate rank test.

## 4. Sparse profile pairs force odd monomial permutations

Call a distinct normalized profile pair $\{j,k\}$ **sparse** when the only even cycles of $T_{jk}$ are two cycles, each of length two. The exact finite enumeration in §5 checks that for every such pair these two cycles are disjoint transpositions of two distinct pairs of outcome labels: they are $(a,t),(t,a)$ and $(c,d),(d,c)$, with $a,t,c,d$ distinct. The one omitted outcome label is denoted $m(j,k)$. This classification is invariant upon reversing $j,k$: the inverse transport relation is conjugated by exchanging the two coordinates, so the even two-cycles and omitted label agree. The replay also verifies this directly for every ordered pair.

Odd cycles vanish by §2, so for a sparse pair $X$ has only the two skew transposition blocks, of the form
$$
\begin{pmatrix}0&x\\-x&0\end{pmatrix},
\quad
\begin{pmatrix}0&z\\-z&0\end{pmatrix},
$$
and the omitted row and column $m=m(j,k)$ are zero. The singular values are $|x|,|x|,|z|,|z|,0$; the exact singular spectrum of §3 forces both moduli to equal one. The remaining row and column of the completed unitary $R_{jk}$ then must have their sole entries $u_m,v_m$ at the omitted index, each also of modulus one. Thus $R_{jk}$ is necessarily monomial, with underlying permutation of the six labels
$$
(a\ t)(c\ d)(m\ *),
$$
an **odd** permutation. This conclusion did not assume the $Y_a$ were monomial.

There are two elementary necessary constraints for the sparse graph on the six chosen profiles.

* For any fixed $j$, the omitted labels $m(j,k)$ at its sparse neighbors must be distinct. Indeed the completed relative matrix has its row $m(j,k)$, column $*$ entry of modulus one, which identifies $L_{j,m(j,k)}=L_{k,*}$. Distinct neighbors $k$ have mutually orthogonal complement lines, so they cannot share such a label.
* The sparse graph cannot contain a triangle. Otherwise the relative matrices on the three edges are monomial with odd underlying permutations. Their product is the identity by §3, but the underlying permutation of a product of monomial matrices is the ordinary permutation product (unit phases affect only nonzero scalars). Three odd permutations have odd product, a contradiction.

## 5. Exhaustive finite obstruction in the actual six-profile domain

The companion pure-Python integer replay makes no continuous-parameter or approximate inference. It independently enumerates the actual normalized profiles, ordered-pair permutations and their cycles.

1. Enumerate all 24 permutations $F=(0,f_1,f_2,f_3,f_4)$ with $(f_1,f_2,f_3,f_4)$ permuting $1,2,3,4$.
2. For all $24^2=576$ ordered profile pairs, explicitly construct the 20-point permutation $T_{jk}$ of §2. Verify it is bijective, and check all of its cycles. Self pairs have four length-five cycles, as proved above. For the 276 unordered distinct pairs, the multisets of even cycle lengths are:
   * $(2,2)$: 120 sparse pairs;
   * $(2,2,2,4,4)$: 120;
   * $(4,4,4,4,4)$: 24;
   * $(2,2,2,2,2,2,2,2,2,2)$: 12.
   For each sparse pair, the replay verifies the two cycles are swaps on four distinct labels and the reverse pair has the same omitted label. It also explicitly verifies the three-swap parity on six labels.
3. Enumerate every six-subset of the 24 profiles, with no quotient or symmetry assumption: $\binom{24}{6}=134{,}596$ subsets. Check the first necessary graph constraint of §4 by literal omitted-label collisions at each of the six vertices. Exactly 62,016 subsets pass. For each passing subset, count every sparse triangle. The resulting counts are:

| number of sparse triangles | passing subsets |
|---:|---:|
| 2 | 25,600 |
| 4 | 31,680 |
| 10 | 4,608 |
| 20 | 128 |
| 0 | 0 |

Every passing subset therefore violates the second necessary graph constraint. The others already violate the first. This exhausts the six distinct profiles forced by the actual rank. It yields no actual 3-UM in this chart at rank six, and §2 handles lower ranks.

We next treat rank eight. No analogous one-dimensional complement assumption is needed or made there.

## 6. Rank eight: exact line-equality and orthogonality propagation

### 6.1. One saturated swap in a sparse profile pair

Now let $r=8$, so the exact rank-profile argument of §2 gives eight distinct normalized profiles, each of rank one. Again write $L_{j,a}=\mathbb C v_{j,a}$ for their lines, with $v_{j,a}=Y_a^*e_j$. For each outcome column $a$, the eight lines over profiles $j$ form a complete orthonormal basis of $\mathbb C^8$. For each profile $j$, the five lines over outcomes $a$ are mutually orthogonal. Their span $K_j$ has dimension five. In contrast to rank six, we do not assume any common one-line complement or a full monomial relative matrix.

For distinct profiles $j,k$, the cross-inner-product matrix $X=(\langle v_{j,a},v_{k,t}\rangle)_{a,t\in\mathbb Z_5}$ has at least two singular values equal to one. Indeed $\dim(K_j\cap K_k)\geq5+5-8=2$. The cross matrix is the composition of the isometric identification from $\mathbb C^5$ to $K_k$, followed by projection to $K_j$ and its inverse isometric identification. It preserves norm on the coefficient subspace corresponding to the intersection. Since it is a contraction, $I-X^*X$ is positive semidefinite; norm equality on that subspace means it is contained in the kernel of $I-X^*X$. This supplies the claimed two singular values without an equality assumption on the intersection dimension.

For a sparse profile pair, the same exact coefficient transport as in §4 restricts $X$ to two skew transposition blocks and the one omitted row/column. Its singular values are exactly $|x|,|x|,|z|,|z|,0$. Thus at least one of $|x|,|z|$ must be one. If the associated two-cycle on outcome labels is $(a,t),(t,a)$, the two inner products have modulus one, and the corresponding unit vectors span the same lines. Thus **at least one of the two swaps is saturated**, meaning precisely
$$
L_{j,a}=L_{k,t},\qquad L_{j,t}=L_{k,a}.
$$
The alternatives need not be exclusive, and we do not require the other swap to vanish. To rule out a sparse pair within a candidate set of eight profiles it suffices to rule out each possible saturation branch, separately, without assuming which occurs.

### 6.2. Exact propagation rules

For any eight-profile subset, use forty vertices $(j,a)$, one for each actual complex line. Maintain an equivalence relation of known equality of lines and a symmetric relation of known orthogonality. These are relations obtained from necessary identities, not a claim that all distinct lines are orthogonal.

Initially every line equals itself. The known orthogonality relations are the following:

* distinct outcomes in one profile (proved in §2), and distinct profiles at one outcome (the full actual orthonormal basis);
* for every profile pair $j,k$, all ordered outcome pairs in odd cycles of $T_{jk}$ (the corresponding inner products vanish by §2).

Iteratively apply the following rules.

1. Equality of two lines merges their equivalence classes. Orthogonality propagates through equality: if any two representative vertices are orthogonal, their entire classes are orthogonal.
2. In an even transport cycle all cross inner products have the same absolute value, by repeated use of the exact sign relation in §2. Therefore if any one of its pairs is already known to be the same line, every pair in that cycle must be equal as lines (all have inner-product modulus one). Likewise if one pair is known orthogonal, every pair is orthogonal (all have modulus zero).
3. For a line class and any outcome column $a$, the eight column lines form a full basis of $\mathbb C^8$. If the line is known orthogonal to all eight, this is impossible. If it is known orthogonal to all but one column line, it must equal that remaining line. The rule applies regardless of how the other seven orthogonality relations were obtained.

An orthogonal line cannot equal itself. In particular, a transport cycle having both an equality pair and an orthogonal pair is impossible. These, together with exhaustion of a full outcome column, are the only contradiction types used.

Every rule is sound for actual physical lines, as shown by the exact operator transport, Cauchy–Schwarz equality for unit vectors, and ordinary orthogonal-basis completeness. In particular a phase ambiguity does not affect the rule of equality of lines. A simultaneous batch of merges from these rules is also sound. All iterations terminate in finitely many steps: either classes are merged, thereby decreasing their number, or a new unordered orthogonality relation on original vertices is added, of which there are finitely many. If propagation stabilizes without a contradiction, it is not declared an exclusion. For a sparse profile pair, we can initialize either of the two saturation equalities of §6.1, run the same closure, and exclude the candidate profile set if **both** closures are contradictory.

### 6.3. Exhausting the eight-profile domain with a verified common relabel group

There are $\binom{24}{8}=735{,}471$ eight-profile subsets. We use only the following exact relabellings to avoid repeating equivalent instances. Let $\pi$ be a permutation of the five outcome labels and let $\alpha\in\mathbb Z_5^\times$. Map each normalized profile $F$ to
$$
F'(a)=\alpha\big(F(\pi(a))-F(\pi(0))\big).
$$
This again fixes zero and permutes the five labels. Since the map on profiles is invertible, it permutes all 24 normalized profiles. These are common domain relabellings, common slope changes and an additive normalization of each profile (the latter is a column phase gauge). They do not invoke any separate non-affine column-label change in a channel.

The transport is invariant under this map up to relabelling: writing $c$ for the new transported label, substitution in $F'_j(c)=F'_j(a)+F'_k(a)-F'_k(t)$ and cancelling $\alpha$ and the two additive normalizations gives
$$
F_j(\pi(c))=F_j(\pi(a))+F_k(\pi(a))-F_k(\pi(t)).
$$
Thus the new cycle structure is exactly the old cycle structure with the common outcome permutation applied to its ordered-pair labels. Its zero/equality constraints, the two swap options for sparse pairs, and the full row/column line-basis constraints are unchanged up to vertex relabelling. Consequently exclusion of one subset excludes every image of it under the displayed maps.

The replay explicitly generates the $5!\cdot4=480$ distinct profile permutations, checking each is a permutation of the 24 profiles. Enumerate all eight-subsets in lexicographic order. Whenever one has not yet been covered, test it and mark the union of its images under all 480 permutations as covered. The union of marked subsets contains exactly 735,471 distinct eight-subsets (all images remain legal subsets), and exactly 1,701 representatives are tested. No assumption of free group action or equal orbit sizes is required. In fact the replay can use this covering argument whether or not the maps are presented as a group, since each individual image preserves all tested constraints. The inversion/conjugacy argument above gives the necessary exhaustive symmetry justification.

For each of the 1,701 representatives, run the exact closure of §6.2 with no initial extra equalities. If it is contradictory, it is excluded. Otherwise examine sparse pairs (in lexicographic order) until finding one with both saturation-branch closures contradictory. The replay never interprets a stable closure as a contradiction and does not require saturation of any other sparse edge. All representatives fail, with the following breakdown of root and branch contradictions:

| contradiction | representative count |
|---|---:|
| direct closure: a line orthogonal to itself | 608 |
| direct closure: exhausted full column | 523 |
| direct closure: transport cycle has both equality and orthogonality | 156 |
| both branches: self-orthogonality / self-orthogonality | 92 |
| both branches: self-orthogonality / transport equality-zero conflict | 21 |
| both branches: exhausted column / self-orthogonality | 203 |
| both branches: exhausted column / exhausted column | 81 |
| both branches: exhausted column / transport equality-zero conflict | 14 |
| both branches: transport equality-zero conflict / transport equality-zero conflict | 3 |
| **total** | **1701** |

All 1,287 direct closures contradict; each of the other 414 representatives has at least one sparse edge for which neither alternative is possible. The actual proof-replay uses explicit finite partitions of the forty vertices, original-vertex orthogonal pairs, exact even/odd transport cycles, ordinary set operations, and integer enumerations of permutations. No numerical algebra, unspecified solver result, or physical rank-eight monomial assumption is used. This independent implementation makes 4,455 closure rounds over all root and tested branch closures.

This proves the rank-eight case. Since rank seven is excluded by #2157, the rank-six proof and the lower rank condition in §2 now exclude every positive rank at most eight in the stated actual common-column controlled-Fourier chart.

The theorem does not exclude rank ten or higher in this chart, arbitrary non-affine column-relabelled Fourier channels, general noncommuting rank-six or rank-eight pairs, or ordinary five-dimensional MUB triples. The rank-six six-outcome controlled-Fourier construction remains a valid distinct outcome-count result; neither proof treats its even cyclic transport as odd.
