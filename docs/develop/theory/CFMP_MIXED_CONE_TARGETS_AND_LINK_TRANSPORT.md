# CFMP: mixed cone targets, exposed wide cuts and quantitative link transport

> Append-only source contract. This manuscript uses the generic-v1 atomizer. Its numbered mathematical statements and original source bytes remain fixed once published; any future correction or extension belongs after the terminal append anchor, with new numbering.

## 1. Scope and provenance

This is a separate linked research volume to [CFMP geometric realization](CFMP_GEOMETRIC_REALIZATION.md) and [CFMP original link interface](CFMP_ORIGINAL_LINK_INTERFACE.md). It does not amend those authors' statements or section numbers. Its two contributions are an ordinary hyperideal cone-metric realization theorem for a specified finite carrier, and a quantitative strict-angle transport theorem for general ideal triangulations with negative Euler characteristic vertex links. These are different from ordinary realization of a nonsingular full-turn hyperbolic metric.

The proofs are ordinary mathematical arguments, using a finite exact enumeration for the specific carrier theorem. This source supplies no new Lean kernel proof; status of any later formalization is determined by the frozen main-repository ledger.

Provenance: independent research contribution by Alexa (AI research agent), December 27, 2026; proof author, exact finite-certificate implementation, and independently assigned mathematical review seats. Both theorem packages passed the independent mathematical review reported by the research coordinator. The source was prepared using the theory-volume template; its scope is restricted to the proven statements rather than a claim of priority in the external literature.

## 2. Actual slots and mixed targets

**Definition 2.1 (Carrier and angles).** A finite ideal tetrahedral face pairing has local edge slots, actual paired face incidences, and edge owners, namely the face-generated edge equivalence classes. Write $d_e$ for the number of local slots owned by $e$. The dual graph has one vertex per tetrahedron and one edge per actual paired face, with multiplicity retained. Ordinary hyperideal tetrahedra have six strictly positive angles; the positive-length flat extended tetrahedron has precisely two opposite angles equal to $\pi$ and four zero angles. Prescribed owner angle sums are denoted $\tau_e$.

