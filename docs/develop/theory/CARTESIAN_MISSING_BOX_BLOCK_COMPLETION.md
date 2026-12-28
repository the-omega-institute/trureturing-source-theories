# Exact completion of block-encoded tables with a missing Cartesian box

## 1. Model, provenance and scope

Fix a finite index set $I$, nonempty finite block alphabets $X_i$, positive integer capacities $k_i$, and a nonempty output alphabet $Y$. Write $X=\prod_i X_i$. A total table $F:X\to Y$ is realizable if there exist encoders $e_i:X_i\to[k_i]$ and one outer table $G$ with $F(x)=G((e_i(x_i))_i)$. A partial observation $f$ gives every label on $X\setminus H$ for a nonempty Cartesian missing box $H=\prod_i H_i$, where every $H_i\subseteq X_i$ is nonempty. Let $O_i=X_i\setminus H_i$. This is a structured missing-data problem, not an assertion about arbitrary sparse samples.

The actual complete Boolean table supplier is [FixedBlockBoolean](https://github.com/the-omega-institute/trureturing/blob/2ebda311fe5bf062dcb6f16d9b02b0220bbcbd1e/D5/S3/Observer/Separation/FixedBlockBoolean.lean), blob `8d6d65e8105c631a1d38c5bbe140a14bd7a9553f`, including `evaluate`, `active_partition_iff`, and `dataEquiv`, merged in [#46744](https://github.com/the-omega-institute/trureturing/pull/46744). [#47812](https://github.com/the-omega-institute/trureturing/issues/47812) studies the distinct small-sample forcing question for one Boolean summary per block and is not duplicated or claimed settled here. The full-cofactor principle is classical Ashenhurst–Curtis decomposition; Hien, Walter, Calvino, Mishchenko and Wille, [Ashenhurst-Curtis Decomposition Using Don't Cares](https://people.eecs.berkeley.edu/~alanmi/publications/2025/iwls25_dc.pdf), provides relevant partial-cofactor context. Our result is the exact simultaneous Cartesian hole criterion, point-answer sets, and distinct table enumeration, not priority for the cofactor principle or general don't-care decomposition.

For a total table, the cofactor at $a\in X_i$ is its complete slice in the other coordinates. Distinct slices must have distinct encoder values; conversely, encoding their equality classes and replacing coordinates one by one shows that the output is constant on each product of classes. Extend the resulting output arbitrarily to unused code tuples. Thus the minimum simultaneous encoder capacities are the distinct full-slice counts of $F$.

## 2. Exact capacity vector

**Theorem 2.1 (simultaneous minimum caps).** For every axis $i$, define $m_i$ as the number of distinct complete slices for outside values $o\in O_i$. All those slices are fully observed. For every $a\in X_i$, let $p_i(a)$ be the restriction of its slice to the common observed context domain $X_{-i}\setminus\prod_{j\ne i}H_j$. Define $c_i$ as the number of distinct $p_i(a)$ for $a\in H_i$ that do not occur among $p_i(o)$ with $o\in O_i$. A realizable completion of $f$ exists exactly when

$$
m_i+c_i\le k_i\quad\text{for all }i.
$$

Moreover the vector $(m_i+c_i)_i$ is attained simultaneously, not just as separate axis bounds.

Proof. Any encoder must distinguish different complete outside slices. Each partial type unattained outside requires a class not occupied by an outside value; distinct such types cannot share that class. This incurs $m_i+c_i$ independently on every axis. Conversely build a partition on each axis: one class for each distinct full outside slice; assign all inside elements of a matched partial type to any complete outside class whose restriction equals it; for each unmatched type create one new inside-only class. Exactly $m_i+c_i$ classes are used. We next prove that all observed labels are compatible with the product of these partitions, which is the crucial joint step.

A partition $P_i$ is locally admissible when (i) its outside members in one class have identical complete slices and (ii) all members of one class have identical partial restrictions. Choose an outside representative in each class containing one, otherwise an inside representative. An observed tuple has at least one outside coordinate. Replacing any coordinate by its representative preserves observedness, since an originally outside coordinate always maps outside. If its two values are outside, their complete slices agree; if an inside value maps anywhere, an outside context coordinate is present and their partial slices agree. Therefore each step preserves its observed label. Every observed tuple in one product cell has the same representative tuple and thus the same label. Assign that label to the cell; assign an arbitrary label to every cell that meets no observation. This constructs the needed simultaneous completion. Conversely, every encoder partition of every compatible completion is locally admissible, by checking the indicated observed slices. The argument proves that the independently admissible axis partitions, together with arbitrary fills at as-yet unobserved product cells, describe **all** realizable completions. The canonical full-slice partitions do not distinguish identical complete outside slices; arbitrary encoder partitions may.

The exact minimum vector gives a direct data-dependent decision algorithm. When observations are represented explicitly, one can extract complete outside and partial-context slices by grouping observed entries, then use exact lexicographic sorting of finite label sequences to count distinct types. No search over unknown outer tables or over all missing labels is required for feasibility or the capacity vector. The missing set need not be explicitly scanned in this decision.

## 3. Exact answer sets and sharp forced corners

**Theorem 3.1 (pointwise inference).** Assume the capacity criterion holds. For a missing point $x\in H$, an axis $i$ is forced at $x$ exactly if $m_i+c_i=k_i$ and $p_i(x_i)$ matches the restriction of at least one complete outside slice. If there is no forced axis, the set of possible values of $F(x)$ is all of $Y$. Otherwise, for any forced axis $i$, the exact answer set is

$$
A_x=\{ f(x^{i\leftarrow a}):a\in O_i,\ p_i(a)=p_i(x_i)\}.
$$

Here $x^{i\leftarrow a}$ replaces coordinate $i$ by $a$ and lies in the observed domain. In particular, at least two forced axes imply a singleton answer set, and the value is read from an observed rectangle corner.

Proof. When the type is unmatched there is a mandatory inside-only class available. When matched but the axis has slack there is room for one additional inside-only class of that type. Conversely any inside-only class of a matched type would increase the minimum count by one, so on a forced axis it cannot occur. If every axis can place $x_i$ in an inside-only class, choose those partitions independently; the product cell containing $x$ is disjoint from the observation domain and can receive any label. If axis $i$ is forced, any encoding places $x_i$ in a class with an outside element $a$ having the same partial restriction. Equality of its encoder value implies $F(x)=f(x^{i\leftarrow a})$. Every displayed candidate is attained: choose the complete outside type of $a$ as the representative assigned to $p_i(x_i)$ and choose minimum feasible partitions on all other axes. The observation at $x^{i\leftarrow a}$ fixes the product cell. This realizes the candidate without coordinating independent axis choices.

For two forced axes $i,j$ and any respective matching outside elements $a,b$, the three points $x^{i\leftarrow a}$, $x^{j\leftarrow b}$ and $x^{i\leftarrow a,j\leftarrow b}$ are observed. The matching partial restrictions imply

$$
f(x^{i\leftarrow a})=f(x^{i\leftarrow a,j\leftarrow b})=f(x^{j\leftarrow b}).
$$

Thus every candidate from either forced axis is equal. This is also a short exact certificate of singleton inference.

**Corollary 3.2 (one missing point).** For $H_i=\{x_i\}$, count distinct complete outside slices. Above cap means impossible. Below cap imposes no constraint. At cap, compare the incomplete slice with all complete slices on the common observed positions. The missing labels of those matches give the allowed set; intersect across tight axes. A tight axis with no matches is inconsistent. With two tight axes that have matches, every candidate agrees by the observed corner identity. This is distinct from the existence of a small forcing sample. With binary labels and caps $(2,2)$ the three rows $(?,0),(0,0),(1,0)$ admit both answers; replacing the last row by $(0,1)$ forces zero. Rows $(?,0),(0,1),(1,1)$ are incompatible despite no observed complete slice count exceeding its cap.

**Corollary 3.3 (whole-box identifiability).** A feasible box has exactly one completion iff every missing point has a singleton answer set. For $|Y|\ge2$, uniqueness requires a globally forced axis: if each axis has at least one unforced inside value, the tuple made of them has all $Y$ available by Theorem 3.1. This is necessary, not in general sufficient. In particular, if two axes are globally forced then every missing point has the observed corner certificate and the full completion is unique. These local answer sets do not assert joint independence; with both caps one and the whole carrier absent, every single output is possible but all entries must be the same.

## 4. Exact distinct completion counts

Assume now $Y$ is finite, of size $q$. Each admissible tuple $P=(P_i)_i$ of axis partitions has $u_i(P_i)$ classes containing only inside elements. A product cell is wholly unobserved exactly when all its component classes are inside-only. All other product cells are already assigned by the proof of Theorem 2.1. In particular, the number of distinct compatible total tables constant on $P$ is

$$
f(P)=q^{\prod_i u_i(P_i)}
$$

if locally admissible, and zero otherwise. Each product cell is nonempty, so this counts tables, not arbitrary filled unused encoder labels.

**Theorem 4.1 (canonical count).** Order the product of partition lattices by refinement $P\le Q$ (each $P_i$ class is contained in some $Q_i$ class). Let $E(P)$ count distinct compatible total tables with canonical full-slice partition exactly $P$. Then

$$
\begin{aligned}
f(P)&=\sum_{Q\ge P}E(Q),\\
E(P)&=\sum_{Q\ge P}\mu(P,Q) f(Q),
\end{aligned}
$$

where the finite partition-lattice Möbius function is

$$
\mu(P,Q)=\prod_i\prod_{B\in Q_i}(-1)^{r_{i,B}-1}(r_{i,B}-1)!,
$$

and $r_{i,B}$ counts the blocks of $P_i$ inside $B$. The exact number of realizable completions is

$$
\sum_{P:\ |P_i|\le k_i\;\forall i} E(P).
$$

Proof. A total table constant on $P$ satisfies each coordinate equality in $P_i$, so its canonical cofactor partition $Q$ is a coarsening. Conversely a full-slice partition $Q\ge P$ implies constancy on $P$ by coordinate replacement. Its canonical $Q$ is unique; the summands partition the actual functions and avoid encoder overcounting. Apply Möbius inversion on the finite product of ordinary partition lattices; each interval decomposes into the partition lattices on the finer blocks contained in a coarser block. For a lattice on $r$ elements the bottom-to-top coefficient is $(-1)^{r-1}(r-1)!$ (the usual partition-lattice inversion identity). The formula is unchanged if restricted to cap-admissible partitions, because all coarsenings of a cap-admissible partition remain under the cap. This counts exact functions, rather than syntactic encoders.

**Corollary 4.2 (rank-refined count and no trial label filling).** Define for a block $B$ of size $s$ the polynomial

$$
T_s(z)=\sum_{r=1}^s \left\{\begin{matrix}s\\r\end{matrix}\right\}(-1)^{r-1}(r-1)!z^r
$$

using Stirling numbers of the second kind. For a coarser partition $Q_i$ put $T_{Q_i}(z)=\prod_{B\in Q_i}T_{|B|}(z)$. Interchanging the finite sums of Theorem 4.1 gives the exact rank-generating polynomial for canonical slice counts,

$$
\sum_P E(P)\prod_i z_i^{|P_i|}
=\sum_Q f(Q)\prod_i T_{Q_i}(z_i).
$$

In particular, to count completions under the capacities, retain only monomials of degrees at most $k_i$ in each variable and sum their coefficients. The identity holds because refinements of a Q-block into r classes are counted by the Stirling number and contribute its Möbius coefficient. This reweights each admissible coarser partition directly, without enumerating missing-label assignments or all pairs of fine and coarse partitions. Coefficients on the left count actual distinct tables at each canonical capacity vector and are nonnegative despite cancellation on the right.

## 5. Exact controls and boundary

Independent literal encoder enumeration deduplicated complete tables and compared against the local type test, the forced-answer formula, and descending partition inversion. All 98,845 observed partial tables from 57 panels and 1,383 missing boxes matched, including 34,503 compatible cases, 65,048 answer-set checks (24,464 singleton, 40,584 multiple), 11,653 unique whole completions, and 943,049 direct admissibility/cell-count checks. A separate rank-polynomial calculation matched 364,521 exact canonical-rank coefficient comparisons in the same panels. Empty axis set, singleton dimensions, whole-carrier missing and unit output alphabet were included. These are exact finite controls, not Lean certification.

The theorem covers a missing Cartesian box, not arbitrary missing patterns. If a box component is empty, everything is observed and the ordinary full-slice characterization applies. If the index set is empty the full product contains a single empty tuple, so the empty product of class counts is one; all output labels are possible when that tuple is missing. A unit output alphabet yields exactly one table. Independent proof review and replay were completed in the project research team; the joint-box and counting conclusions are ordinary mathematical proofs. Any native Lean evidence is separately tracked against the precise supplier, never inferred from this text or replay.

## Further append-only developments