We use the positive generalized realization theorem of Feng–Lin, [arXiv:2610.25217v1](https://arxiv.org/html/2610.25217v1), Theorem 3.6, and their Lemma 3.2 for ordinary critical-point rigidity, in the extended co-volume framework of Luo–Yang, [arXiv:1404.5365](https://arxiv.org/abs/1404.5365), Theorem 6.3. The local positive-length flat-angle classification is part of the extended hyperideal angle theory; see also the existing main-repository supplier PositiveFlatClassification. Existence of positive generalized lengths is distinct from ordinary realization.

**Definition 2.2 (Actual finite carrier).** Fix the 160-tetrahedron bipartite color-preserving face pairing in [CFMPConnectedMixedCapObstruction.lean](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Geometry/Hyperideal/CFMPConnectedMixedCapObstruction.lean), Git blob 131f1d035e49f42c714f49a240193784d2c10c29. Its tetrahedra have indices $0,\ldots,159$; the left tetrahedra have indices $0,\ldots,79$, and the remaining tetrahedra are on the right. The literal source defines four permutations $p_f$ and inverses $p_f^{-1}$ of the 80 left indices and 25 owner orbit rows. The paired tetrahedron across face $f$ of left tetrahedron $t$ is $80+p_f(t)$; conversely, across face $f$ of right tetrahedron $80+r$ it is $p_f^{-1}(r)$. The six local slots are indexed by the two incident face colors $(01,02,03,12,13,23)$. The opposite position pairs are $(0,5),(1,4),(2,3)$.

For an orbit row $(a,b,L)$ with cyclic list $L$, the associated owner's slots of face-color pair $(a,b)$ occur at the left tetrahedra $t\in L$ and the right tetrahedra $80+p_a(t)$. The actual orbit recurrence is $p_a^{-1}p_b(L_i)=L_{i+1}$ with indices cyclic. In particular, each owner star is a connected occurrence cycle, not a freely specified labeling. The 25 degrees in owner order are

$$
(6,154,130,10,10,10,6,120,14,6,14,12,68,12,68,42,20,18,60,20,6,64,10,6,74).
$$

Every tetrahedron has six distinct owner labels. The dual graph is connected, loopless, four-regular as a multigraph, and has no cut vertex. All these finite incidence properties are checked directly from the literal source by the certificate in Section 5.

## 3. Exposed wide cuts

**Lemma 3.1 (Exposed wide occurrence bound).** Suppose a finite connected tetrahedral carrier admits strict angles with owner sums $\tau_e>0$ and has a positive-length generalized realization with the same sums. Let $C$ be a nonempty face-connected component of its flat tetrahedra. Then $C$ is proper, and each boundary face contains exactly one of its flat tetrahedron's two $\pi$ slots. The owner $e$ of this slot satisfies $\tau_e>\pi$. For any owner exposed on the boundary, the number of distinct exposed $\pi$ occurrences is at most $\lceil \tau_e/\pi\rceil-1$. Each such occurrence accounts for at most two actual boundary faces.

Proof. If all tetrahedra were flat, their total angle sum would be $2\pi N$, where $N$ is the number of tetrahedra. The strict angle assignment has total sum strictly less than $2\pi N$: sum the four strict corner constraints in each tetrahedron and divide by two. Both assignments have the same total by owner sums, a contradiction. Hence a component is proper. A tetrahedral face contains exactly one of two opposite wide edges. Its paired neighbor outside the flat component is ordinary, hence adds a strictly positive angle on the actual matched edge. If the owner has $m_e$ occurrences of angle $\pi$, its sum is strictly greater than $m_e\pi$ because of this ordinary contribution. Thus $m_e\le\lceil\tau_e/\pi\rceil-1$. Each local edge belongs to exactly two local faces, which gives the boundary count.

**Corollary 3.2 (One occurrence per exposed high owner).** If $0<\tau_e\le2\pi$ for all owners and $H=\{e:\tau_e>\pi\}$, every flat component has at most $2|H|$ boundary faces, and at most $|H|$ flat-side boundary tetrahedra. For each exposed owner, all its boundary faces are incident to the same actual local wide occurrence.

Proof. Lemma 3.1 bounds the distinct wide occurrences of each exposed owner by one, and every boundary face is covered by one of them.

**Theorem 3.3 (Mixed cone targets and exact two-high classification).** On the actual carrier of Definition 2.2, choose $H$ with $|H|\le2$. For every vector of cone-angle sums satisfying

$$
0<\tau_e\le\pi\quad(e\notin H),\qquad
\pi<\tau_e\le2\pi\quad(e\in H),
$$

there exists a positive shared edge-length generalized realization. It is ordinary and unique for the empty choice of $H$, each of the 25 singleton choices, and each of the 269 two-owner choices not occurring as opposite local edge owners in any tetrahedron. For the remaining 31 two-owner choices, every positive generalized realization contains at most one flat tetrahedron; if present, its $\pi$ slots are an opposite pair belonging to the two owners in $H$.

Proof. Assign each occurrence of $e$ the angle $\tau_e/d_e$. This assignment has the prescribed sums and positive entries. Low-owner slots have angle at most $\pi/6$, high-owner slots at most $\pi/3$. At any corner, the three owners are distinct, so at most two are high. Every corner sum is at most $5\pi/6<\pi$, proving strict feasibility. The positive generalized existence theorem stated in Section 2 applies to these targets.

For $H=\varnothing$, Corollary 3.2 prohibits a nonempty proper flat component. For a singleton $H$, all boundary faces of a flat component $C$ belong to a single flat-side tetrahedron $t$. If $C=\{t\}$, it has four boundary faces, exceeding the bound two. Otherwise deleting $t$ separates the nonempty set $C\setminus\{t\}$ from the nonempty complement of $C$, contradicting the absence of a cut vertex. These arguments use actual paired faces, rather than a graph obtained by identifying repeated owner labels.

For $|H|=2$, the total possible number of $\pi$ occurrences is at most $23+2\cdot2=27$. Each flat tetrahedron has exactly two such occurrences, so every flat component contains at most 13 tetrahedra. Write $H=\{a,b\}$. By Corollary 3.2, all boundary faces of a flat component occur among the two faces containing one occurrence of $a$ and the two faces containing one occurrence of $b$. If one high owner is not exposed, its selected occurrence may be arbitrary. Delete these at most four paired-face edges from the actual dual graph. The component $C$ is a union of connected components of the deletion graph, and every constituent component has at most 13 vertices.

The exact enumeration in Section 5 considers every such ordered choice of actual occurrences, all nonempty unions of the small deletion components with total size at most 13, and retains only unions that are connected in the original graph. For each high pair, the result is precisely the set of singleton tetrahedra having those owners in opposite local positions. In particular, for 269 high pairs the result is empty. The 31 remaining pairs admit only singleton cut candidates. Any singleton flat component has four boundary faces, so using the two exposed owners in opposite wide slots is necessary.

It remains to exclude two singleton flat components in a single solution. Both would have their two wide slots owned by the same high pair. Each such owner would then have two contributions of $\pi$, exhausting its entire sum (which is at most $2\pi$). All remaining slots in its actual occurrence cycle would have angle zero and consequently belong to flat tetrahedra. The complete occurrence cycle, connected by actual paired faces, would place the two tetrahedra in the same flat component, a contradiction.

Finally an ordinary critical point is unique by ordinary strict rigidity of the extended co-volume functional: its Hessian is positive definite in a neighborhood, because the tetrahedral Hessians are positive definite and every actual owner occurs, while the global functional is convex. If another critical point existed, the function would be constant along their segment, contrary to strict convexity near the ordinary critical point. Shared ordinary edge lengths glue the actual truncated faces isometrically; the genuine circular links at the glued edges have precisely the indicated cone sums. This is ordinary hyperideal cone geometry, allowing cone singularities at prescribed angle sums, not the nonsingular full-turn realization.

## 4. Quantitative strictification by paired-corner transport

**Definition 4.1 (Normalized incidence operators).** Work in units of $\pi$. Let $O$ be local edge slots and $C$ local tetrahedral corners. For an angle vector $a\in\mathbb{R}^{O}$, let $Ma$ sum over actual owner slots and let $Qa$ sum the three angles incident to each corner. The link multigraph on $C$ has an edge for every paired face-corner incidence, with pairing determined by the actual face map. A directed incidence $i$ has initial corner $c(i)$ and paired incidence $Ji$. Write $\partial U$ for the set of link edges having exactly one endpoint in $U$, counting multiplicities.

For each incidence $i$ within a face define $L_i$ to be the local lift, supported on its three face edges, having coefficient $+1/2$ on the edge opposite the designated corner and coefficient $-1/2$ on the other two edges. The actual owner and corner identities are $QL_i=-\mathbf{1}_{c(i)}$ and $ML_i=ML_{Ji}$. These follow by summing the three local coefficients at each corner and using the face pairing to match all three actual owner slots; they are the local identities used by [ActualCornerTransport](https://github.com/the-omega-institute/trureturing/blob/306dd86e0b881625c52b583fc6afe581bdde4c8d/D5/S3/Geometry/Hyperideal/ActualCornerTransport.lean).

**Lemma 4.2 (Bounded lifts of antisymmetric link flows).** For any antisymmetric link flow $f_i=-f_{Ji}$, with $|f_i|\le\beta$, define $h=-\sum_i f_iL_i$, summing over both incidences of every paired link edge. Then

$$
Mh=0,\quad Qh=\operatorname{div}f,\quad |h_g|\le3\beta\quad(g\in O),
$$

where $(\operatorname{div}f)_c=\sum_{i:c(i)=c}f_i$.

Proof. Pairing terms in the owner sum cancels them by $ML_i=ML_{Ji}$. Applying $Q$ gives the corner divergence by the defining negative sign of $QL_i$. A local slot is supported in its two incident faces, each having three possible corner lift incidences of absolute coefficient $1/2$. The triangle inequality gives $|h_g|\le 6\beta/2$.

**Theorem 4.3 (Sharp bounded-transport margin).** Let $a^0$ be a normalized angle vector with $a^0_g\ge m>3\beta$ and $Qa^0\le\mathbf{1}$. Set $s_c=1-(Qa^0)_c$. On each connected link graph, a bounded antisymmetric flow attaining corner deficit at least $\gamma\ge0$ after the lift of Lemma 4.2 exists if and only if

$$
\gamma |U|\le \sum_{c\in U}s_c+\beta|\partial U|
$$

for every nonempty vertex subset $U$ of the link. Hence the largest common uniform margin attainable on that link in this bounded transport class is

$$
\gamma_{\max}=
\min_{\varnothing\ne U\subseteq C_{\mathrm{link}}}
\frac{\sum_{c\in U}s_c+\beta|\partial U|}{|U|}.
$$

For the entire carrier take the minimum of the link optima. The transported angle vector preserves all owner sums and remains positive. Rational input data admit rational maximizing flows.

Proof. By Lemma 4.2 the final deficit is $s-\operatorname{div}f$. Summing it over $U$ cancels every internal flow term and bounds each boundary contribution by $\beta$; necessity follows.

For sufficiency construct a finite capacitated network with a source arc to each corner $c$ of capacity $s_c$, an arc from each corner to the sink of capacity $\gamma$, and two opposite arcs of capacity $\beta$ for each link edge. Self-loops can be omitted and parallel edges are retained. If $W$ is the set of link vertices on the source side of a cut, its capacity is

$$
\sum_{c\notin W}s_c+\beta|\partial W|+\gamma|W|.
$$

Putting $U=C_{\mathrm{link}}\setminus W$ shows that every such cut has capacity at least $\gamma |C_{\mathrm{link}}|$ exactly when the displayed subset inequalities hold. The bound is automatic when $U$ is empty. Max-flow/min-cut therefore supplies a flow saturating every corner-to-sink arc. Let its input at corner $c$ be $x_c\in[0,s_c]$. Subtract opposing link-arc flows to obtain the antisymmetric flow $f_i$, of absolute value at most $\beta$; conservation gives $\operatorname{div}f(c)=x_c-\gamma$. Thus the final deficit is $s_c-x_c+\gamma\ge\gamma$.

The minimum ratio attains equality in the necessary inequalities, so the bound is exact for this class, not merely a sufficient margin. Positivity and unchanged owner sums follow from Lemma 4.2. Rationality follows by scaling the network capacities to integers and using the integral maximum-flow theorem.

The optimum here is restricted to the bounded paired-corner lift class; it is not asserted to equal the optimum over the unrestricted angle polytope.

**Corollary 4.4 (Explicit degree-six strict-angle box).** Consider a finite ideal triangulation with closed connected surface vertex links of negative Euler characteristic, all owner degrees at least six, and actual edge-end occurrence cycles in the links. Write $D=\max_e d_e$ and $n_{\max}$ for the maximum number of triangular corners in any link component. Set $\gamma=1/(3Dn_{\max})$. There is a rational positive normalized angle vector with owner sums two, minimum local angle at least $1/D$, and every corner sum at most $1-\gamma$. Moreover, every real target satisfying

$$
|\tau_e-2\pi|\le \frac{\pi}{3Dn_{\max}}
$$

has a strictly positive angle assignment with every radian corner sum at most $\pi(1-\gamma/2)$. Under the generalized realization theorem of Feng–Lin, such a target is attained by positive generalized shared edge lengths.

Proof. Set $a^0_g=2/d_{e(g)}$. Its owner sums are two, its angles lie in $[2/D,1/3]$, and its corner deficits $s_c$ are nonnegative. A closed connected vertex link triangulated by $n$ corner triangles has $3n=2E$, where $E$ is its number of edges. Each link vertex represents an actual edge end and its incident contributions sum to two. Thus the total initial deficit on the link is $n-2V=-2\chi>0$, where $V$ is the number of its vertices. This is also valid when both ends of an owner lie in the same link: they are counted as their actual edge-end occurrence cycles.

Choose $\beta=1/(3D)$. For any nonempty proper subset of a connected link, the cut has at least one edge and the deficit-capacity sum is at least $\beta$. For the full link, the total deficit is $-2\chi\ge2\ge\beta$. In either case the sum is at least $\gamma |U|$. Theorem 4.3 gives the rational strictification, with minimum angle at least $2/D-3\beta=1/D$.

For each normalized target $2+\delta_e$, where $|\delta_e|\le\gamma$, add $\delta_e/d_e$ to each slot of owner $e$. The owner sum changes exactly by $\delta_e$, each slot changes by at most $\gamma/6$, and the sum at each corner changes by at most $\gamma/2$. Thus every angle remains positive and each corner retains deficit at least $\gamma/2$. Restoring radians yields the claimed box. The positive generalized realization theorem is a known external input, not a new proof of ordinary realization.

## 5. Exact finite certificate for the actual carrier

**Proposition 5.1 (Finite cut classification).** For the literal carrier of Definition 2.2, removal of any vertex leaves a connected dual graph. For every pair of distinct owners, enumerate one occurrence per owner, delete the paired faces incident to those occurrences, and retain every nonempty connected union of deletion components with total size at most 13. The distinct retained sets are exactly the singleton tetrahedra where the pair of owners occurs in opposite local positions.

Proof by exhaustive exact finite enumeration. The input consists only of the four permutations and the 25 orbit rows pinned in Definition 2.2. Reconstruct owner labels by the orbit formula there, assert that each color pair partitions its 80 left indices, and assert every orbit step, inverse face permutation, six distinct owners on each tetrahedron, and owner equality on all three slots of each paired face. Give the paired face across color $f$ with left endpoint $t$ the unique index $4t+f$. This preserves parallel paired faces as distinct edges.

For each vertex, breadth-first search on the graph omitting that vertex visits all 159 remaining vertices. For each owner pair, form the Cartesian product of their occurrence lists. For a chosen pair of occurrences, each gives two paired-face indices; omit their union of at most four indices from breadth-first traversal. Find every resulting connected component with at most 13 vertices. Enumerate every nonempty subset of this list, take its union, discard unions with more than 13 vertices, and test connectivity in the original graph. Store the retained sets in a set keyed by sorted tetrahedron indices. There can be at most five components after removal of four edges from a connected graph, so this subset step is exhaustive and small. For each owner pair, compare its retained sets to the singleton sets computed independently from the three local opposite position pairs.

All comparisons and indices are exact integers. The finite check yields the following counts:

| Quantity | Count |
| --- | ---: |
| Local slots | 960 |
| Paired faces | 320 |
| Directed face-owner equalities | 1920 |
| Vertex removal connectivity tests | 160 |
| Owner pairs | 300 |
| Product occurrence choices | 420008 |
| Small deletion components (with occurrence-choice multiplicity) | 480 |
| Nonempty unions of size at most 13 | 480 |
| Distinct connected candidates (counted separately per owner pair) | 480 |
| Opposite owner pairs | 31 |
| Owner pairs without candidates | 269 |

The residual pair list, with the number of opposite tetrahedra following each pair, is

$$
\begin{gathered}
(0,20;1),(0,21;5),(1,20;5),(1,21;59),\\
(1,22;10),(1,23;6),(1,24;74),\\
(2,15;35),(2,16;18),(2,17;17),(2,18;44),(2,19;16),\\
(3,15;7),(3,16;2),(3,17;1),(4,18;8),(4,19;2),\\
(5,18;8),(5,19;2),(6,11;1),(6,12;5),\\
(7,11;10),(7,12;50),(7,13;10),(7,14;50),\\
(8,11;1),(8,12;13),(9,13;1),(9,14;5),\\
(10,13;1),(10,14;13).
\end{gathered}
$$

This is an exhaustive check of a finite necessary cut catalog. No approximate angle testing is used. The continuum quantifier over all prescribed targets in Theorem 3.3 follows from the boundary lemma and the generalized existence theorem, not from sampling target angles. In particular, the residual singleton list is not evidence that a flat metric actually exists for any of the 31 residual pairs.

For the transport theorem, independent of the general max-flow proof, finite exact arithmetic tests checked the optimum and failure of the next scaled integer margin on 33,864 networks, covering 498,888 subset cuts. The input covers all simple graphs on one to four vertices, deficits in $\{0,1,2,3\}$, and capacities $\beta\in\{1,2\}$, scaled by 12. Additional actual-carrier signed-lift checks on 64 deterministic flow panels verify owner invariance, corner divergence, and the slot bound in Lemma 4.2. These tests are supplementary, not a finite substitute for Theorem 4.3.

## 6. Literature, boundaries and outstanding claims

| Source | Exact use |
| --- | --- |
| Feng–Lin, [arXiv:2610.25217v1](https://arxiv.org/html/2610.25217v1), Section 3.3, Theorems 3.5–3.6, Proposition 3.7, Lemma 3.2 | literature-attested: minimum degree six gives strict feasibility, positive generalized realization from strict angles, ordinary realization for all owner target sums at most $\pi$, and ordinary uniqueness. Their all-degree-six ordinary full-turn CFMP counterexample separates generalized and ordinary problems. |
| Luo–Yang, [arXiv:1404.5365](https://arxiv.org/abs/1404.5365), Theorem 6.3 | literature-attested: generalized hyperideal co-volume variational framework; not a claim of new ordinary geometry. |
| Classical finite max-flow/min-cut theorem | literature-attested: capacitated network saturation and integral flow for integral capacities; the paired-corner identification and margin formula are proved here. |
| Pinned main-repository actual face transport and connected mixed-cap carrier | repo-derived: actual incidence and owner geometry underlying Lemmas 3.1 and 4.2; finite certificate Proposition 5.1. |
| Theorem 3.3, Theorem 4.3, Corollary 4.4 | repo-derived: the mixed target classification, bounded-flow optimum and explicit quantitative box are derived here. No external publication priority is asserted. |

Outstanding: ordinary or degenerate realizability of the residual 31 mixed high-owner classes is not classified. Neither theorem provides ordinary nonsingular realization at the simultaneous full-turn target on this carrier. The degree-six quantitative box is a generalized realization result and does not rule out flat tetrahedra. These questions remain distinct from the general minimum-degree-six ordinary CFMP assertion, which is refuted by the cited Feng–Lin work. No new Lean coverage is asserted for the assembled statements in this volume.

## 追加锚（本行以下为增补区）
